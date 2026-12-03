---
source_url: https://docs.djangoproject.com/en/6.1/ref/models/database-functions/
source_hash: sha256:4459d6d0ed1f481051733bada06d35eb6598291bc8d409e49d78f7e1666abded
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 数据库函数

下面记录的这些类让用户可以在 Django 中把底层数据库提供的函数用作注解、聚合或过滤器。函数也是[表达式](../expressions/index.md)，因此它们可以像[聚合函数](../querysets/index.md#aggregation-functions)那样被使用并与其他表达式组合。关于安全方面的考虑，参见 [`Func`](../expressions/index.md#django.db.models.Func) 文档。

在介绍每个函数的示例中，我们将使用下面的模型：

```python
class Author(models.Model):
    name = models.CharField(max_length=50)
    age = models.PositiveIntegerField(null=True, blank=True)
    alias = models.CharField(max_length=50, null=True, blank=True)
    goes_by = models.CharField(max_length=50, null=True, blank=True)
```

我们通常不建议允许 `CharField` 使用 `null=True`，因为这让字段可以有两种“空值”，但对下面的 `Coalesce` 示例来说它很重要。

## 比较与转换函数

### `Cast`

**class Cast(*expression*, *output_field*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/comparison.py#L7)**

强制把 `expression` 的结果类型转换为 `output_field` 的类型。

用法示例：

```pycon
>>> from django.db.models import FloatField
>>> from django.db.models.functions import Cast
>>> Author.objects.create(age=25, name="Margaret Smith")
>>> author = Author.objects.annotate(
...     age_as_float=Cast("age", output_field=FloatField()),
... ).get()
>>> print(author.age_as_float)
25.0
```

### `Coalesce`

**class Coalesce(**expressions*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/comparison.py#L70)**

接受一个至少包含两个字段名或表达式的列表，并返回第一个非空值（注意空字符串不被视为空值）。每个参数的类型必须相似，因此混用文本和数字会导致数据库错误。

用法示例：

```pycon
>>> # Get a screen name from least to most public
>>> from django.db.models import Sum
>>> from django.db.models.functions import Coalesce
>>> Author.objects.create(name="Margaret Smith", goes_by="Maggie")
>>> author = Author.objects.annotate(screen_name=Coalesce("alias", "goes_by", "name")).get()
>>> print(author.screen_name)
Maggie

>>> # Prevent an aggregate Sum() from returning None
>>> # The aggregate default argument uses Coalesce() under the hood.
>>> aggregated = Author.objects.aggregate(
...     combined_age=Sum("age"),
...     combined_age_default=Sum("age", default=0),
...     combined_age_coalesce=Coalesce(Sum("age"), 0),
... )
>>> print(aggregated["combined_age"])
None
>>> print(aggregated["combined_age_default"])
0
>>> print(aggregated["combined_age_coalesce"])
0
```

> **警告**
>
> 在 MySQL 上，传给 `Coalesce` 的 Python 值可能被转换为错误的类型，除非显式转换为正确的数据库类型：
>
> ```pycon
> >>> from django.db.models import DateTimeField
> >>> from django.db.models.functions import Cast, Coalesce
> >>> from django.utils import timezone
> >>> now = timezone.now()
> >>> Coalesce("updated", Cast(now, DateTimeField()))
> ```

### `Collate`

**class Collate(*expression*, *collation*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/comparison.py#L104)**

接受一个表达式和一个排序规则（collation）名称，用于查询。

例如，在 SQLite 中进行不区分大小写的过滤：

```pycon
>>> Author.objects.filter(name=Collate(Value("john"), "nocase"))
<QuerySet [<Author: John>, <Author: john>]>
```

它也可以用于排序，例如在 PostgreSQL 上：

```pycon
>>> Author.objects.order_by(Collate("name", "et-x-icu"))
<QuerySet [<Author: Ursula>, <Author: Veronika>, <Author: Ülle>]>
```

### `Greatest`

**class Greatest(**expressions*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/comparison.py#L123)**

接受一个至少包含两个字段名或表达式的列表，并返回最大的值。每个参数的类型必须相似，因此混用文本和数字会导致数据库错误。

用法示例：

```python
class Blog(models.Model):
    body = models.TextField()
    modified = models.DateTimeField(auto_now=True)

class Comment(models.Model):
    body = models.TextField()
    modified = models.DateTimeField(auto_now=True)
    blog = models.ForeignKey(Blog, on_delete=models.CASCADE)
```

```pycon
>>> from django.db.models.functions import Greatest
>>> blog = Blog.objects.create(body="Greatest is the best.")
>>> comment = Comment.objects.create(body="No, Least is better.", blog=blog)
>>> comments = Comment.objects.annotate(last_updated=Greatest("modified", "blog__modified"))
>>> annotated_comment = comments.get()
```

`annotated_comment.last_updated` 将是 `blog.modified` 和 `comment.modified` 中较新的那个。

> **警告**
>
> 当一个或多个表达式可能为 `null` 时，`Greatest` 的行为因数据库而异：
>
> - PostgreSQL：`Greatest` 会返回最大的非空表达式，如果所有表达式都为 `null`，则返回 `null`。
> - SQLite、Oracle 和 MySQL：如果任一表达式为 `null`，`Greatest` 会返回 `null`。
>
> 如果你知道一个合理的默认最小值，可以用 `Coalesce` 模拟 PostgreSQL 的行为。

### `Least`

**class Least(**expressions*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/comparison.py#L144)**

接受一个至少包含两个字段名或表达式的列表，并返回最小的值。每个参数的类型必须相似，因此混用文本和数字会导致数据库错误。

> **警告**
>
> 当一个或多个表达式可能为 `null` 时，`Least` 的行为因数据库而异：
>
> - PostgreSQL：`Least` 会返回最小的非空表达式，如果所有表达式都为 `null`，则返回 `null`。
> - SQLite、Oracle 和 MySQL：如果任一表达式为 `null`，`Least` 会返回 `null`。
>
> 如果你知道一个合理的默认最大值，可以用 `Coalesce` 模拟 PostgreSQL 的行为。

### `NullIf`

**class NullIf(*expression1*, *expression2*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/comparison.py#L165)**

接受两个表达式，如果它们相等则返回 `None`，否则返回 `expression1`。

> **Oracle 上的注意事项**
>
> 由于 [Oracle 的惯例](../../databases/index.md#oracle-null-empty-strings)，当表达式为 [`CharField`](../fields/index.md#django.db.models.CharField) 类型时，此函数返回空字符串而不是 `None`。
>
> 在 Oracle 上禁止向 `expression1` 传入 `Value(None)`，因为 Oracle 不接受 `NULL` 作为第一个参数。

## 日期函数

在介绍每个函数的示例中，我们将使用下面的模型：

```python
class Experiment(models.Model):
    start_datetime = models.DateTimeField()
    start_date = models.DateField(null=True, blank=True)
    start_time = models.TimeField(null=True, blank=True)
    end_datetime = models.DateTimeField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    end_time = models.TimeField(null=True, blank=True)
```

### `Extract`

**class Extract(*expression*, *lookup_name=None*, *tzinfo=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/datetime.py#L39)**

把日期的某个组成部分提取为一个数字。

接受一个表示 `DateField`、`DateTimeField`、`TimeField` 或 `DurationField` 的 `expression` 以及一个 `lookup_name`，并把 `lookup_name` 所指的日期部分作为 `IntegerField` 返回。Django 通常使用数据库的 extract 函数，因此你可以使用数据库支持的任何 `lookup_name`。可以传入一个 `tzinfo` 子类（通常由 [`zoneinfo`](https://docs.python.org/3/library/zoneinfo.html#module-zoneinfo) 提供），以在特定时区中提取值。

给定日期时间 `2015-06-15 23:30:01.000321+00:00`，内置的 `lookup_name` 返回：

- “year”：2015
- “iso_year”：2015
- “quarter”：2
- “month”：6
- “day”：15
- “week”：25
- “week_day”：2
- “iso_week_day”：1
- “hour”：23
- “minute”：30
- “second”：1

如果 Django 中激活的是其他时区（例如 `Australia/Melbourne`），那么在提取值之前会先把该日期时间转换到该时区。上述示例日期中墨尔本的时区偏移是 +10:00。激活该时区时返回的值将与上面相同，只有以下例外：

- “day”：16
- “week_day”：3
- “iso_week_day”：2
- “hour”：9

> **`week_day` 的值**
>
> `week_day` 的 `lookup_type` 的计算方式与大多数数据库以及 Python 的标准函数不同。此函数对星期日返回 `1`，对星期一返回 `2`，一直到对星期六返回 `7`。
>
> 在 Python 中等价的计算是：
>
> ```pycon
> >>> from datetime import datetime
> >>> dt = datetime(2015, 6, 15)
> >>> (dt.isoweekday() % 7) + 1
> 2
> ```

> **`week` 的值**
>
> `week` 的 `lookup_type` 基于 [ISO-8601](https://en.wikipedia.org/wiki/ISO-8601) 计算，即一周从星期一开始。一年的第一周是包含该年第一个星期四的那一周，也就是说第一周的大部分天数（四天或更多）落在该年内。返回的值的范围是 1 到 52 或 53。

上面每个 `lookup_name` 都有对应的 `Extract` 子类（列在下面），通常应使用它们替代更冗长的等价写法，例如使用 `ExtractYear(...)` 而不是 `Extract(..., lookup_name='year')`。

用法示例：

```pycon
>>> from datetime import datetime
>>> from django.db.models.functions import Extract
>>> start = datetime(2015, 6, 15)
>>> end = datetime(2015, 7, 2)
>>> Experiment.objects.create(
...     start_datetime=start, start_date=start.date(), end_datetime=end, end_date=end.date()
... )
>>> # Add the experiment start year as a field in the QuerySet.
>>> experiment = Experiment.objects.annotate(
...     start_year=Extract("start_datetime", "year")
... ).get()
>>> experiment.start_year
2015
>>> # How many experiments completed in the same year in which they started?
>>> Experiment.objects.filter(start_datetime__year=Extract("end_datetime", "year")).count()
1
```

> **`Extract()` 使用当前激活的时区**
>
> 当 [`USE_TZ`](../../settings/index.md#std-setting-USE_TZ) 为 `True` 时，Django 以 `UTC`（或连接所配置的时区）保存值。由于未提供时 `tzinfo` 默认为 [`TIME_ZONE`](../../settings/index.md#std-setting-TIME_ZONE)，你可能需要提供显式的 `tzinfo` 才能比较提取出的值。下面的示例演示了激活 “Europe/Berlin” 时会发生什么，以及如何对此进行调整：
>
> ```pycon
> >>> from django.utils import timezone
> >>> from datetime import UTC, datetime
> >>> from django.db.models.functions import ExtractHour
> >>> start = datetime(2015, 6, 15, 14, 30, 50, 321)
> >>> start = timezone.make_aware(start)
> >>> exp = Experiment.objects.create(start_datetime=start)
> >>> find_this_exp = Experiment.objects.annotate(
> ...     extract_hour_start=ExtractHour("start_datetime")
> ... ).filter(extract_hour_start=start.hour)
> # Comparing local time to UTC finds no results.
> >>> find_this_exp.count()
> 0
> >>> find_this_exp_adjusted = Experiment.objects.annotate(
> ...     extract_hour_start=ExtractHour("start_datetime", tzinfo=UTC)
> ... ).filter(extract_hour_start=start.hour)
> >>> find_this_exp_adjusted.count()
> 1
> ```

#### `DateField` 提取

**class ExtractYear(*expression*, *tzinfo=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/datetime.py#L124)**

**lookup_name = 'year'**

**class ExtractIsoYear(*expression*, *tzinfo=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/datetime.py#L128)**

返回 ISO-8601 的按周编号的年份。

**lookup_name = 'iso_year'**

**class ExtractMonth(*expression*, *tzinfo=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/datetime.py#L134)**

**lookup_name = 'month'**

**class ExtractDay(*expression*, *tzinfo=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/datetime.py#L138)**

**lookup_name = 'day'**

**class ExtractWeekDay(*expression*, *tzinfo=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/datetime.py#L151)**

**lookup_name = 'week_day'**

**class ExtractIsoWeekDay(*expression*, *tzinfo=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/datetime.py#L161)**

返回 ISO-8601 的星期几，其中第 1 天是星期一，第 7 天是星期日。

**lookup_name = 'iso_week_day'**

**class ExtractWeek(*expression*, *tzinfo=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/datetime.py#L142)**

**lookup_name = 'week'**

**class ExtractQuarter(*expression*, *tzinfo=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/datetime.py#L167)**

**lookup_name = 'quarter'**

这些在逻辑上等价于 `Extract('date_field', lookup_name)`。每个类同时也是注册在 `DateField` 和 `DateTimeField` 上的 `Transform`，名称为 `__(lookup_name)`，例如 `__year`。

由于 `DateField` 没有时间部分，只有处理日期部分的 `Extract` 子类才能与 `DateField` 一起使用：

```pycon
>>> from datetime import UTC, datetime
>>> from django.db.models.functions import (
...     ExtractDay,
...     ExtractMonth,
...     ExtractQuarter,
...     ExtractWeek,
...     ExtractIsoWeekDay,
...     ExtractWeekDay,
...     ExtractIsoYear,
...     ExtractYear,
... )
>>> start_2015 = datetime(2015, 6, 15, 23, 30, 1, tzinfo=UTC)
>>> end_2015 = datetime(2015, 6, 16, 13, 11, 27, tzinfo=UTC)
>>> Experiment.objects.create(
...     start_datetime=start_2015,
...     start_date=start_2015.date(),
...     end_datetime=end_2015,
...     end_date=end_2015.date(),
... )
>>> Experiment.objects.annotate(
...     year=ExtractYear("start_date"),
...     isoyear=ExtractIsoYear("start_date"),
...     quarter=ExtractQuarter("start_date"),
...     month=ExtractMonth("start_date"),
...     week=ExtractWeek("start_date"),
...     day=ExtractDay("start_date"),
...     weekday=ExtractWeekDay("start_date"),
...     isoweekday=ExtractIsoWeekDay("start_date"),
... ).values(
...     "year",
...     "isoyear",
...     "quarter",
...     "month",
...     "week",
...     "day",
...     "weekday",
...     "isoweekday",
... ).get(
...     end_date__year=ExtractYear("start_date")
... )
{'year': 2015, 'isoyear': 2015, 'quarter': 2, 'month': 6, 'week': 25,
 'day': 15, 'weekday': 2, 'isoweekday': 1}
```

#### `DateTimeField` 提取

除了以下内容之外，上面列出的所有 `DateField` 提取也可以用于 `DateTimeField`。

**class ExtractHour(*expression*, *tzinfo=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/datetime.py#L171)**

**lookup_name = 'hour'**

**class ExtractMinute(*expression*, *tzinfo=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/datetime.py#L175)**

**lookup_name = 'minute'**

**class ExtractSecond(*expression*, *tzinfo=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/datetime.py#L179)**

**lookup_name = 'second'**

这些在逻辑上等价于 `Extract('datetime_field', lookup_name)`。每个类同时也是注册在 `DateTimeField` 上的 `Transform`，名称为 `__(lookup_name)`，例如 `__minute`。

`DateTimeField` 示例：

```pycon
>>> from datetime import UTC, datetime
>>> from django.db.models.functions import (
...     ExtractDay,
...     ExtractHour,
...     ExtractMinute,
...     ExtractMonth,
...     ExtractQuarter,
...     ExtractSecond,
...     ExtractWeek,
...     ExtractIsoWeekDay,
...     ExtractWeekDay,
...     ExtractIsoYear,
...     ExtractYear,
... )
>>> start_2015 = datetime(2015, 6, 15, 23, 30, 1, tzinfo=UTC)
>>> end_2015 = datetime(2015, 6, 16, 13, 11, 27, tzinfo=UTC)
>>> Experiment.objects.create(
...     start_datetime=start_2015,
...     start_date=start_2015.date(),
...     end_datetime=end_2015,
...     end_date=end_2015.date(),
... )
>>> Experiment.objects.annotate(
...     year=ExtractYear("start_datetime"),
...     isoyear=ExtractIsoYear("start_datetime"),
...     quarter=ExtractQuarter("start_datetime"),
...     month=ExtractMonth("start_datetime"),
...     week=ExtractWeek("start_datetime"),
...     day=ExtractDay("start_datetime"),
...     weekday=ExtractWeekDay("start_datetime"),
...     isoweekday=ExtractIsoWeekDay("start_datetime"),
...     hour=ExtractHour("start_datetime"),
...     minute=ExtractMinute("start_datetime"),
...     second=ExtractSecond("start_datetime"),
... ).values(
...     "year",
...     "isoyear",
...     "month",
...     "week",
...     "day",
...     "weekday",
...     "isoweekday",
...     "hour",
...     "minute",
...     "second",
... ).get(
...     end_datetime__year=ExtractYear("start_datetime")
... )
{'year': 2015, 'isoyear': 2015, 'quarter': 2, 'month': 6, 'week': 25,
 'day': 15, 'weekday': 2, 'isoweekday': 1, 'hour': 23, 'minute': 30,
 'second': 1}
```

当 [`USE_TZ`](../../settings/index.md#std-setting-USE_TZ) 为 `True` 时，日期时间以 UTC 存储在数据库中。如果 Django 中激活的是其他时区，那么在提取值之前会先把日期时间转换到该时区。下面的示例转换到墨尔本时区（UTC +10:00），这会改变返回的日、星期几和小时的值：

```pycon
>>> from django.utils import timezone
>>> import zoneinfo
>>> melb = zoneinfo.ZoneInfo("Australia/Melbourne")  # UTC+10:00
>>> with timezone.override(melb):
...     Experiment.objects.annotate(
...         day=ExtractDay("start_datetime"),
...         weekday=ExtractWeekDay("start_datetime"),
...         isoweekday=ExtractIsoWeekDay("start_datetime"),
...         hour=ExtractHour("start_datetime"),
...     ).values("day", "weekday", "isoweekday", "hour").get(
...         end_datetime__year=ExtractYear("start_datetime"),
...     )
...
{'day': 16, 'weekday': 3, 'isoweekday': 2, 'hour': 9}
```

显式把时区传给 `Extract` 函数的行为与此相同，并且优先于激活的时区：

```pycon
>>> import zoneinfo
>>> melb = zoneinfo.ZoneInfo("Australia/Melbourne")
>>> Experiment.objects.annotate(
...     day=ExtractDay("start_datetime", tzinfo=melb),
...     weekday=ExtractWeekDay("start_datetime", tzinfo=melb),
...     isoweekday=ExtractIsoWeekDay("start_datetime", tzinfo=melb),
...     hour=ExtractHour("start_datetime", tzinfo=melb),
... ).values("day", "weekday", "isoweekday", "hour").get(
...     end_datetime__year=ExtractYear("start_datetime"),
... )
{'day': 16, 'weekday': 3, 'isoweekday': 2, 'hour': 9}
```

### `Now`

**class Now[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/datetime.py#L213)**

在执行查询时返回数据库服务器的当前日期和时间，通常使用 SQL 的 `CURRENT_TIMESTAMP`。

用法示例：

```pycon
>>> from django.db.models.functions import Now
>>> Article.objects.filter(published__lte=Now())
<QuerySet [<Article: How to Django>]>
```

> **PostgreSQL 的注意事项**
>
> 在 PostgreSQL 上，SQL 的 `CURRENT_TIMESTAMP` 返回的是当前事务开始的时间。因此为了跨数据库兼容，`Now()` 改用 `STATEMENT_TIMESTAMP`。如果你需要事务时间戳，请使用 [`django.contrib.postgres.functions.TransactionNow`](../../contrib/postgres/functions/index.md#django.contrib.postgres.functions.TransactionNow)。

> **Oracle**
>
> 在 Oracle 上，使用 SQL 的 `LOCALTIMESTAMP` 以避免把 `CURRENT_TIMESTAMP` 转换为 `DateTimeField` 时出现问题。

### `Trunc`

**class Trunc(*expression*, *kind*, *output_field=None*, *tzinfo=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/datetime.py#L348)**

把日期截断到某个重要的组成部分。

当你只关心某件事发生在哪一年、哪个小时或哪一天，而不关心确切的秒时，`Trunc`（及其子类）可用于过滤或聚合数据。例如，你可以用 `Trunc` 计算每天的销售量。

`Trunc` 接受一个表示 `DateField`、`TimeField` 或 `DateTimeField` 的 `expression`、一个表示日期或时间部分的 `kind`，以及一个为 `DateTimeField()`、`TimeField()` 或 `DateField()` 的 `output_field`。它根据 `output_field` 返回日期时间、日期或时间，其中 `kind` 及更细的字段被设为最小值。如果省略 `output_field`，则默认为 `expression` 的 `output_field`。可以传入一个 `tzinfo` 子类（通常由 [`zoneinfo`](https://docs.python.org/3/library/zoneinfo.html#module-zoneinfo) 提供），以在特定时区中截断值。

给定日期时间 `2015-06-15 14:30:50.000321+00:00`，内置的 `kind` 返回：

- “year”：2015-01-01 00:00:00+00:00
- “quarter”：2015-04-01 00:00:00+00:00
- “month”：2015-06-01 00:00:00+00:00
- “week”：2015-06-15 00:00:00+00:00
- “day”：2015-06-15 00:00:00+00:00
- “hour”：2015-06-15 14:00:00+00:00
- “minute”：2015-06-15 14:30:00+00:00
- “second”：2015-06-15 14:30:50+00:00

如果 Django 中激活的是其他时区（例如 `Australia/Melbourne`），那么在截断值之前会先把该日期时间转换到新时区。上述示例日期中墨尔本的时区偏移是 +10:00。激活该时区时返回的值将是：

- “year”：2015-01-01 00:00:00+11:00
- “quarter”：2015-04-01 00:00:00+11:00
- “month”：2015-06-01 00:00:00+10:00
- “week”：2015-06-15 00:00:00+10:00
- “day”：2015-06-16 00:00:00+10:00
- “hour”：2015-06-16 00:00:00+10:00
- “minute”：2015-06-16 00:30:00+10:00
- “second”：2015-06-16 00:30:50+10:00

年份和季度的偏移是 +11:00，因为每个结果都落在夏令时切换之前。

上面每个 `kind` 都有对应的 `Trunc` 子类（列在下面），通常应使用它们替代更冗长的等价写法，例如使用 `TruncYear(...)` 而不是 `Trunc(..., kind='year')`。

这些子类都定义为变换（transform），但它们没有注册到任何字段上，因为查找名称已被 `Extract` 子类占用。

用法示例：

```pycon
>>> from datetime import datetime
>>> from django.db.models import Count, DateTimeField
>>> from django.db.models.functions import Trunc
>>> Experiment.objects.create(start_datetime=datetime(2015, 6, 15, 14, 30, 50, 321))
>>> Experiment.objects.create(start_datetime=datetime(2015, 6, 15, 14, 40, 2, 123))
>>> Experiment.objects.create(start_datetime=datetime(2015, 12, 25, 10, 5, 27, 999))
>>> experiments_per_day = (
...     Experiment.objects.annotate(
...         start_day=Trunc("start_datetime", "day", output_field=DateTimeField())
...     )
...     .values("start_day")
...     .annotate(experiments=Count("id"))
... )
>>> for exp in experiments_per_day:
...     print(exp["start_day"], exp["experiments"])
...
2015-06-15 00:00:00 2
2015-12-25 00:00:00 1
>>> experiments = Experiment.objects.annotate(
...     start_day=Trunc("start_datetime", "day", output_field=DateTimeField())
... ).filter(start_day=datetime(2015, 6, 15))
>>> for exp in experiments:
...     print(exp.start_datetime)
...
2015-06-15 14:30:50.000321
2015-06-15 14:40:02.000123
```

> **`Trunc()` 产生不带时区信息的日期时间**
>
> 当 [`USE_TZ`](../../settings/index.md#std-setting-USE_TZ) 为 `True` 时，Django 以 `UTC`（或连接所配置的时区）保存值。由于未提供时 `tzinfo` 默认为 [`TIME_ZONE`](../../settings/index.md#std-setting-TIME_ZONE)，你可能需要提供显式的 `tzinfo` 才能比较截断后的值。下面的示例演示了激活 “Europe/Berlin” 时会发生什么，以及如何对此进行调整：
>
> ```pycon
> >>> from django.utils import timezone
> >>> from datetime import UTC, datetime
> >>> from django.db.models.functions import TruncSecond
> >>> start = datetime(2015, 6, 15, 14, 30, 50, 321)
> >>> start = timezone.make_aware(start)
> >>> exp = Experiment.objects.create(start_datetime=start)
> >>> find_this_exp = Experiment.objects.annotate(
> ...     trunc_start=TruncSecond("start_datetime")
> ... ).filter(trunc_start__lte=start)
> # Comparing local time to UTC finds no results.
> >>> find_this_exp.count()
> 0
> >>> find_this_exp_adjusted = Experiment.objects.annotate(
> ...     trunc_start=TruncSecond("start_datetime", tzinfo=UTC)
> ... ).filter(trunc_start__lte=start)
> >>> find_this_exp_adjusted.count()
> 1
> ```

#### `DateField` 截断

**class TruncYear(*expression*, *output_field=None*, *tzinfo=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/datetime.py#L361)**

**kind = 'year'**

**class TruncMonth(*expression*, *output_field=None*, *tzinfo=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/datetime.py#L369)**

**kind = 'month'**

**class TruncWeek(*expression*, *output_field=None*, *tzinfo=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/datetime.py#L373)**

截断到该周星期一的午夜。

**kind = 'week'**

**class TruncQuarter(*expression*, *output_field=None*, *tzinfo=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/datetime.py#L365)**

**kind = 'quarter'**

这些在逻辑上等价于 `Trunc('date_field', kind)`。它们把日期的所有部分截断到 `kind`，从而可以用较低的精度对日期进行分组或过滤。`expression` 的 `output_field` 可以是 `DateField` 或 `DateTimeField`。

由于 `DateField` 没有时间部分，只有处理日期部分的 `Trunc` 子类才能与 `DateField` 一起使用：

```pycon
>>> from datetime import UTC, datetime
>>> from django.db.models import Count
>>> from django.db.models.functions import TruncMonth, TruncYear
>>> start1 = datetime(2014, 6, 15, 14, 30, 50, 321, tzinfo=UTC)
>>> start2 = datetime(2015, 6, 15, 14, 40, 2, 123, tzinfo=UTC)
>>> start3 = datetime(2015, 12, 31, 17, 5, 27, 999, tzinfo=UTC)
>>> Experiment.objects.create(start_datetime=start1, start_date=start1.date())
>>> Experiment.objects.create(start_datetime=start2, start_date=start2.date())
>>> Experiment.objects.create(start_datetime=start3, start_date=start3.date())
>>> experiments_per_year = (
...     Experiment.objects.annotate(year=TruncYear("start_date"))
...     .values("year")
...     .annotate(experiments=Count("id"))
... )
>>> for exp in experiments_per_year:
...     print(exp["year"], exp["experiments"])
...
2014-01-01 1
2015-01-01 2

>>> import zoneinfo
>>> melb = zoneinfo.ZoneInfo("Australia/Melbourne")
>>> experiments_per_month = (
...     Experiment.objects.annotate(month=TruncMonth("start_datetime", tzinfo=melb))
...     .values("month")
...     .annotate(experiments=Count("id"))
... )
>>> for exp in experiments_per_month:
...     print(exp["month"], exp["experiments"])
...
2015-06-01 00:00:00+10:00 1
2016-01-01 00:00:00+11:00 1
2014-06-01 00:00:00+10:00 1
```

#### `DateTimeField` 截断

**class TruncDate(*expression*, *tzinfo=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/datetime.py#L383)**

**lookup_name = 'date'**

**output_field = DateField()**

`TruncDate` 把 `expression` 转换为日期，而不是使用内置的 SQL 截断函数。它也注册为 `DateTimeField` 上的变换，名称为 `__date`。

**class TruncTime(*expression*, *tzinfo=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/datetime.py#L395)**

**lookup_name = 'time'**

**output_field = TimeField()**

`TruncTime` 把 `expression` 转换为时间，而不是使用内置的 SQL 截断函数。它也注册为 `DateTimeField` 上的变换，名称为 `__time`。

**class TruncDay(*expression*, *output_field=None*, *tzinfo=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/datetime.py#L379)**

**kind = 'day'**

**class TruncHour(*expression*, *output_field=None*, *tzinfo=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/datetime.py#L407)**

**kind = 'hour'**

**class TruncMinute(*expression*, *output_field=None*, *tzinfo=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/datetime.py#L411)**

**kind = 'minute'**

**class TruncSecond(*expression*, *output_field=None*, *tzinfo=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/datetime.py#L415)**

**kind = 'second'**

这些在逻辑上等价于 `Trunc('datetime_field', kind)`。它们把日期的所有部分截断到 `kind`，从而可以用较低的精度对日期时间进行分组或过滤。`expression` 的 `output_field` 必须是 `DateTimeField`。

用法示例：

```pycon
>>> from datetime import UTC, date, datetime
>>> from django.db.models import Count
>>> from django.db.models.functions import (
...     TruncDate,
...     TruncDay,
...     TruncHour,
...     TruncMinute,
...     TruncSecond,
... )
>>> import zoneinfo
>>> start1 = datetime(2014, 6, 15, 14, 30, 50, 321, tzinfo=UTC)
>>> Experiment.objects.create(start_datetime=start1, start_date=start1.date())
>>> melb = zoneinfo.ZoneInfo("Australia/Melbourne")
>>> Experiment.objects.annotate(
...     date=TruncDate("start_datetime"),
...     day=TruncDay("start_datetime", tzinfo=melb),
...     hour=TruncHour("start_datetime", tzinfo=melb),
...     minute=TruncMinute("start_datetime"),
...     second=TruncSecond("start_datetime"),
... ).values("date", "day", "hour", "minute", "second").get()
{'date': datetime.date(2014, 6, 15),
 'day': datetime.datetime(2014, 6, 16, 0, 0, tzinfo=zoneinfo.ZoneInfo('Australia/Melbourne')),
 'hour': datetime.datetime(2014, 6, 16, 0, 0, tzinfo=zoneinfo.ZoneInfo('Australia/Melbourne')),
 'minute': 'minute': datetime.datetime(2014, 6, 15, 14, 30, tzinfo=UTC),
 'second': datetime.datetime(2014, 6, 15, 14, 30, 50, tzinfo=UTC)
}
```

#### `TimeField` 截断

**class TruncHour(*expression*, *output_field=None*, *tzinfo=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/datetime.py#L407)**

**kind = 'hour'**

**class TruncMinute(*expression*, *output_field=None*, *tzinfo=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/datetime.py#L411)**

**kind = 'minute'**

**class TruncSecond(*expression*, *output_field=None*, *tzinfo=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/datetime.py#L415)**

**kind = 'second'**

这些在逻辑上等价于 `Trunc('time_field', kind)`。它们把时间的所有部分截断到 `kind`，从而可以用较低的精度对时间进行分组或过滤。`expression` 的 `output_field` 可以是 `TimeField` 或 `DateTimeField`。

由于 `TimeField` 没有日期部分，只有处理时间部分的 `Trunc` 子类才能与 `TimeField` 一起使用：

```pycon
>>> from datetime import UTC, datetime
>>> from django.db.models import Count, TimeField
>>> from django.db.models.functions import TruncHour
>>> start1 = datetime(2014, 6, 15, 14, 30, 50, 321, tzinfo=UTC)
>>> start2 = datetime(2014, 6, 15, 14, 40, 2, 123, tzinfo=UTC)
>>> start3 = datetime(2015, 12, 31, 17, 5, 27, 999, tzinfo=UTC)
>>> Experiment.objects.create(start_datetime=start1, start_time=start1.time())
>>> Experiment.objects.create(start_datetime=start2, start_time=start2.time())
>>> Experiment.objects.create(start_datetime=start3, start_time=start3.time())
>>> experiments_per_hour = (
...     Experiment.objects.annotate(
...         hour=TruncHour("start_datetime", output_field=TimeField()),
...     )
...     .values("hour")
...     .annotate(experiments=Count("id"))
... )
>>> for exp in experiments_per_hour:
...     print(exp["hour"], exp["experiments"])
...
14:00:00 2
17:00:00 1

>>> import zoneinfo
>>> melb = zoneinfo.ZoneInfo("Australia/Melbourne")
>>> experiments_per_hour = (
...     Experiment.objects.annotate(
...         hour=TruncHour("start_datetime", tzinfo=melb),
...     )
...     .values("hour")
...     .annotate(experiments=Count("id"))
... )
>>> for exp in experiments_per_hour:
...     print(exp["hour"], exp["experiments"])
...
2014-06-16 00:00:00+10:00 2
2016-01-01 04:00:00+11:00 1
```

## JSON 函数

### `JSONArray`

**class JSONArray(**expressions*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/json.py#L8)**

接受一个字段名或表达式的列表，并返回包含这些值的 JSON 数组。

用法示例：

```pycon
>>> from django.db.models import F
>>> from django.db.models.functions import JSONArray, Lower
>>> Author.objects.create(name="Margaret Smith", alias="msmith", age=25)
>>> author = Author.objects.annotate(
...     json_array=JSONArray(
...         Lower("name"),
...         "alias",
...         F("age") * 2,
...     )
... ).get()
>>> author.json_array
['margaret smith', 'msmith', 50]
```

### `JSONObject`

**class JSONObject(***fields*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/json.py#L68)**

接受一个键值对列表，并返回包含这些键值对的 JSON 对象。

用法示例：

```pycon
>>> from django.db.models import F
>>> from django.db.models.functions import JSONObject, Lower
>>> Author.objects.create(name="Margaret Smith", alias="msmith", age=25)
>>> author = Author.objects.annotate(
...     json_object=JSONObject(
...         name=Lower("name"),
...         alias="alias",
...         age=F("age") * 2,
...     )
... ).get()
>>> author.json_object
{'name': 'margaret smith', 'alias': 'msmith', 'age': 50}
```

## 数学函数

在数学函数示例中，我们将使用下面的模型：

```python
class Vector(models.Model):
    x = models.FloatField()
    y = models.FloatField()
```

### `Abs`

**class Abs(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/math.py#L13)**

返回数值字段或表达式的绝对值。

用法示例：

```pycon
>>> from django.db.models.functions import Abs
>>> Vector.objects.create(x=-0.5, y=1.1)
>>> vector = Vector.objects.annotate(x_abs=Abs("x"), y_abs=Abs("y")).get()
>>> vector.x_abs, vector.y_abs
(0.5, 1.1)
```

它也可以注册为变换。例如：

```pycon
>>> from django.db.models import FloatField
>>> from django.db.models.functions import Abs
>>> FloatField.register_lookup(Abs)
>>> # Get vectors inside the unit cube
>>> vectors = Vector.objects.filter(x__abs__lt=1, y__abs__lt=1)
```

### `ACos`

**class ACos(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/math.py#L18)**

返回数值字段或表达式的反余弦。表达式的值必须在 -1 到 1 的范围内。

用法示例：

```pycon
>>> from django.db.models.functions import ACos
>>> Vector.objects.create(x=0.5, y=-0.9)
>>> vector = Vector.objects.annotate(x_acos=ACos("x"), y_acos=ACos("y")).get()
>>> vector.x_acos, vector.y_acos
(1.0471975511965979, 2.6905658417935308)
```

它也可以注册为变换。例如：

```pycon
>>> from django.db.models import FloatField
>>> from django.db.models.functions import ACos
>>> FloatField.register_lookup(ACos)
>>> # Get vectors whose arccosine is less than 1
>>> vectors = Vector.objects.filter(x__acos__lt=1, y__acos__lt=1)
```

### `ASin`

**class ASin(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/math.py#L23)**

返回数值字段或表达式的反正弦。表达式的值必须在 -1 到 1 的范围内。

用法示例：

```pycon
>>> from django.db.models.functions import ASin
>>> Vector.objects.create(x=0, y=1)
>>> vector = Vector.objects.annotate(x_asin=ASin("x"), y_asin=ASin("y")).get()
>>> vector.x_asin, vector.y_asin
(0.0, 1.5707963267948966)
```

它也可以注册为变换。例如：

```pycon
>>> from django.db.models import FloatField
>>> from django.db.models.functions import ASin
>>> FloatField.register_lookup(ASin)
>>> # Get vectors whose arcsine is less than 1
>>> vectors = Vector.objects.filter(x__asin__lt=1, y__asin__lt=1)
```

### `ATan`

**class ATan(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/math.py#L28)**

返回数值字段或表达式的反正切。

用法示例：

```pycon
>>> from django.db.models.functions import ATan
>>> Vector.objects.create(x=3.12, y=6.987)
>>> vector = Vector.objects.annotate(x_atan=ATan("x"), y_atan=ATan("y")).get()
>>> vector.x_atan, vector.y_atan
(1.2606282660069106, 1.428638798133829)
```

它也可以注册为变换。例如：

```pycon
>>> from django.db.models import FloatField
>>> from django.db.models.functions import ATan
>>> FloatField.register_lookup(ATan)
>>> # Get vectors whose arctangent is less than 2
>>> vectors = Vector.objects.filter(x__atan__lt=2, y__atan__lt=2)
```

### `ATan2`

**class ATan2(*expression1*, *expression2*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/math.py#L33)**

返回 `expression1 / expression2` 的反正切。

用法示例：

```pycon
>>> from django.db.models.functions import ATan2
>>> Vector.objects.create(x=2.5, y=1.9)
>>> vector = Vector.objects.annotate(atan2=ATan2("x", "y")).get()
>>> vector.atan2
0.9209258773829491
```

### `Ceil`

**class Ceil(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/math.py#L61)**

返回大于或等于数值字段或表达式的最小整数。

用法示例：

```pycon
>>> from django.db.models.functions import Ceil
>>> Vector.objects.create(x=3.12, y=7.0)
>>> vector = Vector.objects.annotate(x_ceil=Ceil("x"), y_ceil=Ceil("y")).get()
>>> vector.x_ceil, vector.y_ceil
(4.0, 7.0)
```

它也可以注册为变换。例如：

```pycon
>>> from django.db.models import FloatField
>>> from django.db.models.functions import Ceil
>>> FloatField.register_lookup(Ceil)
>>> # Get vectors whose ceil is less than 10
>>> vectors = Vector.objects.filter(x__ceil__lt=10, y__ceil__lt=10)
```

### `Cos`

**class Cos(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/math.py#L69)**

返回数值字段或表达式的余弦。

用法示例：

```pycon
>>> from django.db.models.functions import Cos
>>> Vector.objects.create(x=-8.0, y=3.1415926)
>>> vector = Vector.objects.annotate(x_cos=Cos("x"), y_cos=Cos("y")).get()
>>> vector.x_cos, vector.y_cos
(-0.14550003380861354, -0.9999999999999986)
```

它也可以注册为变换。例如：

```pycon
>>> from django.db.models import FloatField
>>> from django.db.models.functions import Cos
>>> FloatField.register_lookup(Cos)
>>> # Get vectors whose cosine is less than 0.5
>>> vectors = Vector.objects.filter(x__cos__lt=0.5, y__cos__lt=0.5)
```

### `Cot`

**class Cot(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/math.py#L74)**

返回数值字段或表达式的余切。

用法示例：

```pycon
>>> from django.db.models.functions import Cot
>>> Vector.objects.create(x=12.0, y=1.0)
>>> vector = Vector.objects.annotate(x_cot=Cot("x"), y_cot=Cot("y")).get()
>>> vector.x_cot, vector.y_cot
(-1.5726734063976826, 0.642092615934331)
```

它也可以注册为变换。例如：

```pycon
>>> from django.db.models import FloatField
>>> from django.db.models.functions import Cot
>>> FloatField.register_lookup(Cot)
>>> # Get vectors whose cotangent is less than 1
>>> vectors = Vector.objects.filter(x__cot__lt=1, y__cot__lt=1)
```

### `Degrees`

**class Degrees(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/math.py#L84)**

把数值字段或表达式从弧度转换为角度。

用法示例：

```pycon
>>> from django.db.models.functions import Degrees
>>> Vector.objects.create(x=-1.57, y=3.14)
>>> vector = Vector.objects.annotate(x_d=Degrees("x"), y_d=Degrees("y")).get()
>>> vector.x_d, vector.y_d
(-89.95437383553924, 179.9087476710785)
```

它也可以注册为变换。例如：

```pycon
>>> from django.db.models import FloatField
>>> from django.db.models.functions import Degrees
>>> FloatField.register_lookup(Degrees)
>>> # Get vectors whose degrees are less than 360
>>> vectors = Vector.objects.filter(x__degrees__lt=360, y__degrees__lt=360)
```

### `Exp`

**class Exp(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/math.py#L97)**

返回 `e`（自然对数底数）的数值字段或表达式次幂的值。

用法示例：

```pycon
>>> from django.db.models.functions import Exp
>>> Vector.objects.create(x=5.4, y=-2.0)
>>> vector = Vector.objects.annotate(x_exp=Exp("x"), y_exp=Exp("y")).get()
>>> vector.x_exp, vector.y_exp
(221.40641620418717, 0.1353352832366127)
```

它也可以注册为变换。例如：

```pycon
>>> from django.db.models import FloatField
>>> from django.db.models.functions import Exp
>>> FloatField.register_lookup(Exp)
>>> # Get vectors whose exp() is greater than 10
>>> vectors = Vector.objects.filter(x__exp__gt=10, y__exp__gt=10)
```

### `Floor`

**class Floor(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/math.py#L102)**

返回不大于数值字段或表达式的最大整数值。

用法示例：

```pycon
>>> from django.db.models.functions import Floor
>>> Vector.objects.create(x=5.4, y=-2.3)
>>> vector = Vector.objects.annotate(x_floor=Floor("x"), y_floor=Floor("y")).get()
>>> vector.x_floor, vector.y_floor
(5.0, -3.0)
```

它也可以注册为变换。例如：

```pycon
>>> from django.db.models import FloatField
>>> from django.db.models.functions import Floor
>>> FloatField.register_lookup(Floor)
>>> # Get vectors whose floor() is greater than 10
>>> vectors = Vector.objects.filter(x__floor__gt=10, y__floor__gt=10)
```

### `Ln`

**class Ln(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/math.py#L107)**

返回数值字段或表达式的自然对数。

用法示例：

```pycon
>>> from django.db.models.functions import Ln
>>> Vector.objects.create(x=5.4, y=233.0)
>>> vector = Vector.objects.annotate(x_ln=Ln("x"), y_ln=Ln("y")).get()
>>> vector.x_ln, vector.y_ln
(1.6863989535702288, 5.4510384535657)
```

它也可以注册为变换。例如：

```pycon
>>> from django.db.models import FloatField
>>> from django.db.models.functions import Ln
>>> FloatField.register_lookup(Ln)
>>> # Get vectors whose value greater than e
>>> vectors = Vector.objects.filter(x__ln__gt=1, y__ln__gt=1)
```

### `Log`

**class Log(*expression1*, *expression2*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/math.py#L112)**

接受两个数值字段或表达式，并返回以第一个为底、第二个的对数。

用法示例：

```pycon
>>> from django.db.models.functions import Log
>>> Vector.objects.create(x=2.0, y=4.0)
>>> vector = Vector.objects.annotate(log=Log("x", "y")).get()
>>> vector.log
2.0
```

### `Mod`

**class Mod(*expression1*, *expression2*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/math.py#L126)**

接受两个数值字段或表达式，并返回第一个除以第二个的余数（取模运算）。

用法示例：

```pycon
>>> from django.db.models.functions import Mod
>>> Vector.objects.create(x=5.4, y=2.3)
>>> vector = Vector.objects.annotate(mod=Mod("x", "y")).get()
>>> vector.mod
0.8
```

### `Pi`

**class Pi(***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/math.py#L131)**

返回数学常数 `π` 的值。

### `Power`

**class Power(*expression1*, *expression2*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/math.py#L141)**

接受两个数值字段或表达式，并返回第一个的第二个次幂的值。

用法示例：

```pycon
>>> from django.db.models.functions import Power
>>> Vector.objects.create(x=2, y=-2)
>>> vector = Vector.objects.annotate(power=Power("x", "y")).get()
>>> vector.power
0.25
```

### `Radians`

**class Radians(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/math.py#L146)**

把数值字段或表达式从角度转换为弧度。

用法示例：

```pycon
>>> from django.db.models.functions import Radians
>>> Vector.objects.create(x=-90, y=180)
>>> vector = Vector.objects.annotate(x_r=Radians("x"), y_r=Radians("y")).get()
>>> vector.x_r, vector.y_r
(-1.5707963267948966, 3.141592653589793)
```

它也可以注册为变换。例如：

```pycon
>>> from django.db.models import FloatField
>>> from django.db.models.functions import Radians
>>> FloatField.register_lookup(Radians)
>>> # Get vectors whose radians are less than 1
>>> vectors = Vector.objects.filter(x__radians__lt=1, y__radians__lt=1)
```

### `Random`

**class Random(***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/math.py#L159)**

返回 `0.0 ≤ x < 1.0` 范围内的随机值。

### `Round`

**class Round(*expression*, *precision=0*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/math.py#L178)**

把数值字段或表达式舍入到 `precision`（必须是整数）位小数。默认情况下，它舍入到最接近的整数。半值向上还是向下舍入取决于数据库。

用法示例：

```pycon
>>> from django.db.models.functions import Round
>>> Vector.objects.create(x=5.4, y=-2.37)
>>> vector = Vector.objects.annotate(x_r=Round("x"), y_r=Round("y", precision=1)).get()
>>> vector.x_r, vector.y_r
(5.0, -2.4)
```

它也可以注册为变换。例如：

```pycon
>>> from django.db.models import FloatField
>>> from django.db.models.functions import Round
>>> FloatField.register_lookup(Round)
>>> # Get vectors whose round() is less than 20
>>> vectors = Vector.objects.filter(x__round__lt=20, y__round__lt=20)
```

### `Sign`

**class Sign(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/math.py#L197)**

返回数值字段或表达式的符号（-1、0、1）。

用法示例：

```pycon
>>> from django.db.models.functions import Sign
>>> Vector.objects.create(x=5.4, y=-2.3)
>>> vector = Vector.objects.annotate(x_sign=Sign("x"), y_sign=Sign("y")).get()
>>> vector.x_sign, vector.y_sign
(1, -1)
```

它也可以注册为变换。例如：

```pycon
>>> from django.db.models import FloatField
>>> from django.db.models.functions import Sign
>>> FloatField.register_lookup(Sign)
>>> # Get vectors whose signs of components are less than 0.
>>> vectors = Vector.objects.filter(x__sign__lt=0, y__sign__lt=0)
```

### `Sin`

**class Sin(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/math.py#L202)**

返回数值字段或表达式的正弦。

用法示例：

```pycon
>>> from django.db.models.functions import Sin
>>> Vector.objects.create(x=5.4, y=-2.3)
>>> vector = Vector.objects.annotate(x_sin=Sin("x"), y_sin=Sin("y")).get()
>>> vector.x_sin, vector.y_sin
(-0.7727644875559871, -0.7457052121767203)
```

它也可以注册为变换。例如：

```pycon
>>> from django.db.models import FloatField
>>> from django.db.models.functions import Sin
>>> FloatField.register_lookup(Sin)
>>> # Get vectors whose sin() is less than 0
>>> vectors = Vector.objects.filter(x__sin__lt=0, y__sin__lt=0)
```

### `Sqrt`

**class Sqrt(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/math.py#L207)**

返回非负数值字段或表达式的平方根。

用法示例：

```pycon
>>> from django.db.models.functions import Sqrt
>>> Vector.objects.create(x=4.0, y=12.0)
>>> vector = Vector.objects.annotate(x_sqrt=Sqrt("x"), y_sqrt=Sqrt("y")).get()
>>> vector.x_sqrt, vector.y_sqrt
(2.0, 3.46410)
```

它也可以注册为变换。例如：

```pycon
>>> from django.db.models import FloatField
>>> from django.db.models.functions import Sqrt
>>> FloatField.register_lookup(Sqrt)
>>> # Get vectors whose sqrt() is less than 5
>>> vectors = Vector.objects.filter(x__sqrt__lt=5, y__sqrt__lt=5)
```

### `Tan`

**class Tan(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/math.py#L212)**

返回数值字段或表达式的正切。

用法示例：

```pycon
>>> from django.db.models.functions import Tan
>>> Vector.objects.create(x=0, y=12)
>>> vector = Vector.objects.annotate(x_tan=Tan("x"), y_tan=Tan("y")).get()
>>> vector.x_tan, vector.y_tan
(0.0, -0.6358599286615808)
```

它也可以注册为变换。例如：

```pycon
>>> from django.db.models import FloatField
>>> from django.db.models.functions import Tan
>>> FloatField.register_lookup(Tan)
>>> # Get vectors whose tangent is less than 0
>>> vectors = Vector.objects.filter(x__tan__lt=0, y__tan__lt=0)
```

## 文本函数

### `Chr`

**class Chr(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/text.py#L42)**

接受一个数值字段或表达式，并把该表达式的文本表示作为单个字符返回。它的工作方式与 Python 的 [`chr()`](https://docs.python.org/3/builtins/functions.html#chr) 函数相同。

与 [`Length`](#django.db.models.functions.Length) 一样，它可以注册为 `IntegerField` 上的变换。默认查找名称是 `chr`。

用法示例：

```pycon
>>> from django.db.models.functions import Chr
>>> Author.objects.create(name="Margaret Smith")
>>> author = Author.objects.filter(name__startswith=Chr(ord("M"))).get()
>>> print(author.name)
Margaret Smith
```

### `Concat`

**class Concat(**expressions*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/text.py#L125)**

接受一个至少包含两个文本字段或表达式的列表，并返回拼接后的文本。每个参数都必须是文本或字符类型。如果你想把 `TextField()` 与 `CharField()` 拼接，务必告诉 Django `output_field` 应为 `TextField()`。如下面的示例那样拼接 `Value` 时，也需要指定 `output_field`。

此函数永远不会得到空结果。在那些空参数会导致整个表达式为空的数据库后端上，Django 会先确保每个空的部分都被转换为空字符串。

用法示例：

```pycon
>>> # Get the display name as "name (goes_by)"
>>> from django.db.models import CharField, Value as V
>>> from django.db.models.functions import Concat
>>> Author.objects.create(name="Margaret Smith", goes_by="Maggie")
>>> author = Author.objects.annotate(
...     screen_name=Concat("name", V(" ("), "goes_by", V(")"), output_field=CharField())
... ).get()
>>> print(author.screen_name)
Margaret Smith (Maggie)
```

### `Left`

**class Left(*expression*, *length*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/text.py#L154)**

返回给定文本字段或表达式的前 `length` 个字符。

用法示例：

```pycon
>>> from django.db.models.functions import Left
>>> Author.objects.create(name="Margaret Smith")
>>> author = Author.objects.annotate(first_initial=Left("name", 1)).get()
>>> print(author.first_initial)
M
```

### `Length`

**class Length(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/text.py#L179)**

接受单个文本字段或表达式，并返回该值包含的字符数。如果表达式为空，那么长度也会为空。

用法示例：

```pycon
>>> # Get the length of the name and goes_by fields
>>> from django.db.models.functions import Length
>>> Author.objects.create(name="Margaret Smith")
>>> author = Author.objects.annotate(
...     name_length=Length("name"), goes_by_length=Length("goes_by")
... ).get()
>>> print(author.name_length, author.goes_by_length)
(14, None)
```

它也可以注册为变换。例如：

```pycon
>>> from django.db.models import CharField
>>> from django.db.models.functions import Length
>>> CharField.register_lookup(Length)
>>> # Get authors whose name is longer than 7 characters
>>> authors = Author.objects.filter(name__length__gt=7)
```

### `Lower`

**class Lower(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/text.py#L192)**

接受单个文本字段或表达式，并返回其小写表示。

它也可以如 [`Length`](#django.db.models.functions.Length) 中所述注册为变换。

用法示例：

```pycon
>>> from django.db.models.functions import Lower
>>> Author.objects.create(name="Margaret Smith")
>>> author = Author.objects.annotate(name_lower=Lower("name")).get()
>>> print(author.name_lower)
margaret smith
```

### `LPad`

**class LPad(*expression*, *length*, *fill_text=Value(' ')*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/text.py#L197)**

返回给定文本字段或表达式的值，并在左侧用 `fill_text` 填充，使结果值的长度为 `length` 个字符。默认的 `fill_text` 是一个空格。

用法示例：

```pycon
>>> from django.db.models import Value
>>> from django.db.models.functions import LPad
>>> Author.objects.create(name="John", alias="j")
>>> Author.objects.update(name=LPad("name", 8, Value("abc")))
1
>>> print(Author.objects.get(alias="j").name)
abcaJohn
```

### `LTrim`

**class LTrim(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/text.py#L211)**

与 [`Trim`](#django.db.models.functions.Trim) 类似，但只移除前导空格。

### `MD5`

**class MD5(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/text.py#L216)**

接受单个文本字段或表达式，并返回该字符串的 MD5 哈希值。

它也可以如 [`Length`](#django.db.models.functions.Length) 中所述注册为变换。

用法示例：

```pycon
>>> from django.db.models.functions import MD5
>>> Author.objects.create(name="Margaret Smith")
>>> author = Author.objects.annotate(name_md5=MD5("name")).get()
>>> print(author.name_md5)
749fb689816b2db85f5b169c2055b247
```

### `Ord`

**class Ord(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/text.py#L221)**

接受单个文本字段或表达式，并返回该表达式第一个字符的 Unicode 码点值。它的工作方式类似于 Python 的 [`ord()`](https://docs.python.org/3/builtins/functions.html#ord) 函数，但如果表达式长度超过一个字符，也不会抛出异常。

它也可以如 [`Length`](#django.db.models.functions.Length) 中所述注册为变换。默认查找名称是 `ord`。

用法示例：

```pycon
>>> from django.db.models.functions import Ord
>>> Author.objects.create(name="Margaret Smith")
>>> author = Author.objects.annotate(name_code_point=Ord("name")).get()
>>> print(author.name_code_point)
77
```

### `Repeat`

**class Repeat(*expression*, *number*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/text.py#L233)**

返回给定文本字段或表达式的值重复 `number` 次的结果。

用法示例：

```pycon
>>> from django.db.models.functions import Repeat
>>> Author.objects.create(name="John", alias="j")
>>> Author.objects.update(name=Repeat("name", 3))
1
>>> print(Author.objects.get(alias="j").name)
JohnJohnJohn
```

### `Replace`

**class Replace(*expression*, *text*, *replacement=Value('')*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/text.py#L253)**

把 `expression` 中所有 occurrences `text` 替换为 `replacement`。默认的替换文本是空字符串。该函数的参数区分大小写。

用法示例：

```pycon
>>> from django.db.models import Value
>>> from django.db.models.functions import Replace
>>> Author.objects.create(name="Margaret Johnson")
>>> Author.objects.create(name="Margaret Smith")
>>> Author.objects.update(name=Replace("name", Value("Margaret"), Value("Margareth")))
2
>>> Author.objects.values("name")
<QuerySet [{'name': 'Margareth Johnson'}, {'name': 'Margareth Smith'}]>
```

### `Reverse`

**class Reverse(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/text.py#L260)**

接受单个文本字段或表达式，并按相反顺序返回该表达式的字符。

它也可以如 [`Length`](#django.db.models.functions.Length) 中所述注册为变换。默认查找名称是 `reverse`。

用法示例：

```pycon
>>> from django.db.models.functions import Reverse
>>> Author.objects.create(name="Margaret Smith")
>>> author = Author.objects.annotate(backward=Reverse("name")).get()
>>> print(author.backward)
htimS teragraM
```

### `Right`

**class Right(*expression*, *length*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/text.py#L282)**

返回给定文本字段或表达式的后 `length` 个字符。

用法示例：

```pycon
>>> from django.db.models.functions import Right
>>> Author.objects.create(name="Margaret Smith")
>>> author = Author.objects.annotate(last_letter=Right("name", 1)).get()
>>> print(author.last_letter)
h
```

### `RPad`

**class RPad(*expression*, *length*, *fill_text=Value(' ')*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/text.py#L293)**

与 [`LPad`](#django.db.models.functions.LPad) 类似，但在右侧填充。

### `RTrim`

**class RTrim(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/text.py#L297)**

与 [`Trim`](#django.db.models.functions.Trim) 类似，但只移除尾随空格。

### `SHA1`、`SHA224`、`SHA256`、`SHA384` 和 `SHA512`

**class SHA1(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/text.py#L302)**

**class SHA224(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/text.py#L307)**

**class SHA256(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/text.py#L315)**

**class SHA384(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/text.py#L320)**

**class SHA512(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/text.py#L325)**

接受单个文本字段或表达式，并返回该字符串对应的哈希值。

它们也可以如 [`Length`](#django.db.models.functions.Length) 中所述注册为变换。

用法示例：

```pycon
>>> from django.db.models.functions import SHA1
>>> Author.objects.create(name="Margaret Smith")
>>> author = Author.objects.annotate(name_sha1=SHA1("name")).get()
>>> print(author.name_sha1)
b87efd8a6c991c390be5a68e8a7945a7851c7e5c
```

> **PostgreSQL**
>
> 必须安装 [pgcrypto 扩展](https://www.postgresql.org/docs/current/pgcrypto.html)。你可以使用 [`CryptoExtension`](../../contrib/postgres/operations/index.md#django.contrib.postgres.operations.CryptoExtension) 迁移操作来安装它。

> **Oracle**
>
> Oracle 不支持 `SHA224` 函数。

### `StrIndex`

**class StrIndex(*expression*, *substring*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/text.py#L330)**

返回一个正整数，对应 `substring` 在 `expression` 中首次出现的位置（从 1 开始索引）；如果找不到 `substring`，则返回 0。

用法示例：

```pycon
>>> from django.db.models import Value as V
>>> from django.db.models.functions import StrIndex
>>> Author.objects.create(name="Margaret Smith")
>>> Author.objects.create(name="Smith, Margaret")
>>> Author.objects.create(name="Margaret Jackson")
>>> Author.objects.filter(name="Margaret Jackson").annotate(
...     smith_index=StrIndex("name", V("Smith"))
... ).get().smith_index
0
>>> authors = Author.objects.annotate(smith_index=StrIndex("name", V("Smith"))).filter(
...     smith_index__gt=0
... )
<QuerySet [<Author: Margaret Smith>, <Author: Smith, Margaret>]>
```

> **警告**
>
> 在 MySQL 中，数据库表的[排序规则](../../databases/index.md#mysql-collation)决定字符串比较（例如此函数的 `expression` 和 `substring`）是否区分大小写。默认情况下比较不区分大小写。

### `Substr`

**class Substr(*expression*, *pos*, *length=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/text.py#L345)**

从字段或表达式的位置 `pos` 开始，返回长度为 `length` 的子串。位置从 1 开始索引，因此位置必须大于 0。如果 `length` 为 `None`，则返回字符串的其余部分。

用法示例：

```pycon
>>> # Set the alias to the first 5 characters of the name as lowercase
>>> from django.db.models.functions import Lower, Substr
>>> Author.objects.create(name="Margaret Smith")
>>> Author.objects.update(alias=Lower(Substr("name", 1, 5)))
1
>>> print(Author.objects.get(name="Margaret Smith").alias)
marga
```

### `Trim`

**class Trim(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/text.py#L370)**

返回给定文本字段或表达式去除前导和尾随空格后的值。

用法示例：

```pycon
>>> from django.db.models.functions import Trim
>>> Author.objects.create(name="  John  ", alias="j")
>>> Author.objects.update(name=Trim("name"))
1
>>> print(Author.objects.get(alias="j").name)
John
```

### `Upper`

**class Upper(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/text.py#L375)**

接受单个文本字段或表达式，并返回其大写表示。

它也可以如 [`Length`](#django.db.models.functions.Length) 中所述注册为变换。

用法示例：

```pycon
>>> from django.db.models.functions import Upper
>>> Author.objects.create(name="Margaret Smith")
>>> author = Author.objects.annotate(name_upper=Upper("name")).get()
>>> print(author.name_upper)
MARGARET SMITH
```

## UUID 函数

### `UUID4`

Django 6.1 中的新功能。

**class UUID4[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/uuid.py#L6)**

生成一个[**版本 4 UUID**](https://datatracker.ietf.org/doc/html/rfc9562.html#section-5.4)，它是随机的，并使用密码学安全的方法生成。

> **可用性**
>
> 在 PostgreSQL、SQLite、MariaDB 11.7 或更高版本，以及 Oracle 23ai/26ai（23.9）或更高版本上可用。

### `UUID7`

Django 6.1 中的新功能。

**class UUID7(*shift=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/uuid.py#L47)**

生成一个[**版本 7 UUID**](https://datatracker.ietf.org/doc/html/rfc9562.html#section-5.7)，它以基于时间的组成部分开头。

> **可用性**
>
> 在 PostgreSQL 18 或更高版本、MariaDB 11.7 或更高版本，以及 Python 3.14 或更高版本上的 SQLite 上可用。

> **`shift`**
>
> 在 PostgreSQL 上，`UUID7` 还支持一个可选的 `shift` 值，可用于偏移所生成 UUID 的时间戳。它应是一个 [`datetime.timedelta`](https://docs.python.org/3/library/datetime.html#datetime.timedelta) 或 `output_field` 为 [`DurationField`](../fields/index.md#django.db.models.DurationField) 的表达式。正值会把时间戳移向未来，负值会移向过去。

## 窗口函数

有许多函数可用于 [`Window`](../expressions/index.md#django.db.models.expressions.Window) 表达式中，用来计算元素的排名或某些行的 [`Ntile`](#django.db.models.functions.Ntile)。

### `CumeDist`

**class CumeDist(**expressions*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/window.py#L19)**

计算某个值在窗口或分区内的累积分布。累积分布定义为在当前行之前或与当前行并列（peer）的行数，除以帧中的总行数。

### `DenseRank`

**class DenseRank(**expressions*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/window.py#L25)**

等价于 [`Rank`](#django.db.models.functions.Rank)，但没有间隙。

### `FirstValue`

**class FirstValue(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/window.py#L31)**

返回在窗口帧第一行处求值的结果，如果不存在这样的值则返回 `None`。

### `Lag`

**class Lag(*expression*, *offset=1*, *default=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/window.py#L60)**

计算按 `offset` 偏移后的值，如果该处没有行，则返回 `default`。

`default` 必须与 `expression` 类型相同，不过这只由数据库验证，而不是在 Python 中验证。

> **MariaDB 与 `default`**
>
> MariaDB [不支持](https://jira.mariadb.org/browse/MDEV-12981) `default` 参数。

### `LastValue`

**class LastValue(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/window.py#L64)**

与 [`FirstValue`](#django.db.models.functions.FirstValue) 类似，它计算给定 frame 子句中的最后一个值。

### `Lead`

**class Lead(*expression*, *offset=1*, *default=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/window.py#L70)**

计算给定[帧](../expressions/index.md#window-frames)中的向后（leading）值。`offset` 和 `default` 都是相对于当前行求值的。

`default` 必须与 `expression` 类型相同，不过这只由数据库验证，而不是在 Python 中验证。

> **MariaDB 与 `default`**
>
> MariaDB [不支持](https://jira.mariadb.org/browse/MDEV-12981) `default` 参数。

### `NthValue`

**class NthValue(*expression*, *nth=1*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/window.py#L74)**

计算窗口内相对于偏移 `nth`（必须是正值）的那一行。如果不存在这样的行，则返回 `None`。

某些数据库对不存在的第 n 个值可能有不同的处理方式。例如，对于基于字符的表达式，Oracle 返回空字符串而不是 `None`。Django 在这些情况下不做任何转换。

### `Ntile`

**class Ntile(*num_buckets=1*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/window.py#L94)**

为 frame 子句中的每一行计算一个分区，在 1 到 `num_buckets` 之间尽可能均匀地分配编号。如果各行不能均匀地分到若干个桶中，那么会有一个或多个桶被更频繁地用到。

### `PercentRank`

**class PercentRank(**expressions*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/window.py#L105)**

计算 frame 子句中各行的相对排名。此计算等价于求值：

```text
(rank - 1) / (total rows - 1)
```

下表说明了某一行相对排名的计算：

| 行号 | 值 | 排名 | 计算 | 相对排名 |
|---|---|---|---|---|
| 1 | 15 | 1 | (1-1)/(7-1) | 0.0000 |
| 2 | 20 | 2 | (2-1)/(7-1) | 0.1666 |
| 3 | 20 | 2 | (2-1)/(7-1) | 0.1666 |
| 4 | 20 | 2 | (2-1)/(7-1) | 0.1666 |
| 5 | 30 | 5 | (5-1)/(7-1) | 0.6666 |
| 6 | 30 | 5 | (5-1)/(7-1) | 0.6666 |
| 7 | 40 | 7 | (7-1)/(7-1) | 1.0000 |

### `Rank`

**class Rank(**expressions*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/window.py#L111)**

与 [`RowNumber`](#django.db.models.functions.RowNumber) 类似，此函数对窗口中的行进行排名。计算出的排名包含间隙。使用 [`DenseRank`](#django.db.models.functions.DenseRank) 可以计算没有间隙的排名。

### `RowNumber`

**class RowNumber(**expressions*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/functions/window.py#L117)**

根据 frame 子句的排序，或者在没有对[窗口帧](../expressions/index.md#window-frames)进行分区时根据整个查询的排序，计算行号。
