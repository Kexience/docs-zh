---
source_url: https://zed.dev/docs/ai/mcp
source_hash: sha256:4b63e4863aff99eac69af64220581c36f8becd856cb3d11fb811f038881615bf
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Model Context Protocol

Zed 使用 [Model Context Protocol](https://modelcontextprotocol.io/) 与上下文服务器交互。

> Model Context Protocol（MCP）是一种开放协议，用于通过标准接口把 LLM 应用连接到外部工具和数据源。

## 支持的功能

Zed 目前支持 MCP 的 [Tools](https://modelcontextprotocol.io/specification/2025-11-25/server/tools) 和 [Prompts](https://modelcontextprotocol.io/specification/2025-11-25/server/prompts) 功能。
我们欢迎有助于推进 Zed 的 MCP 功能覆盖（Discovery、Sampling、Elicitation 等）的贡献。

Zed 也处理来自 MCP 服务器的 `notifications/tools/list_changed` 通知。当服务器在运行时添加、移除或修改其可用工具时，Zed 会自动重新加载工具列表，无需重启服务器。

## 智能体路径支持 {#agent-path-support}

| 智能体路径 | MCP 行为 |
| ----------------------------------------- | --------------------------------------------------------------------------------------- |
| [Zed 智能体](./zed-agent.md) | 直接使用 Zed 配置的 MCP 服务器 |
| [外部智能体](./external-agents.md) | Zed 可以通过 ACP 转发已配置的 MCP 服务器；智能体也可以读取其原生 MCP 配置 |
| [终端会话](./terminal-threads.md) | 原生 CLI/TUI 读取它们自己的 MCP 配置 |

## 安装 MCP 服务器

### 作为扩展

在 Zed 中使用 MCP 服务器的方式之一是把它们作为扩展暴露出来。
关于如何创建自己的扩展，见 [MCP 服务器扩展](../extensions/mcp-extensions.md) 页面。

许多 MCP 服务器以扩展形式提供。可以通过以下方式找到它们：

1. [Zed 网站](https://zed.dev/extensions?filter=context-servers)
2. 在应用内打开命令面板并运行 <code class="hljs">zed: extensions</code> 操作
3. 在应用内打开 **Settings → AI → MCP Servers**，点击 `Add Server`，然后选择 `Install from Extensions`

以扩展形式提供的热门服务器包括：

- [Context7](https://zed.dev/extensions/mcp-server-context7)
- [GitHub](https://zed.dev/extensions/mcp-server-github)
- [Puppeteer](https://zed.dev/extensions/mcp-server-puppeteer)
- [Gem](https://zed.dev/extensions/gem)
- [Brave Search](https://zed.dev/extensions/mcp-server-brave-search)
- [Prisma](https://github.com/aqrln/prisma-mcp-zed)
- [Framelink Figma](https://zed.dev/extensions/mcp-server-figma)
- [Resend](https://zed.dev/extensions/mcp-server-resend)

### 作为自定义服务器

创建扩展并不是在 Zed 中使用 MCP 服务器的唯一方式。
你可以从**[设置 → AI → MCP 服务器](./agent-settings.md)** 连接本地和远程 MCP 服务器（也可以通过 <code class="hljs">agent: open settings</code> 操作并选择 `MCP Servers` 进入）。点击页面标题栏中的 `Add Server`，然后选择 `Add Local Server` 或 `Add Remote Server`。你指定的配置会在设置文件（可用 <code class="hljs">zed: open settings file</code> 打开）中创建类似下方的条目：

```json 
{
  "context_servers": {
    "local-mcp-server": {
      "command": "some-command",
      "args": ["arg-1", "arg-2"],
      "env": {}
    },
    "remote-mcp-server": {
      "url": "https://example.com/mcp",
      "headers": { "Authorization": "Bearer <token>" }
    },
    "remote-mcp-server-with-oauth": {
      "url": "https://mcp.example.com/mcp"
    }
  }
}
```

> 注意：当远程 MCP 服务器没有配置 `"Authorization"` 头时，Zed 会提示你使用标准 MCP OAuth 流程向该 MCP 服务器进行认证。

## 使用 MCP 服务器

### 检查配置

大多数 MCP 服务器在安装后需要配置。

对于扩展，安装后 Zed 会弹出一个模态框，显示正确设置它所需的内容。
例如，GitHub MCP 扩展要求你添加一个 [Personal Access Token](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens)。

对于自定义服务器，请务必查看提供方的文档，确定需要在 JSON 中添加何种命令、参数和环境变量。

要检查 MCP 服务器是否配置正确，打开 **Settings → AI → MCP Servers** 并观察其名称旁的指示点。
如果运行正常，指示点会是绿色，其工具提示会显示 "Server is active"。
如果不是，其他颜色和工具提示消息会说明发生了什么。

### 在智能体面板中使用

安装完成后，你可以回到智能体面板开始发提示词。

MCP 工具被调用的可靠性因模型而异。
按名称提及 MCP 服务器有助于模型选用该服务器的工具。

不过，如果你希望 _确保_ 使用某个 MCP 服务器，可以创建[自定义配置档](./agent-profiles.md)，在其中关闭所有内置工具（或可能与服务器工具冲突的那些工具），只保留来自该 MCP 服务器的工具。

例如，[Dagger 团队建议](https://container-use.com/agent-integrations#zed) 对他们的 [Container Use MCP 服务器](https://zed.dev/extensions/mcp-server-container-use) 这样做：

```json 
"agent": {
  "profiles": {
    "container-use": {
      "name": "Container Use",
      "tools": {
        "fetch": true,
        "copy_path": false,
        "find_path": false,
        "delete_path": false,
        "create_directory": false,
        "list_directory": false,
        "diagnostics": false,
        "read_file": false,
        "move_path": false,
        "grep": false,
        "edit_file": false,
        "terminal": false
      },
      "enable_all_context_servers": false,
      "context_servers": {
        "container-use": {
          "tools": {
            "environment_create": true,
            "environment_add_service": true,
            "environment_update": true,
            "environment_run_cmd": true,
            "environment_open": true,
            "environment_file_write": true,
            "environment_file_read": true,
            "environment_file_list": true,
            "environment_file_delete": true,
            "environment_checkpoint": true
          }
        }
      }
    }
  }
}
```

### 工具权限

> **注意：** 在 Zed v0.224.0 及更高版本中，工具批准由 `agent.tool_permissions.default` 控制。
> 在更早的版本中，它由 `agent.always_allow_tool_actions` 布尔值（默认 `false`）控制。

Zed 的智能体面板提供 `agent.tool_permissions.default` 设置，用于控制原生 Zed 智能体的工具批准行为：

- `"confirm"`（默认）—— 在运行任何工具操作（包括 MCP 工具调用）之前提示批准
- `"allow"` —— 自动批准工具操作，不弹出提示
- `"deny"` —— 阻止所有工具操作

要针对特定 MCP 工具进行细粒度控制，你可以配置逐工具的权限规则。
MCP 工具使用 `mcp:<server>:<tool_name>` 键格式——例如 `mcp:github:create_issue`。
对于 MCP 工具，逐工具条目上的 `default` 键是主要机制，因为基于模式的规则对 MCP 工具匹配的是空字符串，大多数模式都不会匹配。

进一步了解[工具权限如何工作](./tool-permissions.md)、如何自定义它们以及其他细节。

### 外部智能体

在 Zed 中配置的 MCP 服务器会通过 [Agent Client Protocol](https://agentclientprotocol.com/) 转发给[外部智能体](./external-agents.md)。外部智能体也可以从它们自己的原生配置文件访问 MCP 服务器。

关于 Zed 与外部智能体之间共享哪些配置的细节，见[配置边界](./external-agents.md#configuration-boundaries)。

### 错误处理

当 MCP 服务器在处理工具调用时遇到错误，智能体会直接收到错误消息，操作随即失败。
常见的错误场景包括：

- 传给工具的参数无效
- 服务器端故障（数据库连接问题、速率限制）
- 不支持的操作或缺少资源

来自上下文服务器的错误消息会显示在智能体的响应中，让你能够诊断并修正问题。
关于特定错误代码的细节，请查看上下文服务器的日志或文档。
