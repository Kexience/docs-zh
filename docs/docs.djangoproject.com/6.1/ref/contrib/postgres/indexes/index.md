---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/postgres/indexes/
source_hash: sha256:d7547f7d9daebc083325633f2838f5a2449bceb41dcd0b61ece9a47da5e4234d
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# PostgreSQL 特有的模型索引

以下是可从 `django.contrib.postgres.indexes` 模块获得的 PostgreSQL 特有[索引](../../../models/indexes/index.md)。

## `BloomIndex`

**class BloomIndex(**expressions*, *length=None*, *columns=()*, ***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/indexes.py#L46)**

创建一个 [bloom](https://www.postgresql.org/docs/current/bloom.html) 索引。

要使用这个索引访问方法，你需要在 PostgreSQL 上激活 [bloom](https://www.postgresql.org/docs/current/bloom.html) 扩展。可以使用 [`BloomExtension`](../operations/index.md#django.contrib.postgres.operations.BloomExtension) 迁移操作安装它。

向 `length` 参数提供一个 1 到 4096 之间的整数位数，以指定每个索引项的长度。PostgreSQL 的默认值是 80。

`columns` 参数接受一个最多 32 个值的元组或列表，这些值是从 1 到 4095 的整数位数。

## `BrinIndex`

**class BrinIndex(**expressions*, *autosummarize=None*, *pages_per_range=None*, ***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/indexes.py#L87)**

创建一个 [BRIN 索引](https://www.postgresql.org/docs/current/brin.html)。

把 `autosummarize` 参数设为 `True`，以启用由 autovacuum 执行的[自动摘要](https://www.postgresql.org/docs/current/brin.html#BRIN-OPERATION)。

`pages_per_range` 参数接受一个正整数。

## `BTreeIndex`

**class BTreeIndex(**expressions*, *fillfactor=None*, *deduplicate_items=None*, ***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/indexes.py#L118)**

创建一个 B-Tree 索引。

向 [fillfactor](https://www.postgresql.org/docs/current/sql-createindex.html#SQL-CREATEINDEX-STORAGE-PARAMETERS) 参数提供一个 10 到 100 之间的整数值，以调节索引页的填充程度。PostgreSQL 的默认值是 90。

向 [deduplicate_items](https://www.postgresql.org/docs/current/btree.html#BTREE-DEDUPLICATION) 参数提供一个布尔值，以控制是否启用去重。PostgreSQL 默认启用去重。

## `GinIndex`

**class GinIndex(**expressions*, *fastupdate=None*, *gin_pending_list_limit=None*, ***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/indexes.py#L145)**

创建一个 [gin 索引](https://www.postgresql.org/docs/current/gin.html)。

要在不在[内置运算符类](https://www.postgresql.org/docs/current/gin.html#GIN-BUILTIN-OPCLASSES)之列的数据类型上使用这个索引，你需要在 PostgreSQL 上激活 [btree_gin 扩展](https://www.postgresql.org/docs/current/btree-gin.html)。可以使用 [`BtreeGinExtension`](../operations/index.md#django.contrib.postgres.operations.BtreeGinExtension) 迁移操作安装它。

把 `fastupdate` 参数设为 `False`，以禁用 PostgreSQL 默认启用的 [GIN 快速更新技术](https://www.postgresql.org/docs/current/gin.html#GIN-FAST-UPDATE)。

向 [gin_pending_list_limit](https://www.postgresql.org/docs/current/runtime-config-client.html#GUC-GIN-PENDING-LIST-LIMIT) 参数提供一个以 KB 为单位的整数，以调节启用 `fastupdate` 时使用的 GIN 待处理列表的最大大小。

## `GistIndex`

**class GistIndex(**expressions*, *buffering=None*, *fillfactor=None*, ***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/indexes.py#L174)**

创建一个 [GiST 索引](https://www.postgresql.org/docs/current/gist.html)。这些索引会自动创建在带 [`spatial_index=True`](../../gis/model-api/index.md#django.contrib.gis.db.models.BaseSpatialField.spatial_index) 的空间字段上。它们对其他类型也有用，例如 [`HStoreField`](../fields/index.md#django.contrib.postgres.fields.HStoreField) 或[范围字段](../fields/index.md#range-fields)。

要在不在内置 [gist 运算符类](https://www.postgresql.org/docs/current/gist.html#GIST-BUILTIN-OPCLASSES)之列的数据类型上使用这个索引，你需要在 PostgreSQL 上激活 [btree_gist 扩展](https://www.postgresql.org/docs/current/btree-gist.html)。可以使用 [`BtreeGistExtension`](../operations/index.md#django.contrib.postgres.operations.BtreeGistExtension) 迁移操作安装它。

把 `buffering` 参数设为 `True` 或 `False`，以手动启用或禁用索引的[缓冲构建](https://www.postgresql.org/docs/current/gist.html#GIST-BUFFERING-BUILD)。

向 [fillfactor](https://www.postgresql.org/docs/current/sql-createindex.html#SQL-CREATEINDEX-STORAGE-PARAMETERS) 参数提供一个 10 到 100 之间的整数值，以调节索引页的填充程度。PostgreSQL 的默认值是 90。

## `HashIndex`

**class HashIndex(**expressions*, *fillfactor=None*, ***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/indexes.py#L199)**

创建一个哈希索引。

向 [fillfactor](https://www.postgresql.org/docs/current/sql-createindex.html#SQL-CREATEINDEX-STORAGE-PARAMETERS) 参数提供一个 10 到 100 之间的整数值，以调节索引页的填充程度。PostgreSQL 的默认值是 90。

## `SpGistIndex`

**class SpGistIndex(**expressions*, *fillfactor=None*, ***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/indexes.py#L219)**

创建一个 [SP-GiST 索引](https://www.postgresql.org/docs/current/spgist.html)。

向 [fillfactor](https://www.postgresql.org/docs/current/sql-createindex.html#SQL-CREATEINDEX-STORAGE-PARAMETERS) 参数提供一个 10 到 100 之间的整数值，以调节索引页的填充程度。PostgreSQL 的默认值是 90。

## `OpClass()` 表达式

**class OpClass(*expression*, *name*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/indexes.py#L239)**

`OpClass()` 表达式表示带自定义[运算符类](https://www.postgresql.org/docs/current/indexes-opclass.html)的 `expression`，可用于定义函数索引、函数唯一约束或排他约束。要使用它，你需要在 [`INSTALLED_APPS`](../../../settings/index.md#std-setting-INSTALLED_APPS) 中添加 `'django.contrib.postgres'`。把 `name` 参数设为[运算符类](https://www.postgresql.org/docs/current/indexes-opclass.html)的名称。

例如：

```python
Index(
    OpClass(Lower("username"), name="varchar_pattern_ops"),
    name="lower_username_idx",
)
```

会使用 `varchar_pattern_ops` 在 `Lower('username')` 上创建一个索引。

```python
UniqueConstraint(
    OpClass(Upper("description"), name="text_pattern_ops"),
    name="upper_description_unique",
)
```

会使用 `text_pattern_ops` 在 `Upper('description')` 上创建一个唯一约束。

```python
ExclusionConstraint(
    name="exclude_overlapping_ops",
    expressions=[
        (OpClass("circle", name="circle_ops"), RangeOperators.OVERLAPS),
    ],
)
```

会使用 `circle_ops` 在 `circle` 上创建一个排他约束。
