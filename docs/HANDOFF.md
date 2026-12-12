# Handoff — M1-T01 / integração dos originais

## Objetivo e autorização
Concluir a integração documental do GGOT.club a partir do ZIP/patch fornecidos nesta conversa. Plano M0/M0.1/M1 aprovado; stack Java, Spring Boot, Flutter/Dart e PostgreSQL; iOS/Android, repositório público e V0.4 preservados. Autorizado importar e validar documentação, publicar branch/PR documental e atualizar issues. Não autorizado iniciar produção, implementação, builds, deploy, release ou merge.

## Estado Git e entrega
- Base main verificada: `c217007daed0f0e7c4448f955fd40972eaa1eafa0389716cfb67a2d6e2614150`, após merges das PRs #35 e #36.
- Branch desta entrega: `docs/m1-complete-originals`, criada da base atual; branch histórica `docs/m1-foundation-roadmap` preservada.
- Implementação: NOT RUN. Merge desta entrega: NOT RUN, aguardando proprietário. Produção: N/A, não existe aplicação publicada por esta entrega.
- Todos os 49 caminhos do ZIP presentes; 41 originais importados sem alteração. Oito caminhos existentes mantêm adaptações documentadas no [manifesto](qa/M1-DOCUMENT-INTEGRITY.json).
- [#10](https://github.com/lucasouzadev/GGOT/issues/10) permanece aberta para revisão/aceite; roadmap [#1](https://github.com/lucasouzadev/GGOT/issues/1), marco [#4](https://github.com/lucasouzadev/GGOT/issues/4). PR e SHA finais registrados na issue e na própria PR, evitando referências circulares ao commit.

## Evidências
[Integração](INTEGRACAO-DOCUMENTAL.md) e [G1/G2](qa/M1-INTEGRATION-EVIDENCE.md): ZIP SHA/CRC e patch PASS; 41 originais byte a byte PASS; links internos PASS; OpenAPI 3.1.0, 35 operações e 331 referências PASS na validação estática. Não é API implementada nem contrato completo de todo API.md. Revisão independente BLOCKED; auto-revisão manual identificada.
UI/UX, responsividade, acessibilidade, performance, segurança de aplicação, integração backend, E2E/Maestro e QA físico: NOT RUN. Apenas checagem estática limitada de segredos e SVG executada. CI observado: GitGuardian Security Checks PASS no commit de importação af433269c7ee7387e550ef67afec1fbae117ef8825d50584b77c19efa8784773; nenhum build de aplicação disparado. Esse check não é revisão independente nem auditoria completa.

## Decisões e riscos
Preservar V0.4 (blogs dos anos 2000, soft skeuomorphism, cores dessaturadas, overlays, controles arredondados, ícones sem rótulos e arte em dithering). Java controla domínio e autorização. Originais históricos mantidos; aprovações posteriores não liberam automaticamente bibliotecas, Identity ou execução. Sem licença atribuída, domínio adicionado ou fornecedor contratado.
Agent Kit, QUALITY-GATES, baton-pass e handoff consultados, sem instalação no projeto; ferramentas temporárias de validação não são dependências de produção. Outros auxiliares indisponíveis neste perfil; gates documentais executados manualmente.

## Próximo passo exato
Proprietário revisa a PR documental e as evidências; resolver eventual revisão e obter aceite antes de concluir #10. Depois apresentar [#11 — fixar toolchain e identificadores](https://github.com/lucasouzadev/GGOT/issues/11): versões compatíveis, pin do kit, IDs/SO mínimos, decisões de licença e G1 da primeira fatia. Não iniciar #11 ou implementação nesta entrega. Identity segue gate separado após Bootstrap.
