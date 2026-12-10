# Runbook: heartbeat service

1. **Purpose and owner**
   - What the service does:
   - Owner / team:

2. **System and dependencies**
   - Host(s):
   - Unit file:
   - Program:
   - Runs as user:
   - Depends on:

3. **Symptoms and impact**
   - What users or monitoring notice:

4. **Checks and expected output** (run these first, change nothing)
   | Check | Command | Healthy output |
   |---|---|---|
   | Is it running? | `systemctl is-active heartbeat` | `active` |
   | Recent logs | `journalctl -u heartbeat -n 20 --no-pager` | |
   | Restart count | `systemctl show heartbeat -p NRestarts` | |
   | Disk space | `df -h /` | |

5. **Capture evidence**
   - Command: `bash collect.sh heartbeat`

6. **Diagnosis decision tree**
   - If the status shows `203/EXEC`:
   - If it keeps restarting:
   - If the disk is full:

7. **Safe remediation** (smallest reversible change first)

8. **Post-change verification**

9. **Rollback**

10. **Escalation**
    - Escalate when:
    - Who to contact and what evidence to attach:
