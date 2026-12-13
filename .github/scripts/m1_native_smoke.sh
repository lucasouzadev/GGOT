#!/usr/bin/env bash
set -euo pipefail

platform="$1"
case "$platform" in android|ios) ;; *) echo "Unknown platform" >&2; exit 2 ;; esac

root="$GITHUB_WORKSPACE"
flutter="$root/.ci-flutter/bin/flutter"
work="$RUNNER_TEMP/ggot-native"
expected_sha='7ba05ddf9b7af365a5d690bd7c42718d74a17a75'
mkdir -p "$work/evidence" "$work/archive" "$work/maestro-output"

git -C "$root/.ci-flutter" fetch --depth=1 origin refs/tags/3.50.2:refs/tags/3.50.2
test "$(git -C "$root/.ci-flutter" rev-parse '3.50.2^{commit}')" = "$expected_sha"
test "$(git -C "$root/.ci-flutter" rev-parse HEAD)" = "$expected_sha"
"$flutter" --version
"$flutter" --version --machine > "$work/flutter.json"
python3 - "$work/flutter.json" <<'PY'
import json
import sys
from pathlib import Path
info = json.loads(Path(sys.argv[1]).read_text())
assert info["frameworkVersion"] == "3.50.2"
assert info["dartSdkVersion"].startswith("3.14.2")
PY

if [ -n "${JAVA_HOME_21_X64:-}" ]; then
  export JAVA_HOME="$JAVA_HOME_21_X64"
elif [ -n "${JAVA_HOME_21_ARM64:-}" ]; then
  export JAVA_HOME="$JAVA_HOME_21_ARM64"
fi
if [ -n "${JAVA_HOME:-}" ]; then export PATH="$JAVA_HOME/bin:$PATH"; fi
java -version
curl --proto '=https' --proto-redir '=https' --tlsv1.2 -fsSL \
  'https://github.com/mobile-dev-inc/Maestro/releases/download/cli-2.13.0/maestro.zip' \
  -o "$work/maestro.zip"
printf '%s  %s\n' 'ccc536679ed35e3a84b7e9e5c364f2371204c291fb331fec8c00e3e496dda5ff' "$work/maestro.zip" | shasum -a 256 -c
unzip -q "$work/maestro.zip" -d "$work/archive"
maestro="$(find "$work/archive" -type f -path '*/bin/maestro' -print -quit)"
test -n "$maestro"
chmod +x "$maestro"
export MAESTRO_CLI_NO_ANALYTICS=true
"$maestro" --version

app="$root/apps/mobile"
cd "$app"
python3 ../../.claude/agent-kit/e2e_preflight.py --flows .maestro
"$flutter" pub get --enforce-lockfile

