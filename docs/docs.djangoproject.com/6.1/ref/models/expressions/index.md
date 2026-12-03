---
source_url: https://docs.djangoproject.com/en/6.1/ref/models/expressions/
source_hash: sha256:182e57642f1b4af9c4ec67dfd72da5de2e12e0165fa81f486652d587f2688c24
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 查询表达式

查询表达式描述一个值或一项计算，可以用在更新、创建、过滤、排序、注解或聚合中。当表达式输出布尔值时，它可以直接用于过滤器中。有许多内置表达式（记录在下文）可以用来帮助你编写查询。表达式可以组合，有些情况下还可以嵌套，以构成更复杂的计算。

## 支持的算术运算

Django 支持对查询表达式使用取负、加法、减法、乘法、除法、取模运算和幂运算符，操作数可以是 Python 常量、变量，甚至其他表达式。

## 输出字段

本节记录的许多表达式都支持可选的 `output_field` 参数。如果给定，Django 会在从数据库取出值之后把它加载到该字段中。

`output_field` 接受一个模型字段实例，例如 `IntegerField()` 或 `BooleanField()`。通常这个字段不需要任何参数，例如 `max_length`，因为字段参数关系到数据验证，而表达式输出的值不会进行这种验证。

只有当 Django 无法自动确定结果字段类型时，才需要 `output_field`，例如混合了多种字段类型的复杂表达式。比如，把 `DecimalField()` 和 `FloatField()` 相加就需要一个输出字段，例如 `output_field=FloatField()`。

`output_field` 还允许使用自定义字段，在特定的模型字段上下文之外执行类型转换。例如，如果你经常需要用 `timedelta` 进行日期运算，你可以创建一个处理该转换的自定义字段，确保各数据库上结果一致。参见[如何创建自定义模型字段](../../../howto/custom-model-fields/index.md)。

## 一些示例

```pycon
>>> from django.db.models import Count, F, Value
>>> from django.db.models.functions import Length, Upper
>>> from django.db.models.lookups import GreaterThan

# Find companies that have more employees than chairs.
>>> Company.objects.filter(num_employees__gt=F("num_chairs"))

# Find companies that have at least twice as many employees
# as chairs. Both the querysets below are equivalent.
>>> Company.objects.filter(num_employees__gt=F("num_chairs") * 2)
>>> Company.objects.filter(num_employees__gt=F("num_chairs") + F("num_chairs"))

# How many chairs are needed for each company to seat all employees?
>>> company = (
...     Company.objects.filter(num_employees__gt=F("num_chairs"))
...     .annotate(chairs_needed=F("num_employees") - F("num_chairs"))
...     .first()
... )
>>> company.num_employees
120
>>> company.num_chairs
50
>>> company.chairs_needed
70

# Create a new company using expressions.
>>> company = Company.objects.create(name="Google", ticker=Upper(Value("goog")))
>>> company.ticker
'GOOG'

# Annotate models with an aggregated value. Both forms
# below are equivalent.
>>> Company.objects.annotate(num_products=Count("products"))
>>> Company.objects.annotate(num_products=Count(F("products")))

# Aggregates can contain complex computations also
>>> Company.objects.annotate(num_offerings=Count(F("products") + F("services")))

# Expressions can also be used in order_by(), either directly
>>> Company.objects.order_by(Length("name").asc())
>>> Company.objects.order_by(Length("name").desc())
# or using the double underscore lookup syntax.
>>> from django.db.models import CharField
>>> from django.db.models.functions import Length
>>> CharField.register_lookup(Length)
>>> Company.objects.order_by("name__length")

# Boolean expression can be used directly in filters.
>>> from django.db.models import Exists, OuterRef
>>> Company.objects.filter(
...     Exists(Employee.objects.filter(company=OuterRef("pk"), salary__gt=10))
... )

# Lookup expressions can also be used directly in filters
>>> Company.objects.filter(GreaterThan(F("num_employees"), F("num_chairs")))
# or annotations.
>>> Company.objects.annotate(
...     need_chairs=GreaterThan(F("num_employees"), F("num_chairs")),
... )
```

## 内置表达式

