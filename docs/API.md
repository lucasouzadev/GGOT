# Contrato REST — proposta v1

Especificação de planejamento; OpenAPI 3.1 preliminar em [contracts/openapi.yaml](contracts/openapi.yaml); expandir e aprovar por fatia antes de implementar. Prefixo `/api/v1`, JSON camelCase, enum UPPER_SNAKE_CASE, UUID, UTC ISO-8601. Token Bearer de OIDC. Nunca receber userId para atribuir dono em mutação pessoal: resolver do token. Perfil e conteúdo privados respondem 404 a terceiros quando a revelação de existência for indevida.

## Convenções

- GET paginado: `?cursor=<opaque>&limit=20` (máximo 50 proposto); resposta `{items, nextCursor}`; ordenação determinística. Cursor assinado ou validado, amarrado a filtro e escopo. Sem total obrigatório.
- `201` criação + Location; `200` leitura/alteração; `204` remoção ou PUT sem corpo; `400` formato inválido, `401` ausência/token inválido, `403` ação proibida, `404` ausente/inacessível, `409` conflito de domínio, `412` versão obsoleta, `428` precondição ausente, `422` regra semântica, `429` limite com Retry-After, `503` indisponível. Erros RFC 9457 Problem Details com `type,title,status,detail,instance,code,traceId`; não vazar stack, segredo ou SQL.
- POST não naturalmente idempotente recebe `Idempotency-Key` estável por intenção; transação reclama chave única e valida hash. Mesma chave/payload retorna resultado anterior; diferente 422; em processamento 409 + retry. Retenção proposta 24h (validar). PUT/DELETE idempotentes por identidade lógica, `If-Match` nas alterações concorrentes; ETag na leitura. Contratos de versões móveis compatíveis por adição; mudanças breaking exigem estratégia.

## Endpoints planejados

| Método + caminho (após prefixo) | Regra |
|---|---|
| GET /me; PATCH /me/profile | Sessão e perfil próprio |
| GET /profiles/{handle} | Perfil conforme privacidade/bloqueio |
| GET /games?q=...; GET /games/{id}; GET /platforms | Catálogo, resultados parciais sinalizados |
| GET /me/games; GET /me/games/{id} | Coleção própria |
| PUT /me/games/{gameId}/platforms/{platformId} | Upsert estado; ETag quando existir |
| DELETE /me/games/{id} | Remove registro próprio e conquistas; diário preservado segundo política |
| GET /profiles/{handle}/games | Coleção pública filtrada |
| POST /lists; GET /lists/{id}; PATCH /lists/{id}; DELETE /lists/{id} | Criar/ler/editar/remover lista, somente dono altera |
| PUT /lists/{id}/items | Substitui ordenação e tiers atomicamente, If-Match |
| GET /me/lists; GET /profiles/{handle}/lists | Listas próprias/públicas |
| PUT /me/saved-lists/{id}; DELETE /me/saved-lists/{id}; GET /me/saved-lists | Marcador respeita acesso atual |
| PUT /me/follows/{id}; DELETE /me/follows/{id} | Relação idempotente |
| GET /me/follow-requests; PUT /me/follow-requests/{id} | Aprovar/rejeitar pedido de perfil privado |
| PUT /me/blocks/{id}; DELETE /me/blocks/{id}; GET /me/blocks | Bloqueio servidor |
| GET /feed?scope=community|following | Feed cronológico |
| POST /posts; GET /posts/{id}; PATCH /posts/{id}; DELETE /posts/{id} | Diário e publicação de lista/atividade |
| PUT /posts/{id}/likes/me; DELETE /posts/{id}/likes/me | Curtir/descurtir |
| GET /posts/{id}/comments; POST /posts/{id}/comments; DELETE /comments/{id} | Discussão e remoção autorizada |
| GET /me/notifications; PUT /me/notifications/{id}/read; PUT /me/notifications/read-all | Caixa de entrada |
| GET /awards; GET /awards/{year}; GET /awards/{year}/categories/{id}/nominations | Edições e candidatos |
| GET /me/awards/{year}/votes; PUT /awards/{year}/categories/{id}/vote | Ler próprios votos; escolher/trocar candidato durante janela |
| GET /awards/{year}/results | Somente snapshot publicado |
| POST /reports | Denunciar alvo acessível |
| GET /admin/reports; POST /admin/reports/{id}/actions | Moderação com RBAC e auditoria |
| POST /admin/awards; PATCH /admin/awards/{id}; PUT /admin/awards/{id}/categories/{id}; PUT /admin/awards/{id}/state | Gestão edição; validar transições; MFA admin |
| POST /media/uploads; POST /media/{id}/complete | URL assinada, verificação antes de publicar |
| POST /me/export-requests; POST /me/deletion-requests | Privacidade, reautenticação e confirmação |

No arquivo OpenAPI, paths repetidos acima são operações distintas; `scope` aceita enum community/following. A gestão de candidatos requer `PUT /admin/awards/{id}/categories/{categoryId}/nominations` antes da abertura, com bloqueio de alterações após OPEN. Administração não pode votar em nome do usuário.

## Exemplos mínimos

PUT `/api/v1/me/games/{gameId}/platforms/{platformId}`

```json
{"status":"COMPLETED","rating":5,"completedOn":"2026-12-01","visibility":"PRIVATE","achievements":["FULL_COMPLETION"]}
```

Proposta rating inteiro 1–5, nulo quando não avaliado. Status: WISHLIST, PLAYING, COMPLETED, PAUSED, ABANDONED. Resposta 200 com id, gameId, platformId, status, achievements (inclui source), updatedAt, version. 201 para novo registro. Proteger atualização concorrente e retorno de duplicação por retry.

PUT `/api/v1/awards/2027/categories/{id}/vote`

```json
{"nominationId":"7de8ca20-344c-4f27-b9af-2ad23ade2141"}
```

Resposta 200 com categoryId, nominationId, updatedAt. Se encerrada: 409 `VOTING_CLOSED`; candidato de outra categoria: 422 `INVALID_NOMINATION`; conta inelegível: 403 `VOTER_INELIGIBLE`. Nunca retornar votos de outros usuários.

## Contratos com o mobile

Gerar cliente ou DTOs a partir de OpenAPI validado; manter exemplos/fixtures locais; contract tests para campos, erros e paginação. Requisição de catálogo cancelável e debounced; timeout apresenta retry. Flutter mantém draft em conflito e oferece recarregar. Nenhum endpoint ou servidor está ativo hoje.

## Revisão M0.1

[CONTRACT-RULES](CONTRACT-RULES.md) prevalece em precondições e retries. Propostas adicionais: POST /me/logout, POST /me/logout-all, GET /me/export-requests/{id}, GET /deletion-receipts/{receipt}, GET/POST /me/diary, GET/PATCH/DELETE /me/diary/{id}, GET/PUT /me/favorites. Diário preservado ao remover coleção, respeitando a política de acesso.
