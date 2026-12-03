---
source_url: https://orca.dev/docs/agents/cursor-cli
source_hash: sha256:b32c8f50098e5b4ea5942c0edeb60e45bbcf40af1f28991b90d31a69e795e59c
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 在 Orca 中使用 Cursor CLI

Cursor CLI 是 Cursor 的命令行智能体。Orca 提供一等公民级别的支持——从下拉框启动、完整的 OSC 状态检测，以及退出时的重启胶囊。

## 配置

1. 按 [Cursor 的文档](https://cursor.com/cli) 安装 Cursor CLI。
2. 登录一次。
3. Orca 会自动检测 `PATH` 上的该 CLI。

## 启动

从下拉框中选择 **Cursor**。Orca 会以工作区为范围启动该 CLI。Cursor 的 TUI 会发出 Orca 所需的、用于智能体状态圆点的状态事件。

## 模型选择

在终端里，模型选择在 Cursor CLI 内部配置。在 [Chat UI](native-chat.md) 中，可以在编辑器里选择模型，以及它可用的 effort 和 Fast 选项。Cursor Chat 使用你现有的 Cursor 登录；如果已登出，选择 **Sign in** 走一遍登录流程。

Orca 还会基于现有的 Cursor 登录，在状态栏和 **Settings → Accounts → Cursor** 中显示你的 Cursor 套餐用量。参见 [用量与速率限制跟踪](usage-tracking.md)。
