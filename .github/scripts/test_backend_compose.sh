#!/usr/bin/env bash
set -euo pipefail
export GGOT_DB_ADMIN_PASSWORD="$(openssl rand -hex 24)"
export GGOT_DB_MIGRATOR_PASSWORD="$(openssl rand -hex 24)"
export GGOT_DB_APP_PASSWORD="$(openssl rand -hex 24)"
compose=("$GGOT_COMPOSE" --project-name "ggot-ci-$GITHUB_RUN_ID" --file infra/compose.yaml)
trap '"${compose[@]}" down --volumes --remove-orphans' EXIT
"${compose[@]}" config --quiet
"${compose[@]}" up --detach --wait --wait-timeout 90
db_id="$("${compose[@]}" ps -q db)"
test "$(docker inspect --format '{{len .HostConfig.PortBindings}}' "$db_id")" = 0
network="$(docker inspect --format '{{range $name, $conf := .NetworkSettings.Networks}}{{$name}}{{end}}' "$db_id")"
test "$(docker network inspect --format '{{.Internal}}' "$network")" = true
image="$("${compose[@]}" config --images)"
role="$(docker run --rm --network "$network" --env "PGPASSWORD=$GGOT_DB_APP_PASSWORD" \
  --entrypoint psql "$image" -X -v ON_ERROR_STOP=1 -h db -U ggot_app -d ggot -Atc \
  "SELECT current_user, rolsuper, rolcreatedb, rolcreaterole, has_schema_privilege(current_user, 'ggot', 'CREATE') FROM pg_roles WHERE rolname = current_user")"
test "$role" = 'ggot_app|f|f|f|f'
printf '%s\n' 'PASS: isolated Compose networking, authenticated app connection, role privileges'
