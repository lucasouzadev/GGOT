# GGOT.club — Auditoria M0 / Agent Kit

Data: 2026-12-10. Modo Auditor / Architect. Resultado: REVISÃO NECESSÁRIA antes do bootstrap integral. Escopo somente documental, sem edição da baseline, sem provisionar ou publicar. Fonte: `GGOT.club-M0-documentacao.zip`, 21 Markdown, e Agent Kit em GitHub. A aprovação do usuário é para reavaliar, não para implementar as correções propostas.

## Top 5 riscos

1. P1 — autorização entre domínios e visibilidade indireta não possuem matriz normativa (A01).
2. P1 — revogação de sessão/exclusão de conta sem contrato de estados e orquestração (A02).
3. P1 — corrida entre exclusão, fechamento e snapshot de votos; contenção não quantificada (A03/A04).
4. P1 — escopo de primeira entrega grande e sem corte de beta (A05).
5. P1 — G1 incompleto: OpenAPI executável, mapa de módulos/specs e baseline visual ausentes (A06/A07).

Riscos de especificação, não vulnerabilidades demonstradas. P0 não constatado; segurança real não verificada. P1 impede aprovação integral de G1/release da fatia afetada, não impede elaborar documentação.

## Fonte e metodologia

Baseline original extraída em diretório de trabalho e lida integralmente. Verificação estática: 21 Markdown, 29 links relativos resolvidos, 0 quebrados. Sem checkout do repositório do produto; estado de branches, PRs e CI desconhecido. O handoff de 09/12 diz que nenhum repositório foi criado ou inspecionado naquela entrega. Não inferir estado atual de GitHub.

Agent Kit: https://github.com/lucasouzadev/agent-kit-skill . Referências efetivamente consultadas: TRACK (`73866765a9fbeb7bc714c7c1dfec5689f8a058de`), QUALITY-GATES (`7211986c8023a22a0a79b116c9818eb41d3fa59f`), fundamentals-audit (`2dd6fd0271d194b819db5af0afa0f24d4f07b301`), doubt-driven-development (`3e9e0e74e810a2dad08940bdb79678e12edcb69f`), code-review-and-quality, spec-driven-development, security-core, data-privacy, identity-session, ux-check, ci-device-lab, session-guide, intent-compiler, session-preflight, handoff. SHAs são de blobs dos arquivos, não uma versão instalada do kit. Sem hooks e sem revisor de contexto independente disponível; revisão adversarial manual degradada. Sem testes de código: pacote documental.

## 1. Integration — estágio 1

| ID / risco | Fonte (arquivo:linha) | Achado | Correção mínima proposta | Prova futura |
|---|---|---|---|---|
| A06 P1 | docs/API.md:3,63–65; docs/QA.md:7–22; docs/ROADMAP.md:19–21 | Contratos textuais e matriz não são artefatos executáveis; não há comandos reais ou specs por módulo. | Mapa de dependências aprovado; OpenAPI validável para cada fatia; fixtures; comandos Maven/Flutter fixados no bootstrap. | Lint/diff OpenAPI, contract test com API real, Maven verify e Flutter test/analyze. |
| A08 P2 | docs/QA.md:14,28–34; docs/INFRA.md:38–40 | 20 req/s gerais e 50 reenvios de voto não definem capacidade da janela GOTY. | Definir perfil de carga, baseline, duração, distribuição de writes, p95/p99 e orçamento de erro por fluxo. | Carga com Postgres real, concorrência e leitura de métricas de lock; não usar produção. |
| A09 P2 | docs/QA.md:22; docs/INFRA.md:32–36 | Maestro opcional; matriz de device lab e gatilhos de assinatura ainda não explícitos. | PR CI sem segredos; workflow_dispatch para pipelines com segredos/builds segundo ci-device-lab; preflight, smoke, suite; Maestro como proposta a aprovar. | CI de cada plataforma, screenshots abertas, evidências de build e E2E; dispositivos físicos antes do release. |

