#!/usr/bin/env bash
# fake-app.sh - a "buggy app" that writes the same log line until the disk is full.
# Lab use only: it writes to /mnt/labdisk (the 200 MB test disk), never to the real root disk.
set -u
target=/mnt/labdisk/logs/app.log
if ! mountpoint -q /mnt/labdisk; then
  echo "Refusing to run: /mnt/labdisk is not mounted (do lab 1.5 step 1 first)." >&2
  exit 1
fi
yes "INFO GET /api 200" | head -c 300M >> "$target"
