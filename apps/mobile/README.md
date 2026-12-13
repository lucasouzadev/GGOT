# App GGOT.club

Shell Flutter de Bootstrap, com Flutter 3.50.2 / Dart 3.14.2, Android API 24 e iOS 15.0. Identificador `club.ggot.app`. Os testes de PR são executados no GitHub Actions, sem assinatura ou pacote de distribuição.

A origem do serviço pode ser configurada com `--dart-define=GGOT_HEALTH_ORIGIN=https://...`. Sem configuração, o app informa esse estado. O cliente consulta apenas `/actuator/health/readiness`, exige HTTPS fora do loopback e aplica timeout. `--dart-define=GGOT_DEMO=true` habilita a amostra identificada de conteúdo nos builds debug.

As configurações das plataformas foram geradas pelo Flutter fixado na revisão `7ba05ddf9b7af365a5d690bd7c42718d74a17a75`. Os recursos gráficos são próprios do projeto. A licença e os avisos de componentes externos continuam aplicáveis. Veja o [Flutter SDK](https://github.com/flutter/flutter/blob/7ba05ddf9b7af365a5d690bd7c42718d74a17a75/LICENSE).

O Gradle Wrapper fixa 9.5.0 e valida o [checksum oficial da distribuição](https://gradle.org/release-checksums/#9.5.0). O pipeline de PR executa análise e testes Dart. Builds nativos, validação de dispositivo e Maestro são acompanhados na #23.

## Login no sandbox

Para habilitar `Entrar` no Perfil, configure `GGOT_OIDC_ISSUER`, `GGOT_OIDC_CLIENT_ID` e `GGOT_IDENTITY_ORIGIN` como `--dart-define`. As duas origens usam HTTPS. Registre o callback `club.ggot.app://oauth/callback` para o cliente público no ambiente de teste. Configure o IdP para incluir o identificador da sessão e o público da API no access token.

O backend habilita `/api/v1/me` no perfil `db` com `ggot.identity.issuer`, `ggot.identity.jwks-uri`, `ggot.identity.audience` e `ggot.identity.client-id`. O público da API é diferente do identificador do cliente mobile. Em um primeiro acesso aceito, o backend cria a conta privada e registra a sessão. Tokens de acesso aceitos ficam no Keychain ou no armazenamento seguro Android. Se a sessão expirar, o app pede novo login. Logout e revogação pelo app seguem na #26.
