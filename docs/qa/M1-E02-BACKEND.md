# E02 — evidências do backend

## G1

Escopo autorizado: #14 a #17. Rodar em GitHub Actions com token de leitura, credenciais sintéticas durante testes e banco efêmero. A superfície operacional exposta é health. Testar resposta sem detalhes, endpoint administrativo ausente, rede privada, papel de aplicação sem privilégios de administração, migração fresh/upgrade, perda e recuperação de readiness e limites de dependência. Reversão desta entrega por commits da branch. As migrações foram verificadas em volumes descartáveis.

## G2

- [Backend tests 49001155888](https://github.com/lucasouzadev/GGOT/actions/runs/49001155888), job 150718459336, commit `aab95061e371012d901dc919c1b6622a4b3dabb336274a6503e145c25b56c281`: PASS. Quatro testes JUnit, zero falhas. Temurin e distribuição Maven conferidos por checksum.
- #14: liveness HTTP 200 com somente status UP. Rota administrativa /actuator/env retorna 404.
- #15: Compose config, rede interna, nenhuma porta publicada e login autenticado via rede privada. Papel de aplicação sem superusuário, sem criação de bancos ou papéis e sem CREATE no schema. O teste descarta seu volume.
- #16: Flyway V1/V2 aplicado do zero e upgrade a partir de V1 preserva registros. Pausa do PostgreSQL causa readiness HTTP 503 e preserva liveness 200. Readiness recupera para HTTP 200 após o banco voltar. Validação e reaplicação sem mudanças conferidas.
- #17: ArchUnit conferiu ciclos e ausência de dependência dos pacotes internos na classe de entrada. [Public CI 49001155911](https://github.com/lucasouzadev/GGOT/actions/runs/49001155911): PASS, 35 operações planejadas de produto e dois probes operacionais validados separadamente. [Matriz de operações](../contracts/operations.md).
- Primeira execução de Testcontainers encontrou precedência incorreta de fixture. O teste foi corrigido para injetar as entradas do contêiner antes da configuração do Spring. A primeira tentativa do SHA validado recebeu HTTP 429 do Maven Central. A repetição no mesmo SHA passou.
- O comando usado foi `./mvnw --batch-mode --no-transfer-progress test`. `mvn verify`, empacotamento, deploy, UI/UX, responsividade, acessibilidade e E2E/Maestro não executados nesta fatia de backend. QA nativo e revisão independente não executados. A proteção administrativa da main continua em #13.

## Fontes técnicas

[Apache Maven 3.9.16 SHA-512](https://archive.apache.org/dist/maven/maven-3/3.9.16/binaries/apache-maven-3.9.16-bin.zip.sha512) · [Spring Boot Actuator](https://docs.spring.io/spring-boot/reference/actuator/endpoints.html) · [ArchUnit](https://www.archunit.org/userguide/html/000_Index.html)
