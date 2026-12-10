#!/usr/bin/env bash
# host_inventory.sh - print a short, shareable inventory of this Linux host.
# Usage: ./host_inventory.sh
# Exit codes: 0 report printed, 1 not running on Linux.
# Safe to run: it only reads information and changes nothing.
set -uo pipefail

if [ "$(uname -s)" != "Linux" ]; then
  echo "This script expects Linux." >&2
  exit 1
fi

section() { printf '\n== %s\n' "$1"; }

echo "Host inventory - $(date -u +%FT%TZ)"

section "Identity"
echo "User:      $(whoami)"
echo "Groups:    $(id -nG)"
echo "Hostname:  $(hostname)"

section "Operating system"
grep PRETTY_NAME /etc/os-release | cut -d= -f2 | tr -d '"'
echo "Kernel:    $(uname -r)"
echo "Uptime:    $(uptime -p 2>/dev/null || uptime)"

section "Resources"
echo "CPUs:      $(nproc)"
free -h | awk 'NR==2 {print "Memory:    " $2 " total, " $7 " available"}'
df -h / | awk 'NR==2 {print "Root disk: " $2 " total, " $4 " free (" $5 " used)"}'

# TODO (lab 1.1, step 5): add one more section of your own below.

exit 0
