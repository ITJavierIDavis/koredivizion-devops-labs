#!/usr/bin/env bash
# setup-intranet.sh - lab 1.8: install nginx and publish a tiny "intranet" page on the lab VM.
# Run on the AWS lab VM: sudo bash setup-intranet.sh
set -euo pipefail
[ "$(id -u)" -eq 0 ] || { echo "run with sudo" >&2; exit 1; }
apt-get update -q
apt-get install -y -q nginx
cat > /var/www/html/index.html <<'HTML'
<!doctype html>
<title>Kore Intranet</title>
<h1>Kore Intranet</h1>
<p>Status: all systems normal.</p>
HTML
systemctl enable --now nginx
nginx -t
curl -sI http://localhost | head -n 1
echo "intranet ready on port 80"
