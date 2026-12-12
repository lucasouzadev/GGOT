# ADR-001 — Backend e persistência

## Status
PARTIALLY APPROVED — 10/12/2026

Java + Spring Boot + PostgreSQL aprovados em 10/12/2026; Java 21, versões, Flyway e detalhes de modularidade continuam recomendações a validar.

## Contexto
Java aprovado; produto social exige integridade e baixo custo operacional.

## Decisão proposta
Java 21 LTS, Spring Boot suportado no bootstrap, monólito modular, PostgreSQL, Flyway.

## Alternativas consideradas
Microsserviços: autonomia futura, mas complexidade operacional e transações distribuídas. BaaS como domínio: rapidez, mas reduz demonstração Java.

## Consequências
Um deploy e consistência local; testar fronteiras e escalabilidade antes de dividir.

## Validação
Aprovação do proprietário antes da implementação correspondente; registrar evidência no HANDOFF e atualizar status.
