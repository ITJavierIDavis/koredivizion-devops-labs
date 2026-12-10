#!/usr/bin/env bash
# disk-report.sh - lab disk usage report. Run from cron every 5 minutes.
# Uses full paths because cron runs with a minimal PATH.
echo "== $(/usr/bin/date -u +%FT%TZ) $(/usr/bin/hostname)"
/usr/bin/df -h /mnt/labdisk
/usr/bin/df -i /mnt/labdisk
