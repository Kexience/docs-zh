---
source_url: https://docs.djangoproject.com/en/6.1/ref/models/constraints/
source_hash: sha256:7922b6e8e4cfe61874a2071f23ad746cabe7926f08d76b70459effc1dd5a0ab1
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 约束参考

此模块中定义的类用于创建数据库约束。它们被添加到模型的 [`Meta.constraints`](../options/index.md#django.db.models.Options.constraints) 选项中。

> **引用内置约束**
>
> 约束定义在 `django.db.models.constraints` 中，但为了方便它们也被导入到 [`django.db.models`](../../../topics/db/models/index.md#module-django.db.models)。标准惯例是使用 `from django.db import models`，并以 `models.<Foo>Constraint` 的形式引用这些约束。

> **抽象基类中的约束**
>
> 你必须始终为约束指定唯一的名称。因此，你通常不能把约束定义在抽象基类上，因为 [`Meta.constraints`](../options/index.md#django.db.models.Options.constraints) 选项会被子类继承，而每次继承时各属性（包括 `name`）的值完全相同。为绕开名称冲突，名称的一部分可以包含 `'%(app_label)s'` 和 `'%(class)s'`，它们会分别被具体模型的小写应用标签和类名替换。例如：
>
> ```python
> CheckConstraint(condition=Q(age__gte=18), name="%(app_label)s_%(class)s_is_adult")
> ```

> **约束的验证**
>
> 约束在[模型验证](../instances/index.md#validating-objects)期间被检查。

## `BaseConstraint`

**class BaseConstraint(**name*, *violation_error_code=None*, *violation_error_message=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/constraints.py#L21)**

所有约束的基类。子类必须实现 `constraint_sql()`、`create_sql()`、`remove_sql()` 和 `validate()` 方法。

所有约束都有以下共同参数：

### `name`

**BaseConstraint.name**

约束的名称。你必须始终为约束指定唯一的名称。

### `violation_error_code`

**BaseConstraint.violation_error_code**

在[模型验证](../instances/index.md#validating-objects)期间抛出 `ValidationError` 时使用的错误代码。默认为 `None`。

### `violation_error_message`

**BaseConstraint.violation_error_message**

在[模型验证](../instances/index.md#validating-objects)期间抛出 `ValidationError` 时使用的错误消息。默认为 `"Constraint “%(name)s” is violated."`。

### `validate()`

**BaseConstraint.validate(*model*, *instance*, *exclude=None*, *using=DEFAULT_DB_ALIAS*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/constraints.py#L68)**

验证定义在 `model` 上的约束在 `instance` 上是否被遵守。这会在数据库上执行一次查询，以确保约束被遵守。如果验证该约束需要 `exclude` 列表中的字段，则该约束会被忽略。

如果约束被违反，则抛出 `ValidationError`。

此方法必须由子类实现。

## `CheckConstraint`

**class CheckConstraint(***, *condition*, *name*, *violation_error_code=None*, *violation_error_message=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/constraints.py#L135)**

在数据库中创建一个检查约束。

### `condition`

**CheckConstraint.condition**

一个 [`Q`](../querysets/index.md#django.db.models.Q) 对象或布尔 [`Expression`](../expressions/index.md#django.db.models.Expression)，用于指定你希望该约束强制执行的条件检查。

例如：

```python
CheckConstraint(condition=Q(age__gte=18), name="age_gte_18")
```

确保 age 字段永远不会小于 18。

> **表达式顺序**
>
> `Q` 参数的顺序不一定被保留，但 `Q` 表达式本身的顺序会被保留。对于出于性能原因而保留检查约束表达式顺序的数据库，这可能很重要。例如，如果顺序重要，请使用以下格式：
>
> ```python
> CheckConstraint(
>     condition=Q(age__gte=18) & Q(expensive_check=condition),
>     name="age_gte_18_and_others",
> )
> ```

> **Oracle < 23c**
>
> 在 Oracle < 23c 上，对可空字段的检查必须包含一个允许 `NULL` 值的条件，才能让 [`validate()`](#django.db.models.BaseConstraint.validate) 的行为与检查约束验证一致。例如，如果 `age` 是可空字段：
>
> ```python
> CheckConstraint(condition=Q(age__gte=18) | Q(age__isnull=True), name="age_gte_18")
> ```

## `UniqueConstraint`

**class UniqueConstraint(**expressions*, *fields=()*, *name*, *condition=None*, *deferrable=None*, *include=None*, *opclasses=()*, *nulls_distinct=None*, *violation_error_code=None*, *violation_error_message=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/constraints.py#L269)**

在数据库中创建唯一性保证，具体通过唯一约束还是唯一索引强制执行，取决于所使用的选项。

> **约束与索引实现**
>
> 只设置 [`UniqueConstraint.fields`](#django.db.models.UniqueConstraint.fields) 会创建一个真正的数据库约束（`ADD CONSTRAINT ... UNIQUE`）。如果指定 [`UniqueConstraint.expressions`](#django.db.models.UniqueConstraint.expressions)、[`UniqueConstraint.opclasses`](#django.db.models.UniqueConstraint.opclasses)、[`UniqueConstraint.condition`](#django.db.models.UniqueConstraint.condition) 或 [`UniqueConstraint.include`](#django.db.models.UniqueConstraint.include) 中的任何一个，则会改为创建一个唯一索引（`CREATE UNIQUE INDEX`）。
>
> 在本文档中，“唯一约束”一词在两种情况下都用来表示由数据库强制执行的唯一性保证。

### `expressions`

**UniqueConstraint.expressions**

位置参数 `*expressions` 允许在表达式和数据库函数上创建函数式唯一约束。

例如：

```python
UniqueConstraint(Lower("name").desc(), "category", name="unique_lower_name_category")
```

为 `name` 字段的小写值（降序）和 `category` 字段（默认升序）创建一个唯一约束。

函数式唯一约束与 [`Index.expressions`](../indexes/index.md#django.db.models.Index.expressions) 有相同的数据库限制。

### `fields`

**UniqueConstraint.fields**

一个字段名列表，用于指定你希望该约束强制执行的唯一列集合。

例如：

```python
UniqueConstraint(fields=["room", "date"], name="unique_booking")
```

确保每个房间在每个日期只能被预订一次。

### `condition`

**UniqueConstraint.condition**

一个 [`Q`](../querysets/index.md#django.db.models.Q) 对象，用于指定你希望该约束强制执行的条件。

例如：

```python
UniqueConstraint(fields=["user"], condition=Q(status="DRAFT"), name="unique_draft_user")
```

确保每个用户只有一个草稿。

这些条件与 [`Index.condition`](../indexes/index.md#django.db.models.Index.condition) 有相同的数据库限制。

### `deferrable`

**UniqueConstraint.deferrable**

设置此参数可创建可延迟的唯一约束。接受的值为 `Deferrable.DEFERRED` 或 `Deferrable.IMMEDIATE`。例如：

```python
from django.db.models import Deferrable, UniqueConstraint

UniqueConstraint(
    name="unique_order",
    fields=["order"],
    deferrable=Deferrable.DEFERRED,
)
```

默认情况下，约束不会被延迟。延迟约束要到事务结束时才会被强制执行。立即约束会在每条命令之后立即被强制执行。

带有 [`condition`](#django.db.models.UniqueConstraint.condition)、[`include`](#django.db.models.UniqueConstraint.include)、[`opclasses`](#django.db.models.UniqueConstraint.opclasses) 或 [`expressions`](#django.db.models.UniqueConstraint.expressions) 的唯一约束可能被实现为唯一索引而不是唯一约束。在这种情况下，不能设置 `deferrable`。

> **MySQL、MariaDB 和 SQLite**
>
> 在 MySQL、MariaDB 和 SQLite 上，可延迟的唯一约束会被忽略，因为它们不支持这些约束。

> **警告**
>
> 延迟的唯一约束可能导致[性能损失](https://www.postgresql.org/docs/current/sql-createtable.html#id-1.9.3.85.9.4)。

### `include`

**UniqueConstraint.include**

一个字段名列表或元组，这些字段名将作为非键列包含在覆盖唯一索引中。这使那些只选取被包含字段（[`include`](#django.db.models.UniqueConstraint.include)）并仅按唯一字段（[`fields`](#django.db.models.UniqueConstraint.fields)）过滤的查询能够使用索引-only 扫描。

例如：

```python
UniqueConstraint(name="unique_booking", fields=["room", "date"], include=["full_name"])
```

将允许按 `room` 和 `date` 过滤，同时也选取 `full_name`，而数据只从索引中获取。

在除 PostgreSQL 之外的数据库上，带非键列的唯一约束会被忽略。

非键列与 [`Index.include`](../indexes/index.md#django.db.models.Index.include) 有相同的数据库限制。

### `opclasses`

**UniqueConstraint.opclasses**

用于此唯一索引的 [PostgreSQL 运算符类](https://www.postgresql.org/docs/current/indexes-opclass.html)的名称。如果你需要自定义运算符类，必须为索引中的每个字段各提供一个。

例如：

```python
UniqueConstraint(
    name="unique_username", fields=["username"], opclasses=["varchar_pattern_ops"]
)
```

使用 `varchar_pattern_ops` 在 `username` 上创建一个唯一索引。

在除 PostgreSQL 之外的数据库上，`opclasses` 会被忽略。

### `nulls_distinct`

**UniqueConstraint.nulls_distinct**

被该唯一约束涵盖的、包含 `NULL` 值的行是否应被视为彼此不同。默认值是 `None`，即使用数据库默认值，在大多数后端上为 `True`。

例如：

```python
UniqueConstraint(name="ordering", fields=["ordering"], nulls_distinct=False)
```

创建一个唯一约束，只允许一行在 `ordering` 列中存储 `NULL` 值。

在除 PostgreSQL 之外的数据库上，带 `nulls_distinct` 的唯一约束会被忽略。

### `violation_error_code`

**UniqueConstraint.violation_error_code**

在[模型验证](../instances/index.md#validating-objects)期间抛出 `ValidationError` 时使用的错误代码。

当设置了 [`UniqueConstraint.condition`](#django.db.models.UniqueConstraint.condition) 或未设置 [`UniqueConstraint.fields`](#django.db.models.UniqueConstraint.fields) 时，默认为 [`BaseConstraint.violation_error_code`](#django.db.models.BaseConstraint.violation_error_code)。

如果设置了 [`UniqueConstraint.fields`](#django.db.models.UniqueConstraint.fields) 但没有 [`UniqueConstraint.condition`](#django.db.models.UniqueConstraint.condition)，那么在有多个字段时默认为 [`Meta.unique_together`](../options/index.md#django.db.models.Options.unique_together) 的错误代码，在只有一个字段时默认为 [`Field.unique`](../fields/index.md#django.db.models.Field.unique) 的错误代码。

### `violation_error_message`

**UniqueConstraint.violation_error_message**

在[模型验证](../instances/index.md#validating-objects)期间抛出 `ValidationError` 时使用的错误消息。

当设置了 [`UniqueConstraint.condition`](#django.db.models.UniqueConstraint.condition) 或未设置 [`UniqueConstraint.fields`](#django.db.models.UniqueConstraint.fields) 时，默认为 [`BaseConstraint.violation_error_message`](#django.db.models.BaseConstraint.violation_error_message)。

如果设置了 [`UniqueConstraint.fields`](#django.db.models.UniqueConstraint.fields) 但没有 [`UniqueConstraint.condition`](#django.db.models.UniqueConstraint.condition)，那么在有多个字段时默认为 [`Meta.unique_together`](../options/index.md#django.db.models.Options.unique_together) 的错误消息，在只有一个字段时默认为 [`Field.unique`](../fields/index.md#django.db.models.Field.unique) 的错误消息。
