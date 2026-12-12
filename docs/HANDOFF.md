# Handoff — M1-T04 / checks passam; fork/administração pendentes

## Autorizações e limites
Proprietário: “Aprovado; pode seguir” ao aceite #12/avanço #13. #12 completed; M1 marcado, PR #40 sem merge. Somente GitHub MCP/Actions hospedado; sem computador do proprietário, WSL/self-hosted, app/build, banco, deploy, signing, main/merge ou contratação. Produto/licença, domínio/lojas e Identity continuam pendentes.

## Estado Git/Issues
Main verificada em `ba942322e48fedd767264e367f1500b45c43038eb55f2d7e0b81965b985278b4`. PR #40 aberta, aprovada em chat, branch de governança preservada.
PR #41 aberta/draft, branch `ci/m1-public-checks`, baseada na branch de #40 (ainda sem merge). SHA final nas issues; fonte dos checks comprovados `14a6add7f7c76feef335e03a96b2d3b988bb57818c82955fd580a829333c32c0`.
#2/#3/#10/#11/#12 completed; #13 aberta por cenário real de fork e proteção/decisão administrativa. #14/código de produto não iniciado. Não reconstruir/alterar arquivos originais ou kit aceito.

## G1/G2 real
[Public CI 48991991633](https://github.com/lucasouzadev/GGOT/actions/runs/48991991633), job 150688440750 success/logs lidos: actionlint 1.7.12 checksum-pinned, lock de 19 wheels/hashes, **21 regressões** sem erros, cinco workflows read-only, **35 operações/331 refs OpenAPI**, **159 links relativos** e **185 textos** na varredura limitada de segredos.
Guard explícito de responses adicionado após primeiro teste falhar; regressão não foi relaxada. Secrets globais/por job, write permissions, refs/actions móveis, contexto em run e builds sem ambiente manual aprovado rejeitados; lista de ambientes aprovada atual vazia. Fixtures sintéticas não são fork real.
Main audit público por Actions, sem auth/mutação: protected:false, rulesets count 0, effective_rules [] (HTTP 200). Administração MCP 403, mutação administrativa/criação de fork não disponíveis. Nome real de check Public CI / policy-and-contracts, integration_id 15368; proposta .github/main-ruleset.proposed.json não aplicada.
[Evidências](qa/M1-PUBLIC-CI.md) e [JSON](qa/M1-PUBLIC-CI-RESULT.json); lock em qa/M1-CI-TOOLS-LOCK.json. GitGuardian do SHA comprovado success; revisão independente BLOCKED. Hooks reais do agente e QA app/UI/UX/a11y/responsividade/E2E-Maestro/nativo/físico NOT RUN.

## Próximo passo exato
Conferir PRs/main atuais. Apresentar proposta concreta de proteção para o proprietário/administrador; só habilitar depois de workflow disponível na main por merge separado autorizado. Obter PR real de fork e observar checks sem secrets/write; não chamar fixture de teste real. Registrar evidência e aceite antes de encerrar #13. Sem token administrativo em chat/logs, sem merge pelo agente e sem avançar #14/produto por inferência.
