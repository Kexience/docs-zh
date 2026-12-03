---
source_url: https://zed.dev/docs/ai/external-agents
source_hash: sha256:a0683ce27a1e73d787c4bf0d80fd43f14eda1d21dca6b03c9d8282a7d1bd29fd
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 外部智能体

外部智能体是通过 [Agent Client Protocol (ACP)](https://agentclientprotocol.com)与 Zed 集成的智能体。Zed 在[智能体面板](./agent-panel.md)和[会话侧栏](./parallel-agents.md#threads-sidebar)中承载会话，而外部智能体通常自己管理运行时、认证、模型选择、工具和原生配置。

如果你想直接在以终端为载体的会话中运行 CLI 或 TUI，请改用[终端会话](./terminal-threads.md)。

外部智能体通过各自独立的进程和提供方关系运行。计费、法律条款、数据保留和数据处理属于你和该智能体提供方之间的事。Zed 不对外部智能体收费。

关于 Zed 托管模型和 Zed 管理的 AI 功能，见 [AI 隐私](./privacy-and-security.md)和[反馈与训练数据](./ai-improvement.md)。

## 从 ACP 注册表安装 {#registry}

ACP 注册表是在 Zed 中安装常见外部智能体的主要方式。

用 <code class="hljs">zed: acp registry</code> 打开注册表，或用 <code class="hljs">agent: open settings</code> 打开[智能体设置](./agent-settings.md)，进入 **External Agents** 页面，点击 `Add Agent`，然后选择 `Install from Registry`。

安装后，该智能体会出现在智能体面板和会话侧栏的新建会话菜单中。

## 常见智能体 {#common-agents}

常见的外部智能体包括：

- Claude
- Codex
- OpenCode
- Copilot
- Cursor
- Pi Coding Agent

这个列表是精选出来的，并非全部。请在 Zed 中打开 ACP 注册表查看当前可用的智能体列表。

按公司划分的配置路径（包括 Claude、Codex、Gemini、OpenCode、Copilot、Cursor、Pi 和 Poolside）见[按公司查找 AI](./by-company.md)。

## Claude Agent {#claude-agent}

当你希望 Claude 作为通过 ACP 集成到 Zed 的外部智能体运行时，使用 Claude Agent。

从 [ACP 注册表](#registry)安装 Claude Agent，然后从智能体面板或会话侧栏启动一个 Claude Agent 会话。Claude Agent 自己管理认证和计费。为 [Zed Agent](./zed-agent.md)配置的 Anthropic API 密钥不会自动配置 Claude Agent。

要选择计费方式，请打开一个 Claude Agent 会话，运行 `/login`，并用 API 密钥或在受支持之处用 Claude Code 进行认证。诸如 `CLAUDE.md` 这样的 Claude 专属文件可能会被 Claude Agent 直接读取。

## Codex {#codex-cli}

当你希望 Codex 作为通过 ACP 集成到 Zed 的外部智能体运行时，使用 Codex。

从 [ACP 注册表](#registry)安装 Codex，然后从智能体面板或会话侧栏启动一个 Codex 会话。Codex 自己管理认证和计费。为 [Zed Agent](./zed-agent.md)配置的 OpenAI API 密钥不会自动配置 Codex。

取决于安装的版本和环境，Codex 可能支持 ChatGPT 登录、Codex API 密钥、OpenAI API 密钥或 Codex 原生配置。要更改认证方式，请使用 Codex 会话自带的登录/登出流程。

## Gemini CLI {#gemini-cli}

当你希望 Gemini 作为通过 ACP 集成到 Zed 的外部智能体运行时，使用 Gemini CLI。

从 [ACP 注册表](#registry)安装 Gemini CLI，然后从智能体面板或会话侧栏启动一个 Gemini CLI 会话。Gemini CLI 自己管理认证，可能会提示你用 Google、Vertex AI 或其他 Gemini 支持的流程登录。

如果智能体进程能拿到 `GEMINI_API_KEY` 或 `GOOGLE_AI_API_KEY`，Gemini CLI 就会使用该密钥。否则，如果你已为 Zed 的 Google AI 提供方配置了 API 密钥，Zed 会以 `GEMINI_API_KEY` 的形式把该密钥传给 Gemini CLI。

## OpenCode {#opencode}

当你希望 OpenCode 作为通过 ACP 集成到 Zed 的外部智能体运行时，使用 OpenCode。

从 [ACP 注册表](#registry)安装 OpenCode，然后从智能体面板或会话侧栏启动一个 OpenCode 会话。OpenCode 自己管理认证、模型选择和订阅行为。如果你想在 Zed Agent 中使用 OpenCode 的模型，请改为配置 [OpenCode API 访问](./use-api-access.md#opencode)。

## Copilot {#copilot}

在可用之处，当你希望 Copilot 作为通过 ACP 集成到 Zed 的外部智能体运行时，使用 Copilot 外部智能体。

Copilot 智能体的认证由 Copilot 集成方管理。要在 Zed Agent 中使用 Copilot Chat 模型，或把 Copilot 用于编辑预测，见[使用现有订阅](./use-an-existing-subscription.md#github-copilot)。

## Cursor {#cursor}

在可用之处，当你希望 Cursor 作为通过 ACP 集成到 Zed 的外部智能体运行时，使用 Cursor 外部智能体。

Cursor 订阅不会配置 Zed 的 LLM 提供方设置。请在可用之处使用 Cursor 的外部智能体或 CLI/TUI 配置。

## Pi Coding Agent {#pi}

当你希望 Pi 作为通过 ACP 集成到 Zed 的外部智能体运行时，使用 Pi Coding Agent。

Pi 是一个智能体框架（harness），不是 Zed 的 LLM 订阅。请在 Pi 中配置提供方认证、订阅、工具或模型选择。

## Poolside {#poolside}

当你希望 Poolside 作为通过 ACP 集成到 Zed 的外部智能体运行时，使用 Poolside。

从 [ACP 注册表](#registry)安装 Poolside，然后从智能体面板或会话侧栏启动一个 Poolside 会话。如果你尚未认证，该会话会提供 `Log in to Poolside`，它会在终端中运行 `pool login`。认证和模型选择通过 Poolside 配置，而不是 Zed。

如果你想改为从终端配置 Poolside，请安装 [Poolside Agent CLI](https://github.com/poolsideai/pool)，然后运行：

```sh
pool acp setup --editor zed
```

该命令始终写入 `~/.config/zed/settings.json`，也就是 macOS 上以及未自定义 `XDG_CONFIG_HOME` 的 Linux 上 Zed 的设置文件。在 Windows 上，或使用自定义配置目录时，请改为从注册表安装，或使用下面的手动配置。你不需要重启 Zed。它会自动检测到设置变更。在新建会话菜单中选择 `Poolside`。

要手动配置，请安装 [Poolside Agent CLI](https://github.com/poolsideai/pool)，确认 `pool` 在你的 `PATH` 中，然后把它添加为[自定义智能体](#custom-agents)：

```json 
{
  "agent_servers": {
    "Poolside": {
      "command": "pool",
      "args": ["acp"],
      "type": "custom"
    }
  }
}
```

更多配置细节见 [Poolside 的 Zed 文档](https://docs.poolside.ai/tools/zed)。

## 启动外部智能体会话 {#start-thread}

打开[智能体面板](./agent-panel.md)，然后使用智能体选择器或新建会话菜单，与已安装的外部智能体启动一个会话。

你也可以用 <code class="hljs">agent: new external agent thread</code> 为特定智能体创建快捷键。

## 配置边界 {#configuration-boundaries}

外部智能体作为独立进程运行，通过 ACP 与 Zed 通信。这在 Zed 配置和智能体原生配置之间形成了一条边界。

| 能力                                      | 在外部智能体会话中的行为                                                                   |
| ----------------------------------------- | ------------------------------------------------------------------------------------------ |
| 模型/提供方配置                           | 通常由外部智能体管理                                                                       |
| 认证/API 密钥/订阅                        | 通常由外部智能体管理                                                                       |
| [Zed Agent 配置档](./agent-profiles.md)   | 不适用，除非该集成另有说明                                                                 |
| Zed 技能                                  | 不作为 Zed 技能适用                                                                        |
| 原生智能体技能/指令                       | 取决于该智能体                                                                             |
| Zed MCP 服务器                            | 可能通过 ACP 转发                                                                          |
| 原生 MCP 配置                             | 也可能被该智能体读取                                                                       |
| 工具权限                                  | Zed 的 ACP/工具转发权限可能适用；原生工具权限取决于该智能体                                |

关于 Zed 的原生智能体配置，见 [Zed Agent](./zed-agent.md)。

## 智能体专属的认证与配置 {#agent-auth-config}

当智能体提供模型选择、模式、思考强度或 Fast Mode 开关时，这些控件会出现在消息输入框中。打开 **Agent Options** 可以看到该智能体的其他设置。

外部智能体可能有自己的登录流程、API 密钥配置、订阅行为、环境变量和配置文件。

示例：

- Claude Agent 可能使用 Claude Code 认证和 Claude 原生配置。
- Codex 可能使用 ChatGPT 登录、Codex API 密钥、OpenAI API 密钥或 Codex 原生配置。
- Cursor 订阅不会配置 Zed 的 LLM 提供方设置；请在可用之处使用 Cursor 的智能体或 CLI 配置。
- Pi Coding Agent 是一个智能体框架（harness）。请在 Pi 中配置提供方认证。

如果外部智能体支持由订阅驱动的行为，请在该智能体中配置，除非该智能体的 Zed 集成另有说明。

## 远程项目 {#remote-projects}

外部智能体可能在本地、远程，或通过自己的登录流程读取凭据。在使用 SSH、开发容器或其他远程项目时，请查阅该智能体的具体配置路径。

保存在本地钥匙串中的 Zed LLM 提供方 API 密钥，与外部智能体的凭据通常并不相同。

## 自定义智能体 {#custom-agents}

当你在开发兼容 ACP 的智能体，或需要运行不在注册表中的智能体时，使用自定义智能体。

打开[智能体设置](./agent-settings.md)，进入 **External Agents** 页面，点击 `Add Agent`，然后选择 `Add Custom Agent`。Zed 会打开你的设置文件并带上一个 `agent_servers` 条目。

```json 
{
  "agent_servers": {
    "my-agent": {
      "type": "custom",
      "command": "node",
      "args": ["~/projects/agent/index.js", "--acp"],
      "env": {}
    }
  }
}
```

从注册表安装的智能体也可以在 `agent_servers.<agent-id>` 下拥有各自的设置。

## 由扩展提供的智能体 {#extension-agents}

由扩展提供的智能体已废弃。[ACP 注册表](#registry)现在是安装智能体的方式，之前安装的扩展智能体会自动迁移到注册表中对应的智能体。

详情见[智能体服务器扩展](../extensions/agent-servers.md)。

## 导入会话 {#importing-threads}

Zed 可以从已配置的外部智能体导入现有会话，让它们和你的其他会话一起出现在[会话历史](./agent-panel.md#multiple-threads)中。

用 <kbd class="keybinding">cmd-alt-j&#124;ctrl-alt-j</kbd> 打开会话侧栏，然后点击侧栏底部的时钟图标，或在命令面板中运行 <code class="hljs">agents sidebar: toggle thread history</code> 来打开会话历史。点击 **Import Threads**，选择你想从中导入的智能体，然后再次点击 **Import Threads**。

Zed 会通过 ACP 连接到每个选中的智能体，并添加尚未在你的历史中的会话。导入的会话是已归档的条目；打开其中一个即可恢复它，并从你上次中断的地方继续。

导入对话框中只会出现已配置的外部智能体。没有关联工作目录的会话会被跳过；重复导入是安全的，因为已在历史中的会话会被跳过。

## MCP {#mcp}

Zed 配置的 [MCP 服务器](./mcp.md)可能会通过 ACP 转发给外部智能体。外部智能体也可能读取自己的原生 MCP 配置。

如果某个 MCP 工具没有出现在外部智能体中，请同时检查 Zed 的 MCP 服务器配置和该智能体的原生 MCP 配置。

## 调试 {#debugging-agents}

在命令面板中使用 <code class="hljs">dev: open acp logs</code> 可以查看 Zed 与外部智能体之间的消息。

报告外部智能体相关问题时请附上 ACP 日志。
