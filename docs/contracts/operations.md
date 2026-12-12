# Operações disponíveis no Bootstrap

| Superfície | Estado | Resposta |
|---|---|---|
| GET /actuator/health/liveness | Implementado | 200 com status UP enquanto a aplicação está ativa |
| GET /actuator/health/readiness | Implementado | 200 com status UP, ou 503 com status DOWN quando PostgreSQL está indisponível no perfil db |
| Operações de produto em [OpenAPI](openapi.yaml) | Planejadas | Elencadas para as fatias futuras |

Os probes devolvem apenas o campo status e não expõem componentes, credenciais ou detalhes de exceção. O perfil padrão permite executar o scaffold sem banco. Use o perfil db para testar readiness dependente do PostgreSQL. O CI público valida separadamente o [contrato operacional](operations.openapi.yaml) e o contrato OpenAPI 3.1 de produto. JUnit verifica as respostas HTTP dos probes e ArchUnit verifica as fronteiras entre pacotes.
