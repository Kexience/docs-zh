---
source_url: https://zed.dev/docs/ai/agent-settings
source_hash: sha256:a5b96c7ea901d66e189894f04811691e4f9cfc4a26daf92c506ebbe4cb62de90
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 智能体设置

智能体设置位于设置编辑器的 **AI** 区域，该区域配置模型提供方、外部智能体和 MCP 服务器。
用 <code class="hljs">agent: open settings</code> 打开它（也可从[智能体面板](./agent-panel.md)右上角菜单进入），它会直接带你到 AI 页面。
你也可以用 <code class="hljs">zed: open settings</code> 并在侧栏中选择 **AI** 到达同一页面。

在 AI 页面中，LLM 提供方、外部智能体和 MCP 服务器各自作为独立的子页面打开在 **General** 区域下。

| 入口 | 打开方式 | 用途 |
| --------------- | ------------------------------- | --------------------------------------------------------------------------- |
| 设置编辑器 | <code class="hljs">agent: open settings</code>   | AI 设置：LLM 提供方、外部智能体、MCP 服务器及相关页面 |
| 设置文件 | <code class="hljs">zed: open settings file</code> | 直接编辑 JSON 以及界面上未暴露的设置 |

关于设置的一般机制，见[配置 Zed](https://zed.dev/docs/configuring-zed)。

## LLM 提供方 {#llm-providers}

`LLM Providers` 区域为 Zed AI 功能配置模型提供方，包括 Zed 智能体、行内助手、Git 提交信息生成、会话摘要以及类似的模型驱动功能。

用这个区域可以：

- 登录受支持的订阅制提供方
- 输入提供方 API 密钥
- 添加兼容 OpenAI 的提供方
- 移除提供方

关于模型访问路径和各提供方的具体设置，见 [LLM 提供方](./llm-providers.md)。

## 功能专用设置 {#feature-specific-settings}

一些 Zed AI 功能在 `settings.json` 中有自己的模型或提示词设置，包括：

- `agent.inline_assistant_model`
- `agent.commit_message_model`
- `agent.thread_summary_model`
- `agent.compaction_model`
- `agent.subagent_model`
- `agent.commit_message_instructions`
- `agent.inline_alternatives`

用 `agent.commit_message_instructions` 设置仅适用于生成的 Git 提交信息的指令：

```json 
{
  "agent": {
    "commit_message_instructions": "Use the Conventional Commits format: <type>(<scope>): <description>."
  }
}
```

功能专用模型的示例见[功能专用模型](#feature-specific-models)。

## 自动压缩 {#automatic-compaction}

Zed 智能体可以在长会话达到所选模型的上下文窗口之前自动压缩它们。压缩会总结较早的消息，让你无需开启新会话就能继续使用对话。

自动压缩默认启用，在会话达到模型上下文窗口的 `90%` 时运行。你可以在 `settings.json` 中更改阈值或禁用自动压缩：

```json 
{
  "agent": {
    "auto_compact": {
      "enabled": true,
      "threshold": "90%"
    }
  }
}
```

`threshold` 值可以是以下之一：

| 值 | 含义 |
| ------------------------------- | ------------------------------------------------------------------------------ |
| 百分比字符串，如 `90%` | 当会话使用模型上下文窗口的该百分比时压缩。 |
| 正整数，如 `100000` | 使用该数量 token 之后压缩。 |
| 负整数，如 `-20000` | 当模型上下文窗口剩余不足该数量 token 时压缩。 |

`0` 不是有效阈值。如果阈值无效，Zed 会回退到 `90%`。

你可以随时在智能体面板的消息编辑器中输入 `/compact` 手动压缩 Zed 智能体会话。关于会话 token 用量和压缩行为的更多内容，见 [Token 用量与压缩](./agent-panel.md#token-usage)。

## 压缩模型 {#compaction-model}

默认情况下，上下文压缩（`/compact` 和自动压缩）使用会话当前选定的模型。设置 `agent.compaction_model` 可以使用不同的模型：

```json 
{
  "agent": {
    "default_model": {
      "provider": "anthropic",
      "model": "claude-opus-4-6"
    },
    "compaction_model": {
      "provider": "anthropic",
      "model": "claude-sonnet-4-5"
    }
  }
}
```

**注意：**

- 为保证行为可预测，配置的模型的上下文窗口至少应与会话的主模型一样大。

## 外部智能体 {#external-agents}

外部智能体区域配置通过 ACP 集成的智能体。

用 `Add Agent` 可以：

- `Install from Registry`
- `Add Custom Agent`

关于设置细节和支持边界，见[外部智能体](./external-agents.md)。

## MCP 服务器 {#mcp-servers}

`MCP Servers` 页面配置连接到 Zed 的 Model Context Protocol 服务器。

用（页面标题栏中的）`Add Server` 可以：

- `Add Local Server`
- `Add Remote Server`
- `Install from Extensions`

每个已配置的服务器行提供：

- 一个 `Configure`（齿轮）按钮用于编辑该服务器
- 一个 `Uninstall`（垃圾桶）按钮用于移除它
- 一个用于启用或禁用它的开关

关于 MCP 设置、认证、服务器状态和智能体路径边界，见 [MCP](./mcp.md)。

## 相关配置 {#related-configuration}

有些 AI 设置不在 AI 设置页面上配置：

| 任务 | 前往 |
| ------------------------------------------------------------ | ---------------------------------------------- |
| 选择 Zed 智能体会话中可用的工具 | [智能体配置档](./agent-profiles.md) |
| 控制工具调用是允许、拒绝还是需要确认 | [工具权限](./tool-permissions.md) |
| 配置可复用的任务指令 | [技能](./skills.md) |
| 配置始终生效的个人或项目指令 | [指令](./instructions.md) |
| 配置编辑预测提供方 | [编辑预测](./edit-prediction.md) |
| 关闭 AI | [AI 快速开始](./quick-start.md#turn-ai-off) |
| 编辑原始设置 JSON | [配置 Zed](https://zed.dev/docs/configuring-zed) |

## 功能专用模型 {#feature-specific-models}

Zed 支持为行内助手、Git 提交信息生成、会话摘要和子智能体配置功能专用模型设置。当你为特定工作流需要不同模型时，在设置中配置这些项。

关于模型访问，见 [LLM 提供方](./llm-providers.md)；完整的设置参考见[全部设置](../reference/all-settings.md)。

### 子智能体模型 {#subagent-models}

默认情况下，Zed 智能体的子智能体继承父会话的模型、思考设置、推理努力程度和速度。在 `settings.json` 中设置 `agent.subagent_model` 可以选用独立的模型、推理和速度设置。你可以要求智能体为子智能体使用特定模型来覆盖模型。当该模型与 `agent.subagent_model` 中的提供方和模型一致时，其 `enable_thinking`、`effort` 和 `speed` 设置会被保留。此设置不配置[外部智能体](./external-agents.md)。

用 `provider` 和 `model` 配置此设置。要为支持推理努力程度的模型选择该值，还要设置 `enable_thinking` 和 `effort`：

```json 
{
  "agent": {
    "subagent_model": {
      "effort": "low",
      "enable_thinking": true,
      "model": "claude-opus-4-6",
      "provider": "anthropic"
    }
  }
}
```

选择所选模型支持的 `effort` 值。在此对象中省略 `effort` 不会继承父会话的努力程度，而是交由所选提供方和模型的默认行为决定。省略 `enable_thinking` 时默认为 `false`，不过无法禁用思考的模型仍会使用思考。

要查找支持的努力程度取值：

1. 在新建的原生 Zed 智能体会话中从模型选择器选择目标提供方和模型，即使它已被选中，这样会把它保存为 `agent.default_model`。
2. 如果思考已关闭，先启用它，然后打开思考努力程度菜单。"Change Thinking Effort" 菜单会列出该模型支持的级别。如果该模型没有提供努力程度选项，请省略 `effort`。
3. 选择一个级别，并在 `settings.json` 中读取 `agent.default_model.effort`，得到用于 `agent.subagent_model.effort` 的准确值。

这些控件会更改当前会话。当会话使用默认模型且存在匹配的收藏模型时，它们也会更新 `agent.default_model`，除非会话处于[仅限本会话](./agent-panel.md#changing-models)模式。如有需要，事后恢复你之前的选项。

可选的 `speed` 字段接受 `"fast"` 或 `"standard"`。它只适用于支持快速模式的模型。在 `agent.subagent_model` 中省略它会使速度保持未指定，而不是继承父会话的速度。

| 模型选择 | 应用的设置 |
| --------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 未请求特定模型，且 `agent.subagent_model` 未设置 | 继承父会话当前的思考、努力程度和速度设置。 |
| 未请求特定模型，且已配置 `agent.subagent_model` | 使用 `agent.subagent_model` 中的 `enable_thinking`、`effort` 和 `speed`。 |
| 请求的模型与 `agent.subagent_model` 中的提供方和模型一致 | 使用 `agent.subagent_model` 中的 `enable_thinking`、`effort` 和 `speed`。 |
| 请求的模型与 `agent.subagent_model` 不同，或 `agent.subagent_model` 未设置 | 使用匹配的 `agent.default_model` 设置。若无匹配项，则在支持时启用思考，在可用时使用该模型的默认努力程度，并保持速度未指定。 |

使用匹配的 `agent.default_model` 设置时，不受支持或省略的 `effort` 会在可用时回退到所选模型的默认努力程度。

如果配置的模型不可用，子智能体会使用父会话的模型及其思考、努力程度和速度设置。

智能体只能为子智能体请求模型，不能请求单独的努力程度或速度。请求父会话自身的模型并不等同于不请求特定模型：此时适用表格中关于请求模型的规则，而不是继承父会话的当前设置。使用请求或配置模型的子智能体不会跟随父会话的模型、推理或速度设置的后续更改。恢复子智能体会保留其现有的模型、推理和速度设置。

## 模型温度 {#model-temperature}

大多数 Zed AI 功能使用所选模型的默认生成行为。
当你需要为某个提供方、某个模型或某个特定的提供方/模型组合设置温度时，使用 `agent.model_parameters`。

```json 
{
  "agent": {
    "model_parameters": [
      {
        "provider": "anthropic",
        "model": "claude-sonnet-4-5",
        "temperature": 0.2
      }
    ]
  }
}
```

Zed 按从后到前的顺序检查匹配的条目。条目可以省略 `provider` 或
`model` 以扩大适用范围。关于自定义模型条目、上下文窗口或网关路由等
提供方专用配置，见
[LLM 提供方](./llm-providers.md) 以及各提供方的设置页面。

## 规则、技能与指令 {#rules-skills-instructions}

可复用的规则已由[技能](./skills.md)取代。始终生效的规则已移至[指令](./instructions.md)，包括个人 `AGENTS.md` 和项目指令文件。

较旧的版本或过渡期界面可能仍会提到 `Rules`。可复用的任务指令请使用[技能](./skills.md)，始终生效的上下文请使用[指令](./instructions.md)。
