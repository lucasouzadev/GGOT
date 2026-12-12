# QA e evidências de entrega

## Gates

G1 antes de implementar: brief, escopo, riscos, arquivos, contratos, testes de aceite e aprovação registrada. G2 antes de concluir: evidência por comando/artefato, regressão, segurança, UX e handoff. Estados: PASS, FAIL, BLOCKED, NOT RUN, N/A (motivo). Não usar PASS por inspeção quando teste exige execução. QA de documentação é distinto de QA de produto.

## Matriz automatizada

| Área | Casos mínimos | Ferramenta proposta |
|---|---|---|
| Domínio | Status, platina separada, regras lista, transições awards | JUnit |
| Persistência | Unicidade, FK, rollback, versões, migração upgrade | Testcontainers/Postgres |
| API | Contratos, cursor, erros, autorização, idempotência | Spring integration + OpenAPI |
| Concorrência | Mesmo voto 50x, troca simultânea, fechamento, retry após timeout | Teste de integração paralelo |
| Privacidade | Coleção privada, seguir pendente, bloqueio bilateral, cache após logout | Integração |
| Catálogo | Mock 429/503, timeout, resultados parciais, dedup, retry | WireMock ou equivalente |
| Mobile | Busca, filtros, progresso, voto, listas, comentários, estados erro/offline | Flutter unit/widget/integration_test |
| Acessibilidade | Semântica dos ícones, foco, texto 200%, contraste | Flutter semantics + revisão manual |
| Performance | p95, N+1, scroll, imagens, memória e cold start | k6/ equivalente + Flutter DevTools |
| Segurança | BOLA, tokens, uploads, abuso, dependências | Integração + scanner CI |

Usar `integration_test` para testes Flutter; Maestro é a ferramenta E2E proposta para ambas as plataformas, sujeita a aprovação no M1. Antes de builds/E2E usar `e2e-flow` do Agent Kit. Dados e contas de teste separados de produção.

## QA visual e físico

Emular dispositivos pequenos, intermediários e tablets. Matriz mínima: iOS 320/375/390 pt aproximados conforme dispositivo suportado, Android 360/411 dp, tablet 768+; testar SO mínimo e atual (versões a decidir no M1). No web de referência: 320, 390, 768, 1024, 1440 px. Abrir e ler screenshots, verificar scroll, safe area, teclado aberto, troca de abas, foco, sobreposição de CTA, texto 200%, redução de movimento e contraste. Testar VoiceOver/TalkBack, ações acessíveis sem rótulo visual, modo offline/online, rotação e background/foreground. Não declarar suporte a dispositivo físico sem teste físico. Mídia e arte não podem esconder informações essenciais. Não usar neon, dashboard, rótulos nas abas ou UI rígida como regressão visual.

## Smoke de beta

Cadastro/login → explorar → registrar jogo → atualizar estado/platina → criar lista → publicar → outra conta segue/curte/comenta → bloquear → verificar isolamento → votar/trocar voto → fechamento em edição de teste → consultar resultado → excluir conta. Edição de produção jamais usada para testes. Teste de recuperação de backup e rollback de aplicação antes de beta público. Registrar vídeo/screenshot e link CI por execução.

## Estado nesta entrega

Documentação: revisão de estrutura e links (ver HANDOFF). Código, build, testes unitários, integração, E2E, QA visual novo e testes físicos: NOT RUN — não há aplicação implementada neste pacote. Nenhuma aprovação de release.

## Gates M0.1

Ver [reconciliação](qa/M01-RECONCILIATION.md), [specs](specs/README.md) e [baseline](visual/BASELINE-V04.md). Antes da fatia: mapa e spec aprovados, G1, casos de teste e risco por fluxo. CI secret-free em PR; device lab autorizado workflow_dispatch; preflight, smoke, suíte Maestro nas duas plataformas, abrir capturas, relatório automatizado separado do físico. Testes de A/B, sessão revogada, exclusão/restore, ETag, idempotência/outbox, concorrência e carga de voto conforme contratos. Nenhum teste de app executado no M0.1. P0/P1 sem release; P0 não dispensável. Evidência com SHA, ambiente, comando, resultado, artefato e responsável por bloqueio.
