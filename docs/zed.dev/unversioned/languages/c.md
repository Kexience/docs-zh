---
source_url: https://zed.dev/docs/languages/c
source_hash: sha256:0a0f0ef4dd3e22f0b2e4c9947616efe37b7beb61e3889177a5f844822bdead68
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# C

Zed 原生支持 C。

- Tree-sitter：[tree-sitter/tree-sitter-c](https://github.com/tree-sitter/tree-sitter-c)
- 语言服务器：[clangd/clangd](https://github.com/clangd/clangd)
- 调试适配器：[CodeLLDB](https://github.com/vadimcn)（首选）、[GDB](https://sourceware.org/gdb/)（次选，在 Apple silicon 上不可用）

## Clangd：强制按 C 识别

Clangd 开箱即默认项目是 C++/C 混合的。如果你有一个纯 C 项目，你可能希望用 `-xc` 标志让 clangd 把所有文件都当作 C 处理。为此，在项目根目录创建一个 `.clangd` 文件，内容如下：

```yaml
# yaml-language-server: $schema=https://json.schemastore.org/clangd.json
CompileFlags:
  Add: [-xc]
```

默认情况下，clang 和 gcc 会把 `*.C` 和 `*.H`（大写扩展名）识别为 C++ 而不是 C，Zed 也遵循这一约定。如果你在处理一个纯 C 项目（也许它带有像 `FILENAME.C` 这样的历史大写路径），可以通过把以下内容加入你的设置来覆盖此行为：

```json 
{
  "file_types": {
    "C": ["C", "H"]
  }
}
```

## 格式化

默认情况下，Zed 会像 `clang-format` CLI 工具那样使用 `clangd` 语言服务器格式化 C 代码。要配置这一点，你可以添加一个 `.clang-format` 文件。例如：

```yaml
# yaml-language-server: $schema=https://json.schemastore.org/clang-format-21.x.json
---
BasedOnStyle: GNU
IndentWidth: 2
---
```

选项的完整列表见 [Clang-Format 样式选项](https://clang.llvm.org/docs/ClangFormatStyleOptions.html)。

你可以用 <kbd class="keybinding">cmd-shift-i&#124;ctrl-shift-i</kbd> 触发格式化，或从命令面板使用 <code class="hljs">editor: format</code> 操作，或启用保存时格式化。

在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）的 Languages > C 下配置格式化，或添加到你的设置文件：

```json 
  "languages": {
    "C": {
      "format_on_save": "on",
      "tab_size": 2
    }
  }
```

## 编译命令

对于某些项目，Clangd 需要 `compile_commands.json` 文件才能正确分析你的项目。该文件包含编译数据库，告诉 clangd 你的项目应如何构建。

### CMake 编译命令

使用 CMake 时，可以通过把以下行添加到你的 `CMakeLists.txt` 来自动生成 `compile_commands.json`：

```cmake
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)
```

构建项目后，CMake 会在构建目录中生成 `compile_commands.json` 文件，clangd 会自动读取它。

## 调试

你可以使用 CodeLLDB 或 GDB 调试原生二进制文件。（请确保你的构建过程向 C 编译器传递 `-g`，以便调试信息被包含在生成的二进制文件中。）下面是可以添加到 `.zed/debug.json` 的调试配置示例。

- [CodeLLDB 配置文档](https://github.com/vadimcn/codelldb/blob/master/MANUAL.md#starting-a-new-debug-session)
- [GDB 配置文档](https://sourceware.org/gdb/current/onlinedocs/gdb.html/Debugger-Adapter-Protocol.html)

### 构建并调试二进制文件

```json 
[
  {
    "label": "Debug native binary",
    "build": {
      "command": "make",
      "args": ["-j8"],
      "cwd": "$ZED_WORKTREE_ROOT"
    },
    "program": "$ZED_WORKTREE_ROOT/build/prog",
    "request": "launch",
    "adapter": "CodeLLDB"
  }
]
```
