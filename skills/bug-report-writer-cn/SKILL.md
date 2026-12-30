---
name: bug-report-writer-cn
description: "故障报告：把一句「打不开了」写成开发能直接复现的报告——环境版本、复现步骤、期望与实际、发生频率、脱敏日志与影响范围，缺项标待补不编造，附离线检查脚本。适配豆包/DeepSeek/Kimi/通义粘贴使用与任意 SKILL.md agent。 Bug report writer: turn 'it broke' into a report a developer can reproduce — environment and versions, steps, expected vs actual, frequency, redacted logs and impact; gaps flagged never invented. Paste into Doubao/DeepSeek/Kimi/Qwen or any SKILL.md agent; offline checker included."
license: MIT
compatibility: "Platform-agnostic SKILL.md agent, or paste the prompt block into Doubao / DeepSeek / Kimi / Qwen chat. Checker needs Python 3.9+ standard library, no network."
---

# 故障报告 / Bug Report Writer

> 灵感来源：工程缺陷报告的通用实践。本 skill 为原创实现，未复制任何第三方原文、语料或脚本。MIT 协议。

## 中文说明

### 什么时候用
- 向开发/测试提缺陷单，只会说打不开、报错了，对方反复追问。
- agent 任务失败要留档，下次不想重新摸索。

### 硬规则
1. **五要素齐全。** 环境（设备/系统/应用版本）、复现步骤（编号、从打开页面写起）、期望结果、实际结果、发生频率（必现/偶现及次数）；缺哪项标「待补」并提问，不许猜版本。
2. **粘贴前先本地脱敏。** 粘到任何模型前先在本地删密钥/Cookie/JWT/连接串/身份证/真实订单号并手动给截图打码，本规则只是二次兜底。**证据脱敏。** 日志/截图先删密钥、token、手机号、身份证、内网地址与未公开链接，只留错误码与时间戳；脱敏处标注已脱敏。
3. **影响范围单独写。** 影响谁、多少人、是否阻断主流程、有无临时绕法；不把猜测根因写成结论，根因栏只写已验证事实或「未知」。
4. **标题可检索。** 标题=模块+现象+条件，如「支付页：iOS 微信内点击支付无反应」；不用「急！大问题」这类标题。
5. **复现率诚实。** 试了几次成几次如实写；只出现一次写偶现未复现，不许写必现；用户没给次数写「频次未知（待补：已尝试几次、复现几次）」，不许脑补 1/1。

### 输出格式
```markdown
## 标题（模块+现象+条件）
## 环境与版本
## 复现步骤
## 期望 / 实际
## 频率与影响范围
## 根因（已验证事实/未知）
## 证据（已脱敏）/ 待补项
```

### 检查脚本
`python3 scripts/check_bug.py <文件>`：查五要素栏、步骤编号、频率、是否疑似含密钥/手机号、标题是否空泛。有问题退出码 1。

### 大陆模型粘贴版提示词（豆包/DeepSeek/Kimi/通义）
```text
把我的故障描述整理成报告：标题=模块+现象+条件；环境与版本、编号复现步骤、期望与实际、发生频率（试几次成几次）、影响范围、已脱敏证据。缺的信息标待补并问我，不许猜版本；日志删密钥/token/手机号/内网地址；根因没验证就写未知，不把猜测当结论。描述如下：
```

### 示例
- 坏：「App 打不开了，很急，快修！」（无环境、无步骤、无频率）
- 好：「支付页：iPhone 微信内点支付无反应（v2.3.1，必现 5/5）。步骤：1 打开订单页 2 点立即支付。期望弹出支付窗，实际无反应无报错。影响：微信内下单全阻断，浏览器内正常可作绕法。」


## English
Bug report writer: turn 'it broke' into a report a developer can reproduce — environment and versions, steps, expected vs actual, frequency, redacted logs and impact; gaps flagged never invented. Paste into Doubao/DeepSeek/Kimi/Qwen or any SKILL.md agent; offline checker included. Hard rules, output format, paste-in prompt and examples are in the Chinese section above; validate output with `scripts/check_bug.py`.
