---
source_url: https://orca.dev/docs/agents/session-history
source_hash: sha256:4c6a1f510929ec40efe2c91e77fd13da7752535f78b957e9506378c458100cc3
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 智能体会话历史

从 Orca 的右侧边栏浏览并恢复过去的 Claude、Codex、Muse Code、Cursor、Gemini 以及其他智能体会话。

Orca 会扫描受支持的智能体 CLI 留在磁盘上的会话记录，并在右侧边栏的 **Agent Session History** 面板中列出它们。选一个过去的会话，点击 **Resume**，Orca 就会在一个新的终端里运行该智能体的恢复命令——同样的 `cwd`、同样的会话 ID，不必自己折腾 `--resume` 标志。

## 打开面板

打开右侧边栏，切到 **Agents** 标签页。面板标题是 "Agent Session History"。

头部显示类似 `12 shown · 47 recent` 的计数，以及一个搜索框。输入内容即可按会话标题、工作目录、分支、模型或对话预览文本筛选。

会话历史还可以搜索来自其他已连接电脑和已配对 Orca 服务器的已索引记录。在 **Settings → Session History** 下为你想搜索的电脑打开 **Search inside sessions**（或使用 **Enable on all computers**）。当某台电脑离线或未授予索引访问权限时，Orca 会显示一条主机范围提示。可搜索的数据保留在各自电脑上；本地面板仍可浏览尚未加入索引的会话。

对于脚本和终端工作流，使用 [`orca search`](cli/reference.md会话搜索) 查询同一个索引，无需打开面板。

## 范围

面板顶部的范围切换器决定显示哪些会话：

- **Workspace** —— 当前工作区或工作区的会话，取决于当前活动工作区上下文。
- **Project** —— 解析到当前活动 Orca 项目的会话。
- **All** —— Orca 在这台机器上为所有智能体找到的每一个会话。

远程工作区可以浏览本地历史，但恢复动作只能从本地工作区执行——当活动工作区是远程的时，Orca 会在面板中告诉你。

## 视图选项

视图选项菜单（在搜索框旁边）控制扫描哪些智能体、以及会话如何分组：

- **Agents** —— 逐个开关 CLI（Claude、Codex、Muse Code、Hermes、Pi、OMP、Prime Agent、Cursor、Gemini、Antigravity、Rovo Dev、Copilot、OpenCode、Grok、OpenClaw、Devin、Droid、Kimi、Kiro、CodeBuddy、ZCode、Qoder）。被禁用的智能体在扫描时会被跳过。用 Agents 头部里的 **Select all** / **Clear** 一次翻转全部——**Clear** 会一个都不选，这样你可以只打开关心的 CLI，又不必在长列表里逐个取消勾选。空选择会显示 **No agents selected**，而不是通常的空筛选提示。
- **Group** —— `Project`、`Folder`（每个 `cwd` 一个标题）或 `Agent`（每个 CLI 一个标题）。
- **Hide empty sessions** —— 丢弃没有记录任何消息的会话。

用会话列表上方的排序控件可以在浏览时按 **Last updated** 或 **Created** 排序。搜索时，该控件会改为提供 **Most relevant** 或 **Newest**。相关度相同的匹配会先显示更新的会话。你的搜索排序与浏览排序分开记忆。如果搜索达到了扫描上限，在结果下方选择 **Show more** 继续往前搜索。

## 恢复会话

点击会话行可以打开详情：工作目录、分支、模型、消息数量、**First prompt**，以及最近的对话轮次。展开详情时，**First prompt** 会从记录中载入未截断的第一条用户消息（列表行只保留一小段预览用于搜索）。用那张卡片上的 **Copy** 可以把完整的提问放进剪贴板——在不想重新打开日志的情况下复用长提示词时很有用。你也可以把已启用的会话行拖进工作区来恢复它。从行的操作菜单里你可以：

- **Resume** —— 在该会话的 `cwd` 中打开一个新终端，并运行该智能体的恢复命令（例如 `claude --resume <id>`、`codex resume <id>`、`muse resume <session-id>`、`pi --session <session_file>`、`prime-agent --resume <path>`、`cursor-agent --resume <id>`、`acli rovodev run --restore <id>`）。当原会话设置过 `CODEX_HOME` 时，Codex 会话还会重新导出它。
- **Resume in New Native Chat** —— 对于符合条件的会话，打开一个能看到此前对话的新结构化聊天标签页（Claude 必须在其原工作区恢复；Codex 可以在另一个工作区恢复；在文件夹工作区里开始的聊天会在同一个文件夹里恢复）。**Resume in New CLI** 则相反，把结构化聊天的对话分叉到一个终端。两者也都在标签页的右键菜单里。一旦某段对话被保留给结构化聊天，终端里的 **Resume** 就不再对它可用。可用性参见 [Chat UI](native-chat.md)。

Droid 和 Kimi 的终端会话也可以使用 **Resume in New Chat**；聊天会在该会话原本的文件夹中恢复。Hermes 终端会话可以在其原工作区和 profile 中使用 **Resume in New Chat**。参见 [Hermes 聊天要求](agents/native-chat.md结构化聊天)。

Pi 从其钩子上报的磁盘会话文件恢复（`--session <path>`），而不是从裸会话 ID。如果那个文件缺失，即使会话 ID 存在，该行的 Resume 也不可用。

- **Copy resume command** —— 把同样的 shell 命令复制到剪贴板，供外部终端使用。
- **Copy session ID** / **Copy log path** —— 用于写脚本，或把记录附到 bug 报告里。
- **Open log** / **Reveal log** —— 在 Orca 中打开原始记录文件，或在操作系统的文件管理器中定位它。
- **Open cwd** —— 把该会话的工作目录作为工作区打开。

> **恢复需要本地工作区**
>
> 恢复操作会在 Orca 渲染所在的机器上运行智能体 CLI。如果你连接的是远程工作区，请先切回本地工作区（或使用 **Copy resume command** 自己在远端运行），再点击 **Resume**。

## 记录从哪里来

Orca 读取每个智能体自己的磁盘会话存储——Codex 的 `~/.codex/sessions`、Claude 的 `~/.claude` 历史、Muse Code 的 `~/.local/share/muse/sessions`、Cursor 的会话日志、OpenCode 的旧版会话文件或 `~/.local/share/opencode/opencode.db`、CodeBuddy 在 `.codebuddy/projects` 下的项目记录、ZCode 存储的记录、Qoder 的 `~/.qoder/projects` 记录等等。没有额外需要开启的东西；只要 CLI 写出了记录，下一次扫描后它就会出现在面板里。用头部的 **Refresh Session History** 按钮可以按需重新扫描。

## 下一步

- [热切换 Codex 账号](codex-hot-swap.md) —— 在不重启活动会话的情况下切换它背后的 Codex 登录。
- [钩子与记忆](hooks-memory.md) —— 控制智能体每次启动（包括恢复的会话）时拾取哪些上下文。
