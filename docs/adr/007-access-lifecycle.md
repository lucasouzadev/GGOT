# ADR-007 — Política de acesso e lifecycle

## Status
PROPOSED — 10/12/2026

## Contexto
Visibilidade atravessa feed, mídia, listas e sessões.

## Decisão proposta
Identity possui grafo de acesso; revogação local e expurgo por eventos com confirmação. Ver [ACCESS-LIFECYCLE](../ACCESS-LIFECYCLE.md).

## Alternativas consideradas
Políticas isoladas por módulo: rejeitadas por divergência; token autossuficiente sem revogação: rejeitado.

## Consequências
Consulta de sessão e regras por request; custo de latência a medir.

## Validação
Matriz A/B, logout, exclusão, restore.
