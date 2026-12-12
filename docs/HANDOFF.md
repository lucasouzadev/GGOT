# Handoff — M1-E00 / retomada documental

## Objetivo e decisões preservadas
GGOT.club: comunidade gamer para iOS e Android, projeto de portfólio, Java/Spring Boot no domínio, Flutter/Dart no mobile e PostgreSQL. Identidade V0.4 Soft Retro aprovada. Plano/backlog M1 e publicação documental aprovados; implementação, builds, instalação, release e deploy continuam fora desta fatia.

## Estado real verificado
- Main: `915b335148135ace170bb4a3cfc70985c897b6657c54df29300a7d3374398634`.
- [PR #35](https://github.com/lucasouzadev/GGOT/pull/35) já mesclada antes da retomada; o texto anterior sobre rascunho ficou desatualizado.
- Branch documental existente: `docs/m1-foundation-roadmap`; README bilíngue salvo em `bf92683a862da99edf3176306b914e06912fc144408d995c5d299d50d722c3c4`, ainda fora da main.
- Dez arquivos documentais na main: oito caminhos originais e dois complementares. Restam 41 dos 49 originais, incluindo mapa, decisões, specs e OpenAPI.
- Roadmap [#1](https://github.com/lucasouzadev/GGOT/issues/1), M1 [#4](https://github.com/lucasouzadev/GGOT/issues/4), próxima tarefa [#10](https://github.com/lucasouzadev/GGOT/issues/10). Nenhuma issue concluída por esta retomada.

## Evidências e bloqueios
Ver [auditoria da retomada](qa/M1-RETOMADA.md) e [manifesto](INTEGRACAO-DOCUMENTAL.md).
G2: leitura/contexto PASS; integralidade BLOCKED; links Markdown relativos FAIL (10 de 27 apontam para arquivos ausentes); implementação/builds/CI/E2E/QA físico NOT RUN; revisão independente BLOCKED.
Agent Kit lido via MCP, não instalado; não se declara linter executado.

## Próximo passo concreto
Receber o ZIP aprovado `GGOT.club-M1-planejamento.zip` ou o patch `GGOT-M1-documentacao-restante.patch` da conversa original. Esses artefatos não estão disponíveis localmente nem foram recuperados pelos links do histórico.
Conferir integridade e versão, transferir os 41 originais, verificar links e revisar a PR documental de continuidade antes de concluir #10. Não recriar arquivos ausentes com resumos.

## Decisões posteriores
#11 somente após #10: versões/pin do kit, IDs e SO mínimos; licença do código e assets deve ser decidida antes de implementar/publicar software. Infra/OIDC, privacidade legal e baseline executável/goldens continuam pendentes. Identity exige gate próprio.
Não fazer merge, alterar main, fechar issues ou iniciar implementação nesta retomada.
