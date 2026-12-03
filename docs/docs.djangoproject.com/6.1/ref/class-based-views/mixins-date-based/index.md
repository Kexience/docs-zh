---
source_url: https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-date-based/
source_hash: sha256:03c2c08f07d69664c66616864d27144f64bb6f42e8b75c481a56f6512a74f659
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 基于日期的 mixin

> **说明**
>
> 这些 mixin 中所有的日期格式化属性都使用 [`strftime()`](https://docs.python.org/3/library/time.html#time.strftime) 格式字符。不要尝试使用 [`now`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-now) 模板标签的格式字符，因为它们不兼容。

## `YearMixin`

**class YearMixin[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L21)**

一个可用于获取并提供日期中年份组成部分解析信息的 mixin。

**方法与属性**

**year_format**

解析年份时要使用的 [`strftime()`](https://docs.python.org/3/library/time.html#time.strftime) 格式。默认是 `'%Y'`。

**year**

**可选** 年份的值，以字符串表示。默认设为 `None`，表示年份将通过其他方式确定。

**get_year_format()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L27)**

返回解析年份时要使用的 [`strftime()`](https://docs.python.org/3/library/time.html#time.strftime) 格式。默认返回 [`year_format`](#django.views.generic.dates.YearMixin.year_format)。

**get_year()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L34)**

返回该视图要为其显示数据的年份，以字符串表示。按顺序尝试以下来源：

- [`YearMixin.year`](#django.views.generic.dates.YearMixin.year) 属性的值。
- URL 模式中捕获的 `year` 参数的值。
- `year` `GET` 查询参数的值。

如果找不到有效的年份指定，则引发 404。

**get_next_year(*date*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L47)**

返回一个日期对象，包含所提供日期之后那一年的第一天。根据 [`allow_empty`](#django.views.generic.dates.BaseDateListView.allow_empty) 和 [`allow_future`](#django.views.generic.dates.DateMixin.allow_future) 的值，该函数也可能返回 `None` 或引发 [`Http404`](../../../topics/http/views/index.md#django.http.Http404) 异常。

**get_previous_year(*date*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L51)**

返回一个日期对象，包含所提供日期之前那一年的第一天。根据 [`allow_empty`](#django.views.generic.dates.BaseDateListView.allow_empty) 和 [`allow_future`](#django.views.generic.dates.DateMixin.allow_future) 的值，该函数也可能返回 `None` 或引发 [`Http404`](../../../topics/http/views/index.md#django.http.Http404) 异常。

## `MonthMixin`

**class MonthMixin[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L71)**

一个可用于获取并提供日期中月份组成部分解析信息的 mixin。

**方法与属性**

**month_format**

解析月份时要使用的 [`strftime()`](https://docs.python.org/3/library/time.html#time.strftime) 格式。默认是 `'%b'`。

**month**

**可选** 月份的值，以字符串表示。默认设为 `None`，表示月份将通过其他方式确定。

**get_month_format()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L77)**

返回解析月份时要使用的 [`strftime()`](https://docs.python.org/3/library/time.html#time.strftime) 格式。默认返回 [`month_format`](#django.views.generic.dates.MonthMixin.month_format)。

**get_month()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L84)**

返回该视图要为其显示数据的月份，以字符串表示。按顺序尝试以下来源：

- [`MonthMixin.month`](#django.views.generic.dates.MonthMixin.month) 属性的值。
- URL 模式中捕获的 `month` 参数的值。
- `month` `GET` 查询参数的值。

如果找不到有效的月份指定，则引发 404。

**get_next_month(*date*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L97)**

返回一个日期对象，包含所提供日期之后那个月的第一天。根据 [`allow_empty`](#django.views.generic.dates.BaseDateListView.allow_empty) 和 [`allow_future`](#django.views.generic.dates.DateMixin.allow_future) 的值，该函数也可能返回 `None` 或引发 [`Http404`](../../../topics/http/views/index.md#django.http.Http404) 异常。

**get_previous_month(*date*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L101)**

返回一个日期对象，包含所提供日期之前那个月的第一天。根据 [`allow_empty`](#django.views.generic.dates.BaseDateListView.allow_empty) 和 [`allow_future`](#django.views.generic.dates.DateMixin.allow_future) 的值，该函数也可能返回 `None` 或引发 [`Http404`](../../../topics/http/views/index.md#django.http.Http404) 异常。

## `DayMixin`

**class DayMixin[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L124)**

一个可用于获取并提供日期中日期（天）组成部分解析信息的 mixin。

**方法与属性**

**day_format**

解析日期（天）时要使用的 [`strftime()`](https://docs.python.org/3/library/time.html#time.strftime) 格式。默认是 `'%d'`。

**day**

**可选** 日期（天）的值，以字符串表示。默认设为 `None`，表示日期将通过其他方式确定。

**get_day_format()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L130)**

返回解析日期（天）时要使用的 [`strftime()`](https://docs.python.org/3/library/time.html#time.strftime) 格式。默认返回 [`day_format`](#django.views.generic.dates.DayMixin.day_format)。

**get_day()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L137)**

返回该视图要为其显示数据的日期（天），以字符串表示。按顺序尝试以下来源：

- [`DayMixin.day`](#django.views.generic.dates.DayMixin.day) 属性的值。
- URL 模式中捕获的 `day` 参数的值。
- `day` `GET` 查询参数的值。

如果找不到有效的日期指定，则引发 404。

**get_next_day(*date*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L150)**

返回一个日期对象，包含所提供日期之后的下一个有效日期。根据 [`allow_empty`](#django.views.generic.dates.BaseDateListView.allow_empty) 和 [`allow_future`](#django.views.generic.dates.DateMixin.allow_future) 的值，该函数也可能返回 `None` 或引发 [`Http404`](../../../topics/http/views/index.md#django.http.Http404) 异常。

**get_previous_day(*date*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L154)**

返回一个日期对象，包含上一个有效日期。根据 [`allow_empty`](#django.views.generic.dates.BaseDateListView.allow_empty) 和 [`allow_future`](#django.views.generic.dates.DateMixin.allow_future) 的值，该函数也可能返回 `None` 或引发 [`Http404`](../../../topics/http/views/index.md#django.http.Http404) 异常。

## `WeekMixin`

**class WeekMixin[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L171)**

一个可用于获取并提供日期中周组成部分解析信息的 mixin。

**方法与属性**

**week_format**

解析周时要使用的 [`strftime()`](https://docs.python.org/3/library/time.html#time.strftime) 格式。默认是 `'%U'`，表示一周从星期日开始。如果你的一周从星期一开始，请把它设为 `'%W'` 或 `'%V'`（ISO 8601 周）。

**week**

**可选** 周的值，以字符串表示。默认设为 `None`，表示周将通过其他方式确定。

**get_week_format()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L177)**

返回解析周时要使用的 [`strftime()`](https://docs.python.org/3/library/time.html#time.strftime) 格式。默认返回 [`week_format`](#django.views.generic.dates.WeekMixin.week_format)。

**get_week()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L184)**

返回该视图要为其显示数据的周，以字符串表示。按顺序尝试以下来源：

- [`WeekMixin.week`](#django.views.generic.dates.WeekMixin.week) 属性的值。
- URL 模式中捕获的 `week` 参数的值
- `week` `GET` 查询参数的值。

如果找不到有效的周指定，则引发 404。

**get_next_week(*date*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L197)**

返回一个日期对象，包含所提供日期之后那一周的第一天。根据 [`allow_empty`](#django.views.generic.dates.BaseDateListView.allow_empty) 和 [`allow_future`](#django.views.generic.dates.DateMixin.allow_future) 的值，该函数也可能返回 `None` 或引发 [`Http404`](../../../topics/http/views/index.md#django.http.Http404) 异常。

**get_prev_week(*date*)**

返回一个日期对象，包含所提供日期之前那一周的第一天。根据 [`allow_empty`](#django.views.generic.dates.BaseDateListView.allow_empty) 和 [`allow_future`](#django.views.generic.dates.DateMixin.allow_future) 的值，该函数也可能返回 `None` 或引发 [`Http404`](../../../topics/http/views/index.md#django.http.Http404) 异常。

## `DateMixin`

**class DateMixin[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L235)**

一个为所有基于日期的视图提供通用行为的 mixin 类。

**方法与属性**

**date_field**

`QuerySet` 模型中的 `DateField` 或 `DateTimeField` 的名称，基于日期的归档视图应使用它来确定页面上要显示的对象列表。

当启用[时区支持](../../../topics/i18n/timezones/index.md)且 `date_field` 是 `DateTimeField` 时，日期被假定为当前时区中的日期。否则，查询集可能会包含最终用户所在时区中前一天或后一天的对象。

> **警告**
>
> 在这种情况下，如果你实现了按用户选择时区，同一个 URL 可能会根据最终用户的时区显示不同的对象集合。要避免这种情况，你应该把 `DateField` 用作 `date_field` 属性。

**allow_future**

一个布尔值，指定是否在此页面上包含“未来”对象，其中“未来”指 `date_field` 中指定的字段大于当前日期/时间的对象。默认是 `False`。

**get_date_field()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L241)**

返回包含该视图要操作的日期数据的字段的名称。默认返回 [`date_field`](#django.views.generic.dates.DateMixin.date_field)。

**get_allow_future()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L249)**

确定是否在此页面上包含“未来”对象，其中“未来”指 `date_field` 中指定的字段大于当前日期/时间的对象。默认返回 [`allow_future`](#django.views.generic.dates.DateMixin.allow_future)。

## `BaseDateListView`

**class BaseDateListView[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L302)**

一个为所有基于日期的视图提供通用行为的基类。通常没有理由实例化 [`BaseDateListView`](#django.views.generic.dates.BaseDateListView)；请改为实例化某个子类。

在此视图（及其子类）执行期间，`self.object_list` 将包含该视图正在操作的对象列表，`self.date_list` 将包含有数据可用的日期列表。

**混入**

- [`DateMixin`](#django.views.generic.dates.DateMixin)
- [`MultipleObjectMixin`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin)

**方法与属性**

**allow_empty**

一个布尔值，指定在没有可用对象时是否显示该页面。如果为 `True` 且没有可用对象，视图将显示空页面，而不是引发 404。

这与 [`django.views.generic.list.MultipleObjectMixin.allow_empty`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.allow_empty) 相同，只是默认值为 `False`。

**date_list_period**

**可选** 一个字符串，定义 `date_list` 的聚合周期。它必须是 `'year'`（默认）、`'month'` 或 `'day'` 之一。

**get_dated_items()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L319)**

返回一个 3 元组，包含（`date_list`、`object_list`、`extra_context`）。

`date_list` 是有数据可用的日期列表。`object_list` 是对象列表。`extra_context` 是一个上下文数据字典，它会被添加到 [`MultipleObjectMixin`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin) 提供的任何上下文数据中。

**get_dated_queryset(***lookup*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L332)**

返回一个查询集，使用 `lookup` 定义的查询参数进行过滤。强制执行对查询集的任何限制，例如 `allow_empty` 和 `allow_future`。

**get_date_list_period()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L361)**

返回 `date_list` 的聚合周期。默认返回 [`date_list_period`](#django.views.generic.dates.BaseDateListView.date_list_period)。

**get_date_list(*queryset*, *date_type=None*, *ordering='ASC'*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/generic/dates.py#L368)**

返回 `queryset` 中有条目的、类型为 `date_type` 的日期列表。例如，`get_date_list(qs, 'year')` 将返回 `qs` 中有条目的年份列表。如果没有提供 `date_type`，则使用 [`get_date_list_period()`](#django.views.generic.dates.BaseDateListView.get_date_list_period) 的结果。`date_type` 和 `ordering` 会被传给 [`QuerySet.dates()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.dates)。
