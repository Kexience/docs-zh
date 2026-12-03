---
source_url: https://zed.dev/docs/business/admin-controls
source_hash: sha256:b1fe6dae2b2edd986e36b957becd84e2024887dafd61166a989f24de593c4d52
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 管理员控制

所有者和管理员可以配置适用于组织内每个成员的设置。

大多数控制项在服务端对任何经由 Zed 基础设施路由的内容生效。有些控制项（例如协作开关）在客户端强制执行，并要求成员使用最低 Zed 版本。这些控制项不覆盖[自带密钥（BYOK）配置](../ai/llm-providers.md)、[网关](../ai/use-a-gateway.md)、[本地或自托管模型](../ai/use-a-local-model.md)、[外部智能体](../ai/external-agents.md)、[终端会话](../ai/terminal-threads.md)或[第三方扩展](../extensions.md)，因为这些独立于 Zed 的服务器工作。

## 访问管理员控制项

所有者和管理员可以在 [dashboard.zed.dev](https://dashboard.zed.dev) 的组织仪表板中使用管理员控制项。导航到你的组织，然后从侧栏选择 Data & Privacy 来配置这些设置。

---

## 协作

**Collaboration** 开关控制成员是否可以使用 Zed 的实时协作功能，包括[频道](../collaboration/channels.md)、共享项目和语音通话。对于 Business 组织，协作默认关闭。

该控制项在组织仪表板的 Data & Privacy 页面中配置。它在客户端强制执行，要求成员使用 Zed **0.233 或更高版本**。使用更早版本的成员不会受到该设置约束。

## 托管 AI 模型

**Zed Model Provider** 开关控制成员是否可以使用 Zed 的[托管 AI 模型](../account/zed-hosted-models.md)：

- **开启：** 成员可以在 AI 功能中使用 Zed 的托管模型。
- **关闭：** 成员必须通过 [LLM 提供方](../ai/llm-providers.md)自带模型访问权限，或为 AI 功能使用[外部智能体](../ai/external-agents.md)。

## 编辑预测

**Edit Prediction** 开关控制成员是否可以通过 Zeta 模型族使用 Zed 托管的[编辑预测](../ai/edit-prediction.md)。使用第三方提供方或本地模型进行编辑预测的成员不受影响。

**Edit Prediction Feedback** 控制成员是否可以就编辑预测提交反馈。只有启用编辑预测时才能配置该设置。

## 智能体会话反馈

**Agent Thread Feedback** 开关控制成员是否可以就智能体会话的响应提交反馈。禁用后，成员无法评价 AI 智能体对话或提供反馈。

## 数据共享

在 Free 和 Pro 上，[AI 反馈和训练数据共享](../ai/ai-improvement.md)由每个成员选择加入。在 Business 上，它默认关闭，由上方的 Agent Thread Feedback 和 Edit Prediction Feedback 开关控制。
