# Lab 1.2: Filesystem

**Runs on: Codespaces** · Lesson 1.2, Filesystem navigation and file operations · Mini assignment 1-A (part)

You'll build a tidy lab workspace with one command, check its structure with `find`, practise copying, renaming and deleting **safely**, explore the system folders an operator uses every day, and save evidence.

**Time:** about 40 minutes. **You'll commit:** `evidence.md`, `structure.txt`, `listing.txt`.

```bash
cd module-01-linux-networking/lab-1.2-filesystem
```

## Step 1: Build the workspace with brace expansion

Braces expand into several words before the command runs. Preview first with `echo`, then create:

```bash
echo workspace/{scripts,evidence,runbooks}
mkdir -p workspace/{scripts,evidence,runbooks}
ls -l workspace
```

✅ **Check:** three folders exist. `-p` creates parents and doesn't complain if a folder already exists.

## Step 2: Add starter files

```bash
touch workspace/scripts/backup.sh
echo "# Runbook: disk full" > workspace/runbooks/disk-full.md
echo "1. Check df -h" >> workspace/runbooks/disk-full.md
echo "# Workspace for Module 01" > workspace/README.md
cat workspace/runbooks/disk-full.md
```

✅ **Check:** `disk-full.md` has two lines. `>` replaced (created) the file, `>>` appended.

## Step 3: Check the structure with `find`

```bash
find workspace -type d
find workspace -type f
find workspace -maxdepth 1
find workspace | sort
```

✅ **Check:** you can explain what `-type d`, `-type f` and `-maxdepth 1` each change.

## ⏸ Pause and try it

Add a `notes` folder and a file `notes/today.md` inside `workspace` using one `mkdir` and one `echo`. Prove it with `find workspace -name '*.md'`.

## Step 4: Copy, rename and delete safely

```bash
cp workspace/runbooks/disk-full.md workspace/runbooks/disk-full.bak
mv workspace/runbooks/disk-full.bak workspace/runbooks/disk-full-v1.md
cp -r workspace workspace-backup
ls
```

Now delete the backup the safe way. Confirm **where** you are and **what** you're about to delete before you press Enter:

```bash
pwd
ls workspace-backup
rm -r workspace-backup
ls
```

✅ **Check:** only `workspace` remains. There's no recycle bin: deleted means gone. Never use `rm -rf` to "see what happens".

## Step 5: Explore the system folders

These are read-only explorations; nothing changes.

```bash
ls /etc | head
less /etc/os-release          # press q to quit
ls /var/log
find /var/log -maxdepth 1 -type f | head
ls /opt /var/lib | head
```

Fill in the "System folders" table in the evidence template: what lives in `/etc`, `/var/log`, `/home`, `/tmp`, `/usr`, `/opt` and `/var/lib`.

> In a codespace, `/var/log` has fewer logs than a real server because there's no systemd journal. That's expected. Lab 1.5 uses a real VM for logs.

## Step 6: Save evidence

```bash
find workspace | sort > structure.txt
ls -lah workspace > listing.txt
wc -l structure.txt listing.txt
```

✅ **Check:** both files have content. Open them and make sure they contain nothing private.

## ⏸ Pause and try it

Use `find` to list every `.md` file in `workspace` that was changed in the last 60 minutes (`-mmin -60`).

## Evidence

```bash
cp evidence-template.md evidence.md   # then fill it in
git add evidence.md structure.txt listing.txt workspace
git commit -m "Module 01: lab 1.2 filesystem"
git push
```

## Done when

- [ ] `workspace` has `scripts`, `evidence`, `runbooks` and your extra files.
- [ ] You deleted the backup only after checking `pwd` and `ls`.
- [ ] `evidence.md` explains each system folder in your own words.
