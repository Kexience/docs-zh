---
source_url: https://docs.djangoproject.com/en/6.1/topics/i18n/timezones/
source_hash: sha256:fdac0824696f7b36da6687bf7bc9095c8d6d6d7638f29807e18fcf6944498b2a
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 时区

## 概览

启用时区支持后，Django 会把日期时间信息以 UTC 存储在数据库中，在内部使用时区感知（aware）的日期时间对象，并在表单中把它们转换为最终用户的时区。模板将使用[默认时区](#default-current-time-zone)，但可以通过[过滤器和标签](#time-zones-in-templates)把它更新为最终用户的时区。

如果你的用户生活在多个时区，而你希望按照每个用户的挂钟时间来显示日期时间信息，这很方便。

即使你的网站只在一个时区可用，把数据以 UTC 存储在数据库中仍然是个好做法。主要原因是夏令时（DST）。许多国家实行夏令时制度，在春季把时钟拨快、在秋季拨慢。如果你按本地时间工作，那么在一年两次转换发生时，你很可能会遇到错误。这对你的博客可能无关紧要，但如果你每年都在一年两次时把客户的账单多算或少算一小时，那就是个问题。解决这个问题的办法是在代码中使用 UTC，只在和最终用户交互时使用本地时间。

时区支持默认启用。要禁用它，请在配置文件中设置 [`USE_TZ = False`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-USE_TZ)。

时区支持使用 [`zoneinfo`](https://docs.python.org/3/library/zoneinfo.html#module-zoneinfo)，从 Python 3.9 起它是 Python 标准库的一部分。

如果你正纠结于某个具体问题，请先从[时区常见问题](#time-zones-faq)看起。

## 概念

### 朴素和感知的日期时间对象

Python 的 [`datetime.datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime) 对象有一个 `tzinfo` 属性，可用于存储时区信息，表示为 [`datetime.tzinfo`](https://docs.python.org/3/library/datetime.html#datetime.tzinfo) 子类的实例。当该属性被设置并描述了一个偏移量时，日期时间对象是**感知的**（aware）。否则它是**朴素的**（naive）。

你可以使用 [`is_aware()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.timezone.is_aware) 和 [`is_naive()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.timezone.is_naive) 来判断日期时间是感知的还是朴素的。

当时区支持被禁用时，Django 在本地时间中使用朴素的日期时间对象。这对许多用例来说已经足够。在这种模式下，要获取当前时间，你会写：

```python
import datetime

now = datetime.datetime.now()
```

当时区支持被启用（[`USE_TZ=True`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-USE_TZ)）时，Django 使用感知时区的日期时间对象。如果你的代码创建日期时间对象，它们也应当是感知的。在这种模式下，上面的示例变为：

```python
from django.utils import timezone

now = timezone.now()
```

> **警告**
>
> 处理感知的日期时间对象并不总是直观。例如，标准 datetime 构造函数的 `tzinfo` 参数对于有夏令时的时区并不总是可靠地工作。使用 UTC 通常是安全的；如果你使用其他时区，应当仔细阅读 [`zoneinfo`](https://docs.python.org/3/library/zoneinfo.html#module-zoneinfo) 文档。

> **注意**
>
> Python 的 [`datetime.time`](https://docs.python.org/3/library/datetime.html#datetime.time) 对象也有 `tzinfo` 属性，而 PostgreSQL 有与之匹配的 `time with time zone` 类型。不过，正如 PostgreSQL 文档所说，这种类型“表现出一些使其可用性存疑的特性”。
>
> Django 只支持朴素的时间对象，如果你试图保存感知的时间对象，它会抛出异常，因为对于一个没有关联日期的时间来说，时区是没有意义的。

### 朴素日期时间对象的解释

当 [`USE_TZ`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-USE_TZ) 为 `True` 时，为了保持向后兼容性，Django 仍然接受朴素的日期时间对象。当数据库层收到一个时，它会尝试按[默认时区](#default-current-time-zone)解释它，从而使其变为感知的，并发出警告。

不幸的是，在夏令时转换期间，有些日期时间并不存在或是模糊的。这就是为什么在启用时区支持时，你应当始终创建感知的日期时间对象。（关于使用 `fold` 属性来指定夏令时转换期间某个日期时间应适用的偏移量的示例，请参见 [`zoneinfo 文档中的 Using ZoneInfo 一节`](https://docs.python.org/3/library/zoneinfo.html#module-zoneinfo)。）

在实践中，这很少成为问题。Django 在模型和表单中给你感知的日期时间对象，而且通常新的日期时间对象是通过 [`timedelta`](https://docs.python.org/3/library/datetime.html#datetime.timedelta) 运算从已有对象创建的。在应用代码中经常创建的唯一一个日期时间就是当前时间，而 [`timezone.now()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.timezone.now) 会自动做正确的事。

### 默认时区和当前时区

**默认时区**是由 [`TIME_ZONE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TIME_ZONE) 配置项定义的时区。

**当前时区**是用于渲染的时区。

你应当用 [`activate()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.timezone.activate) 把当前时区设为最终用户的实际时区。否则将使用默认时区。

> **注意**
>
> 正如 [`TIME_ZONE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TIME_ZONE) 文档中所解释的，Django 会设置环境变量，使它的进程运行在默认时区中。无论 [`USE_TZ`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-USE_TZ) 的值和当前时区如何，这都是如此。
>
> 当 [`USE_TZ`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-USE_TZ) 为 `True` 时，这对于保持与仍然依赖本地时间的应用之间的向后兼容性很有用。不过，[如上所述](#naive-datetime-objects)，这并不完全可靠，你在自己的代码中应当始终使用以 UTC 表示的感知日期时间。例如，使用 [`fromtimestamp()`](https://docs.python.org/3/library/datetime.html#datetime.datetime.fromtimestamp) 并把 `tz` 参数设置为 [`datetime.UTC`](https://docs.python.org/3/library/datetime.html#datetime.UTC)。

### 选择当前时区

当前时区相当于翻译中的当前 [locale](../index.md#term-locale-name)。不过，并没有类似 `Accept-Language` HTTP 请求头的东西可让 Django 用来自动确定用户的时区。取而代之，Django 提供了[时区选择函数](https://docs.djangoproject.com/en/6.1/ref/utils/#time-zone-selection-functions)。用它们来构建适合你的时区选择逻辑。

大多数关心时区的网站会询问用户住在哪个时区，并把这一信息存储在用户资料中。对于匿名用户，它们使用其主要受众所在的时区或 UTC。[`zoneinfo.available_timezones()`](https://docs.python.org/3/library/zoneinfo.html#zoneinfo.available_timezones) 提供了一组可用时区，你可以用它来构建从可能的位置到时区的映射。

下面是一个把当前时区存储在会话中的示例。（为了简单起见，它完全跳过了错误处理。）

把下面的中间件加入 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE)：

```python
import zoneinfo

from django.utils import timezone

class TimezoneMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        tzname = request.session.get("django_timezone")
        if tzname:
            timezone.activate(zoneinfo.ZoneInfo(tzname))
        else:
            timezone.deactivate()
        return self.get_response(request)
```

创建一个可以设置当前时区的视图：

```python
from django.shortcuts import redirect, render

# Prepare a map of common locations to timezone choices you wish to offer.
common_timezones = {
    "London": "Europe/London",
    "Paris": "Europe/Paris",
    "New York": "America/New_York",
}

def set_timezone(request):
    if request.method == "POST":
        request.session["django_timezone"] = request.POST["timezone"]
        return redirect("/")
    else:
        return render(request, "template.html", {"timezones": common_timezones})
```

在 `template.html` 中包含一个会向该视图 `POST` 的表单：

```html+django
{% load tz %}
{% get_current_timezone as TIME_ZONE %}
<form action="{% url 'set_timezone' %}" method="POST">
    {% csrf_token %}
    <label for="timezone">Time zone:</label>
    <select name="timezone">
        {% for city, tz in timezones.items %}
        <option value="{{ tz }}"{% if tz == TIME_ZONE %} selected{% endif %}>{{ city }}</option>
        {% endfor %}
    </select>
    <input type="submit" value="Set">
</form>
```

## 表单中感知时区的输入

当你启用时区支持时，Django 会按[当前时区](#default-current-time-zone)解释在表单中输入的日期时间，并在 `cleaned_data` 中返回感知的日期时间对象。

由于落在夏令时转换内而不存在或模糊的转换后日期时间，会被报告为无效值。

## 模板中感知时区的输出

当你启用时区支持时，Django 会在模板中渲染感知的日期时间对象时把它们转换为[当前时区](#default-current-time-zone)。这与[格式本地化](../formatting/index.md)的表现非常相似。

> **警告**
>
> Django 不会转换朴素的日期时间对象，因为它们可能是模糊的，而且在启用时区支持时你的代码永远不应当产生朴素的日期时间。不过，你可以用下面描述的模板过滤器强制转换。

转换为本地时间并不总是合适——你可能是在为计算机而不是为人生成输出。由 `tz` 模板标签库提供的以下过滤器和标签允许你控制时区转换。

### 模板标签

#### `localtime`

在所属的块内启用或禁用把感知的日期时间对象转换为当前时区。

就模板引擎而言，这个标签与 [`USE_TZ`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-USE_TZ) 配置项的效果完全相同。它允许对转换进行更细粒度的控制。

要为一个模板块启用或禁用转换，请使用：

```html+django
{% load tz %}

{% localtime on %}
    {{ value }}
{% endlocaltime %}

{% localtime off %}
    {{ value }}
{% endlocaltime %}
```

> **注意**
>
> 在 `{% localtime %}` 块内部不会遵循 [`USE_TZ`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-USE_TZ) 的值。

#### `timezone`

在所属的块内设置或取消设置当前时区。当当前时区被取消设置时，将应用默认时区。

```html+django
{% load tz %}

{% timezone "Europe/Paris" %}
    Paris time: {{ value }}
{% endtimezone %}

{% timezone None %}
    Server time: {{ value }}
{% endtimezone %}
```

#### `get_current_timezone`

你可以使用 `get_current_timezone` 标签获取当前时区的名称：

```html+django
{% get_current_timezone as TIME_ZONE %}
```

或者，你可以启用 [`tz()`](https://docs.djangoproject.com/en/6.1/ref/templates/api/#django.template.context_processors.tz) 上下文处理器并使用 `TIME_ZONE` 上下文变量。

### 模板过滤器

这些过滤器同时接受感知和朴素的日期时间。为了转换，它们假定朴素的日期时间位于默认时区。它们总是返回感知的日期时间。

#### `localtime`

强制把单个值转换为当前时区。

例如：

```html+django
{% load tz %}

{{ value|localtime }}
```

#### `utc`

强制把单个值转换为 UTC。

例如：

```html+django
{% load tz %}

{{ value|utc }}
```

#### `timezone`

强制把单个值转换为任意时区。

参数必须是 [`tzinfo`](https://docs.python.org/3/library/datetime.html#datetime.tzinfo) 子类的实例或时区名称。

例如：

```html+django
{% load tz %}

{{ value|timezone:"Europe/Paris" }}
```

## 迁移指南

下面说明如何迁移一个在 Django 支持时区之前就启动的项目。

### 数据库

#### PostgreSQL

PostgreSQL 后端把日期时间存储为 `timestamp with time zone`。在实践中，这意味着它在存储时把日期时间从连接的时区转换为 UTC，在读取时从 UTC 转换为连接的时区。

因此，如果你使用 PostgreSQL，你可以自由地在 `USE_TZ = False` 和 `USE_TZ = True` 之间切换。数据库连接的时区将分别被设置为 [`DATABASE-TIME-ZONE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASE-TIME-ZONE) 或 `UTC`，这样 Django 在所有情况下都能获得正确的日期时间。你不需要执行任何数据转换。

> **时区配置**
>
> 在 [`DATABASES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASES) 配置中为连接配置的[时区](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASE-TIME-ZONE)与通用的 [`TIME_ZONE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TIME_ZONE) 配置项是不同的。

#### 其他数据库

其他后端存储不带时区信息的日期时间。如果你从 `USE_TZ = False` 切换到 `USE_TZ = True`，你必须把数据从本地时间转换为 UTC——如果你的本地时间有夏令时，这个转换并不是确定性的。

### 代码

第一步是在配置文件中添加 [`USE_TZ = True`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-USE_TZ)。到这一步，大部分事情应当都能正常工作。如果你的代码创建朴素的日期时间对象，Django 会在必要时使它们变为感知的。

不过，这些转换在夏令时转换前后可能会失败，这意味着你还没有获得时区支持的全部好处。此外，你很可能遇到一些问题，因为无法把朴素的日期时间与感知的日期时间进行比较。由于 Django 现在给你感知的日期时间，凡是把来自模型或表单的日期时间与你在代码中创建的朴素日期时间相比较的地方，都会得到异常。

所以第二步是重构你的代码中实例化日期时间对象的地方，使它们变为感知的。这可以逐步进行。[`django.utils.timezone`](https://docs.djangoproject.com/en/6.1/ref/utils/#module-django.utils.timezone) 为兼容代码定义了一些便捷的辅助函数：[`now()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.timezone.now)、[`is_aware()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.timezone.is_aware)、[`is_naive()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.timezone.is_naive)、[`make_aware()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.timezone.make_aware) 以及 [`make_naive()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.timezone.make_naive)。

最后，为了帮助你定位需要升级的代码，Django 在你试图把朴素的日期时间保存到数据库时会发出警告：

```pytb
RuntimeWarning: DateTimeField ModelName.field_name received a naive
datetime (2012-01-01 00:00:00) while time zone support is active.
```

在开发期间，你可以通过在配置文件中添加以下内容，把这类警告变成异常并获得回溯信息：

```python
import warnings

warnings.filterwarnings(
    "error",
    r"DateTimeField .* received a naive datetime",
    RuntimeWarning,
    r"django\.db\.models\.fields",
)
```

### 夹具

序列化感知的日期时间时，会包含 UTC 偏移量，像这样：

```python
"2011-09-01T13:20:30+03:00"
```

而对于朴素的日期时间，则不会包含：

```python
"2011-09-01T13:20:30"
```

对于带有 [`DateTimeField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.DateTimeField) 的模型，这一差异使得无法编写既能在启用时区支持下工作、又能在未启用时工作的夹具。

用 `USE_TZ = False` 或 Django 1.4 之前版本生成的夹具使用“朴素”格式。如果你的项目包含这类夹具，在启用时区支持后，加载它们时会看到 [`RuntimeWarning`](https://docs.python.org/3/builtins/exceptions.html#RuntimeWarning)。要消除这些警告，你必须把夹具转换为“感知”格式。

你可以用 [`loaddata`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-loaddata) 再 [`dumpdata`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-dumpdata) 重新生成夹具。或者，如果它们足够小，你也可以手动编辑，为每个序列化的日期时间添加与你的 [`TIME_ZONE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TIME_ZONE) 相匹配的 UTC 偏移量。

## 常见问题

### 配置

1. **我不需要多个时区。我应该启用时区支持吗？**

   应该。启用时区支持后，Django 会使用更准确的本地时间模型。这能让你免受夏令时（DST）转换前后那些细微且难以复现的 bug 之害。

   启用时区支持后，你会遇到一些错误，因为你在 Django 期望感知日期时间的地方使用了朴素日期时间。这类错误在运行测试时就会暴露出来。你很快就能学会如何避免无效操作。

   另一方面，由于缺少时区支持而导致的 bug 要预防、诊断和修复起来困难得多。任何涉及计划任务或日期时间运算的东西，都可能存在细微的 bug，它们每年只会让你疼一两次。

   基于这些原因，新项目中默认启用时区支持，你应当保留它，除非有非常充分的理由不这么做。
2. **我已经启用了时区支持。我就安全了吗？**

   也许吧。你更好地防止了与夏令时相关的 bug，但如果你不小心把朴素日期时间变成感知日期时间，或者反过来，你仍然可能自伤。

   如果你的应用连接其他系统——例如，如果它查询某个 Web 服务——请确保日期时间被正确指定。要安全地传输日期时间，它们的表示应当包含 UTC 偏移量，或者它们的值应当采用 UTC（或者两者兼备！）。

   最后，我们的历法系统包含一些有趣的边界情况。例如，你并不总能直接从某个给定日期中减去一年：

   ```pycon
   >>> import datetime
   >>> def one_year_before(value):  # Wrong example.
   ...     return value.replace(year=value.year - 1)
   ...
   >>> one_year_before(datetime.datetime(2012, 3, 1, 10, 0))
   datetime.datetime(2011, 3, 1, 10, 0)
   >>> one_year_before(datetime.datetime(2012, 2, 29, 10, 0))
   Traceback (most recent call last):
   ...
   ValueError: day is out of range for month
   ```

   要正确地实现这样一个函数，你必须决定 2012-02-29 减一年是 2011-02-28 还是 2011-03-01，这取决于你的业务需求。
3. **我如何与一个以本地时间存储日期时间的数据库交互？**

   在 [`DATABASES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASES) 配置中，把该数据库的 [`TIME_ZONE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASE-TIME-ZONE) 选项设置为合适的时区。

   当 [`USE_TZ`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-USE_TZ) 为 `True` 时，这对于连接一个不支持时区且不由 Django 管理的数据库很有用。

### 故障排查

1. **我的应用崩溃并报** `TypeError: can't compare offset-naive` `and offset-aware datetimes` **——这是怎么回事？**

   让我们通过比较一个朴素日期时间和一个感知日期时间来复现这个错误：

   ```pycon
   >>> from django.utils import timezone
   >>> aware = timezone.now()
   >>> naive = timezone.make_naive(aware)
   >>> naive == aware
   Traceback (most recent call last):
   ...
   TypeError: can't compare offset-naive and offset-aware datetimes
   ```

   如果你遇到这个错误，很可能是你的代码在比较这两样东西：

   - 一个由 Django 提供的日期时间——例如从表单或模型字段读取的值。由于你启用了时区支持，它是感知的。
   - 一个由你的代码生成的日期时间，它是朴素的（否则你就不会读到这里了）。

   一般来说，正确的解决办法是修改你的代码，改用感知日期时间。

   如果你正在编写一个预期能够独立于 [`USE_TZ`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-USE_TZ) 的值而工作的可插拔应用，你可能会发现 [`django.utils.timezone.now()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.timezone.now) 很有用。当 `USE_TZ = False` 时该函数以朴素日期时间返回当前日期和时间，当 `USE_TZ = True` 时则以感知日期时间返回。你可以按需加减 [`datetime.timedelta`](https://docs.python.org/3/library/datetime.html#datetime.timedelta)。
2. **我看到大量** `RuntimeWarning: DateTimeField received a naive datetime` `(YYYY-MM-DD HH:MM:SS)` `while time zone support is active` **——这有问题吗？**

   启用时区支持后，数据库层期望从你的代码中只收到感知日期时间。当它收到朴素日期时间时就会出现这个警告。这表明你还没有完成代码向时区支持的移植。关于这一过程的提示，请参阅[迁移指南](#time-zones-migration-guide)。

   与此同时，为了向后兼容，该日期时间被视为处于默认时区，这通常也是你所期望的。
3. `now.date()` **是昨天！（或明天）**

   如果你一直使用朴素日期时间，你可能认为可以通过调用日期时间的 [`date()`](https://docs.python.org/3/library/datetime.html#datetime.datetime.date) 方法把日期时间转换为日期。你还认为 [`date`](https://docs.python.org/3/library/datetime.html#datetime.date) 很像 [`datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime)，只是精度较低。

   在感知时区的环境中，这些说法都不成立：

   ```pycon
   >>> import datetime
   >>> import zoneinfo
   >>> paris_tz = zoneinfo.ZoneInfo("Europe/Paris")
   >>> new_york_tz = zoneinfo.ZoneInfo("America/New_York")
   >>> paris = datetime.datetime(2012, 3, 3, 1, 30, tzinfo=paris_tz)
   # This is the correct way to convert between time zones.
   >>> new_york = paris.astimezone(new_york_tz)
   >>> paris == new_york, paris.date() == new_york.date()
   (True, False)
   >>> paris - new_york, paris.date() - new_york.date()
   (datetime.timedelta(0), datetime.timedelta(1))
   >>> paris
   datetime.datetime(2012, 3, 3, 1, 30, tzinfo=zoneinfo.ZoneInfo(key='Europe/Paris'))
   >>> new_york
   datetime.datetime(2012, 3, 2, 19, 30, tzinfo=zoneinfo.ZoneInfo(key='America/New_York'))
   ```

   正如这个示例所示，同一个日期时间会有不同的日期，取决于它是在哪个时区中表示的。但真正的问题更为根本。

   日期时间表示的是**时间上的一个点**。它是绝对的：不依赖于任何东西。相反，日期是一个**历法概念**。它是一段时间，其边界取决于在哪个时区中考虑该日期。如你所见，这两个概念从根本上不同，把日期时间转换为日期并不是确定性操作。

   这在实践中意味着什么？

   一般来说，你应当避免把 [`datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime) 转换为 [`date`](https://docs.python.org/3/library/datetime.html#datetime.date)。例如，你可以使用 [`date`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatefilter-date) 模板过滤器只显示日期时间的日期部分。该过滤器会先把日期时间转换为当前时区再格式化，从而确保结果正确显示。

   如果你确实需要自己做这个转换，你必须先确保日期时间被转换为合适的时区。通常这会是当前时区：

   ```pycon
   >>> from django.utils import timezone
   >>> timezone.activate(zoneinfo.ZoneInfo("Asia/Singapore"))
   # For this example, we set the time zone to Singapore, but here's how
   # you would obtain the current time zone in the general case.
   >>> current_tz = timezone.get_current_timezone()
   >>> local = paris.astimezone(current_tz)
   >>> local
   datetime.datetime(2012, 3, 3, 8, 30, tzinfo=zoneinfo.ZoneInfo(key='Asia/Singapore'))
   >>> local.date()
   datetime.date(2012, 3, 3)
   ```
4. **我遇到错误** “`Are time zone definitions for your database installed?`”

   如果你使用 MySQL，请参阅 MySQL 说明中的[时区定义](https://docs.djangoproject.com/en/6.1/ref/databases/#mysql-time-zone-definitions)一节，了解如何加载时区定义。

### 用法

1. **我有一个字符串** `"2012-02-21 10:28:45"` **，并且我知道它处于** `"Europe/Helsinki"` **时区。我如何把它变成感知日期时间？**

   这里你需要创建所需的 `ZoneInfo` 实例并把它附加到朴素日期时间上：

   ```pycon
   >>> import zoneinfo
   >>> from django.utils.dateparse import parse_datetime
   >>> naive = parse_datetime("2012-02-21 10:28:45")
   >>> naive.replace(tzinfo=zoneinfo.ZoneInfo("Europe/Helsinki"))
   datetime.datetime(2012, 2, 21, 10, 28, 45, tzinfo=zoneinfo.ZoneInfo(key='Europe/Helsinki'))
   ```
2. **我怎样才能获取当前时区的本地时间？**

   那么，第一个问题是，你真的需要吗？

   你只应在与人类交互时使用本地时间，而模板层提供了[过滤器和标签](#time-zones-in-templates)来把日期时间转换为你所选的时区。

   此外，Python 知道如何比较感知日期时间，必要时会考虑 UTC 偏移量。把所有模型和视图代码都用 UTC 来写要容易得多（也可能更快）。所以，在大多数情况下，[`django.utils.timezone.now()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.timezone.now) 返回的 UTC 日期时间就足够了。

   不过，为了完整起见，如果你确实想要当前时区的本地时间，下面是你获取它的方法：

   ```pycon
   >>> from django.utils import timezone
   >>> timezone.localtime(timezone.now())
   datetime.datetime(2012, 3, 3, 20, 10, 53, 873365, tzinfo=zoneinfo.ZoneInfo(key='Europe/Paris'))
   ```

   在这个示例中，当前时区是 `"Europe/Paris"`。
3. **我怎样才能看到所有可用的时区？**

   [`zoneinfo.available_timezones()`](https://docs.python.org/3/library/zoneinfo.html#zoneinfo.available_timezones) 提供了你的系统可用的所有有效 IANA 时区键的集合。关于使用时的注意事项请参见其文档。
