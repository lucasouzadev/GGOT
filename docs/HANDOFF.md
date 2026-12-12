# Handoff — M1-T02 / validação via GitHub Actions

## Objetivo e autorização
Validar matriz/pin aprovados da #11 em **GitHub Actions**, conforme instrução explícita do proprietário: não utilizar seu computador. Não executar comandos, preparar SDKs, instalar pacotes ou usar WSL/runner self-hosted no computador do proprietário. Pedidos anteriores de ambiente local foram substituídos.
Aprovação cobre preparação de ferramentas e preflight versões/doctor/daemon. Sem aplicativo, builds distribuíveis, deploy, release, signing ou kit instalado.

## Git e continuidade
- Main base: `03ce96919375f2e3377ca783f32685a7ef694e530588ad3dbf8df009abfbcbd8`; PR #38 merged.
- PR #39 aberta na branch `docs/m1-toolchain-proposal`; incluir nela workflow/evidências para evitar PR paralela da mesma tarefa.
- #10 closed e marcada no M1; #11 open, versões/pin e SO mínimos aprovados. IDs/domínio candidatos. #12 não iniciada.

## Execução remota
[Workflow](../.github/workflows/toolchain-preflight.yml): Ubuntu 24.04 hospedado pelo GitHub; permissões read-only; sem secrets, persistência de credenciais ou pull_request_target. Actions oficiais por SHA, checkout somente de fontes públicas fixadas Flutter/kit, timeout de 25 minutos e concorrência por PR.
Verificar Java/Maven/Flutter/Dart/Compose, Docker do runner e PostgreSQL por comando sem servidor/rede/volume. Kit apenas lido no pin, sem instalador. Logs/summary registram checksums/digest. `flutter doctor -v` é diagnóstico separado; aviso não é aceite nativo.

## Evidências e limites
[ADR-010](adr/010-toolchain.md) contém versões aprovadas; [G1/G2](qa/M1-TOOLCHAIN-EVIDENCE.md) recebe URL/SHA/resultado real de cada run. Workflow preparado não é run concluído.
Inventários Windows/WSL anteriores são históricos, não critérios atuais. Nenhuma investigação local adicional autorizada.
UI/UX, responsividade, acessibilidade, app/backend/DB, integração, E2E/Maestro, QA físico e builds do aplicativo NOT RUN. Spring Boot em aplicação NOT RUN. Revisão independente BLOCKED.

## Próximo passo exato
Publicar workflow na PR #39 e observar run `pull_request` real. Falha exige leitura de logs antes da correção, máximo duas tentativas por causa; não relaxar versões, checksums, permissões ou segurança. Avisos doctor devem ficar BLOCKED específico.
Comprovar comandos remotos e atualizar #11 com URL/SHA/saídas; respeitar critérios de IDs. Não encerrar #11 só por merge/job verde; depois apresentar #12. Main não alterada nesta atuação.
