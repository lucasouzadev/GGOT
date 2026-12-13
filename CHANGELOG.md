# Changelog

## [0.1.0-docs] — 2026-12-09
- Nome GGOT.club e direção V0.4 Soft Retro.
- MVP, arquitetura Java, dados, contratos, infraestrutura, segurança, QA e governança documentados.
- Nenhuma aplicação implementada.

## M0.1 — 2026-12-10
- Revisão documental: acesso, sessões, exclusão, concorrência, voto e idempotência.
- Mapa, specs, OpenAPI parcial, baseline visual, matriz de achados e cortes de lançamento.

## M1 — planejamento — 2026-12-10
- Stack, mapa, Bootstrap e repositório público aprovados.
- Plano e backlog de 25 tarefas aprovados; execução não autorizada.

## M1-E00 — integração documental em andamento
- Roadmap, 8 marcos e 25 tarefas criados no GitHub Issues.
- Importação parcial dos documentos originais em branch separada. PR documental deve permanecer rascunho até completar 49 arquivos e validar referências.
- Nenhum código de aplicação, build, instalação, deploy ou merge.

## Retomada — M1-T01
- Estado reconciliado com o GitHub: PR #35 já mesclada; integração dos 49 originais permanece parcial.
- README bilíngue preparado na branch documental, com stack e status de planejamento.
- Manifesto e handoff atualizados; evidências e limites da checagem de links em docs/qa/M1-RETOMADA.md.
- Restam 41 originais; ZIP/patch indisponível nesta retomada. Nenhuma implementação, build, instalação, merge, release ou deploy realizado nesta fatia.

## M1-T01 — originais recebidos e integrados — 2026-12-12
- ZIP aprovado confirmado por SHA-256 e CRC; patch com 41 arquivos conferido contra o ZIP com LF.
- Importação sem alterações dos 41 documentos ausentes; todos os 49 caminhos do pacote agora presentes na branch documental.
- README, manifesto e handoff atualizados; adaptações anteriores preservadas e identificadas por hashes.
- OpenAPI 3.1.0 validado estaticamente: 35 operações, 331 referências internas; sem alegar API ativa ou cobertura completa do inventário.
- Evidências atuais em docs/qa/M1-INTEGRATION-EVIDENCE.md; relatórios anteriores permanecem históricos.
- Issue #10 aguarda revisão/aceite; próxima #11. Nenhuma implementação, build de aplicação, deploy, release ou merge desta entrega.

## M1-T02 — preparação de toolchain — 2026-12-12
- PR #37 confirmada mesclada; aceite e encerramento da #10 registrados, checkbox do M1 marcado e próxima tarefa #11 indicada nas issues.
- ADR-010 propõe versões com fontes oficiais e pin completo do Agent Kit; nenhuma ferramenta instalada.
- iOS 15+ e Android 7/API 24 aprovados; domínio ainda não confirmado e ID `club.ggot.app` mantido apenas como candidato.
- Java local falhou; Flutter/Docker/Maven não encontrados no PATH. Validação executável e disponibilidade de IDs pendentes; #11 não concluída.
- Sem implementação, builds, deploy, atribuição de licença, registro de domínio/IDs ou alterações na main nesta fatia.

## M1-T02 — aprovação da matriz — 2026-12-12
- Proprietário aprovou versões/pin da PR #38, já mesclada; D29 e ADR-010 atualizados sem alterar os valores aprovados.
- Preflight retificado: JDK 27.0.1.1 existente funciona quando chamado diretamente com o acesso necessário; a falha restrita anterior não prova instalação Java quebrada. Ubuntu existente não localizou a toolchain pelo PATH.
- #11 segue aberta: ambiente com versões aprovadas e identificação disponível ainda pendentes. Sem instalações, downloads, builds, código, mudança de sistema ou licença atribuída.

## M1-T02 — preflight remoto — 2026-12-12
- Proprietário determinou GitHub Actions, sem uso do computador; proposta local/WSL substituída.
- Preflight versões/checksums/doctor na mesma PR #39, runner hospedado/read-only, sem secrets, app ou builds/deploy.
- IDs, licença, QA nativo e critérios restantes preservados. Runs/logs serão registrados após observação, não presumidos pelo workflow.

