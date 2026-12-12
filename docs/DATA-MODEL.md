# Modelo relacional — desenho lógico

Proposto, não migração executada. UUID para IDs públicos; timestamps UTC `timestamptz`; datas de calendário `date`; nomes normalizados em colunas próprias; FK e deleções explícitas. Índices devem ser avaliados com EXPLAIN em dados representativos. Não usar nome de jogo como chave.

| Tabela | Campos centrais / invariantes |
|---|---|
| users | id, issuer, subject, status, created_at; UNIQUE(issuer,subject) |
| profiles | user_id PK/FK, handle_normalized UNIQUE, display_name, bio, avatar_id, visibility, version |
| games | id, title, release_date, slug; sem unicidade pelo título |
| game_sources | game_id, provider, external_id, fetched_at; UNIQUE(provider,external_id) |
| platforms / game_platforms | plataforma e relação N:N, UNIQUE(game_id,platform_id) |
| user_games | id, user_id, game_id, platform_id NOT NULL, status, rating nullable, completed_on nullable, visibility, version; UNIQUE(user_id,game_id,platform_id), FK para game_platforms (inclui UNSPECIFIED) |
| achievements | user_game_id, kind (PLATINUM, FULL_COMPLETION), source (SELF_DECLARED inicialmente), earned_on; UNIQUE(user_game_id,kind) |
| game_lists | id, owner_id, title, description, kind, visibility, version, published_at |
| list_items | list_id, game_id, position, tier nullable; UNIQUE(list_id,game_id), UNIQUE(list_id,position), posição >= 0 |
| saved_lists | user_id, list_id; PK composta |
| follows | follower_id, followed_id, state (PENDING/ACCEPTED), PK composta, CHECK diferentes |
| blocks | blocker_id, blocked_id, PK composta, CHECK diferentes |
| posts | id, author_id, body, kind, objeto de origem tipado via FKs/check, visibility, created_at, edited_at, deleted_at; não guardar cópia privada em público |
| comments | id, post_id, author_id, body, created_at, deleted_at |
| likes | user_id, post_id; PK composta |
| notifications | id, recipient_id, actor_id, kind, target_id, event_id, read_at, created_at; UNIQUE(recipient_id,event_id,kind) |
| award_editions | id, year UNIQUE, state, opens_at, closes_at, published_at; CHECK opens_at < closes_at |
| award_categories | id, edition_id, slug, title; UNIQUE(edition_id,slug) |
| nominations | id, category_id, game_id; UNIQUE(category_id,game_id), UNIQUE(category_id,id) |
| votes | user_id, category_id, nomination_id, updated_at; PK(user_id,category_id), FK(category_id,nomination_id) -> nominations(category_id,id) |
| award_results | category_id, nomination_id, vote_count, rank, computed_at; PK(category_id,nomination_id) |
| vote_audit | id, category_id, actor_reference, action, changed_at; acesso restrito, retenção definida; evitar duplicar PII |
| reports | id, reporter_id, target_type, target_id, reason, state, assigned_to, created_at; referência alvo validada |
| moderation_actions | id, report_id, moderator_id, action, reason, created_at; append-only para aplicação |
| media_assets | id, owner_id, object_key UNIQUE, mime, size, state, created_at |
| outbox | id, type, payload mínimo, created_at, status, attempts, next_attempt_at, lease_until |
| idempotency_keys | user_id, operation, key, request_hash, result_ref/status, expires_at; UNIQUE(user_id,operation,key) |

## Regras transacionais

- Versão otimista em registros editáveis (If-Match); conflito 409/412 conforme contrato. Ordenação de listas em uma transação usando restrição de posição diferível ou staging para evitar colisões. Validar conjunto completo e dono. Uma publicação por intenção via idempotency key e hash de payload; chaves reaproveitadas com payload diferente rejeitadas.
- Voto, cutoff, exclusão e snapshot seguem [AWARDS-RULES](AWARDS-RULES.md); snapshot gravado atomicamente ao fechar, antes da publicação.
- Votos privados; escolha pessoal opt-in. Exclusão segue [ACCESS-LIFECYCLE](ACCESS-LIFECYCLE.md).
- Contadores de perfil deduplicam por game_id. Feed e notificações respeitam blocks e visibilidade no momento da leitura; exclusão de alvo invalida links. Não criar cache que contorne autorização.

## Índices iniciais

`user_games(user_id,status,updated_at DESC)`, `posts(created_at DESC,id DESC)`, `posts(author_id,created_at DESC,id DESC)`, `comments(post_id,created_at,id)`, `follows(followed_id,state)`, `notifications(recipient_id,created_at DESC,id DESC)`, `votes(category_id,nomination_id)`, `outbox(status,next_attempt_at)`. Busca por título normalizado; avaliar pg_trgm/full-text antes de adotar motor externo.

## Migrações e lifecycle

Flyway versionado; validate em CI com PostgreSQL real e teste de upgrade. Não modificar migração aplicada. Expand/contract para mudanças incompatíveis, backup + restauração testada antes de operações destrutivas. Política de retenção e expurgo para conteúdo, logs, tokens e auditoria em SECURITY. Nenhum DDL foi executado.

## Extensões M0.1 (lógicas, sem DDL)

- `sessions(id,user_id,provider_sid,state,expires_at,revoked_at)` com unique por identificador verificável; `account_requests(id,user_id,kind,state,created_at,completed_at)`, `request_module_acks(request_id,module_id)` PK composta, tombstone protegido conforme política de retenção.
- `diary_entries(id,owner_id,game_id,platform_id nullable,body,occurred_on,visibility,version)` referencia jogo, não user_game; apagar coleção não apaga diário automaticamente; exclusão de conta remove ambos. Post derivado referencia diário e aplica a visibilidade mais restritiva. `favorites(user_id,game_id,position)` unique por jogo e posição; máximo 4 proposto.
- `award_snapshots(id,edition_id,revision,closed_at)` unique edição/revisão; `award_results` PK(snapshot_id,category_id,nomination_id), FK de categoria/candidato e edição coerentes; edição aponta snapshot publicado. `outbox_consumed(event_id,consumer_id)` PK composta; lease com fencing; idempotency_keys resultado/estado atomicamente com efeito. `votes` permanece PK existente; não guardar PII em snapshots.
- Follows/blocks pertencem a identity; mídia, notificações, saved lists e posts não mantêm cópia de alvo privado; aplicar matriz a cada acesso.
