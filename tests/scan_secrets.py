"""Scan the release tree, excluding only generated root Git metadata.

Run with the hash-locked detect-secrets CLI available on PATH. The synthetic
scope probe verifies the actual command before scanning the real checkout.
"""
import json
from pathlib import Path
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[1]
exclude = r"^\.git(/|$)"


def scan(directory, scoped=True):
    command = ["detect-secrets", "scan", "--all-files", "--no-verify"]
    if scoped:
        command += ["--exclude-files", exclude]
    result = subprocess.run(command, cwd=directory, check=True,
                            capture_output=True, text=True, timeout=60)
    return json.loads(result.stdout)


def check_scope():
    with tempfile.TemporaryDirectory(prefix="pda-scan-scope-") as temp:
        probe = Path(temp)
        (probe / ".git").mkdir()
        # A synthetic marker only: there is no key material.
        marker = "-----BEGIN " + "PRIVATE KEY-----\n"
        paths = [".git/FETCH_HEAD", ".gitignore", ".git-probe.txt", "fixture.txt"]
        for name in paths:
            (probe / name).write_text(marker, encoding="utf8")
        raw = set(scan(probe, scoped=False)["results"])
        filtered = set(scan(probe)["results"])
        if raw != set(paths) or filtered != set(paths[1:]):
            raise SystemExit("Secret scanner scope regression")
    print("PASS: Git metadata excluded; three source probes still detected")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: scan_secrets.py /path/outside/project/report.json")
    output = Path(sys.argv[1]).resolve()
    if output.is_relative_to(root):
        raise SystemExit("Keep scan reports outside the release tree")
    check_scope()
    report = scan(root)
    output.write_text(json.dumps(report), encoding="utf8")
