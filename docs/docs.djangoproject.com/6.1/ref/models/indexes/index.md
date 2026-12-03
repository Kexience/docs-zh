---
source_url: https://docs.djangoproject.com/en/6.1/ref/models/indexes/
source_hash: sha256:9e5eeb2a782e4f9a38167cce22f753011243a44256c0b3277a1ad517073926ec
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 模型索引参考

索引类简化了数据库索引的创建。可以使用 [`Meta.indexes`](../options/index.md#django.db.models.Options.indexes) 选项添加它们。本文档说明了 [`Index`](#django.db.models.Index) 的 API 参考，其中包括[索引选项](#index-options)。

> **引用内置索引**
>
> 索引定义在 `django.db.models.indexes` 中，但为了方便，它们会被导入到 [`django.db.models`](../../../topics/db/models/index.md#module-django.db.models) 中。标准约定是使用 `from django.db import models`，并将索引称为 `models.<IndexClass>`。

## `Index` 选项

**class Index(**expressions*, *fields=()*, *name=None*, *db_tablespace=None*, *opclasses=()*, *condition=None*, *include=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/indexes.py#L14)**

在数据库中创建一个索引（B-Tree）。

### `expressions`

**Index.expressions**

位置参数 `*expressions` 允许在表达式和数据库函数上创建函数索引。

例如：

```python
Index(Lower("title").desc(), "pub_date", name="lower_title_date_idx")
```

会针对 `title` 字段的小写值（降序）和 `pub_date` 字段（默认的升序）创建一个索引。

另一个例子：

```python
Index(F("height") * F("weight"), Round("weight"), name="calc_idx")
```

会针对 `height` 与 `weight` 字段相乘的结果以及四舍五入到最近整数的 `weight` 创建一个索引。

使用 `*expressions` 时必须提供 [`Index.name`](#django.db.models.Index.name)。

> **Oracle 上的限制**
>
> Oracle 要求索引中引用的函数被标记为 `DETERMINISTIC`。Django 不会验证这一点，但 Oracle 会报错。这意味着 [`Random()`](../database-functions/index.md#django.db.models.functions.Random) 之类的函数不被接受。

> **PostgreSQL 上的限制**
>
> PostgreSQL 要求索引中引用的函数和运算符被标记为 `IMMUTABLE`。Django 不会验证这一点，但 PostgreSQL 会报错。这意味着 [`Concat()`](../database-functions/index.md#django.db.models.functions.Concat) 之类的函数不被接受。

> **MariaDB**
>
> MariaDB 不支持函数索引，会忽略它们。

### `fields`

**Index.fields**

希望建立索引的字段名称的列表或元组。

默认情况下，索引按每列的升序创建。要为某列定义降序索引，请在字段名之前加连字符。

例如 `Index(fields=['headline', '-pub_date'])` 会创建带有 `(headline, pub_date DESC)` 的 SQL。

### `name`

**Index.name**

索引的名称。如果没有提供 `name`，Django 将自动生成一个名称。为了与不同的数据库兼容，索引名不能长于 30 个字符，并且不应以数字（0-9）或下划线（_）开头。

> **抽象基类中的部分索引**
>
> 你必须始终为索引指定唯一的名称。因此，通常不能在抽象基类上指定部分索引，因为 [`Meta.indexes`](../options/index.md#django.db.models.Options.indexes) 选项会被子类继承，每次属性的值（包括 `name`）都完全相同。为避免名称冲突，名称的一部分可以包含 `'%(app_label)s'` 和 `'%(class)s'`，它们分别会被替换为具体模型的应用标签（小写）和类名。例如 `Index(fields=['title'],
> name='%(app_label)s_%(class)s_title_index')`。

### `db_tablespace`

**Index.db_tablespace**

用于该索引的[数据库表空间](../../../topics/db/tablespaces/index.md)名称。对于单字段索引，如果没有提供 `db_tablespace`，索引会在该字段的 `db_tablespace` 中创建。

如果没有指定 [`Field.db_tablespace`](../fields/index.md#django.db.models.Field.db_tablespace)（或者索引使用了多个字段），索引会在模型 `class Meta` 内 [`db_tablespace`](../options/index.md#django.db.models.Options.db_tablespace) 选项指定的表空间中创建。如果这两个表空间都没有设置，索引会与表在同一个表空间中创建。

> **另请参见**
>
> 关于 PostgreSQL 特定索引的列表，参见 [`django.contrib.postgres.indexes`](../../contrib/postgres/indexes/index.md#module-django.contrib.postgres.indexes)。

### `opclasses`

**Index.opclasses**

用于该索引的 [PostgreSQL 运算符类](https://www.postgresql.org/docs/current/indexes-opclass.html)名称。如果你需要自定义运算符类，必须为索引中的每个字段提供一个。

例如，`GinIndex(name='json_index', fields=['jsonfield'],
opclasses=['jsonb_path_ops'])` 使用 `jsonb_path_ops` 在 `jsonfield` 上创建一个 gin 索引。

对于 PostgreSQL 以外的数据库，`opclasses` 会被忽略。

使用 `opclasses` 时必须提供 [`Index.name`](#django.db.models.Index.name)。

### `condition`

**Index.condition**

如果表非常大，而你的查询大多针对某一子集的行，那么把索引限制在该子集上可能有用。请以 [`Q`](../querysets/index.md#django.db.models.Q) 的形式指定条件。例如，`condition=Q(pages__gt=400)` 会为页数超过 400 的记录建立索引。

使用 `condition` 时必须提供 [`Index.name`](#django.db.models.Index.name)。

> **PostgreSQL 上的限制**
>
> PostgreSQL 要求条件中引用的函数被标记为 IMMUTABLE。Django 不会验证这一点，但 PostgreSQL 会报错。这意味着 [日期函数](../database-functions/index.md#date-functions) 和 [`Concat`](../database-functions/index.md#django.db.models.functions.Concat) 之类的函数不被接受。如果你把日期存储在 [`DateTimeField`](../fields/index.md#django.db.models.DateTimeField) 中，与 [`datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime) 对象比较时可能需要提供 `tzinfo` 参数，因为否则由于 Django 为[查找](../querysets/index.md#field-lookups)所做的类型转换，该比较可能导致函数变成可变的。

> **SQLite 上的限制**
>
> SQLite 对如何构造部分索引[施加了限制](https://www.sqlite.org/partialindex.html)。

> **Oracle**
>
> Oracle 不支持部分索引。作为替代，可以通过将函数索引与 [`Case`](../conditional-expressions/index.md#django.db.models.expressions.Case) 表达式结合来模拟部分索引。

> **MySQL 和 MariaDB**
>
> 在 MySQL 和 MariaDB 上会忽略 `condition` 参数，因为两者都不支持条件索引。

### `include`

**Index.include**

要作为非键列包含在覆盖索引中的字段名称的列表或元组。这允许对只选择被包含字段（[`include`](#django.db.models.Index.include)）并且只按被索引字段（[`fields`](#django.db.models.Index.fields)）过滤的查询使用仅索引扫描。

例如：

```python
Index(name="covering_index", fields=["headline"], include=["pub_date"])
```

将允许按 `headline` 过滤、同时选择 `pub_date`，并且只从索引中取回数据。

使用 `include` 产生的索引比使用多列索引更小，但缺点是：非键列不能用于排序或过滤。

对于 PostgreSQL 以外的数据库，`include` 会被忽略。

使用 `include` 时必须提供 [`Index.name`](#django.db.models.Index.name)。

关于[覆盖索引](https://www.postgresql.org/docs/current/indexes-index-only-scans.html)的更多细节，参见 PostgreSQL 文档。

> **PostgreSQL 特定索引**
>
> 除了 B-Tree 索引之外（通过 [`Index`](#django.db.models.Index)），PostgreSQL 还支持 [`GistIndex`](../../contrib/postgres/indexes/index.md#django.contrib.postgres.indexes.GistIndex) 和 [`SpGistIndex`](../../contrib/postgres/indexes/index.md#django.contrib.postgres.indexes.SpGistIndex) 索引。