## M1-T02 — resultado Actions — 2026-12-12
- Run 48967334019 concluído com success no GitHub-hosted runner; logs inspecionados, sem uso do computador do proprietário.
- Versões aprovadas de Java/Maven/Flutter/Dart/Compose/PostgreSQL conferidas; Docker daemon acessível, kit no pin sem instalação.
- Duas falhas históricas de identificação Java/Flutter corrigidas sem relaxar versões ou checksums.
- Flutter doctor BLOCKED por avisos de canal, licenças Android e bibliotecas Linux desktop; nenhum aceite de licenças automático.
- Evidências, hashes/digest e próximos critérios registrados; #11 continua aberta por doctor/IDs e aceite, sem código/app/build/deploy.

## Reconciliação do acompanhamento
- #2 M0 e #3 M0.1 encerradas como completed: entregas documentais integradas e aceitas; roadmap #1 sincronizado. Propostas técnicas e gates de software preservados.
- #10 permanece concluída; #11 aberta por confirmação de IDs e aceite. Proprietário reiterou manter `club.ggot.app` candidato, sem disponibilidade/reserva ou domínio confirmados.
- Doctor executado com avisos preservados; distinguir consulta diagnóstica do preparo nativo. Linux desktop não é alvo, SDK Android permanece sem aceite automático de termos.
- #12 decomposta em inventário/dry-run remoto, revisão, integração autorizada e G2; execução do instalador e hooks NOT RUN.
- Handoff, roadmap, ADR e regras de retomada sincronizados. Workflow do preflight preservado; sem computador do proprietário, código de produto, app/build/deploy ou merge.

## M1-T02 aceita / M1-T03 diagnóstico remoto
- Proprietário aprovou `club.ggot.app` como applicationId Android e bundle ID iOS do projeto. Não confirma domínio ou registro/reserva/disponibilidade nas lojas; sem LICENSE atribuído.
- #11 aceita no escopo toolchain e escolha dos identificadores; pré-flight Actions e PRs #38/#39 vinculados. Propostas e verificações legais/nativas futuras preservadas.
- #12 avança pelo dry-run em cópia descartável no GitHub Actions: profile standard com --public-ci como diagnóstico, snapshots antes/depois e relatório sanitizado.
- Nenhuma instalação final, hook, código de produto, build, deploy ou merge nesta fatia; resultado Actions pendente até observação.

## M1-T03 — dry-run observado
- Run 48970483731 success; logs lidos: exit 0, cópia descartável intacta (94 entradas), 89 writes previstos, 1 merge, 1 keep AGENTS, 0 SKIP. Nenhum arquivo de kit instalado ou hook executado.
- Perfil public-ci omite quatro skills obrigatórias de QA/segurança; proposta standard sem o flag requer geração/revisão autorizadas, nove arquivos adicionais identificados estaticamente.
- Relatório sanitizado, plano por lotes e handoff atualizados; #12 permanece aberta, instalação e G2 instalado NOT RUN.
- Preflight 48970483513 também success, doctor com avisos preservados. Nenhum app, build, deploy, licença ou merge nesta entrega.

## M1-T03 — integração da governança para revisão
- Continuidade autorizada pelo pedido de seguir as issues; profile standard completo, sem public-ci, preserva QA/segurança.
- 108 arquivos gerados/reconciliados no Actions, hashes conferidos para transferência; AGENTS anterior preservado, regras atuais linkadas e CLAUDE sem delegação automática.
- Manifest/pin, handoff-paths, avisos do kit/terceiros e settings únicos; canary adaptado sem nome/valor pessoal e sem atribuir licença ao projeto.
- Detectada omissão do PreCompact manual no merge do instalador; settings canônicos preservam auto/manual, 11 registros únicos. Sintaxe e verifier no sandbox passaram.
- Workflow específico valida a árvore publicada; resultado pendente até observar run real. Revisão independente e runtime do agente não executados; sem app/build/deploy/merge.

