# Lab 1.4 evidence: service recovery

- **Date (UTC):**
- **Where:** AWS lab VM (region: ____ )

## nginx down and up

| Moment | `systemctl is-active nginx` | `curl -I http://localhost` first line |
|---|---|---|
| Before stop | | |
| After stop | | |
| After start | | |

## Automatic restart

| | MainPID | NRestarts |
|---|---|---|
| Before kill | | |
| After kill | | |

Journal line that shows the restart:

## Controlled error

- What I changed on purpose:
- Status message and exit code:
- Journal line that pointed to the cause:
- Evidence folder created by `collect.sh`:
- Fix applied:
- Verification command and result:

## Reflection

Why capture status and journal **before** restarting a broken service?
