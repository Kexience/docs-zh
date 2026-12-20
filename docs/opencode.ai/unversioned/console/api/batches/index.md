---
source_url: https://opencode.ai/docs/console/api/batches/
source_hash: sha256:372ac379ce46c4d877294b0ec7c657bc4a1fb816337f4b67a53f06d9861f105c
translated_at: 2026-12-20T10:22:50+08:00
translation_version: 2
---

# Batch API

Batch API 以折扣价一次性运行大量模型请求，适合你不需要立刻拿到答案的场景。把它们放在一个请求里提交，批处理结束后再统一读取每个结果。大多数批次几分钟内结束，Grok 批次可能要一小时以上，全部都在 24 小时内结束。

```bash
curl -X POST "https://opencode.ai/inference/v1/batches" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "endpoint": "/v1/messages",
    "model": "claude-haiku-5-5",
    "requests": [
      { "custom_id": "greeting", "body": { "max_tokens": 256, "messages": [{ "role": "user", "content": "Say hi" }] } },
      { "custom_id": "farewell", "body": { "max_tokens": 256, "messages": [{ "role": "user", "content": "Say bye" }] } }
    ]
  }'
```

## 认证

批处理使用与 [Inference API](../inference/index.md#authentication)相同的[个人 API key](../index.md#personal-api-keys)和[服务账号 key](../index.md#service-accounts)。key 只能看到自己工作区的批次。

```text
Authorization: Bearer <token>
```

## 端点

| 方法     | 路径                                 | 作用                                      |
| -------- | ------------------------------------ | ----------------------------------------- |
| `POST`   | `/inference/v1/batches`              | [提交批次](#submit-a-batch)。             |
| `GET`    | `/inference/v1/batches/{id}`         | [返回批次](#check-a-batch)及其结果。      |
| `GET`    | `/inference/v1/batches/{id}/results` | [返回一页结果](#read-the-results)。       |
| `GET`    | `/inference/v1/batches`              | [列出工作区的批次](#list-batches)。       |
| `POST`   | `/inference/v1/batches/{id}/cancel`  | [取消批次](#cancel-a-batch)。             |
| `DELETE` | `/inference/v1/batches/{id}`         | [删除已结束的批次](#delete-a-batch)。     |

## 提交批次

一个批次包含一个模型、一种端点格式和一组请求。

| 字段                | 必填 | 取值                                                                                                                  |
| ------------------- | ---- | --------------------------------------------------------------------------------------------------------------------- |
| `endpoint`          | 是   | `/v1/messages`、`/v1/chat/completions`、`/v1/responses`、`/v1/embeddings` 或 `/v1/images/generations`（[图像](#generate-images)）。 |
| `model`             | 是   | 每个请求使用的模型，例如 `claude-haiku-5-5`。                                                                          |
| `requests`          | 是   | 1 到 50,000 个 `{ custom_id, body }` 对象。                                                                            |
| `completion_window` | 否   | `24h`，也是唯一可选值。                                                                                                |

每个 `body` 就是该端点格式下的普通请求，与你直接发给 [Inference API](../inference/index.md#endpoints)时一样。其中的 `model` 可以省略，或设为批次的模型。`stream` 会被忽略。

```json
{
  "custom_id": "summary-42",
  "body": {
    "max_tokens": 1024,
    "system": "Summarize the ticket in one sentence.",
    "messages": [{ "role": "user", "content": "My card was charged twice..." }]
  }
}
```

`custom_id` 用于把结果与请求对应起来。它必须是 1 到 64 个字符，且在批次内唯一。

批次提交后返回 `202`，其 `status` 为 `validating` 或 `in_progress`。

```json
{
  "id": "batch_01KBX9Q8H6T2M4N7P3R5S8V0WZ",
  "object": "batch",
  "endpoint": "/v1/messages",
  "model": "claude-haiku-5-5",
  "completion_window": "24h",
  "status": "in_progress",
  "created_at": 1796385600,
  "finalized_at": null,
  "expires_at": 1796472000,
  "provider": "anthropic",
  "request_counts": { "total": 2, "completed": 0, "failed": 0 },
  "usage": null,
  "results": null,
  "error": null
}
```

每个请求都遵循工作区的模型规则，与单独发送时一致。若批次中有一个请求无法发送，整个批次会被拒绝，返回 `400` 并指明该请求。

### 生成图像

把 `endpoint` 设为 `/v1/images/generations`，即可用图像模型按提示词生成图片，例如 `gemini-nano-banana-2.1` 或 `gpt-image-2.5-sunburst`。每个 `body` 是一个 OpenAI Images API 的生成请求。

```bash
curl -X POST "https://opencode.ai/inference/v1/batches" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "endpoint": "/v1/images/generations",
    "model": "gemini-nano-banana-2.1",
    "requests": [
      { "custom_id": "lighthouse", "body": { "prompt": "A watercolor lighthouse at dawn.", "size": "1024x1024" } }
    ]
  }'
```

无论由哪个 provider 执行，每个结果都以 OpenAI 的 Images 格式返回，图片以 base64 放在 `data[].b64_json` 中。OpenCode 不保存图片，因此没有图片链接。

```json
{
  "custom_id": "lighthouse",
  "response": {
    "created": 1796721826,
    "output_format": "jpeg",
    "data": [{ "b64_json": "/9j/4AAQ..." }],
    "usage": { "input_tokens": 10, "output_tokens": 2118, "total_tokens": 2128 }
  }
}
```

- 图像批次只能按提示词生成。图像编辑（`image`、`images`、`mask`）和 `partial_images` 会返回 `400`。在批次之外生成或编辑图像，请使用 [Images API](https://opencode.ai/docs/console/api/images)。
- 在批次内，`response_format: "url"` 返回 `400`。Images API 也只返回 base64，因此这个 endpoint 上也没有 URL 格式可用。
- Gemini 模型每个请求只生成一张图：发送 `n: 1` 或省略它，每张图单独一个请求。`size` 决定宽高比和分辨率（`1024x1024` 是 1K 的 1:1，`1536x1024` 是 2K 的 3:2），而 `quality`、`background` 等仅 OpenAI 支持的字段会返回 `400`。
- 未返回图片的请求（例如被 Gemini 安全策略拦截）会有一行 `error`，且不计费。
- 图像也可作为输入用在文本批次中：像单独发送时一样放进 `/v1/messages`、`/v1/chat/completions` 或 `/v1/responses` 请求即可。

## 查询批次

`GET /inference/v1/batches/{id}` 返回该批次。轮询它直到 `status` 变为已结束状态。

```bash
curl "https://opencode.ai/inference/v1/batches/batch_01KBX9Q8H6T2M4N7P3R5S8V0WZ" \
  -H "Authorization: Bearer <token>"
```

| 字段             | 含义                                                                     |
| ---------------- | ------------------------------------------------------------------------ |
| `status`         | 批次所处阶段，见[状态](#statuses)。                                      |
| `request_counts` | `total`、`completed` 和 `failed` 的请求数。                              |
| `usage.cost`     | 批次计费的美元金额，在其结果计费后才有值，之前为 `null`。                |
| `provider`       | 执行该批次的 provider，例如 `anthropic`、`openai`、`xai` 或 `google`。   |
| `created_at`     | 批次提交时间，Unix 秒。                                                  |
| `finalized_at`   | 批次结束时间，Unix 秒；运行期间为 `null`。                               |
| `expires_at`     | provider 停止处理该批次的时间，Unix 秒。                                 |
| `error`          | 整个批次失败时为 `{ message }`，否则为 `null`。                          |
| `results`        | 批次结束并计费后为全部结果，之前为 `null`。                              |

批次结束并计费后，`results` 中每个请求一行。每行带有该批次端点格式的 `response`，或一个 `error`。

```json
"results": [
  {
    "custom_id": "greeting",
    "response": {
      "id": "msg_01...",
      "type": "message",
      "role": "assistant",
      "content": [{ "type": "text", "text": "Hi there!" }],
      "usage": { "input_tokens": 9, "output_tokens": 6 }
    }
  },
  {
    "custom_id": "farewell",
    "error": { "code": "cancelled", "message": "The batch was cancelled before this request ran" }
  }
]
```

每个请求都恰好对应一行，包括因批次取消或过期而从未执行的请求。这些行的 `error` 代码为 `cancelled` 或 `expired`，且不计费。

### 状态

| 状态          | 含义                                                       |
| ------------- | ---------------------------------------------------------- |
| `validating`  | provider 正在校验该批次。                                  |
| `in_progress` | 请求正在执行。                                             |
| `finalizing`  | 批次已结束，正在为其结果计费。                             |
| `completed`   | 每个请求都已执行。部分可能仍然失败，需逐行检查。           |
| `failed`      | 整个批次失败，`error` 说明原因。                           |
| `cancelling`  | 批次正在取消。                                             |
| `cancelled`   | 批次已取消。                                               |
| `expired`     | provider 未在 24 小时内完成。                              |

`completed`、`failed`、`cancelled` 和 `expired` 均为已结束状态。

## 读取结果

`GET /inference/v1/batches/{id}/results` 按页返回相同的行。这是更省资源的轮询方式，因为大批次的 `results` 内联数据可能有数 MB。

```bash
curl "https://opencode.ai/inference/v1/batches/batch_01KBX9Q8H6T2M4N7P3R5S8V0WZ/results?limit=500" \
  -H "Authorization: Bearer <token>"
```

| 参数     | 取值                                                   |
| -------- | ------------------------------------------------------ |
| `limit`  | 每页行数，1 到 1,000，默认 500。                       |
| `cursor` | 上一页返回的 `next_cursor`。第一页省略。               |

一页也会在约 4 MiB 之前提前结束。只要 `has_more` 为 `true`，就把 `next_cursor` 作为 `cursor` 传回。

```json
{
  "object": "list",
  "data": [
    {
      "custom_id": "greeting",
      "response": { "type": "message", "content": [{ "type": "text", "text": "Hi there!" }] }
    },
    { "custom_id": "farewell", "response": { "type": "message", "content": [{ "type": "text", "text": "Goodbye!" }] } }
  ],
  "has_more": false,
  "next_cursor": null
}
```

结果就绪之前该端点返回 `409`，因此循环可以在收到 `409` 时持续轮询第一页。

```bash
while true; do
  code=$(curl --silent --output results.json --write-out "%{http_code}" \
    "https://opencode.ai/inference/v1/batches/$BATCH_ID/results" \
    -H "Authorization: Bearer <token>")
  [ "$code" != 409 ] && break
  sleep 60
done
echo "$code"
```

循环在其他任何状态码处停止。`200` 表示 `results.json` 中是第一页，其他状态码表示[错误](#errors)。批次一旦结束（包括整体失败），该端点就返回 `200`；被 provider 在运行前拒绝的批次返回空页。

没有 webhook，因此需要轮询才能知道批次何时结束。

在 [Console](https://opencode.ai/console) 中打开 **日志 › 批次**，即可搜索批次或按状态和 provider 筛选。拥有者和管理员能看到工作区的所有批次；成员只能看到自己的。

打开一个批次后，运行中可选择 **取消批次**，完成后可选择 **下载结果**。选择 **查看请求日志** 会打开已筛选到该批次的 **日志 › 请求**。

## 列出批次

`GET /inference/v1/batches` 按从新到旧返回工作区的批次，不含结果。

```bash
curl "https://opencode.ai/inference/v1/batches?limit=20" \
  -H "Authorization: Bearer <token>"
```

| 参数    | 取值                                       |
| ------- | ------------------------------------------ |
| `limit` | 每页批次数，1 到 100，默认 20。            |
| `after` | 一个批次 ID，返回在它之前提交的批次。      |

响应为 `{ object: "list", data, first_id, last_id, has_more }`。要读下一页，把 `last_id` 作为 `after` 传入。

## 取消批次

`POST /inference/v1/batches/{id}/cancel` 停止正在运行的批次。已经执行的请求照常计费，其余以 `cancelled` 行返回。

```bash
curl -X POST "https://opencode.ai/inference/v1/batches/batch_01KBX9Q8H6T2M4N7P3R5S8V0WZ/cancel" \
  -H "Authorization: Bearer <token>"
```

它返回该批次，状态先变为 `cancelling`，再变为 `cancelled`。对已结束的批次操作返回 `409`。

## 删除批次

`DELETE /inference/v1/batches/{id}` 清除 provider 为已结束批次保留的数据。批次运行期间返回 `409`，请先取消。

```bash
curl -X DELETE "https://opencode.ai/inference/v1/batches/batch_01KBX9Q8H6T2M4N7P3R5S8V0WZ" \
  -H "Authorization: Bearer <token>"
```

```json
{ "id": "batch_01KBX9Q8H6T2M4N7P3R5S8V0WZ", "object": "batch", "deleted": true }
```

## 模型与定价

批处理只能用于 OpenCode 的付费[模型](../models/index.md#pricing)，且该模型在 [models.dev](https://models.dev) 上有批次价格。

| 模型         | 批次价格                                                                       |
| ------------ | ------------------------------------------------------------------------------ |
| Claude       | 模型价格的 50%。                                                               |
| GPT          | 模型价格的 50%。                                                               |
| Gemini       | 模型价格的 50%。部分模型按其 models.dev 条目对缓存输入全价。                   |
| Grok 4.5–4.7 | 模型价格的 80%。                                                               |
| 图像模型     | 模型价格的 50%，适用于 Nano Banana 3、Nano Banana 2.1 和 GPT Image 2.5 Sunburst。 |

- 推理 token 计入输出。
- 没有批次价格的模型会返回 `400`，提示它没有批次价格。
- 免费模型和 [Go](../go/index.md) 模型不能批处理。

## 计费

提交批次时，会从你的[余额](../billing/index.md)中冻结预估费用。每个请求按其输入估算（每张图按 4,784 token 计），再加上它的输出上限。图像生成请求按每张图 16,384 个图像 token 冻结，若模型有单图价格则再加上该价格。

没有输出上限的请求按 8,192 token 计（Chat Completions 为 `max_completion_tokens`，Responses 为 `max_output_tokens`）。需要更长的回答就自行设置上限，冻结额随之增加。Grok 模型的输出上限不含推理，因此 Grok 批次按每个请求输出上限的四倍冻结。

冻结额只是估算：批次结束后，每个结果按实际用量计费，可能多于或少于冻结额。

- 余额或后付费额度不足以覆盖时，返回 `402`，并给出预估值与可用额度。
- 提交时[预算](../budgets/index.md)中必须有足够的额度。
- 批次结束后冻结解除，每个结果按实际用量计费。

每个计费结果会出现在 **日志 › 请求** 中，请求 ID 形如 `<batch id>/<custom_id>`，例如 `batch_01KBX9Q8H6T2M4N7P3R5S8V0WZ/greeting`。

## 限制

| 限制             | 值                         | 超出后    |
| ---------------- | -------------------------- | --------- |
| 每批次请求数     | 50,000                     | `400`     |
| 批次大小         | 64 MiB                     | `413`     |
| 每工作区未结束批次 | 10                       | `429`     |
| `custom_id`      | 1 到 64 字符，批次内唯一   | `400`     |
| 完成时限         | 24 小时                    | `expired` |

以下情况不可用批处理：

- **使用自有 provider key 的模型。** 批处理只运行在 OpenCode 的模型上，因此通过[provider key](../providers/index.md)使用的模型无法批处理，会返回 `400`。
- **有合规义务的工作区**，例如 HIPAA。这类工作区返回 `403`，因为 provider 会保留批次的请求和结果约 30 天，超出零数据保留和 BAA 的范围。

## 数据保留

OpenCode 不保存批次的请求或结果。执行批次的 provider 会保留，OpenCode 每次按需从它那里读取。

| Provider  | 批次保留时长 |
| --------- | ------------ |
| Anthropic | 29 天        |
| OpenAI    | 约 30 天     |
| xAI       | 约 30 天     |
| Gemini    | 约 30 天     |

- 批处理在 provider 侧从不是零数据保留，即使该模型的普通请求支持。
- [删除批次](#delete-a-batch)会移除 provider 的副本。xAI 会保留批次直到过期。

## 错误

错误返回 `{ "error": { "code", "message" } }`，消息中会指明出错的字段。

```json
{ "error": { "code": 400, "message": "requests[3].custom_id must be a string of 1 to 64 characters." } }
```

| 状态  | 含义                                                                                     |
| ----- | ---------------------------------------------------------------------------------------- |
| `400` | 字段无效、`custom_id` 重复、模型无法批处理，或使用了 provider key 的模型。               |
| `401` | 没有凭证，或 key 已过期、已撤销。                                                        |
| `402` | 余额或额度不足以覆盖该批次的预估费用。                                                   |
| `403` | 工作区有合规义务，或 key 的权限不允许调用模型。                                          |
| `404` | 工作区中没有该 ID 的批次。                                                               |
| `409` | 结果尚未就绪、批次已结束（取消时），或仍在运行（删除时）。                               |
| `413` | 批次超过 64 MiB。                                                                        |
| `429` | 工作区已有 10 个未结束批次。                                                             |
| `502` | provider 拒绝了该批次或无法接收。                                                        |
