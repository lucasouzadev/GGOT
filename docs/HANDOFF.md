# Handoff — M1-T02 / matriz e pin aprovados

## Objetivo e autorização
Concluir #11 (toolchain e identificadores) do GGOT.club. Matriz de versões/pin da PR #38 aprovada explicitamente pelo proprietário: “Aprovo”. Mínimos iOS 15+ e Android 7/API 24 já aprovados. Identificador `club.ggot.app` permanece candidato e domínio não confirmado, por escolha do proprietário.
Aprovação não inclui instalação do kit, código de produção, builds, deploy, release, licença ou alterações de sistema. Nenhuma aprovação adicional foi inferida.

## Estado Git e issues
- Main base verificada: `03ce96919375f2e3377ca783f32685a7ef694e530588ad3dbf8df009abfbcbd8`; PR #38 confirmada merged pelo proprietário.
- #10 closed/completed e checkbox do M1 marcado; #11 open, com aceite das versões/pin registrado. #1/#4 abertos; #12 não iniciada.
- Atualização de aprovação na branch documental `docs/m1-toolchain-proposal`; PR/SHA da continuidade nas issues. Merge desta atualização NOT RUN; produção N/A.

## Decisões
[ADR-010](adr/010-toolchain.md) e [DECISIONS](DECISIONS.md): Temurin 21.0.13.1+2; Boot 4.2.0; Maven 3.9.16; Flutter 3.50.2/Dart 3.14.2; PostgreSQL 18.7; Compose 5.8.1; kit SHA `3e87fc724d22cf3d01d57b0852778c49f444950b` aprovados para a matriz.
Isso não comprova runtime, dependências complementares ou SDKs instalados. Sem licença atribuída, domínio, fornecedor, signing ou ID registrado. V0.4 e papel do Java preservados; Identity mantém gate separado.

## Evidências atuais
[Evidências #11](qa/M1-TOOLCHAIN-EVIDENCE.md): fontes e aprovação PASS documental; inventário somente leitura encontrou JDK 27.0.1.1 funcional no Windows e Ubuntu no WSL. Java 27 não é o Temurin 21 aprovado. Não foram localizados Java/Maven/Flutter/Dart/Docker no PATH do Ubuntu; Windows não localizou Flutter/Maven/Docker nos caminhos conferidos.
As falhas iniciais de consulta com acesso restrito não comprovam uma instalação Java quebrada. Não se alterou o sistema para obter o inventário.
G1 de execução BLOCKED por ambiente e IDs. Instalação, downloads/checksums locais, doctor/daemon, integração executável, aplicação, UI/UX, responsividade, acessibilidade, E2E/Maestro e QA físico NOT RUN. Revisão independente BLOCKED.

## Próximo passo
Obter autorização de preparação isolada: distribuições oficiais JDK/Maven/Flutter em pasta separada com checksum, ambiente Docker apropriado e consultas de versão/doctor/daemon, sem build ou aplicação. Apresentar previamente qualquer necessidade de alteração global/sistema.
Confirmar namespace/ID disponível antes de encerrar #11; domínio segue sem confirmação. Depois da #11 completa, apresentar #12 para dry-run/instalação do kit, com escopo próprio. Não marcar #11 concluída só pelo aceite ou merge de documentação. Issues continuam o acompanhamento vivo.
