---
source_url: https://opencode.ai/docs/console/api/
source_hash: sha256:ca884d382fe05eaaad369b208f8eee35e4f59e585874e8b9ed2b878ec9334b1d
translated_at: 2026-12-13T10:35:32+08:00
translation_version: 4
---

# API 概览

Console API 让你的脚本和集成调用模型、导出用量，并管理工作区成员、标签、角色和邀请。每个请求都用 API key 认证。

```bash
curl --fail-with-body "https://opencode.ai/inference/v1/models" \
  --header "Authorization: Bearer ***"
```

| API                                         | 端点                                                 |
| ------------------------------------------- | ---------------------------------------------------- |
| [Models](models/index.md)                   | `https://opencode.ai/console/api/v1/models`          |
| [Inference](inference/index.md)             | `https://opencode.ai/inference/...`                  |
| [Batches](batches/index.md)                 | `https://opencode.ai/inference/v1/batches`           |
| [AI SDK](ai-sdk/index.md)                   | `@opencode/ai-sdk-provider`                          |
| [Providers](providers/index.md)             | `https://opencode.ai/inference/custom/...`           |
| [Usage export](usage-export/index.md)       | `https://opencode.ai/console/api/v2/usage/export`    |
| [Budget policies](budget-policies/index.md) | `https://opencode.ai/console/api/v2/budget-policies` |
| [Management](management/index.md)           | `https://opencode.ai/console/api/v2/...`             |

## 发现

三个公开 URL 描述该 API，都不需要 key：

| URL                                               | 返回内容                                                                                  |
| ------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| `https://opencode.ai/console/api/v2`              | 该 key 可访问的每个端点的 JSON 索引，含 `access`、`conditional_access` 及部署的 `links`。 |
| `https://opencode.ai/console/api/v2/llms.txt`     | Markdown 格式的 agent 参考，同一文件也在 `https://opencode.ai/console/llms.txt`。         |
| `https://opencode.ai/console/api/v2/openapi.json` | OpenAPI 3.1 文档。                                                                        |

索引和 OpenAPI 文档都写明每个操作要求 key 持有什么：索引中为 `access`，文档中为 `x-required-access`。仅在部分请求中需要的范围，索引中为 `conditional_access`，文档中为 `x-conditional-access`，两者都是 `{ when, requires }` 规则列表。取值集合可能增长的响应值（例如错误的 `code`）是开放字符串，本版本的取值放在 `x-known-values`。

`/console/api/v2` 下的每个响应都带 `Link` 头，指明 OpenAPI 文档和 agent 参考；不匹配任何端点的路径返回 `404 not_found`，其 `hint` 中列出这些 URL。三份文档都覆盖 `/console/api/v1` 和 `/console/api/v2` 的 Console API，不含 [Inference](inference/index.md) 和 [Batches](batches/index.md) API。

## API key

工作区成员和服务账号都可以拥有 API key。以 bearer token 的形式发送 key。

```text
Authorization: Bearer ***
```

