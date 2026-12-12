# App GGOT.club

Shell Flutter de Bootstrap, com Flutter 3.50.2 / Dart 3.14.2, Android API 24 e iOS 15.0. Identificador `club.ggot.app`. Os testes de PR são executados no GitHub Actions, sem assinatura ou pacote de distribuição.

A origem do serviço pode ser configurada com `--dart-define=GGOT_HEALTH_ORIGIN=https://...`. Sem configuração, o app informa esse estado. O cliente consulta apenas `/actuator/health/readiness`, exige HTTPS fora do loopback e aplica timeout. `--dart-define=GGOT_DEMO=true` habilita a amostra identificada de conteúdo nos builds debug.

As configurações das plataformas foram geradas pelo Flutter fixado na revisão `7ba05ddf9b7af365a5d690bd7c42718d74a17a75`. Os recursos gráficos são próprios do projeto. A licença e os avisos de componentes externos continuam aplicáveis. Veja o [Flutter SDK](https://github.com/flutter/flutter/blob/7ba05ddf9b7af365a5d690bd7c42718d74a17a75/LICENSE).

O Gradle Wrapper fixa 9.5.0 e valida o [checksum oficial da distribuição](https://gradle.org/release-checksums/#9.5.0). O pipeline de PR executa análise e testes Dart. Builds nativos, validação de dispositivo e Maestro são acompanhados na #23.
