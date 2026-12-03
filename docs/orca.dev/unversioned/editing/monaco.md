---
source_url: https://orca.dev/docs/editing/monaco
source_hash: sha256:9756e98f2d6a556303d37daf5f6f5c849903f4eee7e5708069b83f44e195832f
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# Monaco 编辑器与自动保存

Orca 的代码编辑器是 Monaco——与 VS Code 所用的同一个编辑器——外加几处 Orca 特有的调整。

## 自动保存

文件会在失焦时以及短暂空闲后保存。没有"未保存"圆点，因为在正常流程里不存在未保存的改动。

每次保存前，Orca 会检查该文件自标签页上次读取或写入以来是否已在磁盘上发生变化。如果变了，自动保存会暂停，磁盘已变更横幅让你可以对比、重新加载、保留你的改动，或显式覆盖磁盘版本。你的编辑会留在标签页里，直到你做出选择。

## 保存时格式化

打开 **Settings → General → Editor → Format on Save**，然后为每个项目配置格式化命令和包含模式，并选择 **Save formatter**。格式化器从标准输入读取文件文本，并把格式化后的文本写到标准输出；不要使用写入文件的参数。你可以在参数里使用 `${file}` 或 `${relativeFile}`。格式化会在匹配文件的手动保存和自动保存时运行。

如果格式化器失败，Orca 会显示提示并保存原始文本。格式化器暂不在 SSH 主机上的文件上运行；配置了 SSH 格式化器时会显示提示并保存原始文本。只配置你信任的命令。

## 按主机的编辑器状态

不同主机上相同路径的文件会保留各自的编辑器文本和撤销历史，所以在打开与本地文件同路径的远程文件时，不会暴露另一边的撤销栈。同一个本地文件的标签页仍共享一个模型。

## 多光标、跳转、查找

- `Cmd-D` —— 选中下一个相同内容。
- `Cmd-F` / `Cmd-Shift-F` —— 文件内查找 / 工作区内查找。当选中有文本时，文件内查找会用它预填搜索框。
- `Cmd-Click` —— 跳到定义（在语言扩展支持处）。

## Git blame

Git blame 状态项显示光标所在行的作者和日期。在仓库工作区中，选择它可以打开该提交。打开 **Settings → Editor** 下的 **Inline git blame** 可以就在代码旁显示标注。

## 变更视图模式

在任意编辑器标签页中切换 **Changes view mode**，即可把文件翻转为标签页内的 HEAD 与工作树 diff，而不丢失光标位置。快捷键与 [Diff 视图](../review/diff-viewer.md) 相同——`n`/`p` 逐 hunk 移动，`s` 暂存。再次切换返回普通文件视图。

## 自动换行

文件编辑器默认对长行换行。从编辑器标签页的 **⋯** 菜单切换 **Word Wrap**，按 `Alt+Z`（与 VS Code 相同；可在 [Settings → Shortcuts](../settings.md) 下改键），或在 [Settings → General → Editor Word Wrap](../settings.md) 下设置默认值。该设置与 **Diff Word Wrap** 相互独立，后者只影响 diff 编辑器。

## 小地图

文件编辑器的小地图可在 [Settings → Appearance](../settings.md) 下启用。它默认关闭；如果你喜欢 VS Code 风格的总览栏，可以打开。

## 自定义编辑器字体

默认情况下，编辑器和 diff 视图使用与终端相同的字体。把 [Settings → Appearance](../settings.md) 下的 **Editor Font Family** 留空即可保持这种联动；设置一个字体则只覆盖编辑器（UI 字体保持独立）。

## 语言支持

语法高亮随 Monaco 开箱支持的语言一起发布，另有额外支持，例如 Solidity、Twig 模板、Quarto（`.qmd`）、R Markdown（`.Rmd`），以及 `.bashrc`、`.zshrc` 这类 shell 启动点文件。Nim 和 Typst 通过 Orca 共享的 TextMate 语法层高亮，所以单行特别长也不会把窗口卡死。Orca 有意是编辑器优先而不是 IDE 优先——类型检查和 lint 请在终端窗格里跑。
