---
source_url: https://orca.dev/docs/agents/codex
source_hash: sha256:21baebd87c2cdea4a764b1ded9d99a20bef3ab727d40af4aad9bb81fe4319da1
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 在 Orca 中使用 Codex

Codex 是 OpenAI 的智能体 CLI。Orca 对 Codex 的集成是应用中最深入的之一——用量、热切换和重启都会保留账号身份。

## 配置

1. 按 OpenAI 的文档安装 Codex。
2. 在任意终端里登录。
3. Orca 会读取 `~/.codex` 来获取账号和凭据。

## 启动

从智能体下拉框中选择 **Codex**。Orca 会以该工作区为 `cwd` 启动 `codex`，并通过当前选中的账号走认证。

## 账号热切换

很多 Codex 用户会同时跑多个账号来摊开速率限制。Orca 的账号切换器可以在不重新登录、不改配置的情况下切换活动账号。参见 [热切换 Codex 账号](codex-hot-swap.md)。

## 系统默认与额外账号

**System default** 使用你真实的 `~/.codex` 登录（与在 Orca 外部直接运行 `codex` 用的是同一个主目录）。Orca 管理的额外账号会在 Orca 的账号数据下拥有各自的主目录，从而把凭据和 rollout 隔离开。新的 Codex 启动会跟随活动账号；已经在运行的会话会保持启动时所用的主目录，直到你重启它们。

## Codex 0.157 及之后版本

如果 Orca 管理的账号主目录路径太长、超过了 Codex 后台守护进程套接字的限制，Orca 会为该主目录关闭那个守护进程，好让 Codex 能够启动。无论你是从智能体选择器启动 Codex，还是在 Orca 终端里输入 `codex`，都适用这条规则。Orca 会就地保留账号数据，也不会改动你系统的 `~/.codex/config.toml`。

在受影响的主目录里，`codex agents` 以及由守护进程支持的恢复 / 续接功能都不可用。如果 Codex 仍然报 `path must be shorter than SUN_LEN`，参见 [故障排查](../troubleshooting.md)。

## 每个 Codex 终端都运行自己的服务器

在 Codex 0.157 及之后版本中，Orca 终端里的每个 Codex 标签页默认都会运行自己的后台服务器。这让每个标签页的智能体状态保持准确，也避免关闭一个 Codex 标签页时把其他标签页一起带走。它适用于新终端；更新时已经打开的终端保持原有行为，直到你重新打开它们。

- 代价是：用按标签页分开的服务器时，Codex 的共享服务器特性（后台运行、`codex agents`，以及从 Codex 桌面应用或 IDE 打开的会话）看不到在 Orca 中启动的会话。
- 想改为共享 Codex 的服务器，在打开新终端之前关闭 **Settings → Agents → Run each Codex terminal on its own server**，或设置 `ORCA_CODEX_ISOLATE=0`（例如在 shell 启动文件里 `export ORCA_CODEX_ISOLATE=0`）。共享服务器上的 Codex 智能体总览就又能用了。
- 当你自己启动的 Codex 加入共享服务器时，Orca 会在该标签页顶部显示一条提示。它的 **Fix** 会关闭共享；而在更新前打开的标签页上，它会改为建议新开一个终端。

## 嵌套的 Task 子智能体

当 Codex 派生出 Task 子智能体时，Orca 可以在工作区智能体列表和[智能体看板](../model/agents-sessions.md#智能体看板)中把它们显示为父智能体下的子行。展开箭头即可看到每个子项；点击子项会聚焦父终端（子智能体不拥有独立窗格）。

## 移交给另一个智能体

在智能体终端的头部或上下文菜单中，选择 **Hand Off to Another Agent**。Orca 会启动一个新的智能体会话（同一个或不同的 CLI），并根据此前的记录或抓取的上下文注入一段有界的移交提示词。原会话保持不动——这不是 `codex resume`。

## 重启胶囊

Codex 退出后，重启胶囊会用同一个账号重新拉起智能体。如果你在会话中途切换过账号、想用新账号重启，请先用账号切换器，再重启。

## 用量与速率限制

Orca 会读取活动账号本地 Codex 的用量状态，并在状态栏中呈现。参见 [用量与速率限制跟踪](usage-tracking.md)。

## Windows 上的 Codex（WSL）

Windows 上的 Codex 与 macOS、Linux 使用同一个真实的 `~/.codex` 主目录。更新之后 Codex 终端第一次出现时，Orca 会显示一次性提示：Codex 可能会再次要求信任文件夹或批准命令，而你之前在 Orca 内部添加过的 MCP 服务器需要重新添加。已经打开的 Codex 终端会继续在 Orca 之前的主目录上运行，直到你重新打开它们。

在 Windows 上，Orca 既可以从宿主机安装运行 Codex，也可以从某个 WSL 发行版运行。从账号切换器添加一个 WSL 托管的 Codex 账号——Orca 会在该发行版内部创建一个隔离的账号主目录（位于 `~/.local/share/orca/codex-accounts/<id>/home`），把它映射回宿主机上的 `\\wsl.localhost\<distro>\...` 路径用于读取认证，并把启动、热切换和速率限制查询都路由到所选的发行版。如果目标发行版里没装 Codex，**Add account** 对话框会以可操作的错误信息失败，告诉你是哪个发行版缺少该可执行文件。