Classificação de integração: cadastro/login, catálogo, coleção, listas, feed, votação, bloqueio, exportação/exclusão e upload = nenhum teste executável neste pacote; ferramentas propostas não significam mocks existentes. NOT RUN; QA nativo BLOCKED pela ausência de binário/dispositivos. Nenhum comando de aplicação existe ainda.

## 2. Client trust — estágio 2

| ID / risco | Fonte | Achado | Correção mínima proposta | Prova futura |
|---|---|---|---|---|
| A01 P1 | docs/PRODUCT.md:26,29–31; docs/ARCHITECTURE.md:35–40,48; docs/SECURITY.md:9,14 | Controles previstos, mas precedência perfil/seguidor/conteúdo/bloqueio e leitura anônima não definida formalmente; posts derivados, mídia assinada, links, contadores e notificações podem exigir mesma política. | Matriz viewer × owner × relação × visibilidade × recurso; identity possui política de acesso e blocks, módulos consultam contrato; revalidar na leitura e emissão de mídia; explicitar janela residual de URL/cache. | A/B: público→privado, unfollow, block, deleção, notificações antigas, saved list, mídia, logout e deep link; negar quando em dúvida. |
| A02 P1 | docs/SECURITY.md:10,22,26–28; docs/API.md:15,41; docs/DATA-MODEL.md:7,40 | JWT validado localmente não garante revogação imediata no logout; estados de conta, recuperação e exclusão não definidos. | ADR OIDC: issuer, aud, PKCE, refresh rotation, MFA/passkey quando suportado, estratégia de revogação (denylist/session version/introspection conforme fornecedor), bloqueio local de conta DELETING/DELETED; job idempotente, prevenção de recriação por token antigo; fluxo de exportação/remoção com reautenticação e política de retenção. | Token válido antes/depois de logout e exclusão, login em dois dispositivos, recuperação sem bypass, expurgo + restore sem ressuscitar conta. |
| A10 P2 | docs/SECURITY.md:24–36; docs/PRODUCT.md:19–22 | Moderação e LGPD previstas, mas políticas etárias, SLAs de atendimento, inventário de dados e fluxo de recurso não fechados. | Definir responsável e operação; matriz finalidade/base/retenção/destino; revisão jurídica e loja antes de cadastro público; termos e denúncias. | Exercício de denúncia/remoção/recurso e deleção, matriz assinada; revisão atual de regras legais/lojas. |

Não há evidência de segredo exposto, tabela acessível ao cliente ou BOLA real; somente controles planejados. Não adicionar uma camada de BaaS para transferir regras Java.

## 3. Race — estágio 3

| ID / risco | Fonte | Achado | Correção mínima proposta | Prova futura |
|---|---|---|---|---|
| A03 P1 | docs/DATA-MODEL.md:38–40; docs/SECURITY.md:26–28 | Voto e fechamento compartilham lock de edição (bom), mas deleção de conta e momento de congelar snapshot não compartilham regra explícita. Entre CLOSED e PUBLISHED há ambiguidade de exclusão. | Fixar cutoff de elegibilidade no fechamento; transação de freeze/snapshot coerente; deleção que altera voto aberto usa mesmo protocolo e ordenamento; após cutoff preservar apenas agregados conforme regra aprovada; definir crash/retry e reprocessamento. | Duas conexões reais: voto × exclusão × fechamento; snapshot inclui zero e empate; depois do cutoff não muda, salvo revisão auditada. |
| A04 P1 | docs/DATA-MODEL.md:38; docs/INFRA.md:40 | FOR UPDATE na edição serializa todo voto daquela edição; pode ser suficiente ou gargalo, não medido. | Manter baseline simples, definir SLO de votação e medir; se falhar, ADR de lock compartilhado/exclusivo ou granularidade alternativa com mesma garantia. | Carga paralela, lock wait, p95/p99, timeout; não aceitar voto tardio. |
| A11 P2 | docs/DATA-MODEL.md:37; docs/API.md:9,19,23,53 | If-Match e versão propostos, mas sem precondição de criação, 428 quando exigido e protocolo completo de conflito. | Definir PUT de criação/atualização, ETag forte, 412 desatualizado, 428 se ausente nas operações que exigem condição, retry da mesma intenção e UX de conflito. | Duas edições paralelas de lista/progresso; nenhum lost update e nenhum post duplicado. |

