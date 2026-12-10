#!/usr/bin/env python3
"""Send grader results to the DevOps Academy. Runs in the reusable workflow after grade.py.

Usage: report.py results.json   (needs ACADEMY_API, OIDC_TOKEN, GITHUB_SHA, GITHUB_SERVER_URL, GITHUB_REPOSITORY, GITHUB_RUN_ID)
"""
import json
import os
import sys
import urllib.error
import urllib.request

api = os.environ["ACADEMY_API"].rstrip("/")
token = os.environ["OIDC_TOKEN"]
run_url = f"{os.environ['GITHUB_SERVER_URL']}/{os.environ['GITHUB_REPOSITORY']}/actions/runs/{os.environ['GITHUB_RUN_ID']}"
failed = False
for result in json.load(open(sys.argv[1])):
    body = json.dumps({**result, "commit_sha": os.environ["GITHUB_SHA"], "run_url": run_url}).encode()
    request = urllib.request.Request(f"{api}/api/v1/grading/report", data=body, method="POST",
                                     headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            saved = json.load(response)
            print(f"{saved['assignment_id']}: saved to your Academy account ({saved['score']}/{saved['max_score']})")
    except urllib.error.HTTPError as error:
        detail = error.read().decode(errors="ignore")[:300]
        print(f"::warning::{result['assignment_id']}: the Academy didn't save this result ({error.code}): {detail}")
        failed = True
if failed:
    print("::notice::Make sure this repository's address is saved in the Lab tab on your Academy module page.")
