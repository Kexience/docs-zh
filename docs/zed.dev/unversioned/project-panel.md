---
source_url: https://zed.dev/docs/project-panel
source_hash: sha256:5629c47dd0d397255ed74caa1eb01f19a8d2e1b8a54565a6f3f1a65617d01539
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 项目面板

项目面板以树形视图显示工作区的文件和目录。
用 <code class="hljs">project panel: toggle focus</code>（<kbd class="keybinding">cmd-shift-e&#124;ctrl-shift-e</kbd>）切换它，或点击
状态栏中的 **Project Panel** 按钮。

![项目面板](https://images.zed.dev/docs/project-panel/panel.png)

## 导航

使用方向键在条目间移动。<kbd class="keybinding">right&#124;right</kbd> 展开目录，<kbd class="keybinding">left&#124;left</kbd> 折叠它。<kbd class="keybinding">cmd-left&#124;ctrl-left</kbd> 一次折叠所有目录。<kbd class="keybinding">cmd-right&#124;ctrl-right</kbd> 一次展开所有目录。按 <kbd class="keybinding">space&#124;space</kbd> 或点击可预览选中的文件，而不给它
永久标签页。编辑该文件或双击它会将其提升为永久标签页。
中键点击文件会跳过预览，直接在永久且已聚焦的标签页中打开。

将 [`preview_tabs.enable_preview_from_project_panel`](reference/all-settings.md#enable-preview-from-project-panel)
设为 `false`，即可通过单击或 <code class="hljs">project panel: open</code>
（<kbd class="keybinding">space&#124;space</kbd>）打开永久标签页。

### 自动显示

默认情况下，切换到编辑器中的某个文件时，它会在项目面板中自动高亮
并滚动到可见区域。此
[自动显示行为](reference/all-settings.md#auto-reveal-entries)可以通过
`project_panel.auto_reveal_entries` 设置禁用。

### 粘性滚动

当启用 `project_panel.sticky_scroll`（默认启用）时，祖先目录会在你滚动时
固定到面板顶部，让你始终知道自己处于哪个目录。

![项目面板：启用粘性滚动](https://images.zed.dev/docs/project-panel/sticky-scroll-true.png)

![项目面板：禁用粘性滚动](https://images.zed.dev/docs/project-panel/sticky-scroll-false.png)

### 目录折叠

当启用 `project_panel.auto_fold_dirs`（默认启用）时，只包含
单个子目录的目录链会被折叠为一行（例如
`src/utils/helpers` 而不是三个独立层级）。右键点击已折叠的
目录并选择 **Unfold Directory** 展开该链，或选择 **Fold
Directory** 再次折叠它。

![项目面板：启用自动折叠目录](https://images.zed.dev/docs/project-panel/auto-fold-dirs-true.png)

![项目面板：禁用自动折叠目录](https://images.zed.dev/docs/project-panel/auto-fold-dirs-false.png)

## 选择多个条目

按住 `shift` 的同时按上下方向键可标记更多条目。
大多数文件操作，如剪切、复制、移到废纸篓、删除和拖拽，都会作用于
全部已标记的条目。

当恰好标记了两个文件时，<code class="hljs">project panel: compare marked files</code>
（<kbd class="keybinding">alt-d&#124;alt-d</kbd>）会打开一个差异视图进行比较。

![项目面板：比较已标记的文件](https://images.zed.dev/docs/project-panel/compare-marked-files.png)

## 文件操作

右键点击条目可查看可用操作的完整列表，或使用
下面的快捷键。

### 创建文件与目录

- <code class="hljs">project panel: new file</code>（<kbd class="keybinding">cmd-n&#124;ctrl-n</kbd>）在所选目录中
  创建新文件。
- <code class="hljs">project panel: new directory</code>（<kbd class="keybinding">alt-cmd-n&#124;alt-ctrl-n</kbd>）
  创建新目录。

会出现一个行内编辑器，供你输入名称。按 `enter`
确认，或按 `escape` 取消。

### 重命名

按 <kbd class="keybinding">f2&#124;f2</kbd> 重命名所选条目。文件名的
主干部分会被预选中，这样你可以输入新名称而不会意外改动
扩展名。按 `enter` 确认，或按 `escape`
取消。

### 剪切、复制与粘贴

- <code class="hljs">project panel: cut</code>（<kbd class="keybinding">cmd-x&#124;ctrl-x</kbd>）标记要
  移动的条目。
- <code class="hljs">project panel: copy</code>（<kbd class="keybinding">cmd-c&#124;ctrl-c</kbd>）标记要
  复制的条目。
- <code class="hljs">project panel: paste</code>（<kbd class="keybinding">cmd-v&#124;ctrl-v</kbd>）将它们放入
  所选目录。

当粘贴会造成名称冲突时，Zed 会追加“copy”后缀（例如
`file copy.txt`、`file copy 2.txt`）。如果粘贴的是单个文件且生成了
后缀，重命名编辑器会自动打开，方便你调整名称。

### 创建副本

<code class="hljs">project panel: duplicate</code>（<kbd class="keybinding">cmd-d&#124;</kbd>）为
所选条目创建副本，且不改变剪贴板。

### 移到废纸篓与删除

- <code class="hljs">project panel: trash</code>（<kbd class="keybinding">cmd-backspace&#124;delete</kbd>）将条目移到
  系统废纸篓。
- <code class="hljs">project panel: delete</code>（<kbd class="keybinding">cmd-alt-backspace&#124;ctrl-delete</kbd>）永久
  删除条目。

两个操作都会显示列出受影响文件的确认提示。如果其中
有文件存在未保存的修改，提示会给出警告。

### 拖放

在面板内拖动条目可移动它们。拖放时按住 `alt` 可复制
而非移动。你也可以从操作系统的文件管理器把文件拖到项目面板中，
将其复制到项目里。拖放功能可以通过 `project_panel.drag_and_drop` 设置
禁用。

## Git 集成

当启用 `project_panel.git_status`（默认启用）时，文件和目录名会着色
以反映其 git 状态——已修改、已添加、已删除、未跟踪或冲突。
在根目录不是 git 仓库的项目中，仅对
[活动仓库](./git.md#repository-activation)显示状态。

将 `project_panel.git_status_indicator` 设为 `true`（默认禁用）会在每个名称
旁边添加一个字母标记：**M**（已修改）、**A**（已添加）、**D**（已删除）、**U**
（未跟踪）或 **!**（冲突）。

![项目面板：Git 集成](https://images.zed.dev/docs/project-panel/git-status.png)

使用 <code class="hljs">project panel: select next git entry</code> 和 <code class="hljs">project panel: select prev git entry</code> 在存在
未提交修改的已跟踪文件之间跳转。右键菜单还提供 **Restore File** 以
丢弃修改，以及 **View File History** 以浏览文件的提交日志。

## 诊断

`project_panel.show_diagnostics` 设置控制是否在文件和文件夹图标上
显示错误与警告指示器。将其设为 `"all"` 可同时看到错误和警告，
`"errors"` 只显示错误，`"off"` 则隐藏它们。诊断会
向上传播——如果目录深处的某个文件有错误，其祖先
文件夹也会显示指示器。

启用 `project_panel.diagnostic_badges`（默认禁用）可在每个条目旁显示错误与警告的
数字计数。使用 <code class="hljs">project panel: select next diagnostic</code> 和
<code class="hljs">project panel: select prev diagnostic</code> 在存在诊断的文件之间
导航。

编辑器与标签页的诊断设置另见[诊断与快速修复](./diagnostics.md)。

## 过滤与排序

### 隐藏文件

- `project_panel.hide_gitignore` 隐藏被 `.gitignore` 匹配的文件。用
  <code class="hljs">project panel: toggle hide git ignore</code> 切换。
- `project_panel.hide_hidden` 隐藏匹配 [`hidden_files`](reference/all-settings.md#hidden-files) 的条目（默认为点文件和点文件夹）。用 <code class="hljs">project panel: toggle hide hidden</code> 切换。

### 排序

`project_panel.sort_mode` 设置控制分组方式：

- `"directories_first"`（默认）— 每一层级中目录排在文件之前。
- `"files_first"` — 文件排在目录之前。
- `"mixed"` — 目录和文件一起排序。

`project_panel.sort_order` 设置控制名称比较方式：

- `"default"` — 不区分大小写的自然排序（`file2` 排在 `file10` 之前）。
- `"upper"` — 大写名称先分组，然后是小写。
- `"lower"` — 小写名称先分组，然后是大写。
- `"unicode"` — 原始 Unicode 码点顺序，不做大小写折叠。
- `"extension"` — 文件按扩展名分组（不区分大小写，只看最后一个
  后缀），无扩展名的文件（包括 `.gitignore` 这类点文件）排在
  前面。带有进一步后缀的点文件，例如 `.config.json`，会保留该
  扩展名。扩展名相同的文件按名称排序。

## 其他操作

- <code class="hljs">project panel: reveal in file manager</code>（<kbd class="keybinding">alt-cmd-r&#124;alt-ctrl-r</kbd>）在 Finder /
  File Explorer 中显示所选条目。
- <code class="hljs">project panel: new search in directory</code>（<kbd class="keybinding">cmd-alt-shift-f&#124;ctrl-alt-shift-f</kbd>）打开范围为
  所选目录的项目搜索。
- <code class="hljs">project panel: remove from project</code> 从项目中移除一个工作区根文件夹。

## 撤销与重做

项目面板会保留你通过它执行的文件操作历史，
让你可以撤销（<code class="hljs">project panel: undo</code> / <kbd class="keybinding">cmd-z&#124;ctrl-z</kbd>）和
重做（<code class="hljs">project panel: redo</code> / <kbd class="keybinding">cmd-shift-z&#124;ctrl-shift-z</kbd>）这些
操作，并支持本地和远程项目。

以下操作会被记录：

- <code class="hljs">project panel: new file</code>
- <code class="hljs">project panel: new directory</code>
- <code class="hljs">project panel: rename</code>
- <code class="hljs">project panel: trash</code>
- <code class="hljs">project panel: paste</code>
- <code class="hljs">project panel: duplicate</code>

除这些操作外，通过拖放在面板内移动条目，
以及从 Zed 外部把文件拖入面板，也会被记录。

撤销移动或重命名（例如 <code class="hljs">project panel: rename</code>、
<code class="hljs">project panel: cut</code> 后跟粘贴，或面板内的拖拽）
会把条目恢复到其原始名称或位置。

撤销创建文件或目录的操作（例如
<code class="hljs">project panel: new file</code>、<code class="hljs">project panel: new directory</code>、
<code class="hljs">project panel: duplicate</code>、<code class="hljs">project panel: copy</code> 后跟
粘贴，或从 Zed 外部拖入）会把新条目移到你的系统废纸篓，
而不是删除它。这样它可以被恢复，也让重做可以还原它，但
这也意味着你可能会注意到这些条目出现在废纸篓中。

当你把其中若干操作批量执行时，例如选中多个文件
并把它们移动到另一个文件夹，整个批次会作为
单一步骤被撤销或重做，且其中一个操作失败不会阻塞其余操作。

### 限制

- 在他人共享的项目中协作时，撤销和重做不可用。这同样适用于
  <code class="hljs">project panel: trash</code>，因此在共享项目中作为访客工作时，
  文件只能被永久删除，且文件操作无法撤销。
- 结果路径被 `file_scan_exclusions` 设置排除在项目之外的
  操作不会被记录。例如排除 `**/*.secret` 后，创建名为
  `token.secret` 的文件，或把现有文件重命名为 `token.secret`，在磁盘上会成功，
  但该操作无法从面板中撤销。
- 永久删除条目（<code class="hljs">project panel: delete</code>）不会被记录，
  也无法撤销。
- 撤销 <code class="hljs">project panel: trash</code> 会从系统废纸篓中恢复该条目。
  如果你清空了废纸篓，该条目便无法再恢复。
- 撤销和重做作用于文件系统的当前状态。如果某些内容在 Zed
  外部发生了变化，例如目标位置现在存在冲突文件，或者
  该条目被其他程序移动或删除，该操作可能不再
  可撤销，Zed 会相应显示通知。
- 在不支持系统废纸篓的远程主机上，使用 <code class="hljs">project panel: trash</code>
  会失败，任何依赖它的操作也会失败，例如撤销一次
  废纸篓操作，或撤销创建文件或目录的操作。撰写本文时，
  Zed 尚不能可靠地提前检测废纸篓支持情况，因此
  该操作始终可用，但可能报错。
- 撤销历史不会跨会话持久化，因此退出 Zed 会清空它。
