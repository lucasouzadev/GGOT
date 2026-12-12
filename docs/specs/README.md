# Specs por domínio — rascunhos M0.1

Mapa em [MODULE-MAP](../MODULE-MAP.md). As specs abaixo são rascunhos de requisitos, a aprovar depois do mapa; não são plano de implementação nem autorização. Comandos candidatos (não executados): `cd services/backend && ./mvnw verify`, `cd apps/mobile && flutter analyze && flutter test`; smoke `maestro test maestro/flows/smoke.yaml` após preflight e build autorizado. Fixar caminhos/comandos e versões no bootstrap. Código: DTOs camelCase, enums UPPER_SNAKE_CASE, Java packages por domínio; exemplo de contrato `AccessDecision canRead(Viewer viewer, ResourceContext context)` (assinatura ilustrativa, não código). Sempre: testes primeiro, validação, autorização, evidência. Ask first: dependências, schema, CI, custos e mudança de contrato. Nunca: segredos, testes enfraquecidos, acesso indevido, deploy sem autorização. Testes unitários + integração PostgreSQL real + E2E iOS/Android para fluxos expostos.

- [bootstrap](SPEC-bootstrap.md)
- [identity](SPEC-identity.md)
- [catalog](SPEC-catalog.md)
- [collection](SPEC-collection.md)
- [curation](SPEC-curation.md)
- [social](SPEC-social.md)
- [notifications](SPEC-notifications.md)
- [moderation](SPEC-moderation.md)
- [media](SPEC-media.md)
- [awards](SPEC-awards.md)
