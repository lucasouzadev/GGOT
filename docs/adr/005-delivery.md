# ADR-005 — Monorepo e entrega

## Status
PARTIALLY APPROVED — 10/12/2026

Repo público GGOT confirmado em 10/12/2026; monorepo, CI e infraestrutura seguem propostas. Publicar arquivos requer autorização própria.

## Contexto
Equipe pequena, duas plataformas e contratos compartilhados.

## Decisão proposta
Monorepo, Docker para backend, GitHub Actions, ambientes separados.

## Alternativas consideradas
Repos separados: autonomia, maior custo de coordenação; Kubernetes: desnecessário sem demanda comprovada.

## Consequências
CI por paths com gates para contratos, runner macOS para iOS; produção protegida.

## Validação
Aprovação do proprietário antes da implementação correspondente; registrar evidência no HANDOFF e atualizar status.
