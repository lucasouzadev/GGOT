# ADR-009 — Recuperação em temporada

## Status
PROPOSED — 10/12/2026

## Contexto
Backup diário pode perder votos.

## Decisão proposta
PITR e RPO/RTO diferenciados conforme [AWARDS-RULES](../AWARDS-RULES.md); aprovar orçamento.

## Alternativas consideradas
Backup diário apenas: não recomendado para temporada.

## Consequências
Maior custo; votação pública bloqueada até restore e regra de incidente.

## Validação
Teste isolado de recuperação e integridade do snapshot.
