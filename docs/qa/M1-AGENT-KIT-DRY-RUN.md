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
- NOT RUN: workflow/dry-run/snapshots até observar resultado real.
- BLOCKED: revisão independente não executada; perfil final e lote de instalação dependem da revisão do resultado.
- NOT RUN: integração instalada, manifest/hooks/gates finais; #12 não concluída.
- NOT RUN: UI/UX, responsividade, acessibilidade, segurança/performance de aplicativo, E2E/Maestro e QA físico. Nenhuma aplicação gerada ou executada.

## Perfil e licenças
--public-ci foi desenhado para CI-only e omite ux-check, fundamentals-audit, performance-core, platform-security e replica-*. Essas omissões não podem eliminar QA/segurança exigidos pelo GGOT. Revisar o conjunto final antes de instalar; este cenário não aprova o perfil de instalação.
Licença do kit e THIRD_PARTY_NOTICES foram inspecionados. Qualquer futura redistribuição deve preservar avisos aplicáveis em arquivos do kit, sem atribuir licença ao projeto GGOT. Nenhuma cópia de skills, hook ou LICENSE de projeto nesta fatia.

## Próximo passo
Aguardar run acionado pela PR, ler logs e conferir o relatório; registrar resultado e proposta concreta por lote na #12 antes de solicitar instalação. Apagar/arquivar esta preparação apenas após substituir pelo resultado com proveniência, nunca apagar falhas históricas.
