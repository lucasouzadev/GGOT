# ADR-006 — Integridade da votação

## Status
PROPOSED — 09/12/2026

## Contexto
Uma escolha por categoria, janela temporal e histórico confiável.

## Decisão proposta
PK por usuário/categoria, lock exclusivo da edição utilizado tanto pelo voto quanto pelo fechamento, snapshot imutável, contagem parcial oculta proposta.

## Alternativas consideradas
Contadores no cliente: inseguros; atualização distribuída: risco de inconsistência; ranking por pontos: possível no futuro com regulamento próprio.

## Consequências
Serialização por edição pode limitar throughput; medir carga; regras de empate e elegibilidade a aprovar.

## Validação
Aprovação do proprietário antes da implementação correspondente; registrar evidência no HANDOFF e atualizar status.

Refinamento M0.1 em [AWARDS-RULES](../AWARDS-RULES.md), ainda proposto.
