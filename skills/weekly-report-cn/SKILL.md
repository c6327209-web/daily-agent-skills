---
name: weekly-report-cn
description: "周报去水：把一周流水账改成成果、数据、风险、下周四栏，每项成果带可核对的数字或交付物锚点，没数据就写没数据不编造，附离线检查脚本。适配豆包/DeepSeek/Kimi/通义粘贴使用与任意 SKILL.md agent。 Weekly report de-fluff: turn a week of activity logs into outcomes, numbers, risks and next week; every outcome carries a checkable number or deliverable anchor, missing data is stated not invented. Paste into Doubao/DeepSeek/Kimi/Qwen or any SKILL.md agent; offline checker included."
license: MIT
compatibility: "Platform-agnostic SKILL.md agent, or paste the prompt block into Doubao / DeepSeek / Kimi / Qwen chat. Checker needs Python 3.9+ standard library, no network."
---

# 周报去水 / Weekly Report De-fluff

> 灵感来源：中文办公周报场景的通用实践。本 skill 为原创实现，未复制任何第三方原文、语料或脚本。MIT 协议。

## 中文说明

### 什么时候用
- 周五写周报，只有聊天记录和待办流水，写出来全是「推进了、沟通了」。
- 领导只看结果和风险，不想读过程流水账。

### 硬规则
1. **成果先于过程。** 每条先写结果（交付了什么、变成什么样），过程最多一句；「参加会议、沟通对齐」不是成果，写会议拍了什么板。
2. **数字锚点。** 有数字写数字并注来源口径（本周/累计、统计范围）；没数字写交付物名称或链接；两者都没有的条目降级到「进行中」，不许编百分比。
3. **数据变化写口径。** 必须写明统计窗口、环境（正式/测试/灰度）与样本量；缺任一项写「口径缺失，不作同比/环比」，不许硬算涨跌。纯沟通对齐无产出的，不进成果，进风险或外部依赖栏。
4. **风险单独一栏。** 延期、依赖他人、数据异常如实写，带影响和需要的支持；没有风险写「无」，不许用「持续关注」糊弄。
5. **下周只写可验收项。** 每项有交付物或判定标准，不写「继续跟进」；与本周未完成项对应，未完成的说明原因。
6. **不夸大。** 「大幅提升、显著优化」必须跟数字，否则删形容词只留事实。

### 输出格式
```markdown
## 本周成果（结果+数字/交付物）
## 数据变化（口径注明）
## 风险与需要的支持
## 外部依赖与阻塞
## 下周计划（可验收）
```

### 检查脚本
`python3 scripts/check_weekly.py <文件>`：查四栏是否齐、成果条目是否带数字或交付物标记、是否含空话词（持续关注/继续跟进/大幅提升无数字）。有问题退出码 1。

### 大陆模型粘贴版提示词（豆包/DeepSeek/Kimi/通义）
```text
把我这周的流水记录改成周报，四栏：本周成果、数据变化、风险与需要的支持、下周计划。成果先写结果再写一句过程；每条成果带数字（注口径）或交付物名称，没有就移入进行中不许编百分比；数据变化写统计窗口、环境与样本量，缺口径不作同比环比；纯沟通无产出进外部依赖栏；风险如实写影响和需要的支持；下周每项要可验收，不写继续跟进；大幅提升这类词没数字就删。记录如下：
```

### 示例
- 坏：「本周持续推进项目，与各方充分沟通，效率大幅提升，下周继续跟进。」（无成果、无数字、无风险）
- 好：「成果：支付页改版上线（交付物：v2.3 发布记录），下单转化率 3.1%→3.6%（本周 vs 上周，同口径）。风险：短信通道商续约未签，影响下周验证码发送，需采购周三前确认。」


## English
Weekly report de-fluff: turn a week of activity logs into outcomes, numbers, risks and next week; every outcome carries a checkable number or deliverable anchor, missing data is stated not invented. Paste into Doubao/DeepSeek/Kimi/Qwen or any SKILL.md agent; offline checker included. Hard rules, output format, paste-in prompt and examples are in the Chinese section above; validate output with `scripts/check_weekly.py`.
