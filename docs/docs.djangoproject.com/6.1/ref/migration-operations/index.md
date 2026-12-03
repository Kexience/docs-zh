---
source_url: https://docs.djangoproject.com/en/6.1/ref/migration-operations/
source_hash: sha256:20be7fdb7e0f5b035f29a8ae06eb117e76a0131bd2dc5525ec0310b894092269
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 迁移操作

迁移文件由一个或多个 `Operation` 组成，这些对象以声明式的方式记录迁移应对数据库做什么。

Django 还使用这些 `Operation` 对象来确定你的模型在历史上是什么样子，并计算自上次迁移以来你对模型所做的更改，从而自动编写你的迁移；这就是它们为何是声明式的，因为这意味着 Django 可以轻松地把它们全部加载到内存中逐个运行，而无须访问数据库就能确定你的项目应该是什么样子。

还有一些更专门的 `Operation` 对象，用于[数据迁移](../../topics/migrations/index.md#data-migrations)以及高级的手工数据库操作之类的事情。如果你想封装自己经常做的自定义更改，也可以编写自己的 `Operation` 类。

如果你需要一个空的迁移文件来编写自己的 `Operation` 对象，请使用 `python manage.py makemigrations --empty yourappname`，但要注意手动添加更改结构的操作可能会干扰迁移自动检测器，导致后续运行 [`makemigrations`](../django-admin/index.md#django-admin-makemigrations) 时输出不正确的代码。

Django 的所有核心操作都可以从 `django.db.migrations.operations` 模块获得。

关于入门材料，参见[迁移主题指南](../../topics/migrations/index.md)。

## 结构操作

### `CreateModel`

**class CreateModel(*name*, *fields*, *options=None*, *bases=None*, *managers=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/migrations/operations/models.py#L44)**

在项目历史中创建一个新模型，并在数据库中创建一个与之对应的表。

`name` 是模型名，即你在 `models.py` 文件中所写的那样。

`fields` 是一个由 `(field_name, field_instance)` 二元组组成的列表。字段实例应是一个未绑定的字段（也就是 `models.CharField(...)` 本身，而不是取自其他模型的字段）。

`options` 是一个可选的字典，其值来自模型的 `Meta` 类。

`bases` 是一个可选的列表，包含供此模型继承的其他类；如果你想依赖另一个模型（从而继承历史版本），它可以同时包含类对象和 `"appname.ModelName"` 格式的字符串。如果没有提供，则默认为继承标准的 `models.Model`。

`managers` 接受一个由 `(manager_name, manager_instance)` 二元组组成的列表。列表中的第一个管理器将成为迁移期间该模型的默认管理器。

### `DeleteModel`

**class DeleteModel(*name*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/migrations/operations/models.py#L382)**

从项目历史中删除该模型，并从数据库中删除其表。

### `RenameModel`

**class RenameModel(*old_name*, *new_name*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/migrations/operations/models.py#L419)**

把模型从旧名称重命名为新名称。

如果你同时更改模型名称及其相当多的字段，你可能需要手动添加此操作；对自动检测器来说，这看起来就像你删除了一个旧名称的模型并添加了一个不同名称的新模型，而它创建的迁移会丢失旧表中的所有数据。

### `AlterModelTable`

**class AlterModelTable(*name*, *table*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/migrations/operations/models.py#L547)**

更改模型的表名（`Meta` 子类上的 [`db_table`](../models/options/index.md#django.db.models.Options.db_table) 选项）。

### `AlterModelTableComment`

**class AlterModelTableComment(*name*, *table_comment*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/migrations/operations/models.py#L598)**

更改模型的表注释（`Meta` 子类上的 [`db_table_comment`](../models/options/index.md#django.db.models.Options.db_table_comment) 选项）。

### `AlterUniqueTogether`

**class AlterUniqueTogether(*name*, *unique_together*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/migrations/operations/models.py#L702)**

更改模型的唯一约束集合（`Meta` 子类上的 [`unique_together`](../models/options/index.md#django.db.models.Options.unique_together) 选项）。

### `AlterIndexTogether`

**class AlterIndexTogether(*name*, *index_together*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/migrations/operations/models.py#L714)**

更改模型的自定义索引集合（`Meta` 子类上的 `index_together` 选项）。

> **警告**
>
> `AlterIndexTogether` 官方仅支持 Django 4.2 之前的迁移文件。出于向后兼容的原因，它仍然属于公共 API，也没有弃用或删除它的计划，但不应用于新的迁移。请改用 [`AddIndex`](#django.db.migrations.operations.AddIndex) 和 [`RemoveIndex`](#django.db.migrations.operations.RemoveIndex) 操作。

### `AlterOrderWithRespectTo`

**class AlterOrderWithRespectTo(*name*, *order_with_respect_to*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/migrations/operations/models.py#L726)**

创建或删除 `Meta` 子类上的 [`order_with_respect_to`](../models/options/index.md#django.db.models.Options.order_with_respect_to) 选项所需的 `_order` 列。

### `AlterModelOptions`

**class AlterModelOptions(*name*, *options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/migrations/operations/models.py#L794)**

存储对各类模型选项（模型 `Meta` 上的配置）的更改，例如 `permissions` 和 `verbose_name`。它不影响数据库，但会保留这些更改，供 [`RunPython`](#django.db.migrations.operations.RunPython) 实例使用。`options` 应是一个把选项名映射到值的字典。

### `AlterModelManagers`

**class AlterModelManagers(*name*, *managers*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/migrations/operations/models.py#L849)**

更改迁移期间可用的管理器。

### `AddField`

**class AddField(*model_name*, *name*, *field*, *preserve_default=True*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/migrations/operations/fields.py#L83)**

向模型添加一个字段。`model_name` 是模型名，`name` 是字段名，`field` 是一个未绑定的 Field 实例（也就是你会放在 `models.py` 字段声明中的东西——例如 `models.IntegerField(null=True)`）。

`preserve_default` 参数指示字段的默认值是永久的、应被固化到项目状态中（`True`），还是临时的、仅用于本次迁移（`False`）——通常是因为该迁移正在向表添加一个不可为空的字段，需要一个默认值填入现有行。它不影响在数据库中直接设置默认值时的行为。

> **警告**
>
> 在较旧的数据库上，添加带默认值的字段可能导致整表重写。即使对可空字段也会发生这种情况，并且可能对性能产生负面影响。为避免这种情况，应采取以下步骤。
>
> - 添加不带默认值的可空字段，并运行 [`makemigrations`](../django-admin/index.md#django-admin-makemigrations) 命令。这应生成一个带有 `AddField` 操作的迁移。
> - 给字段添加默认值，并运行 [`makemigrations`](../django-admin/index.md#django-admin-makemigrations) 命令。这应生成一个带有 `AlterField` 操作的迁移。

### `RemoveField`

**class RemoveField(*model_name*, *name*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/migrations/operations/fields.py#L158)**

从模型中移除一个字段。

请记住，反向执行时它实际上是向模型添加字段。如果该字段可为空，或者它有一个可用于填充重建列的默认值，那么该操作是可逆的（除了任何数据丢失，那是不可逆的）。如果该字段不可为空且没有默认值，则该操作不可逆。

Django 6.0 中的变更：

[`BaseDatabaseSchemaEditor`](../schema-editor/index.md#django.db.backends.base.schema.BaseDatabaseSchemaEditor) 和 PostgreSQL 后端不再使用 `CASCADE` 删除依赖的相关数据库对象，例如视图。在运行 `RemoveField` 之前，可能需要手动删除任何不由 Django 管理的依赖对象。

### `AlterField`

**class AlterField(*model_name*, *name*, *field*, *preserve_default=True*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/migrations/operations/fields.py#L204)**

更改字段的定义，包括对其类型、[`null`](../models/fields/index.md#django.db.models.Field.null)、[`unique`](../models/fields/index.md#django.db.models.Field.unique)、[`db_column`](../models/fields/index.md#django.db.models.Field.db_column) 以及其他字段属性的更改。

`preserve_default` 参数指示字段的默认值是永久的、应被固化到项目状态中（`True`），还是临时的、仅用于本次迁移（`False`）——通常是因为该迁移正在把一个可空字段改为不可为空，需要一个默认值填入现有行。它不影响在数据库中直接设置默认值时的行为。

注意并非所有更改在所有数据库上都能做到——例如，在大多数数据库上你无法把 `models.TextField()` 这类文本类型字段改成 `models.IntegerField()` 这类数字类型字段。

### `RenameField`

**class RenameField(*model_name*, *old_name*, *new_name*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/migrations/operations/fields.py#L274)**

更改字段的名称（并且，如果未设置 [`db_column`](../models/fields/index.md#django.db.models.Field.db_column)，也会更改其列名）。

### `AddIndex`

**class AddIndex(*model_name*, *index*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/migrations/operations/models.py#L886)**

在 `model_name` 对应模型的数据库表中创建一个索引。`index` 是 [`Index`](../models/indexes/index.md#django.db.models.Index) 类的一个实例。

### `RemoveIndex`

**class RemoveIndex(*model_name*, *name*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/migrations/operations/models.py#L951)**

从 `model_name` 对应模型中移除名为 `name` 的索引。

### `RenameIndex`

**class RenameIndex(*model_name*, *new_name*, *old_name=None*, *old_fields=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/migrations/operations/models.py#L996)**

重命名 `model_name` 对应模型数据库表中的索引。`old_name` 和 `old_fields` 中只能提供其中一个。`old_fields` 是一个字符串的可迭代对象，通常对应 `index_together` 的字段（Django 5.1 之前的选项）。

在不支持索引重命名语句的数据库（SQLite）上，该操作会删除并重建索引，这可能开销很大。

### `AddConstraint`

**class AddConstraint(*model_name*, *constraint*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/migrations/operations/models.py#L1143)**

在 `model_name` 对应模型的数据库表中创建一个[约束](../models/constraints/index.md)。

### `RemoveConstraint`

**class RemoveConstraint(*model_name*, *name*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/migrations/operations/models.py#L1200)**

从 `model_name` 对应模型中移除名为 `name` 的约束。

### `AlterConstraint`

**class AlterConstraint(*model_name*, *name*, *constraint*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/migrations/operations/models.py#L1243)**

用新的 `constraint` 更改 `model_name` 对应模型中名为 `name` 的约束，而不影响数据库。

## 特殊操作

### `RunSQL`

**class RunSQL(*sql*, *reverse_sql=None*, *state_operations=None*, *hints=None*, *elidable=False*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/migrations/operations/special.py#L66)**

允许在数据库上运行任意 SQL——这对 Django 不直接支持的数据库后端高级功能很有用。

`sql` 以及可选的 `reverse_sql` 应是要在数据库上运行的 SQL 字符串。在大多数数据库后端（除 PostgreSQL 之外的所有后端）上，Django 会在执行前把 SQL 拆分为单独的语句。

> **警告**
>
> 在 PostgreSQL 和 SQLite 上，只在[非原子迁移](../../howto/writing-migrations/index.md#non-atomic-migrations)的 SQL 中使用 `BEGIN` 或 `COMMIT`，以免破坏 Django 的事务状态。

你也可以传入字符串列表或二元组列表。后者用于以与 [cursor.execute()](../../topics/db/sql/index.md#executing-custom-sql) 相同的方式传递查询和参数。以下三个操作是等价的：

```python
migrations.RunSQL("INSERT INTO musician (name) VALUES ('Reinhardt');")
migrations.RunSQL([("INSERT INTO musician (name) VALUES ('Reinhardt');", None)])
migrations.RunSQL([("INSERT INTO musician (name) VALUES (%s);", ["Reinhardt"])])
```

如果你想在查询中包含字面百分号，在传递参数时必须把它写两遍。

`reverse_sql` 查询在取消应用迁移时执行。它们应撤销 `sql` 查询所做的操作。例如，用删除来撤销上面的插入：

```python
migrations.RunSQL(
    sql=[("INSERT INTO musician (name) VALUES (%s);", ["Reinhardt"])],
    reverse_sql=[("DELETE FROM musician where name=%s;", ["Reinhardt"])],
)
```

如果 `reverse_sql` 为 `None`（默认值），则 `RunSQL` 操作不可逆。

`state_operations` 参数允许你提供在项目状态方面与 SQL 等价的操作。例如，如果你要手动创建一列，你应该在这里传入一个包含 `AddField` 操作的列表，以便自动检测器仍然拥有该模型的最新状态。如果不这样做，下次运行 `makemigrations` 时，它将看不到任何添加该字段的操作，于是会尝试再次运行它。例如：

```python
migrations.RunSQL(
    "ALTER TABLE musician ADD COLUMN name varchar(255) NOT NULL;",
    state_operations=[
        migrations.AddField(
            "musician",
            "name",
            models.CharField(max_length=255),
        ),
    ],
)
```

可选的 `hints` 参数会作为 `**hints` 传给数据库路由的 [`allow_migrate()`](../../topics/db/multi-db/index.md#allow_migrate) 方法，以协助它们做出路由决策。关于数据库提示的更多细节，参见[提示](../../topics/db/multi-db/index.md#topics-db-multi-db-hints)。

可选的 `elidable` 参数决定在[压缩迁移](../../topics/migrations/index.md#migration-squashing)时该操作是否会被移除（省略）。

**RunSQL.noop**

当你希望该操作在给定方向上什么都不做时，把 `RunSQL.noop` 属性传给 `sql` 或 `reverse_sql`。这在使操作可逆时特别有用。

### `RunPython`

**class RunPython(*code*, *reverse_code=None*, *atomic=None*, *hints=None*, *elidable=False*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/migrations/operations/special.py#L142)**

在历史上下文中运行自定义 Python 代码。`code`（以及如果提供的 `reverse_code`）应是接受两个参数的可调用对象；第一个参数是 `django.apps.registry.Apps` 的实例，包含与该操作在项目历史中的位置相符的历史模型；第二个参数是 [`SchemaEditor`](../schema-editor/index.md#django.db.backends.base.schema.BaseDatabaseSchemaEditor) 的实例。

取消应用迁移时会调用 `reverse_code` 参数。这个可调用对象应撤销 `code` 可调用对象所做的操作，从而让迁移可逆。如果 `reverse_code` 为 `None`（默认值），则 `RunPython` 操作不可逆。

可选的 `hints` 参数会作为 `**hints` 传给数据库路由的 [`allow_migrate()`](../../topics/db/multi-db/index.md#allow_migrate) 方法，以协助它们做出路由决策。关于数据库提示的更多细节，参见[提示](../../topics/db/multi-db/index.md#topics-db-multi-db-hints)。

可选的 `elidable` 参数决定在[压缩迁移](../../topics/migrations/index.md#migration-squashing)时该操作是否会被移除（省略）。

建议你把代码写成迁移文件中 `Migration` 类上方的独立函数，并把它传给 `RunPython`。下面是使用 `RunPython` 在 `Country` 模型上创建一些初始对象的示例：

```python
from django.db import migrations

def forwards_func(apps, schema_editor):
    # We get the model from the versioned app registry;
    # if we directly import it, it'll be the wrong version
    Country = apps.get_model("myapp", "Country")
    db_alias = schema_editor.connection.alias
    Country.objects.using(db_alias).bulk_create(
        [
            Country(name="USA", code="us"),
            Country(name="France", code="fr"),
        ]
    )

def reverse_func(apps, schema_editor):
    # forwards_func() creates two Country instances,
    # so reverse_func() should delete them.
    Country = apps.get_model("myapp", "Country")
    db_alias = schema_editor.connection.alias
    Country.objects.using(db_alias).filter(name="USA", code="us").delete()
    Country.objects.using(db_alias).filter(name="France", code="fr").delete()

class Migration(migrations.Migration):
    dependencies = []

    operations = [
        migrations.RunPython(forwards_func, reverse_func),
    ]
```

这通常就是你会用来创建[数据迁移](../../topics/migrations/index.md#data-migrations)、运行自定义数据更新和更改，以及做任何其他需要访问 ORM 和/或 Python 代码的事情时所用的操作。

与 [`RunSQL`](#django.db.migrations.operations.RunSQL) 很像，请确保如果你在这里更改结构，你要么是在 Django 模型系统的范围之外做（例如触发器），要么使用 [`SeparateDatabaseAndState`](#django.db.migrations.operations.SeparateDatabaseAndState) 加入能反映你对模型状态所做更改的操作——否则，带版本的 ORM 和自动检测器将无法正常工作。

默认情况下，在不支持 DDL 事务的数据库（例如 MySQL 和 Oracle）上，`RunPython` 会在事务内运行其内容。这应该是安全的，但如果你尝试在这些后端上使用提供的 `schema_editor`，可能会导致崩溃；在这种情况下，请给 `RunPython` 操作传入 `atomic=False`。

在确实支持 DDL 事务的数据库（SQLite 和 PostgreSQL）上，除了为每个迁移创建的事务之外，`RunPython` 操作不会自动附加任何事务。因此，例如在 PostgreSQL 上，你应避免在同一个迁移中同时进行结构更改和 `RunPython` 操作，否则可能会遇到类似 `OperationalError: cannot
ALTER TABLE "mytable" because it has pending trigger events` 的错误。

如果你使用的是其他数据库，并且不确定它是否支持 DDL 事务，请检查 `django.db.connection.features.can_rollback_ddl` 属性。

如果 `RunPython` 操作属于[非原子迁移](../../howto/writing-migrations/index.md#non-atomic-migrations)，那么只有给 `RunPython` 操作传入 `atomic=True` 时，该操作才会在事务中执行。

> **警告**
>
> `RunPython` 不会替你在魔法般地更改模型的连接；你调用的任何模型方法都会去使用默认数据库，除非你给它们传入当前的数据库别名（可以从 `schema_editor.connection.alias` 获得，其中 `schema_editor` 是你函数的第二个参数）。

**static RunPython.noop()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/migrations/operations/special.py#L217)**

当你希望该操作在给定方向上什么都不做时，把 `RunPython.noop` 方法传给 `code` 或 `reverse_code`。这在使操作可逆时特别有用。

### `SeparateDatabaseAndState`

**class SeparateDatabaseAndState(*database_operations=None*, *state_operations=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/migrations/operations/special.py#L6)**

一个高度专门化的操作，让你可以混合搭配操作的数据库（更改结构）方面和状态（驱动自动检测器）方面。

它接受两个操作列表。当被要求应用状态时，它会使用 `state_operations` 列表（这是 [`RunSQL`](#django.db.migrations.operations.RunSQL) 的 `state_operations` 参数的通用版本）。当被要求向数据库应用更改时，它会使用 `database_operations` 列表。

如果数据库的实际状态与 Django 眼中的状态失去同步，这可能破坏迁移框架，甚至导致数据丢失。值得谨慎行事，仔细检查你的数据库操作和状态操作。你可以使用 [`sqlmigrate`](../django-admin/index.md#django-admin-sqlmigrate) 和 [`dbshell`](../django-admin/index.md#django-admin-dbshell) 检查数据库操作。你可以使用 [`makemigrations`](../django-admin/index.md#django-admin-makemigrations)，尤其是配合 [`--dry-run`](../django-admin/index.md#cmdoption-makemigrations-dry-run)，来检查状态操作。

关于使用 `SeparateDatabaseAndState` 的示例，参见[把 ManyToManyField 改为使用 through 模型](../../howto/writing-migrations/index.md#changing-a-manytomanyfield-to-use-a-through-model)。

## 操作类别

**class OperationCategory[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/migrations/operations/base.py#L7)**

[`makemigrations`](../django-admin/index.md#django-admin-makemigrations) 命令用来显示有意义符号的迁移操作类别。

**ADDITION**

*符号*：`+`

**REMOVAL**

*符号*：`-`

**ALTERATION**

*符号*：`~`

**PYTHON**

*符号*：`p`

**SQL**

*符号*：`s`

**MIXED**

*符号*：`?`

## 编写你自己的操作

操作的 API 相对简单，它们被设计成让你可以轻松编写自己的操作来补充 Django 内置的操作。`Operation` 的基本结构如下：

```python
from django.db.migrations.operations.base import Operation

class MyCustomOperation(Operation):
    # If this is False, it means that this operation will be ignored by
    # sqlmigrate; if true, it will be run and the SQL collected for its output.
    reduces_to_sql = False

    # If this is False, Django will refuse to reverse past this operation.
    reversible = False

    # This categorizes the operation. The corresponding symbol will be
    # displayed by the makemigrations command.
    category = OperationCategory.ADDITION

    def __init__(self, arg1, arg2):
        # Operations are usually instantiated with arguments in migration
        # files. Store the values of them on self for later use.
        pass

    def state_forwards(self, app_label, state):
        # The Operation should take the 'state' parameter (an instance of
        # django.db.migrations.state.ProjectState) and mutate it to match
        # any schema changes that have occurred.
        pass

    def database_forwards(self, app_label, schema_editor, from_state, to_state):
        # The Operation should use schema_editor to apply any changes it
        # wants to make to the database.
        pass

    def database_backwards(self, app_label, schema_editor, from_state, to_state):
        # If reversible is True, this is called when the operation is reversed.
        pass

    def describe(self):
        # This is used to describe what the operation does.
        return "Custom Operation"

    @property
    def migration_name_fragment(self):
        # Optional. A filename part suitable for automatically naming a
        # migration containing this operation, or None if not applicable.
        return "custom_operation_%s_%s" % (self.arg1, self.arg2)
```

你可以拿这个模板在它的基础上工作，不过我们建议看看 `django.db.migrations.operations` 中的 Django 内置操作——它们涵盖了大量示例用法，涉及迁移框架的半内部方面（例如 `ProjectState` 以及用来获取历史模型的模式），以及 `ModelState` 和在 `state_forwards()` 中修改历史模型的模式。

有几点需要注意：

- 编写迁移时你不需要过多了解 `ProjectState`；只需知道它有一个 `apps` 属性，可以访问应用注册表（然后你可以在其上调用 `get_model`）。
- `database_forwards` 和 `database_backwards` 都会收到传入的两个状态；它们表示 `state_forwards` 方法本会应用的差异，但出于方便和速度的原因直接提供给你。
- 如果你想在 `database_forwards()` 或 `database_backwards()` 中处理来自 `from_state` 参数的模型类或模型实例，你必须使用 `clear_delayed_apps_cache()` 方法渲染模型状态，才能使相关模型可用：

  ```python
  def database_forwards(self, app_label, schema_editor, from_state, to_state):
      # This operation should have access to all models. Ensure that all models are
      # reloaded in case any are delayed.
      from_state.clear_delayed_apps_cache()
      ...
  ```
- database_backwards 方法中的 `to_state` 是*较旧*的状态；也就是迁移完成回退后将成为当前状态的那个状态。
- 你可能会在内置操作上看到 `references_model` 的实现；它属于自动检测代码的一部分，对自定义操作无关紧要。

> **警告**
>
> 出于性能原因，`ModelState.fields` 中的 [`Field`](../models/fields/index.md#django.db.models.Field) 实例会跨迁移复用。你绝不能更改这些实例上的属性。如果你需要在 `state_forwards()` 中修改某个字段，你必须从 `ModelState.fields` 中移除旧实例，并在其位置添加新实例。`ModelState.managers` 中的 [`Manager`](../../topics/db/managers/index.md#django.db.models.Manager) 实例也是如此。

作为示例，我们来做一个加载 PostgreSQL 扩展（其中包含 PostgreSQL 一些更有趣的功能）的操作。由于没有模型状态更改，它所做的只是运行一条命令：

```python
from django.db.migrations.operations.base import Operation

class LoadExtension(Operation):
    reversible = True

    def __init__(self, name):
        self.name = name

    def state_forwards(self, app_label, state):
        pass

    def database_forwards(self, app_label, schema_editor, from_state, to_state):
        schema_editor.execute("CREATE EXTENSION IF NOT EXISTS %s" % self.name)

    def database_backwards(self, app_label, schema_editor, from_state, to_state):
        schema_editor.execute("DROP EXTENSION %s" % self.name)

    def describe(self):
        return "Creates extension %s" % self.name

    @property
    def migration_name_fragment(self):
        return "create_extension_%s" % self.name
```
