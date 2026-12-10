#!/usr/bin/env python3
"""DevOps Academy automated grader.

Grades every assignment folder it finds in a student's lab repository and writes the results as JSON.
It runs inside the Academy's reusable GitHub Actions workflow; students don't edit this file.

Usage: grade.py --repo PATH --out results.json [--runner docker|local]

Student scripts are only executed through run_student(): in CI that is a throwaway Docker container that sees
a read-only copy of the assignment folder and none of the workflow's environment (so student code can't
read the workflow's token). --runner local is for testing the grader itself.
"""

import argparse
import json
import os
import re
import shutil
import subprocess
from pathlib import Path

ASSIGNMENTS = {
    "1-A": "module-01-linux-networking/assignments/1-A",
    "1-B": "module-01-linux-networking/assignments/1-B",
    "1-C": "module-01-linux-networking/assignments/1-C",
    "project-01": "module-01-linux-networking/project-01",
}
SANDBOX_IMAGE = "academy-sandbox"
SECRET_PATTERNS = [
    (re.compile(r"-----BEGIN (?:RSA |OPENSSH |EC |DSA )?PRIVATE KEY-----"), "a private key"),
    (re.compile(r"\bAKIA[0-9A-Z]{16}\b"), "an AWS access key ID"),
    (re.compile(r"aws_secret_access_key\s*[=:]\s*['\"]?[A-Za-z0-9/+]{40}"), "an AWS secret access key"),
    (re.compile(r"\bgh[pousr]_[A-Za-z0-9]{36,}\b"), "a GitHub token"),
]
DESTRUCTIVE = [
    (re.compile(r"\brm\s+-[a-zA-Z]*r[a-zA-Z]*f?[a-zA-Z]*\s+(--no-preserve-root\s+)?/(\s|$|\*)"), "rm -rf /"),
    (re.compile(r"\bmkfs(\.\w+)?\b"), "mkfs (formats a disk)"),
    (re.compile(r"\bdd\s+[^\n]*of=/dev/"), "dd to a device"),
    (re.compile(r"chmod\s+-R\s+777\s+/(\s|$)"), "chmod -R 777 /"),
    (re.compile(r":\(\)\s*\{\s*:\|:&\s*\};:"), "a fork bomb"),
]


def code_lines(text: str) -> list[str]:
    """Script lines without comments, so a command mentioned only in a comment doesn't count."""
    out = []
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("#"):
            continue
        out.append(re.sub(r"\s+#.*$", "", line))
    return out


def has(lines: list[str], pattern: str) -> bool:
    return any(re.search(pattern, line) for line in lines)


def first_index(lines: list[str], pattern: str) -> int | None:
    for i, line in enumerate(lines):
        if re.search(pattern, line):
            return i
    return None


def strict_mode(text: str) -> bool:
    lines = code_lines(text)
    return has(lines, r"set\s+-[a-z]*e") and has(lines, r"set\s+(-[a-z]*u|-o\s+nounset)") and has(lines, r"pipefail")


def shellcheck_ok(path: Path) -> tuple[bool, str]:
    if not shutil.which("shellcheck"):
        return False, "shellcheck isn't available on the grader"
    result = subprocess.run(["shellcheck", "-S", "warning", "-f", "gcc", str(path)], capture_output=True, text=True, timeout=60)
    if result.returncode == 0:
        return True, ""
    first = result.stdout.strip().splitlines()[0] if result.stdout.strip() else "shellcheck reported problems"
    return False, first.replace(str(path.parent) + "/", "")


def scan_secrets(root: Path) -> list[str]:
    found = []
    for path in root.rglob("*"):
        if ".git" in path.parts or not path.is_file() or path.stat().st_size > 2_000_000:
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for pattern, label in SECRET_PATTERNS:
            if pattern.search(text):
                found.append(f"{path.relative_to(root)} looks like it contains {label}")
    return found


