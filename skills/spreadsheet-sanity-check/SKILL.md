---
name: spreadsheet-sanity-check
description: "表格数据体检：拿到 CSV/Excel 导出的表先查重复行、空值、合计对不对、日期格式混杂和数字存成文本，再让 AI 分析，专治算错数还一本正经。附离线检查脚本，适配豆包/DeepSeek/Kimi/通义与任意 SKILL.md agent。 Spreadsheet sanity check: before analyzing a CSV/Excel export, check duplicate rows, blanks, totals, mixed date formats, and numbers stored as text — stop confident wrong arithmetic. Offline checker included; paste into Doubao/DeepSeek/Kimi/Qwen or any SKILL.md agent."
license: MIT
compatibility: "Platform-agnostic SKILL.md agent, or paste the prompt block into Doubao / DeepSeek / Kimi / Qwen chat. Checker needs Python 3.9+ standard library, no network."
---

# 表格数据体检 / Spreadsheet Sanity Check

> 灵感来源：结构化数据问答「让计算引擎算数」的通用工程实践。本 skill 为原创实现，未复制任何第三方原文、语料或脚本。MIT 协议。

## 中文说明

### 什么时候用
- 让 AI 分析销售表、库存表、对账表之前。
- 合计和明细对不上，或同一列日期一会儿 2026-12-28 一会儿 12/28/2026。

### 硬规则
1. **先体检后分析，两段式。** Phase 1 只跑体检报异常（合计差额只告警）；用户确认处理方式（保留/去重/剔除）后 Phase 2 才算指标。未跑检查不许下结论。涉及财务/薪资/客户明细优先本地离线跑脚本，只给模型脱敏汇总。
2. **算数交给脚本。** 求和、计数、排序用脚本或表格公式复算，模型只组织语言；模型口算的结果一律标未核实。
3. **异常不静默处理。** 重复行、空值、负数、超大值逐项列出位置，不许悄悄删行凑整。
4. **口径写在结论旁。** 每条结论注明行数范围、是否含表头/合计行、剔除了什么，别人能复算。

### 检查脚本
`python3 scripts/check_table.py <表.csv> [--sum-col 金额] [--expect-total 12345]`
查：重复行、每列空值数、数字列混入文本、日期格式种类、指定列合计与期望值差额、负数值与超大值（>10倍中位数）位置。工号/手机号等编码列用 --id-cols 豁免文本数字检查；金额可为负的列用 --allow-negative 豁免。有异常退出码 1 并逐项打印。

### 大陆模型粘贴版提示词（豆包/DeepSeek/Kimi/通义）
```text
分析这张表前先体检：报总行数、重复行、每列空值、日期格式是否混杂、数字列有没有混入文本、合计行与明细求和是否一致。异常逐项列位置，不要悄悄删行；求和计数要写出计算过程或公式让我复算，不要口算下结论。体检完等我确认再分析。表格如下：
```

### 示例
- 坏：AI 直接说「本月销售 128 万，环比增长 12%」，表里其实有 40 行重复导入。
- 好：先报「发现 40 行完全重复、金额列 3 格是文本『1,200』、合计差 8,400」，确认去重后再分析。


## English
Check before you analyze: duplicate rows, per-column blanks, mixed date formats, numbers stored as text, and whether the stated total matches the detail sum. Arithmetic is done by script or formula, never by model mental math; anomalies are listed with locations, never silently dropped; every conclusion states its row scope and exclusions so others can recompute. Run `scripts/check_table.py` on the CSV first.
