# Baseline visual V0.4 — GGOT.club

Reconstrução documental da referência aprovada no chat de 09/12/2026, não exportação exata do AppBlock. O nome literal foi atualizado. A referência enviada pelo dono mostra conteúdo claro contínuo, botões sobre imagens, faixa contextual escura e cinco ícones sem rótulos. A adaptação aprovada usa tons suaves, sem neon, elementos redondos e estética de blog de 2000. Não reutilizar logo, avatar ou arte de terceiros.

[Wireframe estático](wireframe.svg) representa a hierarquia, não uma golden screenshot nem código de interface. Tokens canônicos em [DESIGN-SYSTEM](../DESIGN-SYSTEM.md). V0.4 original executável e capturas nativas ainda ausentes: BLOCKED para aprovação visual definitiva. Próxima etapa visual deve arquivar fonte autorizada ou reconstrução aprovada pelo dono, gerar capturas reais antes de congelar.

| Rota | Conteúdo | Overlay contextual |
|---|---|---|
| Comunidade | autor/data, título serif, texto, comentários, capas | Guardar lista / Próximo |
| Explorar | busca, capas, acesso sazonal GOTY | Minha coleção / GOTY |
| Coleção | estante e filtros de estado | Buscar jogo / Meu blog |
| Notificações | recados e atividades | Comunidade / GOTY |
| Perfil | avatar, bio, favoritos, listas e escolha anual | Minha estante / Meu GOTY |
| Editor | jogo, estado e conquista | Cancelar / Salvar |
| Awards | candidatos e escolha | Voltar / Perfil |

Cada rota: loading, vazio, erro/retry, offline, sucesso; overlays fixos só dentro da superfície, espaço final reservado, com teclado adaptar insets ou mover ação para fluxo, não esconder inputs; foco e leitura semântica, 44pt iOS/48dp Android; contraste 4,5:1 texto e 3:1 controles, medir gradientes; 200% texto, sem glow, reduced motion. Matriz futura: 320/390/768/1024/1440 web de referência; iOS pequeno/atual/tablet e Android pequeno/atual/tablet, orientação conforme SO mínimo decidido; pt-BR, configuração escura do sistema sem alterar tema claro. Nome de captura: rota-estado-plataforma-largura-escala. Capturas devem ser abertas e aprovadas. Não afirmar equivalência de pixels.
