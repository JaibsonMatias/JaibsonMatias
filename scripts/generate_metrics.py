#!/usr/bin/env python3
"""Generate a self-contained GitHub metrics SVG for the profile README."""
from __future__ import annotations

import html
import json
import os
import urllib.parse
import urllib.request
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

USER = "JaibsonMatias"
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
if not TOKEN:
    raise SystemExit("GITHUB_TOKEN is required")


def request_json(url: str, payload: dict | None = None) -> dict:
    data = None if payload is None else json.dumps(payload).encode()
    request = urllib.request.Request(
        url,
        data=data,
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {TOKEN}",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "github-profile-metrics",
            "Content-Type": "application/json",
        },
        method="POST" if payload is not None else "GET",
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.loads(response.read().decode())


end = datetime.now(timezone.utc)
start = end - timedelta(days=365)
query = """
query($login: String!, $from: DateTime!, $to: DateTime!) {
  user(login: $login) {
    contributionsCollection(from: $from, to: $to) {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount color } }
      }
    }
  }
}
"""
contrib = request_json(
    "https://api.github.com/graphql",
    {"query": query, "variables": {"login": USER, "from": start.isoformat(), "to": end.isoformat()}},
)
if contrib.get("errors"):
    raise SystemExit("GraphQL error: " + json.dumps(contrib["errors"], ensure_ascii=False))
calendar = contrib["data"]["user"]["contributionsCollection"]["contributionCalendar"]
repos = request_json(
    "https://api.github.com/users/" + urllib.parse.quote(USER) + "/repos?per_page=100&type=owner&sort=updated"
)
repo_count = len(repos)
languages = Counter(repo.get("language") for repo in repos if repo.get("language"))
recent = [repo for repo in repos if (repo.get("pushed_at") or "") >= (end - timedelta(days=365)).isoformat()]

width, height = 980, 470
svg = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
    '<rect width="100%" height="100%" rx="16" fill="#0d1117"/>',
    '<style>text{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}.title{fill:#f0f6fc;font-size:24px;font-weight:700}.muted{fill:#8b949e;font-size:13px}.label{fill:#c9d1d9;font-size:12px}.bar{fill:#58a6ff}</style>',
    f'<text x="28" y="42" class="title">Métricas de contribuição — {html.escape(USER)}</text>',
    f'<text x="28" y="68" class="muted">{calendar["totalContributions"]} contribuições no último ano · {repo_count} repositórios próprios · {len(recent)} atualizados no período</text>',
    '<text x="28" y="104" class="label">Calendário de contribuições</text>',
]

weeks = calendar["weeks"][-53:]
cell, gap, x0, y0 = 13, 3, 28, 120
for week_index, week in enumerate(weeks):
    for day_index, day in enumerate(week["contributionDays"]):
        x = x0 + week_index * (cell + gap)
        y = y0 + day_index * (cell + gap)
        color = day.get("color") or "#161b22"
        svg.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{color}"><title>{day["date"]}: {day["contributionCount"]} contribuições</title></rect>')

svg += [
    '<text x="28" y="255" class="label">Principais linguagens dos repositórios</text>',
]
max_count = max(languages.values(), default=1)
for index, (language, count) in enumerate(languages.most_common(6)):
    y = 280 + index * 27
    ratio = count / max_count
    svg.append(f'<text x="28" y="{y + 13}" class="label">{html.escape(language)}</text>')
    svg.append(f'<rect x="145" y="{y}" width="300" height="16" rx="8" fill="#21262d"/>')
    svg.append(f'<rect x="145" y="{y}" width="{max(8, int(300 * ratio))}" height="16" rx="8" class="bar"/>')
    svg.append(f'<text x="465" y="{y + 13}" class="muted">{count} repositório(s)</text>')

svg += [
    '<text x="590" y="255" class="label">Como ler este gráfico</text>',
    '<text x="590" y="282" class="muted">• Cada quadrado representa um dia.</text>',
    '<text x="590" y="306" class="muted">• Cores mais fortes indicam mais atividade.</text>',
    '<text x="590" y="330" class="muted">• Os dados são atualizados diariamente.</text>',
    '<text x="590" y="354" class="muted">• O SVG é versionado neste repositório.</text>',
    '</svg>',
]
Path("github-metrics.svg").write_text("\n".join(svg), encoding="utf-8")
print("Generated github-metrics.svg")
