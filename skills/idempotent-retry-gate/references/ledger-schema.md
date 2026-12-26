# Ledger schema / 账本字段

One JSON object per line (JSONL). 一行一个动作。

| Field | Required | Meaning |
|---|---|---|
| `key` | yes | Idempotency key for the intent. Same intent, same key, across retries and restarts. 同一意图同一键，跨重试与重启不变。 |
| `intent` | yes | Verb: `pay`, `send_email`, `submit`, `order`, `post`, `refund`, … 动作类型。 |
| `target` | yes | Who/where it acts on. 对象。 |
| `amount` / `summary` | one of | Amount for money actions; short content summary otherwise. 金额或内容摘要，二选一。 |
| `state` | yes | `planned` / `in_flight` / `succeeded` / `failed_clean` / `unknown`. |
| `attempts` | yes | How many times execution was actually attempted. 实际执行次数。 |
| `verified` | no | `true` when a read-back confirmed the state after `unknown`/`in_flight`. 回读核实过才填 true。 |
| `receipt` | no | Order id, message id, record URL, or other proof of landing. 回执标识。 |
| `updated_at` | yes | ISO 8601 with timezone. 带时区的时间。 |
| `payload_hash` | no | Hash of intent+target+amount/summary; same key with a different hash is a key-reuse error. 防键复用错配。 |
| `parent_key` | no | For sub-items of a batch/compound action. 批量拆单的子项关联。 |
| `lease_until` | no | Claim expiry for concurrency control. 并发占坑租约过期时间。 |

## State transitions / 状态流转

```text
planned ──execute──▶ in_flight ──read-back ok──▶ succeeded
   │                    │
   │                    ├──confirmed no side effect──▶ failed_clean ──same-key retry──▶ in_flight
   │                    └──timeout / no reply / crash──▶ unknown ──read-back──▶ succeeded | failed_clean
   └──never executed (cancelled before acting): keep the line, state stays planned, note why
```

Rules / 规则:

- Never move `unknown` straight to a new execution. `unknown` must pass through read-back first.
  `unknown` 不许直接跳到再次执行，必须先回读。
- `succeeded` is terminal for that key. A genuinely new intent gets a new key and a new line.
  `succeeded` 对该键是终态；真新意图用新键、新行。
- Append-only: one new line per state change, never update in place, never delete lines. Current state of a key is its last line in file order (fold by key, latest line wins); earlier lines are the audit trail. A torn final line is discarded and its action treated as `unknown`.
  只追加：每次状态变化一行，不原地改、不删行；某键的当前状态以文件顺序最后一行为准，旧行是审计记录。末行残缺则丢弃该行、对应动作按 `unknown` 处理。
- `examples/valid.jsonl` shows a clean ledger; `examples/anomalies.jsonl` deliberately contains a duplicate success and a missing key for the checker to flag — it is a fixture, not a model ledger.
  `examples/valid.jsonl` 是干净账本；`examples/anomalies.jsonl` 故意含重复成功与缺键供检查器标出，是测试夹具、不是范例账本。
