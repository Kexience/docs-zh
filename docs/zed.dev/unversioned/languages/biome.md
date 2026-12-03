---
source_url: https://zed.dev/docs/languages/biome
source_hash: sha256:3cc5fe593ca6319dd6ee28c0de6619d6d669d0a6db57fbe134d19f29617001ed
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Biome

Zed 中的 [Biome](https://biomejs.dev/) 支持由社区维护的 [Biome 扩展](https://github.com/biomejs/biome-zed)提供。
报告问题至：[https://github.com/biomejs/biome-zed/issues](https://github.com/biomejs/biome-zed/issues)

- 语言服务器：[biomejs/biome](https://github.com/biomejs/biome)

## Biome 语言支持

Biome 扩展包含对以下语言的支持：

- JavaScript
- TypeScript
- JSX
- TSX
- JSON
- JSONC
- Vue.js
- Astro
- Svelte
- CSS

## 配置

默认情况下，`biome.json` 文件需要位于工作区根目录。

```json
{
  "$schema": "https://biomejs.dev/schemas/1.8.3/schema.json"
}
```

`biome.json` 选项的完整列表见 [Biome 配置](https://biomejs.dev/reference/configuration/)文档。

功能和配置选项的完整列表见 [Biome Zed 扩展 README](https://github.com/biomejs/biome-zed)。
