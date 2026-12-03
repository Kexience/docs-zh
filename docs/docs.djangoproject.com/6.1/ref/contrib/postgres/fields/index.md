---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/postgres/fields/
source_hash: sha256:556bfe3b98728827d0b2201b29ef98bdbd25db1deac7d08d26605d095b546ca6
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# PostgreSQL 特有的模型字段

所有这些字段都可从 `django.contrib.postgres.fields` 模块获得。

## 为这些字段建立索引

[`Index`](../../../models/indexes/index.md#django.db.models.Index) 和 [`Field.db_index`](../../../models/fields/index.md#django.db.models.Field.db_index) 都会创建一个 B-tree 索引，这在查询复杂数据类型时并不特别有用。[`GinIndex`](../indexes/index.md#django.contrib.postgres.indexes.GinIndex) 和 [`GistIndex`](../indexes/index.md#django.contrib.postgres.indexes.GistIndex) 之类的索引更合适，不过索引的选择取决于你所使用的查询。一般来说，GiST 对[范围字段](#range-fields)和 [`HStoreField`](#django.contrib.postgres.fields.HStoreField) 可能是不错的选择，而 GIN 对 [`ArrayField`](#django.contrib.postgres.fields.ArrayField) 可能有帮助。

## `ArrayField`

**class ArrayField(*base_field*, *size=None*, ***options*)**

一个用于存储数据列表的字段。大多数字段类型都可以使用，只需把另一个字段实例作为 [`base_field`](#django.contrib.postgres.fields.ArrayField.base_field) 传入。你也可以指定 [`size`](#django.contrib.postgres.fields.ArrayField.size)。`ArrayField` 可以嵌套，以存储多维数组。

如果你给该字段提供了 [`default`](../../../models/fields/index.md#django.db.models.Field.default)，请确保它是可调用对象，例如 `list`（用于空默认值）或返回列表的可调用对象（例如某个函数）。错误地使用 `default=[]` 会创建一个在所有 `ArrayField` 实例之间共享的可变默认值。

**base_field**

这是必需参数。

指定数组的底层数据类型和行为。它应是 [`Field`](../../../models/fields/index.md#django.db.models.Field) 子类的实例。例如，它可以是 [`IntegerField`](../../../models/fields/index.md#django.db.models.IntegerField) 或 [`CharField`](../../../models/fields/index.md#django.db.models.CharField)。大多数字段类型都被允许，但处理关系数据的字段（[`ForeignKey`](../../../models/fields/index.md#django.db.models.ForeignKey)、[`OneToOneField`](../../../models/fields/index.md#django.db.models.OneToOneField) 和 [`ManyToManyField`](../../../models/fields/index.md#django.db.models.ManyToManyField)）以及文件字段（[`FileField`](../../../models/fields/index.md#django.db.models.FileField) 和 [`ImageField`](../../../models/fields/index.md#django.db.models.ImageField)）除外。

嵌套数组字段是可能的——你可以把 `ArrayField` 的实例指定为 `base_field`。例如：

```python
from django.contrib.postgres.fields import ArrayField
from django.db import models

class ChessBoard(models.Model):
    board = ArrayField(
        ArrayField(
            models.CharField(max_length=10, blank=True),
            size=8,
        ),
        size=8,
    )
```

数据库与模型之间的值转换、数据与配置的验证，以及序列化，都委托给底层的基字段处理。

**size**

这是可选参数。

如果传入，数组将具有指定的最大长度。这个限制会传递给数据库，尽管 PostgreSQL 目前并不强制执行该限制。

> **注意**
>
> 嵌套 `ArrayField` 时，无论是否使用 `size` 参数，PostgreSQL 都要求数组是矩形的：
>
> ```python
> from django.contrib.postgres.fields import ArrayField
> from django.db import models
>
>
> class Board(models.Model):
>     pieces = ArrayField(ArrayField(models.IntegerField()))
>
>
> # Valid
> Board(
>     pieces=[
>         [2, 3],
>         [2, 1],
>     ]
> )
>
> # Not valid
> Board(
>     pieces=[
>         [2, 3],
>         [2],
>     ]
> )
> ```
>
> 如果需要不规则的形状，则应让底层字段允许为 null，并用 `None` 填充值。

### 查询 `ArrayField`

[`ArrayField`](#django.contrib.postgres.fields.ArrayField) 有若干自定义的查找和转换。我们将使用下面的示例模型：

```python
from django.contrib.postgres.fields import ArrayField
from django.db import models

class Post(models.Model):
    name = models.CharField(max_length=200)
    tags = ArrayField(models.CharField(max_length=200), blank=True)

    def __str__(self):
        return self.name
```

#### `contains`

[`contains`](../../../models/querysets/index.md#std-fieldlookup-contains) 查找在 [`ArrayField`](#django.contrib.postgres.fields.ArrayField) 上被覆盖了。返回的对象是那些传入值属于其数据子集的对象。它使用 SQL 运算符 `@>`。例如：

```pycon
>>> Post.objects.create(name="First post", tags=["thoughts", "django"])
>>> Post.objects.create(name="Second post", tags=["thoughts"])
>>> Post.objects.create(name="Third post", tags=["tutorial", "django"])

>>> Post.objects.filter(tags__contains=["thoughts"])
<QuerySet [<Post: First post>, <Post: Second post>]>

>>> Post.objects.filter(tags__contains=["django"])
<QuerySet [<Post: First post>, <Post: Third post>]>

>>> Post.objects.filter(tags__contains=["django", "thoughts"])
<QuerySet [<Post: First post>]>
```

#### `contained_by`

这是 [`contains`](#std-fieldlookup-arrayfield.contains) 查找的逆操作——返回的对象是那些数据属于传入值子集的对象。它使用 SQL 运算符 `<@`。例如：

```pycon
>>> Post.objects.create(name="First post", tags=["thoughts", "django"])
>>> Post.objects.create(name="Second post", tags=["thoughts"])
>>> Post.objects.create(name="Third post", tags=["tutorial", "django"])

>>> Post.objects.filter(tags__contained_by=["thoughts", "django"])
<QuerySet [<Post: First post>, <Post: Second post>]>

>>> Post.objects.filter(tags__contained_by=["thoughts", "django", "tutorial"])
<QuerySet [<Post: First post>, <Post: Second post>, <Post: Third post>]>
```

#### `overlap`

返回数据与传入值有任何共同结果的对象。使用 SQL 运算符 `&&`。例如：

```pycon
>>> Post.objects.create(name="First post", tags=["thoughts", "django"])
>>> Post.objects.create(name="Second post", tags=["thoughts", "tutorial"])
>>> Post.objects.create(name="Third post", tags=["tutorial", "django"])

>>> Post.objects.filter(tags__overlap=["thoughts"])
<QuerySet [<Post: First post>, <Post: Second post>]>

>>> Post.objects.filter(tags__overlap=["thoughts", "tutorial"])
<QuerySet [<Post: First post>, <Post: Second post>, <Post: Third post>]>

>>> Post.objects.filter(tags__overlap=Post.objects.values_list("tags"))
<QuerySet [<Post: First post>, <Post: Second post>, <Post: Third post>]>
```

#### `len`

返回数组的长度。之后可用的查找就是 [`IntegerField`](../../../models/fields/index.md#django.db.models.IntegerField) 可用的那些。例如：

```pycon
>>> Post.objects.create(name="First post", tags=["thoughts", "django"])
>>> Post.objects.create(name="Second post", tags=["thoughts"])

>>> Post.objects.filter(tags__len=1)
<QuerySet [<Post: Second post>]>
```

#### 索引转换

索引转换对数组做索引。可以使用任何非负整数。即使超过数组的 [`size`](#django.contrib.postgres.fields.ArrayField.size) 也不会报错。转换之后可用的查找来自 [`base_field`](#django.contrib.postgres.fields.ArrayField.base_field)。例如：

```pycon
>>> Post.objects.create(name="First post", tags=["thoughts", "django"])
>>> Post.objects.create(name="Second post", tags=["thoughts"])

>>> Post.objects.filter(tags__0="thoughts")
<QuerySet [<Post: First post>, <Post: Second post>]>

>>> Post.objects.filter(tags__1__iexact="Django")
<QuerySet [<Post: First post>]>

>>> Post.objects.filter(tags__276="javascript")
<QuerySet []>
```

> **注意**
>
> 在编写原生 SQL 时，PostgreSQL 对数组字段使用从 1 开始的索引。但这些索引以及[切片](#std-fieldlookup-arrayfield.slice)中使用的索引都是从 0 开始的，以与 Python 保持一致。

#### 切片转换

切片转换取数组的一个切片。可以使用任意两个非负整数，以单个下划线分隔。转换之后可用的查找不变。例如：

```pycon
>>> Post.objects.create(name="First post", tags=["thoughts", "django"])
>>> Post.objects.create(name="Second post", tags=["thoughts"])
>>> Post.objects.create(name="Third post", tags=["django", "python", "thoughts"])

>>> Post.objects.filter(tags__0_1=["thoughts"])
<QuerySet [<Post: First post>, <Post: Second post>]>

>>> Post.objects.filter(tags__0_2__contains=["thoughts"])
<QuerySet [<Post: First post>, <Post: Second post>]>
```

> **注意**
>
> 在编写原生 SQL 时，PostgreSQL 对数组字段使用从 1 开始的索引。但这些切片以及[索引](#std-fieldlookup-arrayfield.index)中使用的切片都是从 0 开始的，以与 Python 保持一致。

> **带索引和切片的多维数组**
>
> 对多维数组使用索引和切片时，PostgreSQL 有一些颇为晦涩的行为。使用索引一直下探到最终的底层数据总是可行的，但大多数其他切片在数据库层面的行为很怪异，Django 无法以逻辑一致的方式支持。

## `HStoreField`

**class HStoreField(***options*)**

一个用于存储键值对的字段。使用的 Python 数据类型是 `dict`。键必须是字符串，值可以是字符串或 null（Python 中的 `None`）。

要使用这个字段，你需要：

1. 在 [`INSTALLED_APPS`](../../../settings/index.md#std-setting-INSTALLED_APPS) 中添加 `'django.contrib.postgres'`。
2. 在 PostgreSQL 中[设置 hstore 扩展](../operations/index.md#create-postgresql-extensions)。

如果跳过第一步，你会看到类似 `can't adapt type 'dict'` 的错误；如果跳过第二步，则会出现 `type "hstore" does not exist`。

> **注意**
>
> 有时，要求或限制某个字段可用的键会很有用。这可以通过 [`KeysValidator`](../validators/index.md#django.contrib.postgres.validators.KeysValidator) 实现。

### 查询 `HStoreField`

除了能按键查询之外，`HStoreField` 还有若干自定义查找可用。

我们将使用下面的示例模型：

```python
from django.contrib.postgres.fields import HStoreField
from django.db import models

class Dog(models.Model):
    name = models.CharField(max_length=200)
    data = HStoreField()

    def __str__(self):
        return self.name
```

#### 键查找

要基于给定的键进行查询，你可以把该键用作查找名称：

```pycon
>>> Dog.objects.create(name="Rufus", data={"breed": "labrador"})
>>> Dog.objects.create(name="Meg", data={"breed": "collie"})

>>> Dog.objects.filter(data__breed="collie")
<QuerySet [<Dog: Meg>]>
```

你可以在键查找之后继续链式调用其他查找：

```pycon
>>> Dog.objects.filter(data__breed__contains="l")
<QuerySet [<Dog: Rufus>, <Dog: Meg>]>
```

或者使用 `F()` 表达式注解某个键的值。例如：

```pycon
>>> from django.db.models import F
>>> rufus = Dog.objects.annotate(breed=F("data__breed"))[0]
>>> rufus.breed
'labrador'
```

如果你想用来查询的键与另一个查找的名称冲突，你需要改用 [`hstorefield.contains`](#std-fieldlookup-hstorefield.contains) 查找。

> **注意**
>
> 键转换还可以与以下查找链式组合： [`contains`](../../../models/querysets/index.md#std-fieldlookup-contains)、[`icontains`](../../../models/querysets/index.md#std-fieldlookup-icontains)、[`endswith`](../../../models/querysets/index.md#std-fieldlookup-endswith)、[`iendswith`](../../../models/querysets/index.md#std-fieldlookup-iendswith)、[`iexact`](../../../models/querysets/index.md#std-fieldlookup-iexact)、[`regex`](../../../models/querysets/index.md#std-fieldlookup-regex)、[`iregex`](../../../models/querysets/index.md#std-fieldlookup-iregex)、[`startswith`](../../../models/querysets/index.md#std-fieldlookup-startswith) 和 [`istartswith`](../../../models/querysets/index.md#std-fieldlookup-istartswith) 查找。

> **警告**
>
> 由于 hstore 值中的任何字符串都可能是键，下面列出的查找之外的任何查找都会被解释为键查找，且不会报错。请格外小心拼写错误，并始终检查你的查询是否按预期工作。

#### `contains`

[`contains`](../../../models/querysets/index.md#std-fieldlookup-contains) 查找在 [`HStoreField`](#django.contrib.postgres.fields.HStoreField) 上被覆盖了。返回的对象是那些给定的键值对 `dict` 全部包含在该字段中的对象。它使用 SQL 运算符 `@>`。例如：

```pycon
>>> Dog.objects.create(name="Rufus", data={"breed": "labrador", "owner": "Bob"})
>>> Dog.objects.create(name="Meg", data={"breed": "collie", "owner": "Bob"})
>>> Dog.objects.create(name="Fred", data={})

>>> Dog.objects.filter(data__contains={"owner": "Bob"})
<QuerySet [<Dog: Rufus>, <Dog: Meg>]>

>>> Dog.objects.filter(data__contains={"breed": "collie"})
<QuerySet [<Dog: Meg>]>
```

#### `contained_by`

这是 [`contains`](#std-fieldlookup-hstorefield.contains) 查找的逆操作——返回的对象是那些对象上的键值对属于传入值子集的对象。它使用 SQL 运算符 `<@`。例如：

```pycon
>>> Dog.objects.create(name="Rufus", data={"breed": "labrador", "owner": "Bob"})
>>> Dog.objects.create(name="Meg", data={"breed": "collie", "owner": "Bob"})
>>> Dog.objects.create(name="Fred", data={})

>>> Dog.objects.filter(data__contained_by={"breed": "collie", "owner": "Bob"})
<QuerySet [<Dog: Meg>, <Dog: Fred>]>

>>> Dog.objects.filter(data__contained_by={"breed": "collie"})
<QuerySet [<Dog: Fred>]>
```

#### `has_key`

返回数据中包含给定键的对象。使用 SQL 运算符 `?`。例如：

```pycon
>>> Dog.objects.create(name="Rufus", data={"breed": "labrador"})
>>> Dog.objects.create(name="Meg", data={"breed": "collie", "owner": "Bob"})

>>> Dog.objects.filter(data__has_key="owner")
<QuerySet [<Dog: Meg>]>
```

#### `has_any_keys`

返回数据中包含给定键中任意一个的对象。使用 SQL 运算符 `?|`。例如：

```pycon
>>> Dog.objects.create(name="Rufus", data={"breed": "labrador"})
>>> Dog.objects.create(name="Meg", data={"owner": "Bob"})
>>> Dog.objects.create(name="Fred", data={})

>>> Dog.objects.filter(data__has_any_keys=["owner", "breed"])
<QuerySet [<Dog: Rufus>, <Dog: Meg>]>
```

#### `has_keys`

返回数据中包含全部给定键的对象。使用 SQL 运算符 `?&`。例如：

```pycon
>>> Dog.objects.create(name="Rufus", data={})
>>> Dog.objects.create(name="Meg", data={"breed": "collie", "owner": "Bob"})

>>> Dog.objects.filter(data__has_keys=["breed", "owner"])
<QuerySet [<Dog: Meg>]>
```

#### `keys`

返回键数组等于给定值的对象。注意其顺序并不保证可靠，因此这个转换主要用于配合 [`ArrayField`](#django.contrib.postgres.fields.ArrayField) 上的查找使用。使用 SQL 函数 `akeys()`。例如：

```pycon
>>> Dog.objects.create(name="Rufus", data={"toy": "bone"})
>>> Dog.objects.create(name="Meg", data={"breed": "collie", "owner": "Bob"})

>>> Dog.objects.filter(data__keys__overlap=["breed", "toy"])
<QuerySet [<Dog: Rufus>, <Dog: Meg>]>
```

#### `values`

返回值数组等于给定值的对象。注意其顺序并不保证可靠，因此这个转换主要用于配合 [`ArrayField`](#django.contrib.postgres.fields.ArrayField) 上的查找使用。使用 SQL 函数 `avals()`。例如：

```pycon
>>> Dog.objects.create(name="Rufus", data={"breed": "labrador"})
>>> Dog.objects.create(name="Meg", data={"breed": "collie", "owner": "Bob"})

>>> Dog.objects.filter(data__values__contains=["collie"])
<QuerySet [<Dog: Meg>]>
```

## 范围字段

共有五种范围字段类型，对应 PostgreSQL 内置的范围类型。这些字段用于存储一个值范围；例如某事件的开始和结束时间戳，或某项活动适合的年龄范围。

所有范围字段在 Python 中都转换为 [psycopg 的 Range 对象](https://www.psycopg.org/psycopg3/docs/basic/pgtypes.html#adapt-range)，但在不需要边界信息时也接受元组作为输入。默认是下界包含、上界排除，即 `[)`（关于[不同边界](https://www.postgresql.org/docs/current/rangetypes.html#RANGETYPES-IO)的详情请参阅 PostgreSQL 文档）。对于非离散的范围字段（[`DateTimeRangeField`](#django.contrib.postgres.fields.DateTimeRangeField) 和 [`DecimalRangeField`](#django.contrib.postgres.fields.DecimalRangeField)），可以通过 `default_bounds` 参数改变默认边界。

> **PostgreSQL 会把不含任何点的范围规范化为空范围**
>
> 若为包含的下界和不包含的上界指定了相同的值，例如 `Range(datetime.date(2005, 6, 21),
> datetime.date(2005, 6, 21))` 或 `[4, 4)`，这样的范围不含任何点。保存到数据库时，PostgreSQL 会将该值规范化为空，原始的边界值将会丢失。详情见 [PostgreSQL 文档](https://www.postgresql.org/docs/current/rangetypes.html#RANGETYPES-IO)。

### `IntegerRangeField`

**class IntegerRangeField(***options*)**

存储一个整数范围。基于 [`IntegerField`](../../../models/fields/index.md#django.db.models.IntegerField)。在数据库中表示为 `int4range`，在 Python 中表示为 `django.db.backends.postgresql.psycopg_any.NumericRange`。

无论保存数据时指定了什么边界，PostgreSQL 总是以包含下界、排除上界的规范形式返回范围，即 `[)`。

### `BigIntegerRangeField`

**class BigIntegerRangeField(***options*)**

存储一个大整数范围。基于 [`BigIntegerField`](../../../models/fields/index.md#django.db.models.BigIntegerField)。在数据库中表示为 `int8range`，在 Python 中表示为 `django.db.backends.postgresql.psycopg_any.NumericRange`。

无论保存数据时指定了什么边界，PostgreSQL 总是以包含下界、排除上界的规范形式返回范围，即 `[)`。

### `DecimalRangeField`

**class DecimalRangeField(*default_bounds='[)'*, ***options*)**

存储一个浮点数范围。基于 [`DecimalField`](../../../models/fields/index.md#django.db.models.DecimalField)。在数据库中表示为 `numrange`，在 Python 中表示为 `django.db.backends.postgresql.psycopg_any.NumericRange`。

**default_bounds**

可选。用于列表和元组输入的 `bounds` 值。默认是下界包含、上界排除，即 `[)`（关于[不同边界](https://www.postgresql.org/docs/current/rangetypes.html#RANGETYPES-IO)的详情请参阅 PostgreSQL 文档）。对于 `django.db.backends.postgresql.psycopg_any.NumericRange` 输入，不使用 `default_bounds`。

### `DateTimeRangeField`

**class DateTimeRangeField(*default_bounds='[)'*, ***options*)**

存储一个时间戳范围。基于 [`DateTimeField`](../../../models/fields/index.md#django.db.models.DateTimeField)。在数据库中表示为 `tstzrange`，在 Python 中表示为 `django.db.backends.postgresql.psycopg_any.DateTimeTZRange`。

**default_bounds**

可选。用于列表和元组输入的 `bounds` 值。默认是下界包含、上界排除，即 `[)`（关于[不同边界](https://www.postgresql.org/docs/current/rangetypes.html#RANGETYPES-IO)的详情请参阅 PostgreSQL 文档）。对于 `django.db.backends.postgresql.psycopg_any.DateTimeTZRange` 输入，不使用 `default_bounds`。

### `DateRangeField`

**class DateRangeField(***options*)**

存储一个日期范围。基于 [`DateField`](../../../models/fields/index.md#django.db.models.DateField)。在数据库中表示为 `daterange`，在 Python 中表示为 `django.db.backends.postgresql.psycopg_any.DateRange`。

无论保存数据时指定了什么边界，PostgreSQL 总是以包含下界、排除上界的规范形式返回范围，即 `[)`。

### 查询范围字段

范围字段有若干自定义的查找和转换。它们在上面所有字段上都可用，但我们将使用下面的示例模型：

```python
from django.contrib.postgres.fields import IntegerRangeField
from django.db import models

class Event(models.Model):
    name = models.CharField(max_length=200)
    ages = IntegerRangeField()
    start = models.DateTimeField()

    def __str__(self):
        return self.name
```

我们还将使用下面的示例对象：

```pycon
>>> import datetime
>>> from django.utils import timezone
>>> now = timezone.now()
>>> Event.objects.create(name="Soft play", ages=(0, 10), start=now)
>>> Event.objects.create(
...     name="Pub trip", ages=(21, None), start=now - datetime.timedelta(days=1)
... )
```

以及 `NumericRange`：

```python
>>> from django.db.backends.postgresql.psycopg_any import NumericRange
```

#### 包含函数

与其他 PostgreSQL 字段一样，有三个标准的包含运算符：`contains`、`contained_by` 和 `overlap`，分别使用 SQL 运算符 `@>`、`<@` 和 `&&`。

##### `contains`

```python
>>> Event.objects.filter(ages__contains=NumericRange(4, 5))
<QuerySet [<Event: Soft play>]>
```

##### `contained_by`

```python
>>> Event.objects.filter(ages__contained_by=NumericRange(0, 15))
<QuerySet [<Event: Soft play>]>
```

`contained_by` 查找在非范围字段类型上也可用：[`SmallAutoField`](../../../models/fields/index.md#django.db.models.SmallAutoField)、[`AutoField`](../../../models/fields/index.md#django.db.models.AutoField)、[`BigAutoField`](../../../models/fields/index.md#django.db.models.BigAutoField)、[`SmallIntegerField`](../../../models/fields/index.md#django.db.models.SmallIntegerField)、[`IntegerField`](../../../models/fields/index.md#django.db.models.IntegerField)、[`BigIntegerField`](../../../models/fields/index.md#django.db.models.BigIntegerField)、[`DecimalField`](../../../models/fields/index.md#django.db.models.DecimalField)、[`FloatField`](../../../models/fields/index.md#django.db.models.FloatField)、[`DateField`](../../../models/fields/index.md#django.db.models.DateField) 和 [`DateTimeField`](../../../models/fields/index.md#django.db.models.DateTimeField)。例如：

```pycon
>>> from django.db.backends.postgresql.psycopg_any import DateTimeTZRange
>>> Event.objects.filter(
...     start__contained_by=DateTimeTZRange(
...         timezone.now() - datetime.timedelta(hours=1),
...         timezone.now() + datetime.timedelta(hours=1),
...     ),
... )
<QuerySet [<Event: Soft play>]>
```

##### `overlap`

```python
>>> Event.objects.filter(ages__overlap=NumericRange(8, 12))
<QuerySet [<Event: Soft play>]>
```

#### 比较函数

范围字段支持标准查找：[`lt`](../../../models/querysets/index.md#std-fieldlookup-lt)、[`gt`](../../../models/querysets/index.md#std-fieldlookup-gt)、[`lte`](../../../models/querysets/index.md#std-fieldlookup-lte) 和 [`gte`](../../../models/querysets/index.md#std-fieldlookup-gte)。这些并不特别有用——它们先比较下界，必要时才比较上界。这也是按范围字段排序时所用的策略。最好使用专门的范围比较运算符。

##### `fully_lt`

返回的范围严格小于传入的范围。换句话说，返回范围中的所有点都小于传入范围中的所有点。

```python
>>> Event.objects.filter(ages__fully_lt=NumericRange(11, 15))
<QuerySet [<Event: Soft play>]>
```

##### `fully_gt`

返回的范围严格大于传入的范围。换句话说，返回范围中的所有点都大于传入范围中的所有点。

```python
>>> Event.objects.filter(ages__fully_gt=NumericRange(11, 15))
<QuerySet [<Event: Pub trip>]>
```

##### `not_lt`

返回的范围不包含任何小于传入范围的点，也就是说返回范围的下界至少是传入范围的下界。

```python
>>> Event.objects.filter(ages__not_lt=NumericRange(0, 15))
<QuerySet [<Event: Soft play>, <Event: Pub trip>]>
```

##### `not_gt`

返回的范围不包含任何大于传入范围的点，也就是说返回范围的上界至多是传入范围的上界。

```python
>>> Event.objects.filter(ages__not_gt=NumericRange(3, 10))
<QuerySet [<Event: Soft play>]>
```

##### `adjacent_to`

返回的范围与传入的范围共享一个边界。

```python
>>> Event.objects.filter(ages__adjacent_to=NumericRange(10, 21))
<QuerySet [<Event: Soft play>, <Event: Pub trip>]>
```

#### 使用边界查询

范围字段还支持几个额外的查找。

##### `startswith`

返回的对象具有给定的下界。可以链式接上基字段的有效查找。

```python
>>> Event.objects.filter(ages__startswith=21)
<QuerySet [<Event: Pub trip>]>
```

##### `endswith`

返回的对象具有给定的上界。可以链式接上基字段的有效查找。

```python
>>> Event.objects.filter(ages__endswith=10)
<QuerySet [<Event: Soft play>]>
```

##### `isempty`

返回的对象是空范围。可以链式接上 [`BooleanField`](../../../models/fields/index.md#django.db.models.BooleanField) 的有效查找。

```python
>>> Event.objects.filter(ages__isempty=True)
<QuerySet []>
```

##### `lower_inc`

根据传入的布尔值，返回下界为包含或不包含的对象。可以链式接上 [`BooleanField`](../../../models/fields/index.md#django.db.models.BooleanField) 的有效查找。

```python
>>> Event.objects.filter(ages__lower_inc=True)
<QuerySet [<Event: Soft play>, <Event: Pub trip>]>
```

##### `lower_inf`

根据传入的布尔值，返回下界为无界（无限）或有界的对象。可以链式接上 [`BooleanField`](../../../models/fields/index.md#django.db.models.BooleanField) 的有效查找。

```python
>>> Event.objects.filter(ages__lower_inf=True)
<QuerySet []>
```

##### `upper_inc`

根据传入的布尔值，返回上界为包含或不包含的对象。可以链式接上 [`BooleanField`](../../../models/fields/index.md#django.db.models.BooleanField) 的有效查找。

```python
>>> Event.objects.filter(ages__upper_inc=True)
<QuerySet []>
```

##### `upper_inf`

根据传入的布尔值，返回上界为无界（无限）或有界的对象。可以链式接上 [`BooleanField`](../../../models/fields/index.md#django.db.models.BooleanField) 的有效查找。

```python
>>> Event.objects.filter(ages__upper_inf=True)
<QuerySet [<Event: Pub trip>]>
```

### 定义你自己的范围类型

PostgreSQL 允许定义自定义范围类型。Django 的模型字段和表单字段实现使用下面的基类，而 `psycopg` 提供了 [`register_range()`](https://www.psycopg.org/psycopg3/docs/api/types.html#psycopg.types.range.register_range) 以允许使用自定义范围类型。

**class RangeField(***options*)**

模型范围字段的基类。

**base_field**

要使用的模型字段类。

**range_type**

要使用的范围类型。

**form_field**

要使用的表单字段类。应为 [`django.contrib.postgres.forms.BaseRangeField`](#django.contrib.postgres.fields.django.contrib.postgres.forms.BaseRangeField) 的子类。

**class django.contrib.postgres.forms.BaseRangeField**

表单范围字段的基类。

**base_field**

要使用的表单字段。

**range_type**

要使用的范围类型。

### 范围运算符

**class RangeOperators**

PostgreSQL 提供了一组可与范围数据类型一起使用的 SQL 运算符（完整细节见 [PostgreSQL 关于范围运算符的文档](https://www.postgresql.org/docs/current/functions-range.html#RANGE-OPERATORS-TABLE)）。这个类是为了方便避免拼写错误而提供的。运算符名称与对应查找的名称重叠。

```python
class RangeOperators:
    EQUAL = "="
    NOT_EQUAL = "<>"
    CONTAINS = "@>"
    CONTAINED_BY = "<@"
    OVERLAPS = "&&"
    FULLY_LT = "<<"
    FULLY_GT = ">>"
    NOT_LT = "&>"
    NOT_GT = "&<"
    ADJACENT_TO = "-|-"
```

### RangeBoundary() 表达式

**class RangeBoundary(*inclusive_lower=True*, *inclusive_upper=False*)**

**inclusive_lower**

如果为 `True`（默认），下界是包含的 `'['`，否则是排除的 `'('`。

**inclusive_upper**

如果为 `False`（默认），上界是排除的 `')'`，否则是包含的 `']'`。

`RangeBoundary()` 表达式表示范围边界。它可以与期望边界的自定义范围函数一起使用，例如用于定义 [`ExclusionConstraint`](../constraints/index.md#django.contrib.postgres.constraints.ExclusionConstraint)。完整细节见 [PostgreSQL 文档](https://www.postgresql.org/docs/current/rangetypes.html#RANGETYPES-INCLUSIVITY)。
