---
source_url: https://zed.dev/docs/ai/agents
source_hash: sha256:f8804bb470f2eebd270bec567e3c297f1ef3d9d7c97d5047cd2ef932151b2cc8
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 智能体

Zed 支持三条智能体路径。请根据你希望智能体化工作如何运行来选择路径。

| 智能体路径                                | 运行于                                              | 使用                                                                                       | 最适合                                                                                 |
| ----------------------------------------- | --------------------------------------------------- | ------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------- |
| [Zed Agent](./zed-agent.md)               | [智能体面板](./agent-panel.md)和会话侧栏            | Zed 配置的 LLM 提供方、原生工具、技能、[指令](./instructions.md)、MCP                      | 你想要 Zed 的原生智能体集成                                                            |
| [外部智能体](./external-agents.md)        | 智能体面板和会话侧栏                                | ACP 智能体进程及其自己的认证/配置                                                          | 你想用 Claude、Codex、OpenCode、Copilot、Cursor、Pi 或其他通过 ACP 集成的智能体        |
| [终端会话](./terminal-threads.md)         | 会话侧栏和终端                                      | 原生 CLI/TUI 认证/配置                                                                     | 你想在 Zed 中组织该工具的命令行体验                                                   |

智能体路径有时也被称作 harness（框架）。它指的是智能体化工作在 Zed 中如何被启动、显示、配置和控制。

## 智能体路径与 LLM 提供方 {#agent-path-vs-llm-provider}

| 问题                                  | 从这里开始                          |
| ------------------------------------- | ----------------------------------- |
| 应该由哪个智能体或 CLI 来执行工作？   | 本页                                |
| 应该由哪个模型为 Zed AI 功能提供支持？ | [LLM 提供方](./llm-providers.md)    |

[Zed Agent](./zed-agent.md)使用在 Zed 中配置的模型。[外部智能体](./external-agents.md)和[终端会话](./terminal-threads.md)可能使用自己的模型配置。

## 会话类型 {#thread-types}

会话是[会话侧栏](./parallel-agents.md#threads-sidebar)中显示的单位。会话类型包括：

- [Zed Agent](./zed-agent.md)会话
- [外部智能体](./external-agents.md)会话
- [终端会话](./terminal-threads.md)

使用[并行智能体](./parallel-agents.md)可以同时运行和管理多个会话。
