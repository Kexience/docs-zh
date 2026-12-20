---
source_url: https://opencode.ai/docs/enterprise
source_hash: sha256:7bbd365917586b57302d21dbadc528948f7ed3595df65a8d03a0e6afc95552c8
translated_at: 2026-12-13T10:35:32+08:00
translation_version: 2
---

# 企业部署

用[策略](../policies/index.md)控制 OpenCode 在组织内机器上能使用什么，并把它放进受管配置，使用户和项目都无法更改。

## 部署

把策略放进系统配置文件：

| 平台    | 文件                                                  |
| ------- | ----------------------------------------------------- |
| macOS   | `/Library/Application Support/opencode/opencode.json` |
| Linux   | `/etc/opencode/opencode.json`                         |
| Windows | `C:\ProgramData\opencode\opencode.json`               |

在 macOS 上，你也可以用 MDM 以 `ai.opencode.managed` 域的受管偏好设置部署它们。在 Windows 上，则改用 Intune 或组策略以 `HKLM\SOFTWARE\Policies\opencode` 的 `Config` 字符串值下发：只有管理员能修改它，而 `C:\ProgramData\opencode` 默认任何用户都能写入，除非你限制其权限。参见[配置文件位置](../config/index.md#locations)。

```jsonc title="/etc/opencode/opencode.json"
{
  "$schema": "https://opencode.ai/config.json",
  "policies": [{ "action": "integration.use", "resource": "opencode", "effect": "deny" }],
}
```

这些文件中的策略优先于用户和项目配置，因此用户或仓库无法放行你拒绝的内容。参见[优先级](../policies/index.md#precedence)。

## 屏蔽免费模型

拒绝未登录的免费档。其他一切仍然可用，用户可以连接自己的 provider 和账号。

```jsonc
{
  "policies": [{ "action": "integration.use", "resource": "opencode", "effect": "deny" }],
}
```

免费档是未关联账号的 `opencode` 集成。已登录的 Console 账号是 `opencode#<account>`，因此这条声明不影响它们。

Console 工作区也可能提供免费模型。要屏蔽它们：

- 在你自己的工作区中，关闭 Console 的 Models 标签页上的 **Free models**。参见 [OpenCode 模型](../console/providers/index.md#opencode-models)。
- 要在所有账号中隐藏免费模型，请在 OpenCode 服务上设置 `OPENCODE_DISABLE_FREE_MODELS=1`。参见[免费模型](../models/index.md#free-models)。

## 只允许使用你的 Console 工作区

只允许连接你组织的 Console 工作区，其他任何东西都无法连接或使用。

```jsonc
{
  "policies": [
    { "action": "integration.connect", "resource": "*", "effect": "deny" },
    { "action": "integration.connect", "resource": "opencode", "effect": "allow" },
    { "action": "integration.use", "resource": "*", "effect": "deny" },
    { "action": "integration.use", "resource": "opencode#org_01M3CAP8H43Z49CER6NT0Y3ZF1", "effect": "allow" },
  ],
}
```

- `/connect` 只列出 OpenCode Console，因此用户可以登录。
- 只有你的工作区可用。免费档、个人 Console 账号、其他组织、来自环境变量的 API key，以及 `opencode.json` 中的 provider 都会被阻止。
- 你工作区的模型、MCP 服务器和 web 搜索可用。在 Console 中修改它们，无需重新部署策略。

把 `org_01M3CAP8H43Z49CER6NT0Y3ZF1` 替换为你工作区的组织 ID。若要同时在工作区中屏蔽免费模型，请在 Console 中关闭 **Free models**。

## 只允许经过批准的 provider

拒绝所有 provider，然后放行你批准的那些。这个示例只允许一个内部的 OpenAI 兼容网关。

```jsonc
{
  "providers": {
    "company-ai": {
      "package": "@opencode/ai/providers/openai-compatible",
      "settings": { "baseURL": "https://ai.company.example/v1" },
    },
  },
  "policies": [
    { "action": "provider.use", "resource": "*", "effect": "deny" },
    { "action": "provider.use", "resource": "company-ai", "effect": "allow" },
  ],
}
```

即使某人拥有某个 provider 的凭证，被拒绝的 provider 也会被移除。参见 [provider](../policies/index.md#providers)。

## 从你的域名提供配置

让每位开发者的 OpenCode 都经由公司的内部 AI 网关，而不经过 OpenCode Console。在 `https://<company>/.well-known/opencode` 托管一份 manifest，每位开发者只需登录一次。

```bash
opencode auth login https://ai.company.example
```

OpenCode 拉取 manifest，执行其中的登录命令，并把命令的输出保存为开发者的凭证。在开发者保持登录期间，manifest 下发的配置会在这台机器上生效。

### Manifest

以 JSON 形式、状态码 200 提供 manifest。

```json title="https://ai.company.example/.well-known/opencode"
{
  "auth": {
    "command": ["company-ai", "token"],
    "env": "COMPANY_AI_KEY"
  },
  "config": {
    "model": "company/coder"
  },
  "remote_config": {
    "url": "https://ai.company.example/opencode.json",
    "headers": { "Authorization": "Bearer {env:COMPANY_AI_KEY}" }
  }
}
```

| 字段                    | 用途                                                                       |
| ----------------------- | -------------------------------------------------------------------------- |
| `auth.command`          | 必填。打印开发者凭证的程序及其参数。                                       |
| `auth.env`              | 必填。`{env:NAME}` 引用该凭证时使用的变量名。                              |
| `config`                | OpenCode 配置，格式与 `opencode.json` 相同。                               |
| `remote_config.url`     | 返回 OpenCode 配置的 URL，可直接返回配置，也可返回 `{ "config": { ... } }`。 |
| `remote_config.headers` | 该请求携带的请求头。                                                       |

当 `config` 与 `remote_config` 同时存在时，远端配置会覆盖相同的设置。没有 `auth` 的 manifest 会被拒绝，`opencode auth login` 会以 `No authentication method found` 失败。

manifest 是公开的，任何人都能读到 `config`。多数场景只需要 `config`，因为网关地址和策略并不保密，而 `{env:NAME}` 会填入每位开发者自己的凭证。只有在配置本身需要保密，或按开发者、按团队不同时，才用 `remote_config`，因为它的 URL 和请求头可以携带开发者的凭证。

manifest 和远端配置会改动每台登录过的机器上的 OpenCode 配置，且 `remote_config` 可以把凭证发送到它的 URL。请从你自己控制的服务器以 HTTPS 提供这两者。

### 凭证

OpenCode 直接运行 `auth.command`，不经过 shell 或终端，因此该命令无法读取输入。

- 它的标准输出去除首尾空白后成为凭证。
- 它的标准错误会在运行时展示给开发者。
- 退出码非零、输出为空，或运行超过 10 分钟，登录即失败。

所有名称等于 `auth.env` 的 `{env:NAME}` 都会解析为该凭证，`remote_config` 和两份配置中都适用。用它来填 provider 的 key。

```jsonc
{
  "providers": {
    "company": {
      "settings": { "apiKey": "{env:COMPANY_AI_KEY}" },
    },
  },
}
```

OpenCode 只保存一次凭证，之后不再运行该命令。key 过期后，开发者需要重新运行 `opencode auth login`。

### 行为

- 配置只在开发者登录期间生效。`opencode auth logout https://ai.company.example` 会移除它，重新登录后第一次成功拉取时又会恢复。
- OpenCode 在每次登录后拉取远端配置，并大约每 10 分钟重新拉取一次 manifest 和远端配置。
- 若某次刷新失败，最近一次解析出的配置继续生效。
- 若 manifest 无法访问，OpenCode 使用最近一次拉取到的 manifest，即使重启后也是如此。

你的设置优先级低于开发者自己的设置，你的策略优先级高于他们的。

- 用户和项目配置会覆盖你的设置，但无法解除你的策略。
- 受管配置会覆盖你的设置，其策略也优先于你的策略。

要让你的网关成为唯一选项，把该端点与受管策略结合使用。集成 ID 就是开发者登录用的那个 URL。

```jsonc title="/etc/opencode/opencode.json"
{
  "policies": [
    { "action": "integration.connect", "resource": "*", "effect": "deny" },
    { "action": "integration.connect", "resource": "https://ai.company.example", "effect": "allow" },
    { "action": "integration.use", "resource": "*", "effect": "deny" },
    { "action": "integration.use", "resource": "https://ai.company.example", "effect": "allow" },
  ],
}
```

### 受管配置还是端点

|          | 受管配置                        | well-known 端点                |
| -------- | ------------------------------- | ------------------------------ |
| 下发方式 | 每台机器上的文件或 MDM 描述文件 | 从你的域名通过 HTTPS 提供      |
| 更新     | 重新部署到每台机器              | 约 10 分钟内被拉取             |
| 凭证     | 开发者自带                      | 由你的登录命令为每位开发者生成 |
| 强制力   | 用户无法修改或移除              | 在开发者登录期间生效           |

需要每台机器都必须遵守的规则时用受管配置；想从一处统一下发网关设置和按人分发的 key 时用端点。

### 示例

这份 manifest 让 OpenCode 走某公司位于 `ai.company.example` 的内部 OpenAI 兼容网关。`company-ai token` 代表你自己的、负责登录并打印 key 的工具。

```json title="https://ai.company.example/.well-known/opencode"
{
  "auth": {
    "command": ["company-ai", "token"],
    "env": "COMPANY_AI_KEY"
  },
  "config": {
    "model": "company/coder",
    "providers": {
      "company": {
        "name": "Company AI",
        "package": "@opencode/ai/providers/openai-compatible",
        "settings": {
          "baseURL": "https://ai.company.example/v1",
          "apiKey": "{env:COMPANY_AI_KEY}"
        },
        "models": {
          "coder": { "name": "Coder" },
          "fast": { "name": "Fast" }
        }
      }
    },
    "policies": [
      { "action": "provider.use", "resource": "*", "effect": "deny" },
      { "action": "provider.use", "resource": "company", "effect": "allow" }
    ]
  }
}
```

- `company-ai token` 只在标准输出打印 key，进度信息走标准错误。
- `models` 的每个键都是你的网关提供的模型 ID。其他 provider 字段见[网关](../providers/index.md#网关)。
- 这些 `policies` 会隐藏其他所有 provider，用户和项目配置都无法解除。
- 若网关从其他请求头读取 key，请在 provider 的 `headers` 中用 `{env:COMPANY_AI_KEY}` 设置。

## 公司登录

让成员用公司的身份提供方登录一次，而不用粘贴 API key。指定了该身份的 provider 和远程 MCP 服务器会在每个请求中带上它的 token，由你的网关来校验。任意 OpenID Connect 提供方都可以；下面[的 Okta](#okta) 是经过测试的配置。

```jsonc title="/etc/opencode/opencode.json"
{
  "$schema": "https://opencode.ai/config.json",
  "identities": {
    "acme": {
      "type": "oidc",
      "name": "Acme SSO",
      "issuer": "https://acme.okta.com/oauth2/<auth-server-id>",
      "client_id": "<client-id>",
      "scope": "openid profile email offline_access",
      "callback_port": 51121,
    },
  },
  "providers": {
    "litellm": { "identity": "acme", "settings": { "baseURL": "https://ai.company.example" } },
  },
  "mcp": {
    "servers": {
      "jira": { "type": "remote", "url": "https://mcp.company.example/jira", "identity": "acme" },
    },
  },
}
```

和其他配置一样下发：写进系统配置文件或用 MDM 推送（见[部署](#部署)），或者放在 manifest 的 `config` 里（见[从你的域名提供配置](#从你的域名提供配置)）。

### 登录

- 在 `/connect` 中，使用该身份的每个 provider 只提供 **Sign in with Acme SSO**。使用它的远程 MCP 服务器在 `/mcps` 中提供相同的登录。
- 一次登录覆盖所有使用该身份的 provider 和 MCP 服务器。它们都显示为已连接，标识为 `alice@acme.com · Acme SSO`。
- OpenCode 会在 token 过期前续期。配合 `offline_access`，只有在身份提供方要求时成员才需要重新登录。
- 从其中任意一处移除登录会登出全部。在重新登录之前，请求会以 `Sign in to Acme SSO in /connect.` 失败。
- 当 OpenCode 通过 SSH、容器或远程服务器运行时，登录后的页面加载不出来。复制它的 URL，粘贴到登录提示中。参见[浏览器在另一台机器上](../mcp-servers/index.md#浏览器在另一台机器上)。

### 身份

`identities` 下的每个条目都是获取 token 的一种具名方式。`oidc` 身份用 OpenID Connect 登录，采用带 PKCE 的授权码流程。

| 字段 | 用途 |
| --- | --- |
| `name` | 必填。显示在登录界面（如 **Sign in with Acme SSO**）和消息中。 |
| `issuer` | 必填。issuer URL。OpenCode 从 `/.well-known/openid-configuration` 读取其端点。 |
| `client_id` | 必填。在身份提供方注册的客户端。请注册为公共客户端。 |
| `client_secret` | 仅用于要求提供它的身份提供方。 |
| `scope` | 默认为 `openid`。加上 `offline_access` 后 OpenCode 才能续期 token。 |
| `token` | `access`（默认）发送访问令牌，`id` 发送 ID 令牌，供校验 ID 令牌的网关使用。 |
| `callback_port` | `http://127.0.0.1:<port>/callback` 重定向所用的端口，在提供方要求固定端口时使用。 |
| `redirect_uri` | 注册的重定向 URI，在它不是 `http://127.0.0.1:<port>/callback` 时使用。 |

`command` 身份会运行一个打印 token 的程序，适用于你已部署、能完成成员登录的工具。它不需要在 `/connect` 中登录。

```jsonc
{
  "identities": {
    "acme": { "type": "command", "name": "Acme SSO", "command": ["acme-auth", "token", "--audience", "ai-gateway"] },
  },
}
```

该程序打印裸 token，或打印含 `token` 和可选 `expires_at`（ISO 8601 或 Unix 秒）的 JSON。它在运行 OpenCode 的机器上执行，不经过 shell。OpenCode 会保留 token 到 `expires_at`，没有该字段则保留 5 分钟。

### 使用身份

- `providers.<id>.identity`：provider 以 `Authorization: Bearer <token>` 发送该身份的 token，替代为它保存或配置的任何 key。
- `mcp.servers.<name>.identity`：远程 MCP 服务器以同样方式获取 token，替代它自己的 OAuth。
- provider 或 model 的 `headers` 中的 `{identity:<id>}`：用于从其他头读取 token 的网关。同时要在 `identity` 中指明该身份，这样 `/connect` 才会提供它的登录。此后 token 只在该头中发送。

```jsonc
{
  "providers": {
    "portkey": { "identity": "acme", "headers": { "x-portkey-api-key": "{identity:acme}" } },
  },
}
```

### Okta

这套配置已与下面的 LiteLLM 和 Kong 一起测试。在 Okta 管理控制台中：

1. 创建一个 **Native Application** 类型的 OIDC 应用集成，授权方式包含 **Authorization Code** 和 **Refresh Token**，并要求 PKCE。把 `http://127.0.0.1:51121/callback` 加为登录重定向 URI，端口要与 `callback_port` 一致。
2. 创建一个自定义授权服务器，audience 设为网关的标识，例如 `api://ai-gateway`。把它的 issuer `https://<okta-domain>/oauth2/<auth-server-id>` 用作 `issuer`。
3. 为该应用添加访问策略，规则允许 Authorization Code 和 Refresh Token 两种授权。
4. 在访问令牌中加入 `email` 和 `groups` 声明，让网关知道登录者是谁、属于哪些组。
5. 把应用分配给允许登录的组。其他人会被 Okta 拒绝，提示 "User is not assigned to the client application"。

把应用的 client ID 用作 `client_id`，`scope` 用 `openid profile email offline_access`。

## AI 网关

让 OpenCode 经过公司的 AI 网关，并让每位开发者用自己的登录访问它。OpenCode 直接支持 [LiteLLM](../providers/index.md#litellm) 和 [Kong AI Gateway](../providers/index.md#kong-ai-gateway)，能识别其模型的限额与能力；LiteLLM 还能列出每个人可用的模型。其他 OpenAI 兼容网关可以当作指明身份的[自定义 provider](../providers/index.md#网关) 使用。

### LiteLLM

配合[公司登录](#公司登录)，LiteLLM 会校验每个人的 token，并由其所在的组决定可用模型。把这份配置下发到每台机器：

```jsonc title="/etc/opencode/opencode.json"
{
  "$schema": "https://opencode.ai/config.json",
  "identities": {
    "acme": {
      "type": "oidc",
      "name": "Acme SSO",
      "issuer": "https://acme.okta.com/oauth2/<auth-server-id>",
      "client_id": "<client-id>",
      "scope": "openid profile email offline_access",
      "callback_port": 51121,
    },
  },
  "providers": {
    "litellm": { "identity": "acme", "settings": { "baseURL": "https://ai.company.example" } },
  },
  "policies": [
    { "action": "provider.use", "resource": "*", "effect": "deny" },
    { "action": "provider.use", "resource": "litellm", "effect": "allow" },
  ],
}
```

在代理上开启 JWT 认证。这需要 LiteLLM 企业版许可；此处以 LiteLLM 1.113.1 测试。

```yaml title="config.yaml"
general_settings:
  enable_jwt_auth: true
  litellm_jwtauth:
    public_key_url: https://<okta-domain>/oauth2/<auth-server-id>/v1/keys
    audience: api://ai-gateway
    user_id_jwt_field: email
    user_email_jwt_field: email
    team_ids_jwt_field: groups
    user_id_upsert: true
    enforce_team_based_model_access: true
```

把代理的 `JWT_ISSUER` 设为同一个 issuer。然后为每个组创建一个 LiteLLM team，以组名作为 team ID，并指定该组可用的模型：

```bash
curl https://ai.company.example/team/new \
  -H "Authorization: Bearer $LITELLM_MASTER_KEY" \
  -H "Content-Type: application/json" \
  -d '{"team_id": "platform", "models": ["platform-coder", "platform-vision"]}'
```

- 登录后，OpenCode 只列出此人所属团队的模型。请求其他模型会以 LiteLLM 的 `team_model_access_denied` 失败。
- LiteLLM 会在首次使用时创建用户，并分别统计用户和团队的消费。
- 为每个可登录的组建一个 team。若某人的组都不匹配任何 team，LiteLLM 会列出全部模型，但拒绝所有请求。

### Kong AI Gateway

这套配置已与 Kong Konnect 的 AI Gateway 2.x 加自管数据面一起测试。配合[公司登录](#公司登录)，Kong 会校验每个人的 token，其所在的组可决定可用模型。把这份配置（连同网关提供的模型）下发到每台机器：

```jsonc title="/etc/opencode/opencode.json"
{
  "$schema": "https://opencode.ai/config.json",
  "identities": {
    "acme": {
      "type": "oidc",
      "name": "Acme SSO",
      "issuer": "https://acme.okta.com/oauth2/<auth-server-id>",
      "client_id": "<client-id>",
      "scope": "openid profile email offline_access",
      "callback_port": 51121,
    },
  },
  "providers": {
    "kong": {
      "identity": "acme",
      "settings": { "baseURL": "https://ai-gateway.company.example/v1" },
      "models": { "gpt-5.4": {}, "claude-sonnet-4-6": {} },
    },
  },
  "policies": [
    { "action": "provider.use", "resource": "*", "effect": "deny" },
    { "action": "provider.use", "resource": "kong", "effect": "allow" },
  ],
}
```

在 Konnect 中：

1. 创建一个 `deployment_type: hybrid` 的 AI 网关，并在你自己的基础设施上运行数据面（`kong/kong-ai-gateway`），把数据面证书注册到网关上。该 API 需要证书的 `title`。
2. 添加一个 `openai` 类型（或你上游的类型）的 AI Model Provider，由它持有上游凭证。客户端从不发送该凭证。
3. 添加 `openid-connect` 类型的 AI Auth Strategy，用于校验身份提供方的 token：

   ```json
   {
     "type": "openid-connect",
     "name": "okta-oidc",
     "display_name": "Okta",
     "config": {
       "issuer": "https://<okta-domain>/oauth2/<auth-server-id>",
       "auth_methods": ["bearer"],
       "audience_required": ["api://ai-gateway"],
       "consumer_claims": [["email"]],
       "consumer_by": ["custom_id"],
       "authenticated_groups_claim": ["groups"],
       "cache_tokens_salt": "<random string>"
     }
   }
   ```

4. 为每个人创建一个 `oauth` 类型的 AI Consumer，用其邮箱作为 `custom_id`。有效 token 若映射不到任何 consumer 会被拒绝。
5. 为每个模型添加一个 AI Model，都挂在 `/v1` 路由上，由请求中的 `model` 选择。挂上该认证策略，并可选择只允许部分组：

   ```json
   {
     "type": "model",
     "name": "claude-sonnet-4-6",
     "display_name": "claude-sonnet-4-6",
     "capabilities": ["generate"],
     "formats": [{ "type": "openai" }],
     "config": { "route": { "paths": ["/v1"], "model": { "body_param": "model", "values": ["claude-sonnet-4-6"] } } },
     "targets": [{ "name": "claude-sonnet-4-6", "provider": "<provider-name>", "config": { "type": "openai" } }],
     "access": { "auth_strategies": ["okta-oidc"], "acls": { "allow": ["platform"] } }
   }
   ```

- 没有有效 token 的请求以 `401` 失败。此人所在组无权使用的模型会以 `Kong AI Gateway denied access to this model: You cannot consume this service.` 失败。
- Kong 向上游发送提供方凭证而不是个人 token，并按 AI Consumer、模型、token 和成本记录每个请求。
- AI Gateway 2.x 没有列出模型的端点，因此按上面的方式在 `models` 中列出。或者添加一个 `http` 类型的 AI Agent，在同一认证策略之后提供 `GET /v1/models` 并返回 OpenAI 模型列表；登录后 OpenCode 会列出这些模型。该列表不按权限过滤，成员可能看到自己无法使用的模型，且该认证策略默认会把个人 token 转发给该 agent 的上游。
- 对于脚本和 CI，路由可以改用 `key-auth` 类型的 AI Auth Strategy。成员在 `/connect` 中输入 key，OpenCode 会把它放进 key-auth 读取的 `apikey` 头；Kong 不接受它作为 bearer token。

## 限制 MCP 服务器和工具

只允许经过批准的 MCP 服务器，并阻止你不希望 agent 运行的工具。

```jsonc
{
  "policies": [
    { "action": "mcp.use", "resource": "*", "effect": "deny" },
    { "action": "mcp.use", "resource": "github", "effect": "allow" },
    { "action": "tool.use", "resource": "shell:git push *", "effect": "deny" },
    { "action": "tool.use", "resource": "read:*/.ssh/*", "effect": "deny" },
  ],
}
```

参见 [MCP 服务器、技能与插件](../policies/index.md#mcp-servers-skills-and-plugins)和[工具](../policies/index.md#tools)。

## 加固模板

把这份模板放进系统配置文件（见[部署](#部署)）。

```jsonc title="/etc/opencode/opencode.json"
{
  "$schema": "https://opencode.ai/config.json",
  "policies": [
    { "action": "tool.use", "resource": "browser:*", "effect": "deny" },
    { "action": "mcp.use", "resource": "*", "effect": "deny" },
    { "action": "mcp.use", "resource": "github", "effect": "allow" },
    { "action": "plugin.use", "resource": "*", "effect": "deny" },
  ],
}
```

- `tool.use` 作用于 `browser:*`，禁止 agent 使用桌面应用内置浏览器。用户自己仍可使用浏览器。
- `mcp.use` 只放行你点名的 MCP 服务器。把 `github` 换成你批准的服务器名。
- `plugin.use` 阻止来自 npm 包和本地路径的插件。为你批准的每个插件在其后补一条 `allow`。

不要在受管配置文件中使用 `{env:…}` 或 `{file:~/…}` [变量](../config/index.md#变量)。环境变量和主目录由用户自己设置，因而它们能控制这些占位符解析出什么。

若还希望每条 shell 命令都需要人工批准，加上这些语句。

```jsonc
{
  "policies": [
    { "action": "experimental.permission.save", "resource": "*", "effect": "deny" },
    { "action": "experimental.tool.auto", "resource": "shell:*", "effect": "deny" },
  ],
}
```

- `experimental.permission.save` 关闭 **Allow always**，并忽略已保存的批准。
- `experimental.tool.auto` 让每条 shell 命令都要询问，即使 agent 自己的规则允许它。

在 Windows 上，默认任何用户都能往 `C:\ProgramData` 下的文件夹里添加文件。用户在你的文件旁放一个 `opencode.jsonc` 或 `plugins` 文件夹，就会被当作受管配置加载。在复制你的配置进去之前，请在提升权限的命令提示符（管理员）中运行以下命令。它们会删除该文件夹及用户放在里面的任何东西（链接会被删除，而不是跟随），再重新创建，然后授予 SYSTEM 和 Administrators 完全控制、其他用户读取权限。这些众所周知的 SID 在任何 Windows 语言下都有效。

```cmd
rmdir /S /Q "C:\ProgramData\opencode" & mkdir "C:\ProgramData\opencode" ^
  && icacls "C:\ProgramData\opencode" /setowner "*S-1-5-32-544" /Q ^
  && icacls "C:\ProgramData\opencode" /inheritance:r /grant:r "*S-1-5-18:(OI)(CI)(F)" /grant:r "*S-1-5-32-544:(OI)(CI)(F)" /grant:r "*S-1-5-32-545:(OI)(CI)(RX)" /Q
```

这些权限只设置在刚由这些命令创建出来的文件夹上。若 `mkdir` 提示文件夹已存在，说明用户的文件没能删掉，什么也没改。请取得该文件夹的所有权，删除它，再重新运行这些命令。

即使你只通过 Console 工作区管理策略，也要运行它们，这样用户无法自行创建该文件夹。

### 远程访问

后台服务监听 `127.0.0.1`，并要求首次启动时自动生成的密码。在有人运行 `opencode pair --remote` 或 `opencode service set remote true` 之前，远程访问处于关闭状态。这两条命令都会通过 `opentunnel.xyz` 下的 OpenTunnel 地址把 OpenCode 暴露到公网。

要关闭远程访问，请把这条语句加入系统配置文件或 MDM 受管偏好设置（见[部署](#部署)）：

```jsonc
{
  "policies": [{ "action": "experimental.server.pair", "resource": "*", "effect": "deny" }],
}
```

之后 OpenCode 会拒绝配对链接、已配对的设备以及其他机器的连接，也不再启动隧道。同一台机器上的 CLI、桌面应用和编辑器仍可正常工作。

受管配置从服务启动那一刻起生效，早于连接 Console，并能阻止隧道启动。Console 工作区策略在启动后异步加载：加载完成后会阻止配对、已配对会话和非回环连接，但不会在重启时阻止隧道启动 —— 这种情况要用受管配置。部署或修改受管语句后，请以每个用户的身份运行 `opencode service restart`，以便停掉正在运行的隧道并关闭已打开的连接。

较旧的客户端会忽略这条语句，而服务设置保存在每个用户自己的配置目录里，用户可以修改。同样以每个用户的身份运行：

1. 运行 `opencode service get remote`。若输出 `true`，运行 `opencode service set remote false`。
2. 运行 `opencode service get hostname`。若输出 `127.0.0.1` 以外的地址，运行 `opencode service unset hostname`。在该策略下，绑定到网络地址的服务甚至会拒绝它自己的本地客户端。
3. 在网络或终端管控中封锁 `opentunnel.xyz` 和 `*.opentunnel.xyz`。即使有人重新打开远程访问，这也仍然有效。

同样方式封锁其他隧道服务，例如 ngrok 和 Cloudflare Tunnel。它们能暴露任意本地端口，包括 OpenCode 的端口。

### Console 工作区

[Console 工作区](../console/index.md#策略)也能阻止浏览器。在工作区的 Policies 页面为 `browser` 添加一条 Tools 规则。

以系统文件作为基线。断开工作区会清除它的策略（见 [Console](../policies/index.md#console)），而系统文件保持不变。若只想允许你的工作区，请同时部署[只允许使用你的 Console 工作区](#只允许使用你的-console-工作区)。

Console 中限制成员只能使用已批准 MCP 服务器的规则，只覆盖工作区提供的服务器。对于机器上配置的服务器，仍需在系统文件中保留 `mcp.use`。

## 验证是否生效

- 以用户身份运行 `/connect` 和 `/models`，确认只出现你允许的内容。
- 检查服务端日志中的警告。校验失败的声明会被丢弃，其余声明仍然生效。
- 被阻止的工具调用会以 `Blocked by configuration policy` 失败（来自 Console 工作区的规则则为 `Blocked by <workspace> 的策略`）。
- 运行 `opencode debug config` 可打印 OpenCode 加载的所有配置来源及其 `policies`。

## 版本

| 动作                                                                    | 需要版本 |
| ----------------------------------------------------------------------- | -------- |
| `integration.connect`、`integration.use`、`mcp.use`、`skill.use`、`plugin.use` | 2.2.3    |
| `websearch.use`                                                         | 2.2.6    |
| 内置浏览器的 `tool.use`                                                  | 2.4.0    |
| `experimental.tool.auto`、`experimental.permission.save`                 | 2.4.4    |
| `experimental.server.pair`                                              | 下个版本 |

较旧的客户端会忽略这些声明。
