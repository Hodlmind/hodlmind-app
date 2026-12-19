#!/bin/bash
set -euo pipefail
log=$(mktemp)
export LIBGL_ALWAYS_SOFTWARE=1
"$1" >"$log" 2>&1 &
pid=$!
finish() { kill -TERM "$pid" 2>/dev/null || true; wait "$pid" || true; }
trap finish EXIT
for i in {1..45}; do
    kill -0 "$pid" >/dev/null 2>&1 || { tail -30 "$log"; exit 1; }
    if grep -Fq '[boot] window-shown' "$log" && grep -Fq '[boot] update-gate-open' "$log"; then
        sleep 8
        kill -0 "$pid"
        xwininfo -root -tree >"$log.windows"
        grep -i 'hodlmind' "$log.windows"
        grep -F '[boot]' "$log" | tail -12
        echo 'HODLmind window still open after startup'
        exit 0
    fi
    sleep 1
done
tail -30 "$log"
exit 1