> **备注**
>
> 这些表达式定义在 `django.db.models.expressions` 和 `django.db.models.aggregates` 中，但为了方便，它们可以从 [`django.db.models`](../../../topics/db/models/index.md#module-django.db.models) 导入并使用。

### `F()` 表达式

**class F[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/expressions.py#L882)**

`F()` 对象表示一个模型字段的值、模型字段的转换值或注解列。它使得引用模型字段值并用它们执行数据库操作成为可能，而无需真正将值从数据库中取出放到 Python 内存里。

相反，Django 使用 `F()` 对象生成一个 SQL 表达式，在数据库层面描述所需的操作。

我们用一个例子来试一下。通常，人们可能会这样做：

```python
# Tintin filed a news story!
reporter = Reporters.objects.get(name="Tintin")
reporter.stories_filed += 1
reporter.save()
```

这里，我们把 `reporter.stories_filed` 的值从数据库中取出到内存，用熟悉的 Python 运算符操作它，然后把对象保存回数据库。但我们其实也可以这样做：

```python
from django.db.models import F

reporter = Reporters.objects.get(name="Tintin")
reporter.stories_filed = F("stories_filed") + 1
reporter.save()
```

尽管 `reporter.stories_filed = F('stories_filed') + 1` 看起来像把值赋给实例属性的普通 Python 赋值，实际上它是一个描述数据库操作的 SQL 构造。

当 Django 遇到 `F()` 实例时，它会覆盖标准 Python 运算符来创建一个封装的 SQL 表达式；在这个例子中，该表达式指示数据库对 `reporter.stories_filed` 所代表的数据库字段执行自增。

无论 `reporter.stories_filed` 当前或曾经的值是什么，Python 永远都不会知道——它完全由数据库处理。Python 通过 Django 的 `F()` 类所做的全部事情，就是创建引用该字段并描述该操作的 SQL 语法。

除了像上面那样用于单实例上的操作之外，`F()` 还可以与 `update()` 一起使用，对 `QuerySet` 执行批量更新。这把我们上面使用的两个查询——`get()` 和 [`save()`](../instances/index.md#django.db.models.Model.save)——缩减为一个：

```python
reporter = Reporters.objects.filter(name="Tintin")
reporter.update(stories_filed=F("stories_filed") + 1)
```

我们还可以使用 [`update()`](../querysets/index.md#django.db.models.query.QuerySet.update) 来对多个对象的字段值执行自增——这可能比把它们全部从数据库取到 Python 中、逐个循环、增大每个对象的字段值再逐个保存回数据库要快得多：

```python
Reporter.objects.update(stories_filed=F("stories_filed") + 1)
```

因此，`F()` 可以提供性能上的优势，因为它：

- 让数据库而不是 Python 来完成工作
- 减少了某些操作所需的查询次数

#### 对 `F()` 表达式进行切片

对于基于字符串的字段、基于文本的字段以及 [`ArrayField`](../../contrib/postgres/fields/index.md#django.contrib.postgres.fields.ArrayField)，你可以使用 Python 的数组切片语法。索引从 0 开始。不支持 `slice` 的 `step` 参数和负索引。例如：

```pycon
>>> # Replacing a name with a substring of itself.
>>> writer = Writers.objects.get(name="Priyansh")
>>> writer.name = F("name")[1:5]
>>> writer.save()
>>> writer.name
'riya'
```

#### 使用 `F()` 避免竞态条件

`F()` 的另一个有用好处是：让数据库而不是 Python 来更新字段值，可以避免*竞态条件*。

如果两个 Python 线程执行上面第一个例子中的代码，一个线程可能在另一个线程已经从数据库中取出字段值之后才取出、递增并保存该字段的值。第二个线程保存的值将基于原始值；第一个线程的工作就丢失了。

如果由数据库负责更新字段，这个过程就更稳健：它只会在执行 [`save()`](../instances/index.md#django.db.models.Model.save) 或 `update()` 时基于数据库中该字段的值来更新字段，而不是基于实例被取出时的值。

#### `F()` 赋值会在 `Model.save()` 之后刷新

在支持该功能的数据库后端上（SQLite、PostgreSQL 和 Oracle），赋给模型字段的 `F()` 对象会在 [`save()`](../instances/index.md#django.db.models.Model.save) 时从数据库刷新，且不会产生后续查询；在其他后端上（MySQL 或 MariaDB）则会被延迟处理。例如：

```pycon
>>> reporter = Reporters.objects.get(name="Tintin")
>>> reporter.stories_filed = F("stories_filed") + 1
>>> reporter.save()
>>> reporter.stories_filed  # This triggers a refresh query on MySQL/MariaDB.
14  # Assuming the database value was 13 when the object was saved.
```

Django 6.0 中变更：

在之前的 Django 版本中，`F()` 对象不会在 [`save()`](../instances/index.md#django.db.models.Model.save) 时从数据库刷新，导致每次保存实例时它们都会被求值并持久化。

#### 在过滤中使用 `F()`

`F()` 在 `QuerySet` 过滤中也很有用，它使得可以基于字段值而非 Python 值来按条件过滤一组对象。

这在 [在查询中使用 F() 表达式](../../../topics/db/queries/index.md#using-f-expressions-in-filters) 中有文档说明。

#### 在注解中使用 `F()`

`F()` 可用于通过将不同字段进行算术组合，在模型上创建动态字段：

```python
company = Company.objects.annotate(chairs_needed=F("num_employees") - F("num_chairs"))
```

如果你组合的字段类型不同，就需要告诉 Django 将返回什么类型的字段。大多数表达式为此支持 [output_field](#output-field)，但由于 `F()` 不支持，你需要用 [`ExpressionWrapper`](#django.db.models.ExpressionWrapper) 包装该表达式：

```python
from django.db.models import DateTimeField, ExpressionWrapper, F

Ticket.objects.annotate(
    expires=ExpressionWrapper(
        F("active_at") + F("duration"), output_field=DateTimeField()
    )
)
```

当引用诸如 `ForeignKey` 之类的关系字段时，`F()` 返回的是主键值，而不是模型实例：

```pycon
>>> car = Company.objects.annotate(built_by=F("manufacturer"))[0]
>>> car.manufacturer
<Manufacturer: Toyota>
>>> car.built_by
3
```

#### 使用 `F()` 对空值排序

使用 `F()` 以及 [`Expression.asc()`](#django.db.models.Expression.asc) 或 [`desc()`](#django.db.models.Expression.desc) 的 `nulls_first` 或 `nulls_last` 关键字参数来控制字段空值的排序。默认情况下，排序取决于你的数据库。

例如，要将尚未联系过的公司（`last_contacted` 为空）排在已联系过的公司之后：

```python
from django.db.models import F

Company.objects.order_by(F("last_contacted").desc(nulls_last=True))
```

#### 在逻辑运算中使用 `F()`

输出 `BooleanField` 的 `F()` 表达式可以用取反运算符 `~F()` 进行逻辑取反。例如，要交换公司的激活状态：

```python
from django.db.models import F

Company.objects.update(is_active=~F("is_active"))
```

### `Func()` 表达式

`Func()` 表达式是所有涉及数据库函数（如 `COALESCE` 和 `LOWER`）或聚合（如 `SUM`）的表达式的基类型。它们可以直接使用：

```python
from django.db.models import F, Func

queryset.annotate(field_lower=Func(F("field"), function="LOWER"))
```

也可以用来构建一个数据库函数库：

```python
class Lower(Func):
    function = "LOWER"

queryset.annotate(field_lower=Lower("field"))
```

但这两种情况都会产生一个查询集，其中每个模型都被附加一个额外的属性 `field_lower`，它大致由下面的 SQL 生成：

```sql
SELECT
    ...
    LOWER("db_table"."field") as "field_lower"
```

参见 [数据库函数](../database-functions/index.md) 获取内置数据库函数列表。

`Func` 的 API 如下：

**class Func(**expressions*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/expressions.py#L1054)**

**function**

一个类属性，描述将要生成的函数。具体来说，`function` 会作为 `function` 占位符插入到 [`template`](#django.db.models.Func.template) 中。默认为 `None`。

**template**

一个类属性，是一个格式字符串，描述为该函数生成的 SQL。默认为 `'%(function)s(%(expressions)s)'`。

如果你构造像 `strftime('%W', 'date')` 这样的 SQL，并且需要在查询中使用字面量 `%` 字符，请在 `template` 属性中把它写成四遍（`%%%%`），因为该字符串会被插值两次：一次是在 `as_sql()` 中的模板插值，另一次是在数据库游标中带查询参数的 SQL 插值。

**arg_joiner**

一个类属性，表示用于连接 `expressions` 列表的字符。默认为 `', '`。

**arity**

一个类属性，表示该函数接受的参数个数。如果设置了该属性，但调用函数时传入的表达式数量不同，将引发 `TypeError`。默认为 `None`。

**as_sql(*compiler*, *connection*, *function=None*, *template=None*, *arg_joiner=None*, ***extra_context*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/expressions.py#L1097)**

生成数据库函数的 SQL 片段。返回一个元组 `(sql, params)`，其中 `sql` 是 SQL 字符串，`params` 是查询参数列表或元组。

`as_vendor()` 方法应使用 `function`、`template`、`arg_joiner` 以及任何其他 `**extra_context` 参数来按需定制 SQL。例如：

**django/db/models/functions.py**

```python
class ConcatPair(Func):
    ...
    function = "CONCAT"
    ...

    def as_mysql(self, compiler, connection, **extra_context):
        return super().as_sql(
            compiler,
            connection,
            function="CONCAT_WS",
            template="%(function)s('', %(expressions)s)",
            **extra_context,
        )
```

为了避免 SQL 注入漏洞，`extra_context` [不得包含不受信任的用户输入](#avoiding-sql-injection-in-query-expressions)，因为这些值会被插入到 SQL 字符串中，而不是作为查询参数传递（那样数据库驱动会对它们进行转义）。

`*expressions` 参数是一个位置表达式列表，函数将作用于这些表达式。这些表达式会被转换为字符串，用 `arg_joiner` 连接，然后作为 `expressions` 占位符插入到 `template` 中。

位置参数可以是表达式或 Python 值。字符串被视作列引用，会被包装成 `F()` 表达式，而其他值会被包装成 `Value()` 表达式。

`**extra` 关键字参数是可以插入到 `template` 属性中的 `key=value` 对。为了避免 SQL 注入漏洞，`extra` [不得包含不受信任的用户输入](#avoiding-sql-injection-in-query-expressions)，因为这些值会被插入到 SQL 字符串中，而不是作为查询参数传递（那样数据库驱动会对它们进行转义）。

`function`、`template` 和 `arg_joiner` 关键字可用于替换同名属性，而无需定义自己的类。[output_field](#output-field) 可用于定义预期的返回类型。

> **清理用于配置查询表达式的输入**
>
> 内置数据库函数（例如 [`Cast`](../database-functions/index.md#django.db.models.functions.Cast)）在诸如 `output_field` 之类的参数是以位置参数提供还是只能用关键字提供这一点上各不相同。对于 `output_field` 以及其他若干情况，输入最终会作为关键字参数到达 `Func()`，因此避免用不受信任的用户输入构造关键字参数这一建议，同样适用于这些参数，就如同适用于 `**extra` 一样。

### `Aggregate()` 表达式

聚合表达式是 [Func() 表达式](#func-expressions) 的一种特例，它告知查询需要一个 `GROUP BY` 子句。所有 [聚合函数](../querysets/index.md#aggregation-functions)，如 `Sum()` 和 `Count()`，都继承自 `Aggregate()`。

由于 `Aggregate` 是表达式并且会包装表达式，你可以表示一些复杂的计算：

```python
from django.db.models import Count

Company.objects.annotate(
    managers_required=(Count("num_employees") / 4) + Count("num_managers")
)
```

`Aggregate` 的 API 如下：

**class Aggregate(**expressions*, *output_field=None*, *distinct=False*, *filter=None*, *default=None*, *order_by=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/aggregates.py#L75)**

**template**

一个类属性，是一个格式字符串，描述为该聚合生成的 SQL。默认为 `'%(function)s(%(distinct)s%(expressions)s)'`。

**function**

一个类属性，描述将要生成的聚合函数。具体来说，`function` 会作为 `function` 占位符插入到 [`template`](#django.db.models.Aggregate.template) 中。默认为 `None`。

**window_compatible**

默认为 `True`，因为大多数聚合函数都可以用作 [`Window`](#django.db.models.expressions.Window) 中的源表达式。

**allow_distinct**

一个类属性，决定该聚合函数是否允许传入 `distinct` 关键字参数。如果设为 `False`（默认值），传入 `distinct=True` 时会引发 `TypeError`。

**allow_order_by**

Django 6.0 中新增。

一个类属性，决定该聚合函数是否允许传入 `order_by` 关键字参数。如果设为 `False`（默认值），当 `order_by` 被传入为 `None` 以外的值时，会引发 `TypeError`。

**empty_result_set_value**

默认为 `None`，因为大多数聚合函数作用于空结果集时结果为 `NULL`。

`expressions` 位置参数可以包含表达式、模型字段的转换，或模型字段的名称。它们会被转换为字符串，用作 `template` 中的 `expressions` 占位符。

`distinct` 参数决定是否应针对 `expressions` 的每个不同值（或者对于多个 `expressions`，针对每组值的不同组合）调用聚合函数。该参数仅在 [`allow_distinct`](#django.db.models.Aggregate.allow_distinct) 设为 `True` 的聚合上受支持。

`filter` 参数接受一个 [Q 对象](../querysets/index.md#q-objects)，用于过滤被聚合的行。示例用法参见 [条件聚合](../conditional-expressions/index.md#conditional-aggregation) 和 [对注解进行过滤](../../../topics/db/aggregation/index.md#filtering-on-annotations)。

`order_by` 参数的行为类似于 [`order_by()`](../querysets/index.md#django.db.models.query.QuerySet.order_by) 函数的 `field_names` 输入，接受一个字段名（可选带 `"-"` 前缀，表示降序）或一个表达式（或字符串和/或表达式的元组或列表），用于指定结果中元素的排序。

`default` 参数接受一个值，该值将随聚合一并传递给 [`Coalesce`](../database-functions/index.md#django.db.models.functions.Coalesce)。当查询集（或分组）中没有任何条目时，这有助于指定一个 `None` 以外的返回值。

`**extra` 关键字参数是可以插入到 `template` 属性中的 `key=value` 对。

Django 6.0 中变更：

添加了 `order_by` 参数。

### 创建自己的聚合函数

你也可以创建自己的聚合函数。至少需要定义 `function`，但你也可以完全自定义生成的 SQL。这里有一个简短的例子：

```python
from django.db.models import Aggregate

class Sum(Aggregate):
    # Supports SUM(ALL field).
    function = "SUM"
    template = "%(function)s(%(all_values)s%(expressions)s)"
    allow_distinct = False
    arity = 1

    def __init__(self, expression, all_values=False, **extra):
        super().__init__(expression, all_values="ALL " if all_values else "", **extra)
```

### `Value()` 表达式

**class Value(*value*, *output_field=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/expressions.py#L1148)**

`Value()` 对象表示表达式最小的可能组成部分：一个简单的值。当你需要在表达式中表示整数、布尔值或字符串的值时，可以将该值包装在 `Value()` 中。

你很少需要直接使用 `Value()`。当你编写表达式 `F('field') + 1` 时，Django 会隐式地把 `1` 包装进 `Value()`，从而允许在更复杂的表达式中使用简单的值。当你想要把一个字符串传给表达式时，就需要使用 `Value()`。大多数表达式会把字符串参数解释为字段名，例如 `Lower('name')`。

`value` 参数描述要包含在表达式中的值，例如 `1`、`True` 或 `None`。Django 知道如何将这些 Python 值转换为相应的数据库类型。

如果没有指定 [output_field](#output-field)，对于许多常见类型，它会根据所提供 `value` 的类型推断出来。例如，传入 [`datetime.datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime) 实例作为 `value` 时，`output_field` 默认为 [`DateTimeField`](../fields/index.md#django.db.models.DateTimeField)。

### `ExpressionWrapper()` 表达式

**class ExpressionWrapper(*expression*, *output_field*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/expressions.py#L1548)**

`ExpressionWrapper` 包围另一个表达式，并提供对其他表达式可能不具备的属性（例如 [output_field](#output-field)）的访问。当对类型不同的 `F()` 表达式使用算术运算时（如 [在注解中使用 F()](#using-f-with-annotations) 中所述），就需要 `ExpressionWrapper`。

> **不执行数据库类型转换**
>
> `ExpressionWrapper` 只为 ORM 设置输出字段，并不执行任何数据库层面的类型转换。要确保从数据库返回特定类型，请改用 [`Cast`](../database-functions/index.md#django.db.models.functions.Cast)。

### `JSONNull()` 表达式

Django 6.1 中新增。

**class JSONNull[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/expressions.py#L1245)**

用于在 [`JSONField`](../fields/index.md#django.db.models.JSONField) 上表示 JSON 标量 `null` 的专门表达式。

用法示例参见 [存储和查询 None](../../../topics/db/queries/index.md#storing-and-querying-for-none)。

### 条件表达式

条件表达式允许你在查询中使用 [`if`](https://docs.python.org/3/reference/compound_stmts.html#if) … [`elif`](https://docs.python.org/3/reference/compound_stmts.html#elif) … [`else`](https://docs.python.org/3/reference/compound_stmts.html#else) 逻辑。Django 原生支持 SQL `CASE` 表达式。更多细节参见 [条件表达式](../conditional-expressions/index.md)。

### `Subquery()` 表达式

**class Subquery(*queryset*, *output_field=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/expressions.py#L1818)**

你可以使用 `Subquery` 表达式向 `QuerySet` 添加显式子查询。

例如，为每篇帖子注解该帖子最新一条评论作者的电子邮件地址：

```pycon
>>> from django.db.models import OuterRef, Subquery
>>> newest = Comment.objects.filter(post=OuterRef("pk")).order_by("-created_at")
>>> Post.objects.annotate(newest_commenter_email=Subquery(newest.values("email")[:1]))
```

在 PostgreSQL 上，SQL 看起来像这样：

```sql
SELECT "post"."id", (
    SELECT U0."email"
    FROM "comment" U0
    WHERE U0."post_id" = ("post"."id")
    ORDER BY U0."created_at" DESC LIMIT 1
) AS "newest_commenter_email" FROM "post"
```

> **备注**
>
> 本节中的示例旨在展示如何强制 Django 执行子查询。在某些情况下，可能可以编写一个等价的查询集，以更清晰或更高效的方式完成同样的任务。

#### 从外层查询集引用列

**class OuterRef(*field*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/expressions.py#L983)**

当 `Subquery` 中的查询集需要引用外层查询的字段或其转换时，使用 `OuterRef`。它的作用类似于 [`F`](#django.db.models.F) 表达式，区别在于检查它是否引用有效字段的操作要等到外层查询集被解析时才进行。

`OuterRef` 的实例可以与嵌套的 `Subquery` 实例结合使用，以引用并非直接父级的外层查询集。例如，下面这个查询集需要位于一对嵌套的 `Subquery` 实例中才能正确解析：

```pycon
>>> Book.objects.filter(author=OuterRef(OuterRef("pk")))
```

#### 将子查询限制为单列

有时必须从 `Subquery` 返回单列，例如，要将 `Subquery` 用作 `__in` 查找的目标。要返回过去一天内发布的所有帖子的评论：

```pycon
>>> from datetime import timedelta
>>> from django.utils import timezone
>>> one_day_ago = timezone.now() - timedelta(days=1)
>>> posts = Post.objects.filter(published_at__gte=one_day_ago)
>>> Comment.objects.filter(post__in=Subquery(posts.values("pk")))
```

在这种情况下，子查询必须使用 [`values()`](../querysets/index.md#django.db.models.query.QuerySet.values) 只返回单列：帖子的主键。

#### 将子查询限制为单行

为了防止子查询返回多行，可使用查询集的切片（`[:1]`）：

```pycon
>>> subquery = Subquery(newest.values("email")[:1])
>>> Post.objects.annotate(newest_commenter_email=subquery)
```

在这种情况下，子查询必须只返回单列*并且*只返回单行：最近创建的评论的电子邮件地址。

（使用 [`get()`](../querysets/index.md#django.db.models.query.QuerySet.get) 而不是切片会失败，因为在查询集被用于 `Subquery` 中之前，`OuterRef` 无法被解析。）

#### `Exists()` 子查询

**class Exists(*queryset*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/expressions.py#L1889)**

`Exists` 是 `Subquery` 的子类，使用 SQL `EXISTS` 语句。在许多情况下，它的性能会优于子查询，因为数据库在找到第一个匹配行时就可以停止对子查询的求值。

例如，为每篇帖子注解它在过去一天内是否有评论：

```pycon
>>> from django.db.models import Exists, OuterRef
>>> from datetime import timedelta
>>> from django.utils import timezone
>>> one_day_ago = timezone.now() - timedelta(days=1)
>>> recent_comments = Comment.objects.filter(
...     post=OuterRef("pk"),
...     created_at__gte=one_day_ago,
... )
>>> Post.objects.annotate(recent_comment=Exists(recent_comments))
```

在 PostgreSQL 上，SQL 看起来像这样：

```sql
SELECT "post"."id", "post"."published_at", EXISTS(
    SELECT (1) as "a"
    FROM "comment" U0
    WHERE (
        U0."created_at" >= YYYY-MM-DD HH:MM:SS AND
        U0."post_id" = "post"."id"
    )
    LIMIT 1
) AS "recent_comment" FROM "post"
```

没有必要强制 `Exists` 引用单列，因为列会被丢弃并返回布尔结果。同样，由于在 SQL `EXISTS` 子查询中排序并不重要且只会降低性能，因此排序会被自动移除。

你可以使用 `~Exists()` 通过 `NOT EXISTS` 进行查询。

#### 对 `Subquery()` 或 `Exists()` 表达式进行过滤

返回布尔值的 `Subquery()` 以及 `Exists()` 可以用作 [`When`](../conditional-expressions/index.md#django.db.models.expressions.When) 表达式中的 `condition`，或直接用于过滤查询集：

```pycon
>>> recent_comments = Comment.objects.filter(...)  # From above
>>> Post.objects.filter(Exists(recent_comments))
```

这将确保子查询不会被添加到 `SELECT` 列中，从而可能带来更好的性能。

#### 在 `Subquery` 表达式中使用聚合

聚合可以在 `Subquery` 中使用，但需要 [`filter()`](../querysets/index.md#django.db.models.query.QuerySet.filter)、[`values()`](../querysets/index.md#django.db.models.query.QuerySet.values) 和 [`annotate()`](../querysets/index.md#django.db.models.query.QuerySet.annotate) 的特定组合才能使子查询分组正确。

假设两个模型都有一个 `length` 字段，要找出帖子长度大于所有评论合计总长度的帖子：

```pycon
>>> from django.db.models import OuterRef, Subquery, Sum
>>> comments = Comment.objects.filter(post=OuterRef("pk")).order_by().values("post")
>>> total_comments = comments.annotate(total=Sum("length")).values("total")
>>> Post.objects.filter(length__gt=Subquery(total_comments))
```

最初的 `filter(...)` 将子查询限制在相关参数上。`order_by()` 移除了 `Comment` 模型上的默认 [`ordering`](../options/index.md#django.db.models.Options.ordering)（如果有）。`values('post')` 按 `Post` 对评论进行聚合。最后，`annotate(...)` 执行聚合。这些查询集方法的应用顺序很重要。在这个例子中，由于子查询必须限制为单列，因此需要 `values('total')`。

这是在 `Subquery` 中执行聚合的唯一方式，因为使用 [`aggregate()`](../querysets/index.md#django.db.models.query.QuerySet.aggregate) 会尝试对查询集求值（如果存在 `OuterRef`，这将无法解析）。

### 原生 SQL 表达式

**class RawSQL(*sql*, *params*, *output_field=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/expressions.py#L1268)**

有时数据库表达式难以轻松表达复杂的 `WHERE` 子句。在这些边缘情况下，使用 `RawSQL` 表达式。例如：

```pycon
>>> from django.db.models.expressions import RawSQL
>>> queryset.annotate(val=RawSQL("select col from sometable where othercol = %s", (param,)))
```

这些额外的查找可能无法移植到不同的数据库引擎（因为你显式地编写了 SQL 代码），并且违反了 DRY 原则，因此应尽可能避免使用它们。

`RawSQL` 表达式也可以用作 `__in` 过滤的目标：

```pycon
>>> queryset.filter(id__in=RawSQL("select id from sometable where col = %s", (param,)))
```

> **警告**
>
> 为了防止 [SQL 注入攻击](https://en.wikipedia.org/wiki/SQL_injection)，你必须使用 `params` 对用户能够控制的任何参数进行转义。`params` 是必需参数，以迫使你确认自己没有用用户提供的数据对 SQL 进行插值。
>
> 另外，你绝不能在 SQL 字符串中给占位符加引号。下面这个例子由于 `%s` 周围的引号而容易受到 SQL 注入攻击：
>
> ```python
> RawSQL("select col from sometable where othercol = '%s'")  # unsafe!
> ```
>
> 你可以阅读更多关于 Django [SQL 注入防护](../../../topics/security/index.md#sql-injection-protection) 如何工作的信息。

### 窗口函数

窗口函数提供了一种在分区上应用函数的方法。与为 group by 定义的每个集合计算最终结果的普通聚合函数不同，窗口函数在[帧](#window-frames)和分区上操作，并为每一行计算结果。

你可以在同一个查询中指定多个窗口，在 Django ORM 中这相当于在 [QuerySet.annotate()](../../../topics/db/aggregation/index.md) 调用中包含多个表达式。ORM 不使用命名窗口，它们只是所选列的一部分。

**class Window(*expression*, *partition_by=None*, *order_by=None*, *frame=None*, *output_field=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/expressions.py#L2022)**

**template**

默认为 `%(expression)s OVER (%(window)s)`。如果只提供 `expression` 参数，窗口子句将为空白。

`Window` 类是 `OVER` 子句的主要表达式。

`expression` 参数是一个[窗口函数](../database-functions/index.md#window-functions)、一个[聚合函数](../querysets/index.md#aggregation-functions)，或一个在窗口子句中兼容的表达式。

`partition_by` 参数接受一个表达式或表达式序列（列名应包装在 `F` 对象中），用于控制行的分区。分区会缩小用于计算结果集的行范围。

[output_field](#output-field) 可以通过参数指定，也可以由表达式指定。

`order_by` 参数接受一个表达式（可在其上调用 [`asc()`](#django.db.models.Expression.asc) 和 [`desc()`](#django.db.models.Expression.desc)）、一个字段名字符串（可选带 `"-"` 前缀，表示降序），或一个由字符串和/或表达式组成的元组或列表。排序控制表达式应用的顺序。例如，如果你对分区中的行求和，第一个结果是第一行的值，第二个是第一行和第二行之和。

`frame` 参数指定在计算中还应使用哪些其他行。细节参见[帧](#window-frames)。

例如，为每部电影注解同一制片厂、同一类型、同一年份的电影的平均评分：

```pycon
>>> from django.db.models import Avg, F, Window
>>> Movie.objects.annotate(
...     avg_rating=Window(
...         expression=Avg("rating"),
...         partition_by=[F("studio"), F("genre")],
...         order_by="released__year",
...     ),
... )
```

这让你可以检查一部电影的评分是否优于或劣于同类影片。

你可能想在同一窗口（即相同的分区和帧）上应用多个表达式。例如，你可以在同一查询中使用三个窗口函数，将前面的例子修改为同时包含每部电影所在组（相同制片厂、类型和发行年份）中的最高和最低评分。前面例子中的分区和排序被提取到一个字典中以减少重复：

```pycon
>>> from django.db.models import Avg, F, Max, Min, Window
>>> window = {
...     "partition_by": [F("studio"), F("genre")],
...     "order_by": "released__year",
... }
>>> Movie.objects.annotate(
...     avg_rating=Window(
...         expression=Avg("rating"),
...         **window,
...     ),
...     best=Window(
...         expression=Max("rating"),
...         **window,
...     ),
...     worst=Window(
...         expression=Min("rating"),
...         **window,
...     ),
... )
```

只要查找不是析取的（不以 `OR` 或 `XOR` 作为连接符），并且针对的是执行聚合的查询集，就支持对窗口函数进行过滤。

例如，一个依赖聚合、并对窗口函数和字段使用 `OR` 过滤的查询是不受支持的。在聚合之后应用组合谓词可能会导致通常会被排除在分组之外的行被包含进来：

```pycon
>>> qs = Movie.objects.annotate(
...     category_rank=Window(Rank(), partition_by="category", order_by="-rating"),
...     scenes_count=Count("actors"),
... ).filter(Q(category_rank__lte=3) | Q(title__contains="Batman"))
>>> list(qs)
NotImplementedError: Heterogeneous disjunctive predicates against window functions
are not implemented when performing conditional aggregation.
```

在 Django 内置的数据库后端中，MySQL、PostgreSQL 和 Oracle 支持窗口表达式。不同的数据库对不同的窗口表达式特性的支持各不相同。例如，[`asc()`](#django.db.models.Expression.asc) 和 [`desc()`](#django.db.models.Expression.desc) 中的选项可能不受支持。请按需查阅你所使用数据库的文档。

#### 帧

对于窗口帧，你可以选择基于范围的行序列，或一个普通的行序列。

**class ValueRange(*start=None*, *end=None*, *exclusion=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/expressions.py#L2233)**

**frame_type**

该属性设为 `'RANGE'`。

PostgreSQL 对 `ValueRange` 的支持有限，只支持使用标准的起点和终点，例如 `CURRENT ROW` 和 `UNBOUNDED
FOLLOWING`。

**class RowRange(*start=None*, *end=None*, *exclusion=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/expressions.py#L2226)**

**frame_type**

该属性设为 `'ROWS'`。

两个类都使用以下模板返回 SQL：

```sql
%(frame_type)s BETWEEN %(start)s AND %(end)s
```

**class WindowFrameExclusion[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/expressions.py#L2129)**

**CURRENT_ROW**

**GROUP**

**TIES**

**NO_OTHERS**

在受支持的数据库上，`exclusion` 参数允许从窗口帧中排除行（[`CURRENT_ROW`](#django.db.models.expressions.WindowFrameExclusion.CURRENT_ROW)）、组（[`GROUP`](#django.db.models.expressions.WindowFrameExclusion.GROUP)）和对等行（[`TIES`](#django.db.models.expressions.WindowFrameExclusion.TIES)）：

```sql
%(frame_type)s BETWEEN %(start)s AND %(end)s EXCLUDE %(exclusion)s
```

帧会缩小用于计算结果的行范围。它们从某个起点移动到某个指定的终点。帧可以带分区或不带分区使用，但通常最好指定窗口的排序以确保结果确定。在帧中，对等行（peer）是指具有相同值的行，如果没有排序子句，则指所有行。

帧的默认起点是 `UNBOUNDED PRECEDING`，即分区的第一行。终点总是被显式包含在 ORM 生成的 SQL 中，默认为 `UNBOUNDED FOLLOWING`。默认帧包含从分区开始到集合最后一行之间的所有行。

`start` 和 `end` 参数可接受的值为 `None`、整数或零。`start` 为负整数会得到 `N PRECEDING`，而 `None` 会得到 `UNBOUNDED PRECEDING`。在 `ROWS` 模式下，`start` 可以使用正整数，得到 `N FOLLOWING`。`end` 接受正整数，得到 `N FOLLOWING`。在 `ROWS` 模式下，`end` 可以使用负整数，得到 `N PRECEDING`。对于 `start` 和 `end`，零都会返回 `CURRENT ROW`。

`CURRENT ROW` 所包含的内容存在差异。在 `ROWS` 模式下指定时，帧以当前行开始或结束。在 `RANGE` 模式下指定时，帧按排序子句以第一个或最后一个对等行开始或结束。因此，`RANGE CURRENT ROW` 会对具有排序所指定的相同值的行求值表达式。由于模板同时包含 `start` 和 `end` 点，这可以表示为：

```python
ValueRange(start=0, end=0)
```

如果把一部电影的“对等行”定义为同一制片厂、同一类型、同一年份发行的电影，那么这个 `RowRange` 示例会为每部电影注解其前后各两部对等影片的平均评分：

```pycon
>>> from django.db.models import Avg, F, RowRange, Window
>>> Movie.objects.annotate(
...     avg_rating=Window(
...         expression=Avg("rating"),
...         partition_by=[F("studio"), F("genre")],
...         order_by="released__year",
...         frame=RowRange(start=-2, end=2),
...     ),
... )
```

如果数据库支持，你可以基于分区中某个表达式的值来指定起点和终点。如果 `Movie` 模型的 `released` 字段存储每部电影的发行月份，那么这个 `ValueRange` 示例会为每部电影注解在它之前十二个月到之后十二个月之间发行的对等影片的平均评分：

```pycon
>>> from django.db.models import Avg, F, ValueRange, Window
>>> Movie.objects.annotate(
...     avg_rating=Window(
...         expression=Avg("rating"),
...         partition_by=[F("studio"), F("genre")],
...         order_by="released__year",
...         frame=ValueRange(start=-12, end=12),
...     ),
... )
```

## 技术信息

下面你会找到一些对库作者可能有用的技术实现细节。下面的技术 API 和示例将帮助你创建通用查询表达式，以扩展 Django 提供的内置功能。

### 表达式 API

查询表达式实现了 [查询表达式 API](../lookups/index.md#query-expression)，但也公开了下面列出的若干额外方法和属性。所有查询表达式都必须继承 `Expression()` 或相关的子类。

当一个查询表达式包装另一个表达式时，它负责在被包装的表达式上调用适当的方法。

**class Expression[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/expressions.py#L520)**

**allowed_default**

告诉 Django 该表达式可用于 [`Field.db_default`](../fields/index.md#django.db.models.Field.db_default)。默认为 `False`。

**constraint_validation_compatible**

告诉 Django 该表达式可用于约束验证期间。`constraint_validation_compatible` 设为 `False` 的表达式必须只有一个源表达式。默认为 `True`。

**contains_aggregate**

告诉 Django 该表达式包含聚合，因此需要向查询添加 `GROUP BY` 子句。

**contains_over_clause**

告诉 Django 该表达式包含 [`Window`](#django.db.models.expressions.Window) 表达式。例如，它用于禁止在修改数据的查询中使用窗口函数表达式。

**filterable**

告诉 Django 该表达式可以在 [`QuerySet.filter()`](../querysets/index.md#django.db.models.query.QuerySet.filter) 中被引用。默认为 `True`。

**window_compatible**

告诉 Django 该表达式可以用作 [`Window`](#django.db.models.expressions.Window) 中的源表达式。默认为 `False`。

**empty_result_set_value**

告诉 Django 当该表达式用于在空结果集上应用函数时应返回哪个值。默认为 [`NotImplemented`](https://docs.python.org/3/builtins/constants.html#NotImplemented)，这会强制表达式在数据库上计算。

**set_returning**

告诉 Django 该表达式包含一个返回集合的函数，从而强制进行子查询求值。例如，它用于允许某些 Postgres 返回集合的函数（如 `JSONB_PATH_QUERY`、`UNNEST` 等）跳过优化，并在注解自身产生行时被正确求值。默认为 `False`。

**allows_composite_expressions**

告诉 Django 该表达式允许复合表达式，例如用于支持[复合主键](../../../topics/composite-primary-key/index.md#cpk-and-database-functions)。默认为 `False`。

**resolve_expression(*query=None*, *allow_joins=True*, *reuse=None*, *summarize=False*, *for_save=False*)**

提供在表达式被添加到查询之前对其进行任何预处理或验证的机会。还必须对任何嵌套表达式调用 `resolve_expression()`。应返回带有所需变换的 `self` 的 `copy()`。

`query` 是后端查询实现。

`allow_joins` 是一个布尔值，允许或拒绝在查询中使用连接。

`reuse` 是一组可复用的连接，用于多连接场景。

`summarize` 是一个布尔值，为 `True` 时表示正在计算的查询是终端聚合查询。

`for_save` 是一个布尔值，为 `True` 时表示正在执行的查询正在执行创建或更新。

**get_source_expressions()**

返回内部表达式的有序列表。例如：

```pycon
>>> Sum(F("foo")).get_source_expressions()
[F('foo')]
```

**set_source_expressions(*expressions*)**

接受一个表达式列表并存储它们，以便 `get_source_expressions()` 可以返回它们。

**relabeled_clone(*change_map*)**

返回 `self` 的克隆（副本），并重新标记任何列别名。列别名在创建子查询时会被重命名。还应对任何嵌套表达式调用 `relabeled_clone()` 并赋值给克隆。

`change_map` 是一个将旧别名映射到新别名的字典。

示例：

```python
def relabeled_clone(self, change_map):
    clone = copy.copy(self)
    clone.expression = self.expression.relabeled_clone(change_map)
    return clone
```

**convert_value(*value*, *expression*, *connection*)**

一个钩子，允许表达式将 `value` 强制转换为更合适的类型。

`expression` 与 `self` 相同。

**get_group_by_cols()**

负责返回该表达式所引用的列的列表。应对任何嵌套表达式调用 `get_group_by_cols()`。特别是 `F()` 对象持有对列的引用。

**asc(*nulls_first=None*, *nulls_last=None*)**

返回可以按升序排序的表达式。

`nulls_first` 和 `nulls_last` 定义空值如何排序。示例用法参见 [使用 F() 对空值排序](#using-f-to-sort-null-values)。

**desc(*nulls_first=None*, *nulls_last=None*)**

返回可以按降序排序的表达式。

`nulls_first` 和 `nulls_last` 定义空值如何排序。示例用法参见 [使用 F() 对空值排序](#using-f-to-sort-null-values)。

**reverse_ordering()**

返回经过必要修改以在 `order_by` 调用中反转排序顺序的 `self`。例如，实现 `NULLS LAST` 的表达式会将其值改为 `NULLS FIRST`。只有实现了类似 `OrderBy` 的排序顺序的表达式才需要修改。当对查询集调用 [`reverse()`](../querysets/index.md#django.db.models.query.QuerySet.reverse) 时会调用此方法。

### 编写自己的查询表达式

你可以编写自己的查询表达式类，使用并与其他查询表达式集成。让我们通过编写一个 `COALESCE` SQL 函数的实现来逐步走一遍示例，而不使用内置的 [Func() 表达式](#func-expressions)。

`COALESCE` SQL 函数被定义为接受一个列或值的列表。它将返回第一个不是 `NULL` 的列或值。

我们首先定义用于 SQL 生成的模板，以及一个 `__init__()` 方法来设置一些属性：

```python
from django.db.models import Expression

class Coalesce(Expression):
    template = "COALESCE( %(expressions)s )"

    def __init__(self, expressions, output_field):
        super().__init__(output_field=output_field)
        if len(expressions) < 2:
            raise ValueError("expressions must have at least 2 elements")
        for expression in expressions:
            if not hasattr(expression, "resolve_expression"):
                raise TypeError("%r is not an Expression" % expression)
        self.expressions = expressions
```

我们对参数做一些基本验证，包括要求至少 2 个列或值，并确保它们是表达式。我们在这里要求 [output_field](#output-field)，以便 Django 知道将最终结果赋给哪种模型字段。

现在我们实现预处理和验证。由于此时我们没有任何自己的验证，我们委托给嵌套表达式：

```python
def resolve_expression(
    self, query=None, allow_joins=True, reuse=None, summarize=False, for_save=False
):
    c = self.copy()
    c.is_summary = summarize
    for pos, expression in enumerate(self.expressions):
        c.expressions[pos] = expression.resolve_expression(
            query, allow_joins, reuse, summarize, for_save
        )
    return c
```

接下来，我们编写负责生成 SQL 的方法：

```python
def as_sql(self, compiler, connection, template=None):
    sql_expressions, sql_params = [], []
    for expression in self.expressions:
        sql, params = compiler.compile(expression)
        sql_expressions.append(sql)
        sql_params.extend(params)
    template = template or self.template
    data = {"expressions": ",".join(sql_expressions)}
    return template % data, tuple(sql_params)

def as_oracle(self, compiler, connection):
    """
    Example of vendor specific handling (Oracle in this case).
    Let's make the function name lowercase.
    """
    return self.as_sql(compiler, connection, template="coalesce( %(expressions)s )")
```

`as_sql()` 方法可以支持自定义关键字参数，允许 `as_vendorname()` 方法覆盖用于生成 SQL 字符串的数据。使用 `as_sql()` 关键字参数进行定制，比在 `as_vendorname()` 方法中修改 `self` 更好，因为后者在不同数据库后端上运行时可能导致错误。如果你的类依赖类属性来定义数据，请考虑在 `as_sql()` 方法中允许覆盖。

我们使用 `compiler.compile()` 方法为每个 `expressions` 生成 SQL，并用逗号将结果连接起来。然后用我们的数据填充模板，并返回 SQL 和参数。

我们还定义了一个特定于 Oracle 后端的自定义实现。如果正在使用 Oracle 后端，将改为调用 `as_oracle()` 函数，而不是 `as_sql()`。

最后，我们实现其余的方法，让我们的查询表达式能与其他查询表达式良好配合：

```python
def get_source_expressions(self):
    return self.expressions

def set_source_expressions(self, expressions):
    self.expressions = expressions
```

让我们看看它如何工作：

```pycon
>>> from django.db.models import F, Value, CharField
>>> qs = Company.objects.annotate(
...     tagline=Coalesce(
...         [F("motto"), F("ticker_name"), F("description"), Value("No Tagline")],
...         output_field=CharField(),
...     )
... )
>>> for c in qs:
...     print("%s: %s" % (c.name, c.tagline))
...
Google: Do No Evil
Apple: AAPL
Yahoo: Internet Company
Django Software Foundation: No Tagline
```

#### 避免 SQL 注入

由于 `Func` 的 `__init__()`（`**extra`）和 `as_sql()`（`**extra_context`）关键字参数是被插入到 SQL 字符串中，而不是作为查询参数传递（那样数据库驱动会对它们进行转义），它们不得包含不受信任的用户输入。

例如，如果 `substring` 由用户提供，这个函数就容易受到 SQL 注入攻击：

```python
from django.db.models import Func

class Position(Func):
    function = "POSITION"
    template = "%(function)s('%(substring)s' in %(expressions)s)"

    def __init__(self, expression, substring):
        # substring=substring is an SQL injection vulnerability!
        super().__init__(expression, substring=substring)
```

这个函数生成不带任何参数的 SQL 字符串。由于 `substring` 作为关键字参数传给 `super().__init__()`，它会在查询发送到数据库之前被插入到 SQL 字符串中。

下面是修正后的重写版本：

```python
class Position(Func):
    function = "POSITION"
    arg_joiner = " IN "

    def __init__(self, expression, substring):
        super().__init__(substring, expression)
```

改为将 `substring` 作为位置参数传递后，它就会作为参数传递给数据库查询。

### 在第三方数据库后端中添加支持

如果你使用的数据库后端对某个函数使用了不同的 SQL 语法，你可以通过在该函数的类上猴子补丁一个新方法来添加支持。

假设我们正在为 Microsoft 的 SQL Server 编写后端，它对 [`Length`](../database-functions/index.md#django.db.models.functions.Length) 函数使用 SQL `LEN` 而不是 `LENGTH`。我们将在 `Length` 类上猴子补丁一个名为 `as_sqlserver()` 的新方法：

```python
from django.db.models.functions import Length

def sqlserver_length(self, compiler, connection):
    return self.as_sql(compiler, connection, function="LEN")

Length.as_sqlserver = sqlserver_length
```

你也可以使用 `as_sql()` 的 `template` 参数来自定义 SQL。

我们使用 `as_sqlserver()`，因为对于该后端，`django.db.connection.vendor` 返回 `sqlserver`。

第三方后端可以在后端包的顶层 `__init__.py` 文件中，或在一个从顶层 `__init__.py` 导入的顶层 `expressions.py` 文件（或包）中注册它们的函数。

对于希望为自己使用的后端打补丁的用户项目，这段代码应该放在 [`AppConfig.ready()`](../../applications/index.md#django.apps.AppConfig.ready) 方法中。