|            | 个人 API key                                      | 服务账号 key                                                    |
| ---------- | ------------------------------------------------- | --------------------------------------------------------------- |
| 创建者     | 任意成员，为自己创建                              | Owner 和 admin                                                  |
| 创建位置   | **Account › Personal API keys**                   | **Settings › Service accounts**                                 |
| 身份等同于 | 创建它的成员                                      | 该服务账号                                                      |
| 用量计入   | 该成员的[预算](../budgets/index.md#member-budgets) | 该服务账号的[预算](../budgets/index.md#service-account-budgets) |
| 最适合     | 你自己的脚本和 [harnesses](../harnesses/index.md)  | CI、共享机器和集成                                              |

- 每个 key 只在一个工作区中有效，工作区在创建时选定。无需指定工作区请求头。
- 完整 key 仅在创建后显示一次。之后 Console 只显示其前缀。
- **过期时间**为可选项：**Never**、**1 day**、**7 days**、**30 days** 或 **Custom**（1 到 365 天）。已过期的 key 无法续期，需要新建一个。

## 个人 API key

个人 key 的身份等同于你本人。你的角色、[预算](../budgets/index.md#member-budgets)和模型规则都会对它生效。

1. 从账户菜单打开 **Account**，找到 **Personal API keys**。
2. 点击 **Add API key**。
3. 选择 **Workspace**、填写 **Key name**，并可选填 **Expiration**。Owner 和 admin 还需选择 **Permissions**。
4. 点击 **Create** 并复制该 key。

```text
oc_sk_1a2b3c4d5e6f_...
```

该 key 遵循你对工作区的当前访问权限。如果你的角色发生变化，该 key 能执行的操作也随之变化。如果工作区强制启用 [SSO](../sso/index.md#sso-enforcement)，则该 key 仅在你拥有有效 SSO 会话期间可用，除非你是 owner。

## 服务账号

服务账号是工作区中的非人类成员，拥有自己的 API key、用量和[预算](../budgets/index.md#service-account-budgets)。将服务账号用于自动化场景，这样用量就不会绑定到某个人身上。Owner 和 admin 负责管理服务账号。

1. 打开 **Settings › Service accounts**，点击 **Add Service Account**，然后为其命名，例如 `CI Pipeline`。
2. 打开该服务账号，点击 **Add API Key**。
3. 选择 **Key name**、可选的 **Expiration** 和 **Permissions**，然后点击 **Create**。
4. 复制该 key。

```bash
export SERVICE_API_KEY="oc_sk_..."
```

Owner 和 admin 之后可以在该 key 的操作菜单中通过 **Edit…** 重命名服务账号 key 或更改其权限。

## 权限

每个 key 都有一个权限预设，在创建时于 **Permissions** 下选择。

| 权限            | 允许的操作                                                                       |
| --------------- | -------------------------------------------------------------------------------- |
| **Models only** | 列出并调用模型，别的都不行。每个新 key 都从这一档开始，个人和服务账号皆然。      |
| **Read only**   | 对所有资源的读取权限。该 key 可以列出模型，但不能调用它们。                      |
| **Full access** | 该成员或服务账号能执行的所有操作，但[限制](#限制)中列出的写操作除外。            |
| **Custom**      | 仅限你选择的资源。                                                               |

对 [Management API](management/index.md)，请选 **Custom**，因为管理类写操作只在其中提供。**Read only** 和 **Full access** 覆盖其中的读取。

key 能做的永远不会超过其身份所能做的。个人 key 受该成员当前角色的限制，服务账号 key 则受其服务账号管理员角色的限制。

### Custom key

为每个资源选择级别：**None**、**Read** 或 **Write**，其中 **Models** 提供 **Read** 和 **Request**，而 **Write** 级别包含 **Read**。

**模型与运行时**

| 资源       | 级别                  |
| ---------- | --------------------- |
| **Models** | **Read**、**Request** |

**工作区管理**

| 资源                        | 级别                |
| --------------------------- | ------------------- |
| **Usage**                   | **Read**            |
| **Budgets**                 | **Read**、**Write** |
| **Email threads**           | **Write**           |
| **Members and invitations** | **Read**、**Write** |
| **Member tags**             | **Write**           |
| **Member roles**            | **Write**           |
| **Providers**               | **Read**、**Write** |
| **Billing**                 | **Read**、**Write** |
| **Workspace settings**      | **Read**、**Write** |
| **SSO**                     | **Read**            |
| **Service accounts**        | **Read**            |
| **This account's API keys** | **Write**           |

运行时那一组行（**MCP servers**、**Skills and Instructions**、**Artifacts** 和 **Agents**）以及 **Email threads**（仅服务账号 key）只在该工作区启用相应功能时出现。

**Members and invitations**、**Member tags** 和 **Member roles** 就是管理类写操作。只有 **Custom** key 能持有它们的写级别：**Full access** 不含这些，也没有其他范围隐含它们。**Member tags** 和 **Member roles** 与 **Members and invitations** 分开，因此能给成员打标签的 key 若没有那一行也无法邀请或移除成员。**Member roles** 可授予 **Member** 或 **Admin**，永不含 **Owner**。在 People 界面中，成员标签显示为 **groups**。

**Models › Read** 可列出模型，**Models › Request** 还可通过 [Inference](inference/index.md) 和 [Providers](providers/index.md) API 调用模型。例如，一个只用于调用模型的 key 需要：

```text
Permissions: Models only
```

在细粒度权限推出之前以 **Inference only** 创建的 key，现在显示为 **Models only**。

### 谁能授予什么

- **成员**只能创建供自己使用的个人 key：模型，加上其工作区启用的运行时资源。Console 显示复选框而非权限预设。
- **Owner 和 admin** 可以为其个人 key 授予 **Models only**、**Read only**、**Full access** 或 **Custom**，上限为其自身角色。如果他们之后被降级，其 key 的权限也会相应收缩。
- **服务账号 key** 同样从 **Models only** 开始。由 Owner 和 admin 选择其权限。

### 限制

有些操作始终需要由真人登录 Console 才能执行，而敏感写操作需要 **Custom** key。

- 任何 API key 都不能更改 SSO 设置、删除工作区、付款、购买额度，或更改账单信息和付款方式，包括 owner 的个人 key 和 **Full access** key。
- 服务账号 key 不能创建或移除服务账号，也不能创建或吊销个人 API key。
- **Full access** 不含五个敏感写操作：`members:write`、`members:tags:write`、`members:roles:write`、`keys:write` 和 `email:write`。请在 **Custom** key 的 **Workspace management** 下授予。邀请或移除人员、更改其标签或角色、创建 key、写入邮件线程，始终需要其中之一。
- **This account's API keys** 仅在服务账号 key 上可用，且 **Full access** 不包含它。拥有该权限的 key 只能为其自身所属的服务账号创建和吊销 key。新建的 key 必须是 **Custom**，不得超出创建它的 key 的权限范围，也不能包含 **This account's API keys**。
- 个人 key 永远无法获得 **This account's API keys**，且任何 API key 都不能创建或吊销个人 API key。

超出 key 权限范围的请求会返回 HTTP `403`。

## 吊销

| Key          | 谁能吊销       | 位置                                                                    |
| ------------ | -------------- | ----------------------------------------------------------------------- |
| 个人 API key | 拥有它的成员   | **Account › Personal API keys**，然后点击 **Revoke**                    |
| 个人 API key | Owner 和 admin | **Settings › Members** 中该成员的页面，位于 **API Keys** 下             |
| 服务账号 key | Owner 和 admin | **Settings › Service accounts** 中该服务账号的页面，位于 **API Keys** 下 |

以下情况 key 也会被自动吊销：

- 离开或被移出工作区，或通过 [SCIM](../scim/index.md) 被取消配置，会吊销该人员在此工作区中的个人 key。
- 其创建的服务账号 key 在其离开后保留，除非移除成员时你选择吊销它们（或在 [Management API](management/index.md#remove-a-member) 中传 `revoke_team_keys: true`）。其他人创建的 key 继续有效。
- 移除服务账号会吊销其所有 key。

已吊销和已过期的 key 会立即失效并返回 HTTP `401`。
