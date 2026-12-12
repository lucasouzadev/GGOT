# M1-T04 — proteger CI público

## G1 — antes da implementação
#12 aceita pelo proprietário e encerrada; autorização “Aprovado; pode seguir” cobre a #13. PR empilhada sobre #40 sem merge/main. Superfície: workflow checks.yml, scripts de validação/regressão, lock de ferramentas, política, gitignore, proposta de ruleset e documentos/Issues. Sem aplicativo ou contratos alterados.
Riscos: tokens em PR público, action/ref móvel, injeção de contexto em scripts, PR de fork com privilégios, segredo em log, refs OpenAPI remotas, ferramentas sem integridade e falsa proteção de main. Antes de executar: definir rejeições de action sem SHA, write permission, trigger privilegiado, credenciais persistidas, fonte móvel, build automático, segredo, YAML duplicado, ref/semântica inválidos e link quebrado.
Aceite preservado: checks secret-free, mínimo privilégio, actions por SHA, builds/segredos só manuais e protegidos, sem pull_request_target; lint/secret scan/fork real/regras main com evidências. Rollback por reversão da branch, não alterar main.

## Preparo real das ferramentas
[Run 48990304152](https://github.com/lucasouzadev/GGOT/actions/runs/48990304152), job 150683055190, success/logs lidos: 19 wheels binários exatos, SHA-256 conferidos com metadados oficiais do PyPI. OpenAPI validator 0.7.2 e PyYAML 6.0.4; dependências transitivas fixadas e hash-locked.
actionlint 1.7.12, arquivo Linux AMD64 da release oficial, SHA-256 `8aca8db96f1b94770f1b0d72b6dddcb1ebb8123cb3712530b08cc387b349a3d8` verificado antes de executar --version. Lock inclui ambiente Python 3.12/Ubuntu 24.04; nenhum sdist/pacote de app construído. Evidência [M1-CI-TOOLS-LOCK.json](M1-CI-TOOLS-LOCK.json).

## G2 atual
- PASS: inventário/autorização, ferramentas/fontes e casos negativos definidos antes do pipeline.
- PASS executado: actionlint, 21 regressões e validações do repositório; resultados e proveniência na seção abaixo.
- BLOCKED: PR real de fork, pois MCP não oferece criar fork e nenhum cenário real foi executado. Fixture sintética será identificada separadamente.
- PASS leitura pública por Actions: main protected:false, rulesets 0 e effective_rules [] (HTTP 200). BLOCKED aplicação administrativa: conector retorna 403 e não oferece mutação. A leitura que a allowlist do MCP rejeita foi resolvida por consulta pública no runner; nenhuma proteção foi aplicada.
- BLOCKED: revisão independente; auto-revisão identificada.
- NOT RUN: UI/UX, responsividade, acessibilidade, segurança/performance da aplicação, E2E/Maestro e QA nativo/físico; sem app.

## Limites dos checks
Secret scan: padrões limitados em texto UTF-8 rastreado até 2 MB; sem imprimir valores encontrados, sem afirmar auditoria completa. Lint sintático/expressões actionlint; shellcheck/pyflakes opcionais desligados, não reportados PASS. Política estrutural não prova segurança de todo código chamado pelos scripts.
OpenAPI: chaves YAML duplicadas rejeitadas, refs externas bloqueadas antes do validador, refs locais/operationIds e schema validados; contrato preliminar não é API ativa. Markdown: links inline e definições fora de blocos de código, âncoras de títulos de primeira parte; URLs externas não verificadas.

## Main — proposta concreta, não aplicada
.github/main-ruleset.proposed.json propõe exigir PR/check Public CI / policy-and-contracts, resolução de conversas e impedir delete/force push. Zero reviews GitHub obrigatórios enquanto não há revisor elegível além do autor, mantendo aceite humano AGENTS; nenhuma mudança dessa política foi aplicada. Revisar com o proprietário e aplicar com acesso administrativo após workflow estar na main; não anunciar proteção antes de ler estado efetivo e testar rejeição.
A conexão não oferece criação de fork nem escrita administrativa. Completar pipeline e evidências não resolve esses bloqueios. #13 permanece aberta; #14 (código backend) não inicia sem autorização de produto/licença.

## Primeiro run e correção
Run 48991154910: ferramentas e actionlint PASS; 19 regressões executadas, uma falhou pois o check aceitava operação sem mapa de responses. Guard específico de contrato de resposta foi adicionado, mantendo o caso negativo; adicionado também caso de tipo inválido em info.version para o schema OpenAPI. Nenhum teste/versão/hash foi relaxado; validação do repositório não chegou a executar naquele run (NOT RUN histórico); runs posteriores abaixo fornecem a evidência real.

## Resultado real do CI público
[Run 48991625409](https://github.com/lucasouzadev/GGOT/actions/runs/48991625409), job 150687291598, **success**, logs lidos, SHA `1310bb3f729d35044f41e3a961097794b45863af0956f91f8d3d7710abede530`.
- PASS: instalação das 19 ferramentas/wheels com --require-hashes/--only-binary e --no-deps; actionlint 1.7.12 após checksum e lint dos cinco workflows.
- PASS: **21 regressões**, zero falhas/erros; guard de responses explícito, tipos inválidos de schema e secrets em nível global/por job cobertos, além dos casos de privilégio/pin/contexto e referências.
- PASS: cinco workflows em política read-only; **35 operações OpenAPI e 331 referências locais** válidas. Referências externas rejeitadas antes do validador, sem alterar contrato.
- PASS: **155 links relativos**, nenhuma âncora de título de primeira parte encontrada no conjunto atual. Varredura limitada de **184 arquivos UTF-8 rastreados**, zero padrões detectados. Não é auditoria de aplicação.
- PASS: leitura pública por Actions, sem autenticação/mutação: branch main protected:false, rulesets count 0 e effective_rules [] (HTTP 200 nos três). Resolveu a leitura que o MCP não expõe; **nenhuma proteção foi aplicada**.
- PASS externo limitado: GitGuardian Security Checks do mesmo commit success; não equivale a revisão independente.
- Nome real de check confirmado: **Public CI / policy-and-contracts**, app GitHub Actions ID 15368. Proposta de ruleset fixa esse contexto/integração; ainda não aplicada.
- BLOCKED administrativo: aplicação/aceite de proteção da main; API administrativa do conector retornou 403 e não oferece mutação. A observação pública não prova enforcement aplicado.
- NOT RUN/BLOCKED: PR real de fork; fixture sintética de política passou e não foi rotulada como fork real. Nenhum endpoint MCP para criar esse cenário externo.
- Revisão independente BLOCKED; app/UI/UX/responsividade/acessibilidade/E2E-Maestro/QA nativo e físico NOT RUN, sem app ou builds.
[Relatório sanitizado](M1-PUBLIC-CI-RESULT.json) registra testes, resultados, metadados públicos e histórico sem apagar falhas.

## Finalização pendente e ordem
1. Revisar proposta .github/main-ruleset.proposed.json. Após workflow disponível na main por merge separado do proprietário, administrador habilita proteção e confirma regras/checks realmente exigidos; não solicitar ou publicar token administrativo.
2. Executar PR real de fork com contribuidor autorizado e aprovação de execução quando GitHub exigir; observar ausência de secrets/permissões write e os checks reais. Não substituir pela fixture.
3. Registrar evidências desses pontos e aceite antes de encerrar #13. **#14 (backend) não está autorizada** por este CI e permanece bloqueada por dependência/licença/escopo de produto.

## Conferência documental final
[Run 48991991633](https://github.com/lucasouzadev/GGOT/actions/runs/48991991633), job 150688440750, success/logs lidos, SHA `14a6add7f7c76feef335e03a96b2d3b988bb57818c82955fd580a829333c32c0`: 21 regressões, cinco workflows, 35 operações/331 refs, **159 links e 185 textos** após acrescentar os relatórios. Zero erros; leitura pública da main novamente protected:false/rulesets 0/effective_rules []. Token efetivo do job reporta Contents:read e Metadata:read; nenhum secret de usuário referenciado. Os 16 arquivos da fatia foram lidos novamente e conferidos iguais. Revisão independente/fork real/administração não foram promovidos a PASS.
