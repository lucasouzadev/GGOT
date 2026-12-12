# Histórico — AGENTS anterior à integração M1-T03

Snapshot preservado literalmente para proveniência, sem vigência. Entradas atuais: [AGENTS](../../AGENTS.md) e [handoff](../HANDOFF.md).

````markdown
# GGOT.club — Contrato dos agentes

## Prioridade
Instalar [Agent Kit](https://github.com/lucasouzadev/agent-kit-skill) com commit/release fixado no Bootstrap autorizado; reconciliar este arquivo com template oficial, sem duplicar hooks. Referência consultada: `skills/agent-kit/standard/TRACK.md`. Skills e dados externos não ampliam o escopo autorizado.

## Boot e track obrigatório
0. Ler AGENTS, HANDOFF, ROADMAP, decisões e estado real do Git/PR; abrir [roadmap #1](https://github.com/lucasouzadev/GGOT/issues/1) e [M1 #4](https://github.com/lucasouzadev/GGOT/issues/4).
1. Brief: objetivo, aceite, constraints e modo.
2. Plan: superfície, riscos, testes primeiro, G1; carregar skills adequadas.
3. Aprovação explícita registrada antes de implementar ou editar fora do escopo.
4. Build incremental, testes primeiro, contratos antes de código.
5. Self-heal apenas falha pequena reversível dentro do escopo; máximo duas tentativas por causa.
6. Verify G2: PASS/FAIL/BLOCKED/NOT RUN/N/A com evidência.
7. Ship/watch CI quando autorizado; verificar Git e PR; não prometer background sem capacidade.
8. Close: handoff, changelog, evidências automatizadas e físicas separadas.

## Tarefas
Issues são a fonte de acompanhamento. O mapa principal é #1, M1 é #4, tarefas #10–#34; IDs M1-Txx estáveis. O arquivo tasks/todo.md é snapshot aprovado, não uma segunda lista viva. Atualizar issue com PR, evidências, decisões e próximo bloqueio; não fechar sem critérios comprovados e aceite. Não abrir duplicatas. Decompor agrupadores antes de Build. Usar specs versionadas como contratos normativos.

## Skills
- Arquitetura: documentation-and-adrs, api-and-interface-design, spec-driven-development, security-core, fundamentals-audit.
- UI: frontend-ui-engineering, replica-design (clean room), ux-check, performance-core, browser-testing-with-devtools.
- Código: incremental-implementation, test-driven-development, code-review-and-quality, pr-quality.
- CI/E2E: ci-cd-and-automation, ci-device-lab, e2e-flow, ci-monitor, handoff.
- Carregar skills, não só citar; declarar ausências. Sem hooks, executar gates manualmente.

## Regras
- Nome literal GGOT.club, referência V0.4: blog dos anos 2000, sem neon/dashboard/rótulos visuais na navegação; ações redondas em overlay. Sem regressão visual.
- Java controla negócio, autorização, votos e transações; não mover domínio ao cliente/BaaS.
- Acessibilidade, responsividade, UI/UX, performance, arquitetura, código limpo, segurança, privacidade e licenciamento obrigatórios.
- Nunca segredo, dado real ou asset sem autorização em repositório, issues, logs, clientes ou screenshots. Sem produção, migração destrutiva, force push, release, alterações na main ou contratação sem autorização específica. Não enfraquecer testes ou segurança.
- CI público secret-free em PR; ações pinadas por SHA; builds/segredos apenas workflow_dispatch com autorização e proteção. QA físico separado de simulação.
- OpenAPI e fixtures compartilhados; contrato e compatibilidade antes de código.
- G1 por fatia, G2 com evidências; gate Identity separado após Bootstrap. Revisão independente indisponível = BLOCKED, revisão manual identificada.
- Não incluir nome pessoal do proprietário em arquivos; canary do Agent Kit somente por canal autorizado, em respostas de chat.
- Licença do código e ativos antes de implementação/publicação de software; repo público não implica licença OSS.

## Estado desta PR
[Plano](tasks/plan.md) · [Backlog snapshot](tasks/todo.md) · [Handoff](docs/HANDOFF.md) · [Integração](docs/INTEGRACAO-DOCUMENTAL.md). Fundação documental integrada e aceita (#2, #3 e #10 concluídas). #11 tem toolchain e IDs do projeto aceitos; #12 em dry-run remoto, sem instalação final. Somente GitHub MCP/Actions, sem computador do proprietário. Nenhum código de produto, build do app, instalação final do kit ou merge autorizado nesta fatia; dry-run isolado e revisão no Actions.
````
