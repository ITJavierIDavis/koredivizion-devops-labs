# KoreDivizion DevOps Academy — Student Lab

Your free, browser-based lab for the Professional DevOps & Cloud Engineering Career Program. It runs on GitHub Codespaces, so you don't need to install anything. It works on any computer with a modern browser, including Chromebooks.

Already installed: Ubuntu 24.04, Bash, Git, GitHub CLI, Python 3.12, pytest, Ansible, Docker, Terraform, kubectl, Helm, kind, the AWS CLI, plus networking tools such as `dig`, `traceroute` and `ss`.

## Start your lab (one time, about 3 minutes)

1. Sign in to your own **personal** GitHub account. Create one free at github.com if you don't have one.
2. At the top of this page, click **Use this template → Create a new repository**. Name it something like `devops-labs`. This gives you your own copy, where your work is saved.
3. In your new repository, click **Code → Codespaces → Create codespace on main**.
4. Wait for the setup to finish, then run:

   ```bash
   bash scripts/check-lab.sh
   ```

   Every line should say `[ok]`.

Each time you come back, open your repository and click **Code → Codespaces**, then reopen your existing codespace. Don't create a new one each time.

## Keep it free

GitHub gives every personal account a free monthly allowance: 120 core hours, which is about **60 hours** on this lab's 2-core machine, plus 15 GB of storage. To stay inside it:

- **Stop the codespace when you're done.** Go to github.com/codespaces, open the **…** menu, then **Stop codespace**.
- In GitHub **Settings → Codespaces**, set **Default idle timeout** to 30 minutes and **Default retention period** to 7 days.
- Keep **one** codespace for this lab. Delete any extras you don't need.
- Don't pick a bigger machine type. 2 cores is enough for every lab.
- Use a personal account. Organization accounts don't include free Codespaces hours.

Check your usage at any time under **Settings → Billing and plans**.

## Save your work

Codespaces can be deleted after a period of inactivity. Commit and push at the end of every session:

```bash
git add .
git commit -m "Module 01: lesson 1.2 practice"
git push
```

## Automatic grading

Assignments and projects are graded automatically every time you push to `main` (see the **Actions** tab). Your score and a hint for each failed check appear on your DevOps Academy module page. Save this repository's address in the **Lab** tab on your module page first. Module 1 details: [module-01-linux-networking/GRADING.md](module-01-linux-networking/GRADING.md).

## Folders

There's one folder per module (`module-01-linux-networking` … `module-11-production-capstone`). Keep scripts, notes and evidence for each module's labs, assignments and project in its folder.

## What this lab can't do

- **systemd services (Module 1, lessons 1.4–1.5):** codespaces are containers, so `systemctl` doesn't manage services here. For those lessons, use a free Ubuntu playground at killercoda.com or a local VM (Multipass, VirtualBox or WSL).
- **Real cloud resources (Modules 3–6 and later):** use your own cloud free account, following the Module 4 lab safety plan. Set a budget alert before creating anything, and never commit access keys to this repository.

## Rules

- Never commit passwords, access keys, `.env` files, private keys or Terraform state. The included `.gitignore` blocks the common ones.
- Don't run crypto miners, scanners against systems you don't own, or anything against GitHub's terms. Codespaces accounts that break the rules get suspended.
