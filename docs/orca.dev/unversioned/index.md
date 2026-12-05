---
source_url: https://orca.dev/docs
source_hash: sha256:930b53593069246340db08b525df73e992c6a397e9842ebf9295599fdd0214f4
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 什么是 Orca？

六十秒速览：Orca 面向谁，以及什么时候该用它。

Orca 是一个桌面 IDE，用于并排运行多个 AI 编程智能体。每个任务都有自己的 git 工作区（worktree）、自己的智能体终端和自己的浏览器标签页——于是你可以把工作铺开到 Claude Code、Codex、Cursor CLI 等工具上，而不用 stash、不用来回切分支、也不会被打断心流。

![Orca 主窗口：左侧是工作区侧边栏，右侧分屏显示智能体终端和 diff 视图](https://orca.dev/whats-new/posters/orca-split-screen.jpg)

Orca 主窗口：左侧是工作区侧边栏，右侧分屏显示智能体终端和 diff 视图

## 什么时候该用 Orca

- 你想让三个智能体并行尝试同一个 bug，然后再挑出最好的那个。
- 你想在交付之前认真审查 AI 生成的 diff。
- 你已经在为 Claude Code、Codex 或 Cursor CLI 付费，想要一个地方统一编排它们。
- 你想让智能体跑在远程——通过 SSH、自托管的 Orca 服务器，或按需启动的 VM——同时不放弃 IDE 体验。
- 你想要一个有自己的名字、记忆和自动化能力的 AI 队友，别人可以从 Slack、GitHub 或 Linear 找到它。参见 [机器人（Bots）](bots.md)。

## 适合谁

Orca 是为那些已经把写代码当职业、并想把 AI 当成杠杆而不是替代品的人设计的。它默认你会读 diff、在意提交、保持工作区整洁。如果你在找的是无代码工具，那 Orca 不是。

## Orca 不是什么

- **不是一个模型。** Orca 运行的是你本来就在用的智能体——自带 Claude、Codex 或 OpenCode 订阅即可。
- **不是 git 的替代品。** 每个工作区都是真正的 git 工作区。你随时可以 `cd` 进去，用原生 git 操作。
- **不是托管 VPS 产品。** Orca 默认跑在你的桌面上。远程算力使用的是你自己掌控的机器和云账号——[SSH 目标](ssh.md)、[自托管 Orca 服务器](remote-servers.md)，或 [云 VM / 按工作区环境](ways-to-run.md#4-云-vm按工作区环境)。

> **下一步**
>
> 先去 [安装](install.md)，然后跟着 [你的第一个 3 智能体会话](first-session.md) 走一遍——这是整套文档里最重要的一页。等你想把智能体移出笔记本时，从 [运行 Orca 的几种方式](ways-to-run.md) 开始。
