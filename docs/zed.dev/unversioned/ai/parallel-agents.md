---
source_url: https://zed.dev/docs/ai/parallel-agents
source_hash: sha256:86ce3f4330b0771d39cc6028964ec2b00b4c1845284c8d35bef63a18beef6884
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 并行智能体

并行智能体让你可以从会话侧栏同时运行多个智能体会话和终端会话。每个会话都独立工作，拥有自己的智能体、上下文窗口和对话历史。终端会话与智能体会话一起出现在同一个侧栏中，因此你可以在不离开智能体面板的情况下在它们之间切换。

用 <kbd class="keybinding">cmd-alt-j&#124;ctrl-alt-j</kbd> 打开会话侧栏。

使用标题栏用户菜单中的 **Panel Layout > Agentic**（或 <code class="hljs">workspace: use agentic layout</code> 操作）可以让智能体面板和会话侧栏位于左侧，项目面板、Git 面板和其他面板位于右侧。使用 **Panel Layout > Classic**（或 <code class="hljs">workspace: use classic layout</code>）可恢复面向编辑器的布局。你仍然可以通过右键点击任意面板图标来重新排列各个面板。

## 会话侧栏 {#threads-sidebar}

侧栏按项目分组显示你的会话。每个项目都有自己的分区和标题。会话显示在下方，带有标题、状态指示器以及正在运行它的智能体。运行在关联 Git 工作树中的会话会与其主工作树显示在同一个项目下。见[工作树隔离](#worktree-isolation)。

终端会话也会作为条目与智能体会话一起出现在侧栏中，用终端图标标识。点击其中一个即可切换到它。

要在不切换侧栏的情况下聚焦它，使用 <kbd class="keybinding">cmd-alt-;&#124;ctrl-alt-;</kbd>。要搜索你的会话，在侧栏获得焦点时按 <kbd class="keybinding">cmd-f&#124;ctrl-f</kbd>。

要更改侧栏的位置，打开设置编辑器并搜索 "Threads Sidebar Position"，它会写入 `agent.threads_sidebar.position`。要更改其默认宽度，搜索 "Threads Sidebar Default Width"。取值与配置示例见 [`agent.threads_sidebar.default_width`](../reference/all-settings.md#agent-threads-sidebar-default-width)。

拖动分隔线可调整侧栏大小。更改默认宽度即使对已手动调整过大小的侧栏也会生效。双击分隔线可回到所配置的宽度。

"Threads Sidebar Auto Open" 设置控制着在现有窗口中打开文件夹时是否打开侧栏。其 JSON 键为 `agent.threads_sidebar.auto_open`。

### 切换会话 {#switching-threads}

点击侧栏中的任意会话即可切换到它。智能体面板会更新为显示该会话的对话。

要在不打开侧栏的情况下快速切换，请使用会话切换器：按 <kbd class="keybinding">ctrl-tab&#124;ctrl-tab</kbd> 在最近的会话中向前循环，或在按该快捷键时按住 `Shift` 向后循环。切换器打开时，`Ctrl+Down` 和 `Ctrl+Up` 也可以一次移动一个会话，按住方向键（无修饰键）同样可以。这在智能体面板和会话侧栏中都可以使用。

### 会话历史 {#threads-history}

要把会话从侧栏中移除，可以悬停在它上面并点击出现的归档图标来归档它。你也可以选中一个会话并按 <kbd class="keybinding">shift-backspace&#124;shift-backspace</kbd>。正在运行的会话在结束之前无法移入历史。

会话历史视图保存你的所有会话，包括你已归档的会话。用 <kbd class="keybinding">cmd-g&#124;ctrl-g</kbd> 切换它，或点击侧栏底部栏中侧栏切换按钮旁的时钟图标。

要恢复会话，打开会话历史并点击你想恢复的会话。Zed 会把它移回会话列表并在智能体面板中打开它。如果该会话之前运行在一个已被移除的 Git 工作树中，Zed 会自动恢复该工作树。

要永久删除会话，打开会话历史，悬停在该会话上并点击垃圾桶图标。这会删除该会话的对话历史并清理所有关联的工作树数据。已删除的会话无法恢复。

你可以在历史中搜索会话；搜索会对会话标题进行模糊匹配。

### 导入外部智能体会话 {#importing-threads}

如果你安装了外部智能体，Zed 会检测你是否有已有的会话，并邀请你把它们导入 Zed。打开会话历史后，你会在会话历史工具栏中找到一个导入图标按钮，随时可以导入会话。点击它会打开一个模态框，你可以在其中选择要导入其会话的智能体。

> **注意：** 会话导入取决于智能体的支持情况。某些智能体（例如 Cursor 和 Gemini CLI）目前不受支持。

## 运行多个会话 {#running-multiple-threads}

每个会话独立运行，因此你可以发送一个提示词，打开第二个会话并给它另一个任务，同时第一个会话继续工作。要把新会话限定到某个项目，请把鼠标悬停在该项目在会话侧栏中的标题上并点击 `+` 按钮，或使用键盘的 <code class="hljs">agents sidebar: new thread in group</code>。其他入口见[创建新会话](./agent-panel.md#new-thread)。

每个会话可以使用不同的智能体，因此你可以在一个会话中运行 Zed 的内置智能体，在另一个会话中运行[外部智能体](./external-agents.md)，例如 Claude Code 或 Codex。

### 会话类型 {#thread-types}

会话侧栏可以容纳不同的会话类型：

| 会话类型                                      | 配置                                                                                   |
| --------------------------------------------- | -------------------------------------------------------------------------------------- |
| [Zed 智能体会话](./zed-agent.md)              | 使用 Zed 智能体的设置、配置档、工具、[技能](./skills.md)、指令和 MCP                  |
| [外部智能体会话](./external-agents.md)        | 使用 ACP 集成和该智能体原生的配置                                                      |
| [终端会话](./terminal-threads.md)             | 在由终端支撑的会话中运行 CLI/TUI；由 CLI 掌管认证和配置                                |

## 多个项目 {#multiple-projects}

会话侧栏可以同时容纳多个项目。每个项目都有自己的分组、会话和对话历史。这与 Zed 处理项目的一般方式一致——关于项目如何打开以及如何管理，见[窗口与项目](../windows-and-projects.md)。

要向侧栏添加另一个项目，点击侧栏底部栏中的 **Add Project** 按钮（打开文件夹图标）。弹出的浮层会列出你最近的项目，并在底部提供 **Add Local Folders** 和 **Add Remote Folder** 按钮。

### 多根文件夹项目 {#multi-root-folder-projects}

单个项目可以包含多个文件夹（多根文件夹项目）。这样智能体就可以在单个会话中跨所有这些文件夹读写。设置方式有多种：

- **从侧栏：** 点击 **Add Project** 按钮，选择 **Add Local Folders**，在文件选择器中选中多个文件夹。它们会作为一个多根项目一起打开。
- **从标题栏：** 点击项目选择器（最左侧的项目名）。对于最近项目列表中的任意本地条目，悬停它并点击带加号的文件夹图标（**Add Folder to this Project**），把该项目的文件夹合并到当前项目中。
- **从项目面板：** 右键点击根文件夹或项目面板中的任意空白处，选择 **Add Folders to Project** 向当前项目添加更多文件夹。

## 工作树隔离 {#worktree-isolation}

如果两个会话可能会编辑相同的文件，请在新的 [Git 工作树](../git.md#git-worktrees)中启动其中一个，给它一个隔离的检出。

工作树从标题栏管理。点击工作树选择器（位于项目选择器右侧）可在现有工作树之间切换或创建新的工作树。新工作树以分离 HEAD 状态创建，因此你不会意外在两个工作树之间共享分支。

进入新工作树后，使用工作树选择器旁的分支选择器创建新分支或检出现有分支。如果你选择的分支已在另一个工作树中检出，当前工作树会保持分离 HEAD 状态，直到你选择其他分支。

要在每次创建新工作树时自动化设置步骤，请使用[任务钩子](../tasks.md#hooks)。`create_worktree` 钩子会在 Zed 创建关联工作树之后自动运行，其中 `ZED_WORKTREE_ROOT` 指向新工作树，`ZED_MAIN_GIT_WORKTREE` 指向原始仓库。

智能体完成后，审阅差异并通过你平常的 Git 工作流合并更改。如果该会话运行在关联工作树中且没有其他活动会话使用它，把该会话移入会话历史会保存该工作树的 Git 状态并将其从磁盘移除。从历史恢复会话会恢复该工作树。

## 另见 {#see-also}

- [智能体面板](./agent-panel.md)：管理单个会话并配置智能体
- [外部智能体](./external-agents.md)：使用基于 ACP 集成的外部智能体
- [终端会话](./terminal-threads.md)：直接在 Zed 中运行智能体 CLI 和 TUI
- [工具](./tools.md)：每个会话中可用的内置工具
