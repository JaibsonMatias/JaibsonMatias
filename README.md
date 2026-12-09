<h1 align="center">Olá, eu sou Jaibson Bezerra Matias</h1>

<p align="center"><strong>Desenvolvedor web em formação · Análise e Desenvolvimento de Sistemas</strong></p>
<p align="center">Desenvolvo aplicações web e soluções full stack, com foco em APIs REST, interfaces responsivas, integração de sistemas, qualidade de código e evolução contínua.</p>

<p align="center">
  <a href="https://jaibsonmat.netlify.app/"><img src="https://img.shields.io/badge/Portfólio-online-0A66C2?style=for-the-badge" alt="Portfólio online"></a>
  <a href="https://cardigitaljaibson.netlify.app/"><img src="https://img.shields.io/badge/Cartão%20digital-online-111827?style=for-the-badge" alt="Cartão digital online"></a>
  <a href="https://www.linkedin.com/in/jaibson-matias/"><img src="https://img.shields.io/badge/LinkedIn-perfil-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
  <a href="mailto:matiasjaibson@outlook.com"><img src="https://img.shields.io/badge/E--mail-contato-D14836?style=for-the-badge&logo=gmail&logoColor=white" alt="E-mail"></a>
</p>

## Sobre mim

Sou estudante de Análise e Desenvolvimento de Sistemas e desenvolvedor web em formação. Tenho interesse em oportunidades de estágio e posições júnior nas áreas de desenvolvimento web, back-end e full stack.

Minha experiência prática inclui criação de interfaces responsivas, aplicações com Python, projetos em PHP e C, consumo e desenvolvimento de APIs e aplicações full stack. Nos projetos mais recentes, desenvolvo uma API REST em Java e Spring Boot integrada ao PostgreSQL e um dashboard em Next.js, React e TypeScript. Esses projetos envolvem autenticação e autorização, persistência de dados, validação, gestão de estoque e vendas, relatórios, testes automatizados e integração entre aplicações.

Também tenho experiência profissional anterior em Trade Marketing, que contribui para minha comunicação, organização e visão orientada a resultados. Sigo aprimorando minhas práticas de desenvolvimento, arquitetura, testes, segurança e entrega de software.

## Stack e ferramentas

### Front-end

