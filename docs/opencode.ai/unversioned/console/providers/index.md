---
source_url: https://opencode.ai/docs/console/providers/
source_hash: sha256:e1c026ded50be96923294ed67ffd88c316a46e22f2b9ba7d67f94db01ffd04c2
translated_at: 2026-11-22T10:22:17+08:00
translation_version: 2
---

# Console 的 provider

连接你已在付费的 provider 账户，例如 Anthropic、OpenAI 或 AWS Bedrock，并将其模型共享给工作区中的所有人。Console 会存储凭据，并通过其网关为每个 provider 提供服务，因此成员无需看到 provider 密钥即可使用这些模型。你也可以通过 [Providers API](../api/providers/index.md) 在你自己的工具中使用同一个网关。

所有者和管理员可在 **Providers** 标签页管理 provider。成员运行 `/connect` 后，即可在 OpenCode 中获取已启用的模型。

## 连接 provider

1. 打开 **Providers**，点击 **Connect Provider**。
2. 从目录中选择一个 provider，并输入其 API 密钥。
3. 可选：点击 **Test connection**，然后点击 **Save**。

目录包含 Anthropic、OpenAI、Google、xAI、DeepSeek、Mistral、Groq、OpenRouter 等众多 provider。目录中的 provider 已预配置其模型。

### 云 provider

云 provider 需要额外提供一些详细信息。

| Provider              | Details                               |
| --------------------- | ------------------------------------- |
| Azure                 | 资源名称和 API 密钥                    |
| AWS Bedrock           | 区域和 API 密钥                        |
| Google Vertex AI      | 区域和服务账号 JSON                    |
| Cloudflare AI Gateway | Account ID、Gateway ID 和 API token    |
| Databricks            | 工作区 URL 和 token                    |

### 自定义 provider

点击 **Add Custom Provider** 连接任何其他端点，然后使用 **Add Model** 添加其模型。

| Field      | Description                                                                     |
| ---------- | ------------------------------------------------------------------------------- |
| Base URL   | Console 转发请求的目标地址，例如 `https://api.deepseek.com/v1`。     |
| Format     | Chat Completions、Responses API、Anthropic Compatible 或 Google Generative AI。 |
| Auth mode  | Bearer、API key header 或 Custom header。                                       |
| Credential | Console 发送给 provider 的密钥。                                          |

## 选择模型

打开一个 provider 以查看其模型。只有已启用的模型可供成员使用。

- 使用 **Enabled** 开关启用或停用模型。
- 开启 **New models**，以启用 provider 将来新增的模型。

## 编辑模型

点击模型进行编辑。关闭面板时会保存更改。

| Section       | What you can change                                             |
| ------------- | --------------------------------------------------------------- |
| General       | 显示名称、API ID、工具支持、输入和输出类型     |
| Variants      | 具有自己的请求头或请求体的变体                         |
| Configuration | 默认变体、请求头和请求体、token 限制         |
| Cost Tiers    | 每 1M token 的输入、输出、缓存读取和缓存写入价格 |

### 自定义价格

目录模型最初采用 provider 的标价。如果你有议定价格，例如 OpenAI 合同上的折扣，请在 **Cost Tiers** 下覆盖价格，以便用量报告和 [budgets](../budgets/index.md) 与你实际支付的费用一致。

| Field            | List price | Your price |
| ---------------- | ---------- | ---------- |
| Input price      | $2.50      | $2.00      |
| Output price     | $15.00     | $12.00     |
| Cache read price | $0.25      | $0.20      |

你更改的价格会在 provider 页面上高亮显示。使用字段上的 **Restore default value**，或模型上的 **⋯ › Restore...**，即可恢复为标价。

当模型在超过某一上下文大小时收费更高时，例如提示词超过 200K token，添加 **Context** 层级。

### 自定义模型

点击 **Add Model** 添加目录中未包含的模型，并填写其 **Display name** 和 **Model ID**。使用现有模型上的 **⋯ › Duplicate...** 从其设置开始创建。

## OpenCode 模型

**Models** 标签页管理 Console 提供的 [models](../models/index.md)，这些模型从工作区额度中扣费。它的工作方式类似 provider 页面：

- 启用或停用单个模型。
- 关闭 **Free models**，以阻止该工作区使用免费模型。
- 开启 **New models**，以自动启用新的 Console 模型。

通过 **⋯ › Disable** 停用整个 provider，以仅使用你自己的 provider。

## 在 OpenCode 中使用

成员运行 `/connect` 并选择工作区。每个已启用的 provider 会显示为工作区名称后跟 provider 名称，`/models` 会列出其已启用的模型。

```text
Acme Inc. / Anthropic
```

