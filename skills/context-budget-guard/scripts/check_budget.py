#!/usr/bin/env python3
"""Check an agent step log (JSONL) against budget constraints. Stdlib only, offline."""
import argparse, hashlib, json, sys
from collections import Counter

def fingerprint(tool, args):
    norm = json.dumps(args or {}, sort_keys=True, ensure_ascii=False, separators=(",", ":")).lower()
    return hashlib.sha256(f"{tool}|{norm}".encode()).hexdigest()[:12]

def main():
    p = argparse.ArgumentParser()
    p.add_argument("log")
    p.add_argument("--max-steps", type=int, default=15)
    p.add_argument("--max-repeat", type=int, default=3)
    p.add_argument("--max-result-chars", type=int, default=4000)
    a = p.parse_args()
    rows = [json.loads(l) for l in open(a.log, encoding="utf-8") if l.strip()]
    hits = []
    if len(rows) > a.max_steps:
        hits.append(f"steps {len(rows)} > max {a.max_steps}")
    fps = [fingerprint(r.get("tool", ""), r.get("args")) for r in rows]
    for fp, n in Counter(fps).items():
        if n >= a.max_repeat:
            hits.append(f"repeated call fingerprint {fp} x{n}")
    for i in range(1, len(fps)):
        if fps[i] == fps[i-1] and i + 1 < len(fps) and fps[i+1] == fps[i]:
            hits.append(f"same call 3x in a row at step {i+1}")
            break
    for r in rows:
        if (r.get("result_chars") or 0) > a.max_result_chars:
            hits.append(f"step {r.get('step')}: result {r['result_chars']} chars > {a.max_result_chars}")
    total_tokens = sum(r.get("tokens") or 0 for r in rows)
    print(f"steps={len(rows)} total_tokens={total_tokens} hits={len(hits)}")
    for h in hits:
        print("HIT:", h)
    sys.exit(1 if hits else 0)

if __name__ == "__main__":
    main()
