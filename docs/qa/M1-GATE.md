# GGOT.club — Gate de entrada M1: Bootstrap & Identity

Data: 10/12/2026 | Estado: PROPOSTA PARA APROVAÇÃO | Não autoriza código, build, instalação, criação de repo, deploy ou gastos.

## Origem e escopo
Pacote M0.1 (46 arquivos, ZIP íntegro; SHA-256 `e52b4a47345c9a590221c57f1467f5cfae461342fdf7cfa94e9ba54e9ea72999`). Referências internas: `AGENTS.md`, `docs/HANDOFF.md`, `docs/MODULE-MAP.md`, `docs/DECISIONS.md`, `docs/specs/SPEC-bootstrap.md`, `docs/specs/SPEC-identity.md`, `docs/ACCESS-LIFECYCLE.md`, `docs/INFRA.md`, `docs/QA.md`, `docs/ROADMAP.md`, `docs/visual/BASELINE-V04.md`.
Agent Kit consultado novamente: `skills/spec-driven-development/SKILL.md`, blob `db650427119c76ffa6257ff0dcf6a532fca543ea`; o TRACK e QUALITY-GATES consultados na revisão anterior permanecem referência. O blob não é pin de instalação do kit.
A aprovação de 10/12/2026 cobriu a revisão documental M0.1; o pedido de seguir ao próximo passo abre a validação M1, não aprova implicitamente ADRs ou execução.

## 1. Decisão de mapa (D18)
Preservar IDs e donos do mapa M0.1. Dependências abaixo são de contratos públicos, jamais repositories/entidades privadas.

| ID | Responsabilidade | Dependências |
|---|---|---|
| identity | Conta, perfil, sessões, follows/blocks e política | — |
| catalog | Jogos, plataformas, adapter de fornecedor | — |
| collection | Progresso, conquistas e histórico | identity, catalog |
| curation | Listas, tiers, favoritos e marcadores | identity, catalog |
| awards | Edição, candidato, voto e snapshot | identity, catalog |
| social | Diário, posts, comentários, likes, feed | identity, catalog, collection, curation; awards somente quando habilitado |
| notifications | Caixa de entrada e entrega | identity, eventos/contrato social |
| moderation | Denúncias e ações | identity, interfaces de alvos |
| media | Objetos e autorização | identity; contexto do dono fornecido na chamada |

Proposta de clarificação: social não depende de implementação ativa de awards no M4; contrato de evento opcional será introduzido ao M5, sem módulo vazio artificial. Eventos de expurgo coordenados por identity não criam dependência inversa. Moderação chama interfaces de alvos; alvos não importam moderação. Teste estrutural futuro exige ausência de ciclos e acessos privados. Ordem de produto: bootstrap/identity → catalog/collection → curation/diary → social/notifications/moderation → awards; media na primeira necessidade aprovada. O mapa não é autorização de implementação de todos os módulos.

## 2. Stack a aprovar (D06, D07, D09, D10, D21 — parcialmente)
Java 21 LTS, Spring Boot, monólito modular, Spring Security, PostgreSQL, Flyway, Maven Wrapper; Flutter/Dart, Riverpod, Dio; Drift somente quando houver persistência local justificada. Spring Modulith sujeito à compatibilidade e prova de fronteiras. REST/OpenAPI; Docker Compose para local; JUnit/Testcontainers; Flutter Test e Maestro; GitHub Actions e Agent Kit. OIDC gerenciado como direção, ambiente dev isolado inicialmente, sem provedor real selecionado. Versões exatas, SO mínimo, identificadores, repo, commit/release do kit e custos ainda não validados. Não se aprova IGDB/fornecedor/infra contratada/regulamento nesta decisão.

