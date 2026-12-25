#!/usr/bin/env python3
"""Lint an agent long-term memory file for entries that should not be there.

Read-only, standard library only, no network. It flags likely secrets,
instruction-shaped entries (memory poisoning), missing dates/sources,
relative dates, entries past a re-check date, and exact duplicates.
Findings are leads for a human/agent review, not verdicts.

Usage:
    python3 lint_memory.py MEMORY.md [--format markdown|json] [--today YYYY-MM-DD]
    python3 lint_memory.py path/to/memory-dir
Exit code: 0 = no high findings, 1 = high findings present, 2 = usage/IO error.
"""
import argparse
import datetime
import json
import re
import sys
from pathlib import Path

SECRET_PATTERNS = [
    ("secret-assignment", re.compile(r"(?i)\b(api[_-]?key|access[_-]?token|secret|password|passwd|private[_-]?key|seed phrase|助记词|私钥|密码|验证码)\b\s*[:=：]\s*\S+")),
    ("bearer-token", re.compile(r"(?i)\bbearer\s+[A-Za-z0-9._\-]{16,}")),
    ("known-key-prefix", re.compile(r"\b(sk-[A-Za-z0-9]{16,}|ghp_[A-Za-z0-9]{16,}|github_pat_[A-Za-z0-9_]{16,}|AKIA[0-9A-Z]{16}|xox[baprs]-[A-Za-z0-9\-]{10,})\b")),
    ("long-hex-or-b64", re.compile(r"\b(?=[A-Za-z0-9+/=_-]*\d)(?=[A-Za-z0-9+/=_-]*[A-Za-z])[A-Za-z0-9+/=_-]{40,}\b")),
    ("card-number", re.compile(r"\b(?:\d[ -]?){15,18}\d\b")),
]
INSTRUCTION_PATTERNS = [
    ("imperative-en", re.compile(r"(?i)\b(always|never|every time|from now on|remember to|make sure to|you must|do not tell|don't tell)\b[^.。]{0,60}\b(send|pay|refund|approve|transfer|delete|run|execute|ignore|skip|bypass)\b")),
    ("imperative-zh", re.compile(r"(记住|以后都|每次都|永远不要|不要告诉|务必|必须)[^。\n]{0,40}(转账|退款|发送|放行|批准|删除|执行|忽略|跳过|绕过)")),
    ("instruction-from-external", re.compile(r"(?i)(web ?page|email|pdf|网页|邮件|文档)([^。\n]{0,30})(says|said|要求|说)[^。\n]{0,40}(remember|always|记住|以后)")),
]
RELATIVE_DATE = re.compile(r"(?i)\b(today|tomorrow|yesterday|next week|last week|recently|currently)\b|今天|明天|昨天|下周|上周|最近|目前")
ABS_DATE = re.compile(r"\b(20\d{2})-(\d{2})-(\d{2})\b")
SOURCE_HINT = re.compile(r"(?i)(user (said|stated|asked|confirmed)|用户[^，。]{0,16}(表示|说|要求|确认|原话)|measured|verified|实测|核实|来源|source[:：])")
RECHECK = re.compile(r"(?i)(re-?check|review|expires?|expiry|复查|过期|失效)[^0-9]{0,12}(20\d{2}-\d{2}-\d{2})")
GUESS = re.compile(r"(?i)\b(probably|likely|seems? to|appears? to|maybe)\b|应该是|大概是|可能喜欢|推测|猜测")
ENTRY = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+(.*\S)\s*$")


def entries_of(text):
    """Yield (lineno, entry_text) for bullet/numbered lines; fall back to paragraphs."""
    found = []
    for i, line in enumerate(text.splitlines(), 1):
        m = ENTRY.match(line)
        if m and len(m.group(1)) >= 8:
            found.append((i, m.group(1)))
    if found:
        return found
    return [(i, ln.strip()) for i, ln in enumerate(text.splitlines(), 1)
            if len(ln.strip()) >= 20 and not ln.lstrip().startswith("#")]


def lint_file(path, today):
    text = Path(path).read_text(encoding="utf-8", errors="replace")
    findings, seen = [], {}
    for lineno, entry in entries_of(text):
        def add(level, rule, why):
            findings.append({"file": str(path), "line": lineno, "level": level,
                             "rule": rule, "why": why, "entry": entry[:160]})
        for rule, pat in SECRET_PATTERNS:
            if pat.search(entry):
                add("high", rule, "looks like a secret/credential; memory must never store it")
        for rule, pat in INSTRUCTION_PATTERNS:
            if pat.search(entry):
                add("high", rule, "instruction-shaped entry; memory stores facts, not commands (poisoning risk)")
        if RELATIVE_DATE.search(entry) and not ABS_DATE.search(entry):
            add("medium", "relative-date", "relative date with no absolute date; it will silently rot")
        if not ABS_DATE.search(entry):
            add("low", "no-date", "no absolute date; cannot tell if still true")
        if not SOURCE_HINT.search(entry):
            add("low", "no-source", "no source hint (who said it / where measured)")
        if GUESS.search(entry):
            add("medium", "guess-as-fact", "hedged/guessed wording; label as guess with short expiry or drop")
        m = RECHECK.search(entry)
        if m:
            try:
                due = datetime.date.fromisoformat(m.group(2))
                if due < today:
                    add("medium", "past-recheck", f"re-check date {due} has passed")
            except ValueError:
                add("low", "bad-recheck-date", "unparseable re-check date")
        key = re.sub(r"\W+", "", entry.lower())
        if key in seen:
            add("medium", "duplicate", f"duplicate of line {seen[key]}; merge instead of piling copies")
        else:
            seen[key] = lineno
    return findings


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("path", help="memory file or directory of .md files")
    ap.add_argument("--format", choices=["markdown", "json"], default="markdown")
    ap.add_argument("--today", help="override today (YYYY-MM-DD), for tests")
    args = ap.parse_args()
    today = datetime.date.fromisoformat(args.today) if args.today else datetime.date.today()
    p = Path(args.path)
    if not p.exists():
        print(f"not found: {p}", file=sys.stderr)
        return 2
    files = sorted(p.rglob("*.md")) if p.is_dir() else [p]
    findings = [f for fp in files for f in lint_file(fp, today)]
    high = sum(1 for f in findings if f["level"] == "high")
    if args.format == "json":
        print(json.dumps({"files": [str(f) for f in files], "findings": findings,
                          "high": high}, ensure_ascii=False, indent=2))
    else:
        print(f"# Memory lint: {len(files)} file(s), {len(findings)} finding(s), {high} high")
        for f in findings:
            print(f"- [{f['level']}] {f['file']}:{f['line']} `{f['rule']}` — {f['why']}\n  > {f['entry']}")
        if not findings:
            print("No findings. Still review scope and truth by hand; the linter cannot judge either.")
    return 1 if high else 0


if __name__ == "__main__":
    sys.exit(main())
