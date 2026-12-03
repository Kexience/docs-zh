---
source_url: https://orca.dev/docs/agents/claude-code
source_hash: sha256:2ca3a9fe4a803d315666796782b857acf717640c5e1ce4a8386cca93a21340d3
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 在 Orca 中使用 Claude Code

Claude Code 是 Anthropic 的智能体 CLI。Orca 把它作为一等公民的终端智能体来运行，支持账号感知的会话启动、用量统计和账号热切换。

## 配置

1. 安装 Claude Code（`npm i -g @anthropic-ai/claude-code`，或按 Anthropic 的文档操作）。
2. 在任意终端里登录一次。
3. Orca 会自动读取 `~/.claude`——无需额外配置。

## 启动

在任意工作区打开一个终端，从智能体下拉框里选择 **Claude Code**。Orca 会以该工作区作为工作目录启动它，并注入一个状态行钩子，发出 Orca 用来驱动状态圆点的 OSC 标题事件。

## 用量与速率限制

Orca 读取你本地的 `~/.claude` 用量状态，并在状态栏显示当前用量以及接近速率限制的程度。参见 [用量与速率限制跟踪](usage-tracking.md)。

## 账号热切换

Orca 支持多个 Claude 账号，并可以一键切换，流程与 Codex 一致。即使有正在运行的 Claude 会话，账号切换也能工作——Orca 会在守卫后暂存进行中的切换，避免触发重叠的认证刷新。切换会保留你共享的 MCP 服务器登录，所以切完之后不需要重新认证 MCP 服务器。参见 [热切换 Codex 账号](codex-hot-swap.md)——Claude 的流程在结构上完全相同。

## 子智能体与团队

后台子智能体和 Agent Teams 队友，可以在工作区智能体列表和[智能体看板](../model/agents-sessions.md#智能体看板)中，作为主智能体下方的可展开子行显示。选中某个子项可以在主智能体终端里查看它的记录，再选中父项即可返回；眼睛图标标记当前显示的是哪份记录。当 Claude 状态钩子可用时，这个导航默认开启。如果你更希望主终端始终留在视野里，可以在 **Settings → Agents → Claude subagent navigation** 下关闭它。改动此设置后请启动一个新的 Claude 会话。

## 钩子与记忆

Claude Code 支持按仓库的钩子和记忆文件。Orca 在 [智能体钩子与记忆](hooks-memory.md) 中呈现它们。
