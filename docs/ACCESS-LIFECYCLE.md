# Acesso, identidade e ciclo de vida — proposta M0.1

Status: proposta para aprovação por domínio, não comportamento implantado. Identity é dono exclusivo de profiles, follows, blocks, sessões e política de acesso; social usa contratos públicos. O módulo dono do recurso fornece visibilidade, estado e dono; identity avalia a relação e o estado da conta, sem consultar repositórios de outros módulos.

## Matriz normativa proposta

| Viewer | Público de perfil público | Seguidores | Privado | Qualquer conteúdo de perfil privado |
|---|---|---|---|---|
| Dono ativo | sim | sim | sim | sim |
| Autenticado ativo, seguidor aceito | sim | sim | não | público/seguidores, nunca privado |
| Autenticado ativo, não seguidor ou pendente | sim | não | não | não |
| Anônimo | não no MVP | não | não | não |
| Bloqueio em qualquer direção | não | não | não | não |
| Conta suspensa/excluindo/excluída | não | não | não | não |

Ordem: sessão válida → estado ativo de viewer e dono → bloqueio bidirecional → visibilidade do perfil → visibilidade do recurso → visibilidade do objeto de origem. O dono só ignora a própria restrição de visibilidade, não estado da conta ou bloqueio de terceiros. Perfil privado permite somente handle/avatar mínimos para pedido de follow, se não bloqueado; conteúdo permanece negado. Catálogo e resultados agregados independem de perfil; acesso anônimo fica fora do MVP. 404 para alvo oculto; 401 para sessão inválida; 403 para ação proibida sem revelar alvo oculto. Moderação é caminho separado, escopo mínimo e trilha auditável. Nunca expor contadores, snippet, mídia, notificações ou lista guardada que revelem alvo oculto. Revalidar em cada leitura, interação e replay. Bloqueio remove relações em ambos sentidos na mesma transação; desbloquear não restaura follows. Cache local por conta, limpar no logout; URLs de mídia privada com validade proposta de 60s, sem cache compartilhado; cópias já baixadas não podem ser recolhidas. Evitar URLs assinadas para conteúdo sensível se revogação imediata for requisito; proxy autorizado nesses casos.

## Sessões

OIDC gerenciado proposto; navegador do SO + Authorization Code/PKCE S256, state e nonce, redirect allowlist, issuer/audience/exp/alg/JWKS validados; token no Keychain/Keystore. Sessão local tem id estável vinculado a claim sid ou registro seguro do token, expiração, revogação e versão de conta. Provedor deve demonstrar refresh rotation/reuse detection e identificador de sessão verificável; se não suportar, selecionar outro ou revisar ADR. Cada request protegido verifica sessão e conta local, inclusive JWT ainda válido. Access token alvo 5 min, refresh conforme política aprovada, revogação local imediata após commit. Logout desta sessão revoga local e refresh no provedor por job recuperável; logout global/alteração de credencial revoga todas; notificação do provedor autenticada e deduplicada se usada. MFA/passkeys quando suportado, MFA admin obrigatório. Recuperação não contorna MFA; rate limit por conta/rede confiável. Não logar token. Testar dois dispositivos, token expirado/revogado, replay e falha do provedor.

## Exclusão e exportação

ACTIVE → DELETING → DELETED; SUSPENDED é estado separado. Pedido com reautenticação recente (5 min proposta) e confirmação; POST idempotente cria job e marca conta DELETING/revoga sessões atomicamente. Impede novo login e mutações, conteúdo imediatamente invisível. Identity coordena por job durável, não importando repositórios: cada módulo consome evento e confirma expurgo por chave (requestId,module); retry com backoff, alerta e reconciliação. Ordem proposta: awards aplica regra de cutoff; social/notifications/curation/collection/media removem dados e referências; identity elimina PII por último, guarda tombstone mínimo protegido do par issuer/subject (HMAC com chave segregada, política de retenção pendente) para impedir recriação por token antigo. Não guardar e-mail no tombstone; novo cadastro só via fluxo explícito aprovado. IdP e objetos de storage são efeitos externos recuperáveis; não declarar concluído antes de confirmação. Exportação autenticada, job com arquivo privado expirável (24h proposta), download autorizado; nunca incluir terceiros além do necessário. Status consultável por recibo opaco de exclusão com validade curta, sem restabelecer sessão; endpoint sujeito a rate limit. Restore aplica ledger de exclusões antes de liberar tráfego. SLA proposto: ocultação imediata; expurgo operacional até 30 dias, backups conforme retenção aprovada. Base legal, exceções e prazos finais dependem de revisão jurídica. Não prometer eliminação imediata de backups.

## Inventário e operação

| Dados | Finalidade | Retenção proposta, não política legal | Destino |
|---|---|---|---|
| Identificador OIDC, perfil | conta e identidade | enquanto ativa + expurgo | DB/IdP |
| Coleção, diário, listas, relações | serviço principal | até remoção/conta | DB/cache por conta |
| Voto pessoal | integridade e escolha | até exclusão ou janela de retenção definida | DB restrito |
| Resultado agregado | histórico | indeterminado se anonimização efetiva | DB público após publicação |
| Denúncia e trilha | segurança | 90 dias hipótese, exceção legal auditada | DB restrito |
| Logs técnicos | operação | 14 dias hipótese | coletor privado |
| Backup | recuperação | 30 dias hipótese | storage criptografado |
| Avatar/mídia | perfil | até exclusão | storage privado |

Base legal por finalidade, idade mínima, política de menores, atendimento e recurso ainda OPEN; nenhuma abertura pública antes de revisão jurídica e de lojas. Moderador designado, denúncia com recibo, fila, triagem urgente, ação motivada, recurso por canal de suporte; proposta de triagem em 24h e resposta em 7 dias úteis, confirmar capacidade. Sem SDK de publicidade; inventariar qualquer analytics antes de ativar. Testes: matriz A/B, block/unfollow, alteração de visibilidade, deep link, mídia, sessões, exportação, deleção com falha parcial e restore.
