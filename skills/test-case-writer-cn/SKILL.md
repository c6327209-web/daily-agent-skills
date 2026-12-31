---
name: test-case-writer-cn
description: "测试用例编写：把一句需求拆成可执行的用例——前置条件、编号步骤、预期结果、边界值与异常路径，覆盖正常/边界/异常三类，需求没写的标待确认不编造业务规则，附离线检查脚本。适配豆包/DeepSeek/Kimi/通义粘贴使用与任意 SKILL.md agent。 Test case writer: turn a one-line requirement into executable cases — preconditions, numbered steps, expected results, boundary values and exception paths across happy/boundary/error classes; unstated business rules flagged for confirmation, never invented. Paste into Doubao/DeepSeek/Kimi/Qwen or any SKILL.md agent; offline checker included."
license: MIT
compatibility: "Platform-agnostic SKILL.md agent, or paste the prompt block into Doubao / DeepSeek / Kimi / Qwen chat. Checker needs Python 3.9+ standard library, no network."
---

# 测试用例编写 / Test Case Writer

> 灵感来源：软件测试用例设计的通用实践。本 skill 为原创实现，未复制任何第三方原文、语料或脚本。MIT 协议。

## 中文说明

### 什么时候用
- 需求写完要补测试用例，只想到正常流程，漏了边界和异常。
- 让 AI 写用例，结果全是「输入正确数据应成功」这种没法执行的空话。

### 硬规则
1. **三类必覆盖。** 正常路径、边界值（最小/最大/临界±1、空、超长）、异常路径（无权限、重复提交、网络中断、并发冲突）；哪类不适用写明理由，不许默默跳过。
2. **每条可执行。** 前置条件（账号状态、已有数据）、编号步骤（一步一动作）、预期结果（具体到状态变化/数据落点；提示文案需求没写时用 [待确认文案：应提示…] 占位，不编造具体文案/错误码/字数上限）；禁止「系统正常处理」式预期。
3. **规则不编造。** 需求没写的校验规则、长度上限、错误码标「待确认」并列问题清单，不许替产品假设；默认不假设；仅用户明确要求先按常见规则出初稿时才可假设，假设用例单独分组并在表头标注含假设。
4. **数据可复现。** 测试数据写具体虚构值：手机号用 1380000xxxx 类保留段、邮箱用 example.com 域名，禁止生成校验位合法的身份证号；用户贴入真实个人信息先脱敏再用；涉及真实个人信息用虚构数据并注明，禁止拿真实用户数据当用例。
5. **优先级与冒烟集。** P0=核心主流程与阻断级异常，P1=主要分支与常见边界，P2=低频异常与体验细节；每条标 P0/P1/P2，普通校验不进冒烟集，P0 组成冒烟集单独列出；回归时先跑冒烟集再跑全量。

### 输出格式
```markdown
## 需求与待确认规则
## 用例表（编号/类型/优先级/前置/步骤/预期）
## 冒烟集（P0 清单）
## 未覆盖与理由
```

### 检查脚本
`python3 scripts/check_cases.py <文件>`：查三类覆盖标记、步骤编号、预期栏、空泛预期词（正常处理/成功即可）、优先级标记。有问题退出码 1。

### 大陆模型粘贴版提示词（豆包/DeepSeek/Kimi/通义）
```text
把我的需求拆成测试用例：覆盖正常、边界（临界±1、空、超长）、异常（无权限、重复提交、断网）三类，不适用的写理由；每条写前置条件、编号步骤、具体预期（提示文案/状态/数据落点），不许写系统正常处理；需求没写的规则标待确认并列问题，不许假设；测试数据用具体虚构值；P0=核心主流程与阻断级异常，P1=主要分支与常见边界，P2=低频异常与体验细节；每条标 P0/P1/P2，普通校验不进冒烟集 并单独列 P0 冒烟集。需求如下：
```

### 示例
- 坏：「输入正确信息，系统正常处理，测试通过。」（无步骤、无预期、只测正常路径）
- 好：「TC-03 边界 P0：前置已登录。前置数据：昵称已设。步骤：1 打开资料页 2 昵称输入 21 个字符（上限 20）3 点保存。预期：提示『昵称最多 20 字』，保存按钮不可用，旧昵称不变。」


## English
Test case writer: turn a one-line requirement into executable cases — preconditions, numbered steps, expected results, boundary values and exception paths across happy/boundary/error classes; unstated business rules flagged for confirmation, never invented. Paste into Doubao/DeepSeek/Kimi/Qwen or any SKILL.md agent; offline checker included. Hard rules, output format, paste-in prompt and examples are in the Chinese section above; validate output with `scripts/check_cases.py`.
