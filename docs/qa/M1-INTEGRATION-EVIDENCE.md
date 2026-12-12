# M1-T01 — evidências de integração documental

## G1 — escopo e autorização
Objetivo: importar os 41 arquivos originais ausentes do pacote aprovado, preservando todos os 49 caminhos, a stack e as decisões aprovadas. Usuário forneceu ZIP e patch para a integração, validação e revisão; sem autorização de código de produção, builds ou deploy. Superfície: documentação Markdown, OpenAPI e SVG estático, além de evidências e acompanhamento na issue #10. GitHub Issues permanece o acompanhamento vivo; tasks/todo.md é snapshot.

Riscos antes da importação: pacote incorreto, traversal/duplicata/symlink no ZIP, alteração de conteúdo, conversão CRLF, sobrescrita das adaptações GitHub, referências quebradas, contrato malformado, SVG ativo e segredo publicado. Aceite definido: SHA/CRC corretos, patch correspondente, 41/41 bytes preservados, 49 caminhos presentes, links resolvidos e OpenAPI 3.1 válido. Rollback possível por reversão de commit documental na branch; main não alterada. UI/runtime/DB/CI não recebem mudanças nesta fatia.

## G2 — resultado atual
| Verificação | Estado | Evidência |
|---|---|---|
| ZIP aprovado | PASS | SHA-256 `2c7717db9ca1b853ddb495726b7a1811a22375ac9a5a50abd48197fda7239fe5`, CRC íntegro, 49 entradas seguras |
| Patch e originais | PASS | 41/41 arquivos do patch idênticos ao ZIP; 41/41 importados sem edição |
| Completude/proveniência | PASS | Todos os 49 caminhos presentes; oito caminhos previamente existentes tratados como adaptações explícitas |
| Links internos | PASS | 98 ocorrências, zero destinos/âncoras quebrados dentro do escopo descrito |
| OpenAPI 3.1.0 | PASS | 35 operações, 35 operationIds únicos, 331 referências internas resolvidas, zero erros do validador |
| SVG | PASS | XML válido, sem script/event handler/referência externa; sem validação visual |
| Varredura limitada de segredos | PASS | Zero correspondências para chave privada, token GitHub, chave AWS e JWT; não é auditoria de aplicação |
| Revisão independente/aceite | BLOCKED | Revisão independente não executada e aprovação do proprietário pendente |
| Runtime, UI/UX, acessibilidade, E2E/Maestro e QA físico | NOT RUN | Nenhuma aplicação ou build nesta fase |
| Merge/deploy/release | NOT RUN | Nenhum disparo ou execução autorizado nesta entrega |


## Comandos e ambiente
- `Get-FileHash -Algorithm SHA256 -LiteralPath <zip>,<patch>`: hashes conferidos com os anexos fornecidos.
- `python -X utf8 work/integrate_docs.py`: CRC, segurança de caminhos, 49 entradas, aplicação isolada do patch e comparação de bytes. Patch aplicado com `git -c core.autocrlf=false -c core.eol=lf apply --check <patch>`, depois `apply`; evita conversão automática LF/CRLF do Windows.
- `python -X utf8 work/validate_docs.py`: Markdown relativo e âncoras de headings; YAML com rejeição de chaves duplicadas; resolução de referências; OpenAPI; inspeção XML/SVG e padrões limitados de segredos. Scripts temporários desta sessão, não código do produto.
- Python 3.13.16; openapi-spec-validator 0.7.2; openapi-schema-validator 0.6.3; jsonschema 4.26.0; PyYAML 6.0.4. Validador e dependências instalados somente na pasta temporária de trabalho, não no projeto.
- Repetição independente do contrato: instalar `openapi-spec-validator==0.7.2` em ambiente isolado e executar `python -m openapi_spec_validator docs/contracts/openapi.yaml` na raiz da branch; conferir SHA do arquivo no manifesto.
- Agent Kit/SKILL blob `d9287f9d94436f2e5d9aff1e9eb411b96fc01332`; TRACK `73866765a9fbeb7bc714c7c1dfec5689f8a058de`; QUALITY-GATES `7211986c8023a22a0a79b116c9818eb41d3fa59f`; baton-pass `76063a5d64427c3e40b8cae7da4c36ca63f952ff`; handoff `4b569159f257de93e6e804143fb301d89dd34258`. Leitura de skill não é instalação nem pin aprovado.

## Limites e revisão
A validação cobre links Markdown relativos inline/imagens/referências e âncoras de títulos, fora de blocos de código. URLs externas não foram acessadas e referências apenas em crases não são links. Schema válido não prova comportamento, regras de negócio, exemplos completos, segurança nem conformidade de servidor. O próprio contrato é preliminar e não cobre integralmente API.md; aprovar e expandir por fatia antes de gerar clientes ou implementar.

UI/UX, responsividade, acessibilidade, E2E web/nativo e Maestro, segurança/performance da aplicação, testes backend/DB e QA físico: NOT RUN, pois não há aplicativo nem autorização de execução. XML/SVG válido não é aprovação visual de V0.4. Instalação/linter Agent Kit: NOT RUN. CI remoto deve ser verificado na PR; nenhum build será disparado nesta entrega.

Auto-revisão manual: escopo documental, conteúdo original comparado, nenhuma produção/credencial/arte externa adicionada. Revisão independente: BLOCKED (não realizada); não substituída pela auto-revisão. Proprietário deve revisar e aceitar; a #10 permanece aberta. Nenhuma decisão técnica pendente foi promovida a aprovada nesta importação.

## Proveniência e sequência
Manifesto completo em [M1-DOCUMENT-INTEGRITY.json](M1-DOCUMENT-INTEGRITY.json); estado corrente em [integração](../INTEGRACAO-DOCUMENTAL.md) e [handoff](../HANDOFF.md). Relatórios M0.1/M1 e [retomada anterior](M1-RETOMADA.md) foram preservados como evidência histórica, inclusive seus bloqueios de então.
Após aprovação documental e encerramento comprovado de #10, apresentar #11 — toolchain/identificadores, com G1 e licença antes do código. Sem implementação, merge, release, domínio ou licença adicionada nesta entrega.

## Verificação remota da publicação
- Importação publicada no commit af433269c7ee7387e550ef67afec1fbae117ef8825d50584b77c19efa8784773, PR #37 em rascunho; 54 blobs remotos comparados aos hashes locais: PASS.
- GitGuardian Security Checks do commit de importação: completed/success, um commit analisado, nenhum segredo detectado. Check observado em https://github.com/lucasouzadev/GGOT/runs/150514378829. Não é build, teste de aplicação ou revisão independente.
- Main conferida intacta em c217007daed0f0e7c4448f955fd40972eaa1eafa0389716cfb67a2d6e2614150; nenhum merge desta entrega. O SHA final e os checks da revisão documental ficam registrados na PR e issue #10.
