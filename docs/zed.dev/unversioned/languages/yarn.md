---
source_url: https://zed.dev/docs/languages/yarn
source_hash: sha256:8e6684582a0fce311e2eef1a0e49a20138536360043e11ce5205255196363f8a
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Yarn

[Yarn](https://yarnpkg.com/) 是一个 JavaScript 包管理器，提供确定性的依赖解析与离线缓存。

## 设置

1. 运行 `yarn dlx @yarnpkg/sdks base` 生成 `.yarn/sdks` 目录。
2. 在 [LSP 初始化选项](../reference/all-settings.md#lsp)中，让你的语言服务器（例如 VTSLS）使用 `.yarn/sdks/typescript/lib` 目录中的 TypeScript SDK。具体设置项取决于你的语言服务器；例如对 VTSLS 需设置 [`typescript.tsdk`](https://github.com/yioneko/vtsls/blob/6adfb5d3889ad4b82c5e238446b27ae3ee1e3767/packages/service/configuration.schema.json#L5)。

配置完成后，语言服务器的功能（跳转到定义、补全、悬停文档）应能正常工作。
