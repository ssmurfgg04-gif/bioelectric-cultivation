#!/usr/bin/env python3
"""Dispatch a workstream batch to the Experiment Batch runner fleet.

Usage: python3 scripts/dispatch_batch.py <batch_id> <workstream> <matrix.json>
  matrix.json: {"include":[{"module":"exp135_walk_chain","args":"--gamma 1","job_id":"B-g1"}, ...]}
Module must exist on origin/main. Artifacts land as "<batch_id>-<job_id>".
Token comes from $GITHUB_TOKEN or `gh auth token` (never scraped from
the remote URL, never printed).
"""
import json
import os
import subprocess
import sys
import urllib.request

URL = "https://api.github.com/repos/ssmurfgg04-gif/bioelectric-cultivation/actions/workflows/experiments.yml/dispatches"


def token():
    tok = os.environ.get("GITHUB_TOKEN")
    if tok:
        return tok
    try:
        out = subprocess.run(
            ["gh", "auth", "token"],
            capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.SubprocessError):
        out = None
    if out is not None and out.returncode == 0 and out.stdout.strip():
        return out.stdout.strip()
    sys.exit("no token: set GITHUB_TOKEN or run `gh auth login`")


def main():
    batch_id, workstream, matrix_path = sys.argv[1], sys.argv[2], sys.argv[3]
    with open(matrix_path) as fh:
        matrix = json.load(fh)
    body = json.dumps({"ref": "main", "inputs": {
        "batch_id": batch_id, "workstream": workstream,
        "job_matrix": json.dumps(matrix)}}).encode()
    req = urllib.request.Request(URL, data=body, method="POST", headers={
        "Authorization": f"token {token()}",
        "Accept": "application/vnd.github+json",
        "Content-Type": "application/json"})
    r = urllib.request.urlopen(req)
    print("DISPATCHED", r.status, batch_id, workstream, len(matrix["include"]), "jobs")


if __name__ == "__main__":
    main()
