---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/backend/orm/changelog.html
source_hash: sha256:cb83d7da3f5537742950cc087555a5da5e25356c791e9d76d06fdc5dcd7abffa
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 更新日志

## Odoo版本19.0

- 为透视表视图添加对`GROUPING SETS`的支持。参见[#194413](https://github.com/odoo/odoo/pull/194413)。
- 添加对域中动态日期的支持。参见[#216665](https://github.com/odoo/odoo/pull/216665)。
- 在[#217708](https://github.com/odoo/odoo/pull/217708)中弃用了`odoo.osv`。
- 在[#193636](https://github.com/odoo/odoo/pull/193636)中弃用了`record._cr`、`record._context`、`record._uid`。

## Odoo Online版本18.4

- 已将`reinit`选项添加到命令行界面，用于重新初始化模块。参见[#206408](https://github.com/odoo/odoo/pull/206408)。
- 可以编写和组合自定义域，用于注入任意SQL。参见[#205208](https://github.com/odoo/odoo/pull/205208)。

## Odoo Online版本18.3

- 在执行`Fields.search`方法之前应用域优化。所有等值判断的处理保持一致：`=`等同于`in`。参见[#191549](https://github.com/odoo/odoo/pull/191549)。
- 通过批量提交通知进度的新cron API。参见[#197781](https://github.com/odoo/odoo/pull/197781)。
- 默认不再加载演示数据。参见[#194585](https://github.com/odoo/odoo/pull/194585)。

## Odoo Online版本18.2

- 已弃用`read_group`，后端用法请改用`_read_group`，格式化公共API请改用`formatted_read_group`。参见[#163300](https://github.com/odoo/odoo/pull/163300)。
- 添加了`@api.private`，用于区分公共Python方法与为RPC调用公开的方法。参见[#195402](https://github.com/odoo/odoo/pull/195402)。
- 用于`odoo`模块的原生命名空间[PEP-420](https://peps.python.org/pep-0420/)。参见[#195664](https://github.com/odoo/odoo/pull/195664)。

## Odoo Online版本18.1

- 用于域操作的新`odoo.domain`和`odoo.Domain` API。参见[#170009](https://github.com/odoo/odoo/pull/170009)。
- 通过[#175783](https://github.com/odoo/odoo/pull/175783)将约束和索引声明为模型属性。
- `json`控制器已重命名为`jsonrpc`。调用方式相同，仅python文件中的`type`发生了变化。参见[#183636](https://github.com/odoo/odoo/pull/183636)。

## Odoo版本18.0

- 按名称搜索现已实现为`_search_display_name`，与其他所有字段相同。参见[#174967](https://github.com/odoo/odoo/pull/174967)。
- 用于检查访问权限和规则的新方法现已将访问权限和规则两者结合：`check_access`、`has_access`和`_filtered_access`。参见[#179148](https://github.com/odoo/odoo/pull/179148)。
- 通过[#174844](https://github.com/odoo/odoo/pull/174844)可从`Environment`获取翻译。

## Odoo Online版本17.4

- 内部运算符`inselect`已移除。替代方案是结合Query或SQL对象使用`in`。[#171371](https://github.com/odoo/odoo/pull/171371)。

## Odoo Online版本17.3

- 通过[#159528](https://github.com/odoo/odoo/pull/159528)，我们现在可以在`read_group`、`_read_group`和域中按日期部分数字分组。

## Odoo Online版本17.2

- 通过[#127353](https://github.com/odoo/odoo/pull/127353)，[`Field`](../orm.md#odoo.fields.Field)的`group_operator`属性已重命名为`aggregator`。
- 通过[#127353](https://github.com/odoo/odoo/pull/127353)，我们现在可以按相关的非存储字段分组／聚合／排序。

## Odoo Online版本17.1

- 方法`_flush_search()`已通过[#144747](https://github.com/odoo/odoo/pull/144747)弃用。字段的刷新现在由[`execute_query()`](../orm.md#odoo.api.Environment.execute_query)完成，并基于由`_search()`和其他构建此类对象的低级ORM方法放入[`SQL`](../orm.md#odoo.tools.SQL)对象中的元数据。这些方法还负责检查SQL对象中使用的字段上的访问权限。

## Odoo版本17.0

- 引入[`SQL`](../orm.md#odoo.tools.SQL)包装对象，使SQL组合更轻松，并能更安全地防范SQL注入。ORM的方法现在在内部使用它。由[#134677](https://github.com/odoo/odoo/pull/134677)引入。

## Odoo Online版本16.4

- 方法`name_get()`已通过[#122085](https://github.com/odoo/odoo/pull/122085)弃用。请改为读取字段`display_name`。

## Odoo Online版本16.3

- 通过[#110737](https://github.com/odoo/odoo/pull/110737)，方法[`_read_group()`](../orm.md#odoo.models.Model._read_group)具有了新签名。

## Odoo Online版本16.2

- 重构搜索和读取方法的实现，以便能够以最少的SQL查询数量结合两者。我们引入了两个利用该结合的新方法[`search_fetch()`](../orm.md#odoo.models.Model.search_fetch)和[`fetch()`](../orm.md#odoo.models.Model.fetch)。更多详细信息可在拉取请求[#112126](https://github.com/odoo/odoo/pull/112126)中找到。

## Odoo版本16.0

- 通过[#97692](https://github.com/odoo/odoo/pull/97692)和[#101115](https://github.com/odoo/odoo/pull/101115)，已翻译字段的翻译以JSONB值存储。代码翻译不再存储到数据库中。它们变为静态，并在需要时从PO文件中提取。
- 通过[#95589](https://github.com/odoo/odoo/pull/95589)，[`search_count()`](../orm.md#odoo.models.Model.search_count)会考虑`limit`参数。它限制要计数的记录数量，在部分结果可接受时提高性能。

## Odoo Online版本15.4

- 通过[#87527](https://github.com/odoo/odoo/pull/87527)，用于刷新到数据库并使缓存失效的新API。已向`odoo.models.Model`和`odoo.api.Environment`添加了新方法，关于每种情况下实际执行的操作不再令人困惑。参见[SQL执行](../orm.md#reference-orm-sql)一节。

## Odoo Online版本15.3

- 对于[`search()`](../orm.md#odoo.models.Model.search)、[`search_count()`](../orm.md#odoo.models.Model.search_count)和`_search()`，参数`args`已重命名为`domain`。[#83687](https://github.com/odoo/odoo/pull/83687)
- [`filtered_domain()`](../orm.md#odoo.models.Model.filtered_domain)保留当前记录集的顺序。[#83687](https://github.com/odoo/odoo/pull/83687)
- [`browse()`](../orm.md#odoo.models.Model.browse)不接受[`str`](https://docs.python.org/3/library/stdtypes.html#str)作为`ids`。[#83687](https://github.com/odoo/odoo/pull/83687)
- 在[`Model`](../orm.md#odoo.models.Model)上的方法`fields_get_keys()`和`get_xml_id()`已弃用。[#83687](https://github.com/odoo/odoo/pull/83687)
- 方法`_mapped_cache()`已移除。[#83687](https://github.com/odoo/odoo/pull/83687)
- 移除[`One2many`](../orm.md#odoo.fields.One2many)和[`Many2many`](../orm.md#odoo.fields.Many2many)的`limit`属性。[#83687](https://github.com/odoo/odoo/pull/83687)

## Odoo Online版本15.2

- 字段上的特定索引类型：通过[#83274](https://github.com/odoo/odoo/pull/83274)和[#83015](https://github.com/odoo/odoo/pull/83015)，开发者现在可以定义PostgreSQL可在字段上使用的索引类型。参见`odoo.fields.Field`的[索引属性](../orm.md#reference-fields)。
- [`Model`](../orm.md#odoo.models.Model)的`_sequence`属性已移除。Odoo让PostgreSQL使用主键的默认序列。[#82727](https://github.com/odoo/odoo/pull/82727)
- 方法`_write()`不会对不存在的记录引发错误。[#82727](https://github.com/odoo/odoo/pull/82727)
- [`Field`](../orm.md#odoo.fields.Field)的`column_format`和`deprecated`属性已移除。[#82727](https://github.com/odoo/odoo/pull/82727)

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/backend/orm/changelog.html
