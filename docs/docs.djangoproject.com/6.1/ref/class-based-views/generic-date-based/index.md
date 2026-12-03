---
source_url: https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-date-based/
source_hash: sha256:d0d1d5407a3fb322c57330b415849ffa53aa50b9ea54f73a8c93fa13e41db3ca
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 通用日期视图

基于日期的通用视图由 [`django.views.generic.dates`](#module-django.views.generic.dates) 提供，用于显示基于日期的数据的逐层下钻页面。

> **说明**
>
> 本页中有些示例假定已在 `myapp/models.py` 中定义了如下 `Article` 模型：
>
> ```python
> from django.db import models
> from django.urls import reverse
>
>
> class Article(models.Model):
>     title = models.CharField(max_length=200)
>     pub_date = models.DateField()
>
>     def get_absolute_url(self):
>         return reverse("article-detail", kwargs={"pk": self.pk})
> ```

## `ArchiveIndexView`

**class ArchiveIndexView[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L413)**

一个顶层索引页面，按日期显示“最新”对象。日期在*未来*的对象不会包含在内，除非你把 `allow_future` 设为 `True`。

**祖先类（MRO）**

- [`django.views.generic.list.MultipleObjectTemplateResponseMixin`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectTemplateResponseMixin)
- [`django.views.generic.base.TemplateResponseMixin`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin)
- [`django.views.generic.dates.BaseArchiveIndexView`](#django.views.generic.dates.BaseArchiveIndexView)
- [`django.views.generic.dates.BaseDateListView`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView)
- [`django.views.generic.list.MultipleObjectMixin`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin)
- [`django.views.generic.dates.DateMixin`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin)
- [`django.views.generic.base.View`](../base/index.md#django.views.generic.base.View)

**上下文**

除了 [`django.views.generic.list.MultipleObjectMixin`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin)（经由 [`django.views.generic.dates.BaseDateListView`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView)）提供的上下文之外，模板的上下文还将包含：

- `date_list`：一个 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.dates) 对象，包含依据 `queryset` 有对象可用的所有年份，以 [`datetime.datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime) 对象表示，按降序排列。

**说明**

- 使用默认的 `context_object_name`（值为 `latest`）。
- 使用默认的 `template_name_suffix`（值为 `_archive`）。
- 默认按年份提供 `date_list`，但可以用属性 `date_list_period` 改为按月或按天。这也适用于所有子类视图。

**示例 myapp/urls.py**：

```python
from django.urls import path
from django.views.generic.dates import ArchiveIndexView

from myapp.models import Article

urlpatterns = [
    path(
        "archive/",
        ArchiveIndexView.as_view(model=Article, date_field="pub_date"),
        name="article_archive",
    ),
]
```

**示例 myapp/article_archive.html**：

```html+django
<ul>
    {% for article in latest %}
        <li>{{ article.pub_date }}: {{ article.title }}</li>
    {% endfor %}
</ul>
```

这会输出所有文章。

## `YearArchiveView`

**class YearArchiveView[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L469)**

一个按年归档页面，显示给定年份中所有可用的月份。日期在*未来*的对象不会显示，除非你把 `allow_future` 设为 `True`。

**祖先类（MRO）**

- [`django.views.generic.list.MultipleObjectTemplateResponseMixin`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectTemplateResponseMixin)
- [`django.views.generic.base.TemplateResponseMixin`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin)
- [`django.views.generic.dates.BaseYearArchiveView`](#django.views.generic.dates.BaseYearArchiveView)
- [`django.views.generic.dates.YearMixin`](../mixins-date-based/index.md#django.views.generic.dates.YearMixin)
- [`django.views.generic.dates.BaseDateListView`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView)
- [`django.views.generic.list.MultipleObjectMixin`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin)
- [`django.views.generic.dates.DateMixin`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin)
- [`django.views.generic.base.View`](../base/index.md#django.views.generic.base.View)

**make_object_list**

一个布尔值，指定是否取出这一年的完整对象列表并把它们传给模板。如果为 `True`，对象列表将可在上下文中使用。如果为 `False`，将使用 `None` 查询集作为对象列表。默认是 `False`。

**get_make_object_list()**

确定是否把对象列表作为上下文的一部分返回。默认返回 [`make_object_list`](#django.views.generic.dates.YearArchiveView.make_object_list)。

**上下文**

除了 [`django.views.generic.list.MultipleObjectMixin`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin)（经由 [`django.views.generic.dates.BaseDateListView`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView)）提供的上下文之外，模板的上下文还将包含：

- `date_list`：一个 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.dates) 对象，包含依据 `queryset` 有对象可用的所有月份，以 [`datetime.datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime) 对象表示，按升序排列。
- `year`：一个表示给定年份的 [`date`](https://docs.python.org/3/library/datetime.html#datetime.date) 对象。
- `next_year`：一个表示下一年第一天的 [`date`](https://docs.python.org/3/library/datetime.html#datetime.date) 对象，依据 [`allow_empty`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView.allow_empty) 和 [`allow_future`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.allow_future)。
- `previous_year`：一个表示上一年第一天的 [`date`](https://docs.python.org/3/library/datetime.html#datetime.date) 对象，依据 [`allow_empty`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView.allow_empty) 和 [`allow_future`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.allow_future)。

**说明**

- 使用默认的 `template_name_suffix`（值为 `_archive_year`）。

**示例 myapp/views.py**：

```python
from django.views.generic.dates import YearArchiveView

from myapp.models import Article

class ArticleYearArchiveView(YearArchiveView):
    queryset = Article.objects.all()
    date_field = "pub_date"
    make_object_list = True
    allow_future = True
```

**示例 myapp/urls.py**：

```python
from django.urls import path

from myapp.views import ArticleYearArchiveView

urlpatterns = [
    path("<int:year>/", ArticleYearArchiveView.as_view(), name="article_year_archive"),
]
```

**示例 myapp/article_archive_year.html**：

```html+django
<ul>
    {% for date in date_list %}
        <li>{{ date|date }}</li>
    {% endfor %}
</ul>

<div>
    <h1>All Articles for {{ year|date:"Y" }}</h1>
    {% for obj in object_list %}
        <p>
            {{ obj.title }} - {{ obj.pub_date|date:"F j, Y" }}
        </p>
    {% endfor %}
</div>
```

## `MonthArchiveView`

**class MonthArchiveView[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L515)**

一个按月归档页面，显示给定月份中所有对象。日期在*未来*的对象不会显示，除非你把 `allow_future` 设为 `True`。

**祖先类（MRO）**

- [`django.views.generic.list.MultipleObjectTemplateResponseMixin`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectTemplateResponseMixin)
- [`django.views.generic.base.TemplateResponseMixin`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin)
- [`django.views.generic.dates.BaseMonthArchiveView`](#django.views.generic.dates.BaseMonthArchiveView)
- [`django.views.generic.dates.YearMixin`](../mixins-date-based/index.md#django.views.generic.dates.YearMixin)
- [`django.views.generic.dates.MonthMixin`](../mixins-date-based/index.md#django.views.generic.dates.MonthMixin)
- [`django.views.generic.dates.BaseDateListView`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView)
- [`django.views.generic.list.MultipleObjectMixin`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin)
- [`django.views.generic.dates.DateMixin`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin)
- [`django.views.generic.base.View`](../base/index.md#django.views.generic.base.View)

**上下文**

除了 [`MultipleObjectMixin`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin)（经由 [`BaseDateListView`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView)）提供的上下文之外，模板的上下文还将包含：

- `date_list`：一个 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.dates) 对象，包含给定月份中依据 `queryset` 有对象可用的所有日期，以 [`datetime.datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime) 对象表示，按升序排列。
- `month`：一个表示给定月份的 [`date`](https://docs.python.org/3/library/datetime.html#datetime.date) 对象。
- `next_month`：一个表示下个月第一天的 [`date`](https://docs.python.org/3/library/datetime.html#datetime.date) 对象，依据 [`allow_empty`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView.allow_empty) 和 [`allow_future`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.allow_future)。
- `previous_month`：一个表示上个月第一天的 [`date`](https://docs.python.org/3/library/datetime.html#datetime.date) 对象，依据 [`allow_empty`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView.allow_empty) 和 [`allow_future`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.allow_future)。

**说明**

- 使用默认的 `template_name_suffix`（值为 `_archive_month`）。

**示例 myapp/views.py**：

```python
from django.views.generic.dates import MonthArchiveView

from myapp.models import Article

class ArticleMonthArchiveView(MonthArchiveView):
    queryset = Article.objects.all()
    date_field = "pub_date"
    allow_future = True
```

**示例 myapp/urls.py**：

```python
from django.urls import path

from myapp.views import ArticleMonthArchiveView

urlpatterns = [
    # Example: /2012/08/
    path(
        "<int:year>/<int:month>/",
        ArticleMonthArchiveView.as_view(month_format="%m"),
        name="archive_month_numeric",
    ),
    # Example: /2012/aug/
    path(
        "<int:year>/<str:month>/",
        ArticleMonthArchiveView.as_view(),
        name="archive_month",
    ),
]
```

**示例 myapp/article_archive_month.html**：

```html+django
<ul>
    {% for article in object_list %}
        <li>{{ article.pub_date|date:"F j, Y" }}: {{ article.title }}</li>
    {% endfor %}
</ul>

<p>
    {% if previous_month %}
        Previous Month: {{ previous_month|date:"F Y" }}
    {% endif %}
    {% if next_month %}
        Next Month: {{ next_month|date:"F Y" }}
    {% endif %}
</p>
```

## `WeekArchiveView`

**class WeekArchiveView[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L577)**

一个按周归档页面，显示给定周中所有对象。日期在*未来*的对象不会显示，除非你把 `allow_future` 设为 `True`。

**祖先类（MRO）**

- [`django.views.generic.list.MultipleObjectTemplateResponseMixin`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectTemplateResponseMixin)
- [`django.views.generic.base.TemplateResponseMixin`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin)
- [`django.views.generic.dates.BaseWeekArchiveView`](#django.views.generic.dates.BaseWeekArchiveView)
- [`django.views.generic.dates.YearMixin`](../mixins-date-based/index.md#django.views.generic.dates.YearMixin)
- [`django.views.generic.dates.WeekMixin`](../mixins-date-based/index.md#django.views.generic.dates.WeekMixin)
- [`django.views.generic.dates.BaseDateListView`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView)
- [`django.views.generic.list.MultipleObjectMixin`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin)
- [`django.views.generic.dates.DateMixin`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin)
- [`django.views.generic.base.View`](../base/index.md#django.views.generic.base.View)

**上下文**

除了 [`MultipleObjectMixin`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin)（经由 [`BaseDateListView`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView)）提供的上下文之外，模板的上下文还将包含：

- `week`：一个表示给定周第一天的 [`date`](https://docs.python.org/3/library/datetime.html#datetime.date) 对象。
- `next_week`：一个表示下一周第一天的 [`date`](https://docs.python.org/3/library/datetime.html#datetime.date) 对象，依据 [`allow_empty`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView.allow_empty) 和 [`allow_future`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.allow_future)。
- `previous_week`：一个表示上一周第一天的 [`date`](https://docs.python.org/3/library/datetime.html#datetime.date) 对象，依据 [`allow_empty`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView.allow_empty) 和 [`allow_future`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.allow_future)。

**说明**

- 使用默认的 `template_name_suffix`（值为 `_archive_week`）。
- `week_format` 属性是一个 [`strptime()`](https://docs.python.org/3/library/time.html#time.strptime) 格式字符串，用于解析周数。支持以下值：

  - `'%U'`：基于美国的周体系，一周从星期日开始。这是默认值。
  - `'%W'`：与 `'%U'` 类似，只是假定一周从星期一开始。它与 ISO 8601 周数不同。
  - `'%V'`：ISO 8601 周数，一周从星期一开始。

**示例 myapp/views.py**：

```python
from django.views.generic.dates import WeekArchiveView

from myapp.models import Article

class ArticleWeekArchiveView(WeekArchiveView):
    queryset = Article.objects.all()
    date_field = "pub_date"
    week_format = "%W"
    allow_future = True
```

**示例 myapp/urls.py**：

```python
from django.urls import path

from myapp.views import ArticleWeekArchiveView

urlpatterns = [
    # Example: /2012/week/23/
    path(
        "<int:year>/week/<int:week>/",
        ArticleWeekArchiveView.as_view(),
        name="archive_week",
    ),
]
```

**示例 myapp/article_archive_week.html**：

```html+django
<h1>Week {{ week|date:'W' }}</h1>

<ul>
    {% for article in object_list %}
        <li>{{ article.pub_date|date:"F j, Y" }}: {{ article.title }}</li>
    {% endfor %}
</ul>

<p>
    {% if previous_week %}
        Previous Week: {{ previous_week|date:"W" }} of year {{ previous_week|date:"Y" }}
    {% endif %}
    {% if previous_week and next_week %}--{% endif %}
    {% if next_week %}
        Next week: {{ next_week|date:"W" }} of year {{ next_week|date:"Y" }}
    {% endif %}
</p>
```

在此示例中，你输出的是周数。请记住，用 [`date`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatefilter-date) 模板过滤器配合 `'W'` 格式字符计算出的周数，并不总是与用 [`strftime()`](https://docs.python.org/3/library/time.html#time.strftime) 和 [`strptime()`](https://docs.python.org/3/library/time.html#time.strptime) 配合 `'%W'` 格式字符串计算出的周数相同。例如在 2015 年，[`date`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatefilter-date) 输出的周数比 [`strftime()`](https://docs.python.org/3/library/time.html#time.strftime) 输出的周数大 1。在 [`date`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatefilter-date) 中没有与 `'%U'` [`strftime()`](https://docs.python.org/3/library/time.html#time.strftime) 格式字符串等价的形式。因此，你应该避免使用 [`date`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatefilter-date) 为 `WeekArchiveView` 生成 URL。

## `DayArchiveView`

**class DayArchiveView[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L628)**

一个显示给定日期内所有对象的日归档页面。未来的日期会引发 404 错误，无论未来日期是否有对象存在，除非你把 `allow_future` 设为 `True`。

**祖先类（MRO）**

- [`django.views.generic.list.MultipleObjectTemplateResponseMixin`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectTemplateResponseMixin)
- [`django.views.generic.base.TemplateResponseMixin`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin)
- [`django.views.generic.dates.BaseDayArchiveView`](#django.views.generic.dates.BaseDayArchiveView)
- [`django.views.generic.dates.YearMixin`](../mixins-date-based/index.md#django.views.generic.dates.YearMixin)
- [`django.views.generic.dates.MonthMixin`](../mixins-date-based/index.md#django.views.generic.dates.MonthMixin)
- [`django.views.generic.dates.DayMixin`](../mixins-date-based/index.md#django.views.generic.dates.DayMixin)
- [`django.views.generic.dates.BaseDateListView`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView)
- [`django.views.generic.list.MultipleObjectMixin`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin)
- [`django.views.generic.dates.DateMixin`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin)
- [`django.views.generic.base.View`](../base/index.md#django.views.generic.base.View)

**上下文**

除了 [`MultipleObjectMixin`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin)（经由 [`BaseDateListView`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView)）提供的上下文之外，模板的上下文还将包含：

- `day`：一个表示给定日期的 [`date`](https://docs.python.org/3/library/datetime.html#datetime.date) 对象。
- `next_day`：一个表示下一天的 [`date`](https://docs.python.org/3/library/datetime.html#datetime.date) 对象，依据 [`allow_empty`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView.allow_empty) 和 [`allow_future`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.allow_future)。
- `previous_day`：一个表示上一天的 [`date`](https://docs.python.org/3/library/datetime.html#datetime.date) 对象，依据 [`allow_empty`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView.allow_empty) 和 [`allow_future`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.allow_future)。
- `next_month`：一个表示下个月第一天的 [`date`](https://docs.python.org/3/library/datetime.html#datetime.date) 对象，依据 [`allow_empty`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView.allow_empty) 和 [`allow_future`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.allow_future)。
- `previous_month`：一个表示上个月第一天的 [`date`](https://docs.python.org/3/library/datetime.html#datetime.date) 对象，依据 [`allow_empty`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView.allow_empty) 和 [`allow_future`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.allow_future)。

**说明**

- 使用默认的 `template_name_suffix`（值为 `_archive_day`）。

**示例 myapp/views.py**：

```python
from django.views.generic.dates import DayArchiveView

from myapp.models import Article

class ArticleDayArchiveView(DayArchiveView):
    queryset = Article.objects.all()
    date_field = "pub_date"
    allow_future = True
```

**示例 myapp/urls.py**：

```python
from django.urls import path

from myapp.views import ArticleDayArchiveView

urlpatterns = [
    # Example: /2012/nov/10/
    path(
        "<int:year>/<str:month>/<int:day>/",
        ArticleDayArchiveView.as_view(),
        name="archive_day",
    ),
]
```

**示例 myapp/article_archive_day.html**：

```html+django
<h1>{{ day }}</h1>

<ul>
    {% for article in object_list %}
        <li>{{ article.pub_date|date:"F j, Y" }}: {{ article.title }}</li>
    {% endfor %}
</ul>

<p>
    {% if previous_day %}
        Previous Day: {{ previous_day }}
    {% endif %}
    {% if previous_day and next_day %}--{% endif %}
    {% if next_day %}
        Next Day: {{ next_day }}
    {% endif %}
</p>
```

## `TodayArchiveView`

**class TodayArchiveView[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L646)**

一个显示*今天*所有对象的日归档页面。它与 [`django.views.generic.dates.DayArchiveView`](#django.views.generic.dates.DayArchiveView) 完全相同，只是使用今天的日期而不是 `year`/`month`/`day` 参数。

**祖先类（MRO）**

- [`django.views.generic.list.MultipleObjectTemplateResponseMixin`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectTemplateResponseMixin)
- [`django.views.generic.base.TemplateResponseMixin`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin)
- [`django.views.generic.dates.BaseTodayArchiveView`](#django.views.generic.dates.BaseTodayArchiveView)
- [`django.views.generic.dates.BaseDayArchiveView`](#django.views.generic.dates.BaseDayArchiveView)
- [`django.views.generic.dates.YearMixin`](../mixins-date-based/index.md#django.views.generic.dates.YearMixin)
- [`django.views.generic.dates.MonthMixin`](../mixins-date-based/index.md#django.views.generic.dates.MonthMixin)
- [`django.views.generic.dates.DayMixin`](../mixins-date-based/index.md#django.views.generic.dates.DayMixin)
- [`django.views.generic.dates.BaseDateListView`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView)
- [`django.views.generic.list.MultipleObjectMixin`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin)
- [`django.views.generic.dates.DateMixin`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin)
- [`django.views.generic.base.View`](../base/index.md#django.views.generic.base.View)

**说明**

- 使用默认的 `template_name_suffix`（值为 `_archive_today`）。

**示例 myapp/views.py**：

```python
from django.views.generic.dates import TodayArchiveView

from myapp.models import Article

class ArticleTodayArchiveView(TodayArchiveView):
    queryset = Article.objects.all()
    date_field = "pub_date"
    allow_future = True
```

**示例 myapp/urls.py**：

```python
from django.urls import path

from myapp.views import ArticleTodayArchiveView

urlpatterns = [
    path("today/", ArticleTodayArchiveView.as_view(), name="archive_today"),
]
```

> **`TodayArchiveView` 的示例模板在哪里？**
>
> 该视图默认使用与 [`DayArchiveView`](../flattened-index/index.md#DayArchiveView) 相同的模板，也就是上一个示例中的模板。如果你需要不同的模板，请把 `template_name` 属性设为新模板的名称。

## `DateDetailView`

**class DateDetailView[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L698)**

表示单个对象的页面。如果对象的日期值是未来的日期，默认情况下视图会引发 404 错误，除非你把 `allow_future` 设为 `True`。

**祖先类（MRO）**

- [`django.views.generic.detail.SingleObjectTemplateResponseMixin`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectTemplateResponseMixin)
- [`django.views.generic.base.TemplateResponseMixin`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin)
- [`django.views.generic.dates.BaseDateDetailView`](#django.views.generic.dates.BaseDateDetailView)
- [`django.views.generic.dates.YearMixin`](../mixins-date-based/index.md#django.views.generic.dates.YearMixin)
- [`django.views.generic.dates.MonthMixin`](../mixins-date-based/index.md#django.views.generic.dates.MonthMixin)
- [`django.views.generic.dates.DayMixin`](../mixins-date-based/index.md#django.views.generic.dates.DayMixin)
- [`django.views.generic.dates.DateMixin`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin)
- [`django.views.generic.detail.BaseDetailView`](../generic-display/index.md#django.views.generic.detail.BaseDetailView)
- [`django.views.generic.detail.SingleObjectMixin`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin)
- [`django.views.generic.base.View`](../base/index.md#django.views.generic.base.View)

**上下文**

- 包含与 `DateDetailView` 中指定的 `model` 关联的单个对象。

**说明**

- 使用默认的 `template_name_suffix`（值为 `_detail`）。

**示例 myapp/urls.py**：

```python
from django.urls import path
from django.views.generic.dates import DateDetailView

urlpatterns = [
    path(
        "<int:year>/<str:month>/<int:day>/<int:pk>/",
        DateDetailView.as_view(model=Article, date_field="pub_date"),
        name="archive_date_detail",
    ),
]
```

**示例 myapp/article_detail.html**：

```html+django
<h1>{{ object.title }}</h1>
```

> **说明**
>
> 上面列出的所有通用视图都有对应的 `Base` 视图，唯一的区别在于它们不包含 [`MultipleObjectTemplateResponseMixin`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectTemplateResponseMixin)（用于归档视图）或 [`SingleObjectTemplateResponseMixin`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectTemplateResponseMixin)（用于 [`DateDetailView`](../flattened-index/index.md#DateDetailView)）：
>
> **class BaseArchiveIndexView[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L393)**
>
> **class BaseYearArchiveView[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L419)**
>
> **class BaseMonthArchiveView[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L475)**
>
> **class BaseWeekArchiveView[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L521)**
>
> **class BaseDayArchiveView[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L583)**
>
> **class BaseTodayArchiveView[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L634)**
>
> **class BaseDateDetailView[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L652)**
