# Teardown checklist: AWS lab VM

Do this when you finish the AWS VM labs. Run the commands in **AWS CloudShell**, in the **same region** you created the VM in.

## 1. Save what you need

- [ ] Copy any evidence you still need from the VM into your codespace (for example `scp -i ~/.ssh/academy_lab ubuntu@<vm-ip>:~/evidence/* ./`).
- [ ] Commit and push your evidence in the codespace.

## 2. Delete the stack

```bash
aws cloudformation delete-stack --stack-name academy-lab-vm
aws cloudformation wait stack-delete-complete --stack-name academy-lab-vm && echo "stack deleted"
```

- [ ] `stack deleted` was printed. This removes the instance, its disk and the security group together.

## 3. Verify nothing is left

```bash
# No lab instances (should print an empty list: [])
aws ec2 describe-instances \
  --filters Name=tag:Project,Values=koredivizion-academy-lab \
            Name=instance-state-name,Values=pending,running,stopping,stopped \
  --query "Reservations[].Instances[].InstanceId"

# No unattached disks (should print [])
aws ec2 describe-volumes --filters Name=status,Values=available --query "Volumes[].VolumeId"

# No snapshots you made yourself (should print [])
aws ec2 describe-snapshots --owner-ids self --query "Snapshots[].SnapshotId"

# No Elastic IPs (should print [])
aws ec2 describe-addresses --query "Addresses[].PublicIp"
```

- [ ] No instances
- [ ] No unattached volumes (delete leftovers with `aws ec2 delete-volume --volume-id <id>`)
- [ ] No snapshots you created (delete with `aws ec2 delete-snapshot --snapshot-id <id>`)
- [ ] No Elastic IPs (release with `aws ec2 release-address --allocation-id <id>`)

## 4. Optional clean-up

- [ ] Delete the key pair: `aws ec2 delete-key-pair --key-name academy-lab`
- [ ] Remove the old host entry on your codespace: `ssh-keygen -R <vm-ip>`

## 5. Check billing

- [ ] The next day, open **Billing and Cost Management → Bills** (or **Cost Explorer**) and confirm EC2 charges have stopped.
- [ ] Keep your budget alert. It costs nothing and protects you in later modules.

## Record it

Add this to the evidence of the last lab you did on the VM:

```text
Teardown date (UTC):
Region:
Stack deleted: yes / no
Leftover instances / volumes / snapshots / Elastic IPs: none / <list>
Billing checked on:
```
