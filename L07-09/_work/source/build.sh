#!/usr/bin/env bash
# Build a debug-signed APK of the Deutsch L7-9 Exams Android shell around a www folder.
# Usage: build.sh WWW_DIR OUTPUT_APK
set -euo pipefail

if [ "$#" -ne 2 ]; then
    echo "usage: $0 WWW_DIR OUTPUT_APK" >&2
    exit 2
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$SCRIPT_DIR/android"
ASSETS_WWW="$PROJECT_DIR/app/src/main/assets/www"

WWW_DIR="$(cd "$1" 2>/dev/null && pwd)" || { echo "error: WWW_DIR not found: $1" >&2; exit 1; }
if [ ! -f "$WWW_DIR/index.html" ]; then
    echo "error: $WWW_DIR has no index.html" >&2
    exit 1
fi

OUT_DIR="$(cd "$(dirname "$2")" 2>/dev/null && pwd)" || { echo "error: output folder does not exist: $(dirname "$2")" >&2; exit 1; }
OUTPUT_APK="$OUT_DIR/$(basename "$2")"

SDK_DIR="${ANDROID_HOME:-${ANDROID_SDK_ROOT:-/home/claude/android-sdk}}"
if [ ! -d "$SDK_DIR/platforms" ]; then
    echo "error: Android SDK not found at $SDK_DIR" >&2
    exit 1
fi
printf 'sdk.dir=%s\n' "$SDK_DIR" > "$PROJECT_DIR/local.properties"

if [ -n "${GRADLE_BIN:-}" ]; then
    GRADLE="$GRADLE_BIN"
elif [ -x /opt/gradle/bin/gradle ]; then
    GRADLE=/opt/gradle/bin/gradle
else
    GRADLE="$(command -v gradle || true)"
fi
if [ -z "$GRADLE" ] || [ ! -x "$GRADLE" ]; then
    echo "error: gradle not found (set GRADLE_BIN)" >&2
    exit 1
fi

# Replace the bundled web app with a fresh copy of WWW_DIR.
rm -rf "$ASSETS_WWW"
mkdir -p "$ASSETS_WWW"
cp -R "$WWW_DIR/." "$ASSETS_WWW/"

cd "$PROJECT_DIR"
"$GRADLE" --no-daemon --console=plain assembleDebug

BUILT_APK="$PROJECT_DIR/app/build/outputs/apk/debug/app-debug.apk"
if [ ! -f "$BUILT_APK" ]; then
    echo "error: expected APK not produced: $BUILT_APK" >&2
    exit 1
fi
cp -f "$BUILT_APK" "$OUTPUT_APK"
echo "built: $OUTPUT_APK"
