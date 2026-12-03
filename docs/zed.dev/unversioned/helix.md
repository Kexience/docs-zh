---
source_url: https://zed.dev/docs/helix
source_hash: sha256:bc52d6880ffe6abd7d06a54dc12678711e88f6c194c3cbf8da549244f33639fe
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Helix 模式

_仍在开发中。并非所有 Helix 快捷键都已实现。_

Zed 的 Helix 模式是一个模拟层，把 Helix 风格的快捷键和模态编辑带到 Zed。它构建在 Zed 的 [Vim 模式](./vim.md)之上，因此许多核心功能是共享的。启用 `helix_mode` 也会启用 `vim_mode`。

关于 Helix 模式中同样可用的 Vim 相关功能，请参阅我们的 [Vim 模式文档](./vim.md)。

要查看 Helix 模式的当前状态，或申请缺失的 Helix 功能，见 ["Are we Helix yet?" 讨论](https://github.com/zed-industries/zed/discussions/33580)。

Helix 默认快捷键的详细列表请见 [Helix 官方文档](https://docs.helix-editor.com/keymap.html)。

## 核心差异

默认情况下，Zed 的 Helix 模式在复制（yank）、删除和粘贴时使用系统剪贴板。若要贴合 Helix 的行为并使用内部寄存器，请把 `vim.use_system_clipboard` 设为 `"never"`。你始终可以通过显式把 `+` 作为寄存器来访问系统剪贴板。

```json 
{
  "vim": {
    "use_system_clipboard": "never"
  }
}
```

任何可用于 `m i` 或 `m a` 的文本对象同样可用于 `]` 和 `[`，例如 `] (` 会选中光标之后的下一个括号对。

在 Helix 模式中，一些文本对象键遵循 Helix 的含义而非 Vim 的：`m i m` 和 `m a m` 选中最近的任意类型的包围对（括号、引号、反引号或竖线），`t` 是类型/类文本对象，`c` 是注释文本对象，`x` 是 (X)HTML 元素文本对象。

与 Helix 一样，最近的包围对（`m i m`、`m a m`、`m d m`、`m r m`）使用该语言的语法树来匹配，因此字符串字面量或注释内部的分隔符不计为配对。在没有语言的缓冲区中不会匹配任何配对。
