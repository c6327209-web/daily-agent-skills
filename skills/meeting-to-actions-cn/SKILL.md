---
name: meeting-to-actions-cn
description: "会议纪要转待办：把录音转写或聊天记录拆成决议、待办、待确认三栏，每条待办必须有负责人、截止时间和原文锚点，缺了就标待确认绝不编造，附离线检查脚本。适配豆包/DeepSeek/Kimi/通义粘贴使用与任意 SKILL.md agent。 Meeting to actions: turn transcripts or chat logs into decisions, action items, and open questions; every action needs an owner, a due date, and a source quote — missing fields are flagged, never invented. Paste into Doubao/DeepSeek/Kimi/Qwen or any SKILL.md agent; offline checker included."
license: MIT
compatibility: "Platform-agnostic SKILL.md agent, or paste the prompt block into Doubao / DeepSeek / Kimi / Qwen chat. Checker needs Python 3.9+ standard library, no network."
---

# 会议纪要转待办 / Meeting to Actions

> 灵感来源：企业办公高频场景（会议纪要到任务派发）的通用实践。本 skill 为原创实现，未复制任何第三方原文、语料或脚本。MIT 协议。

## 中文说明

### 什么时候用
- 开完会只有转写稿或群聊记录，没人整理决议和待办。
- 纪要写了「大家跟进一下」，一周后没人知道谁负责。

### 硬规则
0. **先脱敏。** 人名/客户名/金额先脱敏再粘贴到公网模型，涉密会议禁止粘贴至公网模型，只在本地 agent 内处理。
1. **三栏分离。** 决议（已拍板）、待办（谁在何时前做什么）、待确认（没拍板/信息缺失）分开写，不许把讨论当决议。
2. **待办四要素。** 动作、负责人、截止时间、原文锚点（引用原话一句或时间戳）。缺负责人或截止时间，整条移入待确认并写明缺什么，不许猜人名、不许把「下周」换算成具体日期——原文是相对时间就原样保留并标注需确认日期。
3. **数字与金额照抄。** 预算、数量、日期只抄原文；转写疑似听错的数字标「疑似转写错误，需核对」，不自行修正。
4. **给没参会的人看。** 开头三行：会议目的、核心结论、最大风险。背景用一句话交代，不复述全程讨论。

### 输出格式
```markdown
## 决议
- ...
## 待办
| 动作 | 负责人 | 截止 | 原文锚点 |
|---|---|---|---|
## 待确认
- 缺负责人：...（原文：...）
```
同时可输出 JSON 版给脚本检查：`[{"action":"...","owner":"...","due":"2026-12-30","due_raw":"下周三","quote":"...","missing_fields":[]}]`；原文是相对时间时 due 填 null、due_raw 照抄原文、missing_fields 含 "due_exact_date"，条目进待确认。

### 检查脚本
`python3 scripts/check_actions.py <actions.json>`：查每条待办是否缺动作/负责人/截止/锚点、负责人是否为「大家/相关同事」这类假负责人；相对时间只报提醒不阻断（退出码 0），缺动作/负责人/锚点或日期非法才退出码 1。

### 大陆模型粘贴版提示词（豆包/DeepSeek/Kimi/通义）
```text
把下面的会议转写整理成三栏：决议、待办、待确认。每条待办必须有动作、负责人、截止时间、原文锚点四要素；缺负责人或截止时间的移入待确认并写明缺什么，不许猜人名、不许把相对时间换算成日期；数字金额照抄原文，疑似听错标需核对。开头三行写目的、核心结论、最大风险。不许猜人名；数字金额照抄，疑似转写错误标需核对不自行修正；先提醒我脱敏。转写如下：
```

### 示例
- 坏：「大家下周跟进一下报价。」（假负责人+相对时间）
- 好：待确认栏：「报价跟进——缺负责人、缺具体日期（原文：『下周跟进一下报价』），需会后确认。」


## English
Split transcripts into decisions, actions, and open questions. Every action carries four fields — task, owner, due date, source quote; anything missing an owner or date moves to open questions with the gap named, never guessed. Relative dates stay relative and flagged. Numbers are copied verbatim; suspected transcription errors are marked, not fixed. Open with purpose, core conclusion, and biggest risk for people who were not in the room. Copy numbers and amounts verbatim; flag suspected transcription errors without silently altering them. Validate the JSON export with `scripts/check_actions.py` (relative dates warn only; missing owner/action/quote blocks).
