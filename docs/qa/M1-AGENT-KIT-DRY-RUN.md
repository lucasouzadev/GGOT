# M1-T03 — dry-run remoto do Agent Kit

## G1 — fatia e aceite antes da execução
Objetivo: executar apenas o dry-run do kit no pin aprovado e revisar o conjunto de mudanças previsto. Dependência #11: toolchain/pin/mínimos aprovados, preflight comprovado; proprietário confirmou IDs `club.ggot.app` para o projeto. Registro/reserva nas lojas e domínio não são afirmados por esse aceite.
Superfície: workflow de diagnóstico, documentação/decisões/handoff e issues. Sem aplicativo, contrato OpenAPI, banco, hooks instalados, signing ou deploy. Fonte GGOT: `ba942322e48fedd767264e367f1500b45c43038eb55f2d7e0b81965b985278b4`; kit: `3e87fc724d22cf3d01d57b0852778c49f444950b`.
Comando: `python3 <kit>/skills/agent-kit/scripts/install.py <copia-descartavel> --profile standard --public-ci --dry-run`.
Riscos: supply chain, dry-run escrever no alvo, hooks duplicados, sobrescrita de AGENTS, perfil público omitir QA, redistribuição sem avisos e falso PASS. Installer/INSTALL/profile consultados no pin. Critérios: fontes exatas, exit 0, snapshot antes/depois idêntico, nenhum manifest instalado, operações previstas registradas e omissões explícitas. Falha não será ocultada nem critério relaxado.
Rollback: reverter commits da branch; runner e alvo são descartáveis, sem alterações em main ou computador do proprietário. Instalação final depende de revisão e aprovação do lote concreto, não do simples job verde.

## Segurança e execução
GitHub-hosted Ubuntu 24.04, timeout 10 minutos, contents:read. actions/checkout por SHA já conferido no preflight anterior; persist-credentials:false, fetch-depth:1. Apenas leitura de repositórios públicos e execução do instalador fixado em --dry-run. Sem secrets, pull_request_target, self-hosted, downloads de SDK, projeto/build, hooks, banco ou escrita remota pelo runner. Não aceitar termos ou registrar domínio/IDs.
Snapshot inclui arquivos ocultos, conteúdo, modo, symlinks e diretórios; diferença = FAIL. Instalador usa git check-ignore na cópia com repositório temporário; nenhuma execução de hooks. Saída sanitizada no log/summary, sem conteúdo de arquivos do kit ou valor canary. Registro JSON em RUNNER_TEMP; versão sanitizada só após ler o resultado.

## G2 atual
- PASS inspeção: instalador, INSTALL, perfis, licença e avisos consultados no pin.
- PASS auto-revisão: escopo limitado, ações/fontes fixadas, mínimo privilégio e critérios definidos antes de executar.
- PASS: workflow/dry-run/snapshots executados; resultado e proveniência na seção abaixo.
- BLOCKED: revisão independente não executada; perfil final e lote de instalação dependem da revisão do resultado.
- NOT RUN: integração instalada, manifest/hooks/gates finais; #12 não concluída.
- NOT RUN: UI/UX, responsividade, acessibilidade, segurança/performance de aplicativo, E2E/Maestro e QA físico. Nenhuma aplicação gerada ou executada.

## Perfil e licenças
--public-ci foi desenhado para CI-only e omite ux-check, fundamentals-audit, performance-core, platform-security e replica-*. Essas omissões não podem eliminar QA/segurança exigidos pelo GGOT. Revisar o conjunto final antes de instalar; este cenário não aprova o perfil de instalação.
Licença do kit e THIRD_PARTY_NOTICES foram inspecionados. Qualquer futura redistribuição deve preservar avisos aplicáveis em arquivos do kit, sem atribuir licença ao projeto GGOT. Nenhuma cópia de skills, hook ou LICENSE de projeto nesta fatia.

## Próximo passo
Run observado e relatório lido; revisar os lotes propostos abaixo antes de autorizar geração/instalação. Não iniciar implementação de produto. Apagar/arquivar esta preparação apenas após substituir pelo resultado com proveniência, nunca apagar falhas históricas.

