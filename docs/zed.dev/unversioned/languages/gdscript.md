---
source_url: https://zed.dev/docs/languages/gdscript
source_hash: sha256:af592d7ca2b9d39cf7b9bc1983515e50baddbd3ae57affac9a26c180df3ad923
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# GDScript

Zed 中的 Godot [GDScript](https://gdscript.com/) 语言支持由社区维护的 [GDScript 扩展](https://github.com/GDQuest/zed-gdscript)提供。
报告问题至：[https://github.com/GDQuest/zed-gdscript/issues](https://github.com/GDQuest/zed-gdscript/issues)

- Tree-sitter：[PrestonKnopp/tree-sitter-gdscript](https://github.com/PrestonKnopp/tree-sitter-gdscript) 和 [PrestonKnopp/tree-sitter-godot-resource](https://github.com/PrestonKnopp/tree-sitter-godot-resource)
- 语言服务器：[gdscript-language-server](https://github.com/godotengine/godot)

## 前置条件

你需要：

- [Godot](https://godotengine.org/download/)。
- 在系统 PATH 中的 netcat（`nc` 或 `ncat`）。

## 设置

1. 在 Godot 编辑器中打开 Editor Settings，找到 `Text Editor -> External` 并设置以下选项：
   - Exec Path：`/path/to/zed`
   - Exec Flags：`{project} {file}:{line}:{col}`
   - Use External Editor："✅ On"
2. 通过 Godot 打开任意 \*.gd 文件，Zed 就会启动。

## 用法

当 Godot 正在运行时，GDScript 扩展会连接到由 Godot 运行时提供的语言服务器，并提供 `jump to definition`、按住 Ctrl/cmd 时的悬停状态以及其他语言服务器功能。
