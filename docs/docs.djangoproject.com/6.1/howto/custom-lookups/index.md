---
source_url: https://docs.djangoproject.com/en/6.1/howto/custom-lookups/
source_hash: sha256:0a48c3a1d55f4b24864afdf43d0be4ad55c7915760477efa4d4718150369a589
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 如何编写自定义查找

Django 提供了各种各样的[内置查找](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#field-lookups)用于过滤（例如 `exact` 和 `icontains`）。本文档说明如何编写自定义查找，以及如何改变现有查找的工作方式。有关查找的 API 参考，请参阅 [Lookup API 参考](https://docs.djangoproject.com/en/6.1/ref/models/lookups/)。

## 一个查找示例

让我们从一个小的自定义查找开始。我们将编写一个自定义查找 `ne`，它的作用与 `exact` 相反。`Author.objects.filter(name__ne='Jack')` 会转换为 SQL：

```sql
"author"."name" <> 'Jack'
```

这个 SQL 与后端无关，因此我们不必担心不同数据库的差异。

让它工作分两步。首先我们需要实现该查找，然后需要告知 Django：

```python
from django.db.models import Lookup

class NotEqual(Lookup):
    lookup_name = "ne"

    def as_sql(self, compiler, connection):
        lhs, lhs_params = self.process_lhs(compiler, connection)
        rhs, rhs_params = self.process_rhs(compiler, connection)
        params = lhs_params + rhs_params
        return "%s <> %s" % (lhs, rhs), params
```

要注册 `NotEqual` 查找，我们需要在希望该查找可用的字段类上调用 `register_lookup`。在这个例子中，该查找对所有 `Field` 子类都有意义，所以我们直接在 `Field` 上注册它：

```python
from django.db.models import Field

Field.register_lookup(NotEqual)
```

查找注册也可以使用装饰器模式完成：

```python
from django.db.models import Field

@Field.register_lookup
class NotEqualLookup(Lookup): ...
```

现在，对于任何字段 `foo`，我们都可以使用 `foo__ne`。你需要确保这一注册在你尝试用它创建任何查询集之前完成。你可以把实现放在 `models.py` 文件中，或者在 `AppConfig` 的 `ready()` 方法中注册该查找。

更仔细地看这个实现，第一个必需的属性是 `lookup_name`。它让 ORM 明白如何解释 `name__ne`，并使用 `NotEqual` 生成 SQL。按照惯例，这些名称总是仅包含字母的小写字符串，但唯一的硬性要求是它不能包含字符串 `__`。

接下来我们需要定义 `as_sql` 方法。它接收一个名为 `compiler` 的 `SQLCompiler` 对象，以及当前活动的数据库连接。`SQLCompiler` 对象没有文档记录，但我们只需要知道它们有一个 `compile()` 方法，该方法返回一个元组，包含 SQL 字符串以及要插值到该字符串中的参数。大多数情况下，你不需要直接使用它，可以把它传给 `process_lhs()` 和 `process_rhs()`。

`Lookup` 处理两个值，`lhs` 和 `rhs`，分别代表左侧和右侧。左侧通常是一个字段引用，但也可以是任何实现了[查询表达式 API](https://docs.djangoproject.com/en/6.1/ref/models/lookups/#query-expression)的对象。右侧是用户提供的值。在示例 `Author.objects.filter(name__ne='Jack')` 中，左侧是对 `Author` 模型的 `name` 字段的引用，而 `'Jack'` 是右侧。

我们调用 `process_lhs` 和 `process_rhs`，使用前面描述的 `compiler` 对象把它们转换成 SQL 所需的值。这些方法返回的元组包含一些 SQL 以及要插值到该 SQL 中的参数，正如我们需要从 `as_sql` 方法返回的形式。在上面的示例中，`process_lhs` 返回 `('"author"."name"', [])`，`process_rhs` 返回 `('"%s"', ['Jack'])`。在这个示例中左侧没有参数，但这取决于我们拥有的对象，所以我们仍然需要把它们包含在返回的参数中。

最后，我们用 `<>` 把这些部分组合成一个 SQL 表达式，并提供查询的所有参数。然后返回一个包含生成的 SQL 字符串和参数的元组。

## 一个转换器示例

上面的自定义查找很棒，但在某些情况下，你可能希望能够把查找串联起来。例如，假设我们正在构建一个想要利用 `abs()` 运算符的应用。我们有一个 `Experiment` 模型，记录起始值、结束值和变化量（start - end）。我们想找出所有变化量等于某个值的实验（`Experiment.objects.filter(change__abs=27)`），或者变化量没有超过某个值的实验（`Experiment.objects.filter(change__abs__lt=27)`）。

> **备注**
>
> 这个例子有些刻意，但它很好地展示了在与数据库后端无关、也不重复 Django 已有功能的前提下可能实现的功能范围。

我们首先编写一个 `AbsoluteValue` 转换器。它会使用 SQL 函数 `ABS()` 在比较之前转换值：

```python
from django.db.models import Transform

class AbsoluteValue(Transform):
    lookup_name = "abs"
    function = "ABS"
```

接下来，我们把它注册到 `IntegerField`：

```python
from django.db.models import IntegerField

IntegerField.register_lookup(AbsoluteValue)
```

现在我们可以运行之前的查询了。`Experiment.objects.filter(change__abs=27)` 会生成以下 SQL：

```sql
SELECT ... WHERE ABS("experiments"."change") = 27
```

通过使用 `Transform` 而不是 `Lookup`，意味着我们随后能够继续串联查找。所以 `Experiment.objects.filter(change__abs__lt=27)` 会生成以下 SQL：

```sql
SELECT ... WHERE ABS("experiments"."change") < 27
```

请注意，如果没有指定其他查找，Django 会把 `change__abs=27` 解释为 `change__abs__exact=27`。

这也允许结果用于 `ORDER BY` 和 `DISTINCT ON` 子句。例如，`Experiment.objects.order_by('change__abs')` 生成：

```sql
SELECT ... ORDER BY ABS("experiments"."change") ASC
```

而在支持对字段去重的数据库上（例如 PostgreSQL），`Experiment.objects.distinct('change__abs')` 生成：

```sql
SELECT ... DISTINCT ON ABS("experiments"."change")
```

在查找 `Transform` 应用之后允许哪些查找时，Django 使用 `output_field` 属性。这里我们不需要指定它，因为它没有变化；但假设我们把 `AbsoluteValue` 应用于某个表示更复杂类型（例如相对于原点的点，或复数）的字段，那么我们可能想指定该转换返回 `FloatField` 类型，以便进行后续查找。这可以通过给转换添加 `output_field` 属性来完成：

```python
from django.db.models import FloatField, Transform

class AbsoluteValue(Transform):
    lookup_name = "abs"
    function = "ABS"

    @property
    def output_field(self):
        return FloatField()
```

这确保像 `abs__lte` 这样的进一步查找会像对 `FloatField` 那样工作。

## 编写高效的 `abs__lt` 查找

使用上面编写的 `abs` 查找时，在某些情况下生成的 SQL 无法高效利用索引。特别是当我们使用 `change__abs__lt=27` 时，它等价于 `change__gt=-27` AND `change__lt=27`。（对于 `lte` 的情况，我们可以使用 SQL 的 `BETWEEN`）。

所以我们希望 `Experiment.objects.filter(change__abs__lt=27)` 生成以下 SQL：

```sql
SELECT .. WHERE "experiments"."change" < 27 AND "experiments"."change" > -27
```

实现如下：

```python
from django.db.models import Lookup

class AbsoluteValueLessThan(Lookup):
    lookup_name = "lt"

    def as_sql(self, compiler, connection):
        lhs, lhs_params = compiler.compile(self.lhs.lhs)
        rhs, rhs_params = self.process_rhs(compiler, connection)
        params = lhs_params + rhs_params + lhs_params + rhs_params
        return "%s < %s AND %s > -%s" % (lhs, rhs, lhs, rhs), params

AbsoluteValue.register_lookup(AbsoluteValueLessThan)
```

这里有两件值得注意的事情。首先，`AbsoluteValueLessThan` 没有调用 `process_lhs()`。它跳过了 `AbsoluteValue` 对 `lhs` 所做的转换，改用原始的 `lhs`。也就是说，我们想得到的是 `"experiments"."change"`，而不是 `ABS("experiments"."change")`。直接引用 `self.lhs.lhs` 是安全的，因为 `AbsoluteValueLessThan` 只能从 `AbsoluteValue` 查找中访问，也就是 `lhs` 始终是 `AbsoluteValue` 的实例。

另外注意，由于两侧在查询中都被多次使用，参数需要多次包含 `lhs_params` 和 `rhs_params`。

最终查询直接在数据库中完成取反（`27` 变为 `-27`）。这样做的原因是，如果 `self.rhs` 不是单纯的整数值（例如是一个 `F()` 引用），我们就无法在 Python 中完成转换。

> **备注**
>
> 事实上，大多数带 `__abs` 的查找都可以这样实现为范围查询，而且在大多数数据库后端上这样做可能更合理，因为你可以利用索引。不过在 PostgreSQL 上，你可能想在 `abs(change)` 上添加索引，这会让这些查询非常高效。

## 一个双向转换器示例

我们之前讨论的 `AbsoluteValue` 示例是一个应用于查找左侧的转换。有些情况下，你可能希望转换同时应用于左侧和右侧。例如，如果你希望基于左侧与右侧的相等性过滤查询集，同时对某个 SQL 函数不敏感。

这里我们来研究大小写不敏感的转换。这个转换在实践中并不太有用，因为 Django 已经内置了许多大小写不敏感的查找，但它能很好地以与数据库无关的方式演示双向转换。

我们定义一个 `UpperCase` 转换器，它使用 SQL 函数 `UPPER()` 在比较之前转换值。我们定义 [`bilateral = True`](https://docs.djangoproject.com/en/6.1/ref/models/lookups/#django.db.models.Transform.bilateral) 来表明该转换应同时应用于 `lhs` 和 `rhs`：

```python
from django.db.models import Transform

class UpperCase(Transform):
    lookup_name = "upper"
    function = "UPPER"
    bilateral = True
```

接下来，我们注册它：

```python
from django.db.models import CharField, TextField

CharField.register_lookup(UpperCase)
TextField.register_lookup(UpperCase)
```

现在，查询集 `Author.objects.filter(name__upper="doe")` 会生成如下的不区分大小写查询：

```sql
SELECT ... WHERE UPPER("author"."name") = UPPER('doe')
```

## 为现有查找编写替代实现

有时不同的数据库厂商对同一操作需要不同的 SQL。在这个例子中，我们将为 MySQL 重写 NotEqual 运算符的自定义实现。我们将使用 `!=` 运算符而不是 `<>`。（请注意，现实中几乎所有数据库都支持两者，包括 Django 支持的所有官方数据库）。

我们可以通过创建带有 `as_mysql` 方法的 `NotEqual` 子类来改变特定后端上的行为：

```python
class MySQLNotEqual(NotEqual):
    def as_mysql(self, compiler, connection, **extra_context):
        lhs, lhs_params = self.process_lhs(compiler, connection)
        rhs, rhs_params = self.process_rhs(compiler, connection)
        params = lhs_params + rhs_params
        return "%s != %s" % (lhs, rhs), params

Field.register_lookup(MySQLNotEqual)
```

然后我们可以把它注册到 `Field`。由于它的 `lookup_name` 相同，它会取代原来的 `NotEqual` 类。

在编译查询时，Django 首先查找 `as_%s % connection.vendor` 方法，然后回退到 `as_sql`。内置后端的厂商名是 `sqlite`、`postgresql`、`oracle` 和 `mysql`。

## Django 如何确定使用哪些查找和转换

在某些情况下，你可能希望根据传入的名称动态改变返回哪个 `Transform` 或 `Lookup`，而不是固定它。举个例子，你可能有一个存储坐标或任意维度的字段，并希望允许 `.filter(coords__x7=4)` 这样的语法返回第 7 个坐标值为 4 的对象。为此，你可以像这样覆盖 `get_lookup`：

```python
class CoordinatesField(Field):
    def get_lookup(self, lookup_name):
        if lookup_name.startswith("x"):
            try:
                dimension = int(lookup_name.removeprefix("x"))
            except ValueError:
                pass
            else:
                return get_coordinate_lookup(dimension)
        return super().get_lookup(lookup_name)
```

然后适当地定义 `get_coordinate_lookup`，返回处理相应 `dimension` 值的 `Lookup` 子类。

还有一个名称类似的方法 `get_transform()`。`get_lookup()` 应始终返回 `Lookup` 子类，而 `get_transform()` 返回 `Transform` 子类。重要的是要记住，`Transform` 对象可以继续被过滤，而 `Lookup` 对象不可以。

过滤时，如果只剩一个查找名称需要解析，我们会查找 `Lookup`。如果有多个名称，则会查找 `Transform`。在只有一个名称且找不到 `Lookup` 的情况下，我们会查找 `Transform`，然后在该 `Transform` 上查找 `exact` 查找。所有调用序列总是以 `Lookup` 结束。为明确起见：

- `.filter(myfield__mylookup)` 会调用 `myfield.get_lookup('mylookup')`。
- `.filter(myfield__mytransform__mylookup)` 会调用 `myfield.get_transform('mytransform')`，然后调用 `mytransform.get_lookup('mylookup')`。
- `.filter(myfield__mytransform)` 首先会调用 `myfield.get_lookup('mytransform')`，这会失败，因此回退到调用 `myfield.get_transform('mytransform')`，然后调用 `mytransform.get_lookup('exact')`。