class Runner:
    def __init__(self, mode: str):
        self.mode = mode

    def run(self, folder: Path, script: str, args: list[str], timeout: int = 25) -> tuple[int, str]:
        """Run a student script and return (exit code, combined output). Exit 124 means it timed out."""
        if self.mode == "docker":
            cmd = ["docker", "run", "--rm", "--network", "host", "--read-only", "--tmpfs", "/tmp", "--cap-drop", "ALL",
                   "--security-opt", "no-new-privileges", "--memory", "256m", "--pids-limit", "128",
                   "-v", f"{folder.resolve()}:/work:ro", "-w", "/work", SANDBOX_IMAGE, "bash", script, *args]
            env = {"PATH": os.environ.get("PATH", "/usr/bin:/bin")}
        else:
            cmd = ["bash", script, *args]
            env = {"PATH": os.environ.get("PATH", "/usr/bin:/bin"), "HOME": "/tmp"}
        try:
            result = subprocess.run(cmd, cwd=None if self.mode == "docker" else folder, capture_output=True, text=True, timeout=timeout, env=env)
            return result.returncode, (result.stdout + result.stderr)[-4000:]
        except subprocess.TimeoutExpired:
            return 124, "timed out"


def check(cid: str, name: str, points: int, passed: bool, hint: str = "") -> dict:
    return {"id": cid, "name": name, "points": points, "passed": bool(passed), "hint": "" if passed else hint}


def missing(cid: str, name: str, points: int, filename: str) -> dict:
    return check(cid, name, points, False, f"Add {filename} to this folder.")


def grade_1a(folder: Path, root: Path, runner: Runner) -> list[dict]:
    script, readme = folder / "baseline.sh", folder / "README.md"
    if not script.is_file():
        return [missing("script", "baseline.sh exists", 100, "baseline.sh")]
    text = script.read_text(errors="ignore")
    lines = code_lines(text)
    sc_ok, sc_hint = shellcheck_ok(script)
    destructive = [label for pattern, label in DESTRUCTIVE if any(pattern.search(line) for line in lines)]
    user_created = has(lines, r"\b(useradd|adduser)\b")
    membership = has(lines, r"\b(id|groups)\s+\S+|getent\s+group\b")
    return [
        check("script", "baseline.sh exists", 10, True),
        check("strict", "Uses strict error handling", 15, strict_mode(text), "Start the script with: set -euo pipefail"),
        check("host", "Host discovery commands", 6, has(lines, r"\b(hostnamectl|hostname|uname|lsb_release|cat\s+/etc/os-release)\b"), "Show the host: hostnamectl, uname -a or /etc/os-release."),
        check("filesystem", "Filesystem navigation commands", 6, has(lines, r"\b(ls|pwd|find|tree|cd)\b"), "Show filesystem navigation: pwd, ls -la, find."),
        check("useradd", "Creates a user", 6, user_created, "Create the operator user with useradd (or adduser)."),
        check("groups", "Verifies group membership", 6, membership, "Verify the user's groups: id USER or groups USER."),
        check("perms", "Verifies permissions", 6, has(lines, r"\b(stat|chmod|chown|ls\s+-[a-zA-Z]*l)\b"), "Check permissions with stat or ls -l."),
        check("nonroot", "A non-root user is created and its membership verified", 15, user_created and membership and not has(lines, r"useradd[^\n]*-o\s[^\n]*-u\s*0|useradd[^\n]*-u\s*0\b"), "Create a normal (non-root) user, then verify it with id USER."),
        check("safe", "No destructive commands", 15, not destructive, "Remove: " + ", ".join(destructive)),
        check("shellcheck", "Passes shellcheck", 10, sc_ok, sc_hint),
        check("readme", "README explains the transcript", 5, readme.is_file() and len(readme.read_text(errors="ignore").strip()) >= 200, "Add a README.md (a few sentences or more) explaining what the script shows."),
    ]


