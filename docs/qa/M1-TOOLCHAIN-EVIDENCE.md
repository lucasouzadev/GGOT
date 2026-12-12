# M1-T02 — evidências de toolchain e identificadores

## G1
Pedido atual: marcar tarefas concluídas e continuar após a entrega documental. PR #37 confirmada merged; #10 encerrada após aceite, checkbox do M1 marcado e roadmap atualizado. Superfície desta fatia: ADR/decisões/infra/handoff/changelog/README; nenhuma alteração de código, ambiente, hooks ou banco. [ADR-010](../adr/010-toolchain.md) distingue proposta, aprovação e bloqueio.

Aceite da #11 preservado: versões compatíveis com fontes oficiais, pin completo do kit, SO mínimos, IDs disponíveis e comandos verificados em ambiente isolado. Riscos antes da solução: versões de fontes móveis, checksum não verificado, ID não reservado, processo local quebrado, ausência de Docker/Flutter/Maven e licença pendente. G1 de execução permanece BLOCKED; esta fatia não instala ferramentas.

## G2 — executado
| Item | Estado | Evidência |
|---|---|---|
| Aceite documental e estado Git | PASS | PR #37 merged; base main `f72bdd06b3057a43e9e09872ad1950d1c9615183d754984baacc2b5318c1e44b`; #10 encerrada e marcada no M1 |
| Pesquisa de versões | PASS documental | Fontes oficiais e releases indicadas no ADR; não é prova de compatibilidade executável |
| Pin do kit | PASS documental | `3e87fc724d22cf3d01d57b0852778c49f444950b`; árvore, SKILL, INSTALL e instalador localizados, sem instalação |
| Pareamento Flutter/Dart | PASS documental | Tag 3.50.2 em `7ba05ddf9b7af365a5d690bd7c42718d74a17a75`; changelog fixa Dart 3.14.2 |
| Mínimos de SO | PASS decisão | Resposta explícita: iOS 15+ e Android 7/API 24 aprovados |
| IDs/domínio | BLOCKED | `club.ggot.app` candidato; domínio não confirmado e lojas não consultadas para reserva |
| Java local | FAIL | `java -version` termina com exit `-1073740791`, sem versão nem saída; existe comando, mas não comprova JDK funcional |
| Flutter, Docker e Maven locais | BLOCKED | `Get-Command` não os localizou no PATH; nenhum SDK/runtime instalado nesta entrega |
| Toolchain em ambiente isolado | NOT RUN | Sem ambiente completo; não declarar integração comprovada |
| Doctor, contêiner, wrapper, migração, app/E2E/Maestro | NOT RUN | Sem instalação, scaffold, build ou autorização desta fase |
| Checksums dos binários | NOT RUN | Alguns digests publicados registrados no ADR; nenhum binário baixado/executado |
| Licença do produto | BLOCKED para código | Decisão pendente; nenhuma licença atribuída |
| Revisão independente | BLOCKED | Não executada; auto-revisão documental identificada |

## Comandos realmente executados
- Consulta de estado e arquivos via GitHub MCP; #10 fechada como completed e checkbox em #4 marcado. #1 e #4 continuam abertos.
- `Get-Command java,flutter,docker,git -ErrorAction SilentlyContinue`.
- `java -version` e captura explícita de exit/saída: falha nativa acima.
- Disponibilidade por `Get-Command flutter/docker/mvn`: false para os três. Isso significa “não encontrado neste PATH”, não ausência comprovada em todo o computador.
- Consulta direta de metadados Flutter retornou HTTP 404 e Adoptium HTTP 403; fallback para tag/changelog e releases oficiais por MCP permitiu a pesquisa documental, sem comprovar checksum de SDK instalado.
- PASS: 103 links Markdown internos sem destinos/âncoras quebrados; varredura limitada de padrões de segredo sem ocorrências. OpenAPI preservado byte a byte e revalidado estaticamente sem erros (35 operações, 331 referências). Escopo: oito documentos Markdown, sem arquivos de aplicação ou mudanças de assets/contrato.

## O que falta para concluir #11
1. Versões e pin aprovados pelo proprietário em 12/12/2026; registrar aprovação na decisão e no acompanhamento.
2. Confirmar um namespace/ID apropriado e sua disponibilidade; o proprietário escolheu manter candidato enquanto domínio não é confirmado.
3. Providenciar ambiente isolado autorizado e executar comandos reais de versão/doctor/daemon sem builds de aplicação.
4. Conferir checksums/digests e registrar resultados; resolver eventual revisão e obter aceite.

A tarefa permanece aberta. Próxima #12 (governança) só depois da #11; nenhuma instalação implícita por merge de documentação. Mínimos aprovados não equivalem a aprovação visual ou QA nativo. Os manifestos de integridade da PR #37 são evidência histórica da importação, não inventário dinâmico de alterações documentais posteriores.

## Registro de aprovação e retificação do preflight
- PASS decisão: resposta “Aprovo” do proprietário ao pedido sobre versões/pin da PR #38; a PR também foi confirmada merged. Main base desta atualização: `03ce96919375f2e3377ca783f32685a7ef694e530588ad3dbf8df009abfbcbd8`.
- PASS inventário: consulta direta ao JDK já existente, com acesso de execução apropriado, retornou Java 27.0.1.1, exit 0. Não comprova a versão Temurin 21 aprovada.
- PASS inventário: `wsl --list --quiet`, em modo somente leitura, retornou Ubuntu. `wsl -d Ubuntu -- /usr/bin/which java javac mvn flutter dart docker` retornou exit 1 sem executáveis encontrados nesse PATH.
- A falha Java/Wsl inicial em contexto restrito foi uma evidência limitada da execução do agente; não prova defeito da instalação do computador. O histórico não foi apagado, mas a conclusão atual é ambiente aprovado ainda não validado, não “Java global quebrado”.
- BLOCKED: SDKs aprovados e Docker isolado ainda não preparados; ID segue candidato por decisão do proprietário. Nenhum download, instalação, alteração de PATH, virtualização, pacotes WSL, hooks ou código nesta atualização.
- NOT RUN: versões aprovadas em conjunto, doctor, daemon e checksums dos downloads; builds/app/E2E/Maestro continuam não executados.
- Próximo: autorizar preparação isolada do ambiente descrita no ADR; aprovação de versões não foi ampliada silenciosamente para mudanças de sistema ou implementação.

## Destino aprovado: GitHub Actions
O proprietário substituiu preparo local por GitHub Actions e vedou uso do computador. Inventários locais acima são históricos; não haverá nova leitura/instalação/execução local. Autorizado preparar versões aprovadas somente no runner GitHub-hosted.
G1: preflight sem código de app, secrets, builds distribuíveis, banco ativo ou deploy; Ubuntu 24.04, timeout de 25 minutos, permissions read-only e actions por SHA. SDK CLI pode inicializar suas próprias ferramentas; não é build de app. PostgreSQL só `--version`, sem rede/volume/servidor.
Workflow `.github/workflows/toolchain-preflight.yml`, acionado por PR com arquivos relevantes ou manualmente após disponibilidade na branch padrão. Não é pipeline geral #13 nem instalação kit #12.
G2 inicial: Actions NOT RUN até observar run real; validação de sintaxe pelo GitHub. Auto-revisão: sem secrets, pull_request_target, escrita de repo, credenciais persistidas ou comandos de build/deploy; ações/fontes pinadas; checksums Maven/Compose; digest PostgreSQL. Doctor separado pode indicar BLOCKED mesmo com job de versões verde. IDs/licença não são resolvidos pelo workflow.

