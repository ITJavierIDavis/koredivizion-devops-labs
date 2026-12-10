# Module 01 labs

Hands-on practice for Module 01. Each lab has step-by-step instructions, starter scripts where needed, and an evidence template you fill in and commit.

Every lab is labeled with where to run it:

- **Codespaces**: runs in this repository's codespace. Nothing to install.
- **AWS VM**: needs a real Ubuntu server, because codespaces are containers without systemd, real disks or an SSH server. Create one with [`aws-lab-vm/`](aws-lab-vm/README.md), and delete it when you finish.

| Lab | Lesson | Runs on | Mini assignment |
|---|---|---|---|
| [1.1 Host discovery](lab-1.1-host-discovery/README.md) | The Linux operating environment | Codespaces | 1-A |
| [1.2 Filesystem](lab-1.2-filesystem/README.md) | Filesystem navigation and file operations | Codespaces | 1-A |
| [1.3 Users and permissions](lab-1.3-users-permissions/README.md) | Users, groups and permissions | Codespaces | 1-A |
| [1.4 Service recovery](lab-1.4-service-recovery/README.md) | Packages, processes and services | AWS VM | 1-B |
| [1.5 Disk alert](lab-1.5-disk-alert/README.md) | Logs, storage and scheduled work | AWS VM | — |
| [1.6 SSH keys](lab-1.6-ssh-keys/README.md) | SSH and secure administration | AWS VM | — |
| [1.7 Network diagnosis](lab-1.7-network-diagnosis/README.md) | Networking foundations | Codespaces | 1-C |
| [1.8 Outage](lab-1.8-outage/README.md) | HTTP, TLS and systematic troubleshooting | AWS VM | Project 01 |

## Ground rules for every lab

- Run lab commands only in your codespace or your own disposable lab VM, never on a work or production machine.
- Read a command before you run it. If you don't understand what it changes, stop and look it up.
- Evidence must be **sanitized**: no passwords, private keys, tokens, account IDs or personal data. Replace them with `<redacted>`.
- Commit and push after each lab (`git add . && git commit -m "Module 01: lab 1.x" && git push`).
- For AWS VM labs, create the VM when you start and delete it with the [teardown checklist](aws-lab-vm/teardown-checklist.md) when you finish. A running VM keeps costing money.

## Suggested order for the AWS VM labs

Labs 1.4, 1.5, 1.6 and 1.8 can share one VM. Create it once, do the four labs over one or two sessions, then tear it down. Stop it between sessions if you need a break of more than a few hours (see [Stop or delete?](aws-lab-vm/README.md#stop-or-delete)).
