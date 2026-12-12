# SPEC-awards — proposta

## Objetivo
Voto anual íntegro e histórico agregado.

## Escopo e fronteiras
AWARDS-RULES; cutoff, snapshot atômico, concorrência e carga; edição sandbox. Ver mapa e contratos. Sem dependências inversas.

## Estrutura e comandos
Ver [README](README.md) para convenções, ferramentas, comandos candidatos e limites de execução. Backend em services/backend/src/main/java/<domínio>; testes correspondentes em src/test; app em apps/mobile/lib/features/<domínio> quando houver superfície.

## Aceite e testes antes do código
Voto×voto×fechamento×deleção, empate/zero, retry, restore, p95/p99. Validar loading, empty, error, success e offline nas superfícies pertinentes; sessão expirada, Unicode, retries e autorização. Evidências G1/G2 em QA; nenhum teste executado nesta etapa.

## Decisões abertas
Elegibilidade, parcial oculto, desempate, orçamento PITR e regulamento.

## Gate
Aprovar mapa e spec, então elaborar plano e tarefas de uma fatia. Não implementar agora.
