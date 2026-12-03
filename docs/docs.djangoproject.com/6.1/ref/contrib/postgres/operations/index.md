---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/postgres/operations/
source_hash: sha256:b691d076d32cb2f9b77c87d41eb9d6e5877184bc21386218d997a0833cc68354
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 数据库迁移操作

所有这些[操作](../../../migration-operations/index.md)都可从 `django.contrib.postgres.operations` 模块获得。

## 使用迁移创建扩展

你可以使用迁移文件在数据库中创建 PostgreSQL 扩展。这个示例创建 hstore 扩展，但同样的原则适用于其他扩展。

在涉及 [`HStoreField`](../fields/index.md#django.contrib.postgres.fields.HStoreField) 的第一个 `CreateModel` 或 `AddField` 操作之前，通过添加一个带有 [`HStoreExtension`](#django.contrib.postgres.operations.HStoreExtension) 操作的迁移，在 PostgreSQL 中设置好 hstore 扩展。例如：

```python
from django.contrib.postgres.operations import HStoreExtension

class Migration(migrations.Migration):
    ...

    operations = [HStoreExtension(), ...]
```

如果扩展已存在，该操作会跳过添加。

对大多数扩展来说，这要求数据库用户具有超级用户权限。如果 Django 的数据库用户没有相应的权限，你就必须用一个具备该权限的用户在 Django 迁移之外创建扩展。在这种情况下，连接到你的 Django 数据库并执行查询 `CREATE EXTENSION IF NOT EXISTS hstore;`。

## `CreateExtension`

**class CreateExtension(*name*, *hints=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/operations.py#L12)**

一个安装 PostgreSQL 扩展的 `Operation` 子类。对于常见的扩展，请使用下面更具体的子类之一。

**name**

这是必需参数。要安装的扩展的名称。

**hints**

Django 6.0 中的新功能。

可选的 `hints` 参数会作为 `**hints` 传给数据库路由的 [`allow_migrate()`](../../../../topics/db/multi-db/index.md#allow_migrate) 方法，以帮助它们[做出路由决策](../../../../topics/db/multi-db/index.md#topics-db-multi-db-hints)。

## `BloomExtension`

**class BloomExtension(*hints=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/operations.py#L74)**

安装 `bloom` 扩展。

**hints**

Django 6.0 中的新功能。

可选的 `hints` 参数会作为 `**hints` 传给数据库路由的 [`allow_migrate()`](../../../../topics/db/multi-db/index.md#allow_migrate) 方法，以帮助它们[做出路由决策](../../../../topics/db/multi-db/index.md#topics-db-multi-db-hints)。

## `BtreeGinExtension`

**class BtreeGinExtension(*hints=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/operations.py#L79)**

安装 `btree_gin` 扩展。

**hints**

Django 6.0 中的新功能。

可选的 `hints` 参数会作为 `**hints` 传给数据库路由的 [`allow_migrate()`](../../../../topics/db/multi-db/index.md#allow_migrate) 方法，以帮助它们[做出路由决策](../../../../topics/db/multi-db/index.md#topics-db-multi-db-hints)。

## `BtreeGistExtension`

**class BtreeGistExtension(*hints=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/operations.py#L84)**

安装 `btree_gist` 扩展。

**hints**

Django 6.0 中的新功能。

可选的 `hints` 参数会作为 `**hints` 传给数据库路由的 [`allow_migrate()`](../../../../topics/db/multi-db/index.md#allow_migrate) 方法，以帮助它们[做出路由决策](../../../../topics/db/multi-db/index.md#topics-db-multi-db-hints)。

## `CITextExtension`

**class CITextExtension(*hints=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/operations.py#L89)**

安装 `citext` 扩展。

**hints**

Django 6.0 中的新功能。

可选的 `hints` 参数会作为 `**hints` 传给数据库路由的 [`allow_migrate()`](../../../../topics/db/multi-db/index.md#allow_migrate) 方法，以帮助它们[做出路由决策](../../../../topics/db/multi-db/index.md#topics-db-multi-db-hints)。

## `CryptoExtension`

**class CryptoExtension(*hints=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/operations.py#L94)**

安装 `pgcrypto` 扩展。

**hints**

Django 6.0 中的新功能。

可选的 `hints` 参数会作为 `**hints` 传给数据库路由的 [`allow_migrate()`](../../../../topics/db/multi-db/index.md#allow_migrate) 方法，以帮助它们[做出路由决策](../../../../topics/db/multi-db/index.md#topics-db-multi-db-hints)。

## `HStoreExtension`

**class HStoreExtension(*hints=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/operations.py#L99)**

安装 `hstore` 扩展，并设置连接以解释 hstore 数据，以便在后续迁移中使用。

**hints**

Django 6.0 中的新功能。

可选的 `hints` 参数会作为 `**hints` 传给数据库路由的 [`allow_migrate()`](../../../../topics/db/multi-db/index.md#allow_migrate) 方法，以帮助它们[做出路由决策](../../../../topics/db/multi-db/index.md#topics-db-multi-db-hints)。

## `TrigramExtension`

**class TrigramExtension(*hints=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/operations.py#L104)**

安装 `pg_trgm` 扩展。

**hints**

Django 6.0 中的新功能。

可选的 `hints` 参数会作为 `**hints` 传给数据库路由的 [`allow_migrate()`](../../../../topics/db/multi-db/index.md#allow_migrate) 方法，以帮助它们[做出路由决策](../../../../topics/db/multi-db/index.md#topics-db-multi-db-hints)。

## `UnaccentExtension`

**class UnaccentExtension(*hints=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/operations.py#L109)**

安装 `unaccent` 扩展。

**hints**

Django 6.0 中的新功能。

可选的 `hints` 参数会作为 `**hints` 传给数据库路由的 [`allow_migrate()`](../../../../topics/db/multi-db/index.md#allow_migrate) 方法，以帮助它们[做出路由决策](../../../../topics/db/multi-db/index.md#topics-db-multi-db-hints)。

## 使用迁移管理排序规则

如果你需要用操作系统提供、但 PostgreSQL 没有的某种特定排序规则来过滤或排序某列，你可以使用迁移文件在数据库中管理排序规则。随后这些排序规则就可以用于 [`CharField`](../../../models/fields/index.md#django.db.models.CharField)、[`TextField`](../../../models/fields/index.md#django.db.models.TextField) 及其子类上的 `db_collation` 参数。

例如，为德语电话簿排序创建一个排序规则：

```python
from django.contrib.postgres.operations import CreateCollation

class Migration(migrations.Migration):
    ...

    operations = [
        CreateCollation(
            "case_insensitive",
            provider="icu",
            locale="und-u-ks-level2",
            deterministic=False,
        ),
        ...,
    ]
```

**class CreateCollation(*name*, *locale*, ***, *provider='libc'*, *deterministic=True*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/operations.py#L219)**

用给定的 `name`、`locale` 和 `provider` 创建一个排序规则。

把 `deterministic` 参数设为 `False` 可创建非确定性排序规则，例如用于不区分大小写的过滤。

**class RemoveCollation(*name*, *locale*, ***, *provider='libc'*, *deterministic=True*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/operations.py#L249)**

移除名为 `name` 的排序规则。

反转执行时，这会用提供的 `locale`、`provider` 和 `deterministic` 参数创建一个排序规则。因此，`locale` 是让该操作可逆所必需的。

## 并发索引操作

PostgreSQL 支持 `CREATE INDEX` 和 `DROP INDEX` 语句的 `CONCURRENTLY` 选项，可以在不阻塞写入的情况下添加和移除索引。这个选项对于在运行中的生产数据库中添加或移除索引很有用。

**class AddIndexConcurrently(*model_name*, *index*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/operations.py#L123)**

类似 [`AddIndex`](../../../migration-operations/index.md#django.db.migrations.operations.AddIndex)，但使用 `CONCURRENTLY` 选项创建索引。使用这个选项时有几点注意事项需要留意，见 [PostgreSQL 关于并发构建索引的文档](https://www.postgresql.org/docs/current/sql-createindex.html#SQL-CREATEINDEX-CONCURRENTLY)。

**class RemoveIndexConcurrently(*model_name*, *name*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/operations.py#L149)**

类似 [`RemoveIndex`](../../../migration-operations/index.md#django.db.migrations.operations.RemoveIndex)，但使用 `CONCURRENTLY` 选项移除索引。使用这个选项时有几点注意事项需要留意，见 [PostgreSQL 文档](https://www.postgresql.org/docs/current/sql-dropindex.html)。

> **注意**
>
> 事务内不支持 `CONCURRENTLY` 选项（见[非原子迁移](../../../../howto/writing-migrations/index.md#non-atomic-migrations)）。

## 添加约束但不强制执行验证

PostgreSQL 支持 `ADD CONSTRAINT` 语句的 `NOT VALID` 选项，用于在不验证已有行的前提下添加检查约束。如果你想跳过可能相当耗时的全表扫描（用于验证所有已有行都满足该约束），这个选项很有用。

要在之后的某个时间点验证以 `NOT VALID` 选项创建的检查约束，请使用 [`ValidateConstraint`](#django.contrib.postgres.operations.ValidateConstraint) 操作。

更多细节见 [PostgreSQL 文档](https://www.postgresql.org/docs/current/sql-altertable.html#SQL-ALTERTABLE-NOTES)。

**class AddConstraintNotValid(*model_name*, *constraint*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/operations.py#L274)**

类似 [`AddConstraint`](../../../migration-operations/index.md#django.db.migrations.operations.AddConstraint)，但避免对已有行验证该约束。

**class ValidateConstraint(*model_name*, *name*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/operations.py#L310)**

扫描整张表并在已有行上验证给定的检查约束。

> **注意**
>
> `AddConstraintNotValid` 和 `ValidateConstraint` 操作应在两个独立的迁移中执行。在同一个原子迁移中执行这两个操作，效果与 [`AddConstraint`](../../../migration-operations/index.md#django.db.migrations.operations.AddConstraint) 相同；而在单个非原子迁移中执行，如果 `ValidateConstraint` 操作失败，可能会让数据库处于不一致状态。