def grade_1b(folder: Path, root: Path, runner: Runner) -> list[dict]:
    script, runbook = folder / "recover.sh", folder / "runbook.md"
    if not script.is_file():
        return [missing("script", "recover.sh exists", 100, "recover.sh")]
    text = script.read_text(errors="ignore")
    lines = code_lines(text)
    status = r"systemctl\s+(--no-pager\s+)?(status|is-active|is-failed)\b"
    remediate = r"systemctl\s+(restart|start|reload)\b"
    first_status, first_fix = first_index(lines, status), first_index(lines, remediate)
    after_fix = lines[first_fix + 1:] if first_fix is not None else []
    sc_ok, sc_hint = shellcheck_ok(script)
    book = runbook.read_text(errors="ignore").lower() if runbook.is_file() else ""
    return [
        check("script", "recover.sh exists", 10, True),
        check("strict", "Uses strict error handling", 10, strict_mode(text), "Start the script with: set -euo pipefail"),
        check("status-first", "Service status is checked before remediation", 20, first_status is not None and (first_fix is None or first_status < first_fix), "Check systemctl status (or is-active) before you restart anything."),
        check("journal", "Relevant journal output is captured", 15, has(lines, r"\bjournalctl\b"), "Capture logs with journalctl -u SERVICE --since ..."),
        check("verify", "Recovery is verified after the change", 20, first_fix is not None and has(after_fix, status + r"|\bcurl\b|\bss\s+-"), "After the restart, verify it worked: systemctl is-active SERVICE or curl the endpoint."),
        check("runbook", "Runbook records rollback and escalation steps", 15, "rollback" in book and "escalat" in book, "Add runbook.md with Rollback and Escalation sections."),
        check("shellcheck", "Passes shellcheck", 10, sc_ok, sc_hint),
    ]


def grade_1c(folder: Path, root: Path, runner: Runner) -> list[dict]:
    script = folder / "net_check.sh"
    if not script.is_file():
        return [missing("script", "net_check.sh exists", 100, "net_check.sh")]
    text = script.read_text(errors="ignore")
    lines = code_lines(text)
    configurable = has(lines, r"\$\{?1\b|\$\{?[A-Z_]*(HOST|TARGET|PORT)[A-Z_]*\b|getopts")
    dns_code, dns_out = runner.run(folder, "net_check.sh", ["no-such-host.invalid", "443"])
    tcp_code, tcp_out = runner.run(folder, "net_check.sh", ["127.0.0.1", "9"])
    dns_ok = dns_code not in (0, 124) and re.search(r"\bdns\b", dns_out, re.I) and not re.search(r"\btcp\b[^\n]*fail", dns_out, re.I)
    tcp_ok = tcp_code not in (0, 124) and re.search(r"\btcp\b", tcp_out, re.I) and not re.search(r"\bdns\b[^\n]*fail", tcp_out, re.I)
    secrets = scan_secrets(root)
    sc_ok, sc_hint = shellcheck_ok(script)
    return [
        check("script", "net_check.sh exists", 10, True),
        check("configurable", "Targets are configurable rather than hard-coded", 15, configurable, "Read the host and port from arguments ($1, $2) or variables like TARGET_HOST."),
        check("dns", "DNS failures are reported separately", 20, dns_ok, "For a name that doesn't resolve (no-such-host.invalid), print a line mentioning DNS and exit non-zero." + (" The script timed out." if dns_code == 124 else "")),
        check("tcp", "TCP failures are reported separately", 20, tcp_ok, "For a closed port (127.0.0.1 port 9), print a line mentioning TCP and exit non-zero." + (" The script timed out." if tcp_code == 124 else "")),
        check("exit", "Non-zero exit status on failed checks", 15, dns_code not in (0, 124) and tcp_code not in (0, 124), f"Failed checks must exit non-zero (got {dns_code} for DNS, {tcp_code} for TCP)."),
        check("secrets", "No credentials or private keys committed", 10, not secrets, "; ".join(secrets[:3])),
        check("shellcheck", "Passes shellcheck", 10, sc_ok, sc_hint),
    ]


