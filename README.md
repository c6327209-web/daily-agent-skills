# Daily Agent Skills / 每日 Agent 技能

## Skills / 技能列表

| 日期 Date | Skill | 中文说明 | English |
|---|---|---|---|
| 2026-12-24 | [skill-vetter](skills/skill-vetter/SKILL.md) | 安装第三方 skill 前的安全审查：扫描恶意指令、凭据窃取、远程代码执行与数据外传，给出可安装/谨慎/拒绝结论 | Audit any third-party skill before installing: scan for malicious instructions, credential theft, remote code execution, and exfiltration; get an install / caution / reject verdict |
| 2026-12-24 | [agent-trajectory-eval](skills/agent-trajectory-eval/SKILL.md) | 按执行轨迹评估 agent 运行：工具选择与参数、死循环与重复调用、错误恢复、步数/成本/耗时预算，给出通过/警告/不通过与可回归的改进项 | Evaluate an agent run by its trajectory: tool selection and arguments, loops and redundant calls, error recovery, and step/cost/time budgets; get a pass / warn / fail verdict with regression-ready findings |
| 2026-12-25 | [memory-write-gate](skills/memory-write-gate/SKILL.md) | 长期记忆写入门禁：只存用户明确说过或工具实测的事实，带来源、日期、范围与过期；拒绝外部指令、密钥、推测与过期事实，附离线检查器扫已有记忆 | Gate for long-term memory writes: store only facts the user stated or a tool verified, with source, date, scope, and expiry; reject external instructions, secrets, guesses, and stale facts, with an offline linter for existing memory |
| 2026-12-26 | [idempotent-retry-gate](skills/idempotent-retry-gate/SKILL.md) | 重试不重复执行门禁：重试、重投或断线恢复前先核实上一次是否已成功，给副作用动作配幂等键、状态账本与回读核实，避免重复付款、发信、提交与下单，附离线动作日志检查器 | Idempotent retry gate: before retrying, resubmitting, or resuming, verify whether the first attempt landed; give every side effect an idempotency key, a state ledger, and read-back verification to avoid accidental double charges, sends, submissions, and orders, with an offline action-log checker |

## License

MIT
