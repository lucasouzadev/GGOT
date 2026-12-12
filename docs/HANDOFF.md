# Handoff — M1-T03 / dry-run remoto do Agent Kit

## Escopo e decisões
Somente GitHub MCP e Actions em runner hospedado. Não usar computador do proprietário, WSL ou self-hosted. Autorizado continuar com a fatia de inventário/dry-run da #12, sem instalação final, hooks, código de produto, build do app, banco, deploy, signing ou merge.
Proprietário confirmou os IDs já propostos: Android applicationId e iOS bundle ID `club.ggot.app`. Escolha aprovada para o projeto; reserva/disponibilidade nas lojas e domínio não comprovados. Sem site anunciado ou licença atribuída. Gate Identity preservado.

## Estado verificado
- PR #39 merged fora da atuação do agente; main base `ba942322e48fedd767264e367f1500b45c43038eb55f2d7e0b81965b985278b4`.
- Nova branch `docs/m1-agent-kit-dry-run`; PR/SHA finais nas issues #11/#12 e no roadmap #1.
- #2/#3/#10 completed. #11 pode ser encerrada pelo aceite das versões/pin/SO, run remoto e escolha dos IDs; não confundir aceite do projeto com registro nas lojas.
- #12 em fatia de diagnóstico; workflow novo não instala kit no projeto. #13 e produto não iniciados.

## G1/G2
[Plano/evidências #12](qa/M1-AGENT-KIT-DRY-RUN.md): workflow contents:read, actions por SHA, fontes exatas, cópia descartável, snapshots de conteúdo/modos/links/diretórios antes/depois, Python stdlib e instalador somente --dry-run.
Kit `3e87fc724d22cf3d01d57b0852778c49f444950b`, profile standard com --public-ci apenas diagnóstico. Flag omite skills de QA/segurança obrigatórias para o app; não é perfil final aprovado. Revisar resultado antes de qualquer geração/instalação.
Toolchain comprovada no [run 48968703981](https://github.com/lucasouzadev/GGOT/actions/runs/48968703981); doctor com avisos preservados, sem termos Android aceitos. Revisão independente BLOCKED.
Dry-run desta fatia NOT RUN até observar Actions e ler logs. App, UI/UX, responsividade, acessibilidade, segurança/performance do app, E2E/Maestro e QA físico NOT RUN. Nenhuma aplicação existente.

## Próximo passo
Observar run real, validar exit code e snapshots iguais, classificar WRITE/MERGE/KEEP/SKIP e omissões do perfil. Publicar relatório sanitizado, atualizar #12/handoff/changelog e apresentar lote concreto para aprovação antes de instalar. Não marcar #12 completa apenas pelo dry-run; preservar licença de GGOT e avisos do kit/terceiros separadamente antes de redistribuir.
