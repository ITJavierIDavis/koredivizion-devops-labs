# Module 01 automatic grading

Every time you push to `main`, the **Grade my work** workflow (Actions tab) grades the assignments it finds and sends your score to your DevOps Academy account. You'll see it on your Module 1 page under **Projects & grades**, with every check that passed or failed and a hint for each failure.

Before your first push, save this repository's address in the **Lab** tab on your Module 1 page. The Academy only accepts grades for the repository linked to your account.

| Assignment | Put your work here | Files the grader looks for |
|---|---|---|
| 1-A Linux operator baseline | `assignments/1-A/` | `baseline.sh`, `README.md` |
| 1-B Service recovery runbook | `assignments/1-B/` | `recover.sh`, `runbook.md` |
| 1-C Network diagnosis | `assignments/1-C/` | `net_check.sh` (takes host and port as arguments) |
| Project 01 Linux server operations | `project-01/` | `README.md`, `scripts/`, `runbooks/`, `evidence/` |

Rules:

- Grade as often as you like: push again and the newest result shows on your page.
- Don't edit `.github/workflows/grade.yml`. The grading steps run from the Academy's template, and results from any other workflow are rejected.
- Your scripts run in a locked-down container during grading, so they can't change anything outside it. 1-C is run against `no-such-host.invalid` (expect a DNS failure) and `127.0.0.1` port `9` (expect a TCP failure).
- Never commit passwords, keys or tokens. The grader scans the whole repository and fails the secrets check if it finds any.
- The automatic score covers what a script can check. Your instructor may still review your work.
