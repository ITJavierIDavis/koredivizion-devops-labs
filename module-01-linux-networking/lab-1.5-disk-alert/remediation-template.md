# Incident note: simulated disk-space alert

- **Date and time (UTC):**
- **Host:**
- **Reported by / alert:**

## Impact
What stopped working, and for whom?

## Evidence
- `df -h` before:
- `df -i` before:
- Biggest folder (`du -xhd1 | sort -h`):
- Biggest file (`ls -lhS`) and what it contained:

## Cause
Which process wrote it, and why didn't rotation or monitoring stop it?

## Remediation
What exactly did you change? Why was it safe (known file, sample kept, retention checked)?

## Verification
- `df -h` after:

## Follow-up actions
| Action | Owner | Due |
|---|---|---|
| Configure log rotation for the app | | |
| Alert at 80% before the disk is full | | |
