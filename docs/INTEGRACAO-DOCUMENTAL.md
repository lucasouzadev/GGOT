# Integração documental M1-E00 — originais recebidos

## Estado para aprovação
Os 49 caminhos do pacote aprovado estão presentes na branch `docs/m1-complete-originals`. Os 41 originais anteriormente ausentes foram importados byte a byte do ZIP; os oito caminhos já existentes mantêm as adaptações de governança do GitHub, com atualizações explícitas de README, handoff e changelog. A [issue #10](https://github.com/lucasouzadev/GGOT/issues/10) permanece aberta até aceite. Isto não autoriza implementação.

## Origem e integridade
- ZIP: `GGOT.club-M1-planejamento.zip`; SHA-256 `2c7717db9ca1b853ddb495726b7a1811a22375ac9a5a50abd48197fda7239fe5`; 49 entradas, CRC íntegro, caminhos seguros e sem duplicatas.
- Patch: `GGOT-M1-documentacao-restante.patch`; SHA-256 `e2f4bc51622e21d41d8cd3a398cdc14d8103d0fcb0ea89a9421f960aa617d5f8`; 41 adições conferidas byte a byte contra o ZIP, aplicado em diretório isolado com `core.autocrlf=false` e `core.eol=lf`.
- Base remota verificada: `c217007daed0f0e7c4448f955fd40972eaa1eafa0389716cfb67a2d6e2614150`; PRs #35 e #36 já mescladas, nenhuma PR aberta no começo desta entrega. A branch histórica foi preservada.
- [Manifesto dos 49 caminhos](qa/M1-DOCUMENT-INTEGRITY.json): hashes do ZIP e dos arquivos finais; adaptações anteriores ficam identificadas, sem alegar igualdade dos 49 conteúdos.

## 41 originais integrados
- [x] `docs/ACCESS-LIFECYCLE.md` — idêntico ao ZIP
- [x] `docs/API.md` — idêntico ao ZIP
- [x] `docs/ARCHITECTURE.md` — idêntico ao ZIP
- [x] `docs/AWARDS-RULES.md` — idêntico ao ZIP
- [x] `docs/CONTRACT-RULES.md` — idêntico ao ZIP
- [x] `docs/DATA-MODEL.md` — idêntico ao ZIP
- [x] `docs/DECISIONS.md` — idêntico ao ZIP
- [x] `docs/DESIGN-SYSTEM.md` — idêntico ao ZIP
- [x] `docs/INFRA.md` — idêntico ao ZIP
- [x] `docs/MODULE-MAP.md` — idêntico ao ZIP
- [x] `docs/PRODUCT.md` — idêntico ao ZIP
- [x] `docs/QA.md` — idêntico ao ZIP
- [x] `docs/SECURITY.md` — idêntico ao ZIP
- [x] `docs/adr/001-backend.md` — idêntico ao ZIP
- [x] `docs/adr/002-mobile.md` — idêntico ao ZIP
- [x] `docs/adr/003-catalog.md` — idêntico ao ZIP
- [x] `docs/adr/004-identity.md` — idêntico ao ZIP
- [x] `docs/adr/005-delivery.md` — idêntico ao ZIP
- [x] `docs/adr/006-awards.md` — idêntico ao ZIP
- [x] `docs/adr/007-access-lifecycle.md` — idêntico ao ZIP
- [x] `docs/adr/008-contracts-release.md` — idêntico ao ZIP
- [x] `docs/adr/009-recovery.md` — idêntico ao ZIP
- [x] `docs/adr/README.md` — idêntico ao ZIP
- [x] `docs/contracts/README.md` — idêntico ao ZIP
- [x] `docs/contracts/openapi.yaml` — idêntico ao ZIP
- [x] `docs/qa/M01-RECONCILIATION.md` — idêntico ao ZIP
- [x] `docs/qa/M1-PLANNING-EVIDENCE.md` — idêntico ao ZIP
- [x] `docs/qa/STATIC-EVIDENCE.md` — idêntico ao ZIP
- [x] `docs/specs/README.md` — idêntico ao ZIP
- [x] `docs/specs/SPEC-awards.md` — idêntico ao ZIP
- [x] `docs/specs/SPEC-bootstrap.md` — idêntico ao ZIP
- [x] `docs/specs/SPEC-catalog.md` — idêntico ao ZIP
- [x] `docs/specs/SPEC-collection.md` — idêntico ao ZIP
- [x] `docs/specs/SPEC-curation.md` — idêntico ao ZIP
- [x] `docs/specs/SPEC-identity.md` — idêntico ao ZIP
- [x] `docs/specs/SPEC-media.md` — idêntico ao ZIP
- [x] `docs/specs/SPEC-moderation.md` — idêntico ao ZIP
- [x] `docs/specs/SPEC-notifications.md` — idêntico ao ZIP
- [x] `docs/specs/SPEC-social.md` — idêntico ao ZIP
- [x] `docs/visual/BASELINE-V04.md` — idêntico ao ZIP
- [x] `docs/visual/wireframe.svg` — idêntico ao ZIP

## Verificações e limites
Ver [evidências G1/G2](qa/M1-INTEGRATION-EVIDENCE.md). Links Markdown internos e estrutura OpenAPI validados. OpenAPI permanece contrato preliminar, sem servidor ou prova de cobertura integral do inventário API. Relatórios do pacote registram o estado histórico de 10/12; não representam testes executados nesta entrega.

As aprovações posteriores do plano/backlog e publicação documental prevalecem sobre os trechos históricos ainda propostos nos originais. Isso não aprova bibliotecas, versões, política de Identity, licença, domínio, fornecedores ou execução. Não se reescreveram os 41 originais para refletir aprovações posteriores; o estado atual está neste documento e no handoff.

## Gate de fechamento
- [x] Transferir os 41 originais e manter todos os 49 caminhos.
- [x] Conferir integridade, patch e referências internas.
- [x] Validar OpenAPI 3.1 estaticamente e registrar limitações.
- [x] Atualizar README, handoff, changelog e evidências.
- [ ] Proprietário revisa e aprova a entrega documental e o encerramento da #10.
- [ ] Revisão independente — não realizada; auto-revisão manual não equivale a revisão independente.

Depois do aceite, próxima tarefa: [#11 — fixar toolchain e identificadores](https://github.com/lucasouzadev/GGOT/issues/11), respeitando G1 e decisão de licença antes do código. Nenhuma implementação, build, deploy ou release foi iniciada.