在 **Settings › General** 中开启 **Managed providers only**，为所有人将 OpenCode 限制为仅使用该工作区的 provider。

## 发送身份

当 provider 是你运行的网关时，在其页面上开启 **Send identity**。随后，Console 会向其发送的每个模型请求添加 `x-opencode-actor` 请求头。该请求头标明请求背后的成员或服务账号，因此你的网关可以按发送者记录或限制请求。

```text
x-opencode-actor: eyJhbGciOiJFUzI1NiIsInR5cCI6Im9wZW5jb2RlLWFjdG9yK2p3dCIsImtpZCI6Ii4uLiJ9...
```

- 默认关闭，更改基础 URL 会将其关闭。
- 如果 provider 仍指向厂商自己的 API，例如 `https://api.openai.com/v1`，则不会显示该设置，因为厂商会忽略该请求头。
- Console 会移除客户端发送的任何 `x-opencode-*` 请求头，因此你的网关收到的唯一 `x-opencode-actor` 就是 Console 签名的那个。
- **Test connection** 和模型列表仅使用凭据调用 `GET <base URL>/models`，因此不要在该路由上要求此请求头。

### Token

该请求头是 Console 为每个请求签名的 JWT。

| Field        | Value                                            |
| ------------ | ------------------------------------------------ |
| `alg`        | `ES256`                                          |
| `typ`        | `opencode-actor+jwt`                             |
| `iss`        | `https://opencode.ai/inference`                  |
| `aud`        | provider 的基础 URL，不带末尾斜杠 |
| `iat`, `exp` | `exp` 为 `iat` 之后 120 秒                 |

| Claim                | Value                                                                  |
| -------------------- | ---------------------------------------------------------------------- |
| `sub`                | 成员为 `user_id`，否则为 `service_account_id`                 |
| `workspace_id`       | 请求运行所在的工作区                                       |
| `user_id`, `email`   | 当请求由成员发送时，表示该成员                             |
| `service_account_id` | 当请求由服务账号发送时，表示该服务账号（包括 agent）  |
| `session_id`         | 客户端发送的会话 ID（如果发送了）                              |
| `request_id`         | 客户端在 `x-opencode-log-id` 响应头中收到的 ID |

成员的请求携带如下 payload：

```json
{
  "iss": "https://opencode.ai/inference",
  "aud": "https://llm.example.com/v1",
  "sub": "user_...",
  "workspace_id": "org_...",
  "user_id": "user_...",
  "email": "ada@example.com",
  "session_id": "ses_...",
  "request_id": "019a6e8f-24a0-7b12-9c3d-4e5f6a7b8c9d",
  "iat": 1794500000,
  "exp": 1794500120
}
```

### 验证 token

Console 在 `https://opencode.ai/inference/.well-known/jwks.json` 发布其公钥，并以 `Cache-Control: public, max-age=300` 提供。请检查签名、issuer、audience、类型和时效，然后检查工作区。以下示例使用 [jose](https://github.com/panva/jose)。

```ts
import { createRemoteJWKSet, jwtVerify } from "jose"

const keys = createRemoteJWKSet(new URL("https://opencode.ai/inference/.well-known/jwks.json"))

export async function sender(request: Request) {
  const token = request.headers.get("x-opencode-actor")
  if (!token) throw new Error("Missing x-opencode-actor")
  const { payload } = await jwtVerify(token, keys, {
    issuer: "https://opencode.ai/inference",
    audience: "https://llm.example.com/v1",
    algorithms: ["ES256"],
    typ: "opencode-actor+jwt",
    maxTokenAge: "120s",
    clockTolerance: "5s",
  })
  if (payload.workspace_id !== "org_...") throw new Error("Another workspace")
  return payload
}
```

将 `audience` 设置为保存在 Console 中的 provider 基础 URL（不带末尾斜杠），并将 `org_...` 替换为你 Console URL 中的工作区 ID。Console 会在使用新签名密钥签名之前发布该密钥，因此像 `createRemoteJWKSet` 那样按 `kid` 查找密钥的验证器可以在密钥轮换期间继续工作。

## 停用或移除

打开 provider 的 **⋯** 菜单：

- **Disable** 会向成员隐藏 provider 及其模型，但保留其设置。
- **Remove...** 会删除 provider 及其模型。对话框会显示最近使用过它的用户，并提供 **Disable instead**。

要轮换密钥，请在 provider 页面上点击凭据并输入新密钥。

## 计费

provider 会按 token 向你收费；Console 不会为此扣除额度。Console 仍会使用模型定价记录每个请求及其成本，因此用量报告和 [budgets](../budgets/index.md) 会包含这些费用。

如果想从自己的工具而非 OpenCode 调用 provider，请使用 [Providers API](../api/providers/index.md)。
