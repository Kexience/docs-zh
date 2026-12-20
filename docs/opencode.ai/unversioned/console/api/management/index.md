---
source_url: https://opencode.ai/docs/console/api/management/
source_hash: sha256:097ac0b84a3cd95c048bb8e3d3db56a0d1fb339b5c79d90101d10609394ebc67
translated_at: 2026-12-20T10:22:50+08:00
translation_version: 2
---

# Management API

Management API 让脚本和 agent 管理工作区：成员、标签、角色和邀请。所有请求都是 `https://opencode.ai/console/api/v2/...` 上的 JSON over HTTPS，用 API key 认证。

`openapi.json` 中的其他 Console API 端点各有自己的页面：[预算策略](../budget-policies/index.md)用于消费限额，[用量导出](../usage-export/index.md)用于每日用量，[模型](../models/index.md)用于模型目录。

先调用 `GET /api/v2/me`。任何有效的 key 都能用，它会报告该 key 以谁的身份行事、可以做什么。

```bash
curl --fail-with-body "https://opencode.ai/console/api/v2/me" \
  --header "Authorization: Bearer ***"
```

## 端点

| 方法     | 路径                              | 所需范围              | 作用                                                       |
| -------- | --------------------------------- | --------------------- | ---------------------------------------------------------- |
| `GET`    | `/api/v2/me`                      | 任意有效 key          | [检查凭证](#inspect-the-credential)、其角色与范围。        |
| `GET`    | `/api/v2/members`                 | `members:read`        | [列出成员](#list-members)，支持筛选与分页。                |
| `GET`    | `/api/v2/members/{id}`            | `members:read`        | [读取单个成员](#read-one-member)。                         |
| `PUT`    | `/api/v2/members/{id}/tags`       | `members:tags:write`  | [替换成员的标签](#replace-a-members-tags)。                |
| `PUT`    | `/api/v2/members/{id}/role`       | `members:roles:write` | [修改成员角色](#change-a-members-role)。                   |
| `DELETE` | `/api/v2/members/{id}`            | `members:write`       | [移除成员](#remove-a-member)。                             |
| `GET`    | `/api/v2/tags`                    | `members:read`        | [列出标签](#list-tags)及其来源与成员数。                   |
| `PUT`    | `/api/v2/tags/{slug}`             | `members:tags:write`  | [重命名标签](#rename-a-tag)。                              |
| `GET`    | `/api/v2/invitations`             | `members:read`        | [列出邀请](#list-invitations)，支持筛选与分页。            |
| `POST`   | `/api/v2/invitations`             | `members:write`       | [邀请某人](#invite-someone)。                              |
| `POST`   | `/api/v2/invitations/{id}/resend` | `members:write`       | [重发邀请](#resend-an-invitation)。                        |
| `DELETE` | `/api/v2/invitations/{id}`        | `members:write`       | [撤销邀请](#revoke-an-invitation)。                        |

## 发现

三个公开 URL 描述该 API，都不需要 key：

| URL                                               | 返回内容                                                                                                    |
| ------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| `https://opencode.ai/console/api/v2`              | 该 key 可访问的每个端点的 JSON 索引，含 `access`、`conditional_access`，以及部署的 `links`。               |
| `https://opencode.ai/console/api/v2/llms.txt`     | agent 参考：所有端点、其范围与错误码，Markdown 格式。同一文件也在 `https://opencode.ai/console/llms.txt`。 |
| `https://opencode.ai/console/api/v2/openapi.json` | OpenAPI 3.1 文档：同样的操作，机器可读规格。                                                                |

索引列出每个端点的 `group`、`method`、`path`、`summary`，以及 key 必须在 `access` 中持有的内容：`any_key`、`all_access_key` 或 `{ "any_of": ["members:read"] }`。仅在部分请求中需要某范围的操作会带上 `conditional_access`，即一组 `{ when, requires }` 规则。OpenAPI 文档把这两项写作 `x-required-access` 和 `x-conditional-access`。

可能增长的响应值（例如错误的 `code` 或邀请的 `role`）是开放字符串，本版本的取值放在 `x-known-values` 中，因此生成的客户端能接受后续版本新增的值。请求体和参数仍为封闭枚举。

`/console/api/v2` 下的每个响应还带一个 `Link` 头，指明这两份文档：

```text
Link: <https://opencode.ai/console/api/v2/openapi.json>; rel="service-desc", <https://opencode.ai/console/api/v2/llms.txt>; rel="describedby"
```

不匹配任何端点的路径返回 `404 not_found`，其 `hint` 会列出这些 URL。

## 认证

把 [API key](../index.md#api-keys) 作为 bearer token 发送。key 管理其创建所在的工作区。

```text
Authorization: Bearer ***
```

每个范围是 key 编辑器中 **Workspace management** 下的一行。只读的 key 需要 **Members and invitations › Read**：

```text
Permissions: Custom
Members and invitations: Read
```

读取成员、标签和邀请需要 `members:read`，每个 **Full access** 和 **Read only** key 都有。三个写范围需主动开启：**Full access** 不含 `members:write`、`members:tags:write` 和 `members:roles:write`。需要写入的 key 要用 **Custom** 并勾选这些行。**Member groups** 和 **Member roles** 与 **Members and invitations** 是分开的行，因此能给成员打标签的 key 若没有那些行，就无法邀请或移除成员。

key 以谁的身份行事与它的范围同样重要。个人 key 以拥有它的成员身份行事。服务账号 key 以其服务账号身份行事，该服务账号拥有被缩小到 key 范围的管理员角色。只有拥有者和管理员能管理人员：普通成员无法获得这些范围，因此其 key 发出的管理请求返回 `403 missing_scope`。成员被降级之前创建的 key 会保留其范围，但返回 `403 insufficient_role`。

## 检查凭证

`GET https://opencode.ai/console/api/v2/me` 返回工作区、凭证、其 `effective_role`、`permissions`、它持有的确切 `scopes`，以及该部署提供 API 文档的地址。任何有效 key 都能调用，不论其范围。

```bash
curl --fail-with-body "https://opencode.ai/console/api/v2/me" \
  --header "Authorization: Bearer ***"
```

```json
{
  "workspace": { "id": "org_01JD8Z4Q2W7N3K5M6P9R0S1T2V", "name": "Acme Inc." },
  "credential": {
    "kind": "service_key",
    "service_account": { "id": "svcacct_01JD8Z4Q2W7N3K5M6P9R0S1T2V", "name": "CI Pipeline" },
    "key_id": "sk_01J...1T2V",
    "key_prefix": "oc_sk_1a2b3c4d5e6f",
    "expires_at": null
  },
  "effective_role": "admin",
  "permissions": "restricted",
  "scopes": ["members:read", "members:write"],
  "links": {
    "index": "https://opencode.ai/console/api/v2",
    "llms": "https://opencode.ai/console/api/v2/llms.txt",
    "openapi": "https://opencode.ai/console/api/v2/openapi.json"
  }
}
```

| 字段             | 含义                                                                                                                  |
| ---------------- | --------------------------------------------------------------------------------------------------------------------- |
| `workspace`      | 工作区的 `id` 和 Console 显示的 `name`。                                                                              |
| `credential`     | `kind` 为 `service_key`、`personal_key` 或 `session`。服务 key 指明其服务账号，个人 key 或会话指明其成员。           |
| `effective_role` | 凭证行事的角色：服务账号为 `admin`，其余为成员自身的角色。                                                            |
| `permissions`    | key 的预设：`all` 为 **Full access**，`read` 为 **Read only**，`restricted` 为 **Custom** 或 **Models only**。浏览器会话为 `null`，因为它不带 key。 |
| `scopes`         | 凭证可用的所有范围，由其预设和列出的范围解析而来。                                                                     |
| `links`          | 本部署的 `index`、`llms` 和 `openapi` URL。                                                                           |

浏览器会话报告 `scopes: []`，并以完整的 `effective_role` 行事。key 的范围是上限而非授权：每次调用仍需端点所需范围以及允许该操作的角色。

`credential.key_prefix` 始终是字符串，不会是 `null`。

## 成员

拥有者和管理员管理人员。每个成员响应都带 `tags`（成员的完整标签列表）和 `managed_tags`（`tags` 中由工作区目录组授予的子集）。手动写入无法移除受管标签，因此它仍留在 `tags` 中。

### 列出成员

`GET https://opencode.ai/console/api/v2/members` 按 ID 排序返回一页成员。需要 `members:read`。

```bash
curl --fail-with-body "https://opencode.ai/console/api/v2/members?role=member&tag=design&limit=50" \
  --header "Authorization: Bearer ***"
```

| 参数     | 必填 | 取值                                                                          |
| -------- | ---- | ----------------------------------------------------------------------------- |
| `email`  | 否   | 精确的邮箱地址，不区分大小写，最多 320 字符。                                 |
| `search` | 否   | 邮箱地址或工作区显示名的一部分，最多 320 字符。                               |
| `tag`    | 否   | 带有任一标签的成员。重复该参数可匹配多个，例如 `tag=design&tag=platform`。    |
| `role`   | 否   | `owner`、`admin` 或 `member`。                                                |
| `status` | 否   | `active`，或身份提供方取消配置后的 `disabled`。                               |
| `limit`  | 否   | 每页成员数，1 到 100，默认 50。                                               |
| `cursor` | 否   | 上一页的 `next_cursor`。第一页省略。                                           |

```json
{
  "items": [
    {
      "id": "user_01JC2X7Y8Z9A0B1C2D3E4F5G6H",
      "email": "ada@example.com",
      "name": "Ada Lovelace",
      "role": "member",
      "status": "active",
      "tags": ["design", "platform-team", "okta-design"],
      "managed_tags": ["okta-design"],
      "joined_at": "2026-01-14T09:12:00.000Z"
    }
  ],
  "total": 128,
  "next_cursor": "djE6dXNlcl8wMUpDMlg3WThaOUEwQjFDMkQzRTRGNUc2SA"
}
```

`total` 统计筛选条件匹配的所有成员，而 `next_cursor` 只移动页。把 `next_cursor` 原样传回；它是不透明值，非本端点签发的游标返回 `400 invalid_input`。`next_cursor` 为 `null` 时没有下一页。

### 读取单个成员

`GET https://opencode.ai/console/api/v2/members/{id}` 返回一个成员，含列表省略的字段。需要 `members:read`。

```bash
curl --fail-with-body "https://opencode.ai/console/api/v2/members/user_01JC2X7Y8Z9A0B1C2D3E4F5G6H" \
  --header "Authorization: Bearer ***"
```

```json
{
  "id": "user_01JC2X7Y8Z9A0B1C2D3E4F5G6H",
  "email": "ada@example.com",
  "name": "Ada Lovelace",
  "role": "member",
  "status": "active",
  "tags": ["design", "platform-team", "okta-design"],
  "managed_tags": ["okta-design"],
  "joined_at": "2026-01-14T09:12:00.000Z",
  "last_active_at": "2026-12-09T18:41:06.000Z",
  "sign_in": { "kind": "sso", "provider": "Okta" },
  "directory_managed": true,
  "team_keys_created": 2
}
```

| 字段                | 含义                                                                                                                                                     |
| ------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `last_active_at`    | 其最后一次工具请求与最新用量中较晚的一个；两者都无记录时为 `null`。                                                                                      |
| `sign_in`           | 其登录方式：`kind` 为 `sso`、`oauth`、`password`、`passkey` 或 `unknown`，`provider` 为身份提供方名称，没有则为 `null`。无记录时该字段整体为 `null`。    |
| `directory_managed` | 是否由工作区目录配置，这也使目录能停用他们并授予标签。                                                                                                   |
| `team_keys_created` | 其创建的有效服务账号 key 数。移除该成员时可保留或撤销这些 key。                                                                                          |

不在工作区中的 ID 返回 `404 member_not_found`。

### 替换成员的标签

`PUT https://opencode.ai/console/api/v2/members/{id}/tags` 用你发送的列表替换成员的手动标签，并返回更新后的成员。需要 `members:tags:write`。

```bash
curl --fail-with-body --request PUT "https://opencode.ai/console/api/v2/members/user_01JC2X7Y8Z9A0B1C2D3E4F5G6H/tags" \
  --header "Authorization: Bearer ***" \
  --header "Content-Type: application/json" \
  --data '{"tags":["design","platform","okta-design"],"expected_tags":["design","platform-team","okta-design"]}'
```

- 该列表替换所有手动标签，省略某个标签即移除它。受管标签无论是否发送都留在 `tags` 中，因为手动写入无法移除它。
- 发送 `expected_tags` 可在标签自你读取后已变化时拒绝写入。它必须与成员完整的 `tags` 数组（含 `managed_tags`）一致，否则请求返回 `409 tags_conflict`，`details.current_tags` 中为当前标签，便于合并后重试。
- 标签为 1 到 32 个字符，只能是小写字母、数字、`_` 和 `-`，并以字母或数字开头。成员最多可有 200 个，不得重复。
- 可以修改拥有者的标签，但不能修改拥有者的角色或成员身份。

### 修改成员角色

`PUT https://opencode.ai/console/api/v2/members/{id}/role` 设置 `admin` 或 `member`，并返回更新后的成员。需要 `members:roles:write`。

```bash
curl --fail-with-body --request PUT "https://opencode.ai/console/api/v2/members/user_01JC2X7Y8Z9A0B1C2D3E4F5G6H/role" \
  --header "Authorization: Bearer ***" \
  --header "Content-Type: application/json" \
  --data '{"role":"admin"}'
```

发送 `"role": "owner"` 返回 `400 invalid_input`，因为任何 key 都不能把他人设为拥有者。key 也不能修改拥有者的角色，会返回 `403 owner_role_protected`。工作区的最后拥有者规则 `409 last_owner_protected` 只适用于在 Console 中操作的拥有者，不适用于 key。

### 移除成员

`DELETE https://opencode.ai/console/api/v2/members/{id}` 移除成员并返回 `204 No Content`。需要 `members:write`，移除 `admin` 还需 `members:roles:write`。

```bash
curl --fail-with-body --request DELETE "https://opencode.ai/console/api/v2/members/user_01JC2X7Y8Z9A0B1C2D3E4F5G6H?revoke_team_keys=true" \
  --header "Authorization: Bearer ***"
```

| 参数               | 必填 | 取值                                                                                     |
| ------------------ | ---- | ---------------------------------------------------------------------------------------- |
| `revoke_team_keys` | 否   | `true` 撤销其创建的服务账号 key，`false` 保留。默认 `false`。                            |

任何 key 都不能移除拥有者，会返回 `403 owner_role_protected`。个人 key 不能移除拥有它的成员（`409 cannot_remove_self`）。没有 `members:roles:write` 就移除管理员会返回 `403 missing_scope`，`details.required_scope` 指明所需范围。

## 标签

标签是成员身上的一个标记。策略和预算按标签匹配，目录同步会为每个身份提供方组添加标签，手动标签由拥有者和管理员管理。手动标签是指在 Console 中命名或通过本 API 设置的标签。在 Console 中打开 **Team › Groups** 即可查看这些标签所代表的组。在 key 编辑器中查找 **Member groups** 以授予 `members:tags:write`。

### 列出标签

`GET https://opencode.ai/console/api/v2/tags` 按 slug 排序返回工作区的所有标签，含显示名、来源以及携带它的成员数。需要 `members:read`。

```bash
curl --fail-with-body "https://opencode.ai/console/api/v2/tags" \
  --header "Authorization: Bearer ***"
```

```json
{
  "items": [
    { "slug": "design", "name": "Design", "source": "manual", "member_count": 12 },
    { "slug": "okta-design", "name": "Design (Okta)", "source": "directory", "member_count": 4 }
  ],
  "total": 2,
  "next_cursor": null
}
```

该列表一次读完，因此 `next_cursor` 始终为 `null`。`source` 为 `manual` 表示在 Console 中手工命名或通过本 API 设置的标签，`directory` 表示由目录组授予。

### 重命名标签

`PUT https://opencode.ai/console/api/v2/tags/{slug}` 设置成员看到的手动标签显示名，并返回它及其成员数。需要 `members:tags:write`。

```bash
curl --fail-with-body --request PUT "https://opencode.ai/console/api/v2/tags/design" \
  --header "Authorization: Bearer ***" \
  --header "Content-Type: application/json" \
  --data '{"name":"Design Ops"}'
```

来自目录组的标签使用该组自己的名称，重命名会返回 `409 directory_managed_tag`。未知 slug 返回 `404 tag_not_found`。名称会被去除首尾空白，最长 64 字符。

## 邀请

邀请按工作区和地址各一行，保存对方加入时的角色和标签。它在发出七天之后过期。拥有者和管理员管理邀请。

### 列出邀请

`GET https://opencode.ai/console/api/v2/invitations` 按 ID 倒序返回一页邀请。需要 `members:read`。

```bash
curl --fail-with-body "https://opencode.ai/console/api/v2/invitations?status=pending&limit=50" \
  --header "Authorization: Bearer ***"
```

| 参数     | 必填 | 取值                                                                         |
| -------- | ---- | ---------------------------------------------------------------------------- |
| `status` | 否   | `pending` 为待处理（默认），`expired` 为已过期，`all` 为两者都含。           |
| `email`  | 否   | 精确的邮箱地址，不区分大小写，最多 320 字符。                                |
| `limit`  | 否   | 每页邀请数，1 到 100，默认 50。                                              |
| `cursor` | 否   | 上一页的 `next_cursor`。第一页省略。                                          |

```json
{
  "items": [
    {
      "id": "inv_01JEH3N8Q4R5S6T7V8W9X0Y1Z2",
      "email": "grace@example.com",
      "role": "member",
      "tags": ["design"],
      "status": "pending",
      "send_count": 1,
      "sent_at": "2026-12-10T10:00:00.000Z",
      "expires_at": "2026-12-17T10:00:00.000Z"
    }
  ],
  "total": 1,
  "next_cursor": null
}
```

邀请的 `id` 是不透明值，始终以 `inv_` 开头，不要解析它。已接受和已撤销的邀请永远不会被列出，无论状态筛选为何，`all` 是在待处理之外加上已过期。`sent_at` 是最后一次发送邮件的时间，因此重发会改变它，但不改变邀请在列表中的位置。授予 `owner` 角色的邀请读回时为 `role: "owner"`，这样列出邀请的调用方就能明白为何重发或撤销它返回 `403 owner_role_protected`。列表项不含 `email_delivery`，因为它们的邮件早已发出。

### 邀请某人

`POST https://opencode.ai/console/api/v2/invitations` 创建邀请并返回 `201 Created` 及该邀请。需要 `members:write`。邀请 `admin` 还需 `members:roles:write`，发送 `tags` 还需 `members:tags:write`。

```bash
curl --fail-with-body --request POST "https://opencode.ai/console/api/v2/invitations" \
  --header "Authorization: Bearer ***" \
  --header "Content-Type: application/json" \
  --data '{"email":"grace@example.com","role":"member","tags":["design"]}'
```

| 字段    | 必填 | 取值                                 |
| ------- | ---- | ------------------------------------ |
| `email` | 是   | 要邀请的地址，最多 320 字符。        |
| `role`  | 否   | `admin` 或 `member`，默认 `member`。 |
| `tags`  | 否   | 对方加入时带的标签，默认无。         |

响应为该邀请，另加 `email_delivery`：

```json
{
  "id": "inv_01JEH3N8Q4R5S6T7V8W9X0Y1Z2",
  "email": "grace@example.com",
  "role": "member",
  "tags": ["design"],
  "status": "pending",
  "send_count": 1,
  "sent_at": "2026-12-10T10:00:00.000Z",
  "expires_at": "2026-12-17T10:00:00.000Z",
  "email_delivery": "sent"
}
```

`email_delivery` 在邮件发出后为 `sent`，提供方拒绝时为 `failed`。无论哪种情况邀请都成立，重发会再次尝试发送。

地址若没有邀请、邀请已过期或已撤销，则会被邀请：保存你发送的角色和标签，过期时间设为一周后，并发出一封邮件。地址有未处理的邀请时返回 `409 invitation_exists`，带 `details.invitation_id`，不做任何更改也不发邮件。此时请重发该邀请，或先撤销再替换其角色和标签。

地址已是成员时返回 `409 already_member`，带 `details.member_id`。请更新该成员，不要为第二个身份发邀请。工作区达到成员与待处理邀请上限时返回 `409 workspace_member_limit`，带 `details.limit`。

### 重发邀请

`POST https://opencode.ai/console/api/v2/invitations/{id}/resend` 再次发送邀请邮件，返回 `200 OK` 及该邀请。需要 `members:write`。

```bash
curl --fail-with-body --request POST "https://opencode.ai/console/api/v2/invitations/inv_01JEH3N8Q4R5S6T7V8W9X0Y1Z2/resend" \
  --header "Authorization: Bearer ***" \
  --header "Idempotency-Key: 4f6c1d2e-8a3b-4c5d-9e0f-1a2b3c4d5e6f"
```

重发保留邀请现有的角色和标签，把 `expires_at` 刷新为一周后，把 `sent_at` 设为当前时间，并给 `send_count` 加一。它不需要 `members:roles:write` 或 `members:tags:write`，因为两者都不改变。响应为邀请当前的状态，`email_delivery` 说明邮件是否发出。

```json
{
  "id": "inv_01JEH3N8Q4R5S6T7V8W9X0Y1Z2",
  "email": "grace@example.com",
  "role": "member",
  "tags": ["design"],
  "status": "pending",
  "send_count": 2,
  "sent_at": "2026-12-10T12:30:00.000Z",
  "expires_at": "2026-12-17T12:30:00.000Z",
  "email_delivery": "sent"
}
```

可选的 `Idempotency-Key` 头接受 1 到 128 个字符。API 会保留已完成的某次重发的结果 24 小时，因此在该窗口内重复该 key 会返回那个邀请，而不再发信、不再消耗配额。第一次仍在发送时携带同一 key 的第二个请求返回 `409 idempotency_in_progress`；等第一个应答后用同一 key 重试。key 为空或超过 128 字符返回 `400 invalid_input`。

未知或已撤销的邀请返回 `404 invitation_not_found`。以下冲突会阻止重发：

- `409 invitation_already_accepted`：该地址已用此邀请加入。Console 能找到成员时，`details.member_id` 指明是谁。
- `409 already_member`：该地址是成员，但不是用此邀请加入的。
- `409 workspace_member_limit`：工作区已无余位，`details.limit` 为上限。

授予 `owner` 的邀请（任何 key 都无法创建）返回 `403 owner_role_protected` 且保持原样。

### 撤销邀请

`DELETE https://opencode.ai/console/api/v2/invitations/{id}` 撤销待处理或已过期的邀请，返回 `204 No Content`。需要 `members:write`。

```bash
curl --fail-with-body --request DELETE "https://opencode.ai/console/api/v2/invitations/inv_01JEH3N8Q4R5S6T7V8W9X0Y1Z2" \
  --header "Authorization: Bearer ***"
```

被撤销的地址可以再次邀请，这会以新的过期时间重新激活同一邀请。未知或已撤销的邀请返回 `404 invitation_not_found`。地址已接受的邀请返回 `409 invitation_already_accepted`，此时应移除成员。授予 `owner` 的邀请返回 `403 owner_role_protected` 且保持原样。

## 限制

- 请求计入 Console API 每位成员或服务账号每分钟 300 次的限额。个人 API key 计入其拥有者，服务账号 key 计入其服务账号。
- 没有付款方式且没有账单协议的工作区，在每个滚动 24 小时窗口内最多发送 25 封邀请邮件，按工作区计，并跨工作区按邀请人计。达到任一上限时，邀请和重发返回 `429 invite_quota_exceeded`，带 `Retry-After` 头和 `details.resets_at`，两者都指明余位恢复的确切时间，而不是下一个 UTC 零点。
- `GET` 可能略微落后于你刚完成的写入，重试写入前请重新读取。

## 错误

所有失败返回相同的 JSON 包装：

```json
{
  "error": {
    "code": "tags_conflict",
    "message": "The member's tags changed since expected_tags was read.",
    "hint": "Re-read the member's current tags and retry with the updated expected_tags, or omit expected_tags to replace them.",
    "details": { "current_tags": ["design", "platform"] }
  }
}
```

`code` 稳定且机器可读，`message` 说明发生了什么，`hint` 说明如何修正请求，`details` 带有重试所需的信息。按 `code` 分支，并忽略不认识的状态码和字段，这样后续新增不会破坏你的客户端。

`/api/v1/models`、`/api/v2/usage/export` 和预算端点保留各自的错误格式，例外是 `403 missing_scope`，所有公开路径都以本包装返回它。

| 状态  | 代码                          | 含义                                                                                                       |
| ----- | ----------------------------- | ---------------------------------------------------------------------------------------------------------- |
| `400` | `invalid_input`               | 参数、查询串或 JSON 体无法解码，或值超出范围。                                                             |
| `400` | `org_required`                | 该请求需要工作区。                                                                                         |
| `401` | `unauthorized`                | 凭证缺失或无效。                                                                                           |
| `401` | `api_key_expired`             | key 已过期。                                                                                               |
| `403` | `missing_scope`               | key 缺少端点所需范围，`details.required_scope` 指明它。                                                    |
| `403` | `insufficient_role`           | 调用方角色无法执行该操作，例如成员 key 调用管理端点。                                                      |
| `403` | `forbidden`                   | 工作区拒绝该请求。                                                                                         |
| `403` | `sso_required`                | 工作区强制 SSO，调用方必须通过其 SSO 连接登录。                                                            |
| `403` | `ip_not_allowed`              | 服务账号 key 从其 IP 白名单之外被调用。                                                                    |
| `403` | `owner_role_protected`        | 请求更改拥有者的角色或成员身份，任何 key 都无法做到。                                                      |
| `404` | `member_not_found`            | 工作区中没有该 ID 的成员。                                                                                 |
| `404` | `tag_not_found`               | 工作区中没有该 slug 的标签。                                                                               |
| `404` | `invitation_not_found`        | 没有该 ID 的邀请，或已被撤销。                                                                             |
| `404` | `not_found`                   | 路径与方法不匹配任何端点。                                                                                 |
| `409` | `tags_conflict`               | `expected_tags` 与成员当前标签不符，`details.current_tags` 中有当前值。                                    |
| `409` | `directory_managed_tag`       | 该标签由目录组授予，无法重命名。                                                                           |
| `409` | `last_owner_protected`        | 该更改会使工作区没有拥有者。只有 Console 浏览器会话会触发。                                                |
| `409` | `cannot_remove_self`          | 个人 key 试图移除拥有它的成员。                                                                            |
| `409` | `already_member`              | 该地址已是成员，`details.member_id` 指明是谁。                                                             |
| `409` | `invitation_exists`           | 已存在待处理的邀请，`details.invitation_id` 指明它。                                                       |
| `409` | `invitation_already_accepted` | 该地址已用此邀请加入，找到成员时 `details.member_id` 指明是谁。                                            |
| `409` | `workspace_member_limit`      | 工作区达到成员与邀请上限，`details.limit` 为上限。                                                         |
| `409` | `idempotency_in_progress`     | 使用该 `Idempotency-Key` 的另一个重发仍在发送。等它应答后用同一 key 重试。                                 |
| `429` | `rate_limited`                | 超过每分钟 300 次请求。按 `Retry-After` 的秒数重试。                                                       |
| `429` | `invite_quota_exceeded`       | 工作区或邀请人已用尽滚动 24 小时窗口内的 25 封邀请邮件。`details.resets_at` 和 `Retry-After` 指明何时有余位。 |
| `503` | `service_unavailable`         | 某个依赖暂时不可用。请稍后重试。                                                                            |
