# SPEC-collection — proposta

## Objetivo
Registro pessoal por jogo/plataforma.

## Escopo e fronteiras
Estados, rating, conquistas autodeclaradas, ETag, histórico; dono pelo token. Ver mapa e contratos. Sem dependências inversas.

## Estrutura e comandos
Ver [README](README.md) para convenções, ferramentas, comandos candidatos e limites de execução. Backend em services/backend/src/main/java/<domínio>; testes correspondentes em src/test; app em apps/mobile/lib/features/<domínio> quando houver superfície.

## Aceite e testes antes do código
Dois dispositivos, 412/428, remove coleção preserva diário, contadores dedup, não acessa B. Validar loading, empty, error, success e offline nas superfícies pertinentes; sessão expirada, Unicode, retries e autorização. Evidências G1/G2 em QA; nenhum teste executado nesta etapa.

## Decisões abertas
Política de histórico e offline.

## Gate
Aprovar mapa e spec, então elaborar plano e tarefas de uma fatia. Não implementar agora.
