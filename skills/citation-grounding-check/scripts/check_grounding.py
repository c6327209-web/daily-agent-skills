#!/usr/bin/env python3
"""Scan a markdown draft for ungrounded claims. Stdlib only, offline."""
import re, sys

NUM = re.compile(r"\d+(?:\.\d+)?\s*(?:%|元|美元|USD|CNY|¥|\$|万|亿|倍|名|位|天|小时|分钟)")
URL = re.compile(r"https?://[^\s)）\]\"']+")
PLACEHOLDER = re.compile(r"example\.com|your[-_]?site|xxx+|TODO|待补链接", re.I)
SOURCE_HINT = re.compile(r"来源|原文|未核实|自报|截至|官网|报告|https?://|\.md|\.txt|文件")

def main():
    text = open(sys.argv[1], encoding="utf-8").read()
    hits = []
    for i, line in enumerate(text.splitlines(), 1):
        if PLACEHOLDER.search(line) and URL.search(line):
            hits.append(f"line {i}: placeholder/suspect link: {line.strip()[:80]}")
        if NUM.search(line) and not SOURCE_HINT.search(line):
            hits.append(f"line {i}: number without source hint: {line.strip()[:80]}")
        if re.search(r"据报道|业内人士|相关数据显示", line) and not URL.search(line):
            hits.append(f"line {i}: vague attribution without link: {line.strip()[:80]}")
    print(f"hits={len(hits)}")
    for h in hits:
        print("HIT:", h)
    sys.exit(1 if hits else 0)

if __name__ == "__main__":
    main()
