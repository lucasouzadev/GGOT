# E03 — Bootstrap mobile

## G1

A referência autorizada deriva da [baseline V0.4](../visual/BASELINE-V04.md) e do [wireframe](../visual/wireframe.svg). O shell inclui cinco destinos, contexto, overlay e estados vazios e de rede. Testar 320 px a 200%, alvos de pelo menos 48 px, rótulos e navegação, contraste de texto e estados do servidor com fixture HTTP. Guardar evidência de UI/UX em Chrome separada das verificações Flutter e futuras execuções nativas. Identidade, lojas e sessões estão fora da fatia de Bootstrap. A origem de health deve ser HTTPS, salvo loopback para testes, com timeout e sem seguir redirecionamentos. Reverter pela branch.

## Revisão da referência

[Run 49003376130](https://github.com/lucasouzadev/GGOT/actions/runs/49003376130): Chrome passou nos cenários 360 px a 100%, 360 px a 200% e 768 px a 100%. As imagens 360 px/200% e 768 px/100% foram abertas para revisão. A imagem estreita mostra o texto refluindo e mantém os cinco ícones e a seleção. Em 768 px, as ações arredondadas aparecem sobre o fundo pontilhado, sem cobrir a entrada. O pacote de capturas da [PR #43](https://github.com/lucasouzadev/GGOT/pull/43) preserva as três dimensões. Referência própria de hierarquia e composição, sem alegação de igualdade ao protótipo anterior.

## G2 — scaffold, shell e rede

- [Mobile validation 49004740461](https://github.com/lucasouzadev/GGOT/actions/runs/49004740461), job 150729543423, commit `68c0f617d49d6aa761059965786d82857d5cb188f45323e27eb2b9ca04812ca0`: Flutter 3.50.2/Dart 3.14.2 conferidos; lockfile obrigatório; análise sem ocorrências.
- Cinco testes Flutter passaram. A suite de widget verifica cinco destinos nomeados com alvos de pelo menos 48 px, rolagem para tocar o overlay em 320 px a 200%, volta, estado offline e retry. As quatro combinações de texto testadas atenderam AA. Sem pacote de distribuição.
- O teste de integração Dart executou separadamente três vezes contra Spring Boot e PostgreSQL efêmeros: `ready → unavailable → ready` antes, durante e após a pausa do banco. As portas do fixture foram limitadas ao loopback do runner, com credenciais aleatórias e volume removido ao finalizar. O resultado está nos logs do mesmo job.
- [Public CI 49004740473](https://github.com/lucasouzadev/GGOT/actions/runs/49004740473): passou. Os resultados de Chrome estão na seção anterior. O proprietário aprovou a referência estática da #18 após a inspeção.
- A correção de acessibilidade preservou asserções. O teste passou a tocar apenas o widget efetivamente visível e a liberar o SemanticsHandle antes de terminar.
- Scaffold nativo gerado no run 49003376130 e preservado na branch. O script histórico `.github/scripts/mobile_scaffold.py` reproduz a geração inicial; o job habitual verifica os arquivos versionados e o lockfile atual. Material UI 1.13.0 foi adotado porque o Flutter fixado deprecia o import legado.

## #23 — preflight e smoke nativo

Preflight Agent Kit executado no Actions a partir de apps/mobile: PASS com zero falhas, cinco seletores por identificador e um aviso de indisponibilidade de ferramentas de dispositivo no runner genérico. Fluxo de smoke em `apps/mobile/.maestro/bootstrap.yaml`. Para completar, iniciar runner hospedado com emulador Android e runner macOS com simulador iOS, instalar apenas o build debug com fixtures, executar o fluxo Maestro e revisar as capturas sanitizadas. Ativar execução manual protegida e registrar autorização específica dos dois builds antes de executar. Nenhum build nativo, smoke Maestro em dispositivo, signing, deploy, teste físico ou benchmark executado nesta fatia.
