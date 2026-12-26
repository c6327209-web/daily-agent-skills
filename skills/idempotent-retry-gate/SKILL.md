---
name: idempotent-retry-gate
description: "重试、重投或断线恢复前先过门禁：先核实上一次到底成功没有，再决定要不要再做一次，避免重复付款、重复发信、重复提交、重复下单。给每个有副作用的动作配幂等键、状态账本与回读核实，超时/报错/没回音一律当未知处理、绝不当失败重来。Use before retrying, resubmitting, or resuming any side-effectful action: verify whether the first attempt actually landed before doing it again, so an agent does not accidentally double-charge, double-send, double-submit, or double-order when the gate is followed. Gives every side effect an idempotency key, a state ledger, and read-back verification; a timeout or missing reply means unknown, never failed. Includes an offline checker for action logs. 附离线动作日志检查器。"
license: MIT
compatibility: "Platform-agnostic: Claude Code, Codex, Cursor, Gemini CLI, OpenCode, and any agent that reads SKILL.md. 平台不限：适用于一切读取 SKILL.md 的 agent。Checker needs Python 3.9+ (standard library only), no network."
---

# Idempotent Retry Gate / 重试不重复执行门禁

## 中文说明

### 什么时候用

- agent 要重试一个动作：付款、发邮件/消息、提交表单/作品、下单、发帖、改配置、扣款、退款。
- 上一次调用超时、报错、断线、没收到回音，或 agent 中途崩了、重启了、换了个会话继续。
- 定时任务/批处理重跑，怕把已做完的那批再做一遍。
- 用户说「没成功，再试一次」，但你其实没核实过上一次的结果。

不要用它拦只读动作：查询、搜索、读文件重试多少次都无害。门禁只管**会改变外部世界**的动作：做两次和做一次结果不一样的，都算。

### 核心原则

1. **没回音 ≠ 没成功。** 超时、500、连接断开，只说明你没拿到结果，不说明对方没执行。最贵的重复执行，几乎都来自把「未知」当「失败」。
2. **重试前先回读。** 能查状态的先查：订单列表、已发送箱、提交记录、余额、目标页现状。查到已成功就停，并把证据记下来；查不到、也查不清，才进入下一步。
3. **每个副作用先领一个幂等键。** 同一个意图（同一笔付款、同一封信）重试时复用同一个键；新意图才换新键。平台支持 `Idempotency-Key` 就传，不支持就把键写进备注/标题/外部单号等可回查字段。
4. **先记账，再动手。** 动手前把「意图 + 幂等键 + 目标 + 金额/内容摘要」写进账本（文件/数据库/任务状态），拿到结果再更新状态。崩在中间时，账本就是恢复的依据；没账本的重试全是猜。
5. **宁可停下来问，不可赌一次。** 涉及钱、对外发送、不可撤销动作，且无法核实上次结果时，停并向用户说明「可能已成功、证据是什么、再做一次的代价」，让用户拍板。一次询问比一次重复扣款便宜。

### 动作分类（决定能不能自动重试）

| 类别 | 例子 | 重试规则 |
|---|---|---|
| 只读 | 查询、搜索、读状态 | 随便重试，退避即可 |
| 天然幂等 | 设为某值、覆盖写同一内容、点赞已赞 | 可重试，先确认目标值一致 |
| 带幂等键 | 支持 Idempotency-Key 的支付/API | 同键重试，禁止换键重试同一意图 |
| 可回读核实 | 发信（已发送箱）、下单（订单列表）、提交（记录页） | 先回读，确认没成功才重试 |
| 不可核实且不可撤销 | 无记录的转账、无回执的外部提交 | 不自动重试，停下来问用户 |

分类有重叠时按此优先级判定：先看是否带幂等键，其次能否回读核实，最后才落到不可核实兜底。带键且对方明确返回冲突/已处理（如 409）时，按已成功回读回执，不要误拦成停下问。

并发与崩溃恢复：同一幂等键同一时刻只许一个执行者。动手前先以原子方式占坑（数据库唯一约束、文件锁或带过期时间的租约，把状态从 `planned` 抢占为 `in_flight`）；抢不到就等或停，不要并行双发。重启后先扫账本：`in_flight` 一律先降级为 `unknown` 再回读；账本最后一行若是写一半的残行，丢弃该行并把对应动作按 `unknown` 处理。同一键的 `target`/`amount`/`intent` 与账本不一致时是键复用错误，阻断并换新键重新确认，不许静默覆盖（可用 `payload_hash` 校验，见 references）。

