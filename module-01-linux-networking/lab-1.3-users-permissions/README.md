# Lab 1.3: Users and permissions

**Runs on: Codespaces** (also works on the AWS lab VM) · Lesson 1.3, Users, groups and permissions · Mini assignment 1-A (part)

Practice task: create a non-root operator account, grant only the group access it needs, and **prove** the access boundaries with tests.

**Time:** about 45 minutes. **You'll commit:** `evidence.md` and `boundary-test.txt`.

```bash
cd module-01-linux-networking/lab-1.3-users-permissions
```

> In a codespace you are `vscode` and can use `sudo` without a password. That's convenient for practice, but it's not how real servers should be set up. Everything you create here disappears if the codespace is deleted; the cleanup step removes it anyway.

## The scenario

The team keeps application config in `/srv/app-config`.

- `laboperator` (an operator) may **read** it but not change it.
- `labguest` (anyone else) must not even list it.

## Step 1: Create the accounts and the group

```bash
sudo adduser --disabled-password --comment "" laboperator
sudo adduser --disabled-password --comment "" labguest
sudo groupadd app-readers
sudo usermod -aG app-readers laboperator
id laboperator
id labguest
```

✅ **Check:** `id laboperator` lists `app-readers`; `id labguest` doesn't.

`-aG` means **append** to these groups. Without `-a`, `usermod -G` replaces all of the user's other extra groups.

## Step 2: Create and lock down the folder

```bash
sudo mkdir -p /srv/app-config
echo "port: 8080" | sudo tee /srv/app-config/app.yml
sudo chown -R root:app-readers /srv/app-config
sudo chmod 750 /srv/app-config
sudo chmod 640 /srv/app-config/app.yml
stat -c '%A %a %U %G %n' /srv/app-config /srv/app-config/app.yml
```

✅ **Check:** the folder is `drwxr-x--- 750 root app-readers` and the file `-rw-r----- 640 root app-readers`.

Why `tee`? `sudo echo "..." > file` fails: the redirect is done by **your** shell, without sudo.

## ⏸ Pause and try it

Before running the tests, predict each result: which commands will work and which will be denied, for each user?

## Step 3: Prove the boundaries

`sudo -u USER` runs one command as another user. Run the starter test script, which tries each action and records the result:

```bash
cat verify_access.sh
bash verify_access.sh | tee boundary-test.txt
```

✅ **Check:** the report shows

| User | Read file | List folder | Change file | Create file |
|---|---|---|---|---|
| laboperator | ALLOWED | ALLOWED | DENIED | DENIED |
| labguest | DENIED | DENIED | DENIED | DENIED |

If a result differs, find out why with `namei -l /srv/app-config/app.yml`, which shows the permissions of every folder on the path.

## Step 4: Default permissions

```bash
umask
touch /tmp/umask-test && mkdir /tmp/umask-dir
ls -ld /tmp/umask-test /tmp/umask-dir
rm -r /tmp/umask-test /tmp/umask-dir
```

Explain in your evidence how the umask value produces the modes you see. New files start from 666 and folders from 777, minus the umask.

## ⏸ Pause and try it

Make `/srv/app-config/app.yml` writable by the group with `sudo chmod g+w /srv/app-config/app.yml`, rerun `verify_access.sh`, then put it back with `sudo chmod 640 /srv/app-config/app.yml`. What changed in the report, and why did "create file" stay DENIED? (Hint: creating a file needs write permission on the **folder**.)

## Step 5: Clean up

```bash
sudo rm -r /srv/app-config
sudo deluser --remove-home laboperator
sudo deluser --remove-home labguest
sudo groupdel app-readers
getent passwd laboperator labguest; getent group app-readers; echo "exit code: $?"
```

✅ **Check:** `getent` prints nothing and the exit code is `2` (not found).

## Evidence

```bash
cp evidence-template.md evidence.md   # then fill it in
git add evidence.md boundary-test.txt
git commit -m "Module 01: lab 1.3 users and permissions"
git push
```

## Done when

- [ ] Your boundary test matches the expected table.
- [ ] You can explain 750 and 640 digit by digit.
- [ ] Cleanup left no lab users, groups or folders behind.
