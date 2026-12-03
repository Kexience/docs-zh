---
source_url: https://zed.dev/docs/ai/quick-start
source_hash: sha256:2c35dee9b961e4578bc496396dc279d5f5b3701c040be5a9346abd1b5f93064f
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# AI 快速上手

用本页在 Zed 中选择合适的 AI 配置路径。如果你已经知道想用哪家公司、哪种订阅、模型提供方、智能体或 CLI，请从[按公司查找 AI](./by-company.md)开始。

## 使用 Zed Agent {#zed-agent}

当你希望 Zed 的原生智能体在你的项目中读取、编辑、搜索并运行代码时，使用 [Zed Agent](./zed-agent.md)。

Zed Agent 使用通过 [LLM 提供方](./llm-providers.md)配置的、属于 Zed 的模型。它还使用 Zed 的内置工具、[智能体配置档](./agent-profiles.md)、[技能](./skills.md)、[指令](./instructions.md)和 [MCP 服务器](./mcp.md)。

从[智能体面板](./agent-panel.md)开始，给智能体发提示词、添加上下文、审查改动并管理会话。

### 配置 Zed Agent {#configure-zed-agent}

| 如果你想……                     | 使用                                        |
| ------------------------------- | ------------------------------------------- |
| 控制工具和权限                  | [智能体配置档](./agent-profiles.md)         |
| 批准或拒绝单个工具              | [工具权限](./tool-permissions.md)           |
| 添加可复用的任务指令            | [技能](./skills.md)                         |
| 添加始终生效的个人或项目上下文  | [指令](./instructions.md)                   |
| 连接外部工具和上下文            | [模型上下文协议](./mcp.md)                  |

## 在 Zed 中使用其他编码智能体 {#agent-cli}

如果你想用 Claude、Codex、OpenCode、Copilot、Cursor、Pi Coding Agent、Gemini CLI 或其他编码智能体，走这条路径。

| 如果该智能体……              | 使用                                        |
| --------------------------- | ------------------------------------------- |
| 通过 ACP 与 Zed 集成        | [外部智能体](./external-agents.md)          |
| 作为 CLI 或 TUI 运行        | [终端会话](./terminal-threads.md)           |

外部智能体和终端会话通常自己管理认证、模型配置、订阅、工具、指令和 MCP 配置。

## 选择 Zed Agent 使用哪些模型 {#model-access}

Zed Agent 和其他由模型驱动的 Zed AI 功能使用通过 [LLM 提供方](./llm-providers.md)配置的模型。

| 如果你想……                                                     | 使用                                                              |
| -------------------------------------------------------------- | ----------------------------------------------------------------- |
| 使用通过 Zed 计费的模型                                        | [Zed 托管模型](../account/zed-hosted-models.md)                  |
| 自带提供方 API 密钥、额度、充值或按用量计费                    | [使用 API 访问](./use-api-access.md)                              |
| 使用你已经在付费的订阅                                         | [使用现有订阅](./use-an-existing-subscription.md)                 |
| 使用 OpenRouter、Vercel AI Gateway、Amazon Bedrock 或其他网关  | [使用网关](./use-a-gateway.md)                                    |
| 使用 Ollama、LM Studio、本地 OpenAI 兼容服务器或自托管模型     | [使用本地模型](./use-a-local-model.md)                            |

通过 Zed 保存的提供方密钥存放在系统钥匙串中，而不是 `settings.json` 里。

## 更改 AI 设置 {#ai-settings}

| 如果你想……                                                    | 前往                                                                     |
| ------------------------------------------------------------- | ------------------------------------------------------------------------ |
| 配置 LLM 提供方、外部智能体或 MCP 服务器                       | [智能体设置](./agent-settings.md)，用 <code class="hljs">agent: open settings</code> |
| 禁用 AI、配置工具权限，或设置编辑预测提供方                    | 设置编辑器，用 <code class="hljs">zed: open settings</code>                              |
| 编辑仅限 JSON 的高级设置项                                     | 设置文件，用 <code class="hljs">zed: open settings file</code>                           |

关于设置的一般机制，见[配置 Zed](https://zed.dev/docs/configuring-zed)。

## 使用某项具体的 AI 功能 {#features}

| 如果你想……                            | 使用                                                 |
| ------------------------------------- | ---------------------------------------------------- |
| 给智能体发提示词、添加上下文并审查改动 | [智能体面板](./agent-panel.md)                       |
| 在输入时接受 AI 补全                  | [编辑预测](./edit-prediction.md)                     |
| 重写选中的代码或终端文本              | [行内助手](./inline-assistant.md)                    |
| 同时运行多个 AI 任务                  | [并行智能体](./parallel-agents.md)                   |
| 生成提交信息                          | [Git 提交信息生成](../git.md#ai-support-in-git)      |

## 了解更多 {#learn-more}

| 如果你想……                    | 使用                                                                                                                                          |
| ----------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| 了解隐私与数据控制            | [AI 隐私](./privacy-and-security.md)和[反馈与训练数据](./ai-improvement.md)                                                                    |
| 了解套餐、用量与账单          | [套餐与定价](../account/plans-and-pricing.md)、[Zed 托管模型](../account/zed-hosted-models.md)和[账单](../account/billing.md)                  |

## 关闭 AI {#turn-ai-off}

用 <code class="hljs">zed: open settings</code> 打开设置编辑器，搜索 `Disable AI` 并启用它。

你也可以把它加到设置文件中：

```json 
{
  "disable_ai": true
}
```

关闭 AI 后，所有 AI 功能都会被禁用，包括会话侧栏、智能体面板、编辑预测和行内助手。
