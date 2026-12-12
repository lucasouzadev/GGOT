# Handoff — E03

Referência estática aprovada pelo proprietário na #18. Scaffold, tokens, shell e cliente de saúde da PR #45, com evidências G1/G2 em [M1-E03-MOBILE](M1-E03-MOBILE.md). A última verificação funcional passou no Actions em `68c0f617d49d6aa761059965786d82857d5cb188f45323e27eb2b9ca04812ca0`. A integração usa o backend da PR #44 em checkout fixo e Postgres descartável. A PR mobile segue para revisão.

Próximo passo: #23, build debug Android e iOS em workflow manual protegido. O arquivo Maestro já está pronto e o preflight passou. Confirmar autorização de build e infraestrutura de runners, depois executar smoke e revisar capturas. Não iniciar Identity antes do gate de Bootstrap.