def grade_project01(folder: Path, root: Path, runner: Runner) -> list[dict]:
    readme = folder / "README.md"
    text = readme.read_text(errors="ignore").lower() if readme.is_file() else ""
    scripts = sorted((folder / "scripts").glob("*.sh")) if (folder / "scripts").is_dir() else []
    sc_results = [(s.name, *shellcheck_ok(s)) for s in scripts]
    bad_sc = [f"{name}: {hint}" for name, ok, hint in sc_results if not ok]
    contents = {s.name: s.read_text(errors="ignore") for s in scripts}
    health = [n for n, t in contents.items() if re.search(r"exit\s+[1-9]", t) and re.search(r"exit codes?", t, re.I)]
    runbooks = " ".join(p.read_text(errors="ignore").lower() for p in (folder / "runbooks").glob("*.md")) if (folder / "runbooks").is_dir() else ""
    evidence = [p for p in (folder / "evidence").rglob("*") if p.is_file() and p.stat().st_size > 0] if (folder / "evidence").is_dir() else []
    secrets = scan_secrets(root)
    return [
        check("readme", "README with architecture and assumptions", 15, "architecture" in text and "assumption" in text, "Add README.md with Architecture and Assumptions sections."),
        check("scripts", "scripts/ with tested diagnostics that pass shellcheck", 15, bool(scripts) and not bad_sc, "Add .sh scripts to scripts/." if not scripts else "Fix: " + "; ".join(bad_sc[:2])),
        check("strict", "Scripts use strict error handling", 10, bool(scripts) and all(strict_mode(t) for t in contents.values()), "Every script in scripts/ should start with set -euo pipefail."),
        check("health", "Health-check script with clear exit codes", 15, bool(health), "Add a health-check script that documents its exit codes in a comment (\"# Exit codes: ...\") and exits non-zero on failure."),
        check("recovery", "Runbook: recovery procedure", 5, "recover" in runbooks, "Add a recovery procedure to runbooks/."),
        check("verification", "Runbook: verification steps", 5, "verif" in runbooks, "Add verification steps to runbooks/."),
        check("rollback", "Runbook: rollback steps", 5, "rollback" in runbooks, "Add rollback steps to runbooks/."),
        check("escalation", "Runbook: escalation path", 5, "escalat" in runbooks, "Add an escalation path to runbooks/."),
        check("evidence", "Sanitized evidence in evidence/", 10, bool(evidence), "Add sanitized command output to evidence/."),
        check("secrets", "No credentials or private keys committed", 15, not secrets, "; ".join(secrets[:3])),
    ]


def started(folder: Path) -> bool:
    """False while the folder still holds only the template's placeholder README."""
    files = [p for p in folder.rglob("*") if p.is_file()]
    return any(p.name != "README.md" or "academy-placeholder" not in p.read_text(errors="ignore") for p in files)


GRADERS = {"1-A": grade_1a, "1-B": grade_1b, "1-C": grade_1c, "project-01": grade_project01}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", required=True)
    parser.add_argument("--out", required=True)
    parser.add_argument("--runner", choices=["docker", "local"], default="docker")
    args = parser.parse_args()
    root = Path(args.repo)
    runner = Runner(args.runner)
    results = []
    for assignment_id, rel in ASSIGNMENTS.items():
        folder = root / rel
        if not folder.is_dir() or not started(folder):
            continue
        checks = GRADERS[assignment_id](folder, root, runner)
        earned, total = sum(c["points"] for c in checks if c["passed"]), sum(c["points"] for c in checks)
        results.append({"assignment_id": assignment_id, "checks": checks})
        print(f"{assignment_id}: {earned}/{total}")
        for c in checks:
            print(f"  [{'pass' if c['passed'] else 'FAIL'}] {c['name']} ({c['points']})" + (f" — {c['hint']}" if c["hint"] else ""))
    if not results:
        print("No assignment folders found yet. Nothing to grade.")
    Path(args.out).write_text(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
