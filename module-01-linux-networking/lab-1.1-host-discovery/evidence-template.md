# Lab 1.1 evidence: host discovery

Sanitize before committing: no passwords, keys, tokens, Machine IDs, Boot IDs or account IDs.

- **Date (UTC):**
- **Where:** Codespaces / lab VM
- **Student GitHub user:**

## Host facts

| Question | Command | Answer |
|---|---|---|
| Who am I? | `whoami` | |
| Which groups? | `id` | |
| Which OS? | `grep PRETTY_NAME /etc/os-release` | |
| Which kernel? | `uname -r` | |
| How many CPUs? | `nproc` | |
| How much memory is available? | `free -h` | |
| How full is the root disk? | `df -h /` | |

## Exit codes

| Command | Exit code | What it means |
|---|---|---|
| `ls /etc/hostname` | | |
| `ls /does/not/exist` | | |

## Output streams

In one or two sentences: what is the difference between `> file`, `2> file` and `> file 2>&1`?

## Inventory script

- Extra section I added:
- `shellcheck` result:
- Exit code:

## Reflection

What would you check first on a server you've never seen before, and why?
