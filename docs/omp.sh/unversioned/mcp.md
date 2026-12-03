---
source_url: https://omp.sh/docs/mcp
source_hash: sha256:239beb5a4aa1029f906fb487949bce415ee5ca7e979c9589a6cf7e95b7a58747
translated_at: 2026-12-03T10:51:55+08:00
translation_version: 1
---

# MCP 服务器

> 通过 Model Context Protocol 服务器把 omp 接到问题跟踪器、数据库和其他外部工具上。

MCP 服务器是一个程序或托管服务，通过 Model Context Protocol 发布工具。当某个服务已经提供 MCP 服务器、而你想让 omp 使用它时，加一个。配置一次，然后用日常语言提出工作。

MCP 用于别人已经做好的工具。想打包自己的提示词或脚本，用[技能](skills.md)。想添加用 TypeScript 写的工具，见[编写扩展](extension-authoring.md)。

## 添加第一个服务器

在会话里运行引导式设置：

```text
/mcp add
```

向导会问名称、omp 如何到达该服务器（**Local command**、**Remote server** 或 **Server-sent events**）、如何认证，以及保存到哪里：**Every project** 或 **This project**。

如果你已经知道细节，用一行添加服务器：

```text
/mcp add filesystem -- npx -y @modelcontextprotocol/server-filesystem /Users/alice/Documents
/mcp add acme --url https://mcp.example.com/mcp
```

然后检查它是否连接：

```text
/mcp test filesystem
```

现在提出工作即可。你不需要点名该服务器的工具：

> Summarize the Markdown files in my Documents folder.

一行形式接受这些参数：

| 参数 | 作用 |
|---|---|
| `--scope project` 或 `--scope user` | 为该项目或为所有项目保存。 |
| `--url <url>` | 添加远程服务器。 |
| `--transport http` 或 `--transport sse` | 选择远程传输方式。`http` 是默认。 |
| `--token <token>` | 为远程服务器发送 bearer token。需要 `--url`。 |
| `-- <command...>` | 添加用该命令启动的本地服务器。 |

## 编辑配置文件

`/mcp add` 写一个你也能手工编辑的 JSON 文件：

| 作用域 | 文件 |
|---|---|
| 本项目 | `.omp/mcp.json` |
| 所有项目 | `~/.omp/agent/mcp.json` |
| 命名 profile | `~/.omp/profiles/<name>/agent/mcp.json` |

一个含本地服务器和远程服务器的文件：

```json
{
  "$schema": "https://raw.githubusercontent.com/can1357/oh-my-pi/main/packages/coding-agent/src/config/mcp-schema.json",
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/Users/alice/Documents"]
    },
    "github": {
      "type": "http",
      "url": "https://api.githubcopilot.com/mcp/"
    }
  }
}
```

改完文件后，运行 `/mcp reload`。

