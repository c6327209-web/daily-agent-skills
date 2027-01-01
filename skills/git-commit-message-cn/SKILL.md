---
name: git-commit-message-cn
description: "提交信息编写：按 diff 写 type(scope): 中文摘要加正文（为什么、影响、验证），不夸大、一个提交一件事，破坏性变更明确标注，附离线检查脚本。适配豆包/DeepSeek/Kimi/通义粘贴使用与任意 SKILL.md agent。 Git commit message writer: from the diff, produce type(scope): summary plus a body covering why, impact and verification; no exaggeration, one commit one thing, breaking changes flagged. Paste into Doubao/DeepSeek/Kimi/Qwen or any SKILL.md agent; offline checker included."
license: MIT
compatibility: "Platform-agnostic SKILL.md agent, or paste the prompt block into Doubao / DeepSeek / Kimi / Qwen chat. Checker needs Python 3.9+ standard library, no network."
---

# 提交信息编写 / Git Commit Message Writer

> 灵感来源：Conventional Commits 规范与开源项目提交习惯。本 skill 为原创实现，未复制任何第三方原文、语料或脚本。MIT 协议。

## 中文说明

### 什么时候用
- 代码改完了，提交信息只会写「更新代码」「修复问题」。
- 团队想统一提交格式，方便生成更新说明和回溯问题。

### 硬规则
1. **标题格式固定。** type(scope): 中文摘要，type 只用 feat/fix/docs/refactor/perf/test/chore/build/ci，摘要写做了什么具体变化（动词+对象），不超过 50 字，不写句号结尾。
2. **一个提交一件事。** diff 里混了功能、修复、格式化时，先建议拆分并给出拆分清单；用户坚持不拆的，正文逐项列明，不许用一个标题盖住全部。
3. **正文三件套。** 为什么改（背景/工单）、影响（哪些模块/接口/用户受影响）、验证（跑了什么测试、结果如何）；没跑测试就写「未跑测试+原因」，不许假装验证过。
4. **不夸大。** 不写「完美解决」「大幅提升」等无数据形容词；性能数字必须来自实测并写明测法，没测的只写定性变化。
5. **破坏性变更标注。** 接口签名、数据格式、配置项、最低版本变化时，正文加 BREAKING CHANGE: 说明谁受影响、怎么迁移；只是内部重构不标。

### 输出格式
```markdown
## 建议拆分（如混杂）
## 提交信息
```
type(scope): 摘要

为什么：…
影响：…
验证：…
```
## 备选标题（2 个）
```

### 检查脚本
`python3 scripts/check_commit.py <文件>`：查 type(scope): 标题格式、正文为什么/影响/验证三件套、空泛标题（更新代码/修复问题）、夸大词。有问题退出码 1。

### 大陆模型粘贴版提示词（豆包/DeepSeek/Kimi/通义）
```text
按这个 diff 写提交信息：标题用 type(scope): 中文摘要格式，type 只用 feat/fix/docs/refactor/perf/test/chore/build/ci，摘要具体不超过50字；正文写为什么、影响、验证三件套，没跑测试就写未跑及原因；diff 混了多件事先建议拆分；不许夸大形容词，性能数字要有实测；有破坏性变更加 BREAKING CHANGE 说明迁移。diff 如下：
```

### 示例
- 坏：「fix: 修复问题，完美解决所有 bug，大幅提升性能。」（摘要空泛、无正文、夸大无数据）
- 好：「fix(order): 修复微信内点支付无反应。为什么：支付按钮被遮罩层拦截（工单 #123）。影响：仅微信内下单页。验证：真机微信 8.0 复测 5 次均可拉起支付，单元测试全过。」


## English
Git commit message writer: from the diff, produce type(scope): summary plus a body covering why, impact and verification; no exaggeration, one commit one thing, breaking changes flagged. Paste into Doubao/DeepSeek/Kimi/Qwen or any SKILL.md agent; offline checker included. Hard rules, output format, paste-in prompt and examples are in the Chinese section above; validate output with `scripts/check_commit.py`.