## Resultado executado no GitHub Actions
Run observado: [48967334019](https://github.com/lucasouzadev/GGOT/actions/runs/48967334019); job 150610002518; commit de execução `553b8ec4dee47d7d7d234a52148b8f91540205428b663bab314a0f9483b76897`. Conclusão do job: **success**. Logs lidos via GitHub MCP; nenhum comando executado no computador do proprietário após a determinação.

| Critério | Estado | Evidência real |
|---|---|---|
| Temurin 21.0.13.1+2 | PASS | Java runtime confirmou build exato; arquivo Linux conferido por SHA-256 antes de extrair |
| Maven 3.9.16 | PASS | CLI confirmou versão e JDK 21; SHA-512 da distribuição conferido |
| Flutter 3.50.2 / Dart 3.14.2 | PASS | CLI confirmou versões e frameworkRevision 7ba05ddf9b7af365a5d690bd7c42718d74a17a75; tag oficial aponta para o mesmo commit |
| Compose 5.8.1 / Docker daemon | PASS | CLI Compose exata e docker version com servidor acessível; checksum Compose conferido |
| PostgreSQL 18.7 | PASS versão | Comando --version, sem servidor/rede/volume; digest registrado no JSON |
| Agent Kit | PASS pin | Checkout no SHA aprovado; nenhum instalador/hook executado |
| Flutter doctor | BLOCKED | Exit 0, mas avisos foram lidos e classificados; não transformados em PASS |
| Spring Boot em aplicação, builds, E2E/Maestro e QA nativo | NOT RUN | Nenhuma aplicação gerada ou executada |
| IDs/domínio/licença | BLOCKED para os gates correspondentes | Não resolvidos pela execução remota |

Doctor registrou três categorias: checkout fixado/detached identificado como user-branch; licenças Android SDK não aceitas; bibliotecas Linux desktop ausentes. Linux desktop não é alvo deste projeto mobile. O pin e a versão Flutter foram confirmados, mas o aviso do canal não foi apagado. Não foram aceitas licenças Android automaticamente. iOS requer validação nativa separada, não fornecida por este job Linux.

Digest PostgreSQL executado: `postgres@sha256:64c8b0d31e4ab6ea665e8426ea406a94bf52de3c05b3a4a8bf713704eefa9328`. Maven SHA-512 verificado: `831a8591fe20c8243b1dbe7d71e3244f31d1665b0804b2e825e38cbbe5ce0cafb8338851f90780735568773e0a6cd07bbec107cda0b896b008b861075358b6f6`. Relatório sanitizado e campos de execução em [M1-TOOLCHAIN-ACTIONS.json](M1-TOOLCHAIN-ACTIONS.json).

Falhas históricas, com logs inspecionados antes de corrigir: run 48966800234 rejeitou versão Java de quatro partes no setup-java; mantida a versão e utilizado arquivo Temurin exato com checksum. Run 48966957305 falhou na identificação Flutter em checkout sem tags; buscada a tag oficial e conferida contra o SHA aprovado. Nenhuma versão, checksum ou verificação foi relaxada. O run final passou nos checks de versão.

Próximos critérios da #11: tratar os avisos relevantes do doctor/aceite de licenças Android com decisão explícita, confirmar namespace/ID disponível e revisão/aceite. Não marcar #11 concluída somente por job verde. A aprovação de executar Actions não autoriza código do produto, build, deploy ou instalação do kit.

## Reconciliação do acompanhamento
A execução do doctor foi concluída e seus avisos registrados; o estado BLOCKED acima descreve preparo nativo/avisos, não falha em executar o diagnóstico. Linux desktop está fora do alvo e o canal detached é consequência do pin conferido. Licenças Android permanecem não aceitas e QA nativo não executado; nenhuma condição foi convertida em PASS. O critério restante de IDs da #11 continua pendente por decisão explícita do proprietário, que reiterou manter o candidato. #12 somente planejada, sem instalador/hook executado. #2/#3 concluídas no escopo documental com aceite e evidências de importação; revisão independente continua BLOCKED.
