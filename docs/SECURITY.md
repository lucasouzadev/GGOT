# Segurança, privacidade e moderação

## Fronteiras de confiança

Cliente mobile não confiável → HTTPS API Java → banco/storage privado. OIDC e IGDB são serviços externos não confiáveis quanto a payload; validar contrato, TLS e destino. Administração é fronteira separada com RBAC e MFA. CI e runtime não compartilham segredos desnecessários.

| Ameaça | Controle | Evidência exigida |
|---|---|---|
| IDOR/BOLA | Autorização objeto a objeto, deny by default | A tenta ler/editar lista privada de B, voto, mídia, notificação |
| Token roubado | OIDC code + PKCE em navegador externo; tokens curtos, refresh rotation/revogação se suportado; storage seguro | Expiração, logout, issuer/audience incorretos, replay e revogação |
| Contas automatizadas | Verificação de conta, rate limiting por identidade/IP, sinais de abuso, revisão manual | Rajada e múltiplas contas simuladas; evitar ban automático só por IP |
| Voto duplicado/pós-prazo | PK composta, lock de edição, relógio DB, transação, snapshot | Teste concorrente incluindo fechamento e retries |
| XSS/injeção/SSRF | DTO allowlist, consultas parametrizadas, escape na renderização, destinos externos fixos | Payloads hostis, URL não permitida, nomes maliciosos |
| Exposição por cache | Chaves com escopo, leitura revalida bloqueios/privacidade, mídia privada assinada | Privado após público, bloqueio, logout, expiração de URL |
| Upload malicioso | Tamanho, MIME real, assinatura, decodificação/reencode, quarentena, sem SVG/HTML no MVP | Arquivo falso, oversized, metadados EXIF, acesso cruzado |
| Abuso/moderação | Denúncia, bloqueio bilateral, limites, revisão humana e logs de decisões | Report, block, remoção e acesso administrativo |
| Supply chain | Lockfiles, SBOM, scan de segredo/deps, CI mínimo, pin de actions | PR gate, revisão de vulnerabilidade antes de release |
| Perda de dados | Backup, migrations controladas, restauração testada | Restore real em ambiente isolado |

## Identidade e autorização

OIDC Authorization Code + PKCE S256, navegador do sistema, redirect registrado e protegido; não usar WebView para login nem client secret no app. Validar assinatura, issuer, audience, expiração e algoritmo permitido; mapear `(issuer,sub)` para UUID local. Não confiar em e-mail como chave de identidade. Tokens fora de banco local comum; Keychain/Keystore via plugin seguro. Logout limpa tokens/cache privado e revoga sessão local imediatamente; revogação no provedor é recuperável conforme ACCESS-LIFECYCLE. Reautenticação para excluir/exportar conta e ações sensíveis. Não inventar armazenamento de senha; se operação própria for escolhida, ADR de hardening e recuperação de conta obrigatório. Permissões USER, MODERATOR, ADMIN distintas; roles server-side, MFA admin e auditoria; moderador não gerencia premiação sem permissão específica. Referências: RFC 8252 e RFC 9700.

## Dados e LGPD — requisitos de projeto, não parecer jurídico

Minimizar: e-mail/identificador de auth, handle, bio, avatar opcional, registros de jogos e conteúdo, interações e segurança. Não coletar CPF, contatos, localização precisa ou data de nascimento sem necessidade aprovada. Definir base legal por finalidade, política de privacidade, termos e contato do controlador antes do beta público. Definir público etário, proteção de menores, país de hospedagem e transferências internacionais antes da abertura de cadastro. Consentimento separado para marketing e preferências opcionais; não usar consentimento genérico como única justificativa. Exportação e exclusão de conta dentro do app; revogar imediatamente sessões, iniciar fluxo de expurgo de ativos, dados e fornecedor de identidade. Explicitar retenção residual de backups e obrigações legais. Agregados de votação sem vínculo pessoal conforme regulamento aprovado.

Retenções propostas, revisar juridicamente: logs operacionais 30 dias; chaves de idempotência 24h; backups 30 dias; auditoria de moderação 180 dias ou justificativa; dados de conta enquanto ativa, expurgo operacional até 30 dias após solicitação, com exceções legais documentadas. Obrigações de registros de acesso podem exigir retenção distinta; não aplicar automaticamente 30 dias a tudo. Não prometer prazo legal sem revisão. Rotina de expurgo testada e auditable, sem reintroduzir conta excluída ao restaurar backup.

## Conteúdo comunitário

Antes de lançamento: regras contra assédio, spam, discriminação, ameaças, doxxing, conteúdo ilegal; denúncia acessível em post, comentário, lista e perfil; bloquear usuário; fila de revisão com status e justificativa; recurso/contato de suporte; idade e classificação indicativa avaliadas. Moderador remove conteúdo com motivo e trilha; não expor denunciante. Política de spoilers por opção do autor pode entrar no M4. Conteúdo de usuários não vira automaticamente recomendação de plataforma. Imagens de jogos não são ativos próprios da marca; respeitar licenciamento, atribuição e takedown. IGDB informa possibilidade de parceria comercial gratuita e pede atribuição ao usuário; verificar acordo aplicável, armazenamento e direitos de imagem antes de produção. Fontes: https://www.igdb.com/api e https://api-docs.igdb.com/.

## Release gate

Nenhum beta público sem autenticação/isolamento testados, moderação funcional, fluxo de privacidade, revisão das exigências atuais Apple/Google, termos e política, titularidade de marca/domínio e avaliação de fornecedores. Sem alegar conformidade legal ou certificação por ter este documento.

## Revisão M0.1

[ACCESS-LIFECYCLE](ACCESS-LIFECYCLE.md) detalha autorização, sessões, expurgo, moderação e retenção; [AWARDS-RULES](AWARDS-RULES.md) define cutoff proposto. Em divergência, estes contratos revisados prevalecem após aprovação; não interpretar como política jurídica final.
