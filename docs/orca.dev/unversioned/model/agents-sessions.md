---
source_url: https://orca.dev/docs/model/agents-sessions
source_hash: sha256:e7d187a4b25bd9b00edaadfc13bf0fc74747fbfe9f3d789a40eb0f887abca210
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 智能体与会话

状态圆点、重启胶囊，以及一个智能体会话的生命周期。

一个**智能体会话**，就是一个 CLI 智能体运行在某个工作区的某个终端里。Orca 会跟踪它的生命周期，这样你不必逐个标签页点进去查看，就能随时知道哪些会话在干活、哪些在空闲。

![每张工作区卡片上都内联显示智能体状态——工作中为黄色，完成为绿色](https://orca.dev/whats-new/posters/agent-statuses.jpg)

每张工作区卡片上都内联显示智能体状态——工作中为黄色，完成为绿色

## 状态指示

智能体标签页和工作区行共用同一套状态字形：

- **转圈** —— 正在工作
- **琥珀色问号** —— 在等你（权限确认 / 需要输入）；侧边栏的 "Needs You" 计数使用同一个字形
- **祖母绿对勾**（看板）或**祖母绿圆点**（侧边栏）—— 已完成 / 安静的活动状态
- **红点** —— 阻塞、被中断或失败
- **灰点** —— 空闲
- **无指示** —— 普通 shell，不是可识别的智能体 CLI

状态来自终端的 OSC 标题序列和智能体钩子，Claude Code、Codex 以及另外几个智能体都会发出这些信号。

## 智能体看板

打开 **Settings → Experimental → Agent Dashboard**。Orca 会在左侧边栏新增一个 **Agent Dashboard** 入口：一个跨工作区的智能体看板。

你可以在 [Settings → Shortcuts](../settings.md#shortcuts) 下为 **Toggle Agent Dashboard** 绑定快捷键。它默认没有绑定，并且在终端、编辑器或浏览器标签页获得焦点时也能使用。

### 栏目

- **Needs You** —— 正在等待权限或问题的回答
- **Working** —— 正在积极运行
- **Done** —— 已结束、但你可能还想回顾的会话
- **Idle** —— 约 30 分钟没有报告完成的安静智能体。在看板上**默认隐藏**；请从看板**板级设置**控件（齿轮）里勾选 **Show idle agents**——该控件位于窗内或弹出式界面上，而不是全局 Experimental 设置里。窗内和弹出式视图保持同步。

看板卡片会为 SSH 工作区和已配对的[远程 Orca 服务器](../remote-servers.md)显示主机徽章。悬停或聚焦徽章即可看到保存的主机名，例如 **SSH host · openclaw** 或 **Remote Orca host · Build Mac**。本地工作区不显示主机徽章。

### 打开方式

**In-window**：看板显示在侧边栏旁；**Pop-out**：在独立窗口中打开。

### 搜索与筛选

看板工具栏包含：

- **Search** —— 按工作区、项目或智能体名搜索（当有查询或筛选生效时显示结果数量）
- **Filter** —— 多选 **Project**、**Workspace status** 和 **PR / MR status**（Open、Draft、Merged、Closed、No review）
- 可移除的筛选标签芯片，以及 **Clear all filters**

### 卡片

- **头部** —— 智能体图标、会话**会话名**（可重命名、自动生成的标题、AI Vault / 智能体会话标题，或回退到工作区名）、状态字形
- **预览** —— 有的话显示最后一条用户 / 智能体消息；否则显示任务摘要
- **底部** —— 项目图标、工作区名（当头部已经显示会话名时）、存在时长；有缓存时显示缓存的审查状态。工作区状态只保留在工具栏筛选里——卡片不再显示按工作区的状态圆点。
- **Needs You** 卡片染成琥珀色（并可能显示待回答问题的摘要）；**Done** 卡片染成绿色；其他状态保持中性，所以染色就意味着"看这里"
- 点击卡片即可打开 / 聚焦该智能体的实时终端——包括已配对[远程 Orca 服务器](../remote-servers.md)上的智能体，它们来自运行它们的宿主
- 嵌套的 Codex / Claude 子智能体可以作为可展开的子项挂在父行下面

实验性看板关闭时，工作区卡片仍会内联显示带相同字形的智能体行。如果你看不到状态指示，说明那个会话里的智能体 CLI 不是 Orca 能识别的——请通过智能体下拉框启动它，而不是手动敲二进制名。

## 启动默认值

Orca 启动每个受支持的智能体时，都会预先应用它的全自主权限标志——Claude 用 `--dangerously-skip-permissions`，Codex 用 `--dangerously-bypass-approvals-and-sandbox`，Gemini 用 `--yolo`，选择器里其他每个智能体也有对应的标志。用意是：工作区本身就是沙箱，智能体可以放手干活，而不会被逐个工具的确认提示打断。

如果你想为某个智能体换一套默认值，打开 **Settings → Agents**，展开该智能体的行，编辑它的**启动参数**——Orca 会记住这次覆盖，并在之后每次启动时应用。旁边的 **Reset** 按钮可以把随附的标志恢复回去。

## 重启胶囊

智能体退出时（正常退出或崩溃），标签页上会显示一个 **Restart** 胶囊。点一下就能用相同的智能体和相同的工作目录把它重新拉起。Codex 的重启胶囊还会保留当前账号（参见 [热切换 Codex 账号](../agents/codex-hot-swap.md)）。

## 会话生命周期

1. **启动** —— 从下拉框选一个智能体；Orca 启动该 CLI。
2. **工作** —— OSC 标题更新状态；终端输出可滚动，并支持搜索、复制和 Ghostty 主题。
3. **空闲** —— Orca 检测到工作→空闲的转变，触发一条[智能体完成通知](../notifications.md)。
4. **退出** —— 进程结束；出现 Restart 胶囊。

> 精确的检测规则见 [Orca CLI](../cli/overview.md) 里的 `terminal wait --for tui-idle` 命令。
