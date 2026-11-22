---
source_url: https://opencode.ai/docs/console/websearch/
source_hash: sha256:2720f5439b931c5eba3af1bf32787f5b11ebc85d77f835d0bdccaf56f0156c33
translated_at: 2026-11-22T10:22:17+08:00
translation_version: 2
---

# Console 网页搜索

Console 为已连接的 OpenCode 用户提供托管网页搜索。工作区所有者或管理员只需为工作区启用一次，成员无需单独配置搜索 provider 的密钥。

每次成功搜索收费 **$0.01**，计入工作区余额和成员消费限额。

## 启用

1. 以工作区所有者或管理员身份登录 [Console](../index.md)。
2. 打开 **Integrations**，在 **Hosted Web Search** 上点击 **Set up**。
3. 点击 **Enable**。

随后每位成员通过 `/connect` 将 OpenCode 连接到该工作区。

```text
/connect
```

工作区配置会将 **OpenCode Web Search** 选为默认 provider。成员无需设置 `websearch.provider`，也无需添加 provider API 密钥。若成员自行设置了 `websearch.provider`，则保留其自身的选择。

## 搜索

在提示词中向 OpenCode 询问当前信息。搜索由 OpenCode 发起，而不是在 Console 的交互页面中进行。

```text
Find the latest Bun release and summarize the changes with source links.
```

托管 provider 会搜索公共网页并返回最多八条结果。OpenCode 使用这些结果回答提示词并引用来源。

参阅[网页搜索指南](../../websearch/index.md)以配置权限或禁用该工具。

## 计费

搜索返回有效结果集后，Console 收取 **$0.01**。失败及被限流的搜索不收费。

网页搜索在 **Activity › Usage**、**Activity › Overview**、成员活动、发票和 CSV 导出中与模型用量分开显示。适用的全消费预算策略会包含网页搜索费用。

## 隐私

托管网页搜索实行零数据留存。Console 及其托管搜索 provider 处理每条查询及其结果，但不存储其内容。
