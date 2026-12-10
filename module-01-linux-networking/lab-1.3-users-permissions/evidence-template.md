# Lab 1.3 evidence: users and permissions

- **Date (UTC):**
- **Where:** Codespaces / lab VM

## Accounts and groups

Paste `id laboperator` and `id labguest`:

```text

```

## Folder and file modes

Paste `stat -c '%A %a %U %G %n' /srv/app-config /srv/app-config/app.yml`:

```text

```

Explain `750` and `640` digit by digit:

## Boundary test

Paste `boundary-test.txt` here, or confirm it's committed next to this file.

Did every result match your prediction? If not, what did `namei -l` show?

## umask

Value: ____ . How it produces the modes of a new file and a new folder:

## Cleanup

Output of the final `getent` check and its exit code:

## Reflection

Why test access as the real user instead of trusting the permission string?
