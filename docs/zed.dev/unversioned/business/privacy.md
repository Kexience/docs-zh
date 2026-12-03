---
source_url: https://zed.dev/docs/business/privacy
source_hash: sha256:13032a705a69bd93a18031359a36a6190f239603df66a80ea221690578556566
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 企业版隐私

Zed Business 移除了 Free 和 Pro 中提供的按成员数据共享选项。这些保护对每个 Business 组织都默认开启。管理员可以在 [Admin Controls](./admin-controls.md) 中调整它们；单个成员无法选择开启或关闭。

## 默认强制执行的内容

对于 Zed Business 组织的所有成员：

- **不共享提示词：** 对话和提示词绝不与 Zed 共享。成员无法通过
  [评分方式提供 AI 反馈](../ai/ai-improvement.md#ai-feedback-with-ratings)来选择开启。
  管理员可以启用 Agent Thread Feedback 来允许这一点。
- **不共享训练数据：** 代码上下文绝不与 Zed 共享用于
  [编辑预测模型训练](../ai/ai-improvement.md#edit-predictions)。
  成员无法单独选择开启。管理员可以启用 Edit Prediction Feedback 来允许这一点。

这些保护在服务端强制执行，并适用于所有组织成员。

## 个人套餐的差异

在 Free 和 Pro 上，数据共享是选择性加入的：

- 成员可以对 AI 回复进行评分，这会把该对话分享给 Zed。
- 成员可以选择为开源项目加入编辑预测训练数据收集。

Zed Business 成员无法使用这两项中的任何一项。

## 哪些数据仍会离开组织

这些控制涵盖 Zed 存储和训练的内容。它们不会改变 AI 推理的工作方式：当成员使用 Zed 托管的模型时，提示词和代码上下文仍会发送给相应的提供方（Anthropic、OpenAI、Google 等）以生成回复。Zed 与这些提供方签有不训练的承诺，并对除[提供方指定、带安全保留的模型](../ai/privacy-and-security.md#provider-safety-retention)（例如 Anthropic 的 Covered Models）以外的所有模型承诺零数据保留。详情请参见 [AI 隐私](../ai/privacy-and-security.md#data-retention-and-training)。

[自带密钥](../ai/llm-providers.md)、[网关](../ai/use-a-gateway.md)、[本地或自托管模型](../ai/use-a-local-model.md)、[外部智能体](../ai/external-agents.md)以及[终端会话](../ai/terminal-threads.md)都受各自提供方、网关、服务器、智能体或 CLI 自身条款的约束。

## 其他管理员控制项

管理员在 [Admin Controls](./admin-controls.md) 中还有额外选项：

- 通过 Zed Model Provider 开关完全禁用 Zed 托管的模型，使任何
  提示词都不会到达 Zed 的基础设施
- 在整个组织范围内禁用编辑预测
- 禁用 Edit Prediction Feedback
- 禁用 Agent Thread Feedback
- 禁用实时协作

完整列表请参见 [Admin Controls](./admin-controls.md)。
