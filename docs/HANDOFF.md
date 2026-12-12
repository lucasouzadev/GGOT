# Handoff — M1-T02 / preflight executado no GitHub Actions

## Escopo e autorização
Somente GitHub Actions, runner GitHub-hosted; proprietário proibiu usar seu computador. Não executar comandos locais, instalar pacotes/SDKs, usar WSL ou runner self-hosted no computador do proprietário. Propostas locais anteriores revogadas.
Autorizado preflight das ferramentas aprovadas; sem código de produto, builds do aplicativo, deploy, signing, migrações ou kit instalado.

## Estado Git e issues
- Main base preservada em `03ce96919375f2e3377ca783f32685a7ef694e530588ad3dbf8df009abfbcbd8`; PR #38 merged.
- PR #39 aberta: branch `docs/m1-toolchain-proposal`, inclui workflow e registros da mesma tarefa. SHA final nas issues/PR.
- #10 closed/completed; #11 open, versões/pin e mínimos iOS 15+/Android 7 API 24 aprovados. `club.ggot.app` ainda candidato, domínio não confirmado; licença pendente. #12 não iniciada.

## Evidência remota
[Run 48967334019](https://github.com/lucasouzadev/GGOT/actions/runs/48967334019) e logs inspecionados: job success no commit `553b8ec4dee47d7d7d234a52148b8f91540205428b663bab314a0f9483b76897`.
PASS: Temurin 21.0.13.1+2, Maven 3.9.16, Flutter 3.50.2/Dart 3.14.2, Compose 5.8.1, Docker daemon, consulta PostgreSQL 18.7 e kit no pin. Checksums JDK/Maven/Compose e digest PostgreSQL registrados.
[Evidências G1/G2](qa/M1-TOOLCHAIN-EVIDENCE.md) e [relatório sanitizado](qa/M1-TOOLCHAIN-ACTIONS.json). Runs anteriores falharam em formatos de identificação Java/Flutter; correções preservaram versões e checks.
Flutter doctor: **BLOCKED**, apesar do exit 0. Avisos: fonte Flutter fixada/detached como user-branch; licenças Android não aceitas; bibliotecas Linux desktop ausentes (não é alvo do projeto). Sem aceite automático de licenças.
Spring Boot em aplicação, banco ativo, builds do app, UI/UX, responsividade, acessibilidade, E2E/Maestro, segurança/performance da aplicação e QA físico NOT RUN. Revisão independente BLOCKED.

## Próximo passo
Registrar run/resultado na #11; tratar avisos relevantes do doctor e confirmação de namespace/ID. Se necessário aceitar termos SDK, apresentar ao proprietário antes de executar. Não considerar job verde prova de app ou QA nativo.
Manter preflight read-only/secret-free em runner hospedado, fontes/actions fixadas e nenhuma interação com computador do proprietário. Só encerrar #11 com critérios completos e aceite; depois apresentar #12. Sem merge desta PR pela atuação do agente.
