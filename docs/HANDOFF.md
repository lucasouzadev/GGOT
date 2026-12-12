# Handoff — M1-T02 / preparação de toolchain

## Objetivo e autorização
GGOT.club, Java/Spring Boot, Flutter/Dart, PostgreSQL, iOS/Android e V0.4 preservados. Proprietário aceitou a entrega documental e pediu marcar issues e continuar. Autorizado preparar #11 e sua documentação; sem código de produção, builds, deploy, release ou instalação de ferramentas nesta fatia.

## Estado verificado
- Main base: `f72bdd06b3057a43e9e09872ad1950d1c9615183d754984baacc2b5318c1e44b`; PR #37 merged pelo proprietário, branch de importação removida no remoto.
- #10 encerrada como completed; checkbox no marco #4 marcado; #1/#4 abertos, próxima #11.
- Branch de proposta desta fatia: `docs/m1-toolchain-proposal`; SHA/PR finais nas issues. Merge desta fatia NOT RUN; produção N/A.
- Fundação documental integrada, 49 caminhos presentes. Manifesto da PR #37 preservado como fotografia de importação; alterações posteriores de decisões/handoff têm histórico próprio.
- Tarefa #11 em preparação, não concluída; #12 não iniciada.

## Decisões e proposta
Mínimos aprovados explicitamente: iOS 15+ e Android 7/API 24. Domínio ainda não confirmado; `club.ggot.app` somente candidato, disponibilidade não comprovada e nenhuma reserva.
[ADR-010](adr/010-toolchain.md): JDK Temurin 21.0.13.1+2, Spring Boot 4.2.0, Maven 3.9.16, Flutter 3.50.2/Dart 3.14.2, PostgreSQL 18.7, Compose 5.8.1 e Agent Kit `3e87fc724d22cf3d01d57b0852778c49f444950b` são candidatos para revisão, não toolchain instalada/aprovada integralmente.
Licença do código/assets pendente, sem LICENSE criado. Nenhum domínio, fornecedor, conta ou signing configurado. Gate Identity separado.

## G1/G2 e limites
[Evidências #11](qa/M1-TOOLCHAIN-EVIDENCE.md): fontes/pin e mínimos PASS documental; Java local FAIL (exit -1073740791 sem versão); Flutter/Docker/Maven não encontrados no PATH; ambiente isolado e IDs BLOCKED.
Doctor, integração entre versões, contêineres, wrapper, app, UI/UX, responsividade, acessibilidade, segurança/performance de aplicação, E2E/Maestro e QA físico NOT RUN.
Revisão independente BLOCKED. Auto-revisão de documentos não equivale a teste executável. Agent Kit consultado, não instalado; kit auxiliar ausente no perfil seguido manualmente. Não repetir falhas instalando SDKs ou mudando o sistema sem escopo aprovado.

## Próximo passo exato
Revisar candidatos da #11, confirmar namespace/ID disponível e providenciar ambiente isolado autorizado para versões/doctor/daemon, sem build de aplicação. Registrar checksums/digests, execução real e aceite antes de encerrar #11.
Depois, apresentar #12 — governança do kit, dry-run e autorização próprios. Não marcar agrupadores concluídos por terminar uma tarefa. GitHub Issues continua o tracker; plano/backlog histórico preservado.
