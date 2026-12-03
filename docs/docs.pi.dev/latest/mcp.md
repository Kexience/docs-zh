---
source_url: https://docs.pi.dev/latest/mcp
source_hash: sha256:3b81eeec59f456b2d0bc0c26387a0525579a767e4b6e97fff47e5f8048a0a0e8
translated_at: 2026-12-03T10:53:52+08:00
translation_version: 1
---

# MCP 服务器 [#mcp-servers]

Pi 通过 stdio 或可流式 HTTP 连接 [Model Context Protocol](https://modelcontextprotocol.io) 服务器，并把它们的工具和资源提供给模型。

## 快速配置 [#quick-setup]

添加一个本地 stdio 服务器，检查连接，然后启动 Pi：

```bash
pi mcp add filesystem -- npx -y @modelcontextprotocol/server-filesystem .
pi mcp list
pi
```

对于远程服务器：

```bash
pi mcp add docs --url https://example.com/mcp --bearer-token-env-var DOCS_TOKEN
pi mcp list
```

这些命令默认添加用户级服务器。加上 `--local` 或 `-l` 则改为写入项目配置：

```bash
pi mcp add -l tools --env API_KEY='${TOOLS_KEY}' -- uvx tools-mcp
```

在交互式会话中用 `/mcp` 检查连接、登录、重连、更改暴露方式或启用/禁用服务器。在会话之外添加、删除或修改服务器后，运行 `/reload`。

## 配置服务器 [#configure-servers]

Pi 从 `~/.pi/agent/mcp.json` 读取用户级服务器，从 `.pi/mcp.json` 读取项目服务器。项目配置只有在授予[项目信任](security.md#understand-project-trust)后才会读取。同名时项目条目替换用户级条目。

不含 `command`、`url` 或 `type` 的项目条目只覆盖同名用户级服务器的 `enabled`、`exposure` 和 `toolExposure`，其余内容（包括 `env`、`headers` 和 `auth`）保持不变。例如，下面在某个项目中关闭一个用户级服务器：

```json
{
  "mcpServers": {
    "internal-tools": { "enabled": false }
  }
}
```

格式与其他 MCP 客户端一致：

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "."]
    },
    "docs": {
      "url": "https://example.com/mcp",
      "headers": { "Authorization": "Bearer ${DOCS_TOKEN}" },
      "description": "Search and read the product documentation"
    }
  }
}
```

把 `"$schema": "https://pi.dev/schemas/mcp.schema.json"` 加入 `mcp.json` 可获得编辑器校验与补全。Pi 在加载时保留未知字段，因此拼错的字段名会静默改变行为；schema 会在编辑器中标记出来。

stdio 服务器使用 `command`、`args`、`env` 和 `cwd`。相对 `cwd` 相对于会话目录解析。`command`、某个参数或 `cwd` 开头的 `~/` 表示主目录。

HTTP 服务器使用 `url`、`headers`、`oauth`（见[用 OAuth 认证](#authenticate-with-oauth)）和 `auth`（见[发送提供商令牌而非 OAuth](#send-a-provider-token-instead-of-oauth)）。不支持旧版 SSE 传输。

两种服务器类型都支持：

- `timeout`：每个请求的超时秒数（默认 60）。进度通知会重置它。
- `protocol`：设为 `"2026-07-28"` 表示只使用无状态 MCP 修订版（见[协议版本](#protocol-versions)）。默认 `"auto"`。
- `enabled: false`：保留条目但不连接。
- `exposure` 和 `toolExposure`：控制工具如何到达模型（见[控制工具暴露](#control-tool-exposure)）。
- `description`：用一句话说明该服务器提供什么。它会在系统提示词中列出该服务器（见[控制工具暴露](#control-tool-exposure)），工具搜索据此排序该服务器的工具，codemode 的 `describeNamespace()` 也会返回它。没有它时，服务器连接后使用其指令的第一行。

个人服务器和带凭据的服务器请放在用户级文件中。项目文件只用于项目所需的服务器，且仅在受信任的项目中使用。

### 配置规则 [#configuration-rules]

- 服务器名只能包含字母、数字、`_` 和 `-`。工具名为 `mcp__<server>__<tool>`，其中除字母、数字和 `_` 之外的每个字符都替换为 `_`；若某服务器的工具名因此冲突，这些工具都加上哈希后缀。仅因 `-` 与 `_` 不同的服务器名视为同一服务器：第二个会被拒绝，且 `mcp.json` 中的服务器会覆盖已注册的服务器。
- `type` 可选。`command` 选择 stdio，`url` 选择可流式 HTTP。存在时，`type` 必须是 `stdio`、`http` 或 `streamable-http`。
- 拒绝 `sse`。文档中提供 SSE 端点的服务器通常也提供可流式 HTTP，常见于 `/mcp` 而非 `/sse`。
- `command` 是一个可执行文件，`args` 包含其参数。它不是 shell 命令字符串。
- `env` 和 `headers` 的值可以使用 `${GITHUB_TOKEN}` 等环境变量，也可以用 `!command` 运行命令，但该命令必须构成整个值，例如 `"Authorization": "!echo Bearer $(gh auth token)"`。
- 无效条目会被报告并跳过，不影响其他服务器连接。

`pi mcp add` 和 `pi mcp remove` 覆盖了 shell 中的常见改动。其选项见 [MCP 命令](cli.md#mcp-commands)。

### 检查或更改服务器 [#inspect-or-change-a-server]

`/mcp` 列出已配置的服务器及其状态、工具数量、暴露方式和配置来源。需要处理的服务器排在最前。选择一个服务器可查看其工具与连接详情、重连、登录或登出、更改暴露方式，以及启用或禁用。

暴露方式和启用状态的改动会写回定义该服务器的文件，而不会替换无关内容。在受信任项目中，“Enable in this project”和“Disable in this project”会为用户级服务器添加项目覆盖；此后对该服务器的改动会写入该覆盖。被禁用的服务器仍会列出。在交互式 TUI 之外，`/mcp` 打印服务器状态；`/mcp login <server>`、`/mcp logout <server>` 和 `/mcp reconnect <server>` 直接执行相应操作。

shell 命令无需会话即可工作：`pi mcp add`、`pi mcp remove`、`pi mcp list`、`pi mcp login` 和 `pi mcp logout`。shell 命令不加载扩展。

### 诊断连接问题 [#diagnose-connection-problems]

运行 `pi mcp list` 连接每个已启用的服务器，并打印其状态、工具和错误。当条目无效或某个已启用服务器未连接时，它以状态 1 退出。`/mcp` 显示完整连接错误，以及失败的 stdio 服务器 stderr 的末尾内容。

Pi 在启动后一次性报告配置错误、连接失败和所需登录。服务器日志通知会以 `<time> [<server>] <level> <logger>: <message>` 追加到 `~/.pi/agent/mcp.log`。文件超过 5 MB 后会转为 `mcp.log.1`。

会话开始时，Pi 在后台连接每个已启用的服务器。服务器连接后其工具才出现；`codemode` 描述不列出它们，因此不会随服务器连接而变化。第一条提示词最多等待 10 秒，且只等待带 `direct` 工具的服务器（这些工具必须在其请求中声明）。其他服务器在需要时才等待：codemode 脚本会等待它点名的服务器（`mcp__<server>`），当调用 `searchTools()` 或读取 `ALL_TOOLS` 时等待所有服务器；`tool_search` 和资源工具也会等待所有服务器。HTTP 网络错误和临时状态（408、429 和 5xx）重试两次。断开的连接显示为已断开，并在下次调用时重连。服务器宣布工具列表变化时，新工具被添加，撤回的工具变为不可达。

停止 stdio 服务器时会关闭其 stdin、发送 SIGTERM，然后向其进程组发送 SIGKILL。这也会停止通过 `npx` 或 `uvx` 等包装器启动的服务器。

### 协议版本 [#protocol-versions]

MCP `2026-07-28` 是无状态修订版，没有早期修订版的 `initialize` 握手。由于早期修订版的服务器期望它，Pi 总会以 `initialize` 开始连接，因此它们照常工作。同时支持两种修订版的服务器会回应它并使用较早的版本：旧服务器遇到不认识的请求就会出错（mcp 1.9.4 之前的 Python 服务器会停止响应），因此 Pi 不会询问它们是否也支持 `2026-07-28`。

拒绝 `initialize` 的服务器会用 `server/discover` 询问，并以 `2026-07-28` 通信。若 stdio 服务器在拒绝 `initialize` 后退出，或在该进程上拒绝 `server/discover`，则会以 `2026-07-28` 再启动一次。

设置 `"protocol": "2026-07-28"` 即可对同时支持两种版本的服务器使用无状态修订版。

对于 `2026-07-28` 服务器，Pi 会回应它们对工作区根的请求，并让需要其他输入（elicitation 或 sampling）的工具调用失败，因为 Pi 不支持这些功能。Pi 通过 `subscriptions/listen` 流跟踪它们的工具列表变化，并在流结束时重新打开。

## 从其他客户端迁移配置 [#migrate-configuration-from-another-client]

把转换后的条目移到 `mcp.json` 的 `mcpServers` 下，然后运行 `pi mcp list` 验证。

| 客户端 | 转换 |
|---|---|
| Claude Desktop、Claude Code 或 Cursor | 复制现有的 `mcpServers` 条目。 |
| VS Code | 从顶层 `servers` 对象移出一个条目，并把 `${input:...}` 提示替换为 `${NAME}` 环境变量。 |
| Codex | 把 `[mcp_servers.<name>]` 中的 `command`、`args`、`env`、`url` 等 TOML 字段转换为 JSON。 |
| OpenCode | 把 `"type": "local"` 转换为 stdio 条目，把其 `command` 数组拆成 `command` 和 `args`，把 `environment` 改名为 `env`，并把 `{env:NAME}` 换成 `${NAME}`。把 `"type": "remote"` 转换为 URL 条目。 |

## 用 OAuth 认证 [#authenticate-with-oauth]

使用 OAuth 的远程服务器（如 Sentry）无需在 `mcp.json` 中配置凭据：

```json
{
  "mcpServers": {
    "sentry": { "url": "https://mcp.sentry.dev/mcp" }
  }
}
```

当服务器拒绝未认证连接时，`/mcp` 会显示需要登录。选择“Sign in”、运行 `/mcp login sentry` 或运行 `pi mcp login sentry`。Pi 打开授权页并等待批准。如果浏览器在另一台机器上（例如通过 SSH），请把重定向后的 URL 粘贴到登录界面。正在运行的会话会在下一轮使用新凭据。

Pi 通过其 Client ID Metadata Document 或注册客户端来向授权服务器表明身份，把令牌存放在 `~/.pi/agent/mcp-auth.json`，并在访问令牌过期或被服务器拒绝时刷新。如果服务器之后请求额外 scope，Pi 会再次要求登录。登出会删除已保存的凭据。

凭据属于服务器名和 URL。同一 URL 但名称不同的服务器（例如按账号区分）分别登录；不同 `mcp.json` 文件中同名同 URL 的服务器共享一次登录。

OAuth 适用于既未配置 `Authorization` 头也未配置 `auth` 的 HTTP 服务器。对于不支持动态客户端注册的服务器，请配置已注册的客户端：

```json
{
  "mcpServers": {
    "example": {
      "url": "https://mcp.example.com/mcp",
      "oauth": { "clientId": "my-client", "clientSecret": "${EXAMPLE_SECRET}", "callbackPort": 8765 }
    }
  }
}
```

重定向 URI 必须与注册的 URI 一致。`callbackPort` 使用 `http://127.0.0.1:<port>/callback`。要使用其他 URI，请设置 `callbackUrl`；它必须在 `localhost`、`127.0.0.1` 或 `[::1]` 上使用 HTTP。Pi 会原样发送它。当 `callbackUrl` 省略端口时，Pi 使用 `callbackPort` 或一个空闲端口，并按 RFC 8252 对回环重定向的允许把它加入 URI。`clientSecret` 可选，可以使用环境变量或命令。

