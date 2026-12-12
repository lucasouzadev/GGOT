# M1-T03 — integração da governança

## G1 — escopo autorizado
Pedido atual: “Siga as issues. Continue o trabalho.” Continuidade dos lotes apresentados na #12: geração isolada e integração revisada na PR #40, profile standard sem public-ci, pin `3e87fc724d22cf3d01d57b0852778c49f444950b`. Sem computador do proprietário, produto, builds, banco, deploy, signing, subagentes, main ou merge.
Riscos: perda de regras, omissão de QA, duplicação/omissão de hooks, manifest desatualizado, links/JSON inválidos, canary ou aviso/licença indevidos. Aceite antes da execução: dry-run intacto, fonte fixa, quatro skills QA presentes, AGENTS preservado e reconciliado, manifest/pin/handoff-paths, alvos/eventos únicos e sintaxe dos scripts; gates manuais para ferramentas sem hooks. Rollback por reversão dos commits da branch.

## Execução observada
- [Geração 48971898253](https://github.com/lucasouzadev/GGOT/actions/runs/48971898253), job 150624379558: completed/success, logs lidos, fonte `a8d8804bb1e76b59c5e959221c19228eb3e38b32b1e5a0604b1b079c04873463`.
- PASS: dry-run standard sem public-ci exit 0 e alvo intacto; 98 writes previstos, 1 merge e 1 keep.
- PASS: 108 arquivos gerados/reconciliados em cópia descartável; todos os 108 conteúdos preparados para transferência via MCP conferem com hashes do runner.
- PASS: fundamentals-audit, performance-core, platform-security e ux-check presentes; nenhum QA removido.
- PASS: JSON/manifest/pin, 10 scripts bash por bash -n, 11 Python por ast.parse, 11 registros únicos de hooks e alvos existentes; verifier.py do kit fixado exit 0. Nenhum hook executado.
- PASS: zero links Markdown relativos quebrados no escopo inline fora de blocos de código; anchors e URLs externas não validados por esse check.
- Revisão encontrou merge do instalador que omitia PreCompact manual por repetir basename do script. Settings foram reconciliados com o registro canônico: eventos auto e manual distintos preservados. Primeiro run 48971630390 e sua limitação permanecem no histórico.
- Relatório sanitizado em [JSON](M1-AGENT-KIT-INTEGRATION.json), sem conteúdos privados ou valor canary.

## Integração por lotes
1. Entrada AGENTS curta e regras GGOT separadas; snapshot literal anterior preservado como histórico inativo, decisões atuais linkadas. CLAUDE sem delegação automática.
2. Docs, scripts, skills standard completos e settings únicos; canary adaptado sem nome/valor; pin completo e profile explícitos.
3. Manifest com hashes atuais e upstream para proveniência; handoff-paths correto; avisos MIT/terceiros preservados sob docs/agents/licenses, sem LICENSE de projeto.
4. Verificação da árvore realmente publicada por workflow secret-free específico de governança. Resultado ainda NOT RUN até observar esse run; não confundir geração do sandbox com integração publicada validada.

## Limitações e gate final
Revisão independente BLOCKED; auto-revisão identificada. Hooks reais no ambiente Claude/Codex NOT RUN; registro/sintaxe não provam runtime do agente. Ferramentas sem hooks seguem NO-HOOKS manualmente.
UI/UX, responsividade, acessibilidade, segurança/performance do app, E2E/Maestro, QA nativo/físico e builds NOT RUN; nenhum app existe. Licença do código GGOT, domínio e registro/reserva nas lojas permanecem pendentes.
#12 só encerra com verificações publicadas e aceite da integração. Próxima #13 — proteger CI público; não iniciar produto sem autorização específica.

## G2 da árvore publicada — resultado observado
[Run 48972148486](https://github.com/lucasouzadev/GGOT/actions/runs/48972148486), job 150625175966: **completed/success**, logs lidos. Commit validado `8bbd9dcb71f8d1765e44f1667d3ab26290af583899988cc06df6f17012e989ef`.
- PASS: **107 arquivos do manifest** com SHA-256 corretos; manifest é o 108º arquivo e não contém seu próprio hash.
- PASS: 10 scripts bash em bash -n, 11 Python em ast.parse, verifier do upstream fixado exit 0.
- PASS: **11 registros únicos de hooks**, alvos existentes e PreCompact auto/manual completos; env limitado à configuração de contexto.
- PASS: quatro skills obrigatórias de QA/segurança, pin/profile standard sem public-ci e handoff-paths corretos.
- PASS: **25 links Markdown relativos inline** existentes fora de blocos de código; sem validação de âncoras ou URLs externas.
- PASS publicação: **114 arquivos lidos novamente via MCP e iguais** ao conteúdo transferido; main verificada sem alteração pelo agente.
- Relatório em [M1-AGENT-KIT-INSTALLED-CHECK.json](M1-AGENT-KIT-INSTALLED-CHECK.json). Geração repetida 48972148411 e dry-run 48972148417 também success, logs lidos.
- Hooks reais do ambiente Claude/Codex, app/build/deploy e QA nativo NOT RUN. Revisão independente BLOCKED.
Entrega técnica de governança preparada para revisão na PR #40; #12 permanece aberta apenas para revisão/aceite final e limitações explicitadas, sem declarar merge/ativação runtime. Próxima tarefa #13 com plano de CI público antes de código de produto.
