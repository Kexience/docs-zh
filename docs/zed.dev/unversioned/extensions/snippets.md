---
source_url: https://zed.dev/docs/extensions/snippets
source_hash: sha256:20cdb720fa64a0088bc5733922ed759d82d659f7aa92f55d0b9da4f7919e25b0
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 代码片段

扩展可以为一种或多种语言提供代码片段。

每个包含代码片段的文件都可以在 `extensions.toml` 文件的 `snippets` 字段中指定。

引用的路径必须相对于 `extension.toml`。

## 定义代码片段

一个扩展可以提供一个或多个代码片段。每个代码片段都必须在 `extension.toml` 中注册。

Zed 根据语言名称的小写形式匹配代码片段文件（例如 Rust 对应 `rust.json`）。
你可以用 `snippets.json` 作为文件名来定义无论当前缓冲区是何种语言都可用的代码片段。

例如，下面是一个为 Rust 和 TypeScript 提供代码片段的扩展：

```toml
snippets = ["./snippets/rust.json", "./snippets/typescript.json"]
```

关于如何创建代码片段的更多信息，见[代码片段文档](../snippets.md)。
