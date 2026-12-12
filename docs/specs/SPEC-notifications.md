# SPEC-notifications — proposta

## Objetivo
Caixa de entrada contextual.

## Escopo e fronteiras
Eventos sem texto privado, dedup recipient/event/kind, read/unread; push adiado. Ver mapa e contratos. Sem dependências inversas.

## Estrutura e comandos
Ver [README](README.md) para convenções, ferramentas, comandos candidatos e limites de execução. Backend em services/backend/src/main/java/<domínio>; testes correspondentes em src/test; app em apps/mobile/lib/features/<domínio> quando houver superfície.

## Aceite e testes antes do código
Evento duplicado, alvo excluído, bloqueio, unread consistente, reabrir link. Validar loading, empty, error, success e offline nas superfícies pertinentes; sessão expirada, Unicode, retries e autorização. Evidências G1/G2 em QA; nenhum teste executado nesta etapa.

## Decisões abertas
Retenção e notificações push futuras.

## Gate
Aprovar mapa e spec, então elaborar plano e tarefas de uma fatia. Não implementar agora.
