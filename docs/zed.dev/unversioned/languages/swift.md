---
source_url: https://zed.dev/docs/languages/swift
source_hash: sha256:b766cb6dda2a7f25452155b82778b76fa822f87db8e45ec5b0ead2d325065e5f
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Swift

Zed 中的 Swift 语言支持由社区维护的 [Swift 扩展](https://github.com/zed-extensions/swift)提供。
请把问题报告到：[https://github.com/zed-extensions/swift/issues](https://github.com/zed-extensions/swift/issues)

- Tree-sitter：[alex-pinkus/tree-sitter-swift](https://github.com/alex-pinkus/tree-sitter-swift)
- 语言服务器：[swiftlang/sourcekit-lsp](https://github.com/swiftlang/sourcekit-lsp)
- 调试适配器：[`lldb-dap`](https://github.com/swiftlang/llvm-project/blob/next/lldb/tools/lldb-dap/README.md)

## 语言服务器配置

你可以通过在主目录或项目根目录下创建 `.sourcekit-lsp/config.json` 来修改 SourceKit LSP 的行为。完整文档见 [SourceKit-LSP 配置文件](https://github.com/swiftlang/sourcekit-lsp/blob/main/Documentation/Configuration%20File.md)。

## 调试

Swift 扩展提供了一个调试适配器，用于调试 Swift 代码。
在 Zed 中该适配器的名称（在 UI 和 `debug.json` 中）是 `Swift`，底层使用 Swift 工具链提供的 [`lldb-dap`](https://github.com/swiftlang/llvm-project/blob/next/lldb/tools/lldb-dap/README.md)。
该扩展会按以下优先顺序查找 `lldb-dap` 二进制：使用 `swiftly`、使用 `xcrun`、搜索 `$PATH`。
如果找不到 `lldb-dap`，该扩展不会尝试下载它。

- [lldb-dap 配置文档](https://github.com/llvm/llvm-project/blob/main/lldb/tools/lldb-dap/README.md#configuration-settings-reference)

### 示例

#### 构建并调试 Swift 二进制文件

```json 
[
  {
    "label": "Debug Swift",
    "build": {
      "command": "swift",
      "args": ["build"]
    },
    "program": "$ZED_WORKTREE_ROOT/swift-app/.build/arm64-apple-macosx/debug/swift-app",
    "request": "launch",
    "adapter": "Swift"
  }
]
```
