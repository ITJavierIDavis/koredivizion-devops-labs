# Lab 1.5: Disk alert

**Runs on: AWS VM** ([create one](../aws-lab-vm/README.md)) · Lesson 1.5, Logs, storage and scheduled work

Practice task: find the source of a **simulated** disk-space alert and document a safe remediation. You'll build a small test disk so the real root disk is never at risk, fill it the way a runaway log would, investigate, fix only what you know, and schedule a disk report with cron.

**Time:** about 60 minutes. **You'll commit:** `evidence.md` and `remediation-note.md`.

> Why not Codespaces? This lab mounts a loop filesystem and reads the system journal, which codespace containers don't allow.

## Get the files onto the VM

From your codespace:

```bash
scp -i ~/.ssh/academy_lab -r module-01-linux-networking/lab-1.5-disk-alert ubuntu@<vm-ip>:~/lab-1.5
ssh -i ~/.ssh/academy_lab ubuntu@<vm-ip>
cd ~/lab-1.5 && mkdir -p ~/bin ~/logs && cp fake-app.sh disk-report.sh ~/bin/ && chmod +x ~/bin/*.sh
```

All steps below run **on the VM**.

## Step 1: Build a safe 200 MB test disk

```bash
fallocate -l 200M ~/disk.img
mkfs.ext4 -q ~/disk.img
sudo mkdir -p /mnt/labdisk
sudo mount -o loop ~/disk.img /mnt/labdisk
sudo chown "$USER": /mnt/labdisk
mkdir -p /mnt/labdisk/logs
df -h /mnt/labdisk
```

✅ **Check:** `df` shows a small filesystem (about 175M) on a `/dev/loop` device, mounted on `/mnt/labdisk`.

## Step 2: Cause the incident

`fake-app.sh` is a "buggy app" that writes the same log line until the disk is full. Read it, then run it:

```bash
cat ~/bin/fake-app.sh
~/bin/fake-app.sh
echo 'one more line' >> /mnt/labdisk/logs/app.log
```

✅ **Check:** you see `No space left on device`.

## Step 3: Investigate. Evidence first

```bash
{ date -u; hostname; } | tee alert.txt
df -h /mnt/labdisk | tee -a alert.txt
df -i /mnt/labdisk | tee -a alert.txt
```

Is it **bytes** or **inodes** that ran out? Then narrow it down:

```bash
sudo du -xhd1 /mnt/labdisk | sort -h
ls -lhS /mnt/labdisk/logs
find /mnt/labdisk -xdev -size +50M
sort /mnt/labdisk/logs/app.log | uniq -c | sort -rn | head -n 3
```

✅ **Check:** you can name the file, its size, and what it's full of.

## ⏸ Pause and try it

Before you fix it: which process wrote the file? Is it still running (`pgrep -a yes`, `sudo lsof /mnt/labdisk/logs/app.log`)? Is anything rotating this log? Write your answers in the evidence.

## Step 4: Remediate safely

Keep a small sample as evidence, then empty only the **known** file. `truncate` keeps the file in place, which matters when a running process still has it open:

```bash
head -n 5 /mnt/labdisk/logs/app.log > sample-app-log.txt
truncate -s 0 /mnt/labdisk/logs/app.log
df -h /mnt/labdisk | tee -a alert.txt
```

✅ **Check:** usage drops back to a few percent.

## Step 5: The other way to run out: inodes

```bash
fallocate -l 16M ~/tiny.img
mkfs.ext4 -q -N 1024 ~/tiny.img
sudo mkdir -p /mnt/tinydisk
sudo mount -o loop ~/tiny.img /mnt/tinydisk
sudo install -d -o "$USER" /mnt/tinydisk/sessions
touch /mnt/tinydisk/sessions/s{1..1100} 2>&1 | tail -n 1
df -h /mnt/tinydisk | tail -n 1
df -i /mnt/tinydisk | tail -n 1
```

✅ **Check:** `df -h` shows plenty of free space, but `df -i` shows 100% used. Same error, different cause. Clean up the session files:

```bash
find /mnt/tinydisk/sessions -name 's*' -delete
df -i /mnt/tinydisk | tail -n 1
```

## Step 6: Schedule a disk report with cron

```bash
cat ~/bin/disk-report.sh
~/bin/disk-report.sh
crontab -e
```

Add this line (use your real home path, which `echo $HOME` prints), save and exit:

```text
*/5 * * * * /home/ubuntu/bin/disk-report.sh >> /home/ubuntu/logs/disk-report.log 2>&1
```

Wait five minutes, then check it ran:

```bash
crontab -l
grep CRON /var/log/syslog | tail -n 3
tail -n 4 ~/logs/disk-report.log
```

✅ **Check:** syslog shows CRON running your script and the log has a new report.

## ⏸ Pause and try it

Why does the cron line use full paths, and why `>> file 2>&1`?

## Step 7: Clean up

```bash
crontab -l | grep -v disk-report | crontab -
sudo umount /mnt/labdisk /mnt/tinydisk
rm ~/disk.img ~/tiny.img
mount | grep -E "labdisk|tinydisk" || echo "lab disks unmounted"
```

## Evidence

Copy `remediation-template.md` to `remediation-note.md` and write the incident note. Then copy files back to your **codespace** and commit:

```bash
cd module-01-linux-networking/lab-1.5-disk-alert
scp -i ~/.ssh/academy_lab ubuntu@<vm-ip>:'~/lab-1.5/{remediation-note.md,alert.txt}' .
cp evidence-template.md evidence.md   # then fill it in
git add evidence.md remediation-note.md alert.txt
git commit -m "Module 01: lab 1.5 disk alert"
git push
```

## Done when

- [ ] You proved whether bytes or inodes ran out, with `df` output.
- [ ] You fixed only the known file and showed the space came back.
- [ ] Your cron job ran and its output was logged.
- [ ] The loop disks and cron line are removed.
