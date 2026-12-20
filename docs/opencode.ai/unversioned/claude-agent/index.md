---
source_url: https://opencode.ai/docs/claude-agent/
source_hash: sha256:97f6c73737ae00c25cbfee93b816723bb4349c4019664d2217b9c25d27e58e83
translated_at: 2026-12-13T10:35:32+08:00
translation_version: 1
---

# Claude Agent

用你的 Claude 套餐或其他 Claude Code 登录方式。Claude Agent 会在你的机器上运行 Claude Code，因此请先安装 Claude Code 2.1.248 或更新版本，并完成登录。

```bash
claude auth login
```

然后连接 **Claude Agent** 并选择模型。模型列表来自 Claude Code。effort 级别以变体形式提供，例如 `claude-agent/opus#high`。

```text
/connect
# 选择 Claude Agent。
/models
```

也可以在 CLI 中用 `auth login claude-agent` 连接。

OpenCode 在 `PATH` 中查找 `claude`。要用另一份副本，在服务端设置 `OPENCODE_CLAUDE_PATH`。

```bash
opencode service set env OPENCODE_CLAUDE_PATH /opt/claude/bin/claude
```

## 工作原理

模型由 Claude Code 调用，其余部分都由 OpenCode 完成。

- Claude 收到的是 Claude Code 的系统提示词，加上你的 agent 提示词、`AGENTS.md` 文件、技能和 MCP 指令。
- Claude 使用 OpenCode 的工具和权限，而不是 Claude Code 内置的工具。
- 你的 Claude Code 设置、`CLAUDE.md` 文件、hooks、MCP 服务器、技能和记忆都不会被加载。
- 压缩与子 agent 由 OpenCode 运行。
- 你可以在同一会话中在 Claude Agent 与其他模型之间切换。

## 成本

成本取决于 Claude Code 的登录方式。

| 登录方式                                                        | 显示的成本                     |
| --------------------------------------------------------------- | ------------------------------ |
| Claude 订阅                                                     | 无，由你的套餐覆盖             |
| Anthropic API key，或 AWS、Google Cloud 上的 Claude Platform    | Anthropic 价格                 |
| Amazon Bedrock                                                  | Bedrock 价格，Bedrock Mantle 上为 Anthropic 价格 |
| Google Vertex                                                   | Vertex 价格                    |
| Microsoft Foundry                                               | Azure 价格                     |
| 自定义 base URL                                                 | 无                             |

## 配置

`claude-agent` provider 上的连接设置会传给 Claude Code，并覆盖你在 shell 中设置的相同变量。

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "providers": {
    "claude-agent": {
      "settings": {
        "baseURL": "https://llm-proxy.example.com/anthropic"
      },
      "headers": {
        "X-Gateway-Tenant": "engineering"
      }
    }
  }
}
```

| 配置项                   | Claude Code 变量                |
| ------------------------ | ------------------------------- |
| `settings.baseURL`       | `ANTHROPIC_BASE_URL`            |
| `settings.apiKey`        | `ANTHROPIC_API_KEY`             |
| `settings.authToken`     | `ANTHROPIC_AUTH_TOKEN`          |
| `settings.headerTimeout` | `API_TIMEOUT_MS`                |
| `settings.chunkTimeout`  | `CLAUDE_STREAM_IDLE_TIMEOUT_MS` |
| `settings.configDir`     | `CLAUDE_CONFIG_DIR`             |
| `headers`                | `ANTHROPIC_CUSTOM_HEADERS`      |
| `body`                   | `CLAUDE_CODE_EXTRA_BODY`        |

把它们设在模型上，即可覆盖该模型对应的 provider 值。

## 使用第二个 Claude 账号

在单独的文件夹中登录第二个账号。你常用的登录不受影响。

```bash
CLAUDE_CONFIG_DIR="$HOME/.claude-2" claude auth login
```

PowerShell 中：

```powershell
$env:CLAUDE_CONFIG_DIR = "$HOME\.claude-2"; claude auth login
```

然后添加使用该文件夹的模型：

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "providers": {
    "claude-agent": {
      "models": {
        "sonnet-2": {
          "modelID": "sonnet",
          "name": "Sonnet (Claude 2)",
          "settings": { "configDir": "~/.claude-2" }
        }
      }
    }
  }
}
```

要让某个项目中所有模型都用同一个账号，改为在该项目的配置里给 provider 设置 `settings.configDir`。

## 在账号间轮换

如果你有多个可互换的账号，OpenCode 可以在某个账号用满额度时切到下一个。把每个额外账号登录到各自的文件夹，`~/.claude` 中已有的登录保持不动：

```bash
CLAUDE_CONFIG_DIR="$HOME/.claude-1" claude auth login
```

然后列出这些文件夹：

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "providers": {
    "claude-agent": {
      "settings": { "configDir": ["~/.claude", "~/.claude-1"] }
    }
  }
}
```

对话会留在最近回答它的账号上，新对话从上次可用的账号开始。轮换只适用于 Claude 订阅登录，不适用于 `apiKey` 或 `authToken`。

## 网页搜索

Claude Agent 还可以用 Claude Code 的 WebSearch 提供 OpenCode 的网页搜索，因此搜索会计入你的 Claude 套餐，而不需要搜索 API key。所有模型都能使用。在 `opencode.jsonc` 中选择它：

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "websearch": {
    "provider": "claude-agent"
  }
}
```

详见[网页搜索](../websearch/index.md#claude-agent)。

## 限制

- Claude Code 必须安装在 OpenCode 服务器所在的同一台机器上。远程工作区中无法使用 Claude Agent。
- Claude Code 的系统提示词会取代 OpenCode 内置的提示词。自定义 agent 提示词仍然生效。
- 不支持 temperature、top-p、top-k、seed 和停止序列。
- 插件的 `http.request` 和 `http.response` hooks 不会运行，因为 API 调用由 Claude Code 发出。
- Claude Code 的 `/usage`、`/loop`、自动模式、agent teams 等功能不可用。

## 错误

| 错误或现象                              | 检查项                                                                                                     |
| --------------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| `Claude Code is not installed`          | 安装 Claude Code，或把 `OPENCODE_CLAUDE_PATH` 设为其路径。                                                 |
| `Claude Code is not logged in`          | 运行 `claude auth login`，然后重新连接 Claude Agent。设置了 `configDir` 时，运行该错误针对该文件夹给出的命令。 |
| `Claude Code ... is too old`            | 运行 `claude update`。                                                                                     |
