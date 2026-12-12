# M0.1 — reconciliação dos 17 achados

10/12/2026. Revisão documental aprovada; propostas técnicas não aprovadas individualmente. Relatório original preservado em [auditoria](2026-12-10-fundamentals-audit.md). Resolvido documentalmente significa regra proposta explicitada, não teste ou risco de produção eliminado.

| Achado | Entrega | Estado residual |
|---|---|---|
| A01 | ACCESS-LIFECYCLE: matriz, bloqueio e mídia | proposta; A/B NOT RUN |
| A02 | ACCESS-LIFECYCLE: sessões, expurgo, recibo, restore | fornecedor/retenção BLOCKED; testes NOT RUN |
| A03 | AWARDS-RULES: cutoff, lock e snapshot | regulamento BLOCKED; concorrência NOT RUN |
| A04 | AWARDS-RULES: perfil de carga/SLO | carga NOT RUN |
| A05 | PRODUCT/ROADMAP: alpha, beta, temporada | aprovação do corte pendente |
| A06 | MODULE-MAP, specs, OpenAPI preliminar | mapa/specs a aprovar; contratos restantes pendentes |
| A07 | visual/BASELINE-V04 e wireframe | parcial; original/goldens/nativo BLOCKED |
| A08 | AWARDS-RULES: parâmetros e métricas | capacidade NOT RUN |
| A09 | INFRA/QA: CI sem segredos e device lab | instalação, build e Maestro NOT RUN |
| A10 | ACCESS-LIFECYCLE: inventário, operação e SLAs | jurídico/idade/base legal BLOCKED |
| A11 | CONTRACT-RULES: ETag/428/412 | teste de conflito NOT RUN |
| A12 | CONTRACT-RULES: atomicidade/outbox/lease | testes de replay NOT RUN |
| A13 | MODULE-MAP/DATA-MODEL: dono, diário/favoritos | modelo proposto, teste estrutural NOT RUN |
| A14 | INFRA: cache/atribuição/dedup/fallback | licença e fornecedor BLOCKED |
| A15 | INFRA/AWARDS-RULES: orçamento/restore/PITR | cotação/restore BLOCKED |
| A16 | AGENTS/INFRA: instalação fixada, CI/hand-off | repo/commit kit não decidido; instalação NOT RUN |
| A17 | ARCHITECTURE/API: prefixo /api/v1 | inspeção estática; rotas NOT RUN |

## G1 de retomada M1

Mapa e spec bootstrap em revisão. Superfície: shell, cinco destinos visuais, autenticação, perfil, API health, banco, migrations, CI e contratos. Estados loading/empty/error/success/offline; teclado, safe areas, texto 200%, sessão expirada, Unicode, usuário A/B, retry, back/deep link e retomada. Matriz conforme baseline visual. Riscos: segredos, authZ, custo, dependências, compatibilidade, idempotência. Testes candidatos em specs; rollback de aplicação/schema compatível, nenhum release nesta fase. G1 implementação BLOCKED até aprovação de mapa, stack, spec e plano por fatia; G2 de software NOT RUN, runtime nativo BLOCKED. Nenhuma infraestrutura provisionada. Revisão independente BLOCKED, revisão manual sem contexto independente.
