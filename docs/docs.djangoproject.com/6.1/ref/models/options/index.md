---
source_url: https://docs.djangoproject.com/en/6.1/ref/models/options/
source_hash: sha256:ca09059c34d0dd16503d7e743882d62c1bc0a8fcb33c0e151a1f6dda6049d7ff
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 模型 `Meta` 选项

本文档解释你可以在模型的内部 `class Meta` 中为模型提供的所有可能的[元数据选项](../../../topics/db/models/index.md#meta-options)。

## 可用的 `Meta` 选项

### `abstract`

**Options.abstract**

如果 `abstract = True`，该模型将是一个[抽象基类](../../../topics/db/models/index.md#abstract-base-classes)。

### `app_label`

**Options.app_label**

如果模型定义在 [`INSTALLED_APPS`](../../settings/index.md#std-setting-INSTALLED_APPS) 中的应用之外，它必须声明自己属于哪个应用：

```python
app_label = "myapp"
```

如果你想以 `app_label.object_name` 或 `app_label.model_name` 的格式表示模型，可以分别使用 `model._meta.label` 或 `model._meta.label_lower`。

### `base_manager_name`

**Options.base_manager_name**

用于模型的 [`_base_manager`](../../../topics/db/managers/index.md#django.db.models.Model._base_manager) 的管理器的属性名，例如 `'objects'`。

### `db_table`

**Options.db_table**

用于该模型的数据库表的名称：

```python
db_table = "music_album"
```

#### 表名

为了节省你的时间，Django 会自动从你的模型类名和包含它的应用名推导出数据库表的名称。模型的数据库表名是通过把模型的“应用标签”——你在 [`manage.py startapp`](../../django-admin/index.md#django-admin-startapp) 中使用的名称——与模型的类名用下划线连接起来构造的。

例如，如果你有一个应用 `bookstore`（由 `manage.py startapp bookstore` 创建），那么一个定义为 `class Book` 的模型将拥有名为 `bookstore_book` 的数据库表。

要覆盖数据库表名，请使用 `class Meta` 中的 `db_table` 参数。

如果你的数据库表名是 SQL 保留字，或者包含 Python 变量名中不允许的字符——特别是连字符——那也没关系。Django 会在幕后为列名和表名加引号。

> **MariaDB 和 MySQL 请使用小写表名**
>
> 强烈建议你在通过 `db_table` 覆盖表名时使用小写表名，尤其是当你使用 MySQL 后端时。更多细节请参阅 [MySQL 注意事项](../../databases/index.md#mysql-notes)。

> **Oracle 的表名加引号**
>
> 为了满足 Oracle 对表名的 30 字符限制，并符合 Oracle 数据库的通常约定，Django 可能会缩短表名并把它们全部转为大写。要防止这类转换，请用带引号的名称作为 `db_table` 的值：
>
> ```python
> db_table = '"name_left_in_lowercase"'
> ```
>
> 这种带引号的名称也可以用于 Django 支持的其他数据库后端；不过除 Oracle 之外，引号没有任何效果。更多细节请参阅 [Oracle 注意事项](../../databases/index.md#oracle-notes)。

### `db_table_comment`

**Options.db_table_comment**

用于该模型的数据库表上的注释。它有助于为那些能直接访问数据库、可能不看你 Django 代码的人记录数据库表。例如：

```python
class Answer(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    answer = models.TextField()

    class Meta:
        db_table_comment = "Question answers"
```

### `db_tablespace`

**Options.db_tablespace**

用于该模型的[数据库表空间](../../../topics/db/tablespaces/index.md)的名称。默认是项目的 [`DEFAULT_TABLESPACE`](../../settings/index.md#std-setting-DEFAULT_TABLESPACE) 配置（如果已设置）。如果后端不支持表空间，该选项会被忽略。

### `default_manager_name`

**Options.default_manager_name**

用于模型的 [`_default_manager`](../../../topics/db/managers/index.md#django.db.models.Model._default_manager) 的管理器的名称。

### `default_related_name`

**Options.default_related_name**

从关联对象反向指向此对象的关系默认使用的名称。默认是 `<model_name>_set`。

该选项也会设置 [`related_query_name`](../fields/index.md#django.db.models.ForeignKey.related_query_name)。

由于字段的反向名称应当是唯一的，如果你打算对模型进行子类化，请务必小心。要绕开名称冲突，名称的一部分应包含 `'%(app_label)s'` 和 `'%(model_name)s'`，它们分别会被替换为模型所在应用的名称和模型的名称，两者都是小写。请参阅关于[抽象模型的关联名称](../../../topics/db/models/index.md#abstract-related-name)的段落。

### `get_latest_by`

**Options.get_latest_by**

模型中一个字段的名称或字段名列表，通常是 [`DateField`](../fields/index.md#django.db.models.DateField)、[`DateTimeField`](../fields/index.md#django.db.models.DateTimeField) 或 [`IntegerField`](../fields/index.md#django.db.models.IntegerField)。它指定模型的 [`Manager`](../../../topics/db/managers/index.md#django.db.models.Manager) 的 [`latest()`](../querysets/index.md#django.db.models.query.QuerySet.latest) 和 [`earliest()`](../querysets/index.md#django.db.models.query.QuerySet.earliest) 方法默认使用的字段。

示例：

```python
# Latest by ascending order_date.
get_latest_by = "order_date"

# Latest by priority descending, order_date ascending.
get_latest_by = ["-priority", "order_date"]
```

更多信息请参阅 [`latest()`](../querysets/index.md#django.db.models.query.QuerySet.latest) 的文档。

### `managed`

**Options.managed**

默认为 `True`，意思是 Django 会在 [`migrate`](../../django-admin/index.md#django-admin-migrate) 中或作为迁移的一部分创建相应的数据库表，并在 [`flush`](../../django-admin/index.md#django-admin-flush) 管理命令中移除它们。也就是说，Django *管理*着数据库表的生命周期。

如果为 `False`，则不会为该模型执行任何数据库表的创建、修改或删除操作。当模型表示一个已存在的表或由其他方式创建的数据库视图时，这很有用。这是 `managed=False` 时*唯一*的区别。模型处理的所有其他方面都与平常完全相同。这包括

1. 如果你没有声明，会为模型添加一个自动主键字段。为避免日后阅读代码的人困惑，在使用非托管模型时，建议把所建模的数据库表中的所有列都指定出来。
2. 如果 `managed=False` 的模型包含一个指向另一个非托管模型的 [`ManyToManyField`](../fields/index.md#django.db.models.ManyToManyField)，那么用于多对多连接的中介表也不会被创建。但是，一个托管模型和一个非托管模型之间的中介表*会*被创建。

   如果你需要更改这个默认行为，请把中介表创建为显式的模型（按需设置 `managed`），并使用 [`ManyToManyField.through`](../fields/index.md#django.db.models.ManyToManyField.through) 属性让该关系使用你的自定义模型。

对于涉及 `managed=False` 模型的测试，需要你自己确保在测试设置中创建了正确的表。

如果你有兴趣更改模型类在 Python 层面的行为，你*可以*使用 `managed=False` 并复制一个已有的模型。不过，那种情况有更好的做法：[代理模型](../../../topics/db/models/index.md#proxy-models)。

### `order_with_respect_to`

**Options.order_with_respect_to**

使该对象相对于给定字段（通常是 `ForeignKey`）可排序。这可以用来让关联对象相对于父对象可排序。例如，如果 `Answer` 关联到一个 `Question` 对象，而一个问题有多个答案，且答案的顺序很重要，你会这样做：

```python
from django.db import models

class Question(models.Model):
    text = models.TextField()
    # ...

class Answer(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    # ...

    class Meta:
        order_with_respect_to = "question"
```

设置 `order_with_respect_to` 时，会提供两个额外的方法来获取和设置关联对象的顺序：`get_RELATED_order()` 和 `set_RELATED_order()`，其中 `RELATED` 是小写的模型名。例如，假设一个 `Question` 对象有多个关联的 `Answer` 对象，返回的列表包含关联的 `Answer` 对象的主键：

```pycon
>>> question = Question.objects.get(id=1)
>>> question.get_answer_order()
[1, 2, 3]
```

`Question` 对象关联的 `Answer` 对象的顺序可以通过传入一个 `Answer` 主键列表来设置：

```pycon
>>> question.set_answer_order([3, 1, 2])
```

关联对象还会得到两个方法：`get_next_in_order()` 和 `get_previous_in_order()`，可用于按正确顺序访问这些对象。假设 `Answer` 对象按 `id` 排序：

```pycon
>>> answer = Answer.objects.get(id=2)
>>> answer.get_next_in_order()
<Answer: 3>
>>> answer.get_previous_in_order()
<Answer: 1>
```

> **`order_with_respect_to` 会隐式设置 `ordering` 选项**
>
> 在内部，`order_with_respect_to` 会添加一个名为 `_order` 的额外字段/数据库列，并把模型的 [`ordering`](#django.db.models.Options.ordering) 选项设为该字段。因此，`order_with_respect_to` 和 `ordering` 不能一起使用，而且只要你获取该模型的对象列表，由 `order_with_respect_to` 添加的排序就会生效。

> **更改 `order_with_respect_to`**
>
> 由于 `order_with_respect_to` 会添加一个新的数据库列，如果你在初次 [`migrate`](../../django-admin/index.md#django-admin-migrate) 之后添加或更改 `order_with_respect_to`，请务必创建并应用相应的迁移。

### `ordering`

**Options.ordering**

对象的默认排序，用于在获取对象列表时使用：

```python
ordering = ["-order_date"]
```

它是一个由字符串和/或查询表达式组成的元组或列表。每个字符串是一个字段名，可带有可选的“-”前缀，表示降序。不带前导“-”的字段将按升序排序。使用字符串“?”可随机排序。

例如，要按 `pub_date` 字段升序排序，使用：

```python
ordering = ["pub_date"]
```

要按 `pub_date` 降序排序，使用：

```python
ordering = ["-pub_date"]
```

要按 `pub_date` 降序、然后按 `author` 升序排序，使用：

```python
ordering = ["-pub_date", "author"]
```

你也可以使用[查询表达式](../expressions/index.md)。要按 `author` 升序排序并让空值排在最后，使用：

```python
from django.db.models import F

ordering = [F("author").asc(nulls_last=True)]
```

> **默认排序与 GROUP BY**
>
> 在 [GROUP BY 查询](../../../topics/db/aggregation/index.md#aggregation-ordering-interaction)（例如使用 [`values()`](../querysets/index.md#django.db.models.query.QuerySet.values) 和 [`annotate()`](../querysets/index.md#django.db.models.query.QuerySet.annotate) 的查询）中，默认排序不会被应用。

> **警告**
>
> 排序不是一项免费的操作。你加入排序的每个字段都会给你的数据库带来开销。你添加的每个外键也会隐式包含其所有的默认排序。
>
> 如果查询没有指定排序，结果会以未指定的顺序从数据库返回。只有当你按一组能唯一标识结果中每个对象的字段排序时，某个特定的顺序才有保证。例如，如果 `name` 字段不唯一，按它排序并不能保证同名对象总是以相同顺序出现。

### `permissions`

**Options.permissions**

创建此对象时，要放入权限表中的额外权限。每个模型都会自动创建添加、修改、删除和查看权限。这个示例指定了一个额外权限 `can_deliver_pizzas`：

```python
permissions = [("can_deliver_pizzas", "Can deliver pizzas")]
```

这是一个 2 元组的列表或元组，格式为 `(permission_code,
human_readable_permission_name)`。

### `default_permissions`

**Options.default_permissions**

默认为 `('add', 'change', 'delete', 'view')`。你可以自定义这个列表，例如，如果你的应用不需要任何默认权限，可以把它设为一个空列表。必须在模型由 [`migrate`](../../django-admin/index.md#django-admin-migrate) 创建之前就在模型上指定它，以防止创建任何被省略的权限。

### `proxy`

**Options.proxy**

如果 `proxy = True`，继承另一个模型的模型将被当作[代理模型](../../../topics/db/models/index.md#proxy-models)。

### `required_db_features`

**Options.required_db_features**

当前连接应当具备的数据库特性列表，只有具备这些特性，该模型才会在迁移阶段被考虑。例如，如果你把这个列表设为 `['gis_enabled']`，该模型只会在启用了 GIS 的数据库上被同步。在使用多个数据库后端进行测试时，跳过某些模型也很有用。避免使用可能被创建也可能不被创建的模型之间的关系，因为 ORM 不处理这种情况。

### `required_db_vendor`

**Options.required_db_vendor**

该模型所特定的受支持数据库厂商的名称。当前内置的厂商名称有：`sqlite`、`postgresql`、`mysql`、`oracle`。如果该属性不为空且当前连接的厂商与之不匹配，该模型将不会被同步。

### `select_on_save`

**Options.select_on_save**

决定 Django 是否使用 1.6 之前的 [`django.db.models.Model.save()`](../instances/index.md#django.db.models.Model.save) 算法。旧算法使用 `SELECT` 来判断是否有已存在的行需要更新。新算法直接尝试 `UPDATE`。在极少数情况下，对已存在行的 `UPDATE` 对 Django 不可见。一个例子是会返回 `NULL` 的 PostgreSQL `ON UPDATE` 触发器。在这种情况下，即使数据库中已存在该行，新算法最终也会执行一次 `INSERT`。

通常不需要设置该属性。默认是 `False`。

关于新旧保存算法的更多内容，请参阅 [`django.db.models.Model.save()`](../instances/index.md#django.db.models.Model.save)。

### `indexes`

**Options.indexes**

你想在模型上定义的[索引](../indexes/index.md)列表：

```python
from django.db import models

class Customer(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)

    class Meta:
        indexes = [
            models.Index(fields=["last_name", "first_name"]),
            models.Index(fields=["first_name"], name="first_name_idx"),
        ]
```

### `unique_together`

**Options.unique_together**

> **请改用带 [`constraints`](#django.db.models.Options.constraints) 选项的 [`UniqueConstraint`](../constraints/index.md#django.db.models.UniqueConstraint)。**
>
> [`UniqueConstraint`](../constraints/index.md#django.db.models.UniqueConstraint) 提供的功能比 `unique_together` 更多。`unique_together` 将来可能会被弃用。

字段名的集合，这些字段合在一起必须唯一：

```python
unique_together = [["driver", "restaurant"]]
```

这是一个列表的列表，其中每个列表中的字段合在一起时必须唯一。它会被用于 Django 管理后台，并在数据库层面强制执行（也就是说，相应的 `UNIQUE` 语句会被包含在 `CREATE TABLE` 语句中）。

为方便起见，当只处理一组字段时，`unique_together` 可以是一个简单的列表：

```python
unique_together = ["driver", "restaurant"]
```

[`ManyToManyField`](../fields/index.md#django.db.models.ManyToManyField) 不能包含在 `unique_together` 中。（甚至不清楚那会意味着什么！）如果你需要校验与 [`ManyToManyField`](../fields/index.md#django.db.models.ManyToManyField) 相关的唯一性，可以尝试使用信号或一个显式的 [`through`](../fields/index.md#django.db.models.ManyToManyField.through) 模型。

约束被违反时，在模型校验期间引发的 `ValidationError` 的错误码为 `unique_together`。

### `constraints`

**Options.constraints**

你想在模型上定义的[约束](../constraints/index.md)列表：

```python
from django.db import models

class Customer(models.Model):
    age = models.IntegerField()

    class Meta:
        constraints = [
            models.CheckConstraint(condition=models.Q(age__gte=18), name="age_gte_18"),
        ]
```

### `verbose_name`

**Options.verbose_name**

对象的、单数形式的人类可读名称：

```python
verbose_name = "pizza"
```

如果没有给出，Django 会使用类名的一个变形版本：`CamelCase` 变成 `camel case`。

### `verbose_name_plural`

**Options.verbose_name_plural**

对象的复数名称：

```python
verbose_name_plural = "stories"
```

如果没有给出，Django 会使用 [`verbose_name`](#django.db.models.Options.verbose_name) + `"s"`。

## 只读的 `Meta` 属性

### `label`

**Options.label**

对象的表示，返回 `app_label.object_name`，例如 `'polls.Question'`。

### `label_lower`

**Options.label_lower**

模型的表示，返回 `app_label.model_name`，例如 `'polls.question'`。