A unicidade de votos e FK categoria-candidato já estão presentes. Não reportar como lacuna. Race não reproduzida: hipóteses documentais, não bugs confirmados.

## 4. Idempotency — estágio 4

| ID / risco | Fonte | Achado | Correção mínima proposta | Prova futura |
|---|---|---|---|---|
| A12 P2 | docs/API.md:9; docs/DATA-MODEL.md:32–33,37; docs/ARCHITECTURE.md:47–48 | Chave, hash e unique já definidos; falta contrato de atomicidade chave+efeito+resultado, replay após perda de resposta, lease e consumo idempotente da outbox. | Efeito local e registro da chave na mesma transação; resposta persistida ou reconstrução autorizada; TTL alinhado a retry; outbox at-least-once, unique event/consumer, lease recuperável, dead-letter e retry controlado. Revalidar visibilidade antes de devolver replay. | Reenviar mesmo POST antes/depois de timeout, payload diferente, crash entre commit e resposta, consumidor duplicado e lease expirado. |

Webhooks e pagamentos N/A no MVP atual; se introduzidos, exigir assinatura raw, deduplicação e testes específicos. Não prometer exactly-once em efeitos externos.

## 5. Separation — estágio 5

| ID / risco | Fonte | Achado | Correção mínima proposta | Prova futura |
|---|---|---|---|---|
| A05 P1 | docs/PRODUCT.md:11–22,33–39; docs/ROADMAP.md:7–17 | Escopo coerente para visão de longo prazo, excessivo como primeira validação pública. Awards é diferencial mas aparece só no M5. | Manter roadmap completo, criar cortes alpha privada (identidade, coleção, diário/lista simples), beta social (feed, seguir, curtir, comentar + moderação e privacidade), temporada GOTY (votação real após gates). Ranking/tier, notificações sofisticadas e customização podem entrar depois conforme aprovação. Campanha pessoal de favoritos antecipada não equivale a votação real. | Teste de usuários e ativação, critérios de saída por release; nenhuma fase pública sem controles de segurança. |
| A13 P2 | docs/ARCHITECTURE.md:26–42; docs/DATA-MODEL.md:17–19 | Identity define política e social possui blocks na tabela de módulos/entidades; dono de bloqueio/follows e exclusão transversal ainda ambíguo. Diário histórico e favoritos não têm modelo/endpoint explícito (PRODUCT:17,27; ROADMAP:10). | Escolher dono único de blocks/follows/política (recomendo identity/access graph), definir interfaces e eventos com direção de dependências; definir histórico/diário desvinculado de remoção de coleção quando previsto, favoritos e API; não inventar replays completos. | Teste de dependências sem ciclos; contrato e teste de remoção de UserGame que preserva diário conforme visibilidade. |
| A07 P1 | docs/HANDOFF.md:7; docs/DESIGN-SYSTEM.md:23–34 | V0.4 está em chat, sem arquivo executável/screenshot dourado no pacote. Tokens não garantem fidelidade, contraste ou overlay. | Arquivar referência V0.4 e telas, com nome GGOT.club; golden por rota, estados e overlay; teste de contraste nos gradientes; acessibilidade com 200% e safe areas. | Capturas aprovadas em iOS/Android, teclado, VoiceOver/TalkBack, toque e retorno; não copiar ativos externos. |
| A14 P2 | docs/ARCHITECTURE.md:46,73; docs/adr/003-catalog.md:10–16 | IGDB é candidato; licença, regras de cache/atribuição, mídia e cobertura ainda abertas. | Adapter com fixtures e política de cache configurável; verificar condições atuais e obter aprovação antes de uso público. | Teste de dedup por origem, 429/503, fallback parcial; evidência de direito de uso. |
| A15 P2 | docs/INFRA.md:5,38–48; docs/DECISIONS.md:18–22 | RPO 24h proposto pode perder votos recentes e conflitar com histórico definitivo; fornecedores, custos e recuperação não fechados. | Separar SLO/RPO/RTO de temporada; avaliar PITR e redundância conforme orçamento; plano de incidente e regulamento sobre janela/recuperação. | Restore isolado e comparação de snapshot/contagem, orçamento aprovado, alerta de backup testado. |
| A16 P2 | AGENTS.md:5–17,19–25; docs/HANDOFF.md:3,9–13 | Kit só referenciado; regras de pipeline com segredos e handoff/evidências não materializadas. | No bootstrap, fixar release/commit aprovado, dry-run, instalar perfil adequado, evitar hooks duplicados, conciliar AGENTS e gates, registrar manifests. | Estado git/PR verificado, hooks ou NO-HOOKS manual, CI real e handoff. |
| A17 P3 | docs/ARCHITECTURE.md:11–12; docs/API.md:3 | Prefixo `/v1` no diagrama vs `/api/v1` no contrato. | Canonizar `/api/v1` no contrato e diagrama. | OpenAPI e testes de rota coincidentes. |

