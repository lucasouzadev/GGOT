# SPEC-bootstrap — escopo aprovado em 10/12/2026; execução pendente

## Objetivo
M1: shell V0.4 e API health, local/CI.

## Escopo e fronteiras
Monorepo, wrappers fixados, Docker Compose, migrations, fixtures, OpenAPI lint, Agent Kit dry-run; sem fornecedor real. Ver mapa e contratos. Sem dependências inversas.

## Estrutura e comandos
Ver [README](README.md) para convenções, ferramentas, comandos candidatos e limites de execução. Backend em services/backend/src/main/java/<domínio>; testes correspondentes em src/test; app em apps/mobile/lib/features/<domínio> quando houver superfície.

## Aceite e testes antes do código
Health/readiness, migration fresh/upgrade, CI checks sem segredo, app shell navegável, estados offline/erro, safe areas, 200% texto. Validar loading, empty, error, success e offline nas superfícies pertinentes; sessão expirada, Unicode, retries e autorização. Evidências G1/G2 em QA; nenhum teste executado nesta etapa.

## Decisões abertas
Stack, repo, kit commit, SO mínimo, autorização de build.

## Gate
Aprovar mapa e spec, então elaborar plano e tarefas de uma fatia. Não implementar agora.

Gate atualizado: mapa e escopo aprovados em 10/12/2026. Plano em [plan](../../tasks/plan.md); backlog em [todo](../../tasks/todo.md). Aguardar aprovação do plano e autorização explícita de execução, pin/toolchain e gate visual. Identity não liberada.
