#!/usr/bin/env bash
# collect.sh - capture evidence for one systemd unit. Read-only: changes nothing.
# Usage: bash collect.sh UNIT
set -u
unit="${1:?usage: collect.sh UNIT}"
out=~/lab-1.4/evidence/$(date -u +%Y%m%dT%H%M%SZ)-$unit
mkdir -p "$out"
{ date -u; hostname; whoami; } > "$out/context.txt"
systemctl status "$unit" --no-pager > "$out/status.txt" 2>&1
systemctl show "$unit" -p ActiveState,SubState,Result,ExecMainStatus,NRestarts > "$out/properties.txt"
journalctl -u "$unit" -n 50 --no-pager > "$out/journal.txt" 2>&1
df -h / > "$out/disk.txt"
echo "saved to $out"
