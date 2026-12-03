---
source_url: https://zed.dev/docs/ai/tool-permissions
source_hash: sha256:c27fe015ce56aff723892b75234677a529db3b3061d7bff8789285c39227b2f3
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 工具权限

配置哪些[智能体面板](./agent-panel.md)工具会自动运行，哪些需要你的批准。
可用工具的列表见[工具页面](./tools.md)。

> **注意：** 在 Zed v0.224.0 及更高版本中，工具批准由 `agent.tool_permissions.default` 控制。
> 在更早的版本中，它由 `agent.always_allow_tool_actions` 布尔值（默认 `false`）控制。

## 快速开始

使用 Zed 的设置编辑器[配置工具权限](zed://settings/agent.tool_permissions)，或直接把规则添加到你的设置文件：

```json 
{
  "agent": {
    "tool_permissions": {
      "default": "allow",
      "tools": {
        "terminal": {
          "default": "confirm",
          "always_allow": [
            { "pattern": "^cargo\\s+(build|test|check)" },
            { "pattern": "^npm\\s+(install|test|run)" }
          ],
          "always_confirm": [{ "pattern": "sudo\\s+/" }]
        }
      }
    }
  }
}
```

此示例会自动批准终端工具中的 `cargo` 和 `npm` 命令，同时对 `sudo` 命令要求逐项手动确认。
非终端命令遵循全局的 `"default": "allow"` 设置，但工具专用默认值和 `always_confirm` 规则仍可能弹出提示。

## 工作方式

`tool_permissions` 设置让你通过指定正则表达式来自定义工具权限，这些模式可以：

- **自动批准**你信任的操作
- **自动拒绝**危险操作（即使 `tool_permissions.default` 设为 `"allow"` 也会被阻止）
- **始终确认**敏感操作，无论其他设置如何

## 支持的工具

| 工具 | 匹配的输入 |
| ------------------ | ------------------------------------------------ |
| `terminal` | shell 命令字符串 |
| `edit_file` | 文件路径 |
| `write_file` | 文件路径 |
| `delete_path` | 被删除的路径 |
| `move_path` | 源路径和目标路径 |
| `copy_path` | 源路径和目标路径 |
| `create_directory` | 目录路径 |
| `fetch` | URL |
| `search_web` | 搜索查询 |
| `skill` | 技能 `SKILL.md` 文件的绝对路径 |

对于 [MCP 工具](./mcp.md)，使用 `mcp:<server>:<tool_name>` 格式。
例如，名为 `github` 的服务器上一个名为 `create_issue` 的工具写作 `mcp:github:create_issue`。

对于模型调用的[技能](./skills.md)，使用 `skill` 工具。用户调用的 `/skill-name` 斜杠命令不会再次提示，因为你已显式调用了该技能。

## 配置

```json 
{
  "agent": {
    "tool_permissions": {
      "default": "confirm",
      "tools": {
        "<tool_name>": {
          "default": "confirm",
          "always_allow": [{ "pattern": "...", "case_sensitive": false }],
          "always_deny": [{ "pattern": "...", "case_sensitive": false }],
          "always_confirm": [{ "pattern": "...", "case_sensitive": false }]
        }
      }
    }
  }
}
```

### 选项

| 选项 | 说明 |
| ---------------- | ------------------------------------------------------------------------------ |
| `default` | 没有模式匹配时的回退值：`"confirm"`（默认）、`"allow"` 或 `"deny"` |
| `always_allow` | 自动批准的模式（除非同时匹配 deny 或 confirm） |
| `always_deny` | 立即阻止的模式——优先级最高，无法被覆盖 |
| `always_confirm` | 始终提示的模式，即使 `tool_permissions.default` 为 `"allow"` |

对于 `edit_file` 和 `write_file`，`"confirm"` 默认值不会为项目内的文件弹出提示。
见[项目内的文件编辑](#file-edits-inside-the-project)。

### 模式语法

```json 
{
  "agent": {
    "tool_permissions": {
      "tools": {
        "edit_file": {
          "always_allow": [
            {
              "pattern": "your-regex-here",
              "case_sensitive": false
            }
          ]
        }
      }
    }
  }
}
```

模式使用 Rust 正则表达式语法。
匹配默认不区分大小写。

## 规则优先级

从最高到最低：

1. **内置安全规则**：硬编码的保护（例如 `rm -rf /`）。无法被覆盖。
2. **`always_deny`**：阻止匹配的操作
3. **`always_confirm`**：要求确认匹配的操作
4. **`always_allow`**：自动批准匹配的操作
5. **工具专用 `default`**：没有模式匹配时按工具回退（例如 `tools.terminal.default`）
6. **全局 `default`**：未设置工具专用默认值时回退到 `tool_permissions.default`

## 全局自动批准

要自动批准所有工具操作：

```json 
{
  "agent": {
    "tool_permissions": {
      "default": "allow"
    }
  }
}
```

这会跳过大多数工具的确认提示，但 `always_deny`、`always_confirm`、内置安全规则以及 Zed 设置目录内的路径仍会提示或阻止。

## 项目内的文件编辑 {#file-edits-inside-the-project}

`edit_file` 和 `write_file` 处理 `"confirm"` 默认值的方式与其他工具不同。
当没有模式匹配且回退值为 `"confirm"` 时，智能体编辑你项目内的文件不会弹出提示。
这同时适用于全局 `default` 和工具自身的 `default`。
智能体做出更改后由你[审查更改](./agent-panel.md#reviewing-changes)。

`"confirm"` 默认值在智能体编辑以下内容时仍会提示：

- Zed 设置文件夹（`.zed/` 和全局配置文件夹）内的文件
- 智能体技能文件（`.agents/skills/`）
- 符号链接指向项目之外的文件

要在智能体编辑特定项目文件之前获得提示，为它们添加 `always_confirm` 模式。
匹配每个路径的模式（如 `.*`）会在每次编辑前提示。

```json 
{
  "agent": {
    "tool_permissions": {
      "tools": {
        "edit_file": {
          "always_confirm": [{ "pattern": "\\.github/workflows/" }]
        },
        "write_file": {
          "always_confirm": [{ "pattern": "\\.github/workflows/" }]
        }
      }
    }
  }
}
```

提示中显示文件路径，而不是提议的更改。

## Shell 兼容性

对于 `terminal` 工具，Zed 会解析链式命令（例如 `echo hello && rm file`），以用你的模式检查每个子命令。

所有受支持的 shell 都能与工具权限模式配合工作，包括 sh、bash、zsh、dash、fish、PowerShell 7+、pwsh、cmd、xonsh、csh、tcsh、Nushell、Elvish 和 rc（Plan 9）。

## 编写模式

- 用 `\b` 表示单词边界：`\brm\b` 匹配 "rm"，但不匹配 "storm"
- 用 `^` 和 `$` 把模式锚定到输入的开头/结尾
- 转义特殊字符：`\.` 表示字面点号，`\\` 表示反斜杠

<div class="warning">

请仔细测试——拒绝模式中的拼写错误会阻止合法操作。
你可以使用每个单独工具页面中提供的 "Test Your Rules" 检查器，确认某个模式是否正确地落在期望的条件中。

</div>

## 内置安全规则

Zed 包含一小组硬编码的安全规则，**无法被任何设置覆盖**。
这些规则仅适用于 **terminal** 工具，用于阻止对关键目录的递归删除：

- `rm -rf /` 和 `rm -rf /*` — 文件系统根目录
- `rm -rf ~` 和 `rm -rf ~/*` — 主目录
- `rm -rf $HOME` / `rm -rf ${HOME}`（以及 `$HOME/*`）— 通过环境变量访问的主目录
- `rm -rf .` 和 `rm -rf ./*` — 当前目录
- `rm -rf ..` 和 `rm -rf ../*` — 父目录

这些模式能捕获任意标志组合（例如 `-fr`、`-rfv`、`-r -f`、`--recursive --force`），并且不区分大小写。
它们会同时检查原始命令和链式命令中的每个解析后的子命令（例如 `ls && rm -rf /`）。

没有其他内置规则。
默认设置文件（<code class="hljs">zed: open default settings</code>）中包含被注释掉的示例，用于保护 `.env` 文件、密钥目录和私钥——你可以取消注释或调整它们以满足你的需要。

## 界面中的权限请求

当智能体请求权限时，你会在会话视图中看到一个工具卡片，其菜单包括：

- **Allow once** / **Deny once** —— 一次性决定
- **Always for <tool>** —— 将工具级默认值设为允许或拒绝
- **Always for <pattern>** —— 添加 `always_allow` 或 `always_deny` 模式（当可以提取出安全的模式时）

选择 "Always for <tool>" 会把 `tools.<tool>.default` 设为允许或拒绝。
当可以安全地提取模式时，选择 "Always for <pattern>" 会为该输入添加 `always_allow` 或 `always_deny` 规则。
MCP 工具仅支持工具级选项。

## 示例

### 终端：自动批准构建命令

```json 
{
  "agent": {
    "tool_permissions": {
      "tools": {
        "terminal": {
          "default": "confirm",
          "always_allow": [
            { "pattern": "^cargo\\s+(build|test|check|clippy|fmt)" },
            { "pattern": "^npm\\s+(install|test|run|build)" },
            { "pattern": "^git\\s+(status|log|diff|branch)" },
            { "pattern": "^ls\\b" },
            { "pattern": "^cat\\s" }
          ],
          "always_deny": [
            { "pattern": "rm\\s+-rf\\s+(/|~)" },
            { "pattern": "sudo\\s+rm" }
          ],
          "always_confirm": [
            { "pattern": "sudo\\s" },
            { "pattern": "git\\s+push" }
          ]
        }
      }
    }
  }
}
```

### 文件编辑：保护敏感文件

```json 
{
  "agent": {
    "tool_permissions": {
      "tools": {
        "edit_file": {
          "always_confirm": [{ "pattern": "\\.github/workflows/" }],
          "always_deny": [
            { "pattern": "\\.env" },
            { "pattern": "secrets?/" },
            { "pattern": "\\.(pem|key)$" }
          ]
        }
      }
    }
  }
}
```

### 路径删除：阻止关键目录

```json 
{
  "agent": {
    "tool_permissions": {
      "tools": {
        "delete_path": {
          "default": "confirm",
          "always_deny": [
            { "pattern": "^/etc" },
            { "pattern": "^/usr" },
            { "pattern": "\\.git/?$" },
            { "pattern": "node_modules/?$" }
          ]
        }
      }
    }
  }
}
```

### URL 抓取：控制外部访问

```json 
{
  "agent": {
    "tool_permissions": {
      "tools": {
        "fetch": {
          "default": "confirm",
          "always_allow": [
            { "pattern": "docs\\.rs" },
            { "pattern": "github\\.com" }
          ],
          "always_deny": [{ "pattern": "internal\\.company\\.com" }]
        }
      }
    }
  }
}
```

### MCP 工具

```json 
{
  "agent": {
    "tool_permissions": {
      "tools": {
        "mcp:github:create_issue": {
          "default": "confirm"
        },
        "mcp:github:create_pull_request": {
          "default": "confirm"
        }
      }
    }
  }
}
```

### 技能

`skill` 工具的模式匹配技能 `SKILL.md` 文件的绝对路径，而不是技能名称。

```json 
{
  "agent": {
    "tool_permissions": {
      "tools": {
        "skill": {
          "default": "confirm",
          "always_allow": [{ "pattern": "/code-review/SKILL\\.md$" }]
        }
      }
    }
  }
}
```

要完全阻止模型调用某个技能，请在该技能的 `SKILL.md` 中设置 `disable-model-invocation: true`。见[技能](./skills.md#disable-model-invocation)。
