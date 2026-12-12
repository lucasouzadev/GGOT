# M1 — Bootstrap & Identity | Plano técnico

Data: 2026-12-10 · Status: PROPOSED — planejamento autorizado; execução não autorizada.
Repositório: https://github.com/lucasouzadev/GGOT (público), main observado em `5941077cd8d0a8cb9419db8abfdf9819a90c392f99c36bf262e2082d36446e28`. README inicial; buscas de PRs abertas sem resultado; AGENTS, HANDOFF e tasks não encontrados no remoto. Revalidar estado antes de qualquer publicação.

## 1. Objetivo e fronteiras
Entregar, futuramente, uma base reproduzível, API Spring Boot com PostgreSQL, shell mobile Flutter V0.4 e fluxo de identidade local/teste completo. Escopo bootstrap aprovado em 10/12/2026: mapa, Java, Spring Boot, Flutter, PostgreSQL, repo público. Identity é uma trilha **proposta**, com aprovação separada da spec, do plano e das decisões de segurança antes de implementá-la. Não aprova release, conta pública, aquisição de domínio, credenciais, provedores pagos ou alterações no GitHub. Este plano não instala nem implementa nada.

Produto: preservar GGOT.club, estética blog dos anos 2000, navegação somente ícones com semântica, ações sobrepostas arredondadas, cores dessaturadas, conteúdo claro. Não adicionar feed, catálogo, listas, votos, notificações reais, upload de mídia ou telas falsas de recursos futuros em builds de distribuição. Shell de demonstração local isolado de release. Sem microsserviços, Kafka, Redis, Kubernetes ou integração real IGDB em M1.

## 2. Referências
[Decisões](../docs/DECISIONS.md), [mapa](../docs/MODULE-MAP.md), [spec bootstrap](../docs/specs/SPEC-bootstrap.md), [spec identity](../docs/specs/SPEC-identity.md), [contrato](../docs/CONTRACT-RULES.md), [OpenAPI](../docs/contracts/openapi.yaml), [ciclo de vida](../docs/ACCESS-LIFECYCLE.md), [visual](../docs/visual/BASELINE-V04.md), [infra](../docs/INFRA.md), [QA](../docs/QA.md). O contrato M0.1 tem operações futuras: publicar matriz de operações implementadas; não simular endpoints inexistentes. OpenAPI integral ainda não validado.

## 3. Estrutura futura (proposta, sem arquivos de aplicação nesta entrega)
- `services/backend/`: Maven Wrapper, Spring Boot; pacotes por domínio; DTOs independentes das entidades; migrations Flyway em resources/db/migration; JUnit e Testcontainers em src/test. Identidade é dona de contas, perfil, sessão, follows/blocks e política; não criar módulos vazios.
- `apps/mobile/`: Flutter/Dart; app shell, tokens e componentes em lib/design_system, identidade em lib/features/identity; interfaces de API, estado e secure storage; test e integration_test; ios/android. Não introduzir Drift sem caso de cache justificado.
- `infra/`: Compose local, configuração de exemplo sem segredos; DB e IdP de teste isolados.
- `docs/contracts/`: OpenAPI como contrato, fixtures sintéticas, matriz de operações suportadas; não publicar documentação sensível.
- `maestro/flows/`: smoke e fluxos por plataforma, IDs de acessibilidade estáveis.
- `.github/workflows/`: checks secret-free e workflows manuais de device lab; ambientes protegidos para signing/deploy futuro.
- `tasks/`, `docs/qa/`, `docs/adr/`, `AGENTS.md`: decisões, tarefas, evidência e governança.

## 4. Sequência por dependências
M1-E01 governança → E02 API/DB e contrato → E03 shell V0.4 → gate Bootstrap → E04 Identity login/sessão → E05 perfil e política → E06 ciclo de vida → E07 verificação. E02 e E03 podem avançar em paralelo depois de E01 e contrato/fixtures acordados; não editar mesmos arquivos nem acoplar à API ainda inexistente. Depois de E04, cada fatia de Identity cobre DB/API/mobile e testes, não uma implementação horizontal de todas as tabelas. A sequência exata e IDs estão em [todo](todo.md). Ações de configuração que geram muitos arquivos devem ser partidas em subpassos revisáveis; não ampliar escopo por conveniência.