对于不公布所需 scope 的服务器，把 `scope` 设为空格分隔的列表。否则 Pi 请求公布的 scope。之后的 scope 请求会加到配置值上。

Pi 以 `pi` 注册。部分服务器只接受已知客户端的注册。设置 `clientName` 可发送其他名称：

```json
{
  "mcpServers": {
    "figma": { "url": "https://mcp.figma.com/mcp", "oauth": { "clientName": "Claude Code" } }
  }
}
```

该名称只在 Pi 注册客户端时发送。要以新名称重新注册，请先登出。

没有 `clientId` 时，若授权服务器声明支持面向公共客户端的文档，Pi 会在 pi.dev 上用其 Client ID Metadata Document 表明身份。否则它动态注册客户端。已注册的客户端只要重定向 URI 匹配就会继续使用，直到你登出。使用文档时，客户端 ID 为 `https://pi.dev/oauth/client.json`，重定向 URI 为 `http://127.0.0.1:<port>/callback`。如果授权服务器在授权响应中不发送 `iss` 参数（RFC 9207），Pi 会改用针对该 MCP 服务器的文档和重定向路径：`https://pi.dev/oauth/<id>/client.json` 与 `http://127.0.0.1:<port>/callback/<id>`。

当设置了 `clientName`，或 `callbackUrl` 不是在 `localhost`/`127.0.0.1` 上的 `/callback` 时，Pi 会注册而不是使用文档。设置 `clientRegistration` 可选择方式：`auto`（默认，如上所述）、`dcr` 总是注册、`cimd` 总是使用文档。使用 `cimd` 时，若授权服务器不支持面向公共客户端的文档，登录会失败。授权页报告客户端无效时请使用 `dcr`：

