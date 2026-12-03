---
source_url: https://zed.dev/docs/languages/xml
source_hash: sha256:55abcad038a0356fbdc4ae7281fd9c228da6b7357d8497dcc0c2748a971eab36
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# XML

XML 支持可通过 [XML 扩展](https://github.com/sweetppro/zed-xml/)获得。

- Tree-sitter：[tree-sitter-grammars/tree-sitter-xml](https://github.com/tree-sitter-grammars/tree-sitter-xml)

## 配置

如果你有额外的文件扩展名没有被自动识别为 XML，只需把它们添加到 Zed 设置中的 [file_types](../reference/all-settings.md#file-types)：

```json 
  "file_types": {
    "XML": ["rdf", "gpx", "kml"]
  }
```
