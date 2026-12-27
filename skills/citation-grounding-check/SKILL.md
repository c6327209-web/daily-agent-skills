---
name: citation-grounding-check
description: "引用接地核查：交付前逐条核对每个事实主张（数字、日期、价格、名次、链接）是否有来源片段支撑，无来源的标未核实或删掉，禁止编造链接与出处。适配任意 SKILL.md agent，豆包/DeepSeek/Kimi/通义可粘贴提示词版，附离线检查脚本。Citation grounding check: before delivering, verify every factual claim (numbers, dates, prices, rankings, links) against a source snippet; mark unsourced claims unverified or delete them, never invent links or attributions. Works with any SKILL.md agent or as a paste-in prompt for Doubao/DeepSeek/Kimi/Qwen; offline checker included."
license: MIT
compatibility: "Platform-agnostic SKILL.md agent, or paste the prompt block into Doubao / DeepSeek / Kimi / Qwen chat. Checker needs Python 3.9+ standard library, no network."
---

# 引用接地核查 / Citation Grounding Check

> 灵感来源：检索增强与事实核查的通用实践。本 skill 为原创实现，未复制任何第三方语料或脚本。MIT 协议。

## 中文说明

### 什么时候用
- 报告、调研、比价、新闻汇总要交付，里面有数字、日期、价格、链接。
- 模型写得流畅但你怀疑出处是编的：链接打不开、数字对不上、引文不存在。

### 核心原则
1. **主张—来源一一对应。** 每个可核查主张（数字/日期/价格/名次/专名结论）后面必须跟来源：链接或文件路径 + 原文片段。没有来源的主张先补查；补查仍无来源的只有两个出路：标「未核实」或删掉。不许用「据报道」「业内人士」糊弄。
2. **链接只许抄，不许造。** URL 必须逐字来自检索结果、用户消息或已读文件。凭域名拼路径、把标题改写成 slug，都是编造。
3. **数字带口径。** 价格带币种与时间，名次带总人数，增长率带基期。口径缺失的数字等于没核实。
4. **时效单独标。** 来源的发布/更新日期与今天的距离写清楚；旧数据不许冒充「最新」。
5. **转述不升级。** 来源说「可能」，交付不许写成「将」；来源是自报数字，标注自报未核实。

### 流程
1. 抽主张：列出全文所有数字、日期、链接、专名结论，编号。
2. 对来源：逐条贴来源片段；对不上的标红。
3. 处理红项：先补查，仍无来源则标未核实或删除，不留裸主张。可接受证据不止公开链接：本地文件路径+行号、内网/需鉴权页面标题+访问日期+原文片段、用户提供的材料出处，都算有来源，注明类型即可。统计口径：表格内数字计入主张数；代码块与引用块内的示例数字不计。
4. 跑脚本：`python3 scripts/check_grounding.py <稿件.md>`，扫无链接支撑的数字句、裸 URL、疑似编造的占位链接。
5. 交付时附一句核查结果：共 N 条主张，M 条有来源，K 条已标未核实。

### 大陆模型粘贴版提示词（豆包/DeepSeek/Kimi/通义）
```text
交付前做引用接地核查：逐条列出你写的每个数字、日期、价格和链接，注明来源原文片段；没有来源的标「未核实」或删掉；链接只能逐字抄检索结果，不许凭域名拼造；价格带币种和时间，名次带总人数；来源说「可能」不许写成「将」。最后报：共几条主张、几条有来源、几条未核实。
```

### 示例
- 坏：「该产品售价 299 元，好评率 98%，详见 https://example.com/product-299」（链接拼造、数字无源）
- 好：「售价 299 元（2026-12-27 官网商品页原文：『到手价 ¥299』）；好评率未核实，已删。」

## English
Every checkable claim (number, date, price, ranking, named conclusion) needs a source: link or file path plus the exact snippet. Unsourced claims get marked unverified or deleted — no "reportedly" hand-waving. URLs are copied verbatim, never constructed from domains. Numbers carry units and timestamps; rankings carry denominators; stale sources are labeled stale; hedged sources stay hedged. Run `scripts/check_grounding.py` on the draft, then report claim counts. Original work; no third-party text copied. MIT.