```json
{
  "mcpServers": {
    "example": { "url": "https://mcp.example.com/mcp", "oauth": { "clientRegistration": "dcr" } }
  }
}
```

`pi mcp add --oauth-client-registration <mode>` 在添加服务器时设置它。`cimd` 不能与 `clientId` 或 `clientName` 组合使用，且 `callbackUrl` 必须使用 `localhost` 或 `127.0.0.1` 及路径 `/callback`。

Pi 通过服务器的受保护资源元数据（RFC 9728）找到授权服务器，并检查授权服务器元数据是否指明预期的签发方（RFC 8414）。有些服务器公布的授权服务器错误或根本没有，导致登录打开不存在的页面。把 `authServerMetadataUrl` 设为正确授权服务器的元数据文档：

```json
{
  "mcpServers": {
    "example": {
      "url": "https://mcp.example.com/mcp",
      "oauth": { "authServerMetadataUrl": "https://example.okta.com/.well-known/openid-configuration" }
    }
  }
}
```

Pi 会使用该文档而非发现机制，并将其视为已配置而直接信任，因此只应指向你信任的文档。URL 必须使用 HTTPS，`localhost`、`127.0.0.1` 或 `[::1]` 除外。

### 发送提供商令牌而非 OAuth [#send-a-provider-token-instead-of-oauth]

