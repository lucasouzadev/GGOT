# Handoff — M1-T04 / CI público em execução

## Escopo e aceite
Proprietário respondeu “Aprovado; pode seguir” à entrega #12 e avanço #13. #12 closed/completed, checkbox M1 marcado; PR #40 ainda aberta/sem merge. Somente GitHub MCP/Actions hospedado; sem computador do proprietário, WSL/self-hosted, app/build, banco, deploy, signing, main, merge ou contratação. Licença de produto, domínio/lojas e Identity continuam pendentes.

## Estado remoto
Main base `ba942322e48fedd767264e367f1500b45c43038eb55f2d7e0b81965b985278b4`; #13 em branch `ci/m1-public-checks`, PR #41 empilhada sobre a branch de #40. Base `827eaa4abccd6a004182977c4be7bba4674316929122c757bba60c79c8ffe843`; não mesclar por inferência. #2/#3/#10/#11/#12 completed; #13 aberta. Preservar os arquivos do kit/manifest aceitos na #12.

## G1/G2
Lock preparado no [run 48990304152](https://github.com/lucasouzadev/GGOT/actions/runs/48990304152), job 150683055190 success/logs lidos. 19 wheels exatos com hashes oficiais, actionlint 1.7.12 verificado por SHA-256; sem sdist/app build. Pipeline checks.yml implementado, actionlint + 19 regressões + validações ainda NOT RUN até observar logs.
Política: conteúdos read-only, SHA completo, refs imutáveis, sem credenciais persistidas/trigger privilegiado/contexto não confiável no script; builds/segredos somente workflow_dispatch com ambiente explicitamente aprovado (lista atual vazia). Secret scan limitado, Markdown, YAML e OpenAPI sem refs externas. Evidência em qa/M1-PUBLIC-CI.md.
BLOCKED reais: main protection 403; rulesets [], branches protected:false, regras efetivas fora da allowlist. Sem endpoint MCP para criação de fork ou mutação administrativa. PR real de fork não executada; fixture não equivale a cenário real.
Proposta .github/main-ruleset.proposed.json não aplicada; revisar depois de workflow na main. Revisão independente BLOCKED; hooks reais do agente e QA app/UI/E2E/Maestro NOT RUN.

## Próximo passo exato
Observar Actions da PR #41, ler logs e corrigir falhas pequenas sem relaxar critérios (máximo duas por causa). Atualizar evidência/handoff/issues com SHA/resultados reais. Manter #13 aberta por fork real e administração enquanto não resolvidos; apresentar alteração concreta de main ao proprietário. Não avançar #14/código de produção ou licença por conta própria.
