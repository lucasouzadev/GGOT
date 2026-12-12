# ADR-004 — Autenticação e autorização

## Status
PROPOSED — 09/12/2026

## Contexto
Evitar auth artesanal; identidade externa não substitui domínio Java.

## Decisão proposta
OIDC Authorization Code + PKCE, JWT validado no Spring Security, autorização por objeto em Java.

## Alternativas consideradas
Spring Authorization Server próprio: controle, maior risco/custo operacional; provedor gerenciado: menos manutenção, dependência externa.

## Consequências
Fornecedor em aberto, testes de revogação e isolamento, sem segredo no app.

## Validação
Aprovação do proprietário antes da implementação correspondente; registrar evidência no HANDOFF e atualizar status.
