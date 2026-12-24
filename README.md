# Daily Agent Skills / 每日 Agent 技能

每天调研人们最需要的 agent skill，写一个，提交到本仓库，并请 Gemini 审查。
描述中英文双语，平台不限（Claude Code / Codex / Cursor / Gemini CLI / OpenCode 等一切读取 `SKILL.md` 的 agent）。

One new agent skill per day, chosen by researching what people actually need
most, published here, and reviewed by Gemini. Bilingual (Chinese/English)
descriptions; platform-agnostic — works with any agent that reads `SKILL.md`.

## Skills / 技能列表

| 日期 Date | Skill | 中文说明 | English |
|---|---|---|---|
| 2026-12-24 | [skill-vetter](skills/skill-vetter/SKILL.md) | 安装第三方 skill 前的安全审查：扫描恶意指令、凭据窃取、远程代码执行与数据外传，给出可安装/谨慎/拒绝结论 | Audit any third-party skill before installing: scan for malicious instructions, credential theft, remote code execution, and exfiltration; get an install / caution / reject verdict |
| 2026-12-24 | [agent-trajectory-eval](skills/agent-trajectory-eval/SKILL.md) | 按执行轨迹评估 agent 运行：工具选择与参数、死循环与重复调用、错误恢复、步数/成本/耗时预算，给出通过/警告/不通过与可回归的改进项 | Evaluate an agent run by its trajectory: tool selection and arguments, loops and redundant calls, error recovery, and step/cost/time budgets; get a pass / warn / fail verdict with regression-ready findings |

## 安装 / Install

把 `skills/<name>/` 整个目录复制到你的 agent 的技能目录（例如
`~/.claude/skills/`、`~/.codex/skills/`、`.agents/skills/`），或在对话里直接
让 agent 读取该目录下的 `SKILL.md`。

Copy the whole `skills/<name>/` folder into your agent's skills directory
(e.g. `~/.claude/skills/`, `~/.codex/skills/`, `.agents/skills/`), or simply
point your agent at the `SKILL.md` inside it.

> 安装本仓库的 skill 前，也请先用 skill-vetter 审它自己——言行一致。
> Before installing skills from this repo, vet them with skill-vetter first.

## 调研记录 / Research notes

每日选题依据见 [`research/`](research/)。See [`research/`](research/) for the
daily evidence behind each pick.

## License

MIT
