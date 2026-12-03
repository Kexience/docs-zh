---
source_url: https://zed.dev/docs/business/overview
source_hash: sha256:a413fc5ebc6b61e54ec1aa0e7bd6dfa67e6da6bcc1755f47f714b0edc56d4053
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Zed Business

Zed Business 是为你的团队准备的 Zed。拥有付费 Business 席位的成员可以使用 Zed 托管的 AI 模型和不限量的编辑预测。管理员控制哪些 AI 功能可用、哪些数据会离开你的环境以及如何追踪 AI 支出。

它适合希望使用现代 AI 工具又不愿在安全上妥协的团队，也适合因采购或合规要求而无法部署 Zed 的公司。

## 包含的内容

每个成员都可以使用所有[托管 AI 模型](../account/zed-hosted-models.md)和[编辑预测](../ai/edit-prediction.md)。

对于组织：

- **强制执行的数据控制：** 管理员在 Data & Privacy 仪表板中为
  整个组织配置 AI 和数据设置。控制项包括
  [Zed Model Provider](./admin-controls.md#hosted-ai-models)、
  [编辑预测](./admin-controls.md#edit-predictions)、
  [编辑预测反馈](./admin-controls.md#edit-predictions) 和
  [智能体会话反馈](./admin-controls.md#agent-thread-feedback)。成员
  不能单独覆盖这些设置。
- **默认私密：** 未经明确选择加入，Zed 不会存储你的提示词，也不会用它们训练。
  [用于改进 AI 的数据共享](../ai/ai-improvement.md) 是选择加入的：成员
  可以选择共享，但绝不会被自动纳入。管理员可以
  [在整个组织范围内强制执行](./admin-controls.md#data-sharing)，阻止成员
  选择加入。
- **[角色与权限](../roles.md)：** 所有者、管理员、账单管理员
  和成员具有不同的访问级别。账单管理员可以管理账单，
  但不占用付费 Business 席位，也不会获得 Business
  订阅的 AI 访问权限。
- **合并账单：** 你团队的许可和 AI 用量出现在
  [一张发票](../account/billing.md#organization)上，不会为每个成员单独出账。

## 快速开始

要为你的团队设置 Zed Business，见[组织](./organizations.md)。

关于价格，见[套餐与定价](../account/plans-and-pricing.md)。
