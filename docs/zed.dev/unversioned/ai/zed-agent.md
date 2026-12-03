---
source_url: https://zed.dev/docs/ai/zed-agent
source_hash: sha256:929471a06d2ff86579f840cb30d7ce0abbfce482e495603c2e83e5d230dc2cca
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Zed Agent

Zed Agent 是 Zed 的原生智能体路径。它运行在[智能体面板](./agent-panel.md)和[会话侧栏](./parallel-agents.md#threads-sidebar)中，使用通过 [LLM 提供方](./llm-providers.md)配置的模型，并与 Zed 的项目、编辑器、终端和审查界面集成。

当你希望智能体做以下事情时，使用 Zed Agent：

- 读取并搜索你的项目
- 编辑文件
- 运行终端命令
- 使用 Zed 管理的 MCP 工具
- 遵循[智能体配置档](./agent-profiles.md)
- 使用 Zed [技能](./skills.md)和[指令](./instructions.md)
- 在 Zed 的审查 UI 中展示改动

## Zed Agent 使用什么 {#what-zed-agent-uses}

| 能力                       | 权威来源                                  |
| -------------------------- | ----------------------------------------- |
| 模型访问                   | [LLM 提供方](./llm-providers.md)          |
| 面板工作流                 | [智能体面板](./agent-panel.md)            |
| 工具可用性                 | [智能体配置档](./agent-profiles.md)       |
| 工具审批行为               | [工具权限](./tool-permissions.md)         |
| 内置工具                   | [工具](./tools.md)                        |
| 外部工具                   | [MCP](./mcp.md)                           |
| 可复用的任务指令           | [技能](./skills.md)                       |
| 始终生效的指令             | [指令](./instructions.md)                 |

## 与其他智能体路径的区别 {#other-agent-paths}

| 智能体路径                                | 主要区别                                                                                     |
| ----------------------------------------- | -------------------------------------------------------------------------------------------- |
| [Zed Agent](./zed-agent.md)               | 使用 Zed 的模型、工具、配置档、技能、指令和 MCP 配置                                          |
| [外部智能体](./external-agents.md)        | 使用 ACP 集成，通常自己管理认证、模型、工具和原生指令配置                                      |
| [终端会话](./terminal-threads.md)         | 在以终端为载体的会话中运行 CLI/TUI；认证和配置由该 CLI 拥有                                    |

完整对比见[智能体](./agents.md)。
