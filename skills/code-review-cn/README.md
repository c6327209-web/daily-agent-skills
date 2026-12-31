# 代码审查清单 / Code Review Checklist

> 付费 skill 介绍页 / Paid skill intro — 完整包在 Agensi 商店（$9），本页只有介绍与试用片段，不含全文。

## 中文介绍
付费：代码审查清单，按正确性、安全、并发、性能、可维护性五类逐处审查改动，问题分必须改/建议改/仅讨论三级并带文件行号锚点，只评改动不重写整文件（介绍页，完整包在 Agensi）

## English intro
Paid: code review checklist — correctness, security, concurrency, performance and maintainability checked diff by diff, findings graded must-fix / should-fix / discuss with file-line anchors, reviews the change without rewriting whole files (intro page; full pack on Agensi)

## 试用片段 / Sample
「必须改 order.py:42：循环内逐单查库，订单量大时 N+1 查询；改法是先收集 id 批量查。建议改 order.py:57：变量名 tmp 改为 pending_orders。疑问：order.py:70 吞掉异常是预期降级吗？」
