---
source_url: https://zed.dev/docs/languages/proto
source_hash: sha256:1e4a5b08f1b02bee4b6491464cab1929bd78b7bfe61690bef5e353f002cbf3a3
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Proto

Proto/proto3（Protocol Buffers 定义语言）支持可通过 [Proto 扩展](https://github.com/zed-industries/zed/tree/main/extensions/proto)获得。

- Tree-sitter：[coder3101/tree-sitter-proto](https://github.com/coder3101/tree-sitter-proto)
- 语言服务器：[protobuf-language-server](https://github.com/lasorda/protobuf-language-server)

<!--
待办：明确应使用哪个（些）语言服务器 / 功能支持情况。

## 设置

### 安装 protobuf-language-server

安装 protobuf-language-server 并确保它在你的 PATH 中：

```
go install github.com/lasorda/protobuf-language-server@latest
which protobuf-language-server
```

### 安装 ProtoLS

安装 protols 并确保它在你的 PATH 中：

```
cargo install protols
which protols
```

## 配置

```json 
"lsp": {
  "protobuf-language-server": {
    "binary": {
      "path": "protols"
    }
  }
}
```

## 格式化

如果你安装了 `clang-format`，ProtoLS 支持格式化。

```sh
# MacOS:
brew install clang-format
# Ubuntu
sudo apt-get install clang-format
# Fedora
sudo dnf install clang-tools-extra
```

要自定义你的格式偏好，请创建一个 `.clang-format` 文件，例如：

```clang-format
IndentWidth: 4
ColumnLimit: 120
```

或者，你可以在设置中把 `clang-format` 指定为[格式化器](../reference/all-settings.md#formatter)，让 Zed 直接调用它：

```json 
  "languages": {
    "Proto": {
      "format_on_save": "on",
      "tab_size": 4,
      "formatter": {
        "external": {
          "command": "clang-format",
          "arguments": ["-style={IndentWidth: 4, ColumnLimit: 0}"]
        }
      }
    },
  }
```
-->
