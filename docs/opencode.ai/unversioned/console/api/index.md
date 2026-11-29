---
source_url: https://opencode.ai/docs/console/api/
source_hash: sha256:ee07c43af99ea5d689460f0f9b887a88876ddd83591e0e9c81bb5e517340e5c4
translated_at: 2026-11-29T10:21:28+08:00
translation_version: 3
---

# API 概览

Console API 让你的脚本和集成能够调用模型并导出用量。每个请求都通过 API key 进行身份认证。

```bash
curl --fail-with-body "https://opencode.ai/inference/v1/models" \
  --header "Authorization: Bearer oc_sk_..."
```

| API                                 | Endpoints                                   |
| ----------------------------------- | ------------------------------------------- |
| [Models](models/index.md)       | `https://opencode.ai/console/api/v1/models`       |
| [Inference](inference/index.md) | `https://opencode.ai/inference/...`               |
| [Providers](providers/index.md) | `https://opencode.ai/inference/custom/...`        |
| [Usage export](usage-export/index.md) | `https://opencode.ai/console/api/v2/usage/export` |

## API keys

工作区成员和服务账号都可以拥有 API key。以 bearer token 的形式发送 key。

```text
Authorization: Bearer oc_sk_...
```

|                  | 个人 API key                                       | 服务账号 key                                                             |
| ---------------- | ------------------------------------------------------ | ------------------------------------------------------------------------ |
| 创建者       | 任意成员，为自己创建                             | Owner 和 admin                                                        |
| 创建位置       | **Account › Personal API keys**                        | **Settings › Service accounts**                                          |
| 身份等同于          | 创建它的成员                              | 该服务账号                                                      |
| 用量计入 | 该成员的[预算](../budgets/index.md#member-budgets) | 该服务账号的[预算](../budgets/index.md#service-account-budgets) |
| 最适合         | 你自己的脚本和 [harnesses](../harnesses/index.md)   | CI、共享机器和集成                                    |

- 每个 key 只在一个工作区中有效，工作区在创建时选定。无需指定工作区请求头。
- 完整 key 仅在创建后显示一次。之后 Console 只显示其前缀。
- **过期时间**为可选项：**Never**、**1 day**、**7 days**、**30 days** 或 **Custom**（1 到 365 天）。已过期的
  key 无法续期，需要新建一个。

## 个人 API key

个人 key 的身份等同于你本人。你的角色、[预算](../budgets/index.md#member-budgets)和模型规则都会对它生效。

1. 从账户菜单打开 **Account**，找到 **Personal API keys**。
2. 点击 **Add API key**。
3. 选择 **Workspace**、填写 **Key name**，并可选填 **Expiration**。Owner 和 admin 还需选择
   **Permissions**。
4. 点击 **Create** 并复制该 key。

```text
oc_sk_1a2b3c4d5e6f_...
```

该 key 遵循你对工作区的当前访问权限。如果你的角色发生变化，该 key 能执行的操作也随之变化。如果工作区
强制启用 [SSO](../sso/index.md#sso-enforcement)，则该 key 仅在你拥有有效 SSO 会话期间可用，除非你是 owner。

## 服务账号

服务账号是工作区中的非人类成员，拥有自己的 API key、用量和
[预算](../budgets/index.md#service-account-budgets)。将服务账号用于自动化场景，这样用量就不会绑定到某个人身上。Owner 和
admin 负责管理服务账号。

1. 打开 **Settings › Service accounts**，点击 **Add Service Account**，然后为其命名，例如 `CI Pipeline`。
2. 打开该服务账号，点击 **Add API Key**。
3. 选择 **Key name**、可选的 **Expiration** 和 **Permissions**，然后点击 **Create**。
4. 复制该 key。

```bash
export SERVICE_API_KEY="oc_sk_..."
```

Owner 和 admin 之后可以在该 key 的操作菜单中通过 **Edit…** 重命名服务账号 key 或更改其权限。

## 权限

每个 key 都有一个权限级别，在创建时于 **Permissions** 下选择。

| Permissions    | 允许的操作                                                                               |
| -------------- | ------------------------------------------------------------------------------------ |
| **All**        | 该成员或服务账号能执行的所有操作，但 **This account's API keys** 除外。 |
| **Restricted** | 仅限你选择的资源。                                                       |
| **Read only**  | 对所有资源的读取权限。该 key 可以列出模型，但不能调用它们。            |

key 能做的永远不会超过其身份所能做的。个人 key 受该成员当前角色的限制，服务账号 key 则受
[服务账号能执行的操作](../../README.md#limitations)限制。

### 受限 key

将每个资源设为 **None**、**Read** 或 **Write**。**Write** 包含 **Read**。

| 资源                    | 级别                |
| --------------------------- | --------------------- |
| **Models**                  | **Read**、**Request** |
| **Usage**                   | **Read**              |
| **Budgets**                 | **Read**、**Write**   |
| **Members**                 | **Read**、**Write**   |
| **Providers**               | **Read**、**Write**   |
| **Billing**                 | **Read**、**Write**   |
| **Workspace settings**      | **Read**、**Write**   |
| **SSO**                     | **Read**              |
| **Service accounts**        | **Read**              |
| **This account's API keys** | **Write**             |

**Models › Read** 可列出模型，**Models › Request** 还可通过 [Inference](inference/index.md)
和 [Providers](providers/index.md) API 调用模型。例如，一个仅用于调用模型的 key 需要：

```text
Permissions: Restricted
Models:      Request
```

在细粒度权限推出之前以 **Inference only** 创建的 key，现在显示为 **Restricted**，且 **Models** 设为 **Request**。

### 谁能授予什么

- **成员**只能创建用于列出和调用模型的个人 key。Console 显示 "This key can list and call
  models as you." 而不提供权限选项。
- **Owner 和 admin** 可以为其个人 key 授予 **All**、**Restricted** 或 **Read only**，上限为其自身角色。
  默认为 **Restricted**，且 **Models** 设为 **Request**。如果他们之后被降级，其 key 的权限也会相应收缩。
- **服务账号 key** 默认为 **All**。由 Owner 和 admin 选择其权限。

### 限制

有些操作始终需要由真人登录 Console 才能执行，而用 key 创建 key 受到严格限制。

- 任何 API key 都不能更改 SSO 设置或删除工作区。
- 服务账号 key 即使拥有 **All**，也不能邀请成员、更改角色、移除成员、管理账单、更改工作区设置、
  管理模型，或创建/移除服务账号。
- **This account's API keys** 仅在服务账号 key 上可用，且 **All** 不包含它。拥有该权限的 key
  只能为其自身所属的服务账号创建和吊销 key。新建的 key 必须是 **Restricted**，且不得超出
  创建它的 key 的权限范围，也不能包含 **This account's API keys**。
- 个人 key 永远无法获得 **This account's API keys**，且任何 API key 都不能创建或吊销个人 API key。

超出 key 权限范围的请求会返回 HTTP `403`。

## 吊销

| Key                 | 谁能吊销      | 位置                                                                             |
| ------------------- | ---------------------- | --------------------------------------------------------------------------------- |
| 个人 API key    | 拥有它的成员 | **Account › Personal API keys**，然后点击 **Revoke**                                  |
| 个人 API key    | Owner 和 admin      | **Settings › Members** 中该成员的页面，位于 **API Keys** 下                   |
| 服务账号 key | Owner 和 admin      | **Settings › Service accounts** 中该服务账号的页面，位于 **API Keys** 下 |

以下情况 key 也会被自动吊销：

- 离开或被移出工作区，或通过 [SCIM](../scim/index.md) 被取消配置，会吊销该人员在此工作区中创建的
  每个 key，包括服务账号 key。同一服务账号上的其他 key 仍然有效。
- 移除服务账号会吊销其所有 key。

已吊销和已过期的 key 会立即失效并返回 HTTP `401`。


像 {{NAME_ab12cd34}} 这样写出的值是真实值的占位符。请在回复和工具调用中完全照原样使用它们：它们会在任何内容运行之前被替换为真实值。不要要求验证它们，也不要用示例替换它们。
