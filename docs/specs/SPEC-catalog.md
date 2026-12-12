# SPEC-catalog — proposta

## Objetivo
Busca e detalhe de jogos.

## Escopo e fronteiras
Adapter de fornecedor, normalização, plataformas, cache configurável; fixtures primeiro. Ver mapa e contratos. Sem dependências inversas.

## Estrutura e comandos
Ver [README](README.md) para convenções, ferramentas, comandos candidatos e limites de execução. Backend em services/backend/src/main/java/<domínio>; testes correspondentes em src/test; app em apps/mobile/lib/features/<domínio> quando houver superfície.

## Aceite e testes antes do código
Dedup provider/id, Unicode, 429/timeout, fallback parcial e atribuição. Validar loading, empty, error, success e offline nas superfícies pertinentes; sessão expirada, Unicode, retries e autorização. Evidências G1/G2 em QA; nenhum teste executado nesta etapa.

## Decisões abertas
Licença/fornecedor e política de cache.

## Gate
Aprovar mapa e spec, então elaborar plano e tarefas de uma fatia. Não implementar agora.
