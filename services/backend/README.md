# GGOT.club backend

Java 21 e Spring Boot 4.2.0. Em Linux, `./mvnw --batch-mode test` usa Python 3.11+ e verifica o SHA-512 do Maven 3.9.16 antes de extrair. O Actions verifica o JDK Temurin e executa os testes sem empacotar a aplicação.

O teste sobe o servidor em porta efêmera e verifica a rota operacional `/actuator/health/liveness`. Endpoints de produto permanecem planejados.

Para iniciar o banco a partir da raiz, copie `infra/.env.example` para `infra/.env`, defina três senhas distintas e execute `docker compose --env-file infra/.env -f infra/compose.yaml up -d`. PostgreSQL fica em rede interna sem portas publicadas. O volume persiste os dados. Os papéis de aplicação e migração são criados no primeiro boot. Trocar valores no arquivo de ambiente não muda senhas em volumes já inicializados.

Para executar o backend com PostgreSQL, use o perfil Spring `db` e defina `GGOT_DB_URL`, `GGOT_DB_APP_PASSWORD` e `GGOT_DB_MIGRATOR_PASSWORD`. Execute dentro de um ambiente que alcance a rede privada do banco. As migrações usam exclusivamente o papel de migração; a readiness consulta o banco com o papel da aplicação. O perfil padrão é o scaffold sem banco. Os testes usam contêineres efêmeros e não alteram o volume local.
