---
source_url: https://www.odoo.com/documentation/19.0/developer/glossary.html
source_hash: sha256:53c37b33fc3f710bf99aeed80f7be24c6e73379a1d041ae1aea49248a0b7dbc8
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

<a id="glossary"></a>

# 术语表

<a id="term-external-id"></a>

`external id`

<a id="term-external-identifier"></a>

`external identifier`

<a id="term-external-identifiers"></a>

`external identifiers`

存储在 `ir.model.data` 中的字符串标识符，可用于在数据导入或导出／导入往返过程中引用一条记录，而不受其数据库标识符的影响。

外部标识符的格式为 `module.id`（例如 `account.invoice_graph`）。在模块内部，可以省略 `module.` 前缀。

由于基于 XML 的[数据文件](./reference/backend/data.md#reference-data)大量使用了外部标识符，因此有时也称其为“xml id”或 `xml_id`。

<a id="term-format-string"></a>

`format string`

受 [jinja 变量](http://jinja.pocoo.org/docs/dev/templates/#variables)启发，格式字符串可以更轻松地混合字面内容与计算内容（表达式）：`{{` 与 `}}` 之间的内容会被解释为表达式并求值，其他内容则被解释为字面字符串并按原样显示。

<a id="term-GIS"></a>

`GIS`

<a id="term-Geographic-Information-System"></a>

`Geographic Information System`

任何用于捕获、存储、处理、分析、管理或呈现空间与地理数据的计算机系统或子系统。

<a id="term-minified"></a>

`minified`

<a id="term-minification"></a>

`minification`

移除文件中多余／非必要部分（注释、空白），并可能使用等效但更短的结构（例如用[三元运算符](http://en.wikipedia.org/wiki/%3F:)代替 `if/else`）对其重新编译，以减少网络流量的过程。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/glossary.html
