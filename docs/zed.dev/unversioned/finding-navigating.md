---
source_url: https://zed.dev/docs/finding-navigating
source_hash: sha256:a9c410c1cfede16251f1a3a76fa852d6871d2d9693e1a11e248699f45d568757
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 查找与导航

Zed 提供多种方式在代码库中快速移动。以下是主要导航工具的概览。

## 命令面板

命令面板（<kbd class="keybinding">cmd-shift-p&#124;ctrl-shift-p</kbd>）是通往 Zed 中几乎一切功能的入口。输入几个字符即可过滤命令，然后按 Enter 执行。

[进一步了解命令面板 →](./command-palette.md)

## 项目面板

项目面板（<kbd class="keybinding">cmd-shift-e&#124;ctrl-shift-e</kbd>）以树形视图显示工作区的文件和目录。无需离开编辑器即可浏览、创建、重命名、移动和删除文件。它还能一眼呈现 git 状态与诊断信息。

[进一步了解项目面板 →](./project-panel.md)

## 文件查找器

用 <kbd class="keybinding">cmd-p&#124;ctrl-p</kbd> 打开项目中的任意文件。输入部分文件名或路径即可缩小结果范围。

## 文本查找器

用 <kbd class="keybinding">alt-cmd-f&#124;ctrl-alt-f</kbd> 快速查找项目中的任意字符串并打开该文件。改变主意了，想要带额外过滤条件的更细致搜索？使用右下角 Actions 菜单中的按钮切换到项目搜索。

## 项目搜索

用 <kbd class="keybinding">cmd-shift-f&#124;ctrl-shift-f</kbd> 在所有文件中搜索。在搜索框中输入查询，然后按 Enter 运行搜索。

结果显示在[多重缓冲区](./multibuffers.md)中，让你就地编辑匹配项。

## 跳转到定义

用 <kbd class="keybinding">f12&#124;f12</kbd>（或 `Cmd+Click` / `Ctrl+Click`）跳转到符号的定义位置。如果存在多个定义，它们会在多重缓冲区中打开。

## 跳转到符号

- **当前文件：** <kbd class="keybinding">cmd-shift-o&#124;ctrl-shift-o</kbd> 打开活动文件中符号的大纲
- **整个项目：** <kbd class="keybinding">cmd-t&#124;ctrl-t</kbd> 在所有文件中搜索符号

## 项目书签 {#project-bookmarks}

从[命令面板](./command-palette.md)运行 <code class="hljs">project bookmarks: toggle</code> 以浏览整个项目中的书签。输入以搜索书签标签；没有标签的书签使用所标记行的文本。每个结果都会显示文件路径和行号。点击 Preview 按钮可切换代码预览，然后确认某个结果即可跳转到其位置。

该命令没有默认快捷键。你可以在[键位映射](./key-bindings.md)中为它分配一个。

## 调用层级

将光标放在某个函数上，<code class="hljs">call hierarchy: show incoming calls</code>（<kbd class="keybinding">cmd-k cmd-h&#124;ctrl-k ctrl-h</kbd>）会列出调用它的函数，而 <code class="hljs">call hierarchy: show outgoing calls</code> 会列出它调用的函数。
两者都会打开一个选择器；选中某一项会跳转到调用位置，次级确认会在相邻窗格中打开它。
选择器打开时，<code class="hljs">call hierarchy: toggle direction</code> 可在调用者与被调用者之间切换，<code class="hljs">menu: select child</code> 以所选函数为根重建层级以深入一层，<code class="hljs">menu: select parent</code> 则返回上一层；选择器页脚会显示对应的快捷键。
这两个操作也可在编辑器的右键菜单中使用。
模态框的宽度可通过 `call_hierarchy.modal_max_width` 设置更改。
这需要语言服务器支持调用层级。

## 大纲面板

大纲面板（<kbd class="keybinding">cmd-shift-b&#124;ctrl-shift-b</kbd>）以常驻树形视图显示当前文件中的符号。它在配合[多重缓冲区](./multibuffers.md)导航搜索结果或诊断时尤其有用。

[进一步了解大纲面板 →](./outline-panel.md)

## 标签页切换器

用 <kbd class="keybinding">ctrl-tab&#124;ctrl-tab</kbd> 在打开的标签页之间快速切换。标签页按最近使用排序——继续按住 Ctrl 并按 Tab 可循环切换。

[进一步了解标签页切换器 →](./tab-switcher.md)

## 快速参考

| 任务               | 快捷键                               |
| ------------------ | ------------------------------------ |
| 命令面板            | <kbd class="keybinding">cmd-shift-p&#124;ctrl-shift-p</kbd>        |
| 打开文件            | <kbd class="keybinding">cmd-p&#124;ctrl-p</kbd>            |
| 项目搜索            | <kbd class="keybinding">cmd-shift-f&#124;ctrl-shift-f</kbd>             |
| 文本搜索选择器      | <kbd class="keybinding">alt-cmd-f&#124;ctrl-alt-f</kbd> |
| 跳转到定义          | <kbd class="keybinding">f12&#124;f12</kbd>         |
| 查找引用            | <kbd class="keybinding">alt-shift-f12&#124;alt-shift-f12</kbd>      |
| 文件内符号          | <kbd class="keybinding">cmd-shift-o&#124;ctrl-shift-o</kbd>                |
| 项目内符号          | <kbd class="keybinding">cmd-t&#124;ctrl-t</kbd>        |
| 大纲面板            | <kbd class="keybinding">cmd-shift-b&#124;ctrl-shift-b</kbd>     |
| 标签页切换器        | <kbd class="keybinding">ctrl-tab&#124;ctrl-tab</kbd>           |
| 项目面板            | <kbd class="keybinding">cmd-shift-e&#124;ctrl-shift-e</kbd>     |
