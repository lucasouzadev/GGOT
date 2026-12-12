#!/usr/bin/env bash
set -euo pipefail

backend="$GITHUB_WORKSPACE/.m1-backend"
compose_name="ggot-mobile-$GITHUB_RUN_ID-$GITHUB_RUN_ATTEMPT"
override="$RUNNER_TEMP/ggot-mobile-compose.yml"
log="$RUNNER_TEMP/ggot-mobile-backend.log"
jdk="$RUNNER_TEMP/mobile-jdk"
mkdir -p "$jdk/extracted"

curl --proto '=https' --proto-redir '=https' --tlsv1.2 -fsSL \
  'https://github.com/adoptium/temurin21-binaries/releases/download/jdk-21.0.13.1%2B2/OpenJDK21U-jdk_x64_linux_hotspot_21.0.13.1_2.tar.gz' \
  -o "$jdk/jdk.tar.gz"
printf '%s  %s\n' 'bb8a93f9ae6e7a693b2b721e85dbeff26ae1a77447985a8d7afcdd9c7cf6222e' "$jdk/jdk.tar.gz" | sha256sum --check --strict
tar -xzf "$jdk/jdk.tar.gz" -C "$jdk/extracted"
export JAVA_HOME="$(find "$jdk/extracted" -mindepth 1 -maxdepth 1 -type d -print -quit)"
export PATH="$JAVA_HOME/bin:$PATH"

compose_bin="$RUNNER_TEMP/docker-compose-5.8.1"
curl --proto '=https' --proto-redir '=https' -fsSL \
  'https://github.com/docker/compose/releases/download/v5.8.1/docker-compose-linux-x86_64' -o "$compose_bin"
printf '%s  %s\n' 'cf2713394ca63900da5d00e0be12045634cea93a504e1ab2f2ae24eed7f2d359' "$compose_bin" | sha256sum --check --strict
chmod +x "$compose_bin"
cat > "$override" <<'YAML'
services:
  db:
    ports:
      - "127.0.0.1:55434:5432"
networks:
  database:
    internal: false
YAML
export GGOT_DB_ADMIN_PASSWORD="$(openssl rand -hex 24)"
export GGOT_DB_MIGRATOR_PASSWORD="$(openssl rand -hex 24)"
export GGOT_DB_APP_PASSWORD="$(openssl rand -hex 24)"
compose=("$compose_bin" --project-name "$compose_name" --file "$backend/infra/compose.yaml" --file "$override")
api_pid=
cleanup() {
  if [[ -n "$api_pid" ]]; then kill -- "-$api_pid" 2>/dev/null || true; fi
  "${compose[@]}" down --volumes --remove-orphans
}
trap cleanup EXIT
"${compose[@]}" config --quiet
"${compose[@]}" up --detach --wait --wait-timeout 90
export GGOT_DB_URL='jdbc:postgresql://127.0.0.1:55434/ggot'
export SPRING_PROFILES_ACTIVE=db SERVER_ADDRESS=127.0.0.1 SERVER_PORT=18091
setsid "$backend/services/backend/mvnw" --batch-mode --no-transfer-progress spring-boot:run > "$log" 2>&1 &
api_pid=$!
up=0
for (( attempt=0; attempt<100; attempt++ )); do
  kill -0 "$api_pid" 2>/dev/null || break
  if curl -fsS --max-time 3 'http://127.0.0.1:18091/actuator/health/readiness' 2>/dev/null |
    python3 -c 'import json, sys; sys.exit(0 if json.load(sys.stdin) == {"status":"UP"} else 1)' 2>/dev/null; then
    up=1
    break
  fi
  sleep 2
done
if [[ "$up" != 1 ]]; then
  grep -E '^\[ERROR\].*(429|Could not resolve|Non-resolvable|Too Many Requests)' "$log" | head -5 || true
  echo 'Backend readiness never became UP on the disposable runner.'
  exit 1
fi
export GGOT_EXPECTED_STATE=ready
cd apps/mobile
flutter test --dart-define=GGOT_E2E_ORIGIN=http://127.0.0.1:18091 test/live_health_test.dart
"${compose[@]}" pause db
export GGOT_EXPECTED_STATE=unavailable
flutter test --dart-define=GGOT_E2E_ORIGIN=http://127.0.0.1:18091 test/live_health_test.dart
"${compose[@]}" unpause db
export GGOT_EXPECTED_STATE=ready
flutter test --dart-define=GGOT_E2E_ORIGIN=http://127.0.0.1:18091 test/live_health_test.dart
