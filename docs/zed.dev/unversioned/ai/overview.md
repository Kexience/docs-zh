---
source_url: https://zed.dev/docs/ai/overview
source_hash: sha256:cebd04ae5d014fb11ddcea6635a0bfc32912939691be0d88361ad627f4cd3176
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# AI

Zed 的 AI 文档围绕三个方面组织：

| 领域     | 用它来决定                        | 示例                                                                                       |
| -------- | --------------------------------- | ------------------------------------------------------------------------------------------ |
| 智能体   | 智能体化工作在 Zed 中如何运行     | Zed Agent、外部智能体、终端会话                                                            |
| 模型访问 | Zed 如何连接语言模型              | Zed 托管模型、API 访问、订阅、[网关](./use-a-gateway.md)、本地模型                         |
| 功能     | 你想用哪种 AI 工作流              | 智能体化编辑、行内编辑、编辑预测、Git 辅助                                                 |

如果你已经知道要做什么，从 [AI 快速上手](./quick-start.md)开始。如果你已经知道想用哪家公司、哪种订阅、模型提供方、智能体或 CLI，请用[按公司查找 AI](./by-company.md)。

## 智能体路径 {#agent-paths}

智能体路径决定智能体化工作在 Zed 中如何运行。

- [Zed Agent](./zed-agent.md)：Zed 的原生智能体。它可以使用通过 [LLM 提供方](./llm-providers.md)配置的模型，包括 [Zed 托管模型](../account/zed-hosted-models.md)、提供方 API 密钥、受支持的订阅、网关和[本地模型](./use-a-local-model.md)。它还使用内置工具、配置档、技能、指令和 MCP 服务器。
- [外部智能体](./external-agents.md)：通过 ACP 集成、使用各自进程和配置运行的智能体。
- [终端会话](./terminal-threads.md)：以终端为载体的会话，用于直接在 Zed 中运行智能体 CLI 或 TUI。

[会话侧栏](./parallel-agents.md#threads-sidebar)是你组织智能体工作的地方。你可以同时运行多个智能体会话和终端会话，每个使用不同的智能体、针对不同的项目工作。

对比见[智能体](./agents.md)。

## 模型访问 {#model-access}

模型访问控制哪些模型为 Zed Agent 和其他由模型驱动的 Zed AI 功能提供支持。Zed 可以使用托管模型、[提供方 API 访问](./use-api-access.md)、订阅登录、网关和本地模型。

选择模型访问路径请见 [LLM 提供方](./llm-providers.md)。

## AI 功能 {#ai-features}

Zed 有若干由 AI 驱动的工作流：

- [智能体面板](./agent-panel.md)：给智能体发提示词、添加上下文、审查改动，并管理活动会话。
- [并行智能体](./parallel-agents.md)：在多个项目和工作树上运行多个会话。
- [行内助手](./inline-assistant.md)：就地转换选区。
- [编辑预测](./edit-prediction.md)：在输入时接受 AI 补全。
- [Git 提交信息生成](../git.md#ai-support-in-git)：从 Git 面板生成提交信息。

## 配置 AI {#configure-ai}

使用 [AI 快速上手](./quick-start.md)选择合适的配置路径、配置模型访问、添加智能体或 MCP 服务器、控制工具，以及关闭 AI。

关于隐私、提供方数据边界和可选加入的数据共享，见 [AI 隐私](./privacy-and-security.md)和[反馈与训练数据](./ai-improvement.md)。
