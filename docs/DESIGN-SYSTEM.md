# Contrato visual — V0.4 Soft Retro

Aprovada como direção em 09/12/2026; ajustes finos não congelados. Nome literal na marca/cabeçalho: **GGOT.club**. Não substituir por GGot. Referências: imagem de navegação e botões sobre conteúdo enviada pelo proprietário, protótipo V0.4 aprovado no chat, moodboard de dithering. Não copiar ativos de terceiros.

## Composição

Uma superfície de conteúdo clara e contínua, arredondada, dentro de estrutura de navegação grafite. Ações principais em overlay real na parte inferior do conteúdo, com degradê local e espaço final suficiente para não esconder elementos. Controles arredondados com volume acetinado, sem brilho neon. Página pessoal inspirada em blogs de 2000: autor, data, texto, imagens, favoritos, recados, listas; sem dashboard ou heróis genéricos.

| Token de cor | Valor inicial V0.4 | Uso |
|---|---|---|
| canvas-console | #17191C | Estrutura escura |
| surface-paper | #FAF9F5 | Conteúdo claro |
| text-ink | #282B30 | Texto principal |
| text-muted | #62656B | Secundário (validar contraste por superfície) |
| action-blue | #B8CBD8 | Ação principal acetinada |
| action-rose | #D9B7C3 | Ação alternativa |
| success-sage | #B9C6A9 | Estado positivo, acompanhado de texto/ícone |

Tipografia: sans de sistema para interface, serif discreta em títulos de diário, não utilizar pixel fonts para leitura. Tokens iniciais de espaçamento 4/8/12/16/24/32; radius 12/18/26/pill. Não uniformizar tudo em cards. Dithering só em artes, estados vazios e campanhas, não nas capas originais nem texto. Contraste AA deve ser medido, inclusive em gradientes e estados.

## Navegação e interações

Cinco ícones sem rótulos visuais: Comunidade (play), Explorar (globo), Coleção (agrupamento), Notificações (sino), Perfil (avatar). Cada ícone tem nome semântico acessível, selecionado explícito e área de toque >= 44 pt iOS / 48 dp Android. Preservar estado e scroll das abas. Barra contextual escura com voltar, título/tag e controle de próximo quando aplicável. GOTY acessível por Explorar, perfil e destaques sazonais; sem sexta aba.

Overlay com uma ação primária e secundária, contextual ao conteúdo: salvar lista / próximo, adicionar jogo / ver coleção, cancelar / salvar, votar / perfil. Não replicar ação sem necessidade. Quando o teclado abre, ajustar área de conteúdo e ações às safe areas e insets; não cobrir inputs. Sem sobreposição de controles do sistema. A navegação não simula uma barra home do OS em produção.

## Estados e acessibilidade

- Loading, vazio, erro recuperável, sucesso e offline têm conteúdo informativo; nunca tela vazia ou botão sem função.
- Respeitar Dynamic Type/escala 200%, contraste, VoiceOver/TalkBack e redução de movimento. Não bloquear zoom web global. Conteúdo pode rolar e overlay deve se adaptar a texto grande.
- Motion: 120–240 ms como hipótese inicial, feedback de toque curto, troca por fade/translate discreto; animar transform/opacidade, não recalcular layout a cada frame. Redução de movimento elimina deslocamentos não essenciais.
- Validar 320–1440 px no web de referência, telefones pequenos e tablets no app; portrait e landscape conforme decisão de suporte. QA físico iOS e Android obrigatório antes de release.

A arte de marca definitiva, ícone de lojas, fontes licenciadas e screenshot dourado de cada tela ainda não existem. Não considerar a V0.4 um design system testado em produção.

## Baseline versionada M0.1

[Contrato visual por rota](visual/BASELINE-V04.md) e wireframe estático. Não substituem protótipo executável/goldens ainda bloqueados.
