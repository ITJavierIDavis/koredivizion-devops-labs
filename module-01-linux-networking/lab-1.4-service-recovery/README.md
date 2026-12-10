# Lab 1.4: Service recovery

**Runs on: AWS VM** ([create one](../aws-lab-vm/README.md)) · Lesson 1.4, Packages, processes and services · Mini assignment 1-B

Practice task: install a service, inspect its unit status and journal, then recover it after a **controlled** configuration error, and turn what you did into a runbook.

**Time:** about 60 minutes. **You'll commit:** `evidence.md` and `runbook-heartbeat.md`.

> Why not Codespaces? Codespaces are containers without systemd, so `systemctl` can't manage services there.

## Get the files onto the VM

From your codespace, copy this folder to the VM (use your VM's IP, or `lab` if you set up the SSH nickname):

```bash
scp -i ~/.ssh/academy_lab -r module-01-linux-networking/lab-1.4-service-recovery ubuntu@<vm-ip>:~/lab-1.4
ssh -i ~/.ssh/academy_lab ubuntu@<vm-ip>
cd ~/lab-1.4
```

All steps below run **on the VM**.

## Part 1: A package-managed service (nginx)

```bash
sudo apt update
sudo apt install -y nginx
apt policy nginx | head -n 3
systemctl status nginx --no-pager
sudo ss -lntp | grep ':80 '
curl -I http://localhost
```

✅ **Check:** status shows `active (running)` and `enabled`, port 80 is listening, and `curl` returns `HTTP/1.1 200 OK`.

Stop it, prove it's down, start it, prove it's back:

```bash
sudo systemctl stop nginx
systemctl is-active nginx
curl -sI http://localhost || echo "curl failed: nothing listening"
sudo systemctl start nginx
curl -sI http://localhost | head -n 1
journalctl -u nginx -n 5 --no-pager
```

✅ **Check:** the journal shows the `Stopping` and `Started` lines with timestamps.

## Part 2: Your own systemd service

Read the two starter files, then install them:

```bash
cat heartbeat.sh heartbeat.service
timeout 12 bash heartbeat.sh          # runs it for 12 seconds as a test
sudo install -m 755 heartbeat.sh /usr/local/bin/heartbeat.sh
sudo useradd --system --no-create-home --shell /usr/sbin/nologin heartbeat
sudo install -m 644 heartbeat.service /etc/systemd/system/heartbeat.service
sudo systemctl daemon-reload
sudo systemctl enable --now heartbeat
systemctl status heartbeat --no-pager
journalctl -u heartbeat -f            # Ctrl+C to stop following
```

✅ **Check:** the service runs as user `heartbeat` (see `ps -o user,pid,cmd -C heartbeat.sh`) and logs `heartbeat ok` every 10 seconds.

## ⏸ Pause and try it

Find the service's main PID with `systemctl show heartbeat -p MainPID`. What do you expect to happen if that process is killed?

## Part 3: Watch systemd restart it

```bash
systemctl show heartbeat -p MainPID,NRestarts
sudo kill -9 "$(systemctl show heartbeat -p MainPID --value)"
sleep 7
systemctl show heartbeat -p MainPID,NRestarts
journalctl -u heartbeat -n 5 --no-pager
```

✅ **Check:** the MainPID changed and `NRestarts=1`. The journal shows `status=9/KILL` and `Scheduled restart job`. That's `Restart=on-failure` with `RestartSec=5` doing its job.

## Part 4: A controlled configuration error

Back up the unit, then plant a typo in the program path:

```bash
sudo cp /etc/systemd/system/heartbeat.service ~/lab-1.4/heartbeat.service.bak
sudo sed -i 's/heartbeat.sh/heartbeet.sh/' /etc/systemd/system/heartbeat.service
sudo systemctl daemon-reload
sudo systemctl restart heartbeat
sleep 2
systemctl status heartbeat --no-pager | head -n 8
```

✅ **Check:** the status shows the service failing to start with `203/EXEC` (systemd couldn't execute the program).

**Capture evidence before you fix anything.** The starter script only reads:

```bash
bash collect.sh heartbeat
ls ~/lab-1.4/evidence/
grep -i "no such file" ~/lab-1.4/evidence/*/journal.txt
```

Now follow the recovery sequence: identify the cause, make the smallest reversible change, verify:

```bash
diff ~/lab-1.4/heartbeat.service.bak /etc/systemd/system/heartbeat.service
sudo cp ~/lab-1.4/heartbeat.service.bak /etc/systemd/system/heartbeat.service
sudo systemctl daemon-reload
sudo systemctl restart heartbeat
systemctl is-active heartbeat
journalctl -u heartbeat -n 3 --no-pager
```

✅ **Check:** `active`, and new `heartbeat ok` lines appear.

## ⏸ Pause and try it

Without looking: which command proves a unit file change has been loaded, and what warning do you see if you forget it?

## Part 5: Write the runbook (1-B)

Copy `runbook-template.md` to `runbook-heartbeat.md` and fill it in from what you just did: symptoms, checks with expected output, the fix, rollback, verification and when to escalate. Copy it back to your codespace (next section) and commit it.

## Clean up the service

```bash
sudo systemctl disable --now heartbeat
sudo rm /etc/systemd/system/heartbeat.service /usr/local/bin/heartbeat.sh
sudo systemctl daemon-reload
sudo userdel heartbeat
```

Keep nginx installed if you'll do lab 1.8 on the same VM.

## Evidence

From your **codespace**, copy your files back and commit:

```bash
cd module-01-linux-networking/lab-1.4-service-recovery
scp -i ~/.ssh/academy_lab ubuntu@<vm-ip>:~/lab-1.4/runbook-heartbeat.md .
cp evidence-template.md evidence.md   # then fill it in
git add evidence.md runbook-heartbeat.md
git commit -m "Module 01: lab 1.4 service recovery"
git push
```

## Done when

- [ ] You proved nginx down and up from the client side with `curl`.
- [ ] You saw systemd restart a killed process (new MainPID, `NRestarts=1`).
- [ ] You captured evidence **before** fixing the planted error.
- [ ] `runbook-heartbeat.md` includes rollback and escalation steps.
