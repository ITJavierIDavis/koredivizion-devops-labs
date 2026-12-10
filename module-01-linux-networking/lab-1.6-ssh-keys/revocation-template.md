# Procedure: revoke SSH access

## A. Revoke one key (the person keeps other access)

1. Identify the key: fingerprint, comment, and which account's `authorized_keys` holds it.
2. Back up the file:
3. Remove only that line:
4. Verify the key is refused (command and expected result):
5. Record: who, which key, when, verified how.

## B. Disable a whole account (a person leaves)

1. Confirm the request and the account name with the requester and manager.
2. Disable the account (password and key logins):
3. Check for other access: sudo rules, cron jobs, other servers, cloud accounts:
4. Verify a login is refused:
5. Decide when to delete the account and its files (retention):
6. Record: ticket, date, who approved, evidence.

## Rollback

How to restore access if the wrong key or account was revoked:
