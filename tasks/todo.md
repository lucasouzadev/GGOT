# Backlog M1 — tarefas e checkpoints

Status: PROPOSED; 0 concluídas. Nenhuma execução autorizada. IDs estáveis `M1-Txx`. Dependências indicam precedência; aprovação do plano não libera automaticamente implementação ou Identity. Os caminhos são candidatos; tarefas que citam mais de cinco arquivos ou scaffolds são agrupadores e devem ser divididas em subtarefas de 1–5 arquivos antes de executar. Cada fatia exige TDD, verificação e G1.

## M1-E01

### [ ] M1-T01 — Registrar fundação documental

- Dependências: Nenhuma (aprovação ainda obrigatória)
- Aceite: README, mapa, decisões, plano e handoff coerentes; licença do código decidida antes da publicação; nenhum segredo ou asset sem permissão.
- Verificação futura: Links e revisão de diff; confirmar SHA e autorização de publicação.
- Superfície: README.md, docs/DECISIONS.md, docs/HANDOFF.md, tasks/plan.md, tasks/todo.md
- Estado: NOT RUN; tamanho alvo S/M, decompor agrupadores antes do Build.

### [ ] M1-T02 — Fixar toolchain e identificadores

- Dependências: M1-T01
- Aceite: ADR registra versões compatíveis com fontes oficiais, pin completo do kit, SO mínimos e IDs disponíveis; comandos verificados em ambiente isolado.
- Verificação futura: java/flutter/docker version; flutter doctor -v; conferir matriz oficial e pin.
- Superfície: docs/DECISIONS.md, docs/adr/README.md, docs/INFRA.md
- Estado: NOT RUN; tamanho alvo S/M, decompor agrupadores antes do Build.

### [ ] M1-T03 — Instalar governança Agent Kit

- Dependências: M1-T02
- Aceite: Dry-run revisado, um único conjunto de hooks, manifest/pin registrados, AGENTS reconciliado e gates manuais para agentes sem hooks.
- Verificação futura: Dry-run; validar manifest e hooks; revisar diff gerado em subpassos.
- Superfície: AGENTS.md, CLAUDE.md (se aplicável), arquivos gerados pelo instalador — dividir por lote
- Estado: NOT RUN; tamanho alvo S/M, decompor agrupadores antes do Build.

**Checkpoint:** revisar últimas fatias, executar checks canônicos aplicáveis, ler evidências e registrar aprovação/bloqueio.

### [ ] M1-T04 — Proteger CI público

- Dependências: M1-T03
- Aceite: Checks secret-free, permissões read-only mínimas, actions por SHA; builds/segredos somente workflow_dispatch; sem pull_request_target.
- Verificação futura: Lint workflow, secret scan, cenário PR de fork; verificar regras main com dono.
- Superfície: .github/workflows/checks.yml, docs/INFRA.md, .gitignore
- Estado: NOT RUN; tamanho alvo S/M, decompor agrupadores antes do Build.

**Gate E01:** owner review + G2/evidências da etapa, bloqueios resolvidos antes de avançar.

## M1-E02

### [ ] M1-T05 — Criar esqueleto Spring Boot

- Dependências: M1-T02, M1-T04
- Aceite: Maven Wrapper fixado, app mínimo inicia e liveness não revela dados; teste JUnit verde.
- Verificação futura: ./mvnw verify; teste HTTP liveness.
- Superfície: services/backend/pom.xml, wrapper e app/test — scaffold em lote separado
- Estado: NOT RUN; tamanho alvo S/M, decompor agrupadores antes do Build.

### [ ] M1-T06 — Preparar PostgreSQL local

- Dependências: M1-T05
- Aceite: Compose isolado com usuário não-superuser, volume local, env example sem valores reais; DB não acessível externamente por padrão.
- Verificação futura: docker compose config --quiet; teste conexão isolada e secret scan.
- Superfície: infra/compose.yaml, .env.example, .gitignore, docs/INFRA.md
- Estado: NOT RUN; tamanho alvo S/M, decompor agrupadores antes do Build.

**Checkpoint:** revisar últimas fatias, executar checks canônicos aplicáveis, ler evidências e registrar aprovação/bloqueio.

