# Infraestrutura e operação

## Estratégia

Começar com um serviço Java conteinerizado, PostgreSQL gerenciado, provedor OIDC e armazenamento de objetos privado. Provedores não contratados. Candidatos para API: Render, Fly.io ou Railway; comparar região, custo mínimo, latência, backup, capacidade de manter processo ativo, outbound, suporte e rollback. Preferir API e banco na mesma região. Candidatos de banco: serviço Postgres do host ou Neon; armazenamento compatível S3; não acoplar domínio a nenhum deles. Vercel só para página pública/landing futura se necessário, não substituir o Java. Identidade: provedor OIDC gerenciado ou Spring Authorization Server com operação própria; escolha no ADR. Não criar stack de auth artesanal.

| Ambiente | Configuração | Dados |
|---|---|---|
| Local | Docker Compose: API + PostgreSQL, mock IGDB, OIDC dev | Fixtures artificiais |
| CI | Testcontainers, builds isolados, mock fornecedor | Efêmeros |
| Staging | API, DB, OIDC e storage separados da produção | Sintéticos; smoke e beta |
| Produção | HTTPS, container, DB privado, storage, observabilidade | Dados reais, acesso restrito |

Host e DNS propostos: `ggot.club` landing, `api.ggot.club` API, `api-staging.ggot.club` staging. Não implica propriedade do domínio. Provisionamento só depois de confirmação de orçamento, região, titularidade e credenciais. TLS obrigatório; banco não aberto à internet; storage privado; segredos pelo secret manager do host.

## Configuração futura

| Variável (nome de referência) | Responsabilidade |
|---|---|
| DATABASE_URL, DATABASE_USER, DATABASE_PASSWORD | Backend, conexão TLS em produção |
| OIDC_ISSUER, OIDC_AUDIENCE | Validação JWT |
| IGDB_CLIENT_ID, IGDB_CLIENT_SECRET | Apenas servidor |
| OBJECT_STORAGE_ENDPOINT, OBJECT_STORAGE_BUCKET | Bucket por ambiente |
| OBJECT_STORAGE_ACCESS_KEY, OBJECT_STORAGE_SECRET_KEY | Credenciais escopo mínimo |
| APP_ENV, PUBLIC_BASE_URL, LOG_LEVEL | Runtime |
| OTEL_EXPORTER_OTLP_ENDPOINT | Observabilidade, se habilitada |

`.env.example` contém placeholders sem segredo; `.env` ignorado. App recebe apenas base URL pública, issuer e client ID público. GitHub Environment secrets protegidos. Preferir OIDC de CI para cloud quando suportado. Rotação e revogação documentadas; nenhum segredo em log, imagem Docker ou app. Identidades de migração, aplicação e operador separadas; app sem DDL em produção.

## CI/CD

PR: lint/formatação, build Maven, unit/integration, teste de módulos, OpenAPI lint/diff, secret scan, dependências, Flutter analyze/test, smoke de build quando aplicável. GitHub Actions com permissões mínimas, actions fixadas por SHA, sem `pull_request_target` para código não confiável. Publicar relatórios de testes; aprovação obrigatória do dono para deploy de produção e store builds.

Pipeline staging: imagem imutável por commit, scan, migration job único com lock, deploy, health/readiness + smoke de API, rollback se falhar (versão anterior compatível com schema). Produção: promover mesma imagem aprovada, não rebuildar; backup antes de mudança de risco; validação pós-release. Não fazer rollback automático de banco destrutivo. Migrações expand/contract.

Mobile: Android APK debug/interno para QA, AAB assinado para Play; iOS runner macOS, signing via credenciais restritas, archive e TestFlight. Versionamento semântico + build crescente, changelog e notas de teste. Certificados não entram no repositório; distribuição depende de contas e aprovação. Builds nativos não podem ser substituídos por OTA web.

## Capacidade e operação (metas iniciais, não SLA)

Um container inicial 1 vCPU / 1–2 GB RAM como hipótese a medir; Postgres com pool inicial 5–10 conexões por instância ajustado ao plano; aumentar apenas mediante uso. Meta p95 API interna < 400 ms sob 20 req/s sintéticos; busca externa tem orçamento separado e fallback. Disponibilidade inicial alvo 99,5% mensal em produção; RPO 24 h e RTO 4 h como propostas, dependentes do plano de backup. Backups diários criptografados, teste de restauração em staging antes do lançamento e trimestralmente. Alertas para 5xx, latência, armazenamento, pool, outbox atrasado, falhas IGDB e backup. Actuator health/readiness sem detalhes públicos, métricas privadas, logs estruturados com traceId e sem conteúdo privado. Não registrar tokens, senha, corpo de posts ou votos pessoais. Limitar volume e retenção.

## Custo e limites

Não fixar preço sem cotação na implementação. Propor teto mensal inicial em BRL e validar com proprietário; considerar API sempre ativa, banco/backup, mídia e tráfego, e-mail/identidade, runner macOS e contas das lojas. Alertas 50/80/100% do teto quando suportados; definir política de suspensão controlada, não apagar dados. Evitar plano gratuito com suspensão que comprometa votação. Dimensionar com teste de carga antes de campanha.

## Runbook mínimo

Incidente: verificar saúde, versão, logs/trace, DB e fornecedor; pausar deploy, limitar abuso sem bloquear toda a comunidade; rollback de aplicação se seguro; registrar timeline e causa. Se votação indisponível, não estender janela automaticamente: operador documenta impacto e dono aprova decisão de regulamento. Se vazamento, revogar credenciais, conter, preservar evidência com acesso restrito, avaliar obrigações legais. Restauração: ambiente isolado, testar backup e integridade, decidir cutover com aprovação. Não executar operação destrutiva via agente sem autorização.

