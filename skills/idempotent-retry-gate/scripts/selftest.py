#!/usr/bin/env python3
"""Self-test for check_action_log.py. Run: python3 scripts/selftest.py"""
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
CHECKER = os.path.join(HERE, "check_action_log.py")
SAMPLE = os.path.join(HERE, "..", "examples", "anomalies.jsonl")


def run(path):
    proc = subprocess.run([sys.executable, CHECKER, path],
                          capture_output=True, text=True)
    return proc.returncode, proc.stdout


def write_tmp(rows):
    fd, path = tempfile.mkstemp(suffix=".jsonl")
    with os.fdopen(fd, "w", encoding="utf-8") as fh:
        for row in rows:
            fh.write(json.dumps(row) + "\n")
    return path


def main():
    failures = []

    code, out = run(SAMPLE)
    if code != 1 or "suspected duplicate" not in out or "no idempotency key" not in out:
        failures.append(f"sample: expected duplicate+missing-key findings, got code={code} out={out!r}")
    if "pay-2026-001" in out:
        failures.append(f"sample: verified unknown->succeeded must not be flagged, got {out!r}")

    clean = write_tmp([
        {"key": "a1", "intent": "pay", "target": "v", "amount": 1,
         "state": "succeeded", "attempts": 1, "receipt": "r1",
         "updated_at": "2026-12-26T10:00:00+08:00"},
    ])
    code, out = run(clean)
    if code != 0:
        failures.append(f"clean log: expected exit 0, got {code} {out!r}")
    os.unlink(clean)

    unsafe = write_tmp([
        {"key": "b1", "intent": "pay", "target": "v", "amount": 1,
         "state": "unknown", "attempts": 1, "updated_at": "2026-12-26T10:00:00+08:00"},
        {"key": "b1", "intent": "pay", "target": "v", "amount": 1,
         "state": "in_flight", "attempts": 2, "updated_at": "2026-12-26T10:01:00+08:00"},
    ])
    code, out = run(unsafe)
    if code != 1 or "no read-back" not in out:
        failures.append(f"unsafe retry: expected read-back finding, got {code} {out!r}")
    os.unlink(unsafe)

    if failures:
        print("FAIL")
        for failure in failures:
            print("-", failure)
        return 1
    print("OK: all self-tests passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