## 5. QUALITY-G1 (planejamento; G1 de execução BLOCKED)
| Superfície | Estados / risco | Teste de aceite definido antes do código |
|---|---|---|
| Git/Agent Kit | repo público, hooks duplicados, supply chain | pin completo e dry-run, manifest, proteção main e sem segredos |
| API/DB | liveness ≠ readiness, DB down, migração falha, logs | teste Postgres real: fresh/upgrade, indisponibilidade e recuperação; não expor config |
| OpenAPI | versões, ETags, erros, idempotência | validar integral 3.1; lint/diff e contrato para endpoints ativos; rejeitar referência quebrada |
| Shell mobile | loading/vazio/erro/retry/offline/sucesso, back, deep link, resume | widget/semantics e Maestro smoke iOS e Android, screenshots lidas; teclado e safe areas |
| OIDC (gate separado) | state/nonce, issuer/aud/alg/exp, replay, refresh, recuperação | navegador do SO, PKCE S256, teste token inválido e antigo, dois dispositivos, MFA/recovery do provedor |
| Perfil/acesso | A/B, Unicode, handle concorrente, bloqueio bilateral, ETag | integração real, matriz de acesso e consultas filtradas, 404 sem vazamento, conflito UI preserva rascunho |
| Exportação/deleção | revogação imediata, job parcial, retry, backup/restore | pedidos idempotentes, expurgo por módulo, recibo opaco, restore aplica ledger antes de tráfego |
| CI/entrega | artefato público, PR de fork, custos, permissões | secret-free PR; workflow_dispatch para builds e segredos; mínimo privilégio, SHA das actions; fixture sintética |

Contrato visual: tokens e wireframe existentes são baseline documental, não equivalência pixel a pixel. Reconstituir a V0.4 como referência candidata sem copiar material protegido; aprovação explícita e screenshots antes de congelar goldens. Tamanho mínimo de toque 44pt iOS / 48dp Android; contraste texto 4.5:1, controles 3:1, labels acessíveis mesmo sem rótulo visual; overlay não cobre última linha, teclado ou área de toque; texto a 200%, reduced motion, foco, haptics discretos respeitando preferências. Tema claro mesmo com SO escuro; suportar pt-BR, Unicode e textos longos.

Matriz: web de referência 320/390/768/1024/1440 px somente se referência web for construída; iOS pequeno/atual/tablet, Android pequeno/atual/tablet, mínimo e atual a definir; orientação conforme suporte aprovado, safe area, teclado, background/resume, offline/online, VoiceOver/TalkBack. Nomear evidência `rota-estado-plataforma-largura-escala`. QA físico separado de simulador. Sem aprovação visual até baseline válida.

Riscos P1: autorização e privacidade (deny by default), revogação, deleção/restauração, contratos incompletos, licenciamento/baseline. P2: CI macOS e custo, versão SDK, colisão de identificadores, desempenho. Risco de regressão visual bloqueia aceite do shell. P0/P1 de segurança sem release. Sem credenciais reais e dados pessoais em CI; dados sintéticos exclusivos. Sem promessa de performance: metas propostas de p95 API interna <400 ms a 20 req/s, medir cenário e hardware; registrar memória, tempo de resposta e scroll no dispositivo; só fixar orçamento após baseline. Rollback futuro por commit/artefato anterior, schema expand/contract e compatibilidade; sem rollback destrutivo do banco. Nenhum deploy ou versão de loja em M1 sem nova aprovação.

## 6. Comandos candidatos e evidência futura
Todos os comandos abaixo são propostas, **NOT RUN**. Caminhos precisam existir; pin e compatibilidade de versões confirmados por documentação oficial antes da execução. Usar CI sem segredo e banco efêmero.

