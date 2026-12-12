# Arquitetura de software

## Baseline recomendada (sujeita aos ADRs)

Backend Java 21 LTS + Spring Boot em versão estável suportada na data do bootstrap, Maven Wrapper, Spring Security Resource Server, Spring Data JPA, PostgreSQL, Flyway, Bean Validation, Actuator/Micrometer, OpenAPI 3.1 (tooling compatível), JUnit, Testcontainers e Docker. Spring Modulith para verificar fronteiras se compatível; sem exigir framework adicional para criar módulos. Mobile Flutter/Dart, Riverpod, Dio, Drift apenas para cache local e armazenamento seguro via APIs do SO. Não usar versões flutuantes: fixar Java/distribuição, SDKs, BOM, dependências e imagens no M1.

## Topologia

```mermaid
flowchart TD
  I[iOS Flutter] -->|HTTPS REST /api/v1| B[Java Spring Boot]
  A[Android Flutter] -->|HTTPS REST /api/v1| B
  I -->|OIDC browser + PKCE| ID[Identity provider]
  A -->|OIDC browser + PKCE| ID
  B -->|JWKS / issuer validation| ID
  B --> P[(PostgreSQL)]
  B --> C[IGDB adapter]
  B --> S[Private object storage]
  B --> O[Logs / metrics / alerts]
  B --> W[DB outbox worker]
  W --> P
```

O provedor de identidade autentica; Java verifica tokens, cria usuário local e aplica autorização. Mobile não acessa PostgreSQL ou IGDB diretamente. Uploads usam autorização Java e URLs assinadas curtas quando necessário. Monólito modular, uma implantação, um banco; tarefas duráveis em tabelas próprias, sem Redis/Kafka/Kubernetes de saída.

## Módulos e fronteiras

| Módulo | Dono das regras | Depende de contratos públicos de |
|---|---|---|
| identity | usuário, perfil, sessões, follows, bloqueios, política de acesso | — |
| catalog | jogo, plataforma, aliases, fornecedor | — |
| collection | estado, conquista e histórico de jogo | identity, catalog |
| curation | lista, ranking, tier, marcador | identity, catalog |
| awards | edição, categoria, candidato, voto e fechamento | identity, catalog |
| social | diário, posts, likes, comentários, feed | identity, catalog, collection, curation, awards (apenas interfaces) |
| notifications | notificações de interações | identity, eventos de social |
| moderation | denúncias, revisão e ações auditadas | interfaces dos módulos alvo |
| media | upload, verificação e ciclo de vida de arquivos | identity |

Módulos não importam repositório/entity de outro módulo. Referências por UUID e contratos públicos; integridade relacional por FK onde adequado; eventos não carregam texto privado. A política de leitura de perfil privado/bloqueio deve estar em serviço público de identity (bloqueio lógico pertence a essa política; social consulta relação por interface) para evitar dependência circular. Teste estrutural impede ciclos. Adaptadores externos isolados; `shared` apenas utilitários técnicos realmente comuns.

Cada módulo pode ter `api`, `application`, `domain`, `infrastructure`; regras simples não exigem abstrações artificiais. Transação começa no caso de uso, DTOs não expõem JPA, consultas paginadas com projeções sem N+1. Controller valida entrada e traduz erros; domínio valida invariantes; banco impõe unicidade/FKs/checks. Jobs não fazem rede dentro da transação de dados principal.

## Fluxos críticos

1. Catálogo: normalizar query, buscar cache local; consultar fornecedor quando cobertura insuficiente (não apenas cache vazio), consolidar resultados por ID de origem. Timeout, backoff, limite global e circuit breaker; se indisponível servir resultado local e sinalizar parcial. Não baixar catálogo indiscriminadamente. Credenciais e token IGDB no servidor.
2. Atualização coleção: validar dono/plataforma, aplicar versão otimista, transacionar estado e evento outbox. Cliente atualiza UI com confirmação/reversão; envio repetido não cria posts extras. Post automático somente opt-in.
3. Feed: timeline cronológica com cursor estável `(created_at,id)`, filtros de visibilidade em leitura, fan-out on read inicialmente. Outbox gera notificações com deduplicação e retries limitados; privacidade é rechecada ao abrir. Sem feed de ranking algorítmico no MVP.
4. Votação: transação sincronizada com fechamento, horário do banco, upsert do voto único e auditoria mínima. Resultado calculado do estado persistido, não de contadores enviados pelo cliente. Ver DATA-MODEL.

## Estrutura planejada

```text
ggot-club/
  apps/mobile/            # Flutter
  services/backend/      # Maven / Java
  contracts/openapi/     # contrato versionado antes do código
  infrastructure/       # compose, deploy, runbooks
  docs/                 # documentação e ADRs
  .github/workflows/    # CI
  AGENTS.md
  README.md
```

Flutter feature-first (`community`, `discover`, `collection`, `inbox`, `profile`, `awards`); data/repository, estado e apresentação; componentes visuais compartilhados; API client tipado; cache read-only para navegação offline no MVP. Mutação offline mostra indisponibilidade ou permite rascunho local, nunca informa sucesso falso. Votação exige online.

Evolução: índices, pool e projeções primeiro; Redis/filas dedicadas somente após métricas justificarem. Se houver separação futura, criar ADR com custo de consistência distribuída. Portfólio deve demonstrar arquitetura, segurança, transações, testes e observabilidade sem complexidade artificial.

## Referências verificadas

- https://docs.spring.io/spring-boot/system-requirements.html — conferir novamente no bootstrap.
- https://www.rfc-editor.org/rfc/rfc8252.html e https://www.rfc-editor.org/rfc/rfc9700.html — OAuth nativo e práticas de segurança.
- https://api-docs.igdb.com/ e https://www.igdb.com/api — integração candidata; verificar acordo, atribuição e uso de imagens antes de lançamento.

## Revisão M0.1

Mapa de dependências e propriedade canônicos: [MODULE-MAP](MODULE-MAP.md). Políticas propostas: [ACCESS-LIFECYCLE](ACCESS-LIFECYCLE.md), [AWARDS-RULES](AWARDS-RULES.md), [CONTRACT-RULES](CONTRACT-RULES.md). Em divergência, aplicar estes textos revisados após aprovação.