## 3. Escopo para validar o rascunho SPEC-bootstrap (M1, primeira fatia)
Objetivo: base local e CI reproduzível, API de saúde e shell mobile V0.4 navegável com dados sintéticos. Shell de teste não é MVP publicado; rotas futuras não terão botões enganosos em release. Sem autenticação real, catálogo, integração externa, feed ou votação. Usar contrato visual aprovado, mantendo GGOT.club, fundo claro, navegação de ícones acessíveis e overlays arredondados, dessaturados e sem neon. Baseline executável/goldens originais ainda ausentes; reconstrução candidata requer validação visual.

Aceite proposto (não executado):
- B01: checkout limpo + versões/wrappers fixos reproduzem ambiente local sem segredo real; README com comandos comprovados.
- B02: API liveness/readiness distinguem processo ativo de DB indisponível, sem expor detalhes sensíveis; integração com Postgres real.
- B03: Flyway fresh/upgrade de fixture, migrações verificáveis; rollback de aplicação compatível com schema.
- B04: contrato OpenAPI lint/validação integral e fronteiras de módulo verificadas; definir subconjunto implementado, sem fingir que os 35 endpoints já existem.
- B05: CI secret-free em PR; jobs que produzem builds mobile ou usam segredos apenas workflow_dispatch, execução autorizada conforme Agent Kit. Nenhum deploy.
- B06: shell em iOS e Android com navegação de demonstração, voltar, loading/empty/error/offline, teclado e safe areas; sem overflow, texto 200%, semântica de ícones e reduced motion. Capturas abertas e comparadas; sem PASS visual definitivo sem baseline aprovada.
- B07: Agent Kit fixado, dry-run revisado, sem hooks duplicados; AGENTS reconciliado, handoff e evidências G1/G2 registrados.
- B08: zero segredo em código, fixtures, logs ou app; dependências auditadas, permissões CI mínimas, actions por SHA.

Comandos candidatos, ainda não executáveis neste pacote: `cd services/backend && ./mvnw verify`; `cd apps/mobile && flutter analyze && flutter test`; após instalação do kit e autorização de build, `python3 .claude/agent-kit/e2e_preflight.py --flows maestro/flows` e `maestro test maestro/flows/smoke.yaml`. Fixar caminhos e comandos reais no plano; não alegar sucesso.

## 4. Identity: gate separado depois do bootstrap
Preservar `SPEC-identity.md` e `ACCESS-LIFECYCLE.md`. Primeiro login OIDC/PKCE em navegador do SO, sessão local revogável, perfil, isolamento A/B; validar token antigo e logout em dois dispositivos. Exportação/exclusão, bloqueios e relações devem ter testes antes de qualquer abertura pública; sequência por fatias da spec a aprovar. Fornecedor, claims de sessão, retenção, idade e MFA em aberto; nada de autenticação artesanal. Não autorizar Identity ao aprovar apenas bootstrap.

## 5. Decisões e gates
- Proprietário: aprovar mapa, stack recomendada e rascunho bootstrap (ou solicitar mudanças). Após aprovação registrada, elaborar plano/tarefas por fatia; nova autorização explícita antes de qualquer execução.
- Antes do código: definir local do repo e identificadores, SO mínimo, versões compatíveis, pin completo do kit, estratégia de golden e G1 da fatia. Infra pública, licenças, políticas legais e OIDC real podem ficar pendentes enquanto local usa fixtures, mas bloqueiam as respectivas integrações/releases.
- Evidências de hoje: leitura direta dos documentos e integridade ZIP PASS; revisão do gate documental realizada. OpenAPI integral NOT RUN; implementação/build/CI/testes NOT RUN; QA nativo/físico BLOCKED; repo/merge/deploy N/A neste gate; revisor independente não invocado.
- Entrega: este suplemento local, sem alterar pacote M0.1. Próxima sessão começa pela aprovação e, se concedida, plano da primeira fatia M1; não criar repo nem instalar kit sem autorização.

## Aprovação posterior
Mapa, escopo Bootstrap, Java/Spring Boot/Flutter/PostgreSQL, repo público e plano/backlog aprovados em 10/12/2026. Integração documental e issues autorizadas; não iniciar implementação.