### 重试流程（每次都过一遍）

1. **认意图**：这到底是「同一个意图的重试」还是「一个新意图」？金额、收件人、内容有一项变了，就是新意图，要新键、也要重新确认。
2. **查账本**：这个幂等键/意图之前记过吗？状态是已成功、进行中、未知、还是已确认失败？已成功直接返回原结果，不再执行。
3. **回读核实**（状态为未知/进行中时）：去权威来源查——不是查你自己的日志，是查对方系统的现状。查的时候用幂等键、外部单号、时间窗+金额+对象组合定位，别只凭「列表里没看到」就断定没成功（分页、延迟、筛选都可能藏住它）。
4. **判定**：
   - 已成功 → 记账、报告「已做过，未重复执行」及证据。
   - 已确认失败且无副作用 → 同键重试，次数设上限，间隔退避。
   - 仍未知 → 只读/天然幂等可重试；其余一律停下待确认。等一个核实窗口后只许再回读一次，窗口后仍无证据仍是停下待确认，不是兜底重发的许可。
5. **执行并记账**：带幂等键执行；成功后立刻回读一次确认落点（新订单号、已发送记录、页面状态），把回执写回账本。只拿到「请求已受理」不算完成，状态记为进行中。
6. **报告口径**：说清是「首次执行 / 同键重试第 N 次 / 核实后未重复执行」，附回执标识。不要把重试说成首次，也不要把未知说成失败。

判定参考（可覆盖默认值）：参数错/明确拒单类 4xx 且对方确认未执行 → `failed_clean`；5xx、网络重置、超时、回执缺失 → `unknown`；幂等重放/冲突响应 → 回读原回执后记 `succeeded`。同键重试默认最多 3 次，退避 1s→2s→4s 加随机抖动，限流响应按对方给的等待时间。回读要翻完相关分页或用精确条件查询，并等过对方的最终一致性窗口（默认至少 60 秒或对方文档值）才可判「没找到」；权威源不可用时判定为仍未知，不降级为失败。批量/复合动作拆成子项各记一键（`parent_key` 关联），部分成功只重试失败子项；异步回执/Webhook 到达后先对账再更新状态，已重复执行的用退款/撤回等冲正动作单独记账，不改写历史。账本只记摘要并脱敏，不记完整卡号、证件号与私信全文；定期归档但不删未结清项。

### 红线（命中 → 不重试）

- 上次结果未知、动作不可撤销、又无法回读核实（钱、对外发送优先）。
- 为了「绕过重复拦截」换新幂等键、新账号、新标题重投同一意图——那是把防重复机制当障碍绕，不是重试。
- 账本显示已成功，但因为「用户说没看到」就再做一次：先帮用户定位回执，定位不到再一起核实，不直接重做。
- 批量重跑不带已完成清单：整批重来必然重复已成功的那部分。先按账本过滤，只跑未完成项。
- 重试无上限、无退避：对限流/风控中的服务猛重试，会把一次失败变成封号。

### 账本最小格式

一行一个动作（JSONL 即可），字段见 `references/ledger-schema.md`：

```json
{"key": "pay-2026-001", "intent": "pay", "target": "vendor-x", "amount": 10.0, "state": "unknown", "attempts": 1, "receipt": null, "updated_at": "2026-12-26T10:00:00+08:00"}
```

状态只用五种：`planned`（已记账未动手）、`in_flight`（已发出未确认）、`succeeded`（已回读确认）、`failed_clean`（已确认失败且无副作用）、`unknown`（发过但结果不明）。`unknown` 是最需要小心的状态，不是失败的同义词。

### 离线检查已有动作日志

```bash
python3 scripts/check_action_log.py <actions.jsonl> --format markdown
# try it: python3 scripts/check_action_log.py examples/anomalies.jsonl --format markdown
# examples/valid.jsonl is a clean ledger; examples/anomalies.jsonl deliberately contains a duplicate and a missing key
```

它标出：同一幂等键多次成功（疑似重复执行）、`unknown` 后无核实直接重试、缺幂等键的副作用动作、重试次数超限。检查器给线索不给判决：命中要逐条回读核实，再决定补账、退款/撤回，还是标注误报理由。

### 报告模板（重试被拦或核实后未重做时）

