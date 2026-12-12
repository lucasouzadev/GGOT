# Produto — MVP

## Propósito

A identidade gamer do usuário é o centro. Coleção, opiniões e conquistas formam um diário pessoal; a premiação anual cria um encontro da comunidade. Não é uma loja de jogos, um agregador de notícias ou uma rede social genérica.

Público inicial: jogadores casuais, colecionadores, pessoas que gostam de finalizar jogos, registrar platinas e montar rankings. Português brasileiro como primeiro idioma; arquitetura pronta para tradução, sem obrigar lançamento global.

## Experiência e aceite

| Área | Requisito MVP | Aceite |
|---|---|---|
| Identidade | Conta, nome único, avatar, bio e perfil público/privado | Usuário edita seu perfil; terceiros não editam; privacidade vale no servidor |
| Explorar | Buscar catálogo e jogos, abrir detalhe | Busca retorna resultados, vazio, erro e fallback de catálogo local |
| Coleção | Quero jogar, Jogando, Zerado, Pausado, Abandonado | Registrar/editar/remover jogo por plataforma, sem duplicação |
| Conquistas | Platina e 100% como marcadores separados | Distinção explícita de autodeclaração; não exige platinar para zerar |
| Diário | Nota opcional e relato breve associado a jogo | Publicar ou manter privado; autor pode editar/excluir |
| Listas | Lista simples, ranking e tier list | Criar, ordenar, agrupar, salvar e publicar; listas vazias só como rascunho |
| Comunidade | Seguir, feed cronológico, curtir, comentar, guardar listas | Bloqueio e privacidade respeitados; ações não duplicam com reenvio |
| Notificações | Caixa de entrada para interações | Ler uma ou todas; ação leva ao objeto se acessível |
| Awards | Edições, candidatos, voto, ranking final | Uma escolha por categoria; alteração antes de fechar; resultado auditável |
| Moderação | Denunciar, bloquear, excluir próprio conteúdo | Bloqueio imediato no servidor, fila de revisão restrita e histórico de decisões |

## Regras propostas

- Coleção é privada por padrão na criação até o usuário escolher visibilidade; perfil pode ser público ou privado. Perfil privado não expõe coleção, votos ou listas por links diretos. Seguir perfil privado requer aprovação do dono; rejeição não notifica motivo. Bloqueio remove relações e impede novas interações de ambas as partes.
- Cada jogo pode ter registros distintos por plataforma; usar a plataforma `UNSPECIFIED` quando omitida. Contadores de jogos no perfil deduplicam pelo jogo; conquistas exibem a plataforma. O estado atual não apaga o relato histórico do usuário; replays detalhados ficam fora do MVP.
- Platina significa troféu dessa modalidade, 100% significa conclusão declarada; não inferir equivalência. MVP registra manualmente, sem selo verificado. Integrações oficiais futuras devem provar procedência.
- Listas possuem título, descrição opcional, visibilidade (PRIVATE/PUBLIC), modalidade (SIMPLE/RANKED/TIER) e itens únicos. Tier list usa S/A/B/C/D inicialmente; ordem interna preservada. Guardar lista cria marcador da original, não cópia; se ficar privada, marcador não dá acesso.
- Publicações estão ligadas a jogos, conquistas, listas ou votos compartilhados. Feed de comunidade e de perfis seguidos; não publicar automaticamente informação privada. Feed não é a fonte de verdade da coleção.
- Voto é privado por padrão; usuário pode compartilhar escolha em post separado. Contagem parcial oculta durante votação como proposta para evitar efeito manada; mostrar resultado após fechamento. Datas, regulamento, critérios de elegibilidade e desempates precisam de aprovação antes de abrir edição.

## Fora do MVP

Chat privado, grupos, áudio ao vivo, marketplace, ranking global por horas/platinas, importação automática de Steam/PSN/Xbox, sincronização de troféus verificados, recomendações por IA, personalização HTML/CSS livre do perfil, multiplayer, push obrigatório e web app social completo. Página pública de compartilhamento de listas fica após core mobile (M6). Não criar recursos sem ADR/brief quando alterarem o escopo.

## Métricas propostas

Ativação: adicionar 5 jogos OU publicar primeira lista em 7 dias; retenção semanal: usuário que atualiza coleção, publica, vota ou interage; conversão de compartilhamento: visitas a lista pública que iniciam cadastro (quando disponível). Medir agregados com minimização de dados, sem rastreamento invasivo.

## Escopo de lançamento M0.1 (proposta)

Alpha privada: coleção, perfil, diário, favoritos e listas simples. Beta social: relações, feed, moderação, privacidade e caixa de entrada. Temporada anual: GGOT Awards após aprovação de regras/carga/release. Rankings/tier e customização avançada podem ser ativados depois da alpha; manter visão integral. Nenhum recurso novo autorizado.
