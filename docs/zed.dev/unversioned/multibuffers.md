---
source_url: https://zed.dev/docs/multibuffers
source_hash: sha256:c329ff82d3670dba98ed9ff40cbea8b42d948b53644252d59e94b9086fb0ba33
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 多重缓冲区

Zed 赋予你的超能力之一，是同时编辑多个文件的能力。与多光标结合使用时，这让大范围重构显著加快。

## 在多重缓冲区中编辑

<div class="video" style="position: relative; padding-top: 71.71314741035857%;">
  <iframe
    src="https://customer-snccc0j9v3kfzkif.cloudflarestream.com/bda0a6584c19f4b39e58a263c0ae4358/iframe?muted=true&preload=true&loop=true&autoplay=true&poster=https%3A%2F%2Fcustomer-snccc0j9v3kfzkif.cloudflarestream.com%2Fbda0a6584c19f4b39e58a263c0ae4358%2Fthumbnails%2Fthumbnail.jpg%3Ftime%3D%26height%3D600&controls=false"
    style="border: none; position: absolute; top: 0; left: 0; height: 100%; width: 100%;"
    allow="accelerometer; gyroscope; autoplay; encrypted-media; picture-in-picture;"
    allowfullscreen="true"
  ></iframe>
</div>

编辑多重缓冲区和编辑普通文件一样。你所做的修改会反映到编辑器中该文件的各个已打开副本上，你可以用 <code class="hljs">workspace: save</code> 保存所有文件（macOS 上绑定 `cmd-s`，Windows/Linux 上为 `ctrl-s`，Vim 模式下为 `:w`）。

在多重缓冲区中，通常有用的是使用多光标同时编辑每个文件。如果你想编辑其中几处，可以用鼠标选中它们（macOS 上 `option-click`，Windows/Linux 上 `alt-click`）或用键盘。macOS 上的 `cmd-d`、Windows/Linux 上的 `ctrl-d`，或 Vim 模式下的 `gl`，会选中光标所在单词的下一个匹配项。

当你想编辑所有匹配项时，可以运行 <code class="hljs">editor: select all matches</code> 命令将它们全部选中（macOS 上 `cmd-shift-l`，Windows/Linux 上 `ctrl-shift-l`，Vim 模式下 `g a`）。

## 导航到源文件

虽然你可以轻松地在多重缓冲区中编辑文件，但直接导航到源文件往往也很有用。你可以点击摘要之间的任意分隔线，或把光标放在某个摘要中并执行 <code class="hljs">editor: open excerpts</code> 命令来实现。需要特别注意的是，如果正在使用多光标，该命令会在多重缓冲区中为每个光标打开其所在位置的源文件。

此外，如果你更喜欢用鼠标，并希望通过双击摘要来打开它，可以用以下设置启用该功能：`"double_click_in_multibuffer": "open"`。

## 项目搜索

要开始搜索，运行 <code class="hljs">pane: deploy search</code> 命令（macOS 上 `cmd-shift-f`，Windows/Linux 上 `ctrl-shift-f`，Vim 模式下 `g/`）。搜索完成后，结果会显示在一个新的多重缓冲区中。整个项目中每个匹配行对应一个摘要。

## 诊断

如果你安装了语言服务器，诊断窗格可以显示项目中的所有错误。你可以点击状态栏中的图标，或运行 <code class="hljs">diagnostics: deploy</code> 命令（macOS 上 `cmd-shift-m`，Windows/Linux 上 `ctrl-shift-m`，Vim 模式下 `:clist`）来打开它。

## 查找引用

如果你安装了语言服务器，可以用 <code class="hljs">editor: find all references</code> 命令（macOS 上 `cmd-click`，Windows/Linux 上 `ctrl-click`，Vim 模式下 `g A`）查找光标所在符号的所有引用。

取决于你的语言服务器，<code class="hljs">editor: go to definition</code> 和 <code class="hljs">editor: go to type definition</code> 之类的命令在存在多个可能定义时也会打开一个多重缓冲区。
