# SPEC-curation — proposta

## Objetivo
Listas e favoritos pessoais.

## Escopo e fronteiras
Lista simples alpha; ranking/tier depois; ordem transacional, saved list com acesso atual. Ver mapa e contratos. Sem dependências inversas.

## Estrutura e comandos
Ver [README](README.md) para convenções, ferramentas, comandos candidatos e limites de execução. Backend em services/backend/src/main/java/<domínio>; testes correspondentes em src/test; app em apps/mobile/lib/features/<domínio> quando houver superfície.

## Aceite e testes antes do código
Reordenação paralela, posição única, máximo de favoritos, block e visibilidade. Validar loading, empty, error, success e offline nas superfícies pertinentes; sessão expirada, Unicode, retries e autorização. Evidências G1/G2 em QA; nenhum teste executado nesta etapa.

## Decisões abertas
Limite de itens/favoritos e prioridade ranking/tier.

## Gate
Aprovar mapa e spec, então elaborar plano e tarefas de uma fatia. Não implementar agora.