## Revisão M0.1 — operação e CI

PR somente checks sem segredos e sem produção de builds distribuíveis; workflows com segredos ou que produzem builds usam workflow_dispatch, ambiente protegido e aprovação explícita por execução para signing/TestFlight/Play; autorização permanente de simulador/emulador somente se dono conceder. Nunca pull_request_target. Public CI opcional após decisão, fixtures sintéticas e artefatos privados ou criptografados/sanitizados, checkout read-only, actions por SHA. Preflight e2e-flow → build → smoke Maestro → suíte → abrir screenshots → classificar e corrigir até 2 vezes por causa.

RPO geral 24h/RTO 4h continuam propostas; temporada <=5min/<=1h conforme AWARDS-RULES, exige PITR e restore ensaiado. Orçamento: comparar custos mensais em BRL de API sempre ativa, Postgres/PITR, storage/egress, OIDC/e-mail, observabilidade, CI e lojas; registrar região, limites e custo em cenário base e pico; nenhuma cotação ou contratação realizada. Provedor precisa suportar rede privada ou acesso restrito TLS, migração separada e rollback imutável. Alertas: 5xx, p95, lock wait, pool >80%, job atrasado, backup falho, custo 50/80/100%; limiares calibrar em staging.

Catálogo: cache configurável por termos, origem/atualização/atribuição preservadas, retry limitado para 429 respeitando Retry-After, timeout e fallback com indicador de dado parcial; não usar imagem sem direito confirmado. Testar dedup por provider/external_id e indisponibilidade; fixtures não dependem de licença externa.

## Preparação do ambiente M1-T02
A matriz aprovada e o pin completo do kit estão em [ADR-010](adr/010-toolchain.md), com [evidências locais](qa/M1-TOOLCHAIN-EVIDENCE.md). Mínimos aprovados: iOS 15+ e Android 7/API 24. `club.ggot.app` continua candidato sem domínio ou reserva confirmados; hostnames anteriores são propostas, não URLs ativas.
No preflight inicial, Flutter/Docker/Maven não foram encontrados no PATH e uma consulta Java restrita falhou. A checagem posterior com acesso de leitura apropriado identificou JDK 27.0.1.1 funcional no Windows (não é o Temurin 21 aprovado) e Ubuntu no WSL; o PATH desse Ubuntu não localizou java/javac/mvn/flutter/dart/docker. Compatibilidade executável permanece não demonstrada; não instalar/alterar virtualização, SDKs, hooks, contas ou serviços automaticamente. Precisa de ambiente isolado autorizado antes de concluir #11. Código e builds continuam fora da preparação documental; licença pendente antes de implementação.

## M1-T04 — CI público em preparação
[Issue #13](https://github.com/lucasouzadev/GGOT/issues/13): workflow checks.yml em pull_request, push main e workflow_dispatch; contents:read, checkout por SHA e sem credenciais persistidas. Nenhum secret, build de app ou deploy. Ferramentas CI apenas: Python 3.12 no runner Ubuntu 24.04, 19 versões/wheels exatos com hashes oficiais em requirements-ci.lock; actionlint 1.7.12 com SHA-256 da release oficial em ci-tools.json. Dependências somente wheels, sem compilação de sdist.
Checks: lint Actions (sem linters externos opcionais), política de permissões/fontes/triggers/runners, varredura limitada de segredos, YAML sem chaves duplicadas, OpenAPI 3.1/referências locais/operationIds e links Markdown. Testes sintéticos não são prova de fork real; validação estática não é auditoria do app. Nenhum ambiente de build/segredo aprovado em ci-policy.json; futuras mudanças exigem aprovação e proteção verificadas.
Preparação de lock comprovada no [run 48990304152](https://github.com/lucasouzadev/GGOT/actions/runs/48990304152). No checkpoint inicial de preparo, os checks estavam NOT RUN; os resultados observados estão na seção seguinte.
Proteção de main: API branch protection retornou 403; rulesets listou []; leitura de regras efetivas rejeitada pela allowlist do conector. Arquivo .github/main-ruleset.proposed.json é proposta, não aplicação. Habilitar apenas após workflow disponível na main, com decisão do proprietário. A proposta requer PR/checks e bloqueia exclusão/force push; zero reviews GitHub obrigatórios evita bloquear PRs do único autor enquanto não há revisor independente. Aceite humano de AGENTS continua obrigatório; escolher um review obrigatório exige revisor elegível além do autor.
Referências: [segurança de Actions](https://docs.github.com/en/actions/reference/security/secure-use) e [rulesets/administration](https://docs.github.com/en/rest/repos/rules#create-a-repository-ruleset). Só administrador pode aplicar a proposta; conexão atual não oferece essa operação.

### Resultado observado e proteção ainda pendente
[Public CI 48991625409](https://github.com/lucasouzadev/GGOT/actions/runs/48991625409) success; 21 regressões, cinco workflows, OpenAPI 35 operações/331 refs, 155 links e 184 textos na varredura limitada, conforme [evidências](qa/M1-PUBLIC-CI.md).
Actions leu endpoints públicos sem autenticação: main protected:false, rulesets count 0, effective_rules [] (todos HTTP 200). A restrição de leitura do MCP foi contornada somente para esses metadados públicos. Aplicação administrativa permanece indisponível; proposta não aplicada.
Check real Public CI / policy-and-contracts, GitHub Actions integration_id 15368, confirmado nos check-runs. PR #41 é empilhada em #40; não fazer merge automático. Cenário real de fork ainda NOT RUN, distinto da fixture sintética validada.
