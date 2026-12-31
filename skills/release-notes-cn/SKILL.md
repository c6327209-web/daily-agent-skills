---
name: release-notes-cn
description: "版本更新说明：把提交记录和工单堆成的流水账改成用户看得懂的更新说明——新功能/改进/修复/已知问题四栏，只写已上线内容，未上线与内部重构不冒充功能，破坏性变更单独标红，附离线检查脚本。适配豆包/DeepSeek/Kimi/通义粘贴使用与任意 SKILL.md agent。 Release notes writer: turn commit logs and ticket piles into user-readable notes — new features, improvements, fixes and known issues; only shipped work listed, internal refactors never dressed as features, breaking changes flagged loudly. Paste into Doubao/DeepSeek/Kimi/Qwen or any SKILL.md agent; offline checker included."
license: MIT
compatibility: "Platform-agnostic SKILL.md agent, or paste the prompt block into Doubao / DeepSeek / Kimi / Qwen chat. Checker needs Python 3.9+ standard library, no network."
---

# 版本更新说明 / Release Notes Writer

> 灵感来源：软件版本发布说明的通用实践。本 skill 为原创实现，未复制任何第三方原文、语料或脚本。MIT 协议。

## 中文说明

### 什么时候用
- 发版前要写更新说明，手里只有一堆 commit 和工单标题。
- 更新说明写得像内部周报，用户看不懂也不知道要不要升级。

### 硬规则
1. **只写已上线。** 以实际发布清单为准，未合并、被回滚的条目剔除并记入内部附注；灰度中的写明开放范围（如 10% 用户）；上线状态不明的标待确认不进正文，不许把计划写成已交付。
2. **用户语言。** 每条写用户能感知到的变化（能做什么、快了多少、修了什么毛病），不写类名、表名、重构细节；纯内部重构合并成一句或不写，并注明无用户可见变化。
3. **四栏固定。** 新功能、改进、问题修复、已知问题；已知问题写影响范围与临时绕法，不许藏；但未修复安全漏洞、越权缺陷、内部接口路径只记内部附注，禁止写进公开说明。某栏为空写「本版本无」。SDK/API 产品可写接口名。
4. **破坏性变更标红。** 接口变更、数据格式、最低系统版本、需要用户手动操作的，单独成栏并写迁移步骤与截止时间。
5. **数字有出处。** 提速百分比、覆盖范围等数字必须来自实测或发布清单，没测的不写数字，只写定性描述，待实测只记内部附注不进对外正文。

### 输出格式
```markdown
## 版本号与发布日期
## 新功能
## 改进
## 问题修复
## 破坏性变更与迁移（如有）
## 已知问题与绕法
## 内部发版核对附注（发布前删除：未上线剔除项/内部重构/待实测/待补迁移）
```

### 检查脚本
`python3 scripts/check_notes.py <文件>`：查四栏、版本号、内部术语（重构/类名式表述）混入、已知问题栏是否缺失。有问题退出码 1。

### 大陆模型粘贴版提示词（豆包/DeepSeek/Kimi/通义）
```text
把这些提交记录/工单改成版本更新说明：只写已上线内容，未上线剔除并标出；按新功能、改进、问题修复、已知问题四栏写，用户语言写能感知到的变化，不写类名表名和重构细节；破坏性变更用 > **⚠️ 破坏性变更** 强调并紧跟版本号置于最前、单独成栏；迁移步骤/截止没给标待补充不编造写迁移步骤；提速等数字没实测就不写；已知问题写影响和绕法不许藏。材料如下：
```

### 示例
- 坏：「优化了 UserServiceImpl 逻辑，重构缓存层，修复若干 bug。」（内部术语、无用户变化、修复不具体）
- 好：「v2.4.0（12月31日）：新功能——订单可导出 Excel。修复——微信内点支付无反应的问题已修复。已知问题——导出超过 1 万行会超时，绕法是按月分段导出。」


## English
Release notes writer: turn commit logs and ticket piles into user-readable notes — new features, improvements, fixes and known issues; only shipped work listed, internal refactors never dressed as features, breaking changes flagged loudly. Paste into Doubao/DeepSeek/Kimi/Qwen or any SKILL.md agent; offline checker included. Hard rules, output format, paste-in prompt and examples are in the Chinese section above; validate output with `scripts/check_notes.py`.
