---
source_url: https://zed.dev/docs/languages/helm
source_hash: sha256:f85cb3486e707c3d3089a0a043a1910e6a1e3201c4a30749d534e36115ce764b
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Helm

Zed 中的 Helm 支持由社区维护的 [Helm 扩展](https://github.com/cabrinha/helm.zed)提供。

- Tree-sitter：[tree-sitter-go-template](https://github.com/ngalaiko/tree-sitter-go-template/tree/master)
- 语言服务器：[mrjosh/helm-ls](https://github.com/mrjosh/helm-ls)

## 设置

要启用 Helm 文件的 Helm 语言支持，请编辑你的 `.zed/settings.json` 并添加：

```json 
  "file_types": {
    "Helm": [
      "**/templates/**/*.tpl",
      "**/templates/**/*.yaml",
      "**/templates/**/*.yml",
      "**/helmfile.d/**/*.yaml",
      "**/helmfile.d/**/*.yml",
      "**/values*.yaml"
    ]
  }
```

这也会把 values.yaml 文件标记为 helm 类型，因为 helm-ls 支持这一点。
