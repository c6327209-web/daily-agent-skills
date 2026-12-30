# API 设计审查 / API Design Review

> 付费 skill 介绍页 / Paid skill intro — 完整包在 Agensi 商店（$9），本页只有介绍与试用片段，不含全文。

## 中文介绍
付费：API 设计审查，资源命名、分页上限、错误码与错误体、幂等与重试、版本与兼容、鉴权与限流逐项查，给改法与兼容迁移路径（介绍页，完整包在 Agensi）

## English intro
Paid: API design review — resource naming, pagination caps, error codes and bodies, idempotency and retries, versioning and compatibility, auth and rate limits checked item by item, with fixes and migration paths (intro page; full pack on Agensi)

## 试用片段 / Sample
「GET /users?cursor=&limit=50（上限 100，id 游标稳定排序）；POST /payments 带 Idempotency-Key，重复请求返回同一结果；错误体 {code,message,request_id}，业务错误 4xx 系统错误 5xx。」
