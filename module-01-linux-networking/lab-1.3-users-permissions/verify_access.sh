#!/usr/bin/env bash
# verify_access.sh - prove who can read, list and write /srv/app-config.
# Usage: bash verify_access.sh [folder]
# Runs each test as another user with "sudo -u". Changes nothing except a
# temporary file that only appears if a write is (wrongly) allowed.
set -uo pipefail

DIR="${1:-/srv/app-config}"
FILE="$DIR/app.yml"
USERS=(laboperator labguest)

try() {
  local user="$1" label="$2"; shift 2
  if sudo -u "$user" "$@" > /dev/null 2>&1; then
    printf '  %-12s %-12s ALLOWED\n' "$user" "$label"
  else
    printf '  %-12s %-12s DENIED\n' "$user" "$label"
  fi
}

echo "Access test for $DIR - $(date -u +%FT%TZ)"
stat -c '  %A %a %U:%G %n' "$DIR" "$FILE"
echo
for u in "${USERS[@]}"; do
  if ! id "$u" > /dev/null 2>&1; then
    echo "  $u does not exist (create it first)"
    continue
  fi
  try "$u" "read file"   cat "$FILE"
  try "$u" "list folder" ls "$DIR"
  try "$u" "change file" test -w "$FILE"
  try "$u" "create file" touch "$DIR/write-test"
done
sudo rm -f "$DIR/write-test"
