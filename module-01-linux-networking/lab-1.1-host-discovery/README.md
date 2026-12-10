# Lab 1.1: Host discovery

**Runs on: Codespaces** · Lesson 1.1, The Linux operating environment · Mini assignment 1-A (part)

You'll identify the machine you're on the way an operator does, learn to read exit codes and to split normal output from errors, save sanitized evidence, and finish with a small inventory script.

**Time:** about 40 minutes. **You'll commit:** `evidence.md`, `host_inventory.sh`, `inventory.txt`.

Work in this folder:

```bash
cd module-01-linux-networking/lab-1.1-host-discovery
```

## Step 1: Who and where am I?

Run each command and note what it tells you:

```bash
whoami
id
hostname
pwd
uname -r
grep PRETTY_NAME /etc/os-release
uptime
nproc
free -h
df -h /
```

✅ **Check:** you can say which user you are, which groups you're in, the OS version, the kernel version, how many CPUs and how much memory the machine has, and how full the root disk is.

> In a codespace, `hostname` is a long random name and your user is `vscode`. On a real server you'd see its real host name. Always check before running anything important.

## Step 2: Exit codes

Every command returns an exit code. Zero means success; anything else means something went wrong.

```bash
ls /etc/hostname; echo "exit code: $?"
ls /does/not/exist; echo "exit code: $?"
grep -q root /etc/passwd; echo "exit code: $?"
grep -q nobody-here /etc/passwd; echo "exit code: $?"
```

✅ **Check:** the first and third print `0`, the others don't. `$?` only holds the code of the **last** command, so read it immediately.

## Step 3: Normal output vs errors

Standard output (stdout, stream 1) carries results. Standard error (stderr, stream 2) carries problems. You can send each to a different place:

```bash
ls /etc/hostname /does/not/exist > out.txt 2> err.txt
cat out.txt
cat err.txt
ls /etc/hostname /does/not/exist > both.txt 2>&1
cat both.txt
ls /does/not/exist 2> /dev/null; echo "exit code: $?"
```

✅ **Check:** `out.txt` has only the good line, `err.txt` only the error, `both.txt` both. Hiding an error with `2> /dev/null` doesn't change the exit code.

Clean up: `rm out.txt err.txt both.txt`

## ⏸ Pause and try it

Without looking above: run a command that fails, save only its error to `myerr.txt`, then print the exit code. Delete the file afterwards.

## Step 4: Save sanitized evidence

Evidence is what you can show someone else. It must never contain secrets or IDs that identify a real system. Build it with `tee`, which shows output on screen **and** writes it to a file:

```bash
{ echo "## Host discovery $(date -u +%FT%TZ)"; } | tee raw-evidence.txt
whoami | tee -a raw-evidence.txt
id | tee -a raw-evidence.txt
grep PRETTY_NAME /etc/os-release | tee -a raw-evidence.txt
uname -r | tee -a raw-evidence.txt
hostnamectl 2>/dev/null | tee -a raw-evidence.txt
```

`hostnamectl` may print nothing in a codespace (it needs systemd). On a real VM it prints a **Machine ID** and **Boot ID**, which identify that exact system. Remove them before sharing:

```bash
sed -i '/Machine ID/d; /Boot ID/d' raw-evidence.txt
grep -c -E 'Machine ID|Boot ID' raw-evidence.txt
```

✅ **Check:** the `grep -c` prints `0`. Copy the useful lines into `evidence.md` (template below), then `rm raw-evidence.txt`.

## Step 5: Write `host_inventory.sh`

A starter script is in this folder. Read it first, then run it:

```bash
cat host_inventory.sh
./host_inventory.sh
```

If you get `Permission denied`, the file isn't executable yet. Fix it and run it again, saving the output:

```bash
chmod +x host_inventory.sh
./host_inventory.sh | tee inventory.txt
echo "exit code: $?"
```

✅ **Check:** the report prints every section and the exit code is `0`.

**Extend it** (required for 1-A): add one more section of your choice, for example the number of logged-in users (`who | wc -l`) or the top three processes by memory (`ps aux --sort=-%mem | head -n 4`). Run `shellcheck host_inventory.sh` and fix any warnings.

## ⏸ Pause and try it

Run `bash -x ./host_inventory.sh`. What does `-x` show you, and when would that help?

## Evidence

Copy `evidence-template.md` to `evidence.md`, fill it in, then commit:

```bash
cp evidence-template.md evidence.md
git add evidence.md host_inventory.sh inventory.txt
git commit -m "Module 01: lab 1.1 host discovery"
git push
```

## Done when

- [ ] You can explain what each Step 1 command tells an operator.
- [ ] `evidence.md` is filled in and contains no IDs, keys or passwords.
- [ ] `host_inventory.sh` has your extra section, passes `shellcheck`, and exits `0`.
