---
source_url: https://zed.dev/docs/languages/markdown
source_hash: sha256:e5d53dc07a5c2b5d8b335db24a3694cabab5581db71960a338e7c23c3f541d2d
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Markdown

Zed 原生支持 Markdown。

- Tree-sitter：[tree-sitter-markdown](https://github.com/tree-sitter-grammars/tree-sitter-markdown)
- 语言服务器：不适用

## 代码块的语法高亮

Zed 借助 [tree-sitter 语言语法](../extensions/languages.md#grammar)支持对 Markdown 代码块按语言进行语法高亮。所有 [Zed 支持的语言](../languages.md)，包括由官方或社区扩展提供的语言，都可以用在 Markdown 代码块中。你只需要在开头的 <kbd>```</kbd> 代码围栏之后写上语言名，像这样：

````python
```python
import functools as ft

@ft.lru_cache(maxsize=500)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)
```
````

## 配置

### 格式化

Zed 支持使用 Prettier 自动重新格式化 Markdown 文档。你可以通过 <code class="hljs">editor: format</code> 操作或 <kbd class="keybinding">cmd-shift-i&#124;ctrl-shift-i</kbd> 快捷键手动触发。你也可以启用保存时格式化。

在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）中的 Languages > Markdown 下配置格式化，或添加到你的设置文件：

```json 
  "languages": {
    "Markdown": {
      "format_on_save": "on"
    }
  },
```

### 列表续写

当你在列表项末尾按 Enter 时，Zed 会自动续写列表。支持的列表类型：

- 无序列表（`-`、`*` 或 `+` 标记）
- 有序列表（数字会自动递增）
- 任务列表（`- [ ]` 和 `- [x]`）

在空白列表项上按 Enter 会移除标记并退出列表。

要禁用该行为，请在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）中的 Languages > Markdown 下配置，或添加到你的设置文件：

```json 
  "languages": {
    "Markdown": {
      "extend_list_on_newline": false
    }
  },
```

### 列表缩进

当光标位于只含列表标记的行上并按 Tab 时，Zed 会缩进该列表项。这让你可以快速创建嵌套列表。

要禁用该行为，请在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）中的 Languages > Markdown 下配置，或添加到你的设置文件：

```json 
  "languages": {
    "Markdown": {
      "indent_list_on_tab": false
    }
  },
```

### 行尾空白

默认情况下 Zed 会在保存时移除行尾空白。如果你依赖不可见的行尾空白在 Markdown 文件中被转换为 `<br />`，可以禁用该行为。

在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）中的 Languages > Markdown 下配置，或添加到你的设置文件：

```json 
  "languages": {
    "Markdown": {
      "remove_trailing_whitespace_on_save": false
    }
  },
```
