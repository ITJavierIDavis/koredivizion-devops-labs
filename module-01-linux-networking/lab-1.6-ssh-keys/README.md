# Lab 1.6: SSH keys

**Runs on: AWS VM** ([create one](../aws-lab-vm/README.md)) plus your codespace as the client · Lesson 1.6, SSH and secure administration

Practice task: configure key-based access to the lab VM for a new account, verify that **the intended account** can connect (and others can't), then revoke the access and prove it's gone.

**Time:** about 45 minutes. **You'll commit:** `evidence.md` and `revocation-procedure.md`.

Two terminals help: one in your **codespace** (the client) and one SSH session to the VM as `ubuntu` (the admin). Keep the admin session open the whole time, so you can always fix mistakes.

## Step 1: Check the SSH server (VM, as ubuntu)

```bash
systemctl status ssh --no-pager | head -n 3
sudo ss -lntp | grep ':22 '
ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub
```

✅ **Check:** sshd is listening on port 22. Write down the host key fingerprint (`SHA256:...`); you'll compare it in step 4.

## Step 2: Create the operator account (VM)

```bash
sudo adduser --disabled-password --comment "" laboperator
id laboperator
```

The account has no password, so the only way in will be the key you install.

## Step 3: Create a dedicated key and install it by hand

In your **codespace**, create a key just for this account and copy the **public** half to the VM:

```bash
ssh-keygen -t ed25519 -f ~/.ssh/laboperator_lab -C "laboperator-lab"
scp -i ~/.ssh/academy_lab ~/.ssh/laboperator_lab.pub ubuntu@<vm-ip>:/tmp/
```

On the **VM**, install it with the permissions SSH insists on. This is what `ssh-copy-id` does for you:

```bash
sudo install -d -m 700 -o laboperator -g laboperator /home/laboperator/.ssh
sudo install -m 600 -o laboperator -g laboperator /tmp/laboperator_lab.pub /home/laboperator/.ssh/authorized_keys
rm /tmp/laboperator_lab.pub
sudo stat -c '%A %U %G %n' /home/laboperator/.ssh /home/laboperator/.ssh/authorized_keys
```

✅ **Check:** `drwx------ laboperator laboperator` for the folder and `-rw------- laboperator laboperator` for the file.

## ⏸ Pause and try it

Which file holds the private key, and where is it? Which file did you copy to the server? Why is that safe?

## Step 4: Connect as laboperator and verify the host (codespace)

```bash
ssh -i ~/.ssh/laboperator_lab -o IdentitiesOnly=yes laboperator@<vm-ip> 'whoami; hostname'
ssh-keygen -l -F <vm-ip>
```

✅ **Check:** the remote command prints `laboperator` and `lab-vm`, and the fingerprint `ssh-keygen -l -F` shows matches the one you wrote down in step 1. `IdentitiesOnly=yes` makes SSH offer only the key you named.

## Step 5: Save a Host block (codespace)

```bash
cat >> ~/.ssh/config <<'EOF'
Host lab-operator
    HostName <vm-ip>
    User laboperator
    IdentityFile ~/.ssh/laboperator_lab
    IdentitiesOnly yes
EOF
ssh lab-operator 'id'
```

Replace `<vm-ip>` with the real address in the file (`nano ~/.ssh/config`).

## Step 6: Prove the boundary (codespace)

The laboperator key must **not** open the admin account:

```bash
ssh -i ~/.ssh/laboperator_lab -o IdentitiesOnly=yes -o BatchMode=yes ubuntu@<vm-ip> true
echo "exit code: $?"
```

✅ **Check:** `Permission denied (publickey)` and exit code `255`. Keys are per account: installing a key for laboperator gives access to laboperator only.

## Step 7: Audit the logins (VM)

```bash
sudo grep "Accepted publickey for laboperator" /var/log/auth.log | tail -n 2
sudo ssh-keygen -lf /home/laboperator/.ssh/authorized_keys
sudo journalctl -u ssh -n 5 --no-pager
```

✅ **Check:** the `Accepted publickey` line ends with the same `SHA256:...` fingerprint as the key in `authorized_keys`. That's how you tie a login to a specific key. The journal also shows the refused attempt from step 6 (`Connection closed by authenticating user ubuntu ... [preauth]`).

## Step 8: Revoke and prove it (VM, then codespace)

On the **VM**, delete the key's line (it's the one with the comment `laboperator-lab`):

```bash
sudo sed -i '/laboperator-lab/d' /home/laboperator/.ssh/authorized_keys
sudo wc -l /home/laboperator/.ssh/authorized_keys
```

In the **codespace**:

```bash
ssh -o BatchMode=yes lab-operator true; echo "exit code: $?"
```

✅ **Check:** `Permission denied (publickey)` and exit code `255`. Access is gone.

When a person leaves, you'd disable the whole account instead. On the VM, `sudo usermod -L -e 1 laboperator` locks the password and expires the account, which also blocks key logins. Check with `sudo chage -l laboperator | grep "Account expires"`.

## ⏸ Pause and try it

Run `sudo sshd -T | grep -E '^(permitrootlogin|passwordauthentication)'` on the VM. Record both values. What does each one mean for an attacker who only knows a password?

## Step 9: Clean up

VM: `sudo deluser --remove-home laboperator`
Codespace: `rm ~/.ssh/laboperator_lab ~/.ssh/laboperator_lab.pub` and delete the `lab-operator` block from `~/.ssh/config`.

## Evidence

Copy `revocation-template.md` to `revocation-procedure.md` and write the procedure you'd follow for a real leaver. Then:

```bash
cd module-01-linux-networking/lab-1.6-ssh-keys
cp evidence-template.md evidence.md   # then fill it in
git add evidence.md revocation-procedure.md
git commit -m "Module 01: lab 1.6 SSH keys"
git push
```

Never paste a private key into evidence, a ticket, chat or a repository.

## Done when

- [ ] laboperator connected with its own key and the host fingerprint matched.
- [ ] The same key was refused for `ubuntu`.
- [ ] After revocation, the key was refused for laboperator too.
- [ ] `revocation-procedure.md` covers one key and a whole account.
