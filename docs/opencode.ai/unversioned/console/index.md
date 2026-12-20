---
source_url: https://opencode.ai/docs/console/
source_hash: sha256:a93b5f45bebae053cebfeeae7c095e236634c96d9a001396a1b6cfd4e28a95c9
translated_at: 2026-12-20T10:22:50+08:00
translation_version: 3
---

# Console 简介

[OpenCode Console](index.md) 是一项可选服务，无论个人还是团队使用 OpenCode，都能从中获得额外优势。

- [工作区](workspaces/index.md)，用于与你的[团队](members/index.md)共享访问权限
- [推理](models/index.md)，同时支持专有模型和开源模型
- [Providers](providers/index.md)，用于通过 Console 网关连接你自己的 provider 账户
- 用量跟踪和[预算](budgets/index.md)控制
- 部署团队范围的策略以控制 OpenCode 行为
- [网页搜索](websearch/index.md)
- [Harnesses](harnesses/index.md)，用于在 Claude Code、Codex 和其他 agent 中使用 Console 模型
- [OpenCode Go、Go Plus 和 Go Teams](go/index.md)，分别为 $10、$40 和 $20/成员/月的订阅，用于访问开源模型

## 开始使用

你可以独自使用 Console。除非通过邀请注册，否则你会从[个人工作区](workspaces/index.md)开始。

1. 登录 [Console](index.md)。
2. 在侧边栏中打开 **Go subscription** 以[订阅](go/index.md)，**Billing** 以[添加额度](billing/index.md#add-credits)，或 **API › BYOK** 以[连接 provider](providers/index.md)。
3. 在 OpenCode 中运行 `/connect`，然后选择工作区。
4. 可选：[邀请](members/index.md#invite-members)你的团队。

```text
/connect
```

## 策略

拥有者和管理员在 **Rules** 中管理 provider 和工具访问权限。已连接的客户端会在约一分钟内收到适用于自己的[策略语句](../policies/index.md#console)。它们会覆盖用户和项目设置。托管偏好设置和系统配置文件仍然优先于工作区。请参阅[优先级](../policies/index.md#precedence)。
