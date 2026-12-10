# Lab 1.7 evidence: network diagnosis

- **Date (UTC):**
- **Where:** Codespaces

## My network

| Item | Command | Value |
|---|---|---|
| IP address and prefix | `ip -brief addr` | |
| Default gateway | `ip route` | |
| Route to 1.1.1.1 | `ip route get 1.1.1.1` | |
| DNS server | `dig example.com \| grep SERVER` | |

## Checks

Paste or attach `layers.txt`.

Did `ping` work? What does that prove, and what doesn't it prove?

## Script runs

| Command | Output (last line) | Exit code |
|---|---|---|
| `./network_diagnostics.sh` | | |
| `./network_diagnostics.sh nosuch.example.com` | | |
| `./network_diagnostics.sh 127.0.0.1 8001` | | |
| `SCHEME=http URL_PATH=/missing ./network_diagnostics.sh 127.0.0.1 8000` | | |

## My extension

- What I added:
- How I tested it:
- `shellcheck` result:

## Reflection

If an IP address works but the hostname doesn't, which layer do you check first, and with which command?
