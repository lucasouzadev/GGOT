# Handoff — documentação aceita; M1-T02 aguarda identificadores

## Escopo e decisões vigentes
Somente GitHub MCP e GitHub Actions em runner hospedado. Não usar computador do proprietário, WSL ou self-hosted. Autorizado acompanhamento, documentação e preflight aprovado; sem código de produto, builds do app, kit instalado, migrações, deploy, signing ou merge.
Proprietário reiterou: manter `club.ggot.app` candidato e #11 pendente de confirmação. Domínio não confirmado, nenhuma reserva ou disponibilidade afirmada. Licença e gate Identity continuam pendentes.

## Estado verificado
- Main preservada em `03ce96919375f2e3377ca783f32685a7ef694e530588ad3dbf8df009abfbcbd8`; PR #38 merged.
- PR #39 aberta/draft, branch `docs/m1-toolchain-proposal`; base desta reconciliação `9aad4c262e6ceafa86f2724c8611de2cd9b726cc4c927305469bb1cfbe295215`. SHA final nas issues/PR.
- #2 M0 e #3 M0.1 encerradas como completed: critério documental do roadmap atendido pela integração PR #37, aceite do planejamento e #10. Não representam implementação nem aprovação individual das propostas.
- #10 completed; #11 open; #4 M1 e #1 roadmap open, checkboxes sincronizados.
- #12 recebeu plano decomposto e inspeção do instalador no pin aprovado; dry-run/geração/hooks NOT RUN, dependem de #11 e revisão/aprovação do plano. #13 e produto não iniciados.

## Evidência G1/G2
[Run 48967334019](https://github.com/lucasouzadev/GGOT/actions/runs/48967334019): success, commit `553b8ec4dee47d7d7d234a52148b8f91540205428b663bab314a0f9483b76897`; logs inspecionados, workflow preservado nesta reconciliação.
PASS versões: Temurin 21.0.13.1+2, Maven 3.9.16, Flutter 3.50.2/Dart 3.14.2, Compose 5.8.1, Docker daemon, PostgreSQL 18.7 e pin kit. Checksums/digest em [evidências](qa/M1-TOOLCHAIN-EVIDENCE.md) e [JSON](qa/M1-TOOLCHAIN-ACTIONS.json).
PASS execução diagnóstica do doctor, exit 0 com avisos preservados. Ambiente nativo BLOCKED: licenças Android não aceitas; sem aceite automático. Canal detached é consequência do pin, Linux desktop não é alvo. Não exigir desktop limpo para consultas de versão.
BLOCKED: IDs e aceite final da #11; revisão independente não executada. Auto-revisão identificada.
NOT RUN: Spring Boot em app, banco ativo, UI/UX, responsividade, acessibilidade, segurança/performance do app, E2E/Maestro e QA físico. Validação estática do contrato não comprova API ativa.

## Próximo passo exato
Aguardar confirmação de namespace/ID apropriado e disponibilidade da #11; manter issue aberta conforme decisão explícita. Depois concluir aceite da tarefa e avançar #12 pelos lotes descritos na própria issue: dry-run remoto → revisão de CREATE/MERGE/SKIP → integração autorizada → manifest/hooks/gates manuais.
Não executar instalador, aceitar termos, inventar ID disponível ou iniciar código para contornar o bloqueio. Verificar main/PR/issues antes de retomar; não fazer merge da #39.
