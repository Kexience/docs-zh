---
source_url: https://docs.djangoproject.com/en/6.1/topics/db/tablespaces/
source_hash: sha256:2824a90c6c56e7627bbdfe3124f60e539378e951594be78103adb5b5cfb04ede
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 表空间

在数据库系统中优化性能的一种常见范式，是使用[表空间](https://en.wikipedia.org/wiki/Tablespace)来组织磁盘布局。

> **警告**
>
> Django 不会为你创建表空间。关于创建和管理表空间的细节，请参阅你所使用数据库引擎的文档。

## 为表声明表空间

可以在模型的 `class Meta` 中提供 [`db_tablespace`](https://docs.djangoproject.com/en/6.1/ref/models/options/#django.db.models.Options.db_tablespace) 选项，为模型生成的表指定表空间。该选项也会影响为模型中的 [`ManyToManyField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ManyToManyField) 自动创建的表。

你可以使用 [`DEFAULT_TABLESPACE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEFAULT_TABLESPACE) 配置为 [`db_tablespace`](https://docs.djangoproject.com/en/6.1/ref/models/options/#django.db.models.Options.db_tablespace) 指定默认值。这对于为 Django 内置应用以及你无法控制其代码的其他应用设置表空间很有用。

## 为索引声明表空间

你可以把 [`db_tablespace`](https://docs.djangoproject.com/en/6.1/ref/models/indexes/#django.db.models.Index.db_tablespace) 选项传给 `Index` 构造函数，以指定索引所使用的表空间名称。对于单字段索引，你可以把 [`db_tablespace`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.db_tablespace) 选项传给 `Field` 构造函数，为字段的列索引指定一个备用表空间。如果该列没有索引，此选项会被忽略。

你可以使用 [`DEFAULT_INDEX_TABLESPACE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEFAULT_INDEX_TABLESPACE) 配置为 [`db_tablespace`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.db_tablespace) 指定默认值。

如果没有指定 [`db_tablespace`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.db_tablespace)，并且你也没有设置 [`DEFAULT_INDEX_TABLESPACE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEFAULT_INDEX_TABLESPACE)，那么索引会创建在表所在的同一个表空间中。

## 一个例子

```python
class TablespaceExample(models.Model):
    name = models.CharField(max_length=30, db_index=True, db_tablespace="indexes")
    data = models.CharField(max_length=255, db_index=True)
    shortcut = models.CharField(max_length=7)
    edges = models.ManyToManyField(to="self", db_tablespace="indexes")

    class Meta:
        db_tablespace = "tables"
        indexes = [models.Index(fields=["shortcut"], db_tablespace="other_indexes")]
```

在这个例子中，由 `TablespaceExample` 模型生成的表（即模型表和中间表）会存储在 `tables` 表空间中。name 字段的索引以及多对多表上的索引会存储在 `indexes` 表空间中。`data` 字段也会生成一个索引，但没有为它指定表空间，因此默认会存储在该模型的表空间 `tables` 中。`shortcut` 字段的索引会存储在 `other_indexes` 表空间中。

## 数据库支持

PostgreSQL 和 Oracle 支持表空间。SQLite、MariaDB 和 MySQL 不支持。

当你使用不支持表空间的后端时，Django 会忽略所有与表空间相关的选项。
