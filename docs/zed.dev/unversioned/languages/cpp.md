---
source_url: https://zed.dev/docs/languages/cpp
source_hash: sha256:cef17ad7aa053bb70c0421072c6fb0187bb9c665d97b3e2647ce2988c813a698
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# C++

Zed 原生支持 C++。

- Tree-sitter：[tree-sitter/tree-sitter-cpp](https://github.com/tree-sitter/tree-sitter-cpp)
- 语言服务器：[clangd/clangd](https://github.com/clangd/clangd)

## 二进制文件

你可以配置 Zed 应使用哪个 `clangd` 二进制文件。

默认情况下，Zed 会尝试在你的 `$PATH` 中查找 `clangd` 并使用它。如果该二进制文件能成功执行，就会使用它。否则，Zed 会改为安装自带的 `clangd` 版本并使用它。

如果你希望改为安装预发布版 `clangd`，可以在 `settings.json` 中把 `pre_release` 设为 `true` 来让 Zed 这样做：

```json 
{
  "lsp": {
    "clangd": {
      "fetch": {
        "pre_release": true
      }
    }
  }
}
```

如果你想禁止 Zed 查找 `clangd` 二进制文件，可以在 `settings.json` 中把 `ignore_system_version` 设为 `true`：

```json 
{
  "lsp": {
    "clangd": {
      "binary": {
        "ignore_system_version": true
      }
    }
  }
}
```

如果你想使用自定义位置的二进制文件，可以指定 `path` 和可选的 `arguments`：

```json 
{
  "lsp": {
    "clangd": {
      "binary": {
        "path": "/path/to/clangd",
        "arguments": []
      }
    }
  }
}
```

这里 `"path"` 必须是绝对路径。

## 参数

你可以向 clangd 传递任意数量的参数。要查看完整的可用选项，请从命令行运行 `clangd --help`。例如使用 `--function-arg-placeholders=0` 时，补全只包含函数调用的括号，而默认值（`--function-arg-placeholders=1`）的补全还会包含方法参数的占位符。

```json 
{
  "lsp": {
    "clangd": {
      "binary": {
        "path": "/path/to/clangd",
        "arguments": ["--function-arg-placeholders=0"]
      }
    }
  }
}
```

## 格式化

默认情况下，Zed 会使用 `clangd` 语言服务器格式化 C++ 代码。它的格式化器与 `clang-format` CLI 工具相同。要配置这一点，你可以添加一个 `.clang-format` 文件。例如：

```yaml
# yaml-language-server: $schema=https://json.schemastore.org/clang-format-21.x.json
---
BasedOnStyle: LLVM
IndentWidth: 4
---
Language: Cpp
# Force pointers to the type for C++.
DerivePointerAlignment: false
PointerAlignment: Left
---
```

选项的完整列表见 [Clang-Format 样式选项](https://clang.llvm.org/docs/ClangFormatStyleOptions.html)。

你可以用 <kbd class="keybinding">cmd-shift-i&#124;ctrl-shift-i</kbd> 触发格式化，或从命令面板使用 <code class="hljs">editor: format</code> 操作，或启用保存时格式化。

在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）的 Languages > C++ 下配置格式化，或添加到你的设置文件：

```json 
  "languages": {
    "C++": {
      "format_on_save": "on",
      "tab_size": 2
    }
  }
```

## 更多服务器配置

在项目根目录创建一个 `.clangd` 文件来设置额外配置是很常见的做法。

```yaml
# yaml-language-server: $schema=https://json.schemastore.org/clangd.json
CompileFlags:
  Add:
    - "--include-directory=/path/to/include"
Diagnostics:
  MissingIncludes: Strict
  UnusedIncludes: Strict
```

关于 clangd 配置文件的更高级用法，请查看它们的[官方页面](https://clangd.llvm.org/config.html)。

## 编译命令

对于某些项目，Clangd 需要 `compile_commands.json` 文件才能正确分析你的项目。该文件包含编译数据库，告诉 clangd 你的项目应如何构建。

### CMake 编译命令

使用 CMake 时，可以通过把以下行添加到你的 `CMakeLists.txt` 来自动生成 `compile_commands.json`：

```cmake
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)
```

构建项目后，CMake 会在构建目录中生成 `compile_commands.json` 文件，clangd 会自动读取它。

## 调试

你可以使用 CodeLLDB 或 GDB 来[调试](../debugger.md)原生二进制文件。（请确保你的构建过程向 C++ 编译器传递 `-g`，以便调试信息被包含在生成的二进制文件中。）下面是可以添加到 `.zed/debug.json` 的调试配置示例。

- [CodeLLDB 配置文档](https://github.com/vadimcn/codelldb/blob/master/MANUAL.md#starting-a-new-debug-session)
- [GDB 配置文档](https://sourceware.org/gdb/current/onlinedocs/gdb.html/Debugger-Adapter-Protocol.html)
  - GDB 需要至少 v14.1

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

## 协议扩展

Zed 目前实现了以下 `clangd` [扩展](https://clangd.llvm.org/extensions)：

### 非活动区域

由于预处理指令（例如求值为 false 的 `#if`、`#ifdef` 或 `#ifndef` 块），自动把代码中不活动的部分变暗。

### 在源文件与头文件之间切换

允许在对应的 C++ 源文件（例如 `.cpp`）与头文件（例如 `.h`）之间切换，
方法是：
从命令面板运行 <code class="hljs">editor: switch source header</code> 命令，或为
`editor::SwitchSourceHeader` 操作设置一个快捷键。

```json 
{
  "context": "Editor",
  "bindings": {
    "alt-enter": "editor::SwitchSourceHeader"
  }
}
```
