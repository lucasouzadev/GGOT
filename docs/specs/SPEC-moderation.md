# SPEC-moderation — proposta

## Objetivo
Denúncia, bloqueio administrativo e recurso.

## Escopo e fronteiras
RBAC/MFA, fila, trilha, revisão de conteúdo; operação humana definida. Ver mapa e contratos. Sem dependências inversas.

## Estrutura e comandos
Ver [README](README.md) para convenções, ferramentas, comandos candidatos e limites de execução. Backend em services/backend/src/main/java/<domínio>; testes correspondentes em src/test; app em apps/mobile/lib/features/<domínio> quando houver superfície.

## Aceite e testes antes do código
Usuário sem role negado, auditoria, recurso, remoção e invalidação de acesso. Validar loading, empty, error, success e offline nas superfícies pertinentes; sessão expirada, Unicode, retries e autorização. Evidências G1/G2 em QA; nenhum teste executado nesta etapa.

## Decisões abertas
Responsável, SLAs, política de conteúdo e menores.

## Gate
Aprovar mapa e spec, então elaborar plano e tarefas de uma fatia. Não implementar agora.
