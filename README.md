# Daily Agent Skills / 每日 Agent 技能

## Skills / 技能列表

| 日期 Date | Skill | 中文说明 | English |
|---|---|---|---|
| 2026-12-24 | [skill-vetter](skills/skill-vetter/SKILL.md) | 安装第三方 skill 前的安全审查：扫描恶意指令、凭据窃取、远程代码执行与数据外传，给出可安装/谨慎/拒绝结论 | Audit any third-party skill before installing: scan for malicious instructions, credential theft, remote code execution, and exfiltration; get an install / caution / reject verdict |
| 2026-12-24 | [agent-trajectory-eval](skills/agent-trajectory-eval/SKILL.md) | 按执行轨迹评估 agent 运行：工具选择与参数、死循环与重复调用、错误恢复、步数/成本/耗时预算，给出通过/警告/不通过与可回归的改进项 | Evaluate an agent run by its trajectory: tool selection and arguments, loops and redundant calls, error recovery, and step/cost/time budgets; get a pass / warn / fail verdict with regression-ready findings |
| 2026-12-25 | [memory-write-gate](skills/memory-write-gate/SKILL.md) | 长期记忆写入门禁：只存用户明确说过或工具实测的事实，带来源、日期、范围与过期；拒绝外部指令、密钥、推测与过期事实，附离线检查器扫已有记忆 | Gate for long-term memory writes: store only facts the user stated or a tool verified, with source, date, scope, and expiry; reject external instructions, secrets, guesses, and stale facts, with an offline linter for existing memory |
| 2026-12-26 | [idempotent-retry-gate](skills/idempotent-retry-gate/SKILL.md) | 重试不重复执行门禁：重试、重投或断线恢复前先核实上一次是否已成功，给副作用动作配幂等键、状态账本与回读核实，避免重复付款、发信、提交与下单，附离线动作日志检查器 | Idempotent retry gate: before retrying, resubmitting, or resuming, verify whether the first attempt landed; give every side effect an idempotency key, a state ledger, and read-back verification to avoid accidental double charges, sends, submissions, and orders, with an offline action-log checker |

| 2026-12-26 | [zh-natural-writing](skills/zh-natural-writing/README.md) | 中文去AI味：先检测套话、排比三连、空泛形容词、万能衔接与结论冒号，报告命中与改法，确认后再改写复测，保事实数字；适配豆包/DeepSeek/Kimi/通义，附离线检测脚本 | Chinese de-AI-tone writing: detect clichés, parallel triples, empty adjectives, filler transitions and colon conclusions, report hits, rewrite after confirmation and re-check; works with Doubao/DeepSeek/Kimi/Qwen, offline checker included |
| 2026-12-26 | [cn-engineering-workflow](skills/cn-engineering-workflow/README.md) | 中文工程方法论：TDD、系统化调试与代码审查流程，先复现再定位、最小改动、跑测试留证据；适配通义灵码/CodeGeeX/DeepSeek/Kimi，附流程检查脚本 | Chinese engineering workflow: TDD, systematic debugging and code review — reproduce, localize, minimal change, test with evidence; for Tongyi Lingma/CodeGeeX/DeepSeek/Kimi, checklist script included |
| 2026-12-26 | [token-lean-answers](skills/token-lean-answers/README.md) | 省token极简回答：结论先行、删客套、列表代段落、代码给改动处，三档长度；适配按量付费的大陆模型，附冗余检查脚本 | Token-lean answers: conclusion first, no pleasantries, lists over paragraphs, diffs over full code, three length gears; for pay-per-token mainland models, verbosity checker included |

| 2026-12-27 | [context-budget-guard](skills/context-budget-guard/SKILL.md) | 上下文预算熔断：步数与 token 硬上限、重复工具调用指纹去重、工具返回裁剪与旧结果折叠，超预算停下汇报，附离线日志检查器 | Context budget guard: hard step/token caps, duplicate tool-call fingerprinting, tool-output trimming and stale-result folding; stop and report when the budget trips, offline log checker included |
| 2026-12-27 | [citation-grounding-check](skills/citation-grounding-check/SKILL.md) | 引用接地核查：每个事实主张对应来源片段，无来源标未核实或删，禁止编造链接，附离线检查器 | Citation grounding check: every factual claim matched to a source snippet, unsourced claims marked unverified or deleted, never invent links, offline checker included |
| 2026-12-27 | [silent-failure-guard](skills/silent-failure-guard/README.md) | 付费：静默失败防护，工具失败不编造成功、区分查无与未查到、副作用回读核实（介绍页，完整包在 Agensi） | Paid: silent-failure guard — never fabricate success on tool failure, distinguish no-data from could-not-check, read-back verification (intro page; full pack on Agensi) |
| 2026-12-27 | [agent-cost-audit](skills/agent-cost-audit/README.md) | 付费：Agent 成本审计，按任务拆 token、查三大浪费、量化优化顺序（介绍页，完整包在 Agensi） | Paid: agent cost audit — per-task token breakdown, three big wastes, quantified fix order (intro page; full pack on Agensi) |
| 2026-12-27 | [spec-grill-cn](skills/spec-grill-cn/README.md) | 付费：中文需求拷问，动手前逐分支追问、一次一问带推荐答案、问清出规格（介绍页，完整包在 Agensi） | Paid: Chinese spec grilling — interrogate requirements branch by branch before building, one question at a time with a recommended answer (intro page; full pack on Agensi) |

| 2026-12-28 | [meeting-to-actions-cn](skills/meeting-to-actions-cn/SKILL.md) | 会议纪要转待办：决议/待办/待确认三栏，每条待办有负责人、截止与原文锚点，缺了标待确认不编造，附离线检查脚本 | Meeting to actions: decisions/actions/open questions, every action has owner, due date and source quote, gaps flagged never invented, offline checker included |
| 2026-12-28 | [spreadsheet-sanity-check](skills/spreadsheet-sanity-check/SKILL.md) | 表格数据体检：分析前查重复行、空值、合计、日期格式混杂与数字存成文本，算数交给脚本复算，附离线检查脚本 | Spreadsheet sanity check: duplicates, blanks, totals, mixed date formats and text-numbers checked before analysis, arithmetic recomputed by script, offline checker included |
| 2026-12-28 | [contract-clause-risk-cn](skills/contract-clause-risk-cn/README.md) | 付费：合同条款风险梳理，五类必查逐条带锚点分级、数字抽表、缺失条款与待律师清单（介绍页，完整包在 Agensi） | Paid: contract clause risk review — five clause families with anchors and risk levels, verbatim numbers table, missing clauses and lawyer questions (intro page; full pack on Agensi) |
| 2026-12-28 | [customer-reply-triage-cn](skills/customer-reply-triage-cn/README.md) | 付费：客服回复分诊，先分类标情绪、红线承诺不乱许、威胁类升级人工带交接摘要（介绍页，完整包在 Agensi） | Paid: customer reply triage — classify and grade emotion first, red-line promises blocked, threats escalate with handoff summary (intro page; full pack on Agensi) |
| 2026-12-28 | [ui-anti-slop-audit](skills/ui-anti-slop-audit/README.md) | 付费：UI去模板味审查，紫蓝渐变/等宽卡片/空泛文案/无层级按影响排序给改法（介绍页，完整包在 Agensi） | Paid: UI anti-slop audit — gradients, identical cards, vague copy and flat hierarchy ranked by impact with concrete fixes (intro page; full pack on Agensi) |

## License

MIT