```markdown
## 重试门禁报告
- 结论：✅ 已执行（首次/同键重试第 N 次） / ⏸ 核实后未重复执行 / ⛔ 停下待确认
- 意图与幂等键：<做什么、对谁、多少钱/什么内容；key>
- 上次结果：<已成功/已确认失败/未知；证据来源>
- 本次动作：<执行了什么，或为什么没执行>
- 回执：<订单号/记录链接/回读到的状态>
```

### 边界

- 门禁防的是「重复做」，防不了「第一次就做错」：金额、对象、内容对不对，是执行前确认的事。
- 对方系统本身不支持幂等、也不给回读时，门禁只能把风险变成「停下来问」，不能变没。
- 账本要和动作同寿命：账本丢了，等于所有历史动作都变未知。账本别放临时目录，别只记在对话里。

---

## English

### When to use

- Before an agent retries an action: a payment, an email or message, a form or work submission, an order, a post, a config change, a charge, a refund.
- The previous call timed out, errored, dropped, or never replied — or the agent crashed, restarted, or resumed in a new session.
- A scheduled job or batch is re-run and might redo the part that already finished.
- The user says "it didn't work, try again" but nobody actually verified the first attempt.

Do not use it to block read-only actions: queries, searches, and reads can retry freely. The gate guards only actions that **change the outside world** — anything where doing it twice differs from doing it once.

### Core principles

1. **No reply ≠ no success.** A timeout, a 500, or a dropped connection means you did not get the result, not that the other side did not execute. The most expensive duplicates come from treating "unknown" as "failed".
2. **Read back before retrying.** If state can be checked, check it first: order lists, sent folders, submission records, balances, the target page as it stands. Found it succeeded? Stop, and record the evidence. Only when it cannot be found or cannot be settled do you move on.
3. **Every side effect gets an idempotency key first.** Retries of the same intent (the same payment, the same email) reuse the same key; only a new intent gets a new key. Pass `Idempotency-Key` where supported; otherwise put the key in a checkable field such as a memo, title, or external reference.
4. **Ledger first, act second.** Before acting, write "intent + key + target + amount/content summary" to a ledger (file, database, task state); update it when the result lands. If you crash mid-action, the ledger is what recovery stands on. Retrying without one is guessing.
5. **Ask rather than gamble.** When money, outbound sending, or an irreversible action is involved and the previous result cannot be verified, stop and tell the user "it may already have succeeded, here is the evidence, here is what doing it again costs". One question is cheaper than one double charge.

### Action classes (decide whether auto-retry is allowed)

| Class | Examples | Retry rule |
|---|---|---|
| Read-only | Query, search, read state | Retry freely, with backoff |
| Naturally idempotent | Set to a value, overwrite with identical content, like an already-liked post | May retry; confirm the target value matches |
| Key-supported | Payments/APIs accepting Idempotency-Key | Retry with the same key; never a new key for the same intent |
| Verifiable by read-back | Email (sent folder), orders (order list), submissions (records page) | Read back first; retry only once confirmed absent |
| Unverifiable and irreversible | A transfer with no record, an external submission with no receipt | Never auto-retry; stop and ask the user |

When classes overlap, decide in this priority: key support first, read-back second, unverifiable fallback last. If a keyed action returns an explicit conflict/already-processed response (e.g. 409), read back the original receipt and treat it as succeeded; do not over-block it into stop-and-ask.

Concurrency and crash recovery: only one executor may hold a key at a time. Claim it atomically before acting (unique constraint, file lock, or expiring lease, moving `planned` to `in_flight`); if the claim fails, wait or stop — never run in parallel. After a restart, scan the ledger first: demote every `in_flight` to `unknown` and read back; a torn last ledger line is discarded and its action treated as `unknown`. If the same key arrives with a different `target`/`amount`/`intent`, that is a key-reuse error: block, take a new key, re-confirm (check with `payload_hash`; see references).

### Retry workflow (run every time)

1. **Identify the intent**: is this a retry of the same intent or a new one? Any change to amount, recipient, or content makes it new — new key, fresh confirmation.
2. **Check the ledger**: has this key/intent been recorded? Succeeded, in flight, unknown, or confirmed clean failure? Already succeeded means return the original result without executing.
3. **Read back** (when unknown or in flight): check the authoritative source — the other system's current state, not your own log. Locate it by key, external reference, or time-window + amount + target together; never conclude "absent" from "not in the list I saw" (pagination, delay, and filters all hide records).
4. **Decide**:
   - Succeeded → record it and report "already done, not repeated" with the evidence.
   - Confirmed clean failure → retry with the same key, capped attempts, backoff between them.
   - Still unknown → read-only and naturally idempotent actions may retry; everything else stops for confirmation. Waiting out a verification window permits one more read-back only; still no evidence after the window still means stop, never a fallback re-execution.
