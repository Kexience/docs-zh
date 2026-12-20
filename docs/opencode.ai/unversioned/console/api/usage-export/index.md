---
source_url: https://opencode.ai/docs/console/api/usage-export
source_hash: sha256:4df2f5b8c95ea2a73924cfbc2860c6bf2fe0e4359d11c0c5900fe07b39957591
translated_at: 2026-12-20T10:22:50+08:00
translation_version: 3
---

# 用量导出 API

`GET https://opencode.ai/console/api/v2/usage/export` 以 CSV 形式返回工作区的用量，每个 UTC 日期、成员或服务账号、provider 和模型的组合占一行。若要改为下载单个人的用量，请在 Console 打开其[成员页面](../../members/index.md#member-details)并点击 **Export usage**。

```bash
curl --fail-with-body "https://opencode.ai/console/api/v2/usage/export?range=30d" \
  --header "Authorization: Bearer ***" \
  --output usage-30d.csv
```

## 身份验证

把 [API key](../index.md#api-keys)作为 bearer token 发送。key 导出的是它所创建的工作区。

```text
Authorization: Bearer ***
```

该 key 需要 **Usage › Read** 权限。拥有 **完全访问** 或 **只读** 的 key 具备此权限。**自定义** key 需要：

```text
Permissions: Custom
Usage:       Read
```

定时导出请使用[服务账号 key](../index.md#service-accounts)，或所有者、管理员的[个人 API key](../index.md#personal-api-keys)。成员无法读取工作区用量，因此他们的 key 会返回 `403`。

## 请求

| 参数      | 必需 | 取值                                                                                                                  |
| --------- | ---- | --------------------------------------------------------------------------------------------------------------------- |
| `range`   | 是   | `7d`、`30d` 或 `90d`。                                                                                                |
| `user_id` | 否   | 成员 ID（`user_...`）或服务账号 ID（`svcacct_...`）。只返回该成员或服务账号的行。                                     |

`range` 按 UTC 日期计算，并包含今天，因此 `7d` 是今天及之前六天。今天的行会一直增长到 UTC 午夜。

要导出一个服务账号的用量，请从先前导出的 `user_id` 列中取出它的 ID：

```bash
curl --fail-with-body "https://opencode.ai/console/api/v2/usage/export?range=7d&user_id=svcacct_01JD8Z4Q2W7N3K5M6P9R0S1T2V" \
  --header "Authorization: Bearer ***"
```

不在该工作区中的 ID 只会返回表头行。

## 响应

请求成功会返回 `200` 和 `Content-Type: text/csv; charset=utf-8`。第一行是表头，随后是数据行，最新的日期在前。

```csv
day,user_type,user_id,user_name,provider,model,requests,input_tokens,output_tokens,cache_read_tokens,cache_write_5m_tokens,cache_write_1h_tokens,cost_micro_cents,cost_usd
2026-11-24,service_account,svcacct_01JD8Z4Q2W7N3K5M6P9R0S1T2V,CI Pipeline,opencode,claude-sonnet-5-5,412,1830211,96402,5120330,210044,0,1512334800,15.123348
2026-11-24,member,user_01JC2X7Y8Z9A0B1C2D3E4F5G6H,ada@example.com,opencode,claude-haiku-5-5,57,402118,31877,880012,0,0,214500000,2.145
2026-11-23,member,user_01JC2X7Y8Z9A0B1C2D3E4F5G6H,ada@example.com,opencode,claude-sonnet-5-5,96,711560,48210,2204118,61022,0,587000000,5.87
```

- 每行以 `\r\n` 结尾。
- 没有用量的日期没有数据行。
- 响应是一个下载（`Content-Disposition: attachment; filename="usage-30d.csv"`），并且从不缓存（`Cache-Control: private, no-store`）。
- 以 `=`、`+`、`-` 或 `@` 开头的文本单元格会加上前缀 `'`，以免电子表格把它当作公式执行。

### 列

| 列                      | 含义                                                                                                          |
| ----------------------- | ------------------------------------------------------------------------------------------------------------- |
| `day`                   | UTC 日期，格式为 `YYYY-MM-DD`。                                                                               |
| `user_type`             | `member` 或 `service_account`。                                                                               |
| `user_id`               | 成员或服务账号的 ID。                                                                                         |
| `user_name`             | 成员的邮箱，或服务账号的名称。可能为空。                                                                      |
| `provider`              | 处理请求的 provider，例如 [OpenCode 模型](../../models/index.md)的 `opencode`。                               |
| `model`                 | 模型 ID。                                                                                                     |
| `requests`              | 请求数。                                                                                                      |
| `input_tokens`          | 输入 tokens。                                                                                                 |
| `output_tokens`         | 输出 tokens。                                                                                                 |
| `cache_read_tokens`     | 从提示词缓存读取的 tokens。                                                                                   |
| `cache_write_5m_tokens` | 写入提示词缓存、有效期为 5 分钟的 tokens。                                                                    |
| `cache_write_1h_tokens` | 写入提示词缓存、有效期为 1 小时的 tokens。                                                                    |
| `cost_micro_cents`      | 以整数微分为单位的费用。1 美元等于 `100000000`。                                                              |
| `cost_usd`              | 同样的费用以美元表示，为至少两位小数的精确十进制数，例如 `2.145` 或 `0.00`。                                  |

### 包含的内容

- 工作区成员和服务账号发出的每个模型请求。
- 对免费模型的请求，以及成员通过自己的 Claude Code、Codex 或 OpenCode 订阅发出的请求，都会计入，其 tokens 费用为零。
- [Web 搜索](../../websearch/index.md)和其他托管服务不包含在内。
- 总计可能比新请求晚约一分钟。

## 限制

- 一次导出最多覆盖 90 天。要保留更长的历史，请按计划保存文件。
- 请求计入 Console API 每账号每分钟 300 次的限制，并与其他端点共享。个人 API key 计入其所属成员。

## 错误

| 状态  | 含义                                                                                                  |
| ----- | ----------------------------------------------------------------------------------------------------- |
| `400` | `range` 缺失或不是 `7d`、`30d`、`90d`，或 `user_id` 不是成员或服务账号 ID。                           |
| `401` | 没有凭证，或 key 已过期或被吊销。                                                                     |
| `403` | key 没有 **Usage › Read**，或它属于不是所有者或管理员的成员。                                         |
| `429` | 超出速率限制。请按 `Retry-After` 响应头中的秒数重试。                                                 |
| `503` | 每日总计尚不可用。请稍后重试。                                                                        |
