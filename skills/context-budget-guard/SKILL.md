---
name: context-budget-guard
description: "上下文预算熔断：给 agent 设步数与 token 硬上限、重复工具调用指纹去重、工具返回字段裁剪与旧结果折叠，超预算时停下来汇报进展与卡点而不是继续烧钱。适配任意 SKILL.md agent，豆包/DeepSeek/Kimi/通义可粘贴提示词版，附离线日志检查脚本。Context budget guard: hard step and token caps, duplicate tool-call fingerprinting, tool-output field trimming and stale-result folding; when the budget trips, stop and report progress and blockers instead of burning money. Works with any SKILL.md agent or as a paste-in prompt for Doubao/DeepSeek/Kimi/Qwen; offline log checker included."
license: MIT
compatibility: "Platform-agnostic SKILL.md agent, or paste the prompt block into Doubao / DeepSeek / Kimi / Qwen chat. Checker needs Python 3.9+ standard library, no network."
---

# 上下文预算熔断 / Context Budget Guard

> 灵感来源：生产环境 agent 故障复盘中「死循环调用、上下文滚雪球、预算失控」的通用工程经验。本 skill 为原创实现，未复制任何第三方文章、语料或脚本。MIT 协议。

## 中文说明

### 什么时候用
- agent 多轮调用工具，账单或延迟突然翻倍。
- 同一个查询换着说法反复查，查不到也不停。
- 工具返回几十 KB 原始 JSON，后面每轮都要重读一遍。

### 三道硬约束（缺一不可）
1. **步数与 token 上限。** 普通问答 6–8 步，复杂排查最多 15 步；会话累计输入 token 设阈值（如 60,000）。token 以平台返回的 usage 为准；无 usage 只能估算时，估算只触发预警汇报、不直接硬停，步数上限仍硬停。任一硬约束触发：立刻停止工具调用，基于已有信息汇报「已确认什么、还缺什么、卡在哪」，把决定交回用户。不许自己放宽上限继续跑。
2. **调用指纹去重。** 指纹 = 工具名 + 归一化参数（键排序、去空白、统一大小写后哈希）。同一指纹连续出现 2 次先警告并换思路，累计 3 次拒绝再次执行（与脚本 --max-repeat 3、粘贴版口径一致），返回值里写明「重复调用已拦截」和上次结果摘要，逼模型换思路或承认查不到。
3. **工具返回裁剪。** 只保留白名单字段；单次返回超 4,000 字符只留摘要 + 分页游标；3 轮之前的原始返回折叠成两行要点。原文落盘存档，需要时按游标取回，不常驻上下文。多模态/附件不计入 result_chars，单独记附件个数与大小，折叠时保留附件引用不丢原件。

### 流程
1. 开工前定预算：步数上限、token 阈值、单次返回字符上限，写进任务说明。
2. 每步记账：步号、工具、指纹、返回字符数、累计 token 估算。
3. 触发任一约束：停、汇报、等用户决定（放宽预算 / 换方案 / 就此交付）。
4. 收尾复盘：总步数、重复调用次数、被裁剪的返回占比，给下次调预算的依据。

### 检查脚本
`python3 scripts/check_budget.py <日志.jsonl> [--max-steps 15] [--max-repeat 3] [--max-result-chars 4000]`
日志每行一个 JSON：`{"step":1,"tool":"search","args":{...},"result_chars":1234,"tokens":800}`。
输出超步数、重复指纹、超大返回三类命中；有命中退出码 1。

### 大陆模型粘贴版提示词（豆包/DeepSeek/Kimi/通义）
```text
你执行多步任务时遵守预算熔断：普通问答6–8步、复杂排查最多15步；同一工具加同一参数连续查2次无结果先换思路，累计3次停下说明查不到，不许换说法重复查；引用工具结果只摘需要的字段，不整段复述；接近步数上限时先汇报已确认、未确认和卡点，等我决定再继续。
```

### 示例
- 坏：订单接口报错，agent 换 5 种参数重试 47 轮，单次对话烧掉近两百万输入 token。
- 好：第 3 次同指纹调用被拦截，agent 汇报「接口连续返回 400，已确认订单号无误，卡点在接口侧」，用户决定转人工。

## English
Three hard constraints: (1) step cap (6–8 for Q&A, ≤15 for investigations) plus a cumulative input-token threshold — on trip, stop calling tools and report confirmed facts, gaps, and the blocker; never raise your own budget. (2) Call fingerprinting (tool + normalized args): same fingerprint twice in a row or three times total gets refused with the previous result summary. (3) Tool-output trimming: whitelist fields, cap single results at 4,000 chars with summary + cursor, fold results older than 3 rounds into two-line notes. Log every step and run `scripts/check_budget.py` on the JSONL log. Original work inspired by generic production-agent failure reviews; no third-party text copied. MIT.
