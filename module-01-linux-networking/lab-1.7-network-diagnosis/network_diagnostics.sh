#!/usr/bin/env bash
# network_diagnostics.sh - check DNS, TCP and HTTP separately (mini assignment 1-C).
# Usage: ./network_diagnostics.sh [host] [port]
#   Settings (environment variables, all optional):
#     TARGET_HOST  default host when no argument is given (example.com)
#     TARGET_PORT  default port when no argument is given (443)
#     SCHEME       http or https (default: https, or http when the port is 80)
#     URL_PATH     path to request (default: /)
#     TIMEOUT      seconds for each network check (default: 5)
# Exit codes: 0 ok, 1 DNS failed, 2 TCP failed, 3 HTTP failed, 4 usage or missing tool
# Contains no credentials. Read-only: it only looks things up and connects.
set -uo pipefail

HOST="${1:-${TARGET_HOST:-example.com}}"
PORT="${2:-${TARGET_PORT:-443}}"
if [ "$PORT" = "80" ]; then DEFAULT_SCHEME=http; else DEFAULT_SCHEME=https; fi
SCHEME="${SCHEME:-$DEFAULT_SCHEME}"
URL_PATH="${URL_PATH:-/}"
TIMEOUT="${TIMEOUT:-5}"

for tool in getent nc curl; do
  command -v "$tool" > /dev/null || { echo "missing tool: $tool" >&2; exit 4; }
done
case "$PORT" in ''|*[!0-9]*) echo "port must be a number: $PORT" >&2; exit 4 ;; esac

echo "Target: $HOST port $PORT"

# 1. DNS: does the name resolve?
IP=$(getent ahosts "$HOST" | awk 'NR==1 {print $1}')
if [ -z "$IP" ]; then
  echo "DNS  FAIL  cannot resolve $HOST"
  exit 1
fi
echo "DNS  OK    $HOST -> $IP"

# 2. TCP: can we connect to the port?
if ! nc -z -w "$TIMEOUT" "$IP" "$PORT" 2> /dev/null; then
  echo "TCP  FAIL  no connection to $IP port $PORT"
  exit 2
fi
echo "TCP  OK    $IP port $PORT accepts connections"

# 3. HTTP: does the application answer with a success or redirect code?
URL="$SCHEME://$HOST:$PORT$URL_PATH"
CODE=$(curl -s -o /dev/null -w '%{http_code}' --max-time "$TIMEOUT" "$URL")
if [ "$CODE" -lt 200 ] || [ "$CODE" -ge 400 ]; then
  echo "HTTP FAIL  $URL returned $CODE"
  exit 3
fi
echo "HTTP OK    $URL returned $CODE"
exit 0