Sem código para identificar arquivos longos ou medir acoplamento real. Não propor refatoração de aplicação inexistente.

## Recomendações de stack (não aprovadas)

Preservar Java obrigatório. Java 21 + Spring Boot + PostgreSQL + Flyway, monólito modular, Maven Wrapper, Testcontainers; Flutter para iOS/Android sujeito a aprovação, prova de UX e versões suportadas no bootstrap. Sem Kafka, Redis, Kubernetes ou microsserviços sem necessidade medida. OIDC gerenciado é recomendação, não decisão de fornecedor. Um ambiente de desenvolvimento local com fixtures evita dependência de contratação. Drift/cache persistente somente após justificar offline e definir expurgo; votação online. Fixar versões e revisar documentação oficial na implementação. Não houve nova cotação ou revisão jurídica nesta auditoria.

## G1 de retomada — proposta, não implementação

Ordem: (1) revisar políticas de identidade/acesso e escopo, (2) mapa de módulos e ADRs + contrato de visual, (3) definir fatia de bootstrap sem fornecedor de produção, (4) aprovar spec da fatia, (5) só então plano de tarefas, implantação local e testes. Mapa mínimo: identity e catalog sem dependência de outros domínios; collection/curation/awards dependem de identity/catalog; social lê por contratos; notifications consome eventos; moderation opera interfaces; media depende de identity. Definir propriedade de access graph e processo de exclusão antes de congelar mapa.

Superfícies G1: app shell, autenticação, login/logout, perfil, health API, PostgreSQL, CI; estados loading/empty/error/success/offline; deep links, teclado, safe areas, texto 200%, sessão expirada, usuário A/B, Unicode, retry e compatibilidade. Matriz: telefones pequenos/atuais e tablets em cada SO aprovado, web 320/390/768/1024/1440 somente se for superfície web; tema claro aprovado, verificar comportamento em configuração escura do sistema, sem exigir tema escuro não definido; locale pt-BR. Release impact: nenhum deploy nesta auditoria, bootstrap local primeiro; staging e publicação só com aprovação.

## Evidências / handoff desta auditoria

- Boot: PASS para leitura dos 21 arquivos e Agent Kit; git state BLOCKED (repo produto não identificado nesta tarefa).
- G1: BLOCKED para implementação integral; achados e testes propostos registrados, decisões faltam.
- G2 documental: PASS para inspeção estática, links originais e relatório entregue; não equivale a QA do aplicativo.
- Integração/API, unit, E2E, carga, security scan: NOT RUN; ausência de código executável.
- Native runtime/físico: BLOCKED; nenhum binário/dispositivo validado.
- Revisão adversarial independente: BLOCKED; somente análise manual, sem subagente.
- Instalação kit, provisionamento, push, CI e deploy: N/A nesta auditoria; não houve alterações de projeto.
- Próximo passo: aprovação explícita de revisão documental M0, priorizando A01/A02/A03 e corte de MVP. Uma tarefa por causa, não uma PR gigante. Só sugerir ações Git após checar estado real. Preservar baseline original e registrar alterações em decisões/handoff quando autorizadas.
