# Retomada da fundação documental — M1-T01

## Objetivo e escopo
Concluir a integração documental aprovada antes do Bootstrap. Esta retomada revisa o estado real do GitHub e corrige o acompanhamento; não autoriza implementação, instalação do kit, builds, merge, release ou deploy.

## Fontes verificadas
- Conversa original GOTY: objetivo de comunidade gamer, coleção, diário, conquistas e GOTY; iOS/Android, portfólio e Java. Direção visual mais recente: V0.4 Soft Retro; referências iniciais não substituem essa aprovação.
- Roadmap [#1](https://github.com/lucasouzadev/GGOT/issues/1), M1 [#4](https://github.com/lucasouzadev/GGOT/issues/4) e todas as issues #1–#34.
- [PR #35](https://github.com/lucasouzadev/GGOT/pull/35): mesclada em `915b335148135ace170bb4a3cfc70985c897b6657c54df29300a7d3374398634` antes desta retomada. Merge não comprova transferência integral.
- Main: dez arquivos documentais; oito caminhos do pacote aprovado e dois documentos complementares.
- Branch `docs/m1-foundation-roadmap`: README bilíngue previamente salvo em `bf92683a862da99edf3176306b914e06912fc144408d995c5d299d50d722c3c4`, ainda fora da main.
- Agent Kit consultado por MCP, sem instalação: `skills/agent-kit/SKILL.md`, blob `d9287f9d94436f2e5d9aff1e9eb411b96fc01332`; `standard/TRACK.md`, blob `73866765a9fbeb7bc714c7c1dfec5689f8a058de`. Esses blobs identificam a leitura, não um pin aprovado de instalação. Skills auxiliares não carregadas: não estão instaladas neste perfil; etapas documentais verificadas manualmente.

## G1 — corte desta retomada
Atualizar integração, handoff e changelog; preservar o README bilíngue existente e abrir PR exclusivamente documental. Manter #10 aberta e impedir avanço automático à #11. Não criar substitutos resumidos para os 41 originais ausentes.

## G2 — evidências
| Verificação | Estado | Evidência e limite |
|---|---|---|
| Contexto original e issues | PASS | Duas páginas do histórico e lista de 34 issues lidas via MCP |
| Estado Git/PR | PASS | PR #35 mesclada; nenhuma PR aberta no início da retomada |
| Manifesto de integração | BLOCKED | 41 dos 49 caminhos originais ausentes |
| Links Markdown relativos na main | FAIL | 27 ocorrências analisadas; 10 destinos ausentes |
| Recuperação do pacote | BLOCKED | Histórico contém somente links `sandbox:/mnt/data/`; ZIP/patch não encontrados em Documents/Downloads |
| Instalação e linter do kit | NOT RUN | Fora desta fatia documental |
| Revisão independente | BLOCKED | Não realizada; auto-revisão manual não equivale a revisão independente |
| Aplicação, CI, builds, E2E e QA físico | NOT RUN | Nenhuma implementação nesta retomada |

A checagem de links compara destinos de links Markdown relativos com os arquivos da árvore Git. Não valida âncoras, URLs externas, referências em crases, OpenAPI ou arquivos ainda indisponíveis. Portanto não substitui a validação integral do pacote.

## Destinos ausentes encontrados
- `tasks/plan.md` → `docs/DECISIONS.md`
- `tasks/plan.md` → `docs/MODULE-MAP.md`
- `tasks/plan.md` → `docs/specs/SPEC-bootstrap.md`
- `tasks/plan.md` → `docs/specs/SPEC-identity.md`
- `tasks/plan.md` → `docs/CONTRACT-RULES.md`
- `tasks/plan.md` → `docs/contracts/openapi.yaml`
- `tasks/plan.md` → `docs/ACCESS-LIFECYCLE.md`
- `tasks/plan.md` → `docs/visual/BASELINE-V04.md`
- `tasks/plan.md` → `docs/INFRA.md`
- `tasks/plan.md` → `docs/QA.md`

## Desbloqueio e sequência
1. Receber `GGOT.club-M1-planejamento.zip` ou `GGOT-M1-documentacao-restante.patch` da conversa original.
2. Para o ZIP, conferir o SHA-256 esperado `2c7717db9ca1b853ddb495726b7a1811a22375ac9a5a50abd48197fda7239fe5`; divergência exige investigar a versão. Para o patch, conferir origem, manifesto e conteúdo sem alegar identidade com o ZIP sem comparação.
3. Transferir os 41 originais na branch documental; conferir integridade, referências, assets autorizados e ausência de dados sensíveis.
4. Revisar a PR e obter aceite do proprietário; só fechar #10 com evidência completa.
5. Em #11, preparar versões/pin/IDs/SO mínimos e decisões de licença; execução do Bootstrap depende de G1. Identity mantém aprovação separada após Bootstrap.

Este registro é evidência pontual da retomada. O acompanhamento vivo continua nas issues; o manifesto continua em [Integração documental](../INTEGRACAO-DOCUMENTAL.md).