### [ ] M1-T07 — Validar Flyway e readiness

- Dependências: M1-T06
- Aceite: Migração fresh/upgrade em Testcontainers; DB indisponível readiness falha e liveness segue; recuperação sem dados perdidos.
- Verificação futura: ./mvnw verify (Testcontainers e readiness); logs sanitizados.
- Superfície: services/backend/src/main/resources/application.yml, db/migration/, src/test/ (dividir por migração)
- Estado: NOT RUN; tamanho alvo S/M, decompor agrupadores antes do Build.

### [ ] M1-T08 — Validar contrato OpenAPI e limites modulares

- Dependências: M1-T07
- Aceite: Validador 3.1 fixado; matriz ativo/futuro; erros consistentes e fronteiras sem ciclos; nenhum endpoint futuro anunciado como implementado.
- Verificação futura: Lint/diff OpenAPI, teste estrutural Spring Modulith ou ArchUnit, teste contrato health.
- Superfície: docs/contracts/openapi.yaml, docs/contracts/README.md, services/backend/src/test/, workflow de checks
- Estado: NOT RUN; tamanho alvo S/M, decompor agrupadores antes do Build.

**Gate E02:** owner review + G2/evidências da etapa, bloqueios resolvidos antes de avançar.

## M1-E03

### [ ] M1-T09 — Arquivar referência V0.4 candidata

- Dependências: M1-T02
- Aceite: Wireframe e fonte/capturas autorizadas versionados; aprovação visual registrada; sem assets de terceiros não licenciados.
- Verificação futura: Abrir capturas, comparar hierarquia, overlays, ícones e cores com referência; gate V.
- Superfície: docs/visual/BASELINE-V04.md, docs/visual/ (assets autorizados), docs/DESIGN-SYSTEM.md
- Estado: NOT RUN; tamanho alvo S/M, decompor agrupadores antes do Build.

**Checkpoint:** revisar últimas fatias, executar checks canônicos aplicáveis, ler evidências e registrar aprovação/bloqueio.

### [ ] M1-T10 — Criar scaffold Flutter

- Dependências: M1-T04, M1-T09
- Aceite: Versões fixas, projeto iOS/Android com nome GGOT.club, IDs aprovados, nenhuma credencial, app mínimo testável.
- Verificação futura: flutter analyze; flutter test; build nativo somente após autorização.
- Superfície: apps/mobile/ (scaffold gerado; separar diffs de configs e fontes)
- Estado: NOT RUN; tamanho alvo S/M, decompor agrupadores antes do Build.

### [ ] M1-T11 — Implementar primitives de design

- Dependências: M1-T10
- Aceite: Tokens e controles redondos consistentes, contraste medido, targets 44pt/48dp, ícones acessíveis, reduced motion.
- Verificação futura: Flutter widget/semantics/golden tests com baseline aprovada.
- Superfície: apps/mobile/lib/design_system/, apps/mobile/test/design_system/ (separar componentes)
- Estado: NOT RUN; tamanho alvo S/M, decompor agrupadores antes do Build.

### [ ] M1-T12 — Compor shell e estados

- Dependências: M1-T08, M1-T11
- Aceite: Navegação sem rótulos visuais, canal contextual e overlay; estados loading/empty/error/offline, safe area e teclado; demo não disponível em release.
- Verificação futura: flutter analyze/test, smoke de navegação, texto 200%, screenshots.
- Superfície: apps/mobile/lib/app/, apps/mobile/lib/features/shell/, apps/mobile/test/shell/
- Estado: NOT RUN; tamanho alvo S/M, decompor agrupadores antes do Build.

**Checkpoint:** revisar últimas fatias, executar checks canônicos aplicáveis, ler evidências e registrar aprovação/bloqueio.

### [ ] M1-T13 — Conectar health e estado de rede

- Dependências: M1-T12
- Aceite: Shell consulta apenas health/estado suportado; timeout/retry controlados; nenhum fake sucesso, secrets ou rotas futuras.
- Verificação futura: Teste cliente HTTP com fixture e teste de integração local API/DB.
- Superfície: apps/mobile/lib/core/network/, apps/mobile/lib/features/shell/, apps/mobile/test/
- Estado: NOT RUN; tamanho alvo S/M, decompor agrupadores antes do Build.

