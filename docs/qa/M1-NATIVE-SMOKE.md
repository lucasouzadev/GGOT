# M1 — smoke nativo por Actions

O proprietário autorizou Android debug em emulador e iOS debug sem assinatura em simulador, com fixtures sintéticas e capturas sanitizadas. O workflow manual fica limitado ao commit da main e ao ambiente `m1-native-qa`, sem segredos ou produtos distribuíveis.

## Configuração no GitHub

1. Criar previamente o ambiente `m1-native-qa` em Settings > Environments, restringir à main e exigir revisão antes do job. Isso evita a criação automática de um ambiente sem regras.
2. Depois de verificar a proteção, definir a variável de repositório `M1_NATIVE_QA_ENABLED` com valor `true` nas configurações de Actions. Com a variável ausente, nenhum job nativo pode iniciar.
3. Incorporar o shell e este workflow à main. Disparar **M1 native smoke** pelo GitHub e aprovar o ambiente pelo fluxo de revisão. Os artefatos conservam somente `comunidade-vazio.png` por plataforma por sete dias.
4. Abrir as duas capturas. Registrar SHA, iOS, Xcode, Android API, versão Maestro, resultado e qualquer limitação. Simulador e emulador não servem como QA físico.

- Android: runner ubuntu-24.04, emulador API 34 com KVM e SDK de licença disponível. O runner não aceita licenças interativamente.
- iOS: runner macos-15, iPhone disponível no Xcode, build de simulador debug sem assinatura.
- Flutter: 3.50.2 no commit fixado; dependências com lockfile obrigatório.
- Maestro: CLI 2.13.0 por SHA-256 oficial, executada localmente no runner, sem cloud.
- A validação da PR verifica as regras do workflow e os testes dessa política. Smoke nativo e inspeção de capturas ainda não executados nesta alteração.

[GitHub hosted runners](https://github.com/actions/runner-images) · [Maestro CLI 2.13.0](https://github.com/mobile-dev-inc/maestro/releases/tag/cli-2.13.0) · [Capturas Maestro](https://docs.maestro.dev/reference/commands-available/takescreenshot)
