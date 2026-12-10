# Lab 1.5 evidence: disk alert

- **Date (UTC):**
- **Where:** AWS lab VM (region: ____ )

## Bytes incident

| | `df -h /mnt/labdisk` Use% | `df -i /mnt/labdisk` IUse% |
|---|---|---|
| During the alert | | |
| After the fix | | |

- File responsible and size:
- Process that wrote it / still running?:
- Was the log being rotated?:

## Inode incident

| | `df -h` Use% | `df -i` IUse% |
|---|---|---|
| After touching 1,100 files | | |
| After cleanup | | |

## Cron

- Cron line:
- Proof it ran (syslog line):
- First report line from `disk-report.log`:

## Cleanup

- Cron line removed: yes / no
- Loop disks unmounted and images deleted: yes / no

## Reflection

When would deleting a log file **not** free disk space, and how would you notice?
