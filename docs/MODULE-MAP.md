# Capability map — aprovado em 10/12/2026 (mapa somente)

| ID estável | Dono | Dependências de contratos públicos |
|---|---|---|
| identity | conta, perfil, sessão, follows/blocks, política | — |
| catalog | jogos, plataformas e fornecedor | — |
| collection | progresso, conquistas, histórico | identity, catalog |
| curation | listas, tiers, favoritos, marcadores | identity, catalog |
| awards | edição, candidato, voto, snapshot | identity, catalog |
| social | diário, posts, comentários, likes, feed | identity, collection, curation, awards, catalog |
| notifications | caixa de entrada, entrega | identity, eventos social; leitura de alvo por contrato social |
| moderation | denúncias e ações | identity, interfaces dos alvos |
| media | objetos e autorização | identity; dono fornece contexto de acesso por chamada, sem dependência inversa |

Ordem: identity/catalog → collection/curation/awards/media → social → notifications/moderation. Roadmap de produto pode implementar awards depois de social: referência opcional de evento/contrato, sem dependência de implementação ativa; funcionalidade desativada por configuração de servidor até spec aprovada. Sem import de entidades/repositories externos. Exclusão coordenada por identity via eventos/acks, não por dependência inversa. Teste estrutural de ciclos e API pública. Specs em [specs](specs/README.md) são rascunhos para validação após aprovação deste mapa, não autorização para código. M1 bootstrap separado.

Aprovação D23: mapa e ordem de domínio aceitos, contratos específicos e políticas aguardam aprovação por fatia. Social não exige implementação ativa de Awards; contrato opcional somente em M5. Plano e tarefas em [plan](../tasks/plan.md) e [todo](../tasks/todo.md).