### [ ] M1-T14 — Preparar device lab e smoke bootstrap

- Dependências: M1-T13
- Aceite: Preflight sem FAIL, smoke iOS/Android com fixtures, artefatos públicos sanitizados; autorização de cada build aplicável.
- Verificação futura: e2e_preflight.py; maestro smoke por plataforma; capturas abertas; Flutter checks.
- Superfície: maestro/flows/smoke.yaml, .github/workflows/ (manual), docs/qa/
- Estado: NOT RUN; tamanho alvo S/M, decompor agrupadores antes do Build.

**Gate E03:** owner review + G2/evidências da etapa, bloqueios resolvidos antes de avançar.

## M1-E04

**STOP — Gate Bootstrap:** B01–B08 comprovados, revisão do shell e aprovação separada da especificação Identity, sem execução implícita.

### [ ] M1-T15 — Validar spec e prova OIDC

- Dependências: M1-T14
- Aceite: Gate I explícito; IdP de teste com PKCE, issuer/aud/alg/exp, sid verificável, refresh rotation, recovery/MFA demonstrados; não contratar provedor.
- Verificação futura: Revisão ADR-004, threat model e testes negativos em sandbox; sem produção.
- Superfície: docs/specs/SPEC-identity.md, docs/adr/004-identity.md, docs/ACCESS-LIFECYCLE.md
- Estado: NOT RUN; tamanho alvo S/M, decompor agrupadores antes do Build.

### [ ] M1-T16 — Fatia login e conta local

- Dependências: M1-T15
- Aceite: Login pelo navegador do SO + PKCE/state/nonce; identidade vinculada a issuer/subject, sessão local verificável, primeiro /me; token em vault.
- Verificação futura: Integração DB + Flutter; token inválido/expirado/replay, re-login, sem logs sensíveis.
- Superfície: backend identity migration/service/controller/test + mobile identity login/test (dividir em subfatias de contrato)
- Estado: NOT RUN; tamanho alvo S/M, decompor agrupadores antes do Build.

### [ ] M1-T17 — Fatia logout e revogação

- Dependências: M1-T16
- Aceite: Logout local/global imediatamente nega token ainda válido; refresh revoke recuperável; cache e vault limpos por conta.
- Verificação futura: Dois dispositivos, token antigo, timeout de provedor, app resume, retry idempotente.
- Superfície: backend identity session/service/test, mobile identity/session/test (subfatias)
- Estado: NOT RUN; tamanho alvo S/M, decompor agrupadores antes do Build.

**Checkpoint:** revisar últimas fatias, executar checks canônicos aplicáveis, ler evidências e registrar aprovação/bloqueio.

**Gate E04:** owner review + G2/evidências da etapa, bloqueios resolvidos antes de avançar.

## M1-E05

### [ ] M1-T18 — Fatia perfil pessoal

- Dependências: M1-T17
- Aceite: Leitura e edição de handle/bio/visibilidade; unicidade normalizada e versão ETag; sem upload real de avatar.
- Verificação futura: Integração A/B, Unicode, colisão concorrente, stale ETag, preservar rascunho.
- Superfície: backend identity/profile + mobile profile/test (subfatias)
- Estado: NOT RUN; tamanho alvo S/M, decompor agrupadores antes do Build.

### [ ] M1-T19 — Política de acesso e relações

- Dependências: M1-T18
- Aceite: Matriz deny-by-default; follows/blocks e visibilidade com prioridade correta; bloqueio remove relações e não restaura ao desbloquear; sem feed.
- Verificação futura: Testes matriz A/B, conta privada/suspensa, pendente, bloqueio bilateral, consulta/listagem e deep link.
- Superfície: backend identity/access, relations, integration tests (subfatias); mobile settings/test se aprovado
- Estado: NOT RUN; tamanho alvo S/M, decompor agrupadores antes do Build.

**Gate E05:** owner review + G2/evidências da etapa, bloqueios resolvidos antes de avançar.

## M1-E06

### [ ] M1-T20 — Fatia exportação

