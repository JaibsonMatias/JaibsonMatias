# Automação de auditoria do GitHub

O repositório de perfil executa a auditoria central toda segunda-feira às 03:23 UTC e também permite execução manual. O workflow `GitHub profile security audit` percorre repositórios públicos e privados visíveis ao token, verifica README, licença, `SECURITY.md`, diretório `.github`, Secret Scanning e Push Protection, gera artefatos JSON/Markdown e abre ou atualiza uma issue de acompanhamento quando encontra lacunas.

O mesmo repositório publica `repository-audit-reusable.yml`, um workflow reutilizável para os projetos. O workflow chamador foi instalado nos 21 repositórios atuais, incluindo o perfil, e executa em `push`, Pull Request e execução manual. Ele valida `README.md`, `git diff --check`, lista diretórios afetados/criados no resumo da Action e bloqueia alterações que incluam `.env`, chaves privadas, certificados ou arquivos comuns de credencial.

## Token necessário

Configure no repositório de perfil o secret `GH_AUDIT_TOKEN`. Use um fine-grained Personal Access Token com acesso somente aos repositórios do proprietário e permissões mínimas de leitura de metadados/conteúdo. Para ativar automaticamente Secret Scanning e Push Protection em outros repositórios, o token também precisa da permissão administrativa de segurança correspondente. Nunca coloque o token no código, em variáveis `NEXT_PUBLIC_` ou em artefatos.

Sem `GH_AUDIT_TOKEN`, a Action usa o `GITHUB_TOKEN` do próprio repositório de perfil. Nesse modo, o relatório pode não conseguir ler ou alterar configurações de segurança de todos os repositórios; essa limitação aparece no relatório como erro de API.

## O que é automático

A auditoria semanal detecta novos repositórios, novos diretórios, ausência de políticas e controles de segurança. Os workflows por projeto reagem a cada `push` e Pull Request. A ativação de Secret Scanning e Push Protection é uma correção segura tentada automaticamente quando o token tem permissão. Repositórios criados depois da implantação entram no inventário central na próxima execução; para reação imediata desde o primeiro commit, o workflow chamador deve ser adicionado ao novo repositório.

A automação não altera silenciosamente código existente, não cria licenças para material de curso, não substitui workflows específicos e não faz merge automático de upgrades major do Dependabot. Essas mudanças geram evidência/issue para revisão ou devem ser aplicadas em Pull Request.

## Inclusão de novos repositórios

O auditor central identifica automaticamente qualquer novo repositório na próxima execução semanal. Para receber auditoria em cada push desde o primeiro commit, adicione ao novo repositório um workflow chamador:

```yaml
name: Repository audit

on:
  push:
  pull_request:
  workflow_dispatch:

jobs:
  audit:
    uses: JaibsonMatias/JaibsonMatias/.github/workflows/repository-audit-reusable.yml@main
```

O workflow central mantém a visão da conta; o workflow chamador mantém a reação imediata a alterações dentro do repositório, inclusive criação de diretórios.
