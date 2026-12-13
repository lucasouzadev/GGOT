# Handoff — M1 Bootstrap e preparação de Identity

O [roadmap #1](https://github.com/lucasouzadev/GGOT/issues/1) e o [backlog #4](https://github.com/lucasouzadev/GGOT/issues/4) registram o estado atual. O último commit observado da main foi `3bdcdd1038c4`.

## Entregue

- Backend E02, #14–#17, incorporado pela [PR #44](https://github.com/lucasouzadev/GGOT/pull/44). [G1/G2](qa/M1-E02-BACKEND.md) registra health, readiness, migrações e contratos.
- Shell E03 incorporado pela [PR #45](https://github.com/lucasouzadev/GGOT/pull/45). Testes Flutter de navegação, responsividade, teclado e texto a 200% passaram no [Actions](https://github.com/lucasouzadev/GGOT/actions/runs/49005176610).
- A [execução nativa](https://github.com/lucasouzadev/GGOT/actions/runs/49041728614) registrou iOS Maestro PASS com [captura](https://github.com/lucasouzadev/GGOT/actions/runs/49041728614/artifacts/16645886637). Android FAIL antes do boot. A [PR #50](https://github.com/lucasouzadev/GGOT/pull/50) corrigiu a configuração do diretório do AVD e a validação nativa após o merge está NOT RUN.

## Decisão e próximo passo

O proprietário autorizou avançar sem repetir o smoke nativo do Bootstrap nesta etapa. A captura Android e o smoke Android seguem pendentes nas [issues #21](https://github.com/lucasouzadev/GGOT/issues/21) e [#23](https://github.com/lucasouzadev/GGOT/issues/23). A exceção permite preparar Identity e mantém o registro dos critérios pendentes.

A [issue #24](https://github.com/lucasouzadev/GGOT/issues/24) é a próxima. Revisar a [spec Identity](specs/SPEC-identity.md) e o [plano da prova OIDC](qa/M1-E04-OIDC-PLAN.md) para consultar o escopo aprovado do Gate I. A [prova em sandbox](https://github.com/lucasouzadev/GGOT/actions/runs/49054782813) passou no commit `d35b5bc836e6`. A #24 aguarda aceite das evidências e a #25 depende desse aceite e da autorização de implementação.

O teste real de fork permanece adiado até antes do primeiro PR externo. A [issue #13](https://github.com/lucasouzadev/GGOT/issues/13) contém a evidência de governança e proteção da main.