- Dependências: M1-T19
- Aceite: Pedido autenticado, job durável, arquivo/artefato privado e expirável; somente dados próprios; status e download autorizados.
- Verificação futura: Teste retry, outro usuário, expiração, falha de job e saneamento.
- Superfície: backend identity/export + contratos e mobile account/test (subfatias)
- Estado: NOT RUN; tamanho alvo S/M, decompor agrupadores antes do Build.

**Checkpoint:** revisar últimas fatias, executar checks canônicos aplicáveis, ler evidências e registrar aprovação/bloqueio.

### [ ] M1-T21 — Fatia exclusão e revogação atômica

- Dependências: M1-T19
- Aceite: Reautenticação, idempotência, DELETING bloqueia login/leitura/mutação; recibo opaco de status; sem retenção final não aprovada.
- Verificação futura: Teste paralelo/retry, token antigo, novo login, conta invisível, receipt inválido/rate limit.
- Superfície: backend identity/deletion + contrato + mobile account/test (subfatias)
- Estado: NOT RUN; tamanho alvo S/M, decompor agrupadores antes do Build.

### [ ] M1-T22 — Expurgo recuperável e restore

- Dependências: M1-T20, M1-T21
- Aceite: Job/acks idempotentes apenas para módulos existentes; falha parcial não conclui; tombstone e restore ledger aplicados antes de servir tráfego, regras de retenção aprovadas.
- Verificação futura: Falha parcial e reprocessamento, restore em DB isolado, verificação de PII e export expirado.
- Superfície: backend identity/jobs, migrations, testcontainers, runbook (subfatias)
- Estado: NOT RUN; tamanho alvo S/M, decompor agrupadores antes do Build.

**Checkpoint:** revisar últimas fatias, executar checks canônicos aplicáveis, ler evidências e registrar aprovação/bloqueio.

**Gate E06:** owner review + G2/evidências da etapa, bloqueios resolvidos antes de avançar.

## M1-E07

### [ ] M1-T23 — QA integrado de identidade

- Dependências: M1-T22
- Aceite: Fluxo cadastro/login → perfil → logout global → exportação/exclusão em fixtures; nenhum P0/P1 aberto; sem regressão shell.
- Verificação futura: JUnit/Testcontainers, Flutter test, Maestro iOS/Android autorizados; A/B e logs.
- Superfície: maestro/flows/identity*, docs/qa/, suites de regressão
- Estado: NOT RUN; tamanho alvo S/M, decompor agrupadores antes do Build.

### [ ] M1-T24 — Auditar qualidade visual e segurança

- Dependências: M1-T23
- Aceite: Capturas lidas por matriz; VoiceOver/TalkBack, 200%, offline/online, teclado, haptic e motion; dependências/secret scan, baseline performance; físico separado.
- Verificação futura: QA visual, testes acessibilidade, medição p95 e frame/memória, auditoria de artefatos.
- Superfície: docs/qa/, docs/SECURITY.md, docs/QA.md
- Estado: NOT RUN; tamanho alvo S/M, decompor agrupadores antes do Build.

### [ ] M1-T25 — Encerrar M1 com evidências

- Dependências: M1-T24
- Aceite: G2 com SHA/comandos/artefatos, CI real se publicado, riscos e bloqueios registrados, README/changelog/handoff atualizados; não liberar M2 sem gate.
- Verificação futura: Revisão diff, checks canônicos, inspeção das evidências; owner review.
- Superfície: README.md, CHANGELOG.md, docs/HANDOFF.md, docs/qa/
- Estado: NOT RUN; tamanho alvo S/M, decompor agrupadores antes do Build.

**Checkpoint:** revisar últimas fatias, executar checks canônicos aplicáveis, ler evidências e registrar aprovação/bloqueio.

**Gate E07:** G2 completo; M1 não é release. Nenhuma tarefa marcada como feita nesta entrega.

## Atualização de governança — 10/12/2026
Plano e backlog aprovados, sem autorização de execução. Esta lista permanece como snapshot de especificação, não tracker vivo. As 25 tarefas estão em [#4](https://github.com/lucasouzadev/GGOT/issues/4), com IDs e dependências preservados. Acompanhar progresso exclusivamente nas issues #10–#34.
