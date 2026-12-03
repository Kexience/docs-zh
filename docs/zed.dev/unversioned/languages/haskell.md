---
source_url: https://zed.dev/docs/languages/haskell
source_hash: sha256:85ab85c21e06168e7ef821a7596c98c1af8a9f9373cdea2fc6b9f9decb170b0b
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Haskell

Haskell 支持可通过 [Haskell 扩展](https://github.com/zed-extensions/haskell)获得。

- Tree-sitter：[tree-sitter-haskell](https://github.com/tree-sitter/tree-sitter-haskell)
- 语言服务器：[haskell-language-server](https://github.com/haskell/haskell-language-server)

## 安装 HLS

推荐的[安装 haskell-language-server](https://haskell-language-server.readthedocs.io/en/latest/installation.html)（HLS）方式是通过 [ghcup](https://www.haskell.org/ghcup/install/)（`curl --proto '=https' --tlsv1.2 -sSf https://get-ghcup.haskell.org | sh
`）：

```sh
ghcup install hls
which haskell-language-server-wrapper
```

## 配置 HLS

如果你需要配置 haskell-language-server（hls），可以把配置选项添加到 Zed 的 settings.json：

```json 
{
  "lsp": {
    "hls": {
      "initialization_options": {
        "haskell": {
          "formattingProvider": "fourmolu"
        }
      }
    }
  }
}
```

更多选项请参见官方的[配置 haskell-language-server](https://haskell-language-server.readthedocs.io/en/latest/configuration.html)文档。

如果你想使用特定的 hls 二进制文件，或者想改用 [static-ls](https://github.com/josephsumabat/static-ls) 作为直接替代品，可以指定二进制路径和参数：

```json 
{
  "lsp": {
    "hls": {
      "binary": {
        "path": "static-ls",
        "arguments": ["--experimentalFeatures"]
      }
    }
  }
}
```
