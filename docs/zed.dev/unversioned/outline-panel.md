---
source_url: https://zed.dev/docs/outline-panel
source_hash: sha256:ab925c45b5700a9731d87f1452beaf601d2029be8c77aa189308952d5fa6e50a
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 大纲面板

除了模态大纲（`cmd-shift-o`），Zed 还提供大纲面板。大纲面板可以通过 `cmd-shift-b`（或命令面板中的 <code class="hljs">outline panel: toggle focus</code>）部署，也可以点击状态栏中的 `Outline Panel` 按钮。

查看“单例”缓冲区（即标签页上的单个文件）时，大纲面板的工作方式与模态大纲类似——它显示当前缓冲区中符号的大纲。每个符号条目会显示其类型前缀（如 "struct"、"fn"、"mod"、"impl"）以及符号名，帮助你快速识别所看的符号类型。点击某个条目可跳转到文件中对应的部分。大纲视图还会自动滚动到文件内当前光标位置对应的部分。

![在单例缓冲区中使用大纲面板](https://zed.dev/img/outline-panel/singleton.png)

## 导航 {#navigation}

单击某一行可选中它并在编辑器中滚动，而不展开或折叠它，包括已折叠的文件与符号。
双击某一行可导航并聚焦编辑器，但文件夹行和摘要行除外，它们会把焦点保留在大纲面板中。

点击条目的展开/折叠箭头可折叠或展开它，而不会导航到它。
点击文件或文件夹图标的效果与点击其标签相同；它不会切换展开状态。

对于文件夹箭头，可将 `outline_panel.folder_indicator` 设为 `"chevron"` 或 `"both"`。
`"icon"` 设置会隐藏文件夹箭头，但你仍可使用 <code class="hljs">outline panel: expand selected entry</code> 和 <code class="hljs">outline panel: collapse selected entry</code>。

在多重缓冲区中，点击文件夹行会滚动到该文件夹该次出现处下方的第一个文件，并让该文件夹保持选中。
这也适用于已折叠的文件夹和压缩显示的文件夹路径。
当多重缓冲区中隐藏了符号时，文件行没有展开/折叠箭头，因为它们在面板中没有子项。
文件夹箭头仍然可用，点击任何行仍会导航，且不改变其折叠状态。

## 与多重缓冲区一起使用

文件行按照文件在多重缓冲区中的顺序排列。
如果某个文件夹中的文件出现在多重缓冲区的不同部分，大纲面板会重复该文件夹的路径组，以保持它们的顺序。

当多重缓冲区包含已删除的项目文件时，它们仍按原始路径分组，文件名带删除线。
文件夹行按路径对文件分组，不会带删除线，即使这些文件夹在磁盘上已不存在。

大纲面板在与多重缓冲区配合使用时才真正发挥威力。以下是它多用途的一些示例：

### 项目搜索结果

概览整个项目中的搜索结果。

![在项目搜索多重缓冲区中使用大纲面板](https://zed.dev/img/outline-panel/project-search.png)

### 项目诊断

查看语言服务器报告的所有错误与警告的摘要。

![在查看项目诊断多重缓冲区时使用大纲面板](https://zed.dev/img/outline-panel/project-diagnostics.png)

### 查找所有引用

使用 <code class="hljs">editor: find all references</code> 操作时，快速浏览所有引用。

![在查看 `find all references` 多重缓冲区时使用大纲面板](https://zed.dev/img/outline-panel/find-all-references.png)

大纲视图提供了一种快速导航到代码特定部分的好方法，并在处理多重缓冲区中大量结果时帮助你保持上下文。
