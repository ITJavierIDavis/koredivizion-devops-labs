#!/usr/bin/env bash
# plant-fault.sh - lab 1.8 ONLY. Simulates a teammate's careless change on the lab VM:
# nginx is moved from port 80 to 8080 and reloaded. Fully reversible: the original config
# is saved as /etc/nginx/sites-available/default.bak before anything changes.
# Run on the AWS lab VM, never on a real server: sudo bash plant-fault.sh
set -euo pipefail
[ "$(id -u)" -eq 0 ] || { echo "run with sudo" >&2; exit 1; }
S=/etc/nginx/sites-available
if [ -e "$S/default.bak" ]; then
  echo "A backup already exists ($S/default.bak). Restore it before planting the fault again." >&2
  exit 1
fi
cp "$S/default" "$S/default.bak"
sed -i -e 's/listen 80 default_server;/listen 8080 default_server;/' \
       -e 's/listen \[::\]:80 default_server;/listen [::]:8080 default_server;/' "$S/default"
nginx -t -q
systemctl reload nginx
echo "Fault planted at $(date -u +%H:%M:%S) UTC. Don't look at the config yet: start the guided lab."
