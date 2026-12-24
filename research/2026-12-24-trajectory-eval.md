# 2026-12-24 调研（第二次试跑）：agent-trajectory-eval

## 结论 / Pick

**agent-trajectory-eval —— 按执行轨迹评估 agent 运行，而不是只看最终回答。**
与已发布的 skill-vetter（安装前安全审查）不重复；「Skills 记录」空间登记为空，
本地已发布仅 skill-vetter 一项，已避重。

## 依据 / Evidence

1. 阿里云 2026 Agent 开发者调研（1906 份有效问卷）：判断 agent 好不好用，
   55% 企业仍靠人工抽查，基于运行轨迹自动评估的只有 6%（核心发现口径不足 8%），
   28% 尚未建立系统性评估体系；任务成功率 ≥90% 的企业仅约一成，16% 从未量化成功率。
   来源：https://aliyun.github.io/ai-agent-handbook/survey/archive/2026-original.html
2. 同调研：用了评估手段的企业中，任务成功率达 70% 以上的比例约为无评估体系
   企业的两倍；已上线并持续迭代的企业达 84%。评估是可靠性分水岭。
3. 2026 年 agent 工程师技能图谱：eval frameworks 是增长最快、招聘方称最难招的
   技能簇；轨迹质量（步数/工具调用/token）、失败分类、回归测试是其核心维度。
   来源：https://aitalentreport.blog/ai-agent-engineer-skill-map/
4. 课程/行业分析一致指出：评估与可观测是最常被跳过、生产团队最需要的技能。
   来源：https://www.cloudthat.com/resources/blog/what-should-an-ai-agent-course-teach-skills-developers-need-in-2026

## 为什么不是别的 / Why not the alternatives

- 长期记忆检索（54% 抱怨检索不准）：同样刚需，留作后续选题，避免一天贪多。
- 多模型路由与成本治理（63% 企业最想补齐）：更偏网关产品形态，不适合单个
  SKILL.md 交付；其成本预算部分已吸收进本 skill 的预算检查。

## 交付 / Deliverable

- `skills/agent-trajectory-eval/SKILL.md`：中英文双语描述与正文，平台不限；
  结果/过程分开判、先定标准再看轨迹、失败分类、发现转回归资产。
- `skills/agent-trajectory-eval/scripts/eval_trajectory.py`：纯标准库离线分析器，
  只读、不联网、不执行轨迹内容；查重复调用/疑似死循环、错误恢复、步数/成本/
  耗时预算、必做/禁做工具，输出 markdown/json 与通过/警告/不通过。
- `skills/agent-trajectory-eval/references/rubric.md`：六维 0/1/2 量规、
  pass@k 与 pass^k 区别、发现类别→回归落地对照表。
- `skills/agent-trajectory-eval/examples/sample-trace.jsonl`：含一次错误恢复的示例轨迹。
- 自检：示例轨迹判 ✅ 通过（1 错误已恢复）；构造的死循环+禁做动作轨迹判
  ⛔ 不通过，退出码 1。

## 仓库说明 / Repository note

按更新后的规则，本 skill 与 skill-vetter 一并提交到专门的 skills 仓库
`daily-agent-skills`，不再放进 make.fun 参赛仓库，以免影响参赛检查；
提交后登记进「Skills 记录」空间。

## Gemini 审查 / Gemini review

- 方式：Gemini 网页版（账号 chs）上传 SKILL.md + eval_trajectory.py；
  模式选择器仅「自动」可用（更高档带锁、需付费，未升级），实际用「自动」。
  对话：https://gemini.google.com/app/65c96bc7fcf37770
- 评分：5.5/10。肯定双语、证据优先、失败分类与零依赖离线脚本；批评量规锚点
  不在正文（其未看到 references/rubric.md 与 examples/，该部分属上传范围所致）、
  循环规则误判合法轮询且漏交替循环、字段别名不兼容、无 token 预算、脚本红线
  覆盖易被误信、脱敏只有口头倡议。
- 已按审查完善：SKILL.md 内联 0/1/2 锚点与结论映射（红线一票否决、无红线时
  任一项 0 分或总分 <8/12 为警告）；脚本加交替循环检测（A→B 三轮，示例轨迹
  的正常恢复模式不误报）、`--loop-fail-threshold`、`--max-tokens`、字段别名
  归一化（name/arguments/usage.total_tokens）、error 字符串归一化、bool 排除、
  64MiB 文件上限、末步报错标记，输出明示脚本不查伪造成功/注入/参数级禁做；
  脱敏补字段黑名单与只读核对。恢复切片经复核原本无偏移，仍改为 0-based 写法。
- 自检更新：示例轨迹 ✅ 通过；死循环+禁做 ⛔；交替循环 ⚠️。
