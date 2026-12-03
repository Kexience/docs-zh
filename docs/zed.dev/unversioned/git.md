---
source_url: https://zed.dev/docs/git
source_hash: sha256:c5a75f1f8b0512abc74e715b5dd19481dbb83454ab1446f0dd58d4bfa3a73679
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Git

Zed 内置 Git 支持，让你无需离开编辑器即可管理版本控制。Git 面板会显示工作树状态、暂存区和分支信息。你在命令行中做出的改动会立即反映到 Zed 中。

对于 Zed 原生不支持的操作，你可以使用集成的终端。

## 仓库激活

当项目以某个 git 仓库为根，或以该仓库的某个子目录为根时，其中的所有仓库都会立即激活。

当项目不以仓库为根时（例如主目录、存放多个项目的文件夹），项目根目录中直接包含的仓库也会立即激活，更深层的仓库则在打开其中的文件时激活，本地项目和远程项目都是如此。

未激活的仓库会被完整索引并可搜索；只有 git 功能（状态、差异、分支）会等待激活。

这一行为与 [`file_scan_depth`](reference/all-settings.md#file-scan-depth) 设置相关，但与它的具体取值无关：任何非零的 `file_scan_depth` 都会推迟那些不在项目根文件夹直接包含范围内的仓库的激活，而位于该深度限制处或更深的仓库，在其目录按需建立索引之前甚至不会被发现。
在多文件夹项目中，深度和激活状态分别以每个根文件夹为基准计算。

把 `file_scan_depth` 设为 `0` 会关闭延迟激活：每个被发现到的仓库都会立即激活。

## Git 面板

Git 面板显示你的工作树状态和 Git 的暂存区。

你可以使用 <code class="hljs">git panel: toggle focus</code> 打开 Git 面板，也可以点击状态栏中的 Git 图标打开。

在面板中，你可以一眼看清项目的状态：哪个仓库和分支处于活动状态、哪些文件发生了更改，以及每个文件当前的暂存状态。

Zed 会监视你的仓库，因此你在命令行中做出的改动会立即反映出来。

### 配置

打开设置编辑器（macOS 上为 `Cmd+,`，Linux/Windows 上为 `Ctrl+,`）来自定义 Git 行为。相关设置分布在两个页面：

- **Panels > Git Panel**：面板位置、树状视图与平铺视图、状态显示样式
- **Version Control**：装订线指示器、行内 blame、代码块样式

#### 移动 Git 面板

默认情况下 Git 面板停靠在左侧。进入 **Panels > Git Panel** 并更改 **Git Panel Dock**，即可把它移到右侧或底部。

#### 切换到树状视图

默认情况下，Git 面板以平铺列表显示已更改的文件。若要改为按文件夹层级组织文件，请在面板的右键菜单中切换 **Tree View**，或在 **Panels > Git Panel** 中启用它。

#### 行内 Blame

Zed 会在当前行显示 Git blame 信息。要关闭该功能或为其添加延迟，请进入 **Version Control > Inline Git Blame**。

#### 隐藏装订线指示器

装订线中表示新增、修改和删除行的彩色竖条可以隐藏。进入 **Version Control > Git Gutter**，把 **Visibility** 设为 "Hide"。

#### 提交消息行宽

Zed 按 72 个字符换行提交消息（这是 Git 的约定）。要更改这一点，请在设置中搜索 "Git Commit" 并调整 **Preferred Line Length**。

## 项目差异

通过打开项目差异（<kbd class="keybinding">ctrl-g d&#124;ctrl-g d</kbd>），你可以查看 Git 在 Zed 中捕获的所有改动，该视图可通过命令面板中的 <code class="hljs">git: diff</code> 操作或 Git 面板打开。

项目差异中显示的所有改动与任何其他多重缓冲区的行为完全一致：它们都是可编辑的文件摘录。

你可以点击标签栏上的按钮或使用对应的快捷键，逐个暂存或取消暂存每个差异块，也可以对整个文件执行相同操作。

### 单词级差异高亮

默认情况下，Zed 会高亮修改行中发生变化的单词，以便更容易看出具体改动。要全局关闭这一功能，请打开设置编辑器，进入 **Languages & Tools > Miscellaneous**，然后关闭 **Word Diff Enabled**。

若要仅对特定语言关闭单词级差异，请把以下内容添加到你的 settings.json：

```json
{
  "languages": {
    "Markdown": {
      "word_diff_enabled": false
    }
  }
}
```

### 差异视图样式

Zed 以两种模式显示差异：**split**（并排比较）或 **unified**（行内改动）。分栏视图是默认值。

#### 更改差异视图

打开设置编辑器（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）并搜索 "diff view style"。选择 **Split** 或 **Unified**。

要更改默认值，请把以下内容添加到你的 `settings.json`：

```json
{
  "diff_view_style": "unified"
}
```

关于设置编辑器的更多内容，请参见[配置 Zed](https://zed.dev/docs/configuring-zed)。

#### 分栏与统一

- **Split**：并排显示原始版本和修改后的版本。适合比较文件结构或审查较大的改动。
- **Unified**：在单个视图中行内显示包含新增和删除的改动。适合专注于具体的行改动。

你可以随时在两种模式之间切换。你的偏好会应用于[项目差异](#project-diff)、[文件历史](#file-history)和[贮藏差异视图](#stash-diff-view)。这些差异视图以[多重缓冲区](./multibuffers.md)的形式工作，允许你同时编辑多个摘录。

## 文件历史

文件历史显示单个文件的提交历史。每条记录都会显示该提交的作者、时间戳和消息。选择某个提交会打开一个差异视图，其中只显示该提交对该文件所做的改动。

要查看文件历史：

- 在项目面板中右键单击某个文件并选择 "View File History"
- 在 Git 面板中右键单击某个文件并选择 "View File History"
- 右键单击某个编辑器标签页并选择 "View File History"
- 使用命令面板并搜索 "file history"

## 标签

要在 `HEAD` 处创建轻量标签，请从命令面板中使用 <code class="hljs">git: create tag at head</code>。标签在本地创建，不会被自动推送。

## 获取、推送与拉取

通过 Git 面板上提供的按钮，或通过命令面板查找相应操作，在 Zed 中从你的 Git 仓库执行获取、推送或拉取：<code class="hljs">git: fetch</code>、<code class="hljs">git: push</code> 和 <code class="hljs">git: pull</code>。

### 推送配置

Zed 遵循 Git 的推送配置。推送时，Zed 会按以下顺序检查：

1. 为当前分支配置的 `pushRemote`
2. 你的 Git 配置中的 `remote.pushDefault`
3. 该分支的跟踪远程仓库

这与 Git 的标准行为一致，因此如果你在 `.gitconfig` 中或通过 `git config` 配置了 `pushRemote` 或 `pushDefault`，Zed 就会使用这些设置。

## 远程仓库

当你的仓库有多个远程仓库时，Zed 会在 Git 面板中显示远程仓库选择器。点击推送/拉取旁的远程仓库按钮，即可选择该操作要使用的远程仓库。

## 暂存工作流

Zed 有两种主要的暂存工作流，分别使用项目差异或直接使用面板。

### 使用项目差异

在项目差异视图中，你可以聚焦每个差异块，并通过点击标签栏按钮或使用快捷键 <code class="hljs">git: stage and next</code>（<kbd class="keybinding">cmd-y&#124;alt-y</kbd>）逐个暂存它们。

类似地，用 <code class="hljs">git: stage all</code>（<kbd class="keybinding">cmd-ctrl-y&#124;ctrl-space</kbd>）快捷键同时暂存所有差异块，然后立即用 <code class="hljs">git: commit</code>（<kbd class="keybinding">cmd-enter&#124;ctrl-enter</kbd>）提交。

### 使用 Git 面板

在面板中，你只需输入提交消息并点击提交按钮，或使用 <code class="hljs">git: commit</code>。这会自动暂存所有已跟踪文件（在条目复选框中显示为 `[·]`）并提交它们。

<!-- 展示一组默认已暂存的改动 -->

可以使用每个条目各自的复选框来暂存条目。所有改动可以通过面板顶部的按钮或 <code class="hljs">git: stage all</code> 暂存。

条目会被分组到各个分区（默认是 **Tracked** 和 **Untracked**），每个分区都可以单独暂存而不影响其他分区。点击分区标题上的复选框，或使用 <code class="hljs">git: stage section</code> / <code class="hljs">git: unstage section</code>，它们会作用于包含选中条目的分区。这些操作也可以通过右键单击条目获得。两者默认都没有绑定快捷键；如果你经常使用，请在键位映射的 `GitPanel` 上下文中绑定它们。

要在编辑器中打开更改过的文件而不使用差异视图，请右键单击 Git 面板中的文件并选择 **View File**。若要改为在差异视图中审查改动，请使用 **Open Diff**（<kbd class="keybinding">cmd-enter&#124;ctrl-enter</kbd>）或 **Open Diff (File)**。

<!-- 添加媒体 -->

## 提交

Zed 提供两个提交文本区：

1. 第一个就在 Git 面板底部。按下 <kbd class="keybinding">cmd-enter&#124;ctrl-enter</kbd> 会立即提交你所有已暂存的改动。
2. 第二个可以通过 <code class="hljs">git: expand commit editor</code> 操作获得，或在 Git 面板的提交文本区中聚焦时按下 <kbd class="keybinding">shift-escape&#124;shift-escape</kbd> 获得。

### 撤销提交

在 Zed 中提交后，Git 面板中提交文本区下方会立即出现一个条栏，显示最近提交的内容。
在其中你可以使用 "Uncommit" 按钮，它会执行 `git reset HEADˆ--soft` 命令。

### 配置提交行宽

默认情况下，Zed 把提交行宽设为 `72`，但可以在你本地的 `settings.json` 文件中配置。

关于设置 `preferred-line-length` 的更多信息，请参见[配置](#configuration)一节。

## 分支管理

### 创建与切换分支

使用 <code class="hljs">git: branch</code> 创建新分支，或使用 <code class="hljs">git: switch</code> 或 <code class="hljs">git: checkout branch</code> 切换到已有分支。

当你在 [Git 工作树](#git-worktrees)中工作时，请在切换到该工作树后使用分支选择器，在其中创建或检出你想使用的分支。

### 删除分支

要删除分支，请用 <code class="hljs">git: switch</code> 打开分支切换器，找到要删除的分支，然后使用删除选项。Zed 会在删除前进行确认，以防意外丢失数据。

> **注意：** 你无法删除当前已检出的分支。请先切换到其他分支。

## Git 工作树

Git 工作树让你可以同时在磁盘上保留同一仓库的多个检出。
当你需要在不止一个分支或任务上工作，而又不想贮藏、重新构建或干扰主检出中的文件时，这很有用。

从标题栏中项目选择器旁的位置打开工作树选择器，或运行 <code class="hljs">git: worktree</code>。
按工作树名称或检出的分支名称搜索，即可找到已有的工作树。
在选择器中，你可以：

- 基于当前分支或默认分支创建新的链式工作树
- 输入名称以创建具名工作树，或让 Zed 自动为你挑选一个
- 把当前工作区切换到已有的工作树
- 在新窗口中打开已有的工作树
- 删除当前未在项目中打开的链式工作树

### 工作树管理

新的工作树会以分离 HEAD 状态创建。
切换到新工作树后，请使用工作树选择器旁的分支选择器创建新分支，或检出已有的、未被使用的分支。
这样可以避免 Zed 意外地在多个工作树中检出同一个分支。

新工作树使用的目录由 `git.worktree_directory` 设置决定。
默认情况下，Zed 会在仓库工作目录相对的 `../worktrees` 下创建工作树。

示例请参见[所有设置](reference/all-settings.md#git-worktree-directory)。

### 初始化设置

要在 Zed 创建链式工作树后运行设置步骤，请使用 [`create_worktree` 任务钩子](./tasks.md#hooks)。
关于智能体专用的工作流，请参见[工作树隔离](ai/parallel-agents.md#worktree-isolation)。

### 多根工作区

如果你的项目包含多个 Git 仓库（即多根文件夹），当你从选择器创建新工作树时，Zed 会为每个仓库创建一个链式工作树。
同一项目中非 Git 的文件夹会原样包含在新的工作区中。

## 合并冲突

当你在合并、变基或拉取之后遇到合并冲突时，Zed 会在文件中高亮冲突区域，并在每个冲突上方显示解决按钮。

### 查看冲突

有冲突的文件会在 Git 面板中以警告图标显示。你也可以在项目差异视图中看到冲突，其中每个冲突区域都会被高亮：

- 来自你当前分支的改动以绿色高亮
- 来自传入分支的改动以蓝色高亮

### 解决冲突

每个冲突都会显示三个按钮：

- **Use [branch-name]**：保留某个分支的改动（显示实际分支名，例如 "main"）
- **Use [other-branch]**：保留另一个分支的改动（例如 "feature-branch"）
- **Use Both**：保留两边的改动，你的分支的改动在前

点击某个按钮即可解决该冲突。冲突标记会被移除并替换为你选择的内容。解决文件中所有冲突后，暂存该文件并提交即可完成合并。

> **提示：** 对于需要手动编辑的复杂冲突，你可以直接编辑文件。删除冲突标记（`<<<<<<<`、`=======`、`>>>>>>>`），保留你想要的内容。

## 贮藏

Git 贮藏允许你临时保存未提交的改动，并把工作目录恢复到干净状态。当你需要在不提交未完成工作的情况下快速切换分支或拉取更新时，这尤其有用。

### 创建贮藏

要贮藏当前所有改动，请使用 <code class="hljs">git: stash all</code> 操作。这会把已暂存和未暂存的改动（包括未跟踪文件）保存到一个新的贮藏条目，并清理你的工作目录。

要只贮藏已跟踪的改动而把未跟踪文件留在原处，请使用 <code class="hljs">git: stash tracked</code> 操作。要只贮藏已暂存的改动而把未暂存的改动留在原处，请使用 <code class="hljs">git: stash staged</code> 操作；这需要 git 2.35 或更新版本。

Git 面板的溢出菜单会根据当前的 **Group By** 模式提供这些选项中的相应项：按 Tracked & Untracked 分组时提供 **Stash Tracked**，按 Staged & Unstaged 分组时提供 **Stash Staged**。**Stash All** 始终可用。

这些操作都会先提示输入一个可选的贮藏名称。在提示中直接确认（留空）会让 git 生成它惯用的 `WIP on ...` 描述。

### 管理贮藏

Zed 提供了一个贮藏选择器，可通过 <code class="hljs">git: view stash</code> 或 Git 面板的溢出菜单访问。在贮藏选择器中，你可以：

- **查看贮藏列表**：浏览所有已保存的贮藏及其描述和时间戳
- **打开差异**：准确查看每个贮藏中保存了哪些改动
- **应用贮藏**：把贮藏的改动应用到工作目录，同时保留该贮藏条目
- **弹出贮藏**：应用贮藏的改动并从列表中移除该贮藏条目
- **丢弃贮藏**：删除不需要的贮藏条目而不应用它们

### 快速贮藏操作

为了更快的工作流，Zed 提供了直接操作最近贮藏的操作：

- **应用最新贮藏**：使用 <code class="hljs">git: stash apply</code> 应用最近的贮藏而不移除它
- **弹出最新贮藏**：使用 <code class="hljs">git: stash pop</code> 应用并移除最近的贮藏

### 贮藏差异视图

要查看某个贮藏的内容，请在贮藏选择器中选中它并按 <kbd class="keybinding">ctrl-shift-v&#124;ctrl-shift-v</kbd>。在差异视图中，你可以使用以下快捷键：

| 操作                               | 快捷键                   |
| ------------------------------------ | ---------------------------- |
| 应用贮藏                          | <kbd class="keybinding">ctrl-space&#124;ctrl-space</kbd> |
| 弹出贮藏（应用并移除）         | <kbd class="keybinding">ctrl-shift-space&#124;ctrl-shift-space</kbd>   |
| 丢弃贮藏（移除但不应用） | <kbd class="keybinding">ctrl-shift-backspace&#124;ctrl-shift-backspace</kbd>  |

## Git 中的 AI 支持

Zed 目前支持由 LLM 驱动的提交消息生成。
你可以让 AI 生成提交消息：在 Git 面板中聚焦消息编辑器，然后点击左下角的铅笔图标，或使用 <code class="hljs">git: generate commit message</code>，或使用 <kbd class="keybinding">alt-tab&#124;alt-l</kbd> 快捷键。

> 注意，你需要通过自己的 API 密钥或通过 Zed 托管的 AI 模型配置好 LLM 提供方。
> 访问 [AI 快速上手](ai/quick-start.md) 了解如何配置 AI。

你可以通过向智能体设置添加 `commit_message_model` 字段，为此任务指定你偏好的模型。
更多信息请参见[功能专用模型](ai/agent-settings.md#feature-specific-models)。

```json 
{
  "agent": {
    "commit_message_model": {
      "provider": "anthropic",
      "model": "claude-4-5-haiku"
    }
  }
}
```

要为模型添加自定义提交指令，请使用全局 `AGENTS.md` 文件，在 macOS 和 Linux 上位于 `~/.config/zed/AGENTS.md`，在 Windows 上位于 `%APPDATA%\Zed\AGENTS.md`。

要添加仅适用于提交消息生成的自定义指令，请使用智能体设置中的 `commit_message_instructions` 字段：

```json 
{
  "agent": {
    "commit_message_instructions": "Use the Conventional Commits format: <type>(<scope>): <description>."
  }
}
```

这些指令会连同任何指令文件（例如 `.rules` 或 `AGENTS.md`）一起发送给模型。要添加同时适用于提交消息和更广泛意义上的智能体的指令，请使用全局 `AGENTS.md` 文件，在 macOS 和 Linux 上位于 `~/.config/zed/AGENTS.md`，在 Windows 上位于 `%APPDATA%\Zed\AGENTS.md`。

> 在 Zed v1.4.0 之前，这一功能通过 Rules Library 实现，该功能已被移除。
> 更多信息请参见[从 Rules 迁移](ai/instructions.md#migrating-from-rules)。

## Git 集成

Zed 与流行的 Git 托管服务集成，确保 Git 提交哈希以及对 Issue、Pull Request 和 Merge Request 的引用都变成可点击的链接。

Zed 目前支持链接到以下服务的托管版本：
[GitHub](https://github.com)、
[GitLab](https://gitlab.com)、
[Bitbucket](https://bitbucket.org)、
[SourceHut](https://sr.ht)、
[Tangled](https://tangled.org) 和
[Codeberg](https://codeberg.org)。

### 自托管实例

Zed 会通过检查 Git 远程 URL 中的关键词来自动识别 Git 托管提供方。例如，如果你的自托管 URL 包含 `gitlab`、`gitea` 或其他可识别提供方的名称，Zed 就会自动注册该托管提供方，无需任何配置。

不过，如果你的自托管 Git 实例 URL 不包含可识别的关键词，你可以通过添加 `git_hosting_providers` 设置，手动配置 Zed 为你的实例创建可点击链接，使提交哈希和永久链接解析到你的域名：

```json 
{
  "git_hosting_providers": [
    {
      "provider": "gitlab",
      "name": "Corp GitLab",
      "base_url": "https://git.example.corp"
    }
  ]
}
```

`provider` 字段指定你使用的托管服务类型。受支持的 `provider` 值为 `github`、`gitlab`、`bitbucket`、`gitea`、`forgejo`、`sourcehut`、`tangled` 和 `gitiles`。`name` 是可选的，用作你实例的显示名称；`base_url` 是你自托管服务器的根 URL。对于 `gitiles` 提供方，请把 `base_url` 设为 Gitiles 的浏览根地址（例如 `https://android.googlesource.com` 或 `https://git.example.com/plugins/gitiles`）。

如果你使用多个自托管实例，可以配置多个自定义提供方。

### 永久链接

Zed 可以打开或复制指向你的 Git 托管服务上某个文件或代码选区的永久链接。
当你需要在特定提交中分享文件里的某一行或某个行范围时，这些链接很有用。

对于编辑器中的当前选区，请从[命令面板](./command-palette.md)使用 <code class="hljs">editor: copy permalink to line</code> 或
<code class="hljs">editor: open permalink to line</code>
（搜索 `permalink`），也可以通过[自定义快捷键](./key-bindings.md#keymap-editor)，
或右键单击并选择 **Copy Permalink to Line**。

在文件标签页或项目面板中，你还可以对整份文件（不带行选择）**Open File Permalink** 或 **Copy File Permalink**。

## 差异块键盘快捷键

查看有改动的文件时，Zed 会显示可展开或折叠的差异块，便于详细审查：

- **展开所有差异块**：<code class="hljs">editor: expand all diff hunks</code>（<kbd class="keybinding">cmd-"&#124;ctrl-"</kbd>）
- **折叠所有差异块**：按 `Escape`（绑定到 <code class="hljs">editor: cancel</code>）
- **切换选中的差异块**：<code class="hljs">editor: toggle selected diff hunks</code>（<kbd class="keybinding">cmd-'&#124;ctrl-'</kbd>）
- **在差异块之间导航**：<code class="hljs">editor: go to hunk</code> 和 <code class="hljs">editor: go to previous hunk</code>

> **提示：** `Escape` 键是折叠所有已展开差异块并回到改动总览的最快方式。

## 操作参考

| 操作                                    | 快捷键                            |
| ----------------------------------------- | ------------------------------------- |
| <code class="hljs">git: add</code>                        | <div>无默认绑定</div>                        |
| <code class="hljs">git: stage all</code>                   | <kbd class="keybinding">cmd-ctrl-y&#124;ctrl-space</kbd>                   |
| <code class="hljs">git: unstage all</code>                 | <kbd class="keybinding">cmd-ctrl-shift-y&#124;ctrl-shift-space</kbd>                 |
| <code class="hljs">git: stage section</code>               | <div>无默认绑定</div>               |
| <code class="hljs">git: unstage section</code>             | <div>无默认绑定</div>             |
| <code class="hljs">git: toggle staged</code>               | <kbd class="keybinding">space&#124;space</kbd>               |
| <code class="hljs">git: stage and next</code>               | <kbd class="keybinding">cmd-y&#124;alt-y</kbd>               |
| <code class="hljs">git: unstage and next</code>             | <kbd class="keybinding">cmd-shift-y&#124;alt-shift-y</kbd>             |
| <code class="hljs">git: commit</code>                     | <kbd class="keybinding">cmd-enter&#124;ctrl-enter</kbd>                     |
| <code class="hljs">git: expand commit editor</code>         | <kbd class="keybinding">shift-escape&#124;shift-escape</kbd>         |
| <code class="hljs">git: push</code>                       | <kbd class="keybinding">ctrl-g up&#124;ctrl-g up</kbd>                       |
| <code class="hljs">git: force push</code>                  | <kbd class="keybinding">ctrl-g shift-up&#124;ctrl-g shift-up</kbd>                  |
| <code class="hljs">git: pull</code>                       | <kbd class="keybinding">ctrl-g down&#124;ctrl-g down</kbd>                       |
| <code class="hljs">git: pull rebase</code>                 | <kbd class="keybinding">ctrl-g shift-down&#124;ctrl-g shift-down</kbd>                 |
| <code class="hljs">git: fetch</code>                      | <kbd class="keybinding">ctrl-g ctrl-g&#124;ctrl-g ctrl-g</kbd>                      |
| <code class="hljs">git: diff</code>                       | <kbd class="keybinding">ctrl-g d&#124;ctrl-g d</kbd>                       |
| <code class="hljs">git: restore</code>                    | <kbd class="keybinding">cmd-alt-z&#124;ctrl-k ctrl-r</kbd>                    |
| <code class="hljs">git: restore file</code>                | <kbd class="keybinding">cmd-delete&#124;ctrl-delete</kbd>                |
| <code class="hljs">git: branch</code>                     | <div>无默认绑定</div>                     |
| <code class="hljs">git: switch</code>                     | <div>无默认绑定</div>                     |
| <code class="hljs">git: checkout branch</code>             | <div>无默认绑定</div>             |
| <code class="hljs">git: worktree</code>                   | <kbd class="keybinding">cmd-ctrl-w&#124;alt-ctrl-shift-w</kbd>                   |
| <code class="hljs">git: blame</code>                      | <kbd class="keybinding">cmd-alt-g b&#124;alt-g b</kbd>                      |
| <code class="hljs">git: stash all</code>                   | <div>无默认绑定</div>                   |
| <code class="hljs">git: stash tracked</code>               | <div>无默认绑定</div>               |
| <code class="hljs">git: stash staged</code>                | <div>无默认绑定</div>                |
| <code class="hljs">git: stash pop</code>                   | <div>无默认绑定</div>                   |
| <code class="hljs">git: stash apply</code>                 | <div>无默认绑定</div>                 |
| <code class="hljs">git: view stash</code>                  | <div>无默认绑定</div>                  |
| <code class="hljs">editor: toggle git blame inline</code>    | <div>无默认绑定</div>    |
| <code class="hljs">editor: expand all diff hunks</code>      | <kbd class="keybinding">cmd-"&#124;ctrl-"</kbd>      |
| <code class="hljs">editor: toggle selected diff hunks</code> | <kbd class="keybinding">cmd-'&#124;ctrl-'</kbd> |

> 并非所有操作都有默认快捷键，但你可以通过[自定义键位映射](./key-bindings.md#user-keymaps)来绑定它们。

## Git CLI 配置

如果你希望在从命令行提交时也使用 Zed 作为 [git 提交消息编辑器](https://git-scm.com/book/en/v2/Customizing-Git-Git-Configuration#_core_editor)，可以使用 `zed --wait`：

```sh
git config --global core.editor "zed --wait"
```

或者把以下内容添加到你的 shell 环境中（在 `~/.zshrc`、`~/.bashrc` 等文件中）：

```sh
export GIT_EDITOR="zed --wait"
```
