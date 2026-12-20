---
source_url: https://opencode.ai/docs/console/api/budget-policies/
source_hash: sha256:5717523a3fdf941bda6abee2c5305c9551f587d61753c8be9d4959a4f0287808
translated_at: 2026-12-20T10:22:50+08:00
translation_version: 2
---

# 预算策略 API

一条预算策略把一组受众与适用于它的消费上限配在一起。`GET` 和 `POST` 使用同一路径，`PUT` 和 `DELETE` 接收策略 ID，因此脚本无需打开 Console 就能设置消费限额。

```bash
curl --fail-with-body "https://opencode.ai/console/api/v2/budget-policies" \
  --header "Authorization: Bearer ***"
```

| 方法     | 路径                           | 所需权限范围    | 作用                                     |
| -------- | ------------------------------ | --------------- | ---------------------------------------- |
| `GET`    | `/api/v2/budget-policies`      | `budgets:read`  | [列出预算策略](#list-budget-policies)。  |
| `POST`   | `/api/v2/budget-policies`      | `budgets:write` | [创建策略](#create-a-policy)。           |
| `PUT`    | `/api/v2/budget-policies/{id}` | `budgets:write` | [替换策略的预算](#replace-budgets)。     |
| `DELETE` | `/api/v2/budget-policies/{id}` | `budgets:write` | [删除策略或其预算](#delete-a-policy)。   |

## 认证

把 [API key](../index.md#api-keys) 作为 bearer token 发送。key 在创建它的工作区中生效。

```text
Authorization: Bearer ***
```

列出需要 **Spend limits › Read**（`budgets:read`）。创建、替换和删除需要 **Spend limits › Write**（`budgets:write`），其中已包含读取权限。

| 权限         | 包含的范围                                              |
| ------------ | ------------------------------------------------------- |
| **完全访问** | `budgets:read` 和 `budgets:write`                       |
| **自定义**   | **Spend limits** 设为 **Read** 或 **Write**              |
| **仅模型**   | 两个范围都没有，因此这里的每个请求都返回 `403`          |

**完全访问** 包含 **Spend limits › Write**，这与 [Management API](../management/index.md)中的成员写操作不同。

这些端点接受[服务账号 key](../index.md#service-accounts)，或拥有者、管理员的[个人 API key](../index.md#personal-api-keys) 或浏览器会话，且需具备所需的预算范围。普通成员的 key 返回 `403`。

## 仅限预算

本 API 只修改预算规则，而一条策略也可以包含其他类型的规则。替换会保留它们，并在旁边写入你发送的预算，因此携带任何其他类型规则的草稿会返回 `403`。含非预算规则的策略也无法在此更换受众，同样返回 `403`。

服务账号 key 不能创建、更新或删除受众覆盖其自身服务账号的策略，包括任何 `workspace` 策略。Console 会同时校验已保存的受众和你发送的受众，因此缩小受众也无法绕过。

## 受众

一条策略只对一个受众生效，每个受众在工作区中只有一条策略。`audience.mode` 决定它覆盖谁。

| `mode`                    | 其他字段            | 覆盖范围                                     |
| ------------------------- | ------------------- | -------------------------------------------- |
| `workspace`               | 无                  | 所有成员和服务账号，合并为一个预算。         |
| `everyone`                | 无                  | 所有成员。服务账号永不被覆盖。               |
| `only`                    | `tags`              | 带有任一标签的成员。                         |
| `except`                  | `tags`              | 除带有任一标签者之外的所有成员。             |
| `members`                 | `userIDs`           | 你指定的成员。                               |
| `except-members`          | `userIDs`           | 除你指定者之外的所有成员。                   |
| `all-service-accounts`    | 无                  | 所有服务账号。                               |
| `service-accounts`        | `serviceAccountIDs` | 你指定的服务账号。                           |
| `except-service-accounts` | `serviceAccountIDs` | 除你指定者之外的所有服务账号。               |

`tags` 包含 1 到 200 个唯一标签，每个 1 到 32 个字符，只能是小写字母、数字、`_` 和 `-`，并以字母或数字开头。`userIDs` 和 `serviceAccountIDs` 包含 1 到 500 个唯一 ID。

```json
{ "mode": "only", "tags": ["platform", "contractors"] }
```

覆盖整个工作区的策略要求每条规则都使用 `"scope": "combined"`，因为其成员和服务账号共用同一个上限。

## 预算规则

规则的 `kind` 为 `budget`。其余字段说明它允许多少、统计哪些消费。一条策略包含 1 到 20 条规则。`rules` 为空数组返回 `400`；要移除所有预算请用 `DELETE`。含非预算规则的策略中，那些规则也计入 20 条。

| 字段           | 必填 | 取值                                                                                                 |
| -------------- | ---- | ---------------------------------------------------------------------------------------------------- |
| `kind`         | 是   | `budget`。                                                                                           |
| `limitDollars` | 是   | 以美元计的上限，`0` 或更大，最多两位小数。`0` 上限会阻止所有符合条件的消费。                        |
| `period`       | 是   | `month` 或 `day`。按 UTC 自然月或自然日统计，进入下一个周期时重置。                                  |
| `scope`        | 是   | `each` 为每位成员或服务账号各设上限，`combined` 为整个受众共用一个上限。                             |
| `per`          | 否   | `set`（默认）对匹配到的消费整体设上限；`model` 让每个匹配的模型各自设上限。                          |
| `selector`     | 是   | 统计哪些消费，见下文。                                                                               |
| `id`           | 否   | 已有规则的 ID，用于修改该规则而不是新增。                                                            |
| `note`         | 否   | 规则存在的原因，最多 500 字符。                                                                      |
| `endsAt`       | 否   | 规则停止生效的时间，ISO 8601 日期或时刻。仅日期表示该 UTC 自然日结束前都有效。                       |

结束日期必须在将来。备注和结束日期目前并非所有工作区都可用；在不支持的工作区发送任一项会返回 `400`。

`selector` 限定预算统计的范围。选择器为空时，`per` 为 `set` 则覆盖所有消费，为 `model` 则为每个模型单独设上限。其所有字段同时生效：模型必须匹配你设置的每个字段。

| 字段                  | 必填 | 取值                                                                    |
| --------------------- | ---- | ----------------------------------------------------------------------- |
| `includeUnknownPrice` | 是   | 设置 `inputPriceAtLeast` 时，未知价格的模型是否计入。                    |
| `vendors`             | 否   | 1 到 50 个 vendor ID，例如 `anthropic` 或 `openai`。                     |
| `inputPriceAtLeast`   | 否   | 以每百万输入 token 计的美元价格。低于该价格的模型不计入。                |
| `models`              | 否   | 工作区提供的 1 到 1000 个模型，每个含 `connectionID` 和 `modelID`。      |

单个模型的日上限：

```json
{
  "kind": "budget",
  "limitDollars": 25,
  "period": "day",
  "scope": "combined",
  "per": "model",
  "selector": {
    "includeUnknownPrice": false,
    "models": [{ "connectionID": "conn_01JD8Z4Q2W7N3K5M6P9R0S1T2V", "modelID": "claude-sonnet-5-5" }]
  }
}
```

## 列出预算策略

`GET https://opencode.ai/console/api/v2/budget-policies` 返回所有至少含一条预算规则的策略，按创建顺序排列。需要 `budgets:read`。

```bash
curl --fail-with-body "https://opencode.ai/console/api/v2/budget-policies" \
  --header "Authorization: Bearer ***"
```

```json
[
  {
    "id": "policy_9f2b1c44-7a3e-4f5d-8b6e-1c2d3e4f5a6b",
    "audience": { "mode": "only", "tags": ["platform"] },
    "rules": [
      {
        "id": "rule_4d7c2a90-1b2e-4c5f-9a8d-0e1f2a3b4c5d",
        "kind": "budget",
        "limitDollars": 250,
        "period": "month",
        "scope": "each",
        "per": "set",
        "selector": { "includeUnknownPrice": false }
      }
    ],
    "createdAt": "2026-12-11T09:14:02.881Z",
    "updatedAt": "2026-12-11T09:14:02.881Z"
  }
]
```

每条策略只列出其预算规则。同时含模型、工具或其他规则的策略在此处只显示预算规则，没有任何预算的策略完全不出现。响应中 `createdAt` 和 `updatedAt` 为 ISO 8601 时刻，规则仅在设置了 `note`、`endsAt` 时才带上它们。已过 `endsAt` 的规则仍会出现在这里。

## 创建策略

`POST https://opencode.ai/console/api/v2/budget-policies` 为尚无策略的受众创建策略，并以 `200` 返回。需要 `budgets:write`。

```bash
curl --fail-with-body --request POST "https://opencode.ai/console/api/v2/budget-policies" \
  --header "Authorization: Bearer ***" \
  --header "Content-Type: application/json" \
  --data '{
    "audience": { "mode": "only", "tags": ["platform"] },
    "rules": [
      {
        "kind": "budget",
        "limitDollars": 250,
        "period": "month",
        "scope": "each",
        "per": "set",
        "selector": { "includeUnknownPrice": false }
      }
    ]
  }'
```

```json
{
  "id": "policy_9f2b1c44-7a3e-4f5d-8b6e-1c2d3e4f5a6b",
  "audience": { "mode": "only", "tags": ["platform"] },
  "rules": [
    {
      "id": "rule_4d7c2a90-1b2e-4c5f-9a8d-0e1f2a3b4c5d",
      "kind": "budget",
      "limitDollars": 250,
      "period": "month",
      "scope": "each",
      "per": "set",
      "selector": { "includeUnknownPrice": false }
    }
  ],
  "createdAt": "2026-12-11T09:14:02.881Z",
  "updatedAt": "2026-12-11T09:14:02.881Z"
}
```

每条新规则会获得自动生成的 ID，因此不要发送 `id`：创建时没有规则可修改，带上会返回 `400`。已有策略的受众同样返回 `400`，因为每个受众只有一条策略。`GET` 会省略没有预算规则的策略，因此当某个受众的策略只含其他规则时，请在 Console 中找到该策略 ID，再用 `PUT` 替换其预算。

## 替换预算

`PUT https://opencode.ai/console/api/v2/budget-policies/{id}` 用你发送的规则替换策略的预算规则，并返回该策略。需要 `budgets:write`。

```bash
curl --fail-with-body --request PUT "https://opencode.ai/console/api/v2/budget-policies/policy_9f2b1c44-7a3e-4f5d-8b6e-1c2d3e4f5a6b" \
  --header "Authorization: Bearer ***" \
  --header "Content-Type: application/json" \
  --data '{
    "audience": { "mode": "only", "tags": ["platform"] },
    "rules": [
      {
        "id": "rule_4d7c2a90-1b2e-4c5f-9a8d-0e1f2a3b4c5d",
        "kind": "budget",
        "limitDollars": 300,
        "period": "month",
        "scope": "each",
        "per": "set",
        "selector": { "includeUnknownPrice": false }
      },
      {
        "kind": "budget",
        "limitDollars": 40,
        "period": "day",
        "scope": "combined",
        "per": "set",
        "selector": { "vendors": ["anthropic"], "includeUnknownPrice": false }
      }
    ]
  }'
```

响应与创建时一样，返回整条策略：

```json
{
  "id": "policy_9f2b1c44-7a3e-4f5d-8b6e-1c2d3e4f5a6b",
  "audience": { "mode": "only", "tags": ["platform"] },
  "rules": [
    {
      "id": "rule_4d7c2a90-1b2e-4c5f-9a8d-0e1f2a3b4c5d",
      "kind": "budget",
      "limitDollars": 300,
      "period": "month",
      "scope": "each",
      "per": "set",
      "selector": { "includeUnknownPrice": false }
    },
    {
      "id": "rule_6b1e9c03-5d2f-4a7b-8c9d-2e3f4a5b6c7d",
      "kind": "budget",
      "limitDollars": 40,
      "period": "day",
      "scope": "combined",
      "per": "set",
      "selector": { "vendors": ["anthropic"], "includeUnknownPrice": false }
    }
  ],
  "createdAt": "2026-12-11T09:14:02.881Z",
  "updatedAt": "2026-12-11T10:02:41.207Z"
}
```

- 发送策略最终应包含的全部预算。带 `id` 的规则原地修改并保留其消费；不带 ID 的为新增加；未发送的预算会被删除。
- 同一 ID 下预算可以改金额，但不能改 `period`：日消费与月消费分别统计，切换会返回 `400`。请删除该规则再添加另一种。
- 日预算若更改受众、`selector`，或是否统计全部消费，会以新 ID 重新开始，因为其消费无法重新计算。响应中会带上新 ID。
- 对带 `id` 的规则省略 `note` 或 `endsAt` 会保留原值。传 `null` 或空的 `note` 则清除。
- 受众与预算一并保存，因此不含非预算规则的策略可在同一次调用中更换受众。已有策略的受众返回 `400`。
- 不属于该策略的规则 ID 返回 `400`。未知策略 ID 返回 `404`。

## 删除策略

`DELETE https://opencode.ai/console/api/v2/budget-policies/{id}` 返回 `204 No Content`。需要 `budgets:write`。

```bash
curl --fail-with-body --request DELETE "https://opencode.ai/console/api/v2/budget-policies/policy_9f2b1c44-7a3e-4f5d-8b6e-1c2d3e4f5a6b" \
  --header "Authorization: Bearer ***"
```

仅有预算的策略连同其规则一起删除。同时含非预算规则的策略会保留策略和那些规则，只丢失预算，这也是清空混合策略全部预算的方式。未知策略 ID 返回 `404`。

## 限制

- 请求计入 Console API 每位成员或服务账号每分钟 300 次的限额，与其他 Console 端点共用。
- 写操作不做版本控制：两个脚本写入同一策略时都会成功，后写的生效。若可能有多个脚本修改同一策略，写入前请重新读取。
- 新增或修改的月预算会统计本月至今的消费。日预算从保存（或重启）时开始统计。更改最多需一分钟才会生效。

## 错误

按状态码分支处理。失败响应体不是 Management API 的 `{ error }` 包装。例外是 `403 missing_scope`，它带该包装，并在 `details.required_scope` 中指明需开启的范围。

| 状态  | 含义                                                                                                                                                                        |
| ----- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `400` | JSON 体无法解码、某字段未通过上述校验、限额不是整数分、`rules` 为空或超过 20 条、受众已有策略、规则 ID 属于另一策略、预算在日与月之间切换，或指定的成员/服务账号不在工作区。 |
| `401` | 没有凭证，或 key 无效、已撤销、已过期。                                                                                                                                     |
| `403` | key 缺少所需的预算范围、调用者不是拥有者或管理员、工作区强制 SSO、key 不在其 IP 白名单内、服务账号 key 的策略覆盖其自身服务账号，或草稿违反上述仅限预算的规则。 |
| `404` | 没有该 ID 的策略。                                                                                                                                                          |
| `429` | 超出速率限制。按 `Retry-After` 头中的秒数重试。                                                                                                                             |
| `500` | Console 无法应用该更改。请重试，若持续失败请上报。                                                                                                                          |
| `503` | 临时故障。按 `Retry-After` 头中的秒数重试。                                                                                                                                 |

## 已停用的成员预算端点

`/api/v1/budgets/members` 和 `/api/v2/budgets/members` 已停用并正在移除。除非 OpenCode 为该工作区开启过，否则返回 `403`。请改用 `/api/v2/budget-policies`。
