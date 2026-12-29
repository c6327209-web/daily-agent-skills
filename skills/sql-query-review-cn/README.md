# SQL 查询审查 / SQL Query Review

> 付费 skill 介绍页 / Paid skill intro — 完整包在 Agensi 商店（$9），本页只有介绍与试用片段，不含全文。

## 中文介绍
付费：SQL 查询审查，全表扫描、JOIN 膨胀、NULL 陷阱、时区与无 WHERE 更新删除逐项查，给改写与验证查询，不直接执行（介绍页，完整包在 Agensi）

## English intro
Paid: SQL query review — full scans, join blow-ups, NULL traps, timezone and unguarded UPDATE/DELETE checked item by item, with rewrites and verification queries; never executes for you (intro page; full pack on Agensi)

## 试用片段 / Sample
「高危：删除前先 SELECT COUNT(*) 同条件核行数并备份；性能：DATE(created_at) 阻止索引，改 created_at>='2026-12-01' AND created_at<'2026-12-02'，验证两版行数一致后再删。」