## Resultado real — GitHub Actions
[Run 48970483731](https://github.com/lucasouzadev/GGOT/actions/runs/48970483731), job 150619916038: **completed/success**. Fonte do workflow `9689f09fa461d2d1f2b0aecf50dff55049de720b4ea1c07c2a4e00a6276f2dab`; logs lidos via MCP.
- PASS: fontes GGOT/kit nos SHAs especificados; Python 3.12.3, kit 1.15.0.
- PASS: exit 0; snapshot das 94 entradas do alvo idêntico antes/depois, zero caminhos alterados. Hash comum `958d995c83310d6659082d34a35938ac2ee28e7fea1b00c56dfeb103c6602b5c`.
- PASS diagnóstico: **89 operações write previstas**, **1 merge** de settings, **1 keep** de AGENTS, **0 SKIP**. São operações propostas, não arquivos gravados/instalados.
- Manifest instalado: **não criado**. Hooks executados, instalação final e código/build/deploy: **NOT RUN**.
- Hooks previstos por evento: SessionStart 4, UserPromptSubmit 2, PreToolUse 2, Stop 1, PreCompact 2. Contagem prevista não valida runtime nem prova ausência de duplicatas após integração.
- BLOCKED perfil final: --public-ci omitiu **fundamentals-audit, performance-core, platform-security e ux-check**. Não promover esse cenário a instalação aprovada.
- Revisão independente BLOCKED; auto-revisão do workflow e relatório identificada.
- Relatório sanitizado e todas as operações em [M1-AGENT-KIT-DRY-RUN.json](M1-AGENT-KIT-DRY-RUN.json).
- Preflight da toolchain também reexecutado no [run 48970483513](https://github.com/lucasouzadev/GGOT/actions/runs/48970483513): job success, logs lidos, versões novamente confirmadas; doctor preserva BLOCKED nativo por avisos/termos Android não aceitos.

## Lotes propostos para concluir #12
1. **Geração para revisão:** manter pin e profile standard, retirar --public-ci para preservar as quatro skills obrigatórias; gerar somente em cópia descartável no Actions, sem executar hooks. Essa geração ainda NOT RUN e não está autorizada pelo dry-run. Inventário estático do pin identifica nove arquivos adicionais de QA/segurança; os 89 writes do diagnóstico passariam a 98 previstos, além de settings, profile/manifest e reconciliações manuais. Conferir o diff real antes de publicar kit.
2. **Entradas e documentos:** reconciliar AGENTS existente sem perder invariantes/aprovações; preencher CLAUDE e OWNER_DECISIONS somente no lote autorizado, preservando histórico. Registrar handoff-paths para docs/HANDOFF.md e pin completo; não mover contratos ou duplicar backlog.
3. **Arquivos do kit e avisos:** revisar docs/hooks/skills por grupos, manter uma única configuração de hooks e avisos aplicáveis do kit/terceiros sem LICENSE de projeto ou atribuição de licença ao código GGOT. Reconciliar regras de agents auxiliares com a autorização real de delegação, sem iniciar subagentes automaticamente. Nenhum hook executado só para “validar” sem inspeção.
4. **G2 instalado e aceite:** validar manifest/proveniência/JSON/links/placeholders e ausência de duplicatas; gates manuais para agentes sem hooks, evidência de comandos realmente executados e limites. Rever diff por lote e pedir aceite final; #12 permanece aberta até esses critérios.

### Nove arquivos adicionais identificados estaticamente
- `.claude/skills/fundamentals-audit/SKILL.md`
- `.claude/skills/performance-core/SKILL.md`
- `.claude/skills/performance-core/thresholds.md`
- `.claude/skills/platform-security/SKILL.md`
- `.claude/skills/platform-security/desktop-webruntime.md`
- `.claude/skills/platform-security/hybrid-webview.md`
- `.claude/skills/platform-security/native-mobile.md`
- `.claude/skills/platform-security/web.md`
- `.claude/skills/ux-check/SKILL.md`

Não executar os lotes acima nem encerrar a #12 apenas com o sucesso do diagnóstico. A fonte original do instalador e o run permanecem reproduzíveis; sem computador do proprietário, app ou SDK de produto nesta fatia.