5. **Execute and record**: act with the idempotency key; on success, read back once to confirm where it landed (new order id, sent record, page state) and write the receipt to the ledger. "Request accepted" is not done; that state is in flight.
6. **Report honestly**: say whether it was a first execution, same-key retry number N, or verified-and-not-repeated, with the receipt identifier. Never report a retry as a first attempt, or unknown as failed.

Judgement defaults (overridable): a 4xx parameter error or explicit rejection where the other side confirms nothing executed is `failed_clean`; 5xx, connection reset, timeout, or missing receipt is `unknown`; an idempotent-replay/conflict response means read back the original receipt and record `succeeded`. Same-key retries default to at most 3 attempts with 1s→2s→4s backoff plus jitter; rate-limit responses use the wait the other side specifies. Read-back must page through all relevant results or query precisely, and wait out the other side's eventual-consistency window (default at least 60s, or its documented value) before concluding "not found"; if the authoritative source is unavailable the verdict stays unknown, never downgraded to failed. Split batch/compound actions into sub-items with their own keys (linked by `parent_key`) so partial success retries only the failed parts; reconcile late async receipts/webhooks against the ledger before updating state, and record refunds/recalls for true duplicates as separate compensating entries, never by rewriting history. Keep ledger summaries redacted — no full card or ID numbers, no full private message bodies — and archive periodically without dropping unsettled items.

### Red lines (hit → do not retry)

- Previous result unknown, action irreversible, and no read-back available (money and outbound sending first).
- Switching to a new key, account, or title to slip past a duplicate guard for the same intent — that bypasses the protection instead of retrying.
- Ledger says succeeded but "the user can't see it", so you do it again: help locate the receipt first; if it truly cannot be found, verify together — do not just redo it.
- Re-running a whole batch with no done-list: the finished part will be duplicated by construction. Filter by the ledger; run only the unfinished items.
- Unlimited retries with no backoff: hammering a rate-limited or risk-controlled service turns one failure into a ban.

### Minimum ledger format

One action per line (JSONL is enough); fields in `references/ledger-schema.md`:

```json
{"key": "pay-2026-001", "intent": "pay", "target": "vendor-x", "amount": 10.0, "state": "unknown", "attempts": 1, "receipt": null, "updated_at": "2026-12-26T10:00:00+08:00"}
```

Only five states: `planned` (recorded, not yet acted), `in_flight` (sent, unconfirmed), `succeeded` (read-back confirmed), `failed_clean` (confirmed failed with no side effect), `unknown` (sent, result unclear). `unknown` is the state that needs the most care; it is not a synonym for failed.

### Checking an existing action log offline

```bash
python3 scripts/check_action_log.py <actions.jsonl> --format markdown
# try it: python3 scripts/check_action_log.py examples/anomalies.jsonl --format markdown
# examples/valid.jsonl is a clean ledger; examples/anomalies.jsonl deliberately contains a duplicate and a missing key
```

It flags: the same key succeeding more than once (suspected duplicate), a retry straight after `unknown` with no verification, side-effectful actions with no key, and attempts over the cap. The checker gives leads, not verdicts: verify each hit by read-back, then backfill the ledger, refund/recall, or record why it is a false positive.

### Report template (when a retry is blocked or verified-not-repeated)

```markdown
## Retry gate report
- Verdict: ✅ Executed (first time / same-key retry N) / ⏸ Verified, not repeated / ⛔ Stopped, needs confirmation
- Intent and key: <what, to whom, how much/what content; key>
- Previous result: <succeeded / confirmed clean failure / unknown; evidence source>
- This time: <what was executed, or why nothing was>
- Receipt: <order id / record link / read-back state>
```

### Limits

- The gate prevents doing it twice, not doing it wrong the first time: amount, target, and content correctness is a pre-execution confirmation.
- Where the other system supports neither idempotency nor read-back, the gate can only turn the risk into "stop and ask"; it cannot make the risk vanish.
- The ledger must live as long as the actions: lose the ledger and every past action becomes unknown. Keep it out of temp directories and out of chat-only memory.
