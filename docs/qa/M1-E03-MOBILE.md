# E03 — Bootstrap mobile

## G1

A referência autorizada deriva da [baseline V0.4](../visual/BASELINE-V04.md) e do [wireframe](../visual/wireframe.svg). O shell inclui cinco destinos, contexto, overlay e estados vazios e de rede. Testar 320 px a 200%, alvos de pelo menos 48 px, rótulos e navegação, contraste de texto e estados do servidor com fixture HTTP. Guardar evidência de UI/UX em Chrome separada das verificações Flutter e futuras execuções nativas. Identidade, lojas e sessões estão fora da fatia de Bootstrap. A origem de health deve ser HTTPS, salvo loopback para testes, com timeout e sem seguir redirecionamentos. Reverter pela branch.

## Revisão da referência

[Run 49003376130](https://github.com/lucasouzadev/GGOT/actions/runs/49003376130): Chrome passou nos cenários 360 px a 100%, 360 px a 200% e 768 px a 100%. As imagens 360 px/200% e 768 px/100% foram abertas para revisão. A imagem estreita mostra o texto refluindo e mantém os cinco ícones e a seleção. Em 768 px, as ações arredondadas aparecem sobre o fundo pontilhado, sem cobrir a entrada. O pacote de capturas da [PR #43](https://github.com/lucasouzadev/GGOT/pull/43) preserva as três dimensões. Referência própria de hierarquia e composição, sem alegação de igualdade ao protótipo anterior.