对于接受 Pi [提供商](providers.md)凭据（你通过 `/login` 登录或为其配置密钥的提供商）的服务器，请设置 `auth` 而不是配置 OAuth：

```json
{
  "mcpServers": {
    "internal": { "url": "https://mcp.example.com/mcp", "auth": { "provider": "mycompany" } }
  }
}
```

Pi 会把提供商的当前凭据作为 bearer `Authorization` 头发送，并在每次 MCP 调用时重新查找，因此刷新后的凭据无需重连即可生效。服务器返回 401 时，Pi 报告需要 `/login <provider>`。该凭据会发往 `url`：因此 `auth` 只允许出现在用户级 `mcp.json` 中，项目配置无法把已保存的凭据导往它选择的 URL；而且 `url` 必须使用 HTTPS，`localhost`、`127.0.0.1` 或 `[::1]` 除外。

## 控制工具暴露 [#control-tool-exposure]

每个服务器工具都注册为 `mcp__<server>__<tool>`。服务器的 `exposure` 决定模型如何到达它：

| 暴露方式 | 行为 | 典型用途 |
|---|---|---|
| `codemode`（默认） | 可从 [`codemode`](cli.md#tools) 脚本调用，但既不向模型声明，也不在 codemode 描述中列出。脚本通过 `searchTools()`、`describeTool()` 或 `ALL_TOOLS` 找到工具。 | 通用 MCP 服务器，尤其适合脚本应组合或过滤调用的场景。 |
| `deferred` | 直到 [`tool_search`](cli.md#tools) 为下一次模型调用加载出匹配项才声明。 | 工具应在发现后直接调用的大型服务器。 |
| `direct` | 像内置工具一样向模型声明，也可从 codemode 调用。 | 小型、高频使用的工具集。 |
| `hidden` | 注册但不可达。 | 应保持不可用的服务器或工具。 |

`codemode-deferred` 可作为 `codemode` 的别名使用。

带 `codemode` 或 `deferred` 工具的服务器会列在系统提示词的 `mcp_servers` 部分，并说明如何到达其工具，以及配置的 `description` 中的一行（连接后则取服务器指令）。Pi 在提示词开始时更新该部分，且在对带 `direct` 工具的服务器等待之后进行。当它发生变化时（例如某服务器已连接、其摘要变得可用），Pi 会把新的部分追加到对话中，而不是修改工具声明，从而让较早的消息保持缓存。`describeNamespace()` 和 `searchTools()` 的 `namespace` 选项接受 `mcp__dev-radius`、`mcp__dev_radius`、`dev-radius` 或 `dev_radius`。

当带 `codemode` 暴露方式的服务器连接时，Pi 激活 `codemode`。对于带 `deferred` 暴露方式的服务器，Pi 激活 `tool_search`。若想让模型无需搜索就能看到某个工具，请通过 `toolExposure` 给它 `direct` 暴露方式。

`toolExposure` 为单个工具覆盖服务器暴露方式。键是精确的服务器工具名，或 `*` 可匹配任意字符的模式。精确名称优先于模式；模式之间先匹配者优先。带 `hidden` 暴露方式的服务器可以只暴露选定的工具：

```json
{
  "mcpServers": {
    "github": {
      "url": "https://api.githubcopilot.com/mcp/",
      "exposure": "deferred",
      "toolExposure": {
        "search_code": "direct",
        "get_*": "codemode",
        "delete_*": "hidden"
      }
    }
  }
}
```

`pi mcp list` 会标记暴露方式与其服务器不同的工具。`/mcp` 的 Tools 视图也显示实际生效的暴露方式。

带 `codemode` 或 `deferred` 暴露方式的工具可通过任一间接机制到达：codemode 脚本可调用它们，`tool_search` 可加载它们。codemode 调用不依赖当前启用的工具集，因此在 `/tree`、恢复和分叉后仍可用。由 `tool_search` 加载的工具会记录在转录中，并在该分支保持声明。

`--tools` 不会移除 MCP 工具，除非其中某项以 `mcp__` 开头；`pi --tools read,codemode,'mcp__radius__*'` 只保留 `radius` 的工具。`--exclude-tools` 接受相同的模式，`--no-mcp` 在单次运行中禁用 MCP（见[工具](cli.md#mcp-tools)）。

要在没有 MCP 服务器时保持 `codemode` 启用，请把 `"defaultTools": ["+codemode"]` 加入[设置](settings.md#tools)。要阻止自动激活 codemode，请在 `mcpServers` 旁设置 `"autoEnableCodemode": false`。项目值覆盖用户级值。当 `codemode` 和 `tool_search` 都未激活且非 direct 工具无法调用时，Pi 会警告一次。

超过 20 KB 的文本结果到达模型时，中间部分会被移除并标记为 `…N chars truncated…`。完整文本保存到结果中点名的临时文件。codemode 脚本收到完整结果，并可在把输出返回给模型前缩减它。

codemode 脚本收到完整的 MCP `CallToolResult`，包括 `content`、`structuredContent` 和 `isError`。带 `isError` 的结果在脚本内正常解析，但直接调用时会报告为错误。`image(result.content[0])` 可转发图片块。服务器指令不属于任何工具描述；脚本用 `describeNamespace("mcp__<server>")` 读取它们，该调用也会返回服务器的工具名。

## 使用资源 [#use-resources]

当已连接的服务器提供[资源](https://modelcontextprotocol.io/specification/2025-11-25/server/resources)时，Pi 会添加 Codex 和 OpenCode 使用的资源工具：

- `list_mcp_resources` 以 JSON 列出资源：`{ server?, resources: [{ server, uri, name, ... }], nextCursor? }`。带 `server` 时列出一页；`cursor` 继续下一页。不带 `server` 时列出每个服务器的所有资源。
- `list_mcp_resource_templates` 列出服务器未直接列出的资源的 URI 模板。
- `read_mcp_resource` 按 `server` 和 `uri` 读取资源。文本以文本到达模型，图片以图片到达。其他二进制资源保存到临时文件，模型收到路径。脚本收到 `{ server, uri, contents }`。

这些工具可到达每个已启用、非隐藏且带资源的服务器。其暴露方式取这些服务器中最宽的一种：先是 `direct`，然后是 `codemode` 或 `deferred`。工具结果中的资源链接会标明 `read_mcp_resource` 和服务器。

MCP Apps 的资源（以 `ui://` URI 或 `text/html;profile=mcp-app` 标识）会被省略，因为 Pi 不渲染它们。资源图标同样省略。

读取和列出资源在遇到临时 HTTP 错误（408、429 或 5xx）后重试一次。工具调用不重试，因为服务器可能已经执行过。

## 权限 [#permissions]

每次 MCP 调用都经过 Pi 的工具管线。因此扩展的 `tool_call` 和 `tool_result` 处理器（包括权限门）对 MCP 工具同样生效。从 codemode 脚本发起的调用会携带 codemode 调用 ID 作为 `parentToolCallId`。

`pi.getAllTools()` 报告每个服务器声明的注解：`readOnlyHint`、`destructiveHint`、`idempotentHint` 和 `openWorldHint`。权限扩展可用这些提示决定哪些调用需要确认（见[工具暴露](extensions.md#tool-exposure)）。资源工具标记为只读。

## 扩展与 SDK [#extensions-and-sdk]

### 从扩展添加服务器 [#add-servers-from-extensions]

扩展可以用 `pi.registerMcpServer(name, config)` 为当前会话添加服务器，形状与 `mcpServers` 条目相同（见[扩展中的 MCP 服务器](extensions.md#mcp-servers)）。注册的服务器像已配置的服务器一样连接，并在 `/mcp` 中以该扩展为来源出现。

对启用状态或暴露方式的更改仅作用于当前会话。同名的文件配置服务器优先，`/mcp` 会列出被覆盖的注册项。`pi mcp` shell 命令不加载扩展，只能看到文件配置的服务器。

### 替换内置 MCP 支持 [#replace-the-built-in-mcp-support]

注册 `/mcp` 的已安装扩展（如 `pi-mcp-adapter`）会替换会话的内置 MCP 支持。此后 Pi 在会话中不读取 `mcp.json`，也不连接其服务器，`/mcp` 归该扩展所有。移除该扩展即可恢复内置行为。要在没有替代实现的情况下禁用内置 MCP 支持，可在 `pi config` 的 Built-in 下禁用 `mcp`，或在[设置](settings.md#resources)中设置 `"extensions": ["-builtin:mcp"]`。`--no-mcp` 在单次运行中禁用它。

类似地，注册 `codemode` 或 `tool_search` 的扩展会替换同名的内置工具。只有当它声明 [`reachesTools`](extensions.md#tool-exposure) 时，Pi 才会为 MCP 服务器激活替代实现，并仅在需要时等待其调用所需的服务器。shell 级的 `pi mcp` 命令始终使用内置实现。

### 在 SDK 中使用 MCP [#use-mcp-from-the-sdk]

SDK 会话不加载内置扩展。请把 MCP 扩展、为 `codemode` 服务器准备的 codemode 扩展，以及为 `deferred` 服务器准备的 tool-search 扩展加入资源加载器。见 [Codemode 与 MCP](sdk.md#codemode-mcp)。