if [[ "$platform" == android ]]; then
  if [[ ! -c /dev/kvm ]]; then
    echo 'The GitHub-hosted runner did not expose /dev/kvm.' >&2
    exit 1
  fi
  if [[ ! -r /dev/kvm || ! -w /dev/kvm ]]; then
    sudo setfacl -m "u:$(id -un):rw" /dev/kvm
  fi
  if [[ ! -r /dev/kvm || ! -w /dev/kvm ]]; then
    echo 'The runner user still cannot access /dev/kvm.' >&2
    exit 1
  fi
  sdk="${ANDROID_SDK_ROOT:-${ANDROID_HOME:?Android SDK is unavailable}}"
  tools="$sdk/cmdline-tools/latest/bin"
  system_image='system-images;android-34;google_apis;x86_64'
  # QEMU links libpulse.so.0 even with emulator audio disabled.
  sudo apt-get -o Acquire::Retries=3 update
  sudo apt-get -o Acquire::Retries=3 install -y --no-install-recommends libpulse0
  "$tools/sdkmanager" "$system_image"
  avd_name=ggot-m1
  export ANDROID_USER_HOME="$work/android-user"
  export ANDROID_AVD_HOME="$ANDROID_USER_HOME/avd"
  mkdir -p "$ANDROID_AVD_HOME"
  printf 'no\n' | "$tools/avdmanager" create avd --force --name "$avd_name" \
    --package "$system_image" --path "$ANDROID_AVD_HOME/$avd_name.avd"

  emulator="$sdk/emulator/emulator"
  avds="$("$emulator" -list-avds)"
  if [[ ! -f "$ANDROID_AVD_HOME/$avd_name.ini" ]] || ! grep -Fxq "$avd_name" <<< "$avds"; then
    echo "Android emulator cannot locate $avd_name in $ANDROID_AVD_HOME." >&2
    "$tools/avdmanager" list avd >&2
    exit 1
  fi
  adb="$sdk/platform-tools/adb"
  device=emulator-5554
  boot_log="$work/emulator.log"
  "$emulator" -version
  "$emulator" -accel-check
  "$adb" start-server

  echo 'Starting Android API 34 emulator.'
  "$emulator" -avd "$avd_name" -port 5554 -no-window -no-audio -no-snapshot -no-boot-anim \
    -gpu swiftshader > "$boot_log" 2>&1 &
  emulator_pid=$!
  trap 'kill "$emulator_pid" 2>/dev/null || true' EXIT

  boot_deadline=$((SECONDS + 480))
  boot_completed=
  while ((SECONDS < boot_deadline)) && kill -0 "$emulator_pid" 2>/dev/null; do
    boot_completed="$(timeout 5s "$adb" -s "$device" shell getprop sys.boot_completed 2>/dev/null | tr -d '\r' || true)"
    if [[ "$boot_completed" == 1 ]]; then
      break
    fi
    sleep 3
  done
  if [[ "$boot_completed" != 1 ]]; then
    if kill -0 "$emulator_pid" 2>/dev/null; then
      echo 'Android emulator did not finish booting within eight minutes.' >&2
    else
      echo 'Android emulator exited before it finished booting.' >&2
    fi
    timeout 5s "$adb" devices -l >&2 || true
    tail -n 80 "$boot_log" >&2
    exit 1
  fi
  echo 'Android emulator boot completed.'
  "$adb" -s "$device" shell input keyevent 82
  "$flutter" build apk --debug --no-pub
  "$adb" -s "$device" install build/app/outputs/flutter-apk/app-debug.apk
else
  xcodebuild -version
  xcrun simctl list devices available -j > "$work/devices.json"
  device="$(python3 - "$work/devices.json" <<'PY'
import json
import re
import sys
from pathlib import Path
runtimes = json.loads(Path(sys.argv[1]).read_text())["devices"]
for runtime in sorted(runtimes, key=lambda v: tuple(map(int, re.findall(r"\d+", v))), reverse=True):
    if ".iOS-" not in runtime:
        continue
    for device in runtimes[runtime]:
        if device.get("isAvailable") and device["name"].startswith("iPhone"):
            print(device["udid"])
            raise SystemExit(0)
raise SystemExit("Hosted runner has no available iPhone simulator")
PY
  )"
  xcrun simctl boot "$device"
  trap 'xcrun simctl shutdown "$device" 2>/dev/null || true' EXIT
  xcrun simctl bootstatus "$device" -b
  "$flutter" build ios --simulator --debug --no-codesign --no-pub
  xcrun simctl install "$device" build/ios/iphonesimulator/Runner.app
fi

if "$maestro" --device "$device" test --test-output-dir "$work/maestro-output" .maestro/bootstrap.yaml; then
  : # Save the screenshot taken by the flow below.
else
  status=$?
  if [[ "$platform" == android ]]; then
    "$adb" -s "$device" shell screencap -p /data/local/tmp/ggot-smoke-failure.png &&
      "$adb" -s "$device" pull /data/local/tmp/ggot-smoke-failure.png "$work/evidence/smoke-failure.png" || true
  else
    xcrun simctl io "$device" screenshot "$work/evidence/smoke-failure.png" || true
  fi
  exit "$status"
fi
capture="$(find "$work/maestro-output" "$app/.maestro" -type f -name 'comunidade-vazio.png' -print -quit)"
test -n "$capture"
cp "$capture" "$work/evidence/comunidade-vazio.png"
