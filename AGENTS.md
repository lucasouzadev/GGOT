# GGOT.club — instruções dos agentes

## 1. Trabalho
- Começar por este arquivo, [HANDOFF](docs/HANDOFF.md), [roadmap #1](https://github.com/lucasouzadev/GGOT/issues/1), [M1 #4](https://github.com/lucasouzadev/GGOT/issues/4), decisões e estado real de Git/PR.
- Seguir [TRACK](docs/agents/standard/TRACK.md): brief → plano/G1 → autorização vigente → fatias → G2 → conferir CI → handoff.
- A instrução atual do proprietário prevalece; pedidos claros autorizam o trabalho descrito. Não pedir a mesma autorização novamente.
- Investigar e revisar livremente; mudanças fora do escopo, ações legais, segredos e operações irreversíveis precisam de decisão específica.
- Self-heal só dentro do escopo, sem enfraquecer testes; após duas falhas na mesma causa, registrar evidências e revisar a abordagem.
- Evidências: PASS / FAIL / BLOCKED / NOT RUN / N/A. Revisão independente ausente = BLOCKED; auto-revisão identificada.
- Sem hooks no agente, executar os gates manualmente conforme [NO-HOOKS](docs/agents/standard/NO-HOOKS.md).
- Atualizar Issues, handoff e changelog; não fechar tarefas sem critérios comprovados e aceite. PR aberta não significa merge ou deploy.

## 2. Comunicação
- Português, simples e curto: resultado, evidência e próximo passo. Não incluir nome pessoal, segredo ou valor canary no repositório/logs.
- Perguntas de decisão com opções quando possível; consultar as decisões existentes antes de perguntar.
- Após mudanças: Causa / Escolha / Conceito, uma frase cada. Detalhes e evidências ficam na PR/handoff.

## 3. Projeto e limites
- GGOT.club: comunidade gamer iOS/Android; Java/Spring Boot e PostgreSQL no backend, Flutter/Dart no mobile.
- Java controla negócio, autorização, votos e transações. Preservar contratos OpenAPI e decisões aprovadas.
- V0.4: blog dos anos 2000, cores dessaturadas, soft skeuomorphism, dithering, ações arredondadas em overlay e navegação sem rótulos visuais, com semântica acessível.
- GitHub Issues é o tracker; tasks/todo.md é snapshot histórico. Preservar IDs M1-Txx e dependências; Identity tem gate separado após Bootstrap.
- Somente GitHub MCP e runners GitHub-hosted. Não usar computador do proprietário, WSL ou self-hosted.
- Código de produto, builds, deploy, banco/migrações, signing, releases, merge/main, force push e contratação exigem escopo específico. A governança #12 não autoriza produto.
- Repo público não atribui licença; código/assets aguardam aprovação. Domínio não confirmado; IDs do projeto club.ggot.app não provam reserva nas lojas.
- CI em PR secret-free, contents:read mínimo, fontes/actions por SHA; sem pull_request_target. Builds/segredos apenas workflow_dispatch autorizado e protegido.
- G1/G2, UI/UX, responsividade, acessibilidade, segurança e E2E/Maestro obrigatórios nas superfícies aplicáveis; não declarar testes não executados PASS.
- Sem delegação automática: definições auxiliares do kit não autorizam subagentes. Seguir a autorização efetiva da sessão.

## 4. Referências e comandos
- [Regras GGOT](docs/agents/GGOT-RULES.md) · [Decisões](docs/DECISIONS.md) · [Instruções permanentes](docs/agents/OWNER_DECISIONS.md) · [Roadmap](docs/ROADMAP.md).
- [Plano](tasks/plan.md) · [QA](docs/QA.md) · [Infra](docs/INFRA.md) · [Kit/pin](.claude/agent-kit/pin.json).
- Verificações da governança rodam no Actions; instalar kit não autoriza executar hooks no computador do proprietário. App/analyze/test/build ainda sem comandos canônicos executados.
