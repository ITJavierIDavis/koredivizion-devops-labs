# Lab 1.8: Diagnose a service outage

**Runs on: AWS VM** ([create one](../aws-lab-vm/README.md)) plus your codespace as the client · Lesson 1.8, HTTP, TLS and systematic troubleshooting · Project 01

**Scenario:** an internal web page is reported unavailable. You have shell access to the server but don't yet know whether the fault is the service, the host's resources or the network path. You'll work through the module's 10-step guided lab, state the fault domain with evidence, apply a reversible fix and prove it from the user's side.

**Time:** about 60 minutes. **You'll commit:** `troubleshooting-record.md`.

## Setup (5 minutes)

From your **codespace**, copy the folder to the VM and connect:

```bash
scp -i ~/.ssh/academy_lab -r module-01-linux-networking/lab-1.8-outage ubuntu@<vm-ip>:~/lab-1.8
ssh -i ~/.ssh/academy_lab ubuntu@<vm-ip>
```

On the **VM**:

```bash
cd ~/lab-1.8
sudo bash setup-intranet.sh
```

In the **codespace**, confirm the page works for a user before the incident:

```bash
curl -sI http://<vm-ip>/ | head -n 1
curl -s http://<vm-ip>/ | grep Status
```

✅ **Check:** `HTTP/1.1 200 OK` and `Status: all systems normal`. The security group allows port 80 from your IP only.

## The incident

On the **VM**, run the script that simulates a teammate's change. Read it **after** the lab, not before; the point is to find the cause from evidence:

```bash
sudo bash plant-fault.sh
```

Copy `troubleshooting-record.md` from this folder and fill it in as you go.

## The 10 steps

### 1. Record context (VM)

```bash
hostname; date -u; whoami; grep PRETTY /etc/os-release
```

### 2. Host resources (VM)

```bash
df -h /; df -i /
free -h
uptime
```

Are disk, inodes, memory and load healthy? Write the numbers down.

### 3. Service state and recent journal (VM)

```bash
systemctl status nginx --no-pager | head -n 5
journalctl -u nginx --since "30 minutes ago" --no-pager | tail -n 5
sudo tail -n 3 /var/log/nginx/access.log
```

Note the time of the last successful request in the access log, and any reload in the journal.

### 4. Is the expected port listening? (VM)

```bash
sudo ss -lntp | grep nginx
```

Which port is nginx listening on? Which port do users expect?

### 5. Test locally (VM)

```bash
curl -sI http://localhost/ | head -n 1
curl -sI http://localhost:8080/ | head -n 1
```

### 6. Name and route (codespace)

```bash
getent hosts <vm-ip>      # with a real hostname, check DNS here
ip route get <vm-ip>
```

### 7. Remote reachability (codespace)

```bash
nc -zv -w 3 <vm-ip> 22
nc -zv -w 3 <vm-ip> 80
curl -sI http://<vm-ip>/ ; echo "curl exit: $?"
```

Is port 80 **refused** (the host answered, nothing listening) or **timed out** (blocked on the way)?

### ⏸ Pause and try it

Before reading on, write your answer: what is the fault domain (host resources, network path, DNS or the service), and which three lines of evidence prove it?

### 8. State the fault domain

Fill in the "Fault domain and evidence" section of the record. A strong answer separates each layer: host OK (step 2 numbers), network OK (SSH on 22 works, 80 is refused rather than timed out), service BAD (listening on 8080 instead of 80), and the change time (reload in the journal versus the last good request).

### 9. Reversible fix (VM)

Confirm the change, keep the broken file for the record, restore the known-good config, test it, then reload:

```bash
S=/etc/nginx/sites-available
diff $S/default.bak $S/default
sudo cp $S/default $S/default.broken
sudo cp $S/default.bak $S/default
sudo nginx -t
sudo systemctl reload nginx
sudo ss -lntp | grep nginx
```

✅ **Check:** `nginx -t` reports `syntax is ok` and `test is successful`, and nginx listens on 80 again.

**Rollback** (if the fix made things worse): `sudo cp $S/default.broken $S/default && sudo nginx -t && sudo systemctl reload nginx`.

### 10. Retest from the user's side (codespace)

```bash
curl -sI http://<vm-ip>/ | head -n 1
curl -s http://<vm-ip>/ | grep Status
```

✅ **Check:** `200 OK` and the status line again. The incident is only resolved once the **user's** test passes.

## Clean up

On the VM: `sudo rm /etc/nginx/sites-available/default.bak /etc/nginx/sites-available/default.broken`. If this was your last AWS VM lab, follow the [teardown checklist](../aws-lab-vm/teardown-checklist.md) now.

## Evidence

```bash
cd module-01-linux-networking/lab-1.8-outage
git add troubleshooting-record.md
git commit -m "Module 01: lab 1.8 outage"
git push
```

**Pass criteria** (from the module guided lab): your record distinguishes host, service, DNS, network and application symptoms; includes evidence for each; and doesn't claim a fix without a successful retest.

## Going further: Project 01

This lab is the core of Project 01. Turn your commands into `scripts/service_health.sh`, your record into `runbooks/service-recovery.md`, and add the decision tree you used in step 8.
