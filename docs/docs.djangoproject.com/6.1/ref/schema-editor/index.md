---
source_url: https://docs.djangoproject.com/en/6.1/ref/schema-editor/
source_hash: sha256:7f854f11c59cc319071d490754586032253f23155f9f1ca2bf969ec828894fe9
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# `SchemaEditor`

**class BaseDatabaseSchemaEditor[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/backends/base/schema.py#L81)**

Django 的迁移系统分为两部分：一部分负责计算并存储应当运行哪些操作（`django.db.migrations`），另一部分是数据库抽象层，把“创建模型”或“删除字段”这类操作转换为 SQL——这正是 `SchemaEditor` 的工作。

作为使用 Django 的普通开发者，你不太会想直接与 `SchemaEditor` 打交道，但如果你想编写自己的迁移系统，或者有更高级的需求，它比手写 SQL 要好得多。

Django 中的每个数据库后端都提供了自己的 `SchemaEditor` 版本，并且总是可以通过 `connection.schema_editor()` 上下文管理器访问：

```python
with connection.schema_editor() as schema_editor:
    schema_editor.delete_model(MyModel)
```

必须通过上下文管理器来使用它，因为这样才能让它管理事务和延迟 SQL（例如创建 `ForeignKey` 约束）等事项。

它把所有可能的操作都暴露为方法，这些方法应按你希望变更生效的顺序来调用。某些操作或变更类型并非在所有数据库上都可行——例如，MyISAM 不支持外键约束。

如果你正在编写或维护 Django 的第三方数据库后端，则需要提供一个 `SchemaEditor` 实现，才能与 Django 的迁移功能配合工作——不过，只要你的数据库在 SQL 用法和关系设计上比较标准，你应该能够继承 Django 内置的某个 `SchemaEditor` 类，稍作语法调整即可。

## 方法

### `execute()`

**BaseDatabaseSchemaEditor.execute(*sql*, *params=()*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/backends/base/schema.py#L182)**

执行传入的 SQL 语句，如果提供了参数则一并使用。它是对普通数据库游标的包装，允许用户把 SQL 捕获到 `.sql` 文件中。

### `create_model()`

**BaseDatabaseSchemaEditor.create_model(*model*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/backends/base/schema.py#L516)**

为所提供的模型在数据库中新建一张表，并创建它所需的任何唯一约束或索引。

### `delete_model()`

**BaseDatabaseSchemaEditor.delete_model(*model*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/backends/base/schema.py#L551)**

删除该模型在数据库中的表，以及它拥有的任何唯一约束或索引。

### `add_index()`

**BaseDatabaseSchemaEditor.add_index(*model*, *index*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/backends/base/schema.py#L572)**

把 `index` 添加到 `model` 的表中。

### `remove_index()`

**BaseDatabaseSchemaEditor.remove_index(*model*, *index*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/backends/base/schema.py#L583)**

从 `model` 的表中移除 `index`。

### `rename_index()`

**BaseDatabaseSchemaEditor.rename_index(*model*, *old_index*, *new_index*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/backends/base/schema.py#L592)**

把 `model` 表中的 `old_index` 重命名为 `new_index`。

### `add_constraint()`

**BaseDatabaseSchemaEditor.add_constraint(*model*, *constraint*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/backends/base/schema.py#L602)**

把 `constraint` 添加到 `model` 的表中。

### `remove_constraint()`

**BaseDatabaseSchemaEditor.remove_constraint(*model*, *constraint*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/backends/base/schema.py#L610)**

从 `model` 的表中移除 `constraint`。

### `alter_unique_together()`

**BaseDatabaseSchemaEditor.alter_unique_together(*model*, *old_unique_together*, *new_unique_together*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/backends/base/schema.py#L616)**

更改模型的 [`unique_together`](../models/options/index.md#django.db.models.Options.unique_together) 值；这会在模型的表上添加或移除唯一约束，直到它们与新值匹配。

### `alter_index_together()`

**BaseDatabaseSchemaEditor.alter_index_together(*model*, *old_index_together*, *new_index_together*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/backends/base/schema.py#L637)**

更改模型的 `index_together` 值；这会在模型的表上添加或移除索引，直到它们与新值匹配。

### `alter_db_table()`

**BaseDatabaseSchemaEditor.alter_db_table(*model*, *old_db_table*, *new_db_table*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/backends/base/schema.py#L712)**

把模型的表名从 `old_db_table` 重命名为 `new_db_table`。

### `alter_db_table_comment()`

**BaseDatabaseSchemaEditor.alter_db_table_comment(*model*, *old_db_table_comment*, *new_db_table_comment*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/backends/base/schema.py#L739)**

把 `model` 的表注释更改为 `new_db_table_comment`。

### `alter_db_tablespace()`

**BaseDatabaseSchemaEditor.alter_db_tablespace(*model*, *old_db_tablespace*, *new_db_tablespace*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/backends/base/schema.py#L749)**

把模型的表从一个表空间移动到另一个表空间。

### `add_field()`

**BaseDatabaseSchemaEditor.add_field(*model*, *field*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/backends/base/schema.py#L760)**

向模型的表中添加一列（有时是多列）以表示该字段。如果该字段带有 `db_index=True` 或 `unique=True`，这还会添加索引或唯一约束。

如果该字段是未提供 `through` 值的 `ManyToManyField`，它不会创建列，而是创建一张表来表示该关系。如果提供了 `through`，则此操作不做任何事。

如果该字段是 `ForeignKey`，这还会为该列添加外键约束。

### `remove_field()`

**BaseDatabaseSchemaEditor.remove_field(*model*, *field*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/backends/base/schema.py#L849)**

从模型的表中移除表示该字段的列，以及由该字段导致的任何唯一约束、外键约束或索引。

如果该字段是未提供 `through` 值的 ManyToManyField，它将移除为跟踪该关系而创建的表。如果提供了 `through`，则此操作不做任何事。

### `alter_field()`

**BaseDatabaseSchemaEditor.alter_field(*model*, *old_field*, *new_field*, *strict=False*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/backends/base/schema.py#L881)**

把模型上的字段从旧字段转换为新字段。这包括更改列名（[`db_column`](../models/fields/index.md#django.db.models.Field.db_column) 属性）、更改字段类型（如果字段类发生变化）、更改字段的 `NULL` 状态、添加或移除仅属于该字段的唯一约束和索引、更改主键，以及更改 `ForeignKey` 约束的目标。

它最常见的无法完成的转换，是把 `ManyToManyField` 转换为普通 Field 或反过来；Django 在不丢失数据的情况下无法完成这种转换，因此会拒绝执行。此时应分别调用 [`remove_field()`](#django.db.backends.base.schema.BaseDatabaseSchemaEditor.remove_field) 和 [`add_field()`](#django.db.backends.base.schema.BaseDatabaseSchemaEditor.add_field)。

如果数据库具有 `supports_combined_alters`，Django 会尽可能在单次数据库调用中完成多项此类更改；否则，它会为每项更改单独发出 ALTER 语句，但不会对无需更改的地方发出 ALTER。

## 属性

除非另有说明，所有属性都应视为只读。

### `connection`

**SchemaEditor.connection**

到数据库的连接对象。连接的一个有用属性是 `alias`，可用于确定正在访问的数据库名称。

在为[使用多个数据库的迁移](../../howto/writing-migrations/index.md#data-migrations-and-multiple-databases)编写数据迁移时，这很有用。