![HTML, CSS, JavaScript, React, Next.js, TypeScript e Tailwind CSS](https://skillicons.dev/icons?i=html,css,js,react,nextjs,ts,tailwind)

- **Next.js 16.5 e React 19.3:** aplicações web e interfaces responsivas.
- **TypeScript 5 e JavaScript:** tipagem, lógica e integração com serviços.
- **Tailwind CSS 4:** estilização e construção de layouts.
- **Recharts 3:** gráficos e visualização de indicadores.
- **ESLint:** análise estática e padronização do código.

### Back-end

![Java, Spring Boot, Node.js, Express, Python, PHP e C](https://skillicons.dev/icons?i=java,spring,nodejs,express,python,php,c)

- **Java 17 e Spring Boot 3.4.13:** construção de APIs REST.
- **Spring Data JPA e Hibernate:** persistência e mapeamento objeto-relacional.
- **Spring Security e JWT (JJWT 0.13.0):** autenticação e controle de acesso.
- **Tratamento padronizado de erros:** respostas JSON consistentes para validação, recursos não encontrados, conflitos, métodos não suportados e falhas internas, sem expor detalhes sensíveis.
- **Maven:** gerenciamento de dependências e build.
- **Springdoc OpenAPI:** documentação de APIs.
- **Apache POI:** geração de relatórios e exportação para Excel.
- **Node.js, Express e Prisma:** desenvolvimento de aplicações e serviços.
- **Python, PHP e C:** projetos de estudo e aplicações.

### Bancos de dados

![PostgreSQL e MySQL](https://skillicons.dev/icons?i=postgres,mysql)

- **PostgreSQL:** banco relacional utilizado na API de gestão da loja.
- **MySQL:** utilizado em projetos com Node.js e Prisma.
- **Flyway:** controle de migrações do banco de dados.

### Testes, qualidade e observabilidade

![Git, GitHub e Maven](https://skillicons.dev/icons?i=git,github,maven)

- **Node.js Test Runner:** testes automatizados dos serviços do front-end, incluindo contrato de erros da API e preservação da sessão em respostas `401` e `403`.
- **Spring Boot Test:** testes automatizados da API.
- **Testcontainers:** suporte a testes de integração com PostgreSQL em containers, além de testes isolados com H2.
- **JaCoCo:** medição de cobertura de testes no back-end.
- **Playwright:** testes end-to-end de autenticação, navegação, produtos e vendas, executados e validados no CI.
- **Sentry 8.67 e Spring Boot Actuator:** monitoramento e diagnóstico de aplicações.

### DevOps, CI/CD e segurança

![Docker, Kubernetes e GitHub Actions](https://skillicons.dev/icons?i=docker,kubernetes,githubactions)

- **Git e GitHub:** versionamento, branches, revisão de código e Pull Requests.
- **GitHub Actions:** automação de validações e pipelines de qualidade.
- **CodeQL e Dependabot:** análise de segurança e acompanhamento de atualizações de dependências.
- **Docker:** imagens multi-stage da API e do dashboard, com builds validados no CI.
- **Kubernetes e Kustomize:** manifests-base de Deployment e Service para API e dashboard, ConfigMap e PVC no backend, renderizados e validados no CI.
- **CI de qualidade:** execução de testes, cobertura, lint, build de produção, E2E, CodeQL, auditoria de dependências, validação Kustomize e build de imagens Docker.
- **Perfis de agentes GitHub Copilot:** doze perfis especializados documentados no dashboard, cobrindo desenvolvimento, testes, segurança, GitHub, DevOps, infraestrutura, engenharia de plataforma, CI/CD, observabilidade, métricas, diagnóstico de erros e correção de erros. São instruções especializadas para apoiar o fluxo de trabalho, não serviços autônomos executados continuamente.

> Os manifests Kubernetes, os perfis de agentes e os fluxos de qualidade estão versionados na `main` e validados no CI. Isso não significa que exista cluster Kubernetes, runner próprio ou serviço de agentes 24/7 implantado em produção.

## Projetos selecionados

| Projeto | O que demonstra | Tecnologias |
| --- | --- | --- |
| [DeskFlow — Gestão de chamados e SLA](https://github.com/JaibsonMatias/DeskFlow) | Aplicação de suporte com chamados, prioridades, responsáveis, histórico, indicadores operacionais e acompanhamento de SLA. Inclui ambiente Kubernetes local com k3d, probes, métricas e controles de segurança; OAuth de produção ainda está pendente. | React 19, TypeScript, Vite, Express, tRPC, Drizzle ORM, SQLite, Vitest, Docker, Kubernetes, k3d, Kustomize |
| [Dashboard da Loja de Roupas](https://github.com/JaibsonMatias/dashboard-loja-roupas) | Dashboard para gestão de produtos, clientes, fornecedores, vendas, estoque, indicadores e relatórios, com integração à API, tratamento padronizado de erros do back-end e testes E2E. | Next.js 16.5, React 19.3, TypeScript 5, Tailwind CSS 4, Recharts 3.11, Playwright 1.65, ESLint 9, Sentry 11, Docker |
| [API da Loja de Roupas](https://github.com/JaibsonMatias/Projeto_Loja_De_Roupas_backend) | API REST para gestão de produtos, clientes, fornecedores, vendas e estoque, com autenticação JWT, validação, respostas de erro padronizadas, auditoria, limitação de requisições, controle de concorrência no estoque, migrações e manifests Kubernetes validados no CI. | Java 17, Spring Boot 3.4.13, Spring Security, JJWT 0.13.0, Spring Data JPA, Hibernate, PostgreSQL, Flyway, Springdoc OpenAPI, Apache POI 6.0, Sentry, Actuator, JaCoCo, Testcontainers, Docker |
| [Cardigital](https://github.com/JaibsonMatias/cardigital) · [demo online](https://cardigitaljaibson.netlify.app/) | Cartão digital profissional responsivo com contato rápido, QR Code e links profissionais. | HTML, CSS e JavaScript |
| [Portfólio](https://github.com/JaibsonMatias/Portifolio) · [site online](https://jaibsonmat.netlify.app/) | Site profissional com apresentação, competências e trajetória. | HTML, CSS e JavaScript |
| [Quina — Estatística e Palpites](https://github.com/JaibsonMatias/quina-estatistica-palpite) | Aplicação web para análise de resultados informados e geração de combinações de estudo. | HTML, CSS e JavaScript |
| [Jogo da velha](https://github.com/JaibsonMatias/Jogo-da-velha) | Aplicação full stack com servidor, persistência e estrutura de banco de dados. | Node.js, Express, Prisma e MySQL |
| [Sistema de cotação](https://github.com/JaibsonMatias/Sistema_cotacao_simples) | Aplicação que consulta cotações por meio de uma API externa. | Python e PySimpleGUI |
| [Cadastro com interface](https://github.com/JaibsonMatias/Python_Cadastro_interface) | Interface gráfica para praticar telas de cadastro e organização de fluxo. | Python e Tkinter |

## Práticas de desenvolvimento

- Desenvolvimento e integração de APIs REST.
- Organização de aplicações em camadas e separação de responsabilidades.
- Autenticação, autorização e validação de dados.
- Integração entre front-end, back-end e banco de dados relacional.
- Testes automatizados, cobertura e análise estática.
- Segurança de aplicações e atualização de dependências.
- Versionamento com Git, branches e Pull Requests.
- Documentação técnica, containers e fundamentos de orquestração.

## Atualmente estudando

Aprofundamento em arquitetura de software, testes automatizados e de integração, segurança de aplicações, observabilidade, métricas, tratamento e diagnóstico de erros, containers, Kubernetes e práticas de CI/CD. Também estudo Flutter.

## Estatísticas do GitHub

<p>
  <img src="https://github-profile-summary-cards.vercel.app/api/cards/stats?username=JaibsonMatias&theme=tokyonight" alt="Estatísticas do GitHub de Jaibson Matias">
  <img src="https://github-profile-summary-cards.vercel.app/api/cards/repos-per-language?username=JaibsonMatias&theme=tokyonight" alt="Linguagens dos repositórios de Jaibson Matias">
</p>
<p><img src="https://streak-stats.demolab.com?user=JaibsonMatias&theme=tokyonight&hide_border=true&locale=pt_BR" alt="Sequência de contribuições de Jaibson Matias"></p>

> Os cards são gerados por serviços externos e podem levar alguns minutos para refletir novas contribuições.

### Gráfico personalizado de atividade

![Métricas de contribuição, calendário anual, linguagens e atividade recente](./github-metrics.svg)

Este gráfico é atualizado diariamente por uma GitHub Action, usando dados públicos do perfil e sendo versionado diretamente neste repositório.

## Como trabalho

- Transformo requisitos em interfaces e funcionalidades organizadas.
- Busco manter código legível, validado e documentado.
- Aprendo construindo, testando e aprimorando projetos reais.
- Tenho interesse em colaborar, receber feedback e evoluir com uma equipe de desenvolvimento.

## Contato

- **Portfólio:** [jaibsonmat.netlify.app](https://jaibsonmat.netlify.app/)
- **LinkedIn:** [linkedin.com/in/jaibson-matias](https://www.linkedin.com/in/jaibson-matias/)
- **E-mail:** [matiasjaibson@outlook.com](mailto:matiasjaibson@outlook.com)
- **GitHub:** [github.com/JaibsonMatias](https://github.com/JaibsonMatias)


## Projetos e tecnologias em evolução

### DeskFlow — gestão de chamados

[Repositório DeskFlow](https://github.com/JaibsonMatias/DeskFlow)

Aplicação full stack para gestão de chamados, com interface React, serviços tipados, validação de dados, persistência e testes automatizados.

- **Front-end:** React 19, TypeScript 5, Vite 6, Tailwind CSS 3 e Wouter.
- **Back-end:** Node.js, Express 4, TypeScript e tRPC 11.
- **Dados:** Drizzle ORM, Drizzle Kit e libSQL.
- **Validação e experiência:** Zod, TanStack Query, SuperJSON, Recharts e Lucide React.
- **Qualidade:** Vitest, TypeScript Compiler e pipeline com pnpm.
- **Performance:** Lighthouse CI, análise de Core Web Vitals (LCP, CLS e TBT), medição do build e limites de tamanho dos bundles via GitHub Actions.

As melhorias recentes de validação de SLA, atualização de indicadores e experiência de chamados estão em Pull Requests; ainda não são apresentadas como entregues na branch principal.

### Monitoramento e automação de repositórios

Desenvolvimento de uma solução para receber eventos do GitHub, validar webhooks e encaminhar eventos para automações de CI.

- **Cloudflare Workers e JavaScript:** execução do serviço de recebimento de eventos.
- **GitHub REST API e GitHub App:** integração com repositórios e permissões de instalação.
- **JWT com RS256 e HMAC-SHA256:** autenticação da aplicação e validação da assinatura dos webhooks.
- **GitHub Actions:** disparo e coordenação de workflows de auditoria, qualidade e monitoramento de performance.
- **Monitoramento de performance:** execução de testes, build, análise de bundles e Lighthouse CI, com evidências armazenadas como artefatos.

Os fluxos e monitores são desenvolvidos por Pull Requests e validados conforme os checks disponíveis em cada repositório. A existência de um workflow ou monitor não significa que todos os repositórios já estejam com todas as etapas integradas à branch principal.


### Containers e Kubernetes

Os projetos de loja também incluem preparação para implantação em contêineres e Kubernetes:

- **Docker:** construção e validação de imagens dos serviços.
- **Kubernetes:** Deployments, Services, probes de saúde, limites e solicitações de recursos e políticas de segurança dos Pods.
- **Kustomize e kubectl:** composição, renderização e validação dos manifests.
- **Persistência:** PersistentVolumeClaim para arquivos enviados pela API.
- **CI:** validação dos manifests com `kubectl kustomize` nos workflows.

Os manifests estão versionados nos repositórios do [backend da loja](https://github.com/JaibsonMatias/Projeto_Loja_De_Roupas_backend) e do [dashboard](https://github.com/JaibsonMatias/dashboard-loja-roupas). Eles são bases de implantação; não significam que um cluster de produção já tenha sido provisionado ou publicado.
