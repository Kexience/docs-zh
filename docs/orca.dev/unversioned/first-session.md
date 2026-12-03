---
source_url: https://orca.dev/docs/first-session
source_hash: sha256:5459779f5b91e97b9660657cedfe6ecd6e44f04e7ee52ce0bf720af74c912831
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 你的第一个 3 智能体会话

从空应用起步，五分钟内让三个智能体并行跑起来。

这是整套文档里最重要的一页。读完之后，你会有三个智能体并行处理同一个任务的三种不同思路，并成功交付一个 PR。

![主流程走查——分屏显示三个智能体，每个工作区一个](https://orca.dev/whats-new/posters/orca-split-screen.jpg)

主流程走查——分屏显示三个智能体，每个工作区一个

## 1. 添加仓库

点击侧边栏上的 **Add Repo**，把 Orca 指向一个本地检出目录。Orca 会读取仓库的 git 状态，并把你当前的分支作为**基础 ref**——也就是每个新工作区分支出去的起点。

之后可以在仓库设置里修改基础 ref。

## 2. 创建工作区

点击仓库名旁边的 **+**。输入任务名（"fix-login-race" 就可以——留空的话，Orca 会用海洋生物的名字命名）。

![一键工作区启动器——选一个智能体，或打开一个空终端。默认值可在 Settings 中修改。](https://orca.dev/whats-new/posters/default-agent-opening.jpg)

一键工作区启动器——选一个智能体，或打开一个空终端。默认值可在 Settings 中修改。

启动器打开时会预选你的**默认智能体**（可在 [Settings → Agents](settings.md) 中配置），或者如果你想从冷启动开始，就选一个空终端。被固定的工作区会在侧边栏中突出显示，让你真正在用的那些始终可见。

选择一个**起始 ref**。大多数时候就是你的基础 ref（`origin/main`），但你可以从任意分支或提交开始。

Orca 会在它管理的目录下创建一个真正的 git 工作区，检出分支，然后打开它。

## 3. 选择智能体

在工作区启动器里选择智能体，或者打开一个终端并使用它的**智能体下拉框**。选 Claude Code、Codex、Cursor CLI，或任意一个[受支持的智能体](agents/supported.md)。Orca 会在该工作区里启动智能体；受支持的智能体可以在设置过程中或设置里选择 Chat 时使用 [Chat UI](agents/native-chat.md)。

## 4. 让三个智能体赛跑同一个任务

现在把步骤 2–3 再重复两次。你就有三个工作区了：

- `fix-login-race` → Claude Code
- `fix-login-race-2` → Codex
- `fix-login-race-3` → Cursor CLI

把同一段提示词分别粘贴进去。三个分支。三份 diff。同一个提示词。让它们开始干活。

## 5. 分屏，方便同时观察

把一个工作区的标签页拖到窗格的右侧或底部边缘即可分屏。这样你能同时看到三个智能体。参见 [标签页、窗格与分屏布局](model/tabs-panes-splits.md)。

## 6. 挑出赢家，审查 diff，交付

等智能体都稳定下来，逐个打开工作区的 diff 视图。用 [标注 AI diff](review/annotate-ai-diff.md) 留下行内评论，并把评论发回给最接近正确的那个智能体。

直接在 Orca 里提交并推送——参见 [从 Orca 提交与推送](review/commit-push.md)。另外两个工作区可以一键删除；它们的分支也会一并删除。

> **就这么简单**
>
> 这套流程——添加 → 工作区 → 智能体 → 分屏 → diff → 交付——就是 Orca 的全部。文档里其他每一页，都是对其中某一步的深入展开。
