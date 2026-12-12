# SPEC-identity — proposta

## Objetivo
Conta, sessão, perfil e política.

## Escopo e fronteiras
OIDC/PKCE, perfis, follows/blocks, revogação, exportação/exclusão; ACCESS-LIFECYCLE. Ver mapa e contratos. Sem dependências inversas.

## Estrutura e comandos
Ver [README](README.md) para convenções, ferramentas, comandos candidatos e limites de execução. Backend em services/backend/src/main/java/<domínio>; testes correspondentes em src/test; app em apps/mobile/lib/features/<domínio> quando houver superfície.

## Aceite e testes antes do código
A/B deny, logout em dois dispositivos, token antigo, retry de exclusão, restauração, handle Unicode e único. Validar loading, empty, error, success e offline nas superfícies pertinentes; sessão expirada, Unicode, retries e autorização. Evidências G1/G2 em QA; nenhum teste executado nesta etapa.

## Decisões abertas
Provedor e claims, retenção, idade, política de MFA.

## Gate
Aprovar mapa e spec, então elaborar plano e tarefas de uma fatia. Não implementar agora.