| Verificação | Comando candidato (da raiz, salvo indicação) |
|---|---|
| Pré-requisitos | `java -version`; `flutter --version`; `flutter doctor -v`; `docker compose version` |
| Kit | checkout em SHA aprovado; `python3 <checkout-kit>/skills/agent-kit/scripts/install.py . --dry-run` |
| Backend | `cd services/backend && ./mvnw verify` (integração real no lifecycle a configurar) |
| DB local | `docker compose -f infra/compose.yaml config --quiet`; `docker compose -f infra/compose.yaml up -d postgres` (somente local autorizado) |
| Flutter | `cd apps/mobile && flutter analyze && flutter test` |
| Contrato | selecionar e fixar validador OpenAPI 3.1 e comando reproduzível; adicionar ao CI |
| Device lab | `python3 .claude/agent-kit/e2e_preflight.py --flows maestro/flows`; `maestro test maestro/flows/smoke.yaml` (depois de build autorizado, app instalado e ambiente isolado) |
| Android | `cd apps/mobile && flutter build apk --debug` (execução autorizada) |
| iOS | `cd apps/mobile && flutter build ios --simulator` (macOS, execução autorizada) |

G2 por tarefa: revisão diff, testes focados + canônicos, evidências com SHA/ambiente/comando/artefato/resultado, classificação P0-P3, screenshots abertas, CI observado se publicado; máximo duas tentativas de self-heal por causa, nunca enfraquecer teste. Registrar NOT RUN/BLOCKED e causa. Checkpoints a cada 2–3 tarefas e gates por etapa. Nenhuma atividade de execução agora.

## 7. Decisões antes de executar
- Gate P: aprovar este plano e backlog e autorizar separadamente publicação documental no repositório público. Não executar código só por aprovar plano.
- Gate B: antes de cada fatia bootstrap, aprovação de execução e G1; pin exato do Agent Kit e dependências, JDK 21 como recomendação, SO mínimo, IDs de pacote (proposta `club.ggot.app`, verificar), licença do código e dos assets (repo público não implica licença OSS), estrutura monorepo e estratégia CI. Não aceitar termos/contratar nada automaticamente.
- Gate V: validar baseline visual candidata antes de concluir shell; arquivos autorizados e goldens reproduzíveis; nome literal GGOT.club. O wireframe atual não é o protótipo original.
- Gate I: validar spec Identity e ADR de OIDC, identidade de sessão verificável, logout local imediato, recuperação e MFA, claims, token vault, política de visibilidade, retenção/idade; selecionar IdP local/teste com evidência de compatibilidade. Provedor de produção, região e preço continuam pendentes. Sem autenticação caseira, sem aceitar JWT sem revogação local.
- Gate R: antes de qualquer acesso público, validar privacidade/LGPD, idade/menores, direitos de imagens, termos, moderação, restore e evidências de segurança; sem stores/deploy em M1. Regulamento Awards fica M5.

## 8. Entrega e critérios de saída
Bootstrap: B01–B08 do gate de entrada, API liveness/readiness com Postgres real, shell V0.4 com estados testados em iOS/Android, kit pin e checks seguros, contrato validado e README com comandos reais. Identity (se aprovado separadamente): login/logout (inclusive global e token antigo), perfil, autorização A/B, privacidade, exportação/deleção em ambiente sintético, falhas/retry, restauração controlada. Se houver bloqueio, não marcar M1 concluído. Todo o restante do roadmap preservado. Handoff em [HANDOFF](../docs/HANDOFF.md).

## Atualização de governança — 10/12/2026
Plano/backlog aprovados. Publicação documental em branch separada e PR autorizadas; código não autorizado. O acompanhamento de execução passa para [GitHub #4](https://github.com/lucasouzadev/GGOT/issues/4), issues #10–#34. O plano mantém escopo, dependências e gates. A transferência integral permanece pendente; consultar [integração](../docs/INTEGRACAO-DOCUMENTAL.md).
