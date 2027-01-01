---
name: error-log-triage-cn
description: "日志排障速诊：从一堆报错日志里定位首个异常、排出时间线、划清影响范围，把止血动作与根因假设分开写，敏感信息先脱敏，不编造根因，附离线检查脚本。适配豆包/DeepSeek/Kimi/通义粘贴使用与任意 SKILL.md agent。 Error log triage: find the first real exception in a log dump, build a timeline, scope the impact, and keep stop-the-bleeding actions separate from root-cause hypotheses; secrets redacted first, root cause never invented. Paste into Doubao/DeepSeek/Kimi/Qwen or any SKILL.md agent; offline checker included."
license: MIT
compatibility: "Platform-agnostic SKILL.md agent, or paste the prompt block into Doubao / DeepSeek / Kimi / Qwen chat. Checker needs Python 3.9+ standard library, no network."
---

# 日志排障速诊 / Error Log Triage

> 灵感来源：线上故障排障（SRE incident triage）的通用实践。本 skill 为原创实现，未复制任何第三方原文、语料或脚本。MIT 协议。

## 中文说明

### 什么时候用
- 服务报错了，日志刷屏，不知道哪条是源头、哪条是连锁反应。
- 值班群里要快速汇报：影响多大、先怎么止血、根因查到哪了。

### 硬规则
1. **先在本地脱敏再分析。** 严禁直接把含明文凭据的日志粘贴给云端模型；先在本地删除或替换敏感信息，脱敏后的版本才可粘贴分析并进报告。密码、token、密钥、Cookie、完整请求头一律全量打码为 [REDACTED]，不留后四位；手机号、身份证可只留末四位或类型标签。发现疑似泄露单独标红，提醒立即轮换相关凭据。
2. **找首个异常。** 按时间排序，区分首个异常与后续连锁报错（重试风暴、超时级联、健康检查失败）；只引用日志原文行做证据，引用带时间戳，不许凭印象复述。
3. **时间线只写事实。** 部署、流量变化、首个报错、告警、止血动作按时间排，日志里没有的时间点标「未知」，不许为了故事完整补情节。
4. **止血与根因分开。** 止血栏写可立即执行的动作（回滚、限流、切流量、关开关）及预期效果与回退方式；根因栏只写假设，每条假设配验证方法与需要的数据，未验证前不许写成结论。
5. **影响范围量化。** 受影响接口/用户/地区、开始时间、错误率或请求量，能从日志数出来的数出来，数不出来的标「待监控数据确认」，不许估个大概当事实。

### 输出格式
```markdown
## 一句话结论（影响+当前状态）
## 首个异常（原文引用+时间戳）
## 时间线
## 影响范围
## 止血动作（已做/建议+回退方式）
## 根因假设（假设+验证方法+待补数据）
```

### 检查脚本
`python3 scripts/check_triage.py <文件>`：查首个异常/时间线/影响范围/止血/根因假设五栏、时间戳引用、未验证断言词（根因就是/肯定是）。有问题退出码 1。

### 大陆模型粘贴版提示词（豆包/DeepSeek/Kimi/通义）
```text
【提醒：请先在本地删除或替换日志中的密码、token、密钥、手机号等敏感信息，再粘贴至下方】帮我速诊这批报错日志：严禁直接粘贴明文凭据；如仍有残留敏感字段，密码/token/密钥/Cookie/完整请求头全量打码为 [REDACTED] 不留后四位，手机号/身份证只留末四位或类型标签，疑似泄露标红提醒轮换。按时间找首个异常并引用原文行带时间戳，区分连锁报错；时间线只写日志里有的事实，没有的标未知；影响范围能量化的量化，数不出来的标待监控确认；止血动作（回滚/限流/切流量）与根因假设分开写，假设配验证方法，未验证不许写成结论。日志如下：
```

### 示例
- 坏：「根因就是数据库挂了，重启一下就好，影响应该不大。」（无首个异常证据、无时间线、根因未验证先下结论、影响凭感觉）
- 好：「首个异常 10:02:11 order-api 连接池耗尽（原文引用见下），10:02:40 起支付接口 5xx 升至 38%。止血：先限流非核心查询并扩连接池，回退方式是恢复原配置。根因假设：慢查询占满连接，验证方法是查 10:00 前后慢查询日志，待补数据。」


## English
Error log triage: find the first real exception in a log dump, build a timeline, scope the impact, and keep stop-the-bleeding actions separate from root-cause hypotheses; secrets redacted first, root cause never invented. Paste into Doubao/DeepSeek/Kimi/Qwen or any SKILL.md agent; offline checker included. Hard rules, output format, paste-in prompt and examples are in the Chinese section above; validate output with `scripts/check_triage.py`.
