---
name: handoff-brief-cn
description: "交接简报：把进行中的工作写成下一位能直接接手的简报——目标、已完成（附证据）、进行中、卡点、关键文件与下一步，中间状态不许说成已完成，附离线检查脚本。适配豆包/DeepSeek/Kimi/通义粘贴使用与任意 SKILL.md agent。 Handoff brief: turn in-progress work into a brief the next person or agent can act on immediately — goal, done with evidence, in progress, blockers, key files and next step; intermediate states never dressed up as done. Paste into Doubao/DeepSeek/Kimi/Qwen or any SKILL.md agent; offline checker included."
license: MIT
compatibility: "Platform-agnostic SKILL.md agent, or paste the prompt block into Doubao / DeepSeek / Kimi / Qwen chat. Checker needs Python 3.9+ standard library, no network."
---

# 交接简报 / Handoff Brief

> 灵感来源：高安装量交接类 skill（handoff 方向）的通用实践。本 skill 为原创实现，未复制任何第三方原文、语料或脚本。MIT 协议。

## 中文说明

### 什么时候用
- 换人、换 agent、换会话继续同一件工作，怕上下文丢失或重复劳动。
- 任务做到一半要暂停，回来时不想重新摸索。

### 硬规则
1. **五栏固定。** 目标一句话、已完成、进行中、卡点/风险、下一步（唯一第一动作）。缺哪栏写「无」或「未知」，不许省略。
2. **已完成必须带证据。** 文件路径、链接、提交号、回读结果，至少一样；只有「已处理」三个字的不算完成，移入进行中。
3. **中间状态如实标。** 已提交≠已通过、已登录≠已在用、已发送≠对方收到；状态词用原文阶段，不许升级。
4. **下一步可直接执行。** 写清动作、对象、预期结果，不写「继续推进」；有多个候选时标出推荐的第一个及其理由。
5. **不带秘密。** 密钥、验证码、个人隐私不进简报，只写存放位置的类别（如「在安全存储」），不写值。内网域名/IP、客户姓名、工号、未公开工单/PR 链接统一脱敏为 `<HOST>`/`<TICKET_ID>` 等占位符。
6. **进行中带责任字段。** 每条进行中写（负责人/截止/阻塞），缺了标未知，不许把进行中当垃圾桶。检查脚本只能查格式与疑似密钥，语义状态（如已提交≠已通过）须人工核对，跑通脚本不等于合规。

### 输出格式
```markdown
## 目标
## 已完成（证据）
## 进行中
## 卡点/风险
## 下一步（第一动作）
```

### 检查脚本
`python3 scripts/check_handoff.py <文件>`：查五栏是否齐、已完成条目是否带证据标记（路径/链接/编号）、是否出现「继续推进」等空话、是否疑似含密钥样式字符串。有问题退出码 1。

### 大陆模型粘贴版提示词（豆包/DeepSeek/Kimi/通义）
```text
把我下面的工作记录整理成交接简报，五栏：目标、已完成（每条附证据：路径/链接/编号）、进行中、卡点/风险、下一步（只写一个可直接执行的第一动作）。缺哪栏写无或未知；进行中每条带负责人/截止/阻塞；多候选给推荐及理由。已提交不等于已通过，中间状态不许说成已完成；没有证据的完成项移入进行中；脱敏密钥、个人隐私、内网地址与未公开链接。记录如下：
```

### 示例
- 坏：「项目基本搞定了，后面继续推进就行。」（无证据、无卡点、无第一动作）
- 好：「已完成：5 个 skill 已提交审核（证据：后台状态 Pending Review，2026-12-28 核对）。进行中：等审核结果。卡点：无。下一步：明早查审核状态，通过后补公开链接。」


## English
Handoff brief: turn in-progress work into a brief the next person or agent can act on immediately — goal, done with evidence, in progress, blockers, key files and next step; intermediate states never dressed up as done. Paste into Doubao/DeepSeek/Kimi/Qwen or any SKILL.md agent; offline checker included. Hard rules, output format, paste-in prompt and examples are in the Chinese section above; validate output with `scripts/check_handoff.py`.
