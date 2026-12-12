# GGOT.club backend

Java 21 e Spring Boot 4.2.0. Em Linux, `./mvnw --batch-mode test` usa Python 3.11+ e verifica o SHA-512 do Maven 3.9.16 antes de extrair. O Actions verifica o JDK Temurin e executa os testes sem empacotar a aplicação.

O teste sobe o servidor em porta efêmera e verifica a rota operacional `/actuator/health/liveness`. Endpoints de produto permanecem planejados.

Para iniciar o banco a partir da raiz, copie `infra/.env.example` para `infra/.env`, defina três senhas distintas e execute `docker compose --env-file infra/.env -f infra/compose.yaml up -d`. PostgreSQL fica em rede interna sem portas publicadas. O volume persiste os dados. Os papéis de aplicação e migração são criados no primeiro boot. Trocar valores no arquivo de ambiente não muda senhas em volumes já inicializados.
