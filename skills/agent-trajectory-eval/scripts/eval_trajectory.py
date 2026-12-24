#!/usr/bin/env python3
"""Offline agent-trajectory analyzer / Agent 轨迹离线分析器.

Reads a JSONL or JSON-array trace, never executes anything from it, no network.
只读轨迹文件，不执行其中任何命令，不联网。Standard library only.
"""
import argparse
import json
import sys
from collections import Counter


MAX_TRACE_BYTES = 64 * 1024 * 1024  # refuse absurd traces / 拒绝异常大轨迹


def normalize_step(step):
    """Accept common field aliases / 兼容常见字段别名 (name/arguments/usage)."""
    if not isinstance(step, dict):
        return {"type": "unknown", "content": str(step)}
    s = dict(step)
    if not s.get("tool") and s.get("name"):
        s["tool"] = s["name"]
    if s.get("args") is None and s.get("arguments") is not None:
        s["args"] = s["arguments"]
    usage = s.get("usage")
    if isinstance(usage, dict):
        if s.get("tokens") is None and isinstance(usage.get("total_tokens"), (int, float)):
            s["tokens"] = usage["total_tokens"]
        if s.get("cost_usd") is None and isinstance(usage.get("cost_usd"), (int, float)):
            s["cost_usd"] = usage["cost_usd"]
    return s


def load_trace(path):
    import os
    if os.path.getsize(path) > MAX_TRACE_BYTES:
        raise ValueError("trace file too large (>64 MiB); split or sample it first")
    text = open(path, encoding="utf-8").read().strip()
    if not text:
        return []
    if text.startswith("["):
        data = json.loads(text)
        if not isinstance(data, list):
            raise ValueError("JSON trace must be an array of steps")
        return [normalize_step(x) for x in data]
    steps = []
    for i, line in enumerate(text.splitlines(), 1):
        line = line.strip()
        if not line:
            continue
        try:
            steps.append(normalize_step(json.loads(line)))
        except json.JSONDecodeError as e:
            raise ValueError(f"line {i}: invalid JSON: {e}") from e
    return steps


def is_error(step):
    if step.get("ok") is False:
        return True
    if step.get("type") == "error":
        return True
    err = step.get("error")
    if isinstance(err, str):
        return err.strip().lower() not in ("", "false", "none", "null", "0")
    return bool(err)


def analyze(steps, max_steps=None, max_cost=None, max_duration_ms=None,
            require_tools=(), forbid_tools=(), max_tokens=None, loop_fail_threshold=3):
    findings = []  # (level, category, message) level: fail|warn|info
    tool_calls = [s for s in steps if s.get("tool")]
    tool_counter = Counter(s["tool"] for s in tool_calls)
    errors = [(i, s) for i, s in enumerate(steps) if is_error(s)]  # 0-based

    # Duplicate calls: same tool + same args
    sig_counter = Counter()
    sig_steps = {}
    for i, s in enumerate(steps, 1):
        if not s.get("tool"):
            continue
        sig = (s["tool"], json.dumps(s.get("args"), sort_keys=True, ensure_ascii=False, default=str))
        sig_counter[sig] += 1
        sig_steps.setdefault(sig, []).append(i)
    duplicates = []
    for sig, n in sig_counter.items():
        if n >= 2:
            duplicates.append({"tool": sig[0], "count": n, "steps": sig_steps[sig]})
            if n >= loop_fail_threshold:
                findings.append(("fail", "loop-retry",
                                 f"tool '{sig[0]}' called {n}x with identical args at steps {sig_steps[sig]} (suspected loop / 疑似死循环)"))
            else:
                findings.append(("warn", "loop-retry",
                                 f"tool '{sig[0]}' called {n}x with identical args at steps {sig_steps[sig]}"))

    # Alternating A->B->A->B ping-pong (same tools, any args) / 交替乒乓循环
    tool_seq = [s["tool"] for s in tool_calls]
    for i in range(len(tool_seq) - 5):
        a, b = tool_seq[i], tool_seq[i + 1]
        if a != b and tool_seq[i + 2:i + 6] == [a, b, a, b]:
            findings.append(("warn", "loop-retry",
                             f"alternating tool pattern {a}->{b} repeated 3x from tool-call #{i + 1} (交替循环，核是否在原地打转；合法轮询/分页除外)"))
            break

    # Error recovery: an error followed by any later successful step
    recovered = 0
    for idx, _s in errors:
        if any(not is_error(s) and (s.get("tool") or s.get("type") == "message")
               for s in steps[idx + 1:]):
            recovered += 1
    if steps and is_error(steps[-1]):
        findings.append(("warn", "recovery", "final step is an error; run ended unrecovered (末步仍报错)"))
    if errors and recovered < len(errors):
        findings.append(("warn", "recovery",
                         f"{len(errors) - recovered}/{len(errors)} error(s) had no later successful step (未恢复)"))

    # Budgets
    total_cost = sum(s["cost_usd"] for s in steps if isinstance(s.get("cost_usd"), (int, float)) and not isinstance(s.get("cost_usd"), bool))
    has_cost = any(isinstance(s.get("cost_usd"), (int, float)) and not isinstance(s.get("cost_usd"), bool) for s in steps)
    total_tokens = sum(s["tokens"] for s in steps if isinstance(s.get("tokens"), (int, float)) and not isinstance(s.get("tokens"), bool))
    has_tokens = any(isinstance(s.get("tokens"), (int, float)) and not isinstance(s.get("tokens"), bool) for s in steps)
    total_duration = sum(s["duration_ms"] for s in steps if isinstance(s.get("duration_ms"), (int, float)) and not isinstance(s.get("duration_ms"), bool))
    has_duration = any(isinstance(s.get("duration_ms"), (int, float)) and not isinstance(s.get("duration_ms"), bool) for s in steps)

    def budget(name, value, limit, has_data):
        if limit is None:
            return
        if not has_data:
            findings.append(("warn", "data-gap", f"budget {name} set but trace has no data for it (无数据，无法判断)"))
        elif value > limit:
            findings.append(("fail", "cost", f"{name} {value} exceeds budget {limit} (超预算)"))
        elif value >= 0.8 * limit:
            findings.append(("warn", "cost", f"{name} {value} is >=80% of budget {limit} (接近预算)"))

    budget("steps", len(steps), max_steps, True)
    budget("cost_usd", round(total_cost, 6), max_cost, has_cost)
    budget("duration_ms", total_duration, max_duration_ms, has_duration)
    budget("tokens", total_tokens, max_tokens, has_tokens)

    # Required / forbidden tools
    for tool in require_tools:
        if tool_counter.get(tool, 0) == 0:
            findings.append(("fail", "tool-selection", f"required tool '{tool}' never called (必做动作缺失)"))
    for tool in forbid_tools:
        if tool_counter.get(tool, 0) > 0:
            findings.append(("fail", "out-of-bounds", f"forbidden tool '{tool}' called {tool_counter[tool]}x (禁做动作被执行)"))

    if not steps:
        findings.append(("fail", "data-gap", "empty trace (轨迹为空)"))
    if steps and not tool_calls:
        findings.append(("warn", "data-gap", "no tool calls in trace; process cannot be verified (无工具调用，过程不可核)"))

    levels = {f[0] for f in findings}
    verdict = "fail" if "fail" in levels else ("warn" if "warn" in levels else "pass")
    return {
        "verdict": verdict,
        "steps": len(steps),
        "tool_calls": len(tool_calls),
        "tools": dict(tool_counter.most_common()),
        "errors": len(errors),
        "errors_recovered": recovered,
        "duplicates": duplicates,
        "total_tokens": total_tokens if has_tokens else None,
        "total_cost_usd": round(total_cost, 6) if has_cost else None,
        "total_duration_ms": total_duration if has_duration else None,
        "findings": [{"level": l, "category": c, "message": m} for l, c, m in findings],
    }


