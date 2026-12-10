# AWS lab VM (labs 1.4, 1.5, 1.6 and 1.8)

**Runs on: AWS VM**

Some Module 01 labs need a real Ubuntu server: systemd services, real disks and logs, an SSH server and nginx. Codespaces are containers, so they can't do these. This guide creates one small Ubuntu Server 24.04 VM on AWS that only **your** IP address can reach, and shows you how to delete it afterwards.

> **This can cost money.** An instance, its disk and its public IPv4 address are billed while they exist. Free tier offers depend on your account's age and region, so check the [AWS Free Tier page](https://aws.amazon.com/free/) for your account. Set the budget alert first, use the default small instance, and delete everything with the [teardown checklist](teardown-checklist.md) when you finish.

Use your **own** AWS account dedicated to learning. Never use a work or production account.

## What you'll create

| Resource | Why | Removed by teardown |
|---|---|---|
| A budget with email alerts | Warns you about spending | You may keep it (it's free) |
| An EC2 key pair (public key only) | Lets your SSH key log in | Yes (optional) |
| A CloudFormation stack `academy-lab-vm` | Creates and deletes the pieces below together | Yes |
| A security group | Allows SSH (22) and HTTP (80) from your IP only | Yes, with the stack |
| One `t3.micro` Ubuntu 24.04 instance, 8 GB encrypted disk | The lab VM, hostname `lab-vm` | Yes, with the stack |

## 1. Turn on MFA and a budget alert (once per account)

1. Make sure your AWS root user has MFA turned on, and that you work as an IAM Identity Center or IAM user, not as root.
2. In the AWS console, open **Billing and Cost Management → Budgets → Create budget**.
3. Choose **Use a template → Zero spend budget** (alerts you as soon as any charge appears), or **Monthly cost budget** with a small amount such as $5.
4. Enter your email address and create the budget.

A budget alert is a warning, **not a spending cap**. AWS doesn't stop resources when the alert fires. Deleting them is your job.

## 2. Create your SSH key in the codespace

Your private key stays in your codespace and never goes to AWS. Only the public key is uploaded. In your codespace terminal:

```bash
ssh-keygen -t ed25519 -f ~/.ssh/academy_lab -C "academy-lab"
cat ~/.ssh/academy_lab.pub
```

Choose a passphrase when asked. Copy the single line that `cat` prints (it starts with `ssh-ed25519`).

The key lives in `~/.ssh`, outside this repository, so it can't be committed by accident.

## 3. Find your IP address

The VM will only accept connections from the address you connect **from**. Run this where you'll run `ssh`, usually your codespace:

```bash
curl -s https://checkip.amazonaws.com
```

Write it down with `/32` added, for example `203.0.113.25/32`. A codespace's address can change when it restarts. If SSH later times out, check this first (see [Troubleshooting](#troubleshooting)).

## 4. Create the VM from AWS CloudShell

AWS CloudShell is a terminal in the AWS console that is already signed in, so you never need to put AWS access keys in your codespace.

1. In the AWS console, pick a region near you (top right), then open **CloudShell** (the `>_` icon).
2. Import your public key. Run the first line, paste your `ssh-ed25519 ...` line, press **Enter**, then **Ctrl+D**:

   ```bash
   cat > academy-lab.pub
   aws ec2 import-key-pair --key-name academy-lab --public-key-material fileb://academy-lab.pub
   ```

3. Get the template and create the stack. Replace the IP with yours:

   ```bash
   git clone https://github.com/ITJavierIDavis/koredivizion-devops-labs.git
   cd koredivizion-devops-labs/module-01-linux-networking/aws-lab-vm
   aws cloudformation deploy \
     --stack-name academy-lab-vm \
     --template-file lab-vm.yaml \
     --parameter-overrides MyIpCidr=203.0.113.25/32 KeyName=academy-lab
   ```

   It takes about two minutes and ends with `Successfully created/updated stack - academy-lab-vm`.

4. Show the connection details:

   ```bash
   aws cloudformation describe-stacks --stack-name academy-lab-vm \
     --query "Stacks[0].Outputs" --output table
   ```

## 5. Connect from your codespace

Copy the `SshCommand` value from the table into your codespace terminal, for example:

```bash
ssh -i ~/.ssh/academy_lab ubuntu@198.51.100.7
```

The first time, SSH shows the host key fingerprint and asks whether to continue. Lesson 1.6 explains how to check it. For a disposable lab VM you can compare it with the fingerprint printed in the instance's **Actions → Monitor and troubleshoot → Get system log** output in the EC2 console.

On the VM, check where you are:

```bash
whoami && hostname && grep PRETTY /etc/os-release
```

You should see `ubuntu`, `lab-vm` and `Ubuntu 24.04`. The `ubuntu` account is the VM's admin account and can use `sudo`. The videos call the admin account `dev`; use `ubuntu` wherever they say `dev` on the lab VM.

Optional: save a nickname so you can type `ssh lab`:

```bash
cat >> ~/.ssh/config <<'EOF'
Host lab
    HostName 198.51.100.7
    User ubuntu
    IdentityFile ~/.ssh/academy_lab
    IdentitiesOnly yes
EOF
```

## Stop or delete?

- **Delete** (teardown checklist) when you finish the AWS VM labs. Nothing keeps costing money.
- **Stop** (EC2 console: **Instance state → Stop**) for a break of a few hours or days. Compute charges stop, but the disk is still billed and the public IP changes when you start it again, so update your SSH command or `~/.ssh/config`. If your own IP also changed, update the stack with the new `MyIpCidr` by running the same `deploy` command.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `Connection timed out` | Your IP changed, or you used the wrong VM IP | Re-check `curl -s https://checkip.amazonaws.com`, then redeploy with the new `MyIpCidr` |
| `Permission denied (publickey)` | Wrong user or key | Use `ubuntu@` and `-i ~/.ssh/academy_lab` |
| `Connection refused` | The VM is still booting | Wait a minute and try again |
| `InvalidKeyPair.NotFound` during deploy | Key imported in a different region | Import the key in the same region as the stack |
| Stack shows `ROLLBACK_COMPLETE` | A parameter was wrong | Delete the stack, fix the parameter, deploy again |

## When you finish

Follow the [teardown checklist](teardown-checklist.md) and record the result in your evidence.
