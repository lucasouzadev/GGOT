# ADR-010 — Toolchain e identificadores do M1

Estado: MATRIZ E PIN APROVADOS pelo proprietário em 12/12/2026; mínimos de SO aprovados. Identificadores do projeto aprovados; consultas executáveis de versões e doctor realizadas no GitHub Actions, com os limites das evidências. Não autoriza instalar ferramentas, gerar aplicação, executar builds ou contratar serviços.
Relaciona [#11](https://github.com/lucasouzadev/GGOT/issues/11); depende da fundação documental #10, aceita e mesclada pela PR #37.

## Contexto e decisões preservadas
Java/Spring Boot, Flutter/Dart, PostgreSQL, iOS/Android e a direção V0.4 permanecem aprovados. Este ADR não altera domínio, arquitetura ou políticas de Identity. Versões exatas e ferramentas complementares estavam pendentes; a matriz abaixo foi aprovada na resposta “Aprovo” ao pedido sobre versões e pin da PR #38, com consultas de versões executadas no Actions; integração de aplicação continua NOT RUN.

## Matriz aprovada
| Componente | Versão aprovada | Evidência e critério |
|---|---|---|
| JDK | Eclipse Temurin 21.0.13.1+2, HotSpot | Mantém Java 21 LTS recomendado; release oficial conferida, sem instalar binário |
| Spring Boot | 4.2.0 | Requisitos oficiais: Java 17–27, Maven 3.6.3+; Java 21 e Maven 3.9.16 pertencem ao intervalo documentado |
| Maven | 3.9.16, futuro Maven Wrapper | Linha estável recomendada no download oficial; wrapper/distribuição e checksum ainda não gerados |
| Flutter | 3.50.2 stable, commit `7ba05ddf9b7af365a5d690bd7c42718d74a17a75` | Tag e changelog oficiais conferidos; candidato verificado, sem afirmar que é o patch mais recente |
| Dart | 3.14.2, fornecido pelo Flutter escolhido | Pareamento confirmado no changelog da versão; não instalar Dart separado |
| PostgreSQL | 18.7 | Linha 18 suportada; manter major explícito. Não precisa adotar a major mais nova para o Bootstrap |
| Docker Compose | 5.8.1 | Release oficial conferida; Docker Engine/Desktop e backend de virtualização continuam pendentes de preflight |
| Agent Kit | commit completo `3e87fc724d22cf3d01d57b0852778c49f444950b` | Árvore e instruções de instalação consultadas nesse commit; pin aprovado, não instalação aprovada |

Compatibilidade acima é documental. Não há evidência de inicialização conjunta, migrações ou integração real. Flyway, JDBC, Spring Security, JUnit e dependências relacionadas devem seguir o BOM escolhido quando a fatia backend for aprovada; não há override ou prova de compatibilidade de todo o ecossistema neste ADR. Spring Modulith continua opcional até prova de fronteiras. Riverpod/Dio e demais pacotes Flutter terão versões/lockfile examinados na fatia mobile; não estão implicitamente aprovados.

Antes de executar, conferir avisos de segurança e disponibilidade dos patches aprovados. Mudança necessária deve ser registrada e revisada; não usar `latest`, branch móvel, intervalos abertos ou atualização automática silenciosa como pin.

## Mínimos de plataforma — APPROVED
O proprietário respondeu “Aprovar esses mínimos”: **iOS 15+ e Android 7.0+ (API 24)**. Correspondem aos mínimos da matriz oficial de Flutter 3.50. Isso não fixa targetSdk/compileSdk, Android SDK/NDK/AGP/Gradle, Xcode, simuladores, signing ou capacidades do app. Esses valores precisam ser conferidos no scaffold futuro e nas regras oficiais então vigentes, sem build ou publicação nesta tarefa.

iOS necessita ambiente macOS/Xcode compatível para verificação nativa; esta estação Windows não fornece essa prova. Aprovação dos mínimos não comprova funcionamento em dispositivo nem aprova goldens.

## Identificadores — escolha aprovada para o projeto
O proprietário confirmou: “as IDs podem ser estas que já estamos usando; tudo bem.”
- Nome de exibição: **GGOT.club**.
- Android applicationId e iOS bundle ID: **`club.ggot.app`**, escolha aceita para o Bootstrap.
- Esta decisão substitui a pendência anterior de seleção da #11. Não representa registro/reserva nas lojas nem comprovação de disponibilidade global. Verificar isso antes do registro/distribuição; nenhum cadastro foi realizado nesta entrega.
- Titularidade do domínio continua não confirmada. Sem site de produção anunciado, universal/app links, redirect URI OIDC ou signing derivados de domínio não confirmado.
- Namespace Java e sufixos dev/teste são decisões de scaffold futuras; a confirmação não escolhe valores adicionais.
- Licença do código/assets continua pendente, sem LICENSE criado; bloqueia código/publicação de software nos termos do projeto.

## Integridade de ferramentas — histórico dos metadados e execução remota
A release oficial do JDK publica SHA-256 `bbebea1469996b276683c9299c227b294f85c847039c82633218186a4ad4fbf2` para `OpenJDK21U-jdk_x64_windows_hotspot_21.0.13.1_2.zip`.
A release Compose publica `cf2713394ca63900da5d00e0be12045634cea93a504e1ab2f2ae24eed7f2d359` para Linux x86_64 e `7a0e8c884521adfb5dbf7c6250f89172cd7f5cb68ce284c401cc3fe1a116f988` para Windows x86_64.
Os valores Windows acima são metadados, não downloads validados. No runner Linux autorizado, o run 48967334019 conferiu checksums JDK/Maven/Compose antes da execução, commit exato Flutter e digest PostgreSQL; valores completos no relatório de evidências. Não houve validação de assinatura de todo o ecossistema ou integração do aplicativo; tags de imagem não substituem digest.

## Instalação do kit — futura #12
O pin foi obtido por consulta ao HEAD e leitura da árvore. `skills/agent-kit/INSTALL.md` existe nesse commit e orienta o dry-run. Não executar instalador remoto nem alterar hooks na #11. A tarefa #12 depende da conclusão da #11 e de autorização de instalação; precisa revisar o dry-run, preservar AGENTS e decidir modo/perfil antes de escrever. Usar um checkout do SHA acima, nunca executar a ponta móvel de main.

## Aprovação e ambiente de validação
Aprovação registrada cobre as versões e o pin da PR #38. Não resolve o identificador candidato, a licença ou o ambiente e não autoriza instalação do kit, builds ou código de produção.
Pré-flight somente leitura: Windows contém JDK 27.0.1.1 funcional ao ser chamado diretamente com o acesso necessário; não é o Temurin 21 aprovado. Ubuntu existente no WSL não localizou java/javac/mvn/flutter/dart/docker por `which`. O acesso restrito inicial não permitia concluir que a instalação Java do computador estava quebrada. Não se alteraram PATH, Java existente, virtualização ou pacotes.
O proprietário determinou **GitHub Actions, sem usar seu computador**. Essa decisão substitui a proposta de preparo local/WSL. O workflow `.github/workflows/toolchain-preflight.yml` prepara ferramentas em runner GitHub-hosted Ubuntu 24.04 e executa consultas de versão/doctor/daemon; não faz checkout nem executa código do aplicativo. PostgreSQL consulta apenas `postgres --version`, sem rede, volume ou servidor. Nenhum hook/instalador do kit é executado.
O check secret-free pode rodar em `pull_request` e `workflow_dispatch`; não produz builds distribuíveis e não usa `pull_request_target`. Tem permissões `contents: read`, actions oficiais por SHA, sem credenciais persistidas e timeout de 25 minutos. Não acessa máquina do proprietário, runner self-hosted, segredo, conta de produção ou serviço pago adicional.

## G1 e verificação de aceite
Superfície: decisões, documentação e check isolado de toolchain em GitHub Actions; sem código de aplicação, banco ativo ou pipeline de build/deploy. Riscos: supply chain, patch obsoleto, falsa disponibilidade de ID, instalação global/virtualização e licença indefinida. Critérios antes da solução: versões documentadas, pin completo, mínimos explícitos, prova de IDs e comandos reais em ambiente isolado. Rollback: reversão de commit documental na branch.

G2 atual e bloqueios estão em [evidências da #11](../qa/M1-TOOLCHAIN-EVIDENCE.md). Não fechar a tarefa até resolver os critérios restantes. Comandos de verificação, executados no runner conforme relatório: `java -version`, `mvn -version` ou wrapper existente, `flutter --version`, `dart --version`, `flutter doctor -v`, `docker version`, `docker compose version`; executá-los somente com ferramentas instaladas e contexto autorizado. Não executar um wrapper ou Flutter pela primeira vez presumindo que não baixará nada. Sem Maven/Flutter/DB build nesta entrega.

## Fontes oficiais
- [Temurin support](https://adoptium.net/support/) e [release 21.0.13.1+2](https://github.com/adoptium/temurin21-binaries/releases/tag/jdk-21.0.13.1%2B2).
- [Spring Boot system requirements](https://docs.spring.io/spring-boot/system-requirements.html).
- [Maven download](https://maven.apache.org/download.cgi).
- [Flutter changelog fixado](https://github.com/flutter/flutter/blob/7ba05ddf9b7af365a5d690bd7c42718d74a17a75/CHANGELOG.md) e [plataformas suportadas](https://docs.flutter.dev/reference/supported-platforms).
- [PostgreSQL versioning](https://www.postgresql.org/support/versioning/).
- [Compose 5.8.1](https://github.com/docker/compose/releases/tag/v5.8.1).
- [Android application ID](https://developer.android.com/build/configure-app-module#set-application-id), [Apple bundle identifier](https://developer.apple.com/documentation/bundleresources/information-property-list/cfbundleidentifier) e [registro de App ID](https://developer.apple.com/help/account/identifiers/register-an-app-id).
- [Kit e instalação no pin](https://github.com/lucasouzadev/agent-kit-skill/blob/3e87fc724d22cf3d01d57b0852778c49f444950b/skills/agent-kit/INSTALL.md).

Documentação oficial pode mudar: revalidar os candidatos antes de instalar e registrar qualquer revisão. Consulta de fontes não é teste de runtime.

## Limites do preflight Actions
Checksums da distribuição Maven e binário Compose conferidos antes da execução; Flutter e kit usam commits fixos. Digest PostgreSQL registrado. Logs e summary contêm resultados sanitizados. Job bem-sucedido não substitui leitura de Flutter doctor nem comprova Spring Boot em aplicação, IDs disponíveis ou QA nativo. Diagnóstico do doctor executado com avisos preservados: ambiente nativo BLOCKED por licenças Android não aceitas; canal detached decorre do pin e Linux desktop está fora do alvo. Não exigir um desktop Linux limpo para consultas de versão, nem aceitar termos automaticamente para deixar o check verde.

## Continuidade confirmada
A escolha dos IDs foi aprovada pelo proprietário, sem afirmação de registro, reserva ou domínio. #11 aceita no escopo toolchain/identificadores de projeto; continuidade na #12 começa somente pelo dry-run remoto e revisão do resultado. Instalação final, hooks, código e builds não fazem parte desta fatia.