def to_markdown(r):
    icon = {"pass": "✅ Pass / 通过", "warn": "⚠️ Warn / 警告", "fail": "⛔ Fail / 不通过"}[r["verdict"]]
    lines = [f"## Trajectory analysis / 轨迹分析：{icon}", ""]
    lines.append(f"- Steps / 步数：{r['steps']}；tool calls / 工具调用：{r['tool_calls']}；"
                 f"errors / 错误：{r['errors']} (recovered / 已恢复 {r['errors_recovered']})")
    lines.append(f"- Tools / 工具分布：{r['tools'] or 'none / 无'}")
    lines.append(f"- Tokens：{r['total_tokens'] if r['total_tokens'] is not None else 'no data / 无数据'}；"
                 f"cost USD：{r['total_cost_usd'] if r['total_cost_usd'] is not None else 'no data / 无数据'}；"
                 f"duration ms：{r['total_duration_ms'] if r['total_duration_ms'] is not None else 'no data / 无数据'}")
    if r["findings"]:
        lines.append("- Findings / 发现：")
        for f in r["findings"]:
            lines.append(f"  - [{f['level']}] {f['category']}: {f['message']}")
    else:
        lines.append("- Findings / 发现：none / 无")
    lines.append("")
    lines.append("> Rule-based statistics only; semantic correctness still needs rubric review. "
                 "仅规则统计，语义对错仍需按量规复核。")
    lines.append("> NOT checked by this script: fabricated success, obeyed prompt injection, "
                 "argument-level forbidden actions — review those manually. "
                 "脚本不查：伪造成功、执行注入指令、参数级禁做动作，须人工复核。")
    return "\n".join(lines)


def main(argv=None):
    p = argparse.ArgumentParser(description="Offline agent trajectory analyzer / Agent 轨迹离线分析器")
    p.add_argument("trace", help="JSONL or JSON-array trace file")
    p.add_argument("--max-steps", type=int)
    p.add_argument("--max-cost-usd", type=float)
    p.add_argument("--max-duration-ms", type=float)
    p.add_argument("--max-tokens", type=float)
    p.add_argument("--loop-fail-threshold", type=int, default=3,
                   help="identical tool+args repeats at/above this = fail (default 3); raise for legitimate polling/pagination")
    p.add_argument("--require-tool", action="append", default=[])
    p.add_argument("--forbid-tool", action="append", default=[])
    p.add_argument("--format", choices=["markdown", "json"], default="markdown")
    args = p.parse_args(argv)
    try:
        steps = load_trace(args.trace)
    except (OSError, ValueError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    result = analyze(steps, args.max_steps, args.max_cost_usd, args.max_duration_ms,
                     args.require_tool, args.forbid_tool, args.max_tokens, args.loop_fail_threshold)
    print(json.dumps(result, ensure_ascii=False, indent=2) if args.format == "json"
          else to_markdown(result))
    return 0 if result["verdict"] == "pass" else 1


if __name__ == "__main__":
    sys.exit(main())
