# M1 E04 — Plano da prova OIDC

A [issue #24](https://github.com/lucasouzadev/GGOT/issues/24) valida a [spec Identity](../specs/SPEC-identity.md) e a proposta do [ADR-004](../adr/004-identity.md). As políticas de conta e sessão seguem [ACCESS-LIFECYCLE](../ACCESS-LIFECYCLE.md). O proprietário aprovou o Gate I para a prova em sandbox.

## Escopo da prova

Usar um IdP de teste descartável, contas sintéticas e runner hospedado do GitHub. Registrar a versão do IdP e a configuração reproduzível do sandbox. A seleção do fornecedor de produção, os prazos de retenção, a idade mínima e a política final de MFA continuam como decisões da spec.

## Casos de aceitação

| Caso | Evidência esperada | Estado |
| --- | --- | --- |
| Autorização | Troca de código com PKCE S256, redirect permitido, validação de state e nonce. Rejeitar código com verificador incorreto e redirect fora da lista. | PASS no sandbox |
| Token | Validar assinatura e claims esperadas. Rejeitar emissor, público, algoritmo e prazo de expiração inválidos. | PASS no sandbox |
| Sessão | Conferir o identificador de sessão do ID token com a sessão do IdP e demonstrar a revogação no provedor. A checagem de sessão local segue para a integração do GGOT. | PASS no sandbox |
| Refresh | Demonstrar rotação e rejeição do refresh anterior. Documentar o resultado para a família de tokens. | PASS no sandbox |
| Recuperação e MFA | Demonstrar recuperação no sandbox e verificar que ela preserva a exigência de MFA. Registrar qualquer limitação do IdP de teste. | PASS no sandbox |

As verificações de protocolo se apoiam no [OAuth 2.0 Security BCP](https://www.rfc-editor.org/rfc/rfc9700.html) e nas [regras de validação do OpenID Connect Core](https://openid.net/specs/openid-connect-core-1_0.html#IDTokenValidation).

## Evidências e sequência

O [job de prova](https://github.com/lucasouzadev/GGOT/actions/runs/49054782813/job/150892076527) passou no commit `d35b5bc836e64baa945800fdea022c8a7f8274bab243d36e7d12576be7b4b5ee` com Keycloak 26.8.2 e Mailpit 1.33.1. O [Public CI](https://github.com/lucasouzadev/GGOT/actions/runs/49054782849) também passou no commit da prova. A revisão desta execução foi feita pelo agente que escreveu o teste. O aceite independente está pendente.

O refresh foi rotacionado e o anterior rejeitado. Depois da reutilização do anterior, o refresh mais novo devolveu HTTP 400 nessa configuração. A recuperação de senha exigiu novo login com MFA. A análise não valida telas Flutter, a sessão local ou outros provedores.

A #25 começa após o aceite da #24 e a autorização para integrar código de produto.
