# Roadmap principal

[Issue-mãe #1](https://github.com/lucasouzadev/GGOT/issues/1) é a fonte de acompanhamento. Etapas por dependência; sem prazos artificiais. Meta: comunidade ativa antes da temporada 2027, sem promessa de lançamento. Não abrir votação real se gates não cumpridos.

| Marco | Entregas | Critério de saída |
|---|---|---|
| [M0 #2](https://github.com/lucasouzadev/GGOT/issues/2) | Nome, direção visual, produto, arquitetura, infra, segurança, ADRs | Contrato documental versionado, decisões validadas |
| [M0.1 #3](https://github.com/lucasouzadev/GGOT/issues/3) | Correções A01–A17, mapa, contratos, políticas e baseline visual | Revisão documental e aprovação por fatia |
| [M1 #4](https://github.com/lucasouzadev/GGOT/issues/4) | Monorepo, Agent Kit, CI, Docker, migrações, OIDC dev, shell, tokens | API health, Postgres real, login/logout, navegação e QA inicial |
| [M2 #5](https://github.com/lucasouzadev/GGOT/issues/5) | Catálogo, busca, detalhe, estados, conquistas | Fluxo registro completo, autorização, fallback |
| [M3 #6](https://github.com/lucasouzadev/GGOT/issues/6) | Listas simples, favoritos, diário; ranking/tier depois da alpha se validado | Ordenação, persistência, privacidade e conflitos |
| [M4 #7](https://github.com/lucasouzadev/GGOT/issues/7) | Seguir, feed, curtidas, comentários, notificações in-app, bloqueio/denúncia | Duas contas interagem, moderação e privacidade testadas |
| [M5 #8](https://github.com/lucasouzadev/GGOT/issues/8) | Edição/categorias/candidatos, votos, fechamento e histórico | Regulamento, concorrência, auditoria e carga em sandbox |
| [M6 #9](https://github.com/lucasouzadev/GGOT/issues/9) | Hardening, observabilidade, termos, beta interno | Segurança, restore, UX, QA físico, aprovação release |

Alpha privada após M3: identidade, catálogo, coleção, conquistas, favoritos e diário/lista simples; 5 jogos, 1 lista e 1 diário por conta de teste; sem exposição pública. Beta social após M4 com políticas e moderação operantes. Temporada após M5/M6 e gates aprovados.

Se precisar cortar escopo, adiar personalização avançada, push, compartilhamento web e integrações de troféus; não cortar autorização, moderação, privacidade, QA ou integridade do voto.

## M1 — mapa operacional
| Etapa | Issues |
|---|---|
| E01 — Foundation | [#10](https://github.com/lucasouzadev/GGOT/issues/10) · [#11](https://github.com/lucasouzadev/GGOT/issues/11) · [#12](https://github.com/lucasouzadev/GGOT/issues/12) · [#13](https://github.com/lucasouzadev/GGOT/issues/13) |
| E02 — Backend | [#14](https://github.com/lucasouzadev/GGOT/issues/14) · [#15](https://github.com/lucasouzadev/GGOT/issues/15) · [#16](https://github.com/lucasouzadev/GGOT/issues/16) · [#17](https://github.com/lucasouzadev/GGOT/issues/17) |
| E03 — Mobile | [#18](https://github.com/lucasouzadev/GGOT/issues/18) · [#19](https://github.com/lucasouzadev/GGOT/issues/19) · [#20](https://github.com/lucasouzadev/GGOT/issues/20) · [#21](https://github.com/lucasouzadev/GGOT/issues/21) · [#22](https://github.com/lucasouzadev/GGOT/issues/22) · [#23](https://github.com/lucasouzadev/GGOT/issues/23) |
| E04 — Authentication | [#24](https://github.com/lucasouzadev/GGOT/issues/24) · [#25](https://github.com/lucasouzadev/GGOT/issues/25) · [#26](https://github.com/lucasouzadev/GGOT/issues/26) |
| E05 — Identity | [#27](https://github.com/lucasouzadev/GGOT/issues/27) · [#28](https://github.com/lucasouzadev/GGOT/issues/28) |
| E06 — Account Lifecycle | [#29](https://github.com/lucasouzadev/GGOT/issues/29) · [#30](https://github.com/lucasouzadev/GGOT/issues/30) · [#31](https://github.com/lucasouzadev/GGOT/issues/31) |
| E07 — Quality | [#32](https://github.com/lucasouzadev/GGOT/issues/32) · [#33](https://github.com/lucasouzadev/GGOT/issues/33) · [#34](https://github.com/lucasouzadev/GGOT/issues/34) |

M0 #2, M0.1 #3 e fundação documental #10 concluídos e aceitos. A #11 tem toolchain e IDs do projeto aceitos pelo proprietário; não comprova reserva nas lojas ou titularidade do domínio. A tarefa atual é [#12](https://github.com/lucasouzadev/GGOT/issues/12): dry-run remoto do Agent Kit e revisão, sem instalação final nesta fatia. GitHub Issues mantém o estado vivo e os critérios restantes. Plano/backlog aprovados; verificações somente no GitHub Actions, sem computador do proprietário; implementação do produto não autorizada. Identity tem gate próprio.
