---
source_url: https://zed.dev/docs/modelines
source_hash: sha256:820ceb7d083adf7a57c77b05303efcfd43f2592e834c228ff39b473fc32b487f
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 模式行

模式行（modeline）是位于文件开头或结尾的特殊注释，用于为该特定文件配置编辑器设置。Zed 同时支持 Vim 和 Emacs 的模式行格式，让你可以在文件内部直接指定制表符宽度、缩进风格和文件类型等设置。

## 配置

使用 [`modeline_lines`](reference/all-settings.md#modeline-lines) 设置来控制 Zed 搜索模式行的行数：

```json 
{
  "modeline_lines": 5
}
```

设为 `0` 可完全禁用模式行解析。

## Emacs

Zed 对 [Emacs 文件变量](https://www.gnu.org/software/emacs/manual/html_node/emacs/Specifying-File-Variables.html)提供了一定的兼容支持。

示例：

```python
# -*- mode: python; tab-width: 4; indent-tabs-mode: nil; -*-
```

### 支持的 Emacs 变量

| 变量                   | 描述                    | Zed 设置                                                                                |
| -------------------------- | ------------------------------ | ------------------------------------------------------------------------------------------ |
| `mode`                     | 主模式/语言            | 语言检测                                                                         |
| `tab-width`                | 制表符显示宽度              | [`tab_size`](reference/all-settings.md#tab-size)                                         |
| `fill-column`              | 自动换行列               | [`preferred_line_length`](reference/all-settings.md#preferred-line-length)               |
| `indent-tabs-mode`         | 为 `nil` 时使用空格，为 `t` 时使用制表符 | [`hard_tabs`](reference/all-settings.md#hard-tabs)                                       |
| `electric-indent-mode`     | 自动缩进               | [`auto_indent`](reference/all-settings.md#auto-indent)                                   |
| `require-final-newline`    | 确保文件末尾有换行           | [`ensure_final_newline_on_save`](reference/all-settings.md#ensure-final-newline-on-save) |
| `show-trailing-whitespace` | 显示行尾空白       | [`show_whitespaces`](reference/all-settings.md#show-whitespaces)                         |

## Vim

Zed 对 [Vim 模式行](https://vimhelp.org/options.txt.html#modeline)提供了一定的兼容支持。

示例：

```python
# vim: set ft=python ts=4 sw=4 et:
```

### 支持的 Vim 选项

| 选项         | 别名 | 描述                       | Zed 设置                                                                                |
| -------------- | ------- | --------------------------------- | ------------------------------------------------------------------------------------------ |
| `filetype`     | `ft`    | 文件类型/语言                | 语言检测                                                                         |
| `tabstop`      | `ts`    | 一个制表符相当于多少个空格 | [`tab_size`](reference/all-settings.md#tab-size)                                         |
| `textwidth`    | `tw`    | 最大行宽                | [`preferred_line_length`](reference/all-settings.md#preferred-line-length)               |
| `expandtab`    | `et`    | 使用空格代替制表符        | [`hard_tabs`](reference/all-settings.md#hard-tabs)                                       |
| `noexpandtab`  | `noet`  | 使用制表符代替空格        | [`hard_tabs`](reference/all-settings.md#hard-tabs)                                       |
| `autoindent`   | `ai`    | 启用自动缩进           | [`auto_indent`](reference/all-settings.md#auto-indent)                                   |
| `noautoindent` | `noai`  | 禁用自动缩进          | [`auto_indent`](reference/all-settings.md#auto-indent)                                   |
| `endofline`    | `eol`   | 确保文件末尾有换行              | [`ensure_final_newline_on_save`](reference/all-settings.md#ensure-final-newline-on-save) |
| `noendofline`  | `noeol` | 禁用文件末尾换行             | [`ensure_final_newline_on_save`](reference/all-settings.md#ensure-final-newline-on-save) |

## 说明

- 会在文件的前 1 千字节内搜索模式行。
- 当两者同时存在时，Emacs 模式行优先于 Vim 模式行。
- 位于开头几行的模式行优先于文件末尾的模式行。
