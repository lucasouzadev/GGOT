# SPEC-social — proposta

## Objetivo
Diário, feed e conversas.

## Escopo e fronteiras
Diário independente da coleção; feed cronológico paginado; comentários, likes e posts derivados opt-in. Ver mapa e contratos. Sem dependências inversas.

## Estrutura e comandos
Ver [README](README.md) para convenções, ferramentas, comandos candidatos e limites de execução. Backend em services/backend/src/main/java/<domínio>; testes correspondentes em src/test; app em apps/mobile/lib/features/<domínio> quando houver superfície.

## Aceite e testes antes do código
A/B block, comentários duplicados, deep link privado, cursor estável, exclusão de origem. Validar loading, empty, error, success e offline nas superfícies pertinentes; sessão expirada, Unicode, retries e autorização. Evidências G1/G2 em QA; nenhum teste executado nesta etapa.

## Decisões abertas
Política de publicação, limites e moderação.

## Gate
Aprovar mapa e spec, então elaborar plano e tarefas de uma fatia. Não implementar agora.
