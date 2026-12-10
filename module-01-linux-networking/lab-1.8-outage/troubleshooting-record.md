# Troubleshooting record: intranet outage (lab 1.8)

Sanitize before committing: no passwords, keys, tokens or account IDs.

## Symptom and impact
- What was reported:
- Who is affected:
- Time window (UTC): from ____ to ____

## Context (step 1)
- Host:
- Time (UTC):
- User:
- OS:

## Evidence collected

| Step | Layer | Command | Result | Healthy? |
|---|---|---|---|---|
| 2 | Host: disk | `df -h /` | | |
| 2 | Host: inodes | `df -i /` | | |
| 2 | Host: memory | `free -h` | | |
| 2 | Host: load | `uptime` | | |
| 3 | Service state | `systemctl status nginx` | | |
| 3 | Recent changes | `journalctl -u nginx --since "30 minutes ago"` | | |
| 3 | Last good request | `tail /var/log/nginx/access.log` | | |
| 4 | Listener | `ss -lntp \| grep nginx` | | |
| 5 | Local HTTP | `curl -sI http://localhost/` | | |
| 6 | Name and route | `getent hosts`, `ip route get` | | |
| 7 | Remote TCP 22 | `nc -zv <vm-ip> 22` | | |
| 7 | Remote TCP 80 | `nc -zv <vm-ip> 80` | | |
| 7 | Remote HTTP | `curl -sI http://<vm-ip>/` | | |

## Recent changes and dependencies
- Change found (what, when, by whom if known):

## Hypothesis and test
- Hypothesis:
- Test that confirmed or rejected it:

## Fault domain and evidence (step 8)
- Fault domain: host / network / DNS / service / application
- Evidence line 1:
- Evidence line 2:
- Evidence line 3:

## Remediation (step 9)
- Change made:
- Why it is the smallest reversible change:

## Rollback
- Command(s) to undo the fix:

## Verification from the user's side (step 10)
- Command and result:

## Follow-up actions

| Action | Owner | Due |
|---|---|---|
| | | |

## What remains unknown
