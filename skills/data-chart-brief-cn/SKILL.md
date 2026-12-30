---
name: data-chart-brief-cn
description: "图表解读简报：看懂一张数据图先核口径再下结论——指标定义、时间窗、样本与分母、异常点与可能原因、不能得出的结论，数字只引用图上有的不外推，附离线检查脚本。适配豆包/DeepSeek/Kimi/通义粘贴使用与任意 SKILL.md agent。 Data chart brief: read a chart by checking definitions before conclusions — metric definition, time window, sample and denominator, anomalies with candidate causes, and conclusions the chart cannot support; numbers only from the chart, no extrapolation. Paste into Doubao/DeepSeek/Kimi/Qwen or any SKILL.md agent; offline checker included."
license: MIT
compatibility: "Platform-agnostic SKILL.md agent, or paste the prompt block into Doubao / DeepSeek / Kimi / Qwen chat. Checker needs Python 3.9+ standard library, no network."
---

# 图表解读简报 / Data Chart Brief

> 灵感来源：数据分析口径核查的通用实践。本 skill 为原创实现，未复制任何第三方原文、语料或脚本。MIT 协议。

## 中文说明

### 什么时候用
- 拿到一张趋势图/柱状图要汇报，怕读错口径被问住。
- AI 给的图表解读听起来很顺，但数字对不上。

### 硬规则
1. **先口径后结论。** 先写指标定义、时间窗、统计范围、样本量与分母；口径不明标「口径未知」并列出要问的问题，不许先下结论。
2. **数字分三类标注。** 直标值、坐标轴估读（须带「约」）、图内计算衍生值（须附计算方式）；每个数字注明图例/坐标/类目位置；禁止趋势外推与补外部行业均值。
3. **异常点单独标。** 峰值/谷值/断点逐个写日期与数值，可能原因分已验证与猜测两档，猜测标「待核」。
4. **相关不等于因果。** 两条线同涨只写同步变化；要写因果必须有对照或实验依据，没有就写「不能由本图得出」。
5. **读数存疑熔断。** 图例模糊、无数据标签、多线重叠、刻度不清时严禁硬报数值，标「图面读数存疑，请核对原始数据表」；发公有云前遮挡公司名、客户名、绝对营收额。**坐标轴检查。** 纵轴是否截断、双轴是否误导、单位与百分比基数是否一致，命中直接指出视觉夸大程度。

### 输出格式
```markdown
## 口径（指标/时间窗/样本/分母，未知标未知）
## 图上事实（数字+位置）
## 异常点与待核原因
## 不能得出的结论
## 一句话汇报版（核心口径任一未知时强制写：暂不可下结论，图面仅显示…，需先确认…口径）
```

### 检查脚本
`python3 scripts/check_chart.py <文件>`：查口径/异常/不能得出栏、因果词（导致/因为/所以）是否无依据出现、数字是否带位置。有问题退出码 1。

### 大陆模型粘贴版提示词（豆包/DeepSeek/Kimi/通义）
```text
帮我解读这张数据图：先写口径（指标定义、时间窗、样本、分母，不明标未知并列要问的问题），再列图上事实（数字注明哪条线哪个点，图上没有的不外推），异常点逐个标日期数值、原因分已验证和待核猜测，最后写不能得出的结论和一句话汇报版。相关不许写成因果，纵轴截断/双轴误导要指出。图如下：
```

### 示例
- 坏：「销量大涨，说明新活动效果显著，应该加大投入。」（无口径、无数字、相关当因果）
- 好：「口径：日订单量，12月1-29日，全渠道（分母未知待问）。事实：12日峰值 1,840 单（蓝线最高点），其余日均约 1,200。异常：12日与大促日重合，原因待核。不能得出：活动带来增量（无对照组）。」


## English
Data chart brief: read a chart by checking definitions before conclusions — metric definition, time window, sample and denominator, anomalies with candidate causes, and conclusions the chart cannot support; numbers only from the chart, no extrapolation. Paste into Doubao/DeepSeek/Kimi/Qwen or any SKILL.md agent; offline checker included. Hard rules, output format, paste-in prompt and examples are in the Chinese section above; validate output with `scripts/check_chart.py`.
