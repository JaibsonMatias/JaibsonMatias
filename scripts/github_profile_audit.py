#!/usr/bin/env python3
"""Audit all repositories owned by an account and optionally apply safe settings."""
from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

API = "https://api.github.com"


def request(token: str, method: str, path: str, body: dict | None = None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(
        API + path,
        data=data,
        method=method,
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {token}",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "github-profile-audit",
            "Content-Type": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            raw = response.read()
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        return {"_error": f"HTTP {exc.code}: {detail[:500]}"}
    except urllib.error.URLError as exc:
        return {"_error": f"network error: {exc.reason}"}


def pages(token: str, path: str):
    page = 1
    result = []
    while True:
        separator = "&" if "?" in path else "?"
        current = request(token, "GET", f"{path}{separator}per_page=100&page={page}")
        if isinstance(current, dict) and "_error" in current:
            return result, current["_error"]
        if not current:
            break
        result.extend(current)
        if len(current) < 100:
            break
        page += 1
    return result, None


def file_names(token: str, owner: str, repo: str):
    contents = request(token, "GET", f"/repos/{owner}/{repo}/contents")
    if isinstance(contents, dict) and "_error" in contents:
        return set(), contents["_error"]
    return {item.get("name", "").lower() for item in contents if isinstance(item, dict)}, None


def audit(token: str, owner: str, apply_security: bool):
    repos, error = pages(token, f"/users/{urllib.parse.quote(owner)}/repos?type=all")
    if error:
        print(error, file=sys.stderr)
        return [], [error]

    rows = []
    errors = []
    for repo in repos:
        name = repo["name"]
        contents, content_error = file_names(token, owner, name)
        if content_error:
            errors.append(f"{name}: {content_error}")
        security = repo.get("security_and_analysis") or {}
        public = not repo.get("private", False)
        changes = []
        if apply_security and public:
            patch = request(token, "PATCH", f"/repos/{owner}/{name}", {
                "security_and_analysis": {
                    "secret_scanning": {"status": "enabled"},
                    "secret_scanning_push_protection": {"status": "enabled"},
                }
            })
            if "_error" in patch:
                errors.append(f"{name}: segurança não alterada ({patch['_error']})")
            else:
                changes.append("secret-scanning/push-protection verificados")
                security = patch.get("security_and_analysis") or security

        workflows = any(part == "workflows" for part in contents) or ".github" in contents
        row = {
            "name": name,
            "url": repo.get("html_url"),
            "private": repo.get("private", False),
            "archived": repo.get("archived", False),
            "default_branch": (repo.get("default_branch") or "main"),
            "description": repo.get("description") or "",
            "homepage": repo.get("homepage") or "",
            "language": (repo.get("language") or ""),
            "readme": "readme.md" in contents,
            "license": any(x.startswith("license") for x in contents),
            "security_policy": "security.md" in contents,
            "contributing": "contributing.md" in contents,
            "github_directory": ".github" in contents,
            "secret_scanning": (security.get("secret_scanning") or {}).get("status", "unknown"),
            "push_protection": (security.get("secret_scanning_push_protection") or {}).get("status", "unknown"),
            "changes": changes,
        }
        rows.append(row)
    return rows, errors


def markdown(owner: str, rows, errors):
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    public = [r for r in rows if not r["private"]]
    findings = []
    for row in rows:
        if row["private"] and row["archived"]:
            continue
        missing = []
        if not row["readme"]: missing.append("README")
        if not row["license"] and not row["private"]: missing.append("licença")
        if not row["security_policy"] and not row["private"]: missing.append("SECURITY.md")
        if row["secret_scanning"] != "enabled" and not row["private"]: missing.append("Secret Scanning")
        if row["push_protection"] != "enabled" and not row["private"]: missing.append("Push Protection")
        if missing:
            findings.append((row["name"], missing))

    lines = [f"# Auditoria automática do GitHub — {owner}", "", f"Executada em **{now}**.", "", f"Repositórios analisados: **{len(rows)}** ({len(public)} públicos).", ""]
    lines += ["## Achados"]
    if findings:
        for name, missing in findings:
            lines.append(f"- **{name}:** {', '.join(missing)}")
    else:
        lines.append("- Nenhuma lacuna de política básica encontrada nos repositórios analisados.")
    if errors:
        lines += ["", "## Erros de API", *[f"- {error}" for error in errors]]
    lines += ["", "## Repositórios", "", "| Repositório | Público | README | Licença | SECURITY | Secret Scanning | Push Protection |", "|---|---:|---:|---:|---:|---:|---:|"]
    for row in sorted(rows, key=lambda item: item["name"].lower()):
        lines.append(f"| [{row['name']}]({row['url']}) | {'sim' if not row['private'] else 'não'} | {'sim' if row['readme'] else 'não'} | {'sim' if row['license'] else 'não'} | {'sim' if row['security_policy'] else 'não'} | {row['secret_scanning']} | {row['push_protection']} |")
    return "\n".join(lines) + "\n", bool(findings or errors)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--owner", default=os.environ.get("GITHUB_OWNER", "JaibsonMatias"))
    parser.add_argument("--output", default="github-audit-report.md")
    parser.add_argument("--json-output", default="github-audit-report.json")
    parser.add_argument("--apply-security", action="store_true", help="enable secret scanning and push protection when token permits")
    args = parser.parse_args()
    token = os.environ.get("GH_AUDIT_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if not token:
        raise SystemExit("Configure GH_AUDIT_TOKEN or GITHUB_TOKEN")
    rows, errors = audit(token, args.owner, args.apply_security)
    report, has_findings = markdown(args.owner, rows, errors)
    Path(args.output).write_text(report, encoding="utf-8")
    Path(args.json_output).write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(report)
    print(f"findings={has_findings} repos={len(rows)}")


if __name__ == "__main__":
    main()
