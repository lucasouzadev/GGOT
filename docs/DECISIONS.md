# Registro de decisões

Data: 09/12/2026. APPROVED = explicitamente definido pelo proprietário; PROPOSED = recomendação, não autorização de implementação; OPEN = decisão pendente.

| ID | Decisão | Estado |
|---|---|---|
| D01 | Nome de exibição GGOT.club | APPROVED |
| D02 | Direção V0.4 Soft Retro: blogs antigos, overlay, ícones sem rótulos, cores suaves, sem neon | APPROVED (referência, não pixels finais) |
| D03 | iOS e Android, produto real/portfólio | APPROVED |
| D04 | Java no backend | APPROVED |
| D05 | Agent Kit como base de governança; projeto sem implementação agora | APPROVED (uso da skill e fase documental) |
| D06 | Java 21, Spring Boot, monólito modular, PostgreSQL | PROPOSED — ADR-001 |
| D07 | Flutter/Dart, Riverpod, Dio, Drift | PROPOSED — ADR-002 |
| D08 | IGDB como catálogo, adapter/cache controlado | PROPOSED — ADR-003 |
| D09 | OIDC com provedor gerenciado, JWT no Spring Security | PROPOSED — ADR-004 |
| D10 | Monorepo, Docker e GitHub Actions | PROPOSED — ADR-005 |
| D11 | Voto único por categoria, parcial oculto, empate compartilhado | PROPOSED — ADR-006 |
| D12 | Host, banco gerenciado, storage, OIDC fornecedor, região e orçamento | OPEN — antes de provisionar |
| D13 | Nome do repo, domínio/DNS e identificadores de app | OPEN — disponibilidade/titularidade |
| D14 | Regulamento, elegibilidade, calendário e política de voto/exclusão | OPEN — antes M5 público |
| D15 | Idade mínima, termos, base legal, retenção e direitos de imagens | OPEN — antes de cadastro público |
| D16 | SO mínimos e estratégia de distribuição | OPEN — M1/M6 |

Aprovação atual autoriza documentação, não contratação, deploy, upload ao GitHub, migrações reais ou código de produção. Mudança de escopo requer novo brief. ADR aceito deve ser marcado com data e autoridade, e substituído por novo ADR quando alterado.

## M0.1 — 10/12/2026

D17 APPROVED: revisão documental completa, sem implementação. D18 PROPOSED: mapa e política de acesso/sessão/expurgo. D19 PROPOSED: cutoff e snapshot atômico, carga e RPO/RTO de temporada. D20 PROPOSED: alpha privada → beta social → temporada; ranking/tier após alpha. D21 PROPOSED: device lab com workflow_dispatch e Maestro. D22 OPEN: baseline executável/goldens, orçamento/host, versões e políticas legais. Aprovação da revisão não aprova individualmente as propostas nem autoriza código.

## M1 — aprovação de 10/12/2026
D23 APPROVED: mapa de módulos e escopo Bootstrap do M1; Java, Spring Boot, Flutter, PostgreSQL; repo público `lucasouzadev/GGOT`. D06/D07 aceitos somente para esses componentes; versões e libs complementares continuam PROPOSED. D18 aprovado **somente mapa**, não políticas detalhadas. D13 repo definido, domínio/IDs continuam OPEN. D24 APPROVED: elaborar plano e tarefas, sem código. D25 PROPOSED: plano e backlog em tasks/plan.md e tasks/todo.md, sem autorização de upload, commit, criação de branch, build, instalação ou implementação. D09/D10/D21 e policies de Identity aguardam gates correspondentes; licença e versão do kit pendentes. A decisão por repo público não define licença de código aberto. A spec Identity continua proposta.

## Continuidade após integração documental — 12/12/2026
D26 APPROVED: entrega documental #10 aceita pelo proprietário, PR #37 mesclada e tarefa encerrada; continuidade autorizada para preparar a #11, sem código/builds/deploy. D25 teve plano/backlog e publicação aprovados posteriormente, conforme a conversa e as issues; texto histórico preservado acima.
D27 APPROVED: mínimos iOS 15+ e Android 7.0/API 24, por resposta explícita nesta retomada.
D28 OPEN: titularidade do domínio ainda não confirmada; `club.ggot.app` fica somente candidato, sem reserva, disponibilidade comprovada ou site publicado.
D29 APPROVED — 12/12/2026: proprietário respondeu “Aprovo” à matriz de versões e pin da PR #38, conforme [ADR-010](adr/010-toolchain.md). Aprovação limitada a essa matriz e pin; compatibilidade executável permanece pendente. Não aprova bibliotecas extras, licença, Identity ou instalação.

D30 APPROVED — 12/12/2026: proprietário determinou GitHub Actions para validação, sem utilizar seu computador. Autorizado preparar ferramentas aprovadas em runner hospedado e executar preflight versões/doctor/daemon, sem builds/aplicação/deploy ou kit instalado. Proposta de instalação local/WSL revogada. IDs e licença permanecem pendentes.

D31 APPROVED: proprietário reiterou manter `club.ggot.app` como candidato e #11 aberta, pendente de confirmação. Não adiar silenciosamente o critério para o scaffold nem afirmar disponibilidade. #2/#3 encerradas como marcos documentais aceitos, sem converter propostas técnicas ou verificações de software pendentes em aprovadas.

D32 APPROVED: proprietário confirmou “as IDs podem ser estas que já estamos usando; tudo bem.” Android applicationId e iOS bundle ID definidos como `club.ggot.app` para o projeto. Supera D31 quanto a manter a escolha pendente e encerra a pendência de seleção da #11. Não confirma domínio, disponibilidade/reserva nas lojas, universal links ou signing; essas verificações continuam necessárias antes do registro/distribuição. Licença de GGOT permanece OPEN.
D33 APPROVED (continuidade limitada): prosseguir pela #12 com inventário/dry-run remoto do kit no pin aprovado, seguindo o plano apresentado e as instruções de continuar. Sem instalação final do kit ou execução de hooks nesta fatia, sem computador do proprietário, app/build/deploy ou merge. Profile standard com --public-ci é apenas cenário diagnóstico; omissões de QA/segurança devem ser reconciliadas antes de instalar.

D34 APPROVED (continuidade da #12): pedido “Siga as issues. Continue o trabalho.” avança os lotes apresentados de geração isolada, revisão e integração da governança em branch/PR. Profile standard sem public-ci preserva QA/segurança; pin aprovado mantido. Nenhum app/build/deploy/main/merge autorizado. Hooks reais do ambiente do proprietário não executados; validação isolada de manifest, registro e sintaxe não equivale a ativação. AGENTS anterior preservado; canary público substituído por regra sem valor pessoal; avisos do kit/terceiros separados da licença de GGOT, ainda pendente.

D35 APPROVED: proprietário respondeu “Aprovado; pode seguir” ao aceite da #12 e avanço à #13. #12 encerrada como completed; PR #40 ainda sem merge. Autorizada a fatia CI público da #13 (checks read-only, ferramentas pinadas, documentação, testes sintéticos e evidências), sem código do app/build/deploy/main/merge. PR seguinte empilhada sobre #40 até merge autorizado pelo proprietário. Proteção administrativa e PR real de fork permanecem bloqueadas pelas capacidades atuais do conector; não foram simuladas como PASS.
