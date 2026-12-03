---
source_url: https://zed.dev/docs/ai/privacy-and-security
source_hash: sha256:3b242edc432843601fbed12847fc720cdb2a8c46453075abe237395ca590d377
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# AI 隐私

本页说明 Zed 中 AI 功能的隐私与信任边界，
包括 [Zed 智能体](./zed-agent.md)、[编辑预测](./edit-prediction.md)、
[行内助手](./inline-assistant.md) 以及
[Git 提交信息生成](../git.md#ai-support-in-git)。

默认情况下，Zed 不保留你的提示词或代码上下文。对于
[Zed 托管模型](../account/zed-hosted-models.md)，Zed 拥有来自模型提供方的
不训练承诺，且提供方协议要求对推理请求零数据保留，
但[提供方指定的带安全保留的模型](#provider-safety-retention)除外，
例如 Anthropic 的 Covered Models。
只有当你明确分享反馈或选择加入
训练数据收集时，Zed 才会保留 AI 数据。

## AI 请求路径 {#ai-request-paths}

| 路径 | 由谁处理模型请求 | 需要了解的内容 | 细节 |
| ------------------------------------------------------------ | ------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------- |
| [Zed 托管模型](../account/zed-hosted-models.md) | Zed 把请求路由给托管模型提供方 | 提供方协议禁止用你的提示词或代码上下文进行训练，并要求对推理请求零数据保留，但提供方指定的带安全保留的模型除外，例如 Anthropic 的 Covered Models。 | [Zed 托管模型承诺](#data-retention-and-training) |
| [提供方 API 密钥](./use-api-access.md) | 所配置的提供方 | 提供方按其自身条款处理请求。通过 Zed 保存的提供方密钥存储在系统钥匙串中，而不是 `settings.json` 中。 | [使用 API 访问](./use-api-access.md) |
| [已有订阅](./use-an-existing-subscription.md) | 订阅提供方 | 提供方按订阅条款处理请求。 | [使用已有订阅](./use-an-existing-subscription.md) |
| [网关](./use-a-gateway.md) | 所配置的网关和上游提供方 | 网关和上游提供方按其自身条款处理请求。 | [使用网关](./use-a-gateway.md) |
| [本地模型](./use-a-local-model.md) | 本地服务器或自托管端点 | 本地服务器按你配置该服务器的方式处理请求。 | [使用本地模型](./use-a-local-model.md) |
| [外部智能体](./external-agents.md) | 外部智能体及其所配置的提供方 | 外部智能体按其自身条款处理模型请求。工具和 MCP 行为取决于智能体和 ACP 配置。 | [外部智能体](./external-agents.md) |
| [终端会话](./terminal-threads.md) | 终端中运行的 CLI 或 TUI | 该 CLI 或 TUI 掌管自己的认证、模型路由、工具、指令、MCP 配置和数据处理。 | [终端会话](./terminal-threads.md) |
| [编辑预测](./edit-prediction.md) | 所选的编辑预测提供方 | 每次按键都可能把本地编辑上下文发送给所选提供方。除非启用了训练数据收集，Zeta 的请求会被临时处理；第三方提供方遵循其自身条款。 | [编辑预测](./edit-prediction.md)、[反馈与训练数据](./ai-improvement.md) |
| [智能体工具](./tools.md)、[MCP](./mcp.md) 与集成 | Zed、所配置的 MCP 服务器和外部系统 | 工具可以读取、编辑、搜索、运行命令、抓取 URL 或调用外部系统，取决于配置档、MCP 服务器和工具权限设置。 | [智能体配置档](./agent-profiles.md)、[工具权限](./tool-permissions.md)、[MCP](./mcp.md) |
| 项目信任与指令 | Zed 和受信任的工作树 | 项目内的指令和技能从受信任的工作树加载。外部智能体和终端会话可能读取它们自己的指令文件。 | [工作树信任](../worktree-trust.md)、[技能](./skills.md)、[指令](./instructions.md) |

## Zed 托管模型承诺 {#data-retention-and-training}

对于 Zed 托管模型，Zed 拥有来自模型提供方的承诺：禁止用你的提示词或代码上下文
进行训练，并要求对推理请求零数据保留，
但[提供方指定的带安全保留的模型](#provider-safety-retention)除外，
例如 Anthropic 的 Covered Models。下面链接的公开提供方文档描述的是提供方计划或默认
API 条款；Zed 托管模型的请求受 Zed 与提供方的协议管辖。

| 提供方 | 不训练参考 | 零数据保留参考 |
| --------- | ------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Anthropic | [是](https://www.anthropic.com/legal/commercial-terms) | [是](https://privacy.anthropic.com/en/articles/8956058-i-have-a-zero-data-retention-agreement-with-anthropic-what-products-does-it-apply-to)，[covered model](#provider-safety-retention) 除外 |
| Google | [是](https://cloud.google.com/terms/service-terms) | [是](https://cloud.google.com/terms/service-terms)，见服务条款第 18 和 20(h) 节 |
| OpenAI | [是](https://openai.com/enterprise-privacy/) | [是](https://platform.openai.com/docs/guides/your-data) |

### 指定模型的提供方安全保留 {#provider-safety-retention}

一些提供方要求对特定模型进行有限的数据保留，作为提供这些模型的条件，
在所有可获取这些模型的平台上均如此。Anthropic 对其指定为 Covered Models 的模型
（包括 Claude Fable 5.1 和 Claude Fable 5）保留提示词和输出，
出于信任与安全目的至少 30 天。Zed 无法退出这种保留；只要这些模型被提供，
它就会生效。见
[Anthropic 对 Covered Models 的数据保留做法](https://support.claude.com/en/articles/15425996-data-retention-practices-for-covered-models)。

对于这些模型：

- 不训练承诺仍然适用。保留的数据用于安全
  审查，而不是模型训练。
- Zed 不保留你的提示词或输出。保留发生在
  提供方一侧，遵循提供方文档中的访问控制与删除
  时限。
- 所有其他 Zed 托管模型保持零数据保留处理。

如果你不希望提供方侧保留，请使用提供方未指定为安全保留的模型。改用
[你自己的 API 密钥](./use-api-access.md) 或
[订阅](./use-an-existing-subscription.md) 并不能避免受覆盖模型的这种保留，
因为提供方在所有提供这些模型的平台上都会施加该保留。

## Zed 保留的 AI 数据 {#ai-data-retained-by-zed}

只有当你明确分享或选择加入时，Zed 才可能保留 AI 数据：

- [响应评价与反馈](./ai-improvement.md#ai-feedback-with-ratings)
  可以把对话会话发送给 Zed 用于审查和改进。
- [编辑预测训练数据](./ai-improvement.md#edit-predictions)
  仅在你选择加入、项目为开源且文件未被排除时收集。

关于每种选择加入情形下可以存储的完整列表，见[反馈与训练数据](./ai-improvement.md)。

## 控制项与相关隐私文档 {#controls-and-related-privacy-docs}

- [遥测](../telemetry.md)：Zed 收集哪些遥测数据以及如何控制
  它。
- [Business 隐私](../business/privacy.md)：Zed Business 如何在
  整个组织内强制执行隐私设置。
- [管理员控制](../business/admin-controls.md)：所有者和管理员如何控制
  Zed 托管模型、编辑预测和反馈共享。
- [AI 快速开始](./quick-start.md#turn-ai-off)：如何关闭 AI。
- [隐私政策](https://zed.dev/privacy-policy)：Zed 的隐私政策。
- [次级处理者](https://zed.dev/subprocessors)：Zed 的次级处理者。
- [服务条款](https://zed.dev/terms)：Zed 的条款。
