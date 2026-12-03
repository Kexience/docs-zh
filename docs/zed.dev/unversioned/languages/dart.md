---
source_url: https://zed.dev/docs/languages/dart
source_hash: sha256:15807913d61b78bfb7c3a91f538f28817deaca105e1024fe45de58139c7c5c2c
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Dart

Dart 支持通过 [Dart 扩展](https://github.com/zed-extensions/dart)提供。

- Tree-sitter：[UserNobody14/tree-sitter-dart](https://github.com/UserNobody14/tree-sitter-dart)
- 语言服务器：[dart language-server](https://github.com/dart-lang/sdk)

## 前置条件

你需要安装 Dart SDK。

你可以从 [dart.dev/get-dart](https://dart.dev/get-dart) 安装 dart，或通过 [Flutter 版本管理 CLI（fvm）](https://fvm.app/documentation/getting-started/installation)安装。

## 配置

如果你的 path 中有 `dart`，Dart 扩展无需任何配置：

```sh
which dart
dart --version
```

如果你想使用特定的 dart 二进制文件，或通过 FVM 使用 dart，可以在 Zed 的 settings.json 文件中指定 `dart` 二进制文件：

```json 
{
  "lsp": {
    "dart": {
      "binary": {
        "path": "/opt/homebrew/bin/fvm",
        "arguments": ["dart", "language-server", "--protocol=lsp"]
      }
    }
  }
}
```

### 格式化

Dart 默认使用非常保守的最大行长度（80）。如果你希望 dart LSP 在自动格式化时允许更长的行长度，请把以下内容添加到 Zed settings.json：

```json 
{
  "lsp": {
    "dart": {
      "settings": {
        "lineLength": 140
      }
    }
  }
}
```

关于 [dart language-server 能力](https://github.com/dart-lang/sdk/blob/main/pkg/analysis_server/tool/lsp_spec/README.md)的更多信息，请参阅 Dart 文档。
