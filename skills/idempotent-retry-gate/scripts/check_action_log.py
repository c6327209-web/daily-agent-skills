#!/usr/bin/env python3
"""Offline checker for an agent action ledger (JSONL).

Flags likely duplicate executions and unsafe retries. Read-only, no network.
Usage: python3 check_action_log.py <actions.jsonl> [--format text|markdown] [--max-attempts N]
Exit code: 0 = no findings, 1 = findings, 2 = usage/parse error.
"""
import argparse
import json
import sys
from collections import defaultdict

SIDE_EFFECT_INTENTS = {
    "pay", "charge", "refund", "transfer", "send_email", "send_message",
    "submit", "order", "post", "publish", "delete", "create", "update",
}
VALID_STATES = {"planned", "in_flight", "succeeded", "failed_clean", "unknown"}


def load(path):
    rows, errors = [], []
    with open(path, encoding="utf-8") as fh:
        for lineno, line in enumerate(fh, 1):
            line = line.strip()
            if not line:
                continue
            try:
                row = json.loads(line)
            except json.JSONDecodeError as exc:
                errors.append((lineno, f"invalid JSON: {exc.msg}"))
                continue
            if not isinstance(row, dict):
                errors.append((lineno, "line is not a JSON object"))
                continue
            row["_line"] = lineno
            rows.append(row)
    return rows, errors


def check(rows, max_attempts):
    findings = []  # (severity, line, message)
    by_key = defaultdict(list)
    for row in rows:
        key = row.get("key")
        intent = str(row.get("intent", "")).lower()
        state = row.get("state")
        if state not in VALID_STATES:
            findings.append(("warn", row["_line"],
                             f"unknown state {state!r} (expected one of {sorted(VALID_STATES)})"))
        if intent in SIDE_EFFECT_INTENTS and not key:
            findings.append(("error", row["_line"],
                             f"side-effectful intent {intent!r} has no idempotency key"))
        attempts = row.get("attempts")
        if isinstance(attempts, int) and attempts > max_attempts:
            findings.append(("warn", row["_line"],
                             f"attempts={attempts} exceeds cap {max_attempts} for key {key!r}"))
        if key:
            by_key[key].append(row)

    for key, group in by_key.items():
        group.sort(key=lambda r: r["_line"])
        successes = [r for r in group if r.get("state") == "succeeded"]
        # Multiple succeeded lines are fine only if attempts did not grow
        # (state re-recorded); a later success with more attempts = re-executed.
        if len(successes) > 1:
            attempt_counts = [r.get("attempts") for r in successes
                              if isinstance(r.get("attempts"), int)]
            if attempt_counts and max(attempt_counts) > min(attempt_counts):
                findings.append(("error", successes[-1]["_line"],
                                 f"key {key!r} succeeded, then was executed again "
                                 f"(attempts {min(attempt_counts)} -> {max(attempt_counts)}): suspected duplicate"))
        for prev, cur in zip(group, group[1:]):
            if prev.get("state") == "unknown" and cur.get("state") in ("in_flight", "succeeded"):
                if not cur.get("verified") and not prev.get("verified"):
                    findings.append(("error", cur["_line"],
                                     f"key {key!r} retried after 'unknown' with no read-back "
                                     f"verification recorded (verified=true)"))
            if prev.get("state") == "succeeded" and cur.get("state") == "in_flight":
                findings.append(("error", cur["_line"],
                                 f"key {key!r} executed again after 'succeeded'"))
        last = group[-1]
        if last.get("state") == "unknown":
            findings.append(("warn", last["_line"],
                             f"key {key!r} left in 'unknown': read back before any retry"))
    findings.sort(key=lambda f: f[1])
    return findings


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", help="action ledger JSONL file")
    parser.add_argument("--format", choices=("text", "markdown"), default="text")
    parser.add_argument("--max-attempts", type=int, default=3)
    args = parser.parse_args(argv)
    try:
        rows, errors = load(args.path)
    except OSError as exc:
        print(f"cannot read {args.path}: {exc}", file=sys.stderr)
        return 2
    findings = [("error", line, msg) for line, msg in errors]
    findings += check(rows, args.max_attempts)
    findings.sort(key=lambda f: f[1])
    if args.format == "markdown":
        print(f"## Action log check: {args.path}")
        print(f"- rows: {len(rows)}, findings: {len(findings)}")
        for severity, line, msg in findings:
            print(f"- [{severity}] line {line}: {msg}")
        if not findings:
            print("- no findings")
    else:
        for severity, line, msg in findings:
            print(f"{severity.upper()} line {line}: {msg}")
        print(f"{len(rows)} rows, {len(findings)} findings")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