| 字段 | 适用于 | 作用 |
|---|---|---|
| `command`、`args`、`env`、`cwd` | 本地服务器 | omp 启动的程序、其参数、环境和工作目录。 |
| `type` | 全部 | `stdio`（本地，默认）、`http`（Streamable HTTP）或 `sse`（较旧的远程服务器）。 |
| `url`、`headers` | 远程服务器 | 端点与任何请求头。 |
| `oauth` | 远程服务器 | OAuth 客户端与回调设置。见[用 OAuth 登录](#用-oauth-登录)。 |
| `enabled` | 全部 | 设为 `false` 保留条目但不连接。 |
| `timeout` | 全部 | 请求超时毫秒数。`0` 关闭超时。默认工具调用 10 分钟，其他一切 30 秒。 |
| `instructions` | 全部 | 设为 `false` 可不让服务器自己的指令进入系统提示词。其工具仍然可用。 |

服务器用 `command` 或 `url` 之一，不能两者都用。

## omp 在哪里找到服务器

omp 从这些地方读取服务器定义，优先级从高到低：

1. 项目里的 `.omp/mcp.json`，然后是用户 `mcp.json`。
2. 已安装的 omp 扩展包。
3. 项目里的 `.claude/mcp.json` 或 `.claude/.mcp.json`。
4. 声明 MCP 服务器的已安装[插件](plugins.md)，以及项目里的 `.codex/config.toml`。
5. 项目里的 `opencode.json` 或 `opencode.jsonc`。
6. 项目根的 `mcp.json` 或 `.mcp.json`。

两个来源定义同一个服务器时，第一个获胜。定义不会合并。`/mcp list` 显示每个服务器及其来源文件。

omp 只从项目目录读取其他工具的配置。它从不读它们的家目录配置，也从不写它们的文件。要停止加载所有项目级来源，把 `mcp.enableProjectConfig` 设为 `false`。

## 传递 token 与 API key

本地服务器的凭据放进 `env`，远程服务器的放进 `headers`。引用变量而不是提交密钥：

```json
{
  "mcpServers": {
    "acme": {
      "type": "http",
      "url": "https://mcp.example.com/mcp",
      "headers": { "Authorization": "Bearer ${ACME_TOKEN}" }
    }
  }
}
```

omp 用三种方式解析值：

| 你写的 | omp 使用 |
|---|---|
| 服务器条目里任何位置的 `${VAR}` 或 `${VAR:-default}` | 该变量的值，或默认值。 |
| `env` 或 `headers` 里恰好是一个变量名的值，例如 `"GITHUB_TOKEN"` | 该变量已设置时的值。 |
| 以 `!` 开头的 `env` 或 `headers` 值 | 其后 shell 命令去掉首尾空白后的输出。omp 在服务器重连或返回 401/403 时会再次运行它，因此短命 token 也能持续工作。 |

## 用 OAuth 登录

对使用 OAuth 的远程服务器，不写 token，运行：

```text
/mcp reauth acme
```

omp 打开登录页，并把凭据与其他登录一起存储，而不是存进 `mcp.json`。运行 `/mcp unauth acme` 移除它。

凭据与你的 profile 和服务器 URL 绑定。团队可以把服务器定义提交到 `.omp/mcp.json`，每个人以自己身份登录。

如果 provider 需要注册客户端或特定 scope，加一个 `oauth` 块：

```json
{
  "mcpServers": {
    "acme": {
      "type": "http",
      "url": "https://mcp.example.com/mcp",
      "oauth": {
        "clientId": "${ACME_CLIENT_ID}",
        "scope": "read:issues write:issues"
      }
    }
  }
}
```

| `oauth` 字段 | 作用 |
|---|---|
| `clientId`、`clientSecret` | 在 provider 注册的 OAuth 应用。 |
| `scope` | omp 请求的确切 scope，空格分隔。它替换服务器宣称的 scope。当登录因服务器要求你的客户端无权请求的 scope 而失败时，设置它。 |
| `redirectUri`、`callbackPort`、`callbackPath` | 登录后 provider 把你送回哪里。本地监听器默认端口 `3000`、路径 `/callback`。 |
| `prompt` | OAuth 的 `prompt` 参数，例如 `consent` 或 `select_account`。 |

你自己设置的 `Authorization` 头优先于已存的 OAuth 凭据。运行 `/mcp reauth` 之前先移除过期的头。

## 管理服务器

| 命令 | 作用 |
|---|---|
| `/mcp list` | 显示每个服务器、来源文件及其状态。 |
| `/mcp test <name>` | 试连接并报告结果。按 `Esc` 取消。 |
| `/mcp reload` | 重新读取所有配置文件并重连。 |
| `/mcp reconnect <name>` | 重启一个服务器。 |
| `/mcp enable <name>` | 打开一个服务器。 |
| `/mcp disable <name>` | 关闭一个服务器，包括来自其他工具配置的。 |
| `/mcp remove <name> [--scope project\|user]` | 从 omp 配置文件删除一个服务器。默认作用域是 `project`。 |
| `/mcp reauth <name>` | 用 OAuth 重新登录。 |
| `/mcp unauth <name>` | 移除已存的 OAuth 凭据。 |
| `/mcp resources` | 列出已连接服务器发布的资源。 |
| `/mcp prompts` | 列出已连接服务器发布的提示词。每个都是名为 `/<server>:<prompt>` 的斜杠命令。 |
| `/mcp notifications` | 显示哪些服务器发送资源更新。 |
| `/mcp help` | 显示命令列表。 |

`/mcp list` 把每个服务器标为 **connected**、**connecting**、**not connected**、**inactive** 或 **disabled**。

服务器工具对模型显示为 `mcp__<server>_<tool>`。你可以在 `/tools` 里看到它们。

## 跨会话共享服务器

omp 不会为每个会话启动每个服务器的独立副本。一个后台服务 omp daemon 托管你的 MCP 服务器，每个会话附加到它。服务器在会话第一次调用它时启动，而不是 omp 启动时。

服务器如何共享取决于服务器：

- 无状态服务器运行一次，为所有配置匹配的会话服务。它闲置五分钟后停止，下次调用再启动它。
- 保持逐连接状态的服务器每个会话一个进程，会话结束时停止。

omp 会识别服务器属于哪种。`/mcp list` 显示每个服务器的状态，例如 **running, pid 4821, shared by 3 sessions**。

两个会话只有在本地服务器的命令、参数、工作目录和 `env` 值都匹配时才共享它。没有 `cwd` 的服务器按项目共享。请给不依赖项目的服务器设置 `cwd`，这样你所有项目共用一个进程。

| 设置项 | 默认值 | 作用 |
|---|---|---|
| `mcp.shared` | `true` | 在 daemon 里托管服务器并跨会话共享。为 `false` 时每个 omp 进程跑自己的。 |
| `mcp.idleStopMinutes` | `5` | 共享服务器闲置这么多分钟后停止。 |
| `mcp.startupTimeoutMs` | `250` | 启动时等待服务器报告工具多久。`0` 等到每个连接就绪。 |

## omp 用自己工具替代的服务器

omp 会跳过几个其职责已由内置工具承担的服务器：

- Codex 的 `node_repl` 服务器，只要 omp 自己的 `eval` 工具能运行 JavaScript。
- Playwright、Puppeteer 这类浏览器自动化服务器，只要内置[浏览器](web.md)开着。

`/mcp list` 会在 **Replaced by built-ins** 下显示被跳过的 `node_repl`。要照旧连接它：

```text
/mcp enable node_repl
```

把 `mcp.builtinTransforms` 设为 `false` 可停止替换 `node_repl`。想用浏览器 MCP 服务器代替内置浏览器，把 `browser.enabled` 设为 `false`。

## 服务器向你提问时

服务器可以在工具调用中途向你索取输入，例如选一个工作区或确认某个操作。omp 把该请求显示为表单。你可以提交、拒绝或取消。表单打开时你发新消息，omp 会把表单视为取消，工具调用继续。

表单需要交互式会话。在打印模式和其他无头运行里，omp 告诉服务器无法提问。

## 让 omp 在会话中途连接服务器

你可以让 omp 不编辑任何文件就连上一个服务器：“Mount the MCP server at `https://mcp.example.com/mcp` as `acme`。” omp 为当前会话连接它，连接后其工具即可用。如果服务器需要 OAuth，omp 打开登录页并等你。挂载的服务器会出现在 `/mcp list`，会话结束时消失。想保留请用 `/mcp add`。

## 其他设置

| 设置项 | 默认值 | 作用 |
|---|---|---|
| `mcp.enableProjectConfig` | `true` | 从项目级文件加载服务器。 |
| `mcp.evalNamespaces` | `false` | 把每个服务器作为 `eval` 工具内的命名空间交给模型，而不是独立工具。服务器发布很多工具时有用。 |
| `mcp.renderMarkdownResults` | `true` | 在对话记录里把文本结果渲染为 Markdown。 |
| `mcp.notifications` | `false` | 把服务器的资源更新加入对话。 |
| `mcp.notificationDebounceMs` | `500` | omp 在加入资源更新前合并它们多久。 |

`OMP_MCP_TIMEOUT_MS` 为一个 omp 进程覆盖每个服务器的 `timeout`。

## 保持安全

- 本地服务器以你的用户权限运行。打开一个仓库之前先审查它的 MCP 文件。
- 远程服务器会收到每次调用的参数。用你信任的端点。
- 只授予完成任务所需的最小目录根、scope 和 API 权限。
- 已存的 OAuth 凭据跟随服务器 URL。任何在该 URL 定义服务器的检出都会用它。对不信任的项目请用单独的 profile。

## 故障排查

| 症状 | 解决方式 |
|---|---|
| `/mcp list` 里缺少该服务器 | 检查 JSON 能解析且有顶层 `mcpServers` 对象，然后运行 `/mcp reload`。用户 `mcp.json` 里的 `disabledServers` 条目也会按名字隐藏服务器。 |
| **Server "name": stdio server requires "command" field** | 该条目是远程服务器但没写类型。加 `"type": "http"`。 |
| **Server "name": both "command" and "url" are set …** | 只留一个。`command` 用于本地服务器，`url` 用于远程。 |
| **Server "name" is disabled. Run /mcp enable name first.** | 运行 `/mcp enable <name>`。 |
| 本地服务器连不上 | 运行 `/mcp test <name>`。检查程序已安装，且它需要的变量在启动 omp 的 shell 里已设置。 |
| 服务器返回 401 或 403 | 运行 `/mcp reauth <name>`。用请求头认证时，检查变量已设置。 |
| OAuth 登录因 scope 失败 | 把 `oauth.scope` 设为你的客户端可以请求的 scope。 |
| 调用超时 | 调高服务器条目上的 `timeout`，然后运行 `/mcp reload`。 |
| `node_repl` 或浏览器服务器始终不加载 | 见[omp 用自己工具替代的服务器](#omp-用自己工具替代的服务器)。 |

## 相关

- [插件与市场](plugins.md)：安装把 MCP 服务器与技能、命令打包在一起的包。
- [编写 MCP 服务器](mcp-authoring.md)：构建一个与 omp 配合良好的服务器。
- [凭据与密钥](secrets.md)：OAuth 登录存在哪里。
- [设置](settings.md)：修改 `mcp.*` 设置。
