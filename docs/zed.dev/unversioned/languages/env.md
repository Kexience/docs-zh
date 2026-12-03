---
source_url: https://zed.dev/docs/languages/env
source_hash: sha256:ccb4f7e2d1b25dd23bae499697f45fae90cc2b1f6cc5669cf7bea94d73bdde37
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Env

Zed 原生支持 Env。

- Tree-sitter：[tree-sitter/tree-sitter-bash](https://github.com/tree-sitter/tree-sitter-bash)

Zed 会把 `.env` 和 `.env.*` 文件识别为 Env。名为 `.envrc` 的文件属于 [Shell 脚本](./sh.md)，因为 [`direnv`](https://direnv.net)会把它们作为 shell 执行。

## 配置

Env 文件会被高亮，但不会为它们启动语言服务器。要在它们上面运行 shell 工具，请在 Zed settings.json 中把它们映射到 Shell Script：

```json 
  "file_types": {
    "Shell Script": [".env", ".env.*"]
  },
```

要把其他文件名识别为 Env 文件：

```json 
  "file_types": {
    "Env": ["*.dotenv"]
  },
```

## 另见：

- [Zed 文档：语言支持：Shell 脚本](./sh.md)
