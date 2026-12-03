---
source_url: https://zed.dev/docs/ai/agent-profiles
source_hash: sha256:d1e7b22e9c4220ab4b1cb8befe06cb6143fdd607c8dc6e36f39b2ebbfce8b98a
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 智能体配置档

智能体配置档控制 [Zed 智能体](./zed-agent.md) 在会话中的行为。配置档可以设置默认模型，并选择哪些[内置工具](./tools.md)和 MCP 工具可用。

配置档并不决定工具调用是否被自动允许。使用[工具权限](./tool-permissions.md)控制允许、拒绝和确认行为。

## 内置配置档 {#built-in-profiles}

Zed 内置三个配置档：

- `Write`：启用读取、编辑和运行命令的工具。
- `Ask`：专注于只读的代码库提问。
- `Minimal`：不使用任何项目工具。

## 切换配置档 {#switch-profiles}

在[智能体面板](./agent-panel.md)中选择配置档也会把它保存为 `agent.default_profile`，因此新会话会以它开始。如果只想为当前会话更改，用 <kbd class="keybinding">cmd-enter&#124;alt-enter</kbd> 选择；见[切换模型](./agent-panel.md#changing-models)。

用 <kbd class="keybinding">shift-tab&#124;shift-tab</kbd> 循环切换配置档只会更改当前会话。

## 配置配置档 {#configure-profiles}

在[智能体面板](./agent-panel.md)中打开配置档选择器，然后点击 `Configure`。

你也可以从命令面板运行 <code class="hljs">agent: manage profiles</code>。

在配置档模态框中，你可以：

- 创建自定义配置档
- 派生已有配置档
- 配置配置档的默认模型
- 配置内置工具
- 配置 MCP 工具
- 删除自定义配置档

## 配置档与设置 {#settings}

配置档存储在设置的 `agent.profiles` 下。

```json 
{
  "agent": {
    "profiles": {
      "ask": {
        "name": "Ask",
        "tools": {
          "read_file": true,
          "grep": true,
          "terminal": false,
          "edit_file": false
        },
        "enable_all_context_servers": false,
        "context_servers": {},
        "default_model": {
          "provider": "zed.dev",
          "model": "claude-sonnet-4-5"
        }
      }
    }
  }
}
```

具体的模型 ID 和提供方 ID 取决于你所配置的 [LLM 提供方](./llm-providers.md)。

## 配置档与工具权限 {#profiles-vs-tool-permissions}

| 设置项 | 控制内容 | 示例 |
| ---------------- | --------------------------------------------------------------------- | ----------------------------------------- |
| 智能体配置档 | 某个工具在配置档中是否可用 | 在只读配置档中禁用 `terminal` |
| 工具权限 | 受权限门控的工具调用是允许、拒绝还是需要确认 | 始终确认 `terminal` 命令 |

如果某个工具在活动配置档中不可用，Zed 智能体就无法使用它。如果该工具可用且受权限门控，[工具权限](./tool-permissions.md) 仍然控制该工具调用是否需要批准。

## 智能体路径边界 {#agent-path-boundaries}

智能体配置档适用于 Zed 智能体。外部智能体和[终端会话](./terminal-threads.md)不使用 Zed 智能体配置档，除非它们的集成显式支持类似行为。
