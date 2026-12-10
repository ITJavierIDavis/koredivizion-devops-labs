# Lab 1.6 evidence: SSH keys

- **Date (UTC):**
- **Where:** AWS lab VM (region: ____ ), client: codespace

Never paste a private key here.

## Server

- sshd listening on port 22 (`ss` line):
- Host key fingerprint from the console (`ssh-keygen -lf`):
- Fingerprint the client saw (`ssh-keygen -l -F`): Match? yes / no

## Key installation

Paste `stat -c '%A %U %G %n'` for `.ssh` and `authorized_keys`:

```text

```

## Access tests

| Test | Command | Result | Exit code |
|---|---|---|---|
| laboperator with its key | `ssh ... laboperator@vm 'whoami; hostname'` | | |
| ubuntu with laboperator's key | `ssh ... -o BatchMode=yes ubuntu@vm true` | | |
| laboperator after revocation | `ssh -o BatchMode=yes lab-operator true` | | |

## Audit

`Accepted publickey` line (IP addresses may stay; remove anything personal):

```text

```

Does its fingerprint match the installed key? yes / no

## sshd settings

- `permitrootlogin`:
- `passwordauthentication`:

## Reflection

Why use a separate key per account and per purpose instead of one key everywhere?
