---
source_url: https://orca.dev/docs/agents/mcp-servers
source_hash: sha256:f61217ba369dfeddfd69793dbf76c8e89dfbabad4b9811868ee79dad3e094db3
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# MCP 服务器

为运行在你电脑或远程主机上的智能体添加 MCP 服务器。

Model Context Protocol（MCP）服务器让兼容的智能体获得额外的工具。在 **Settings → MCP servers** 下，为运行你智能体的那台电脑或[远程 Orca 服务器](../remote-servers.md)添加它们。用主机选择器决定这份列表存放在哪里。

## 添加并配置服务器

选择 **Add a server** 从目录中挑选，或选择 **Custom server** 粘贴 URL、命令、一段 `mcpServers` 配置块，或 `claude mcp add` / `codex mcp add` 命令行。用 **Edit details** 输入请求头、参数或环境变量。如果某个服务器需要登录，按浏览器提示操作；在完成之前，它的行会显示 **Needs sign-in**。

打开某个服务器可以选择哪些智能体和工作区可以使用它。工作区清单里包含 **Workspaces added later**。对于命令型服务器，**Advanced → Share one process across agents** 会让多个智能体共用一个副本；该进程不会在工作区文件夹内运行。

改动会应用到新会话。聊天会在下一轮拾取它们。正在运行的终端智能体保持最初的服务器；Orca 会提议重启空闲终端，而忙碌的终端则等它们结束。

主机列表为空时，会提供 **Copy from**（从这台电脑复制）。地址和命令会被复制，但保存的值和登录状态不会，所以需要在那台主机上重新登录。

## 已有服务器、仓库与机器人

**In your agents** 列出配置在智能体设置里的服务器。**Move to Orca** 会把它添加到 Orca 并从那些设置中移除（同时保留备份）；**Copy to Orca** 则保持原样不动。

在 **Settings → Repository → MCP servers** 下，选择哪些主机服务器适用于该仓库或文件夹。定义在仓库自带 MCP 文件里的服务器以只读方式显示。想给机器人访问主机服务器的权限，在它的 **Tools** 中打开 **Your MCP servers**；该选项默认关闭。关闭它会立即撤销访问。参见 [机器人连接器](../bots/connectors.md)。

如果某个服务器连不上，查看它的行给出的原因，用 **Refresh** 或到它的详情页重新检查。在结构化聊天中，用 `/mcp` 查看服务器并管理可用的登录与连接；参见 [Chat UI](native-chat.md)。