## M1-T03 — árvore publicada validada
- Run 48972148486 success, logs lidos no SHA 8bbd9dcb71f8d1765e44f1667d3ab26290af583899988cc06df6f17012e989ef: 107 hashes do manifest, 10 bash -n, 11 AST Python, 11 hooks únicos/PreCompact auto e manual, 25 links inline e verifier fixado exit 0.
- 114 arquivos remotos conferidos iguais; quatro skills QA preservadas. Relatório instalado versionado; main intacta e nenhuma execução de hook no ambiente do proprietário.
- #12 pronta para revisão/aceite da integração na PR #40; não fechada antecipadamente. Próxima #13, CI público. Nenhum produto/build/deploy/merge.

## M1-T03 aceita / M1-T04 CI público
- Proprietário aprovou a #12 e avanço à #13; issue encerrada e checklist M1 marcado, PR #40 ainda sem merge.
- CI público com mínimo privilégio, action/source pins, lock completo de ferramentas, actionlint e regressões negativas; sem app/build/deploy.
- Requisitos de main preparados como proposta, não aplicados: conexão 403 para branch protection e sem criação de fork; #13 mantém esses bloqueios explícitos.
- Lock de 19 wheels/hash e actionlint comprovado no Actions; execução dos checks pendente até observar. Handoff/G1 atualizados na PR empilhada #41.

## M1-T04 — checks observados e bloqueios confirmados
- Public CI 48991625409 success no SHA 1310bb3f729d35044f41e3a961097794b45863af0956f91f8d3d7710abede530: actionlint, 21 regressões, cinco workflows, OpenAPI 35 operações/331 refs, 155 links e varredura limitada em 184 textos. Sem app/build/deploy.
- Primeiro run identificou falta de guard de contrato responses; critério mantido e cobertura ampliada para tipo inválido de schema e secrets globais.
- Actions confirmou publicamente main protected:false, rulesets 0 e effective_rules []; nenhuma autenticação/mutação administrativa. Proposta de ruleset fixa contexto real e GitHub Actions ID 15368, sem aplicar proteção.
- #12 aceita/encerrada; #13 continua aberta por PR real de fork e proteção administrativa/decisão do proprietário. Evidências e handoff atualizados; sem merge.

## M1 — E02 Backend

- Estrutura inicial Spring Boot e liveness sem detalhes.
- PostgreSQL isolado em Compose e papéis separados para aplicação e migração.
- Migrações Flyway, recuperação de readiness e contrato operacional verificados no Actions.

## M1 — E03 e transição para E04 — 2026-12-12

- Shell entregue pela [PR #45](https://github.com/lucasouzadev/GGOT/pull/45). Testes Flutter de navegação, teclado, texto a 200% e integração de readiness passaram no [Actions](https://github.com/lucasouzadev/GGOT/actions/runs/49005176610).
- O [smoke nativo](https://github.com/lucasouzadev/GGOT/actions/runs/49041728614) passou no iOS e falhou no Android antes do boot. A correção da [PR #50](https://github.com/lucasouzadev/GGOT/pull/50) passou no Public CI. Smoke Android após a correção está NOT RUN.
- O proprietário autorizou avançar sem repetir a validação nativa pendente nesta etapa. #21 e #23 seguem abertas. A preparação da #24 avança com [plano de prova OIDC](docs/qa/M1-E04-OIDC-PLAN.md) pendente de aprovação específica do Gate I.

## M1 — prova OIDC em sandbox — 2026-12-12

- Gate I aprovado para a prova descartável da #24. A [PR #52](https://github.com/lucasouzadev/GGOT/pull/52) usa Keycloak e Mailpit fixados por digest, com contas fictícias.
- A [execução](https://github.com/lucasouzadev/GGOT/actions/runs/49054782813) confirmou PKCE, claims e expiração, sessão e revogação no IdP, rotação do refresh e recuperação com novo login e MFA. A sessão local e o provedor de produção seguem fora da prova.
