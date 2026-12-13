# M1 E04 — Plano da prova OIDC

A [issue #24](https://github.com/lucasouzadev/GGOT/issues/24) valida a [spec Identity](../specs/SPEC-identity.md) e a proposta do [ADR-004](../adr/004-identity.md). As políticas de conta e sessão seguem [ACCESS-LIFECYCLE](../ACCESS-LIFECYCLE.md). Este plano aguarda aprovação do Gate I.

## Escopo da prova

Usar um IdP de teste descartável, contas sintéticas e runner hospedado do GitHub. Registrar a versão do IdP e a configuração reproduzível do sandbox. A seleção do fornecedor de produção, os prazos de retenção, a idade mínima e a política final de MFA continuam como decisões da spec.

## Casos de aceitação

| Caso | Evidência esperada | Estado |
| --- | --- | --- |
| Autorização | Troca de código com PKCE S256, redirect permitido, validação de state e nonce. Rejeitar código com verificador incorreto e redirect fora da lista. | NOT RUN |
| Token | Validar assinatura e claims esperadas. Rejeitar emissor, público, algoritmo e prazo de expiração inválidos. | NOT RUN |
| Sessão | Vincular a sessão local a um identificador verificável e conferir a rejeição após revogação local. | NOT RUN |
| Refresh | Demonstrar rotação e rejeição do refresh anterior. Documentar o resultado para a família de tokens. | NOT RUN |
| Recuperação e MFA | Demonstrar recuperação no sandbox e verificar que ela preserva a exigência de MFA. Registrar qualquer limitação do IdP de teste. | NOT RUN |

As verificações de protocolo se apoiam no [OAuth 2.0 Security BCP](https://www.rfc-editor.org/rfc/rfc9700.html) e nas [regras de validação do OpenID Connect Core](https://openid.net/specs/openid-connect-core-1_0.html#IDTokenValidation).

## Evidências e sequência

Registrar resultado por caso, SHA, execução e versão do IdP na #24 e no handoff. Usar evidências sanitizadas, com nomes de cenários e mensagens de erro controladas. O G2 da prova exige resultados observados. Implementar login e conta local na #25 somente após a aceitação da #24.
