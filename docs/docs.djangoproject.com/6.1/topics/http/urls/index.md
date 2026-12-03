---
source_url: https://docs.djangoproject.com/en/6.1/topics/http/urls/
source_hash: sha256:c112970b2b0eae2a1bfabdc77d65542e2aa24b9c8bd0096c02334a115d9e36c4
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# URL 分发器

一个整洁、优雅的 URL 方案是高质量 Web 应用的重要细节。Django 让你可以按自己的意愿设计 URL，不受框架限制。

关于 URL 为什么应当整洁且可用，请参见万维网发明者 Tim Berners-Lee 所写的 [酷 URI 不会改变](https://www.w3.org/Provider/Style/URI)，其中有极佳的论证。

## 概览

要为应用设计 URL，你需要创建一个被非正式地称为 **URLconf**（URL 配置）的 Python 模块。该模块是纯 Python 代码，是 URL 路径表达式到 Python 函数（你的视图）之间的映射。

这个映射可以按需短至几行，也可以长到任意规模。它可以引用其他映射。而且，由于它是纯 Python 代码，它可以动态构建。

Django 还提供了一种按当前活动语言翻译 URL 的方式。更多信息请参见[国际化文档](../../i18n/translation/index.md#url-internationalization)。

## Django 如何处理一次请求

当用户向你由 Django 驱动的站点请求某个页面时，系统会按照下面的算法来确定要执行哪段 Python 代码：

1. Django 确定要使用的根 URLconf 模块。通常，这就是 [`ROOT_URLCONF`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-ROOT_URLCONF) 配置项的值；但如果传入的 `HttpRequest` 对象有一个 [`urlconf`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest.urlconf) 属性（由中间件设置），则用它的值代替 [`ROOT_URLCONF`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-ROOT_URLCONF) 配置项。
2. Django 加载该 Python 模块并查找变量 `urlpatterns`。它应当是一个由 [`django.urls.path()`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.urls.path) 和/或 [`django.urls.re_path()`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.urls.re_path) 实例组成的[序列](https://docs.python.org/3/glossary.html#term-sequence)。
3. Django 按顺序遍历每个 URL 模式，对照 [`path_info`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest.path_info) 进行匹配，并在第一个匹配所请求 URL 的模式处停止。
4. 一旦某个 URL 模式匹配，Django 就导入并调用对应的视图，视图是一个 Python 函数（或[基于类的视图](../../class-based-views/index.md)）。视图会收到以下参数：

   - 一个 [`HttpRequest`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest) 实例。
   - 如果匹配的 URL 模式不包含命名分组，则正则表达式的匹配结果作为位置参数提供。
   - 关键字参数由路径表达式中匹配到的命名的部分构成，并可能被 [`django.urls.path()`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.urls.path) 或 [`django.urls.re_path()`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.urls.re_path) 的可选 `kwargs` 参数中指定的任何参数覆盖。
5. 如果没有 URL 模式匹配，或者在此过程的任何环节抛出异常，Django 会调用相应的错误处理视图。请参见下文的[错误处理](#error-handling)。

## 示例

下面是一个示例 URLconf：

```python
from django.urls import path

from . import views

urlpatterns = [
    path("articles/2003/", views.special_case_2003),
    path("articles/<int:year>/", views.year_archive),
    path("articles/<int:year>/<int:month>/", views.month_archive),
    path("articles/<int:year>/<int:month>/<slug:slug>/", views.article_detail),
]
```

说明：

- 要从 URL 中捕获一个值，请使用尖括号。
- 捕获的值可以选择性地包含转换器类型。例如，使用 `<int:name>` 捕获一个整数参数。如果不包含转换器，则匹配除 `/` 字符之外的任何字符串。
- 无需添加开头的斜杠，因为每个 URL 都有它。例如，应写 `articles`，而不是 `/articles`。

示例请求：

- 对 `/articles/2005/03/` 的请求会匹配列表中的第三项。Django 会调用函数 `views.month_archive(request, year=2005, month=3)`。
- `/articles/2003/` 会匹配列表中的第一个模式，而不是第二个，因为模式是按顺序测试的，而第一个模式是第一个通过测试的。你完全可以利用这种顺序来插入诸如此类的特殊情况。在这里，Django 会调用函数 `views.special_case_2003(request)`
- `/articles/2003` 不会匹配这些模式中的任何一个，因为每个模式都要求 URL 以斜杠结尾。
- `/articles/2003/03/building-a-django-site/` 会匹配最后一个模式。Django 会调用函数 `views.article_detail(request, year=2003, month=3, slug="building-a-django-site")`。

## 路径转换器

默认情况下可以使用以下路径转换器：

- `str` - 匹配任何非空字符串，不包括路径分隔符 `'/'`。如果表达式中不包含转换器，这就是默认值。
- `int` - 匹配零或任何正整数。返回一个 `int`。
- `slug` - 匹配任何由 ASCII 字母或数字以及连字符和下划线字符组成的 slug 字符串。例如 `building-your-1st-django-site`。
- `uuid` - 匹配格式化的 UUID。为防止多个 URL 映射到同一页面，必须包含连字符，且字母必须小写。例如 `075194d3-6885-417e-a8a8-6c931e272f00`。返回一个 [`UUID`](https://docs.python.org/3/library/uuid.html#uuid.UUID) 实例。
- `path` - 匹配任何非空字符串，包括路径分隔符 `'/'`。这让你可以匹配完整的 URL 路径，而不是像 `str` 那样只匹配 URL 路径的一段。

## 注册自定义路径转换器

对于更复杂的匹配需求，你可以定义自己的路径转换器。

转换器是一个包含以下内容的类：

- 一个 `regex` 类属性，为字符串。
- 一个 `to_python(self, value)` 方法，负责把匹配到的字符串转换为应传给视图函数的类型。如果无法转换给定的值，它应当抛出 `ValueError`。`ValueError` 被解释为不匹配，因此除非有另一个 URL 模式匹配，否则会向用户发送 404 响应。
- 一个 `to_url(self, value)` 方法，负责把 Python 类型转换为用于 URL 的字符串。如果无法转换给定的值，它应当抛出 `ValueError`。`ValueError` 被解释为不匹配，因此除非有另一个 URL 模式匹配，[`reverse()`](https://docs.djangoproject.com/en/6.1/ref/urlresolvers/#django.urls.reverse) 将抛出 [`NoReverseMatch`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.urls.NoReverseMatch)。

例如：

```python
class FourDigitYearConverter:
    regex = "[0-9]{4}"

    def to_python(self, value):
        return int(value)

    def to_url(self, value):
        return "%04d" % value
```

在你的 URLconf 中使用 [`register_converter()`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.urls.register_converter) 注册自定义转换器类：

```python
from django.urls import path, register_converter

from . import converters, views

register_converter(converters.FourDigitYearConverter, "yyyy")

urlpatterns = [
    path("articles/2003/", views.special_case_2003),
    path("articles/<yyyy:year>/", views.year_archive),
    ...,
]
```

## 使用正则表达式

如果路径和转换器语法不足以定义你的 URL 模式，你还可以使用正则表达式。为此，请使用 [`re_path()`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.urls.re_path) 而不是 [`path()`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.urls.path)。

在 Python 正则表达式中，命名正则表达式分组的语法是 `(?P<name>pattern)`，其中 `name` 是分组的名称，`pattern` 是要匹配的某个模式。

下面是前面那个示例 URLconf，用正则表达式重写后的版本：

```python
from django.urls import path, re_path

from . import views

urlpatterns = [
    path("articles/2003/", views.special_case_2003),
    re_path(r"^articles/(?P<year>[0-9]{4})/$", views.year_archive),
    re_path(r"^articles/(?P<year>[0-9]{4})/(?P<month>[0-9]{2})/$", views.month_archive),
    re_path(
        r"^articles/(?P<year>[0-9]{4})/(?P<month>[0-9]{2})/(?P<slug>[\w-]+)/$",
        views.article_detail,
    ),
]
```

这大致上完成了与上一个示例相同的事情，区别在于：

- 会匹配的确切 URL 受到的限制略多一些。例如，年份 10000 将不再匹配，因为年份整数被限制为恰好四位数字。
- 每个捕获的参数都以字符串形式传给视图，无论正则表达式做的是何种匹配。

当从使用 [`path()`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.urls.path) 切换到 [`re_path()`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.urls.re_path) 或反之，尤其要注意视图参数的类型可能会改变，因此你可能需要调整你的视图。

### 使用未命名正则表达式分组

除了命名分组语法（例如 `(?P<year>[0-9]{4})`），你也可以使用更简短的未命名分组，例如 `([0-9]{4})`。

并不特别推荐这种用法，因为它更容易在匹配的预期含义与视图的参数之间意外引入错误。

无论采用哪种方式，建议在给定的正则表达式中只使用一种风格。当两种风格混用时，任何未命名分组都会被忽略，只有命名分组会被传给视图函数。

### 嵌套参数

正则表达式允许嵌套参数，Django 会解析它们并把它们传给视图。在反向解析时，Django 会尝试填充所有外层捕获的参数，忽略任何嵌套捕获的参数。考虑下面这些可选地接受一个 page 参数的 URL 模式：

```python
from django.urls import re_path

urlpatterns = [
    re_path(r"^blog/(page-([0-9]+)/)?$", blog_articles),  # bad
    re_path(r"^comments/(?:page-(?P<page_number>[0-9]+)/)?$", comments),  # good
]
```

两个模式都使用嵌套参数，并且都能解析：例如 `blog/page-2/` 会匹配到 `blog_articles`，并带有两个位置参数：`page-2/` 和 `2`。`comments` 的第二个模式会匹配 `comments/page-2/`，并把关键字参数 `page_number` 设为 2。这里的外层参数是一个非捕获参数 `(?:...)`。

`blog_articles` 视图需要反向解析最外层的捕获参数，在这个例子中就是 `page-2/` 或不带参数，而 `comments` 可以用不带参数或带一个 `page_number` 值的方式来反向解析。

嵌套的捕获参数会在视图参数与 URL 之间造成很强的耦合，`blog_articles` 就说明了这一点：视图收到的是 URL 的一部分（`page-2/`），而不是仅仅收到它关心的值。在反向解析时这种耦合更加明显，因为要反向解析该视图，我们需要传入 URL 片段而不是页码。

作为经验法则，只捕获视图需要处理的值；当正则表达式需要一个参数而视图忽略它时，就使用非捕获参数。

## URLconf 针对什么进行搜索

URLconf 针对所请求的 URL 进行搜索，把它当作普通的 Python 字符串。这不包括 GET 或 POST 参数，也不包括域名。

例如，在对 `https://www.example.com/myapp/` 的请求中，URLconf 会查找 `myapp/`。

在对 `https://www.example.com/myapp/?page=3` 的请求中，URLconf 会查找 `myapp/`。

URLconf 不考虑请求方法。换句话说，所有请求方法——`POST`、`GET`、`HEAD` 等——对于同一个 URL 都会被路由到同一个函数。

## 为视图参数指定默认值

一个方便的窍门是为视图的参数指定默认值。下面是一个示例 URLconf 和视图：

```python
# URLconf
from django.urls import path

from . import views

urlpatterns = [
    path("blog/", views.page),
    path("blog/page<int:num>/", views.page),
]

# View (in blog/views.py)
def page(request, num=1):
    # Output the appropriate page of blog entries, according to num.
    ...
```

在上面的示例中，两个 URL 模式指向同一个视图——`views.page`——但第一个模式不从 URL 中捕获任何内容。如果第一个模式匹配，`page()` 函数会为 `num` 使用其默认参数 `1`。如果第二个模式匹配，`page()` 会使用捕获到的任何 `num` 值。

## 性能

Django 会处理 `urlpatterns` 列表中的正则表达式，这些表达式在第一次访问时被编译。后续请求通过 URL 解析器使用缓存的配置。

## `urlpatterns` 变量的语法

`urlpatterns` 应当是一个由 [`path()`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.urls.path) 和/或 [`re_path()`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.urls.re_path) 实例组成的[序列](https://docs.python.org/3/glossary.html#term-sequence)。

## 错误处理

当 Django 找不到与所请求 URL 匹配的模式，或者抛出异常时，Django 会调用错误处理视图。

用于这些情况下的视图由四个变量指定。它们的默认值对大多数项目来说足够用，但也可以通过覆盖默认值来做进一步定制。

完整细节请参见[定制错误视图](../views/index.md#customizing-error-views)的文档。

这些值可以在你的根 URLconf 中设置。在任何其他 URLconf 中设置这些变量都不起作用。

值必须是可调用对象，或者是表示应当被调用以处理相应错误情况的视图的完整 Python 导入路径的字符串。

这些变量是：

- `handler400` – 参见 [`django.conf.urls.handler400`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.conf.urls.handler400)。
- `handler403` – 参见 [`django.conf.urls.handler403`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.conf.urls.handler403)。
- `handler404` – 参见 [`django.conf.urls.handler404`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.conf.urls.handler404)。
- `handler500` – 参见 [`django.conf.urls.handler500`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.conf.urls.handler500)。

## 包含其他 URLconf

在任何位置，你的 `urlpatterns` 都可以“包含”其他 URLconf 模块。这实质上把一组 URL “挂载”在其他 URL 之下。

例如，下面是 [Django 网站](https://www.djangoproject.com/)本身 URLconf 的一段摘录。它包含了许多其他 URLconf：

```python
from django.urls import include, path

urlpatterns = [
    # ... snip ...
    path("community/", include("aggregator.urls")),
    path("contact/", include("contact.urls")),
    # ... snip ...
]
```

每当 Django 遇到 [`include()`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.urls.include)，它就会截掉 URL 中直到该点为止已匹配的部分，并把剩余的字符串发送给被包含的 URLconf 以作进一步处理。

另一种做法是使用 [`path()`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.urls.path) 实例的列表来包含额外的 URL 模式。例如，考虑下面这个 URLconf：

```python
from django.urls import include, path

from apps.main import views as main_views
from credit import views as credit_views

extra_patterns = [
    path("reports/", credit_views.report),
    path("reports/<int:id>/", credit_views.report),
    path("charge/", credit_views.charge),
]

urlpatterns = [
    path("", main_views.homepage),
    path("help/", include("apps.help.urls")),
    path("credit/", include(extra_patterns)),
]
```

在这个示例中，`/credit/reports/` URL 将由 `credit_views.report()` Django 视图处理。

这可以用来消除那些反复使用同一个模式前缀的 URLconf 中的冗余。例如，考虑下面这个 URLconf：

```python
from django.urls import path
from . import views

urlpatterns = [
    path("<page_slug>-<page_id>/history/", views.history),
    path("<page_slug>-<page_id>/edit/", views.edit),
    path("<page_slug>-<page_id>/discuss/", views.discuss),
    path("<page_slug>-<page_id>/permissions/", views.permissions),
]
```

我们可以通过只写一次公共路径前缀并对不同的后缀进行分组来改进它：

```python
from django.urls import include, path
from . import views

urlpatterns = [
    path(
        "<page_slug>-<page_id>/",
        include(
            [
                path("history/", views.history),
                path("edit/", views.edit),
                path("discuss/", views.discuss),
                path("permissions/", views.permissions),
            ]
        ),
    ),
]
```

### 捕获的参数

被包含的 URLconf 会收到来自父 URLconf 的任何捕获参数，所以下面的示例是有效的：

```python
# In settings/urls/main.py
from django.urls import include, path

urlpatterns = [
    path("<username>/blog/", include("foo.urls.blog")),
]

# In foo/urls/blog.py
from django.urls import path
from . import views

urlpatterns = [
    path("", views.blog.index),
    path("archive/", views.blog.archive),
]
```

在上面的示例中，捕获的 `"username"` 变量会如预期那样被传给被包含的 URLconf。

## 向视图函数传递额外选项

URLconf 有一个钩子，让你可以把额外的参数以 Python 字典的形式传给视图函数。

[`path()`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.urls.path) 函数可以接受一个可选的第三个参数，它应当是一个包含要传给视图函数的额外关键字参数的字典。

例如：

```python
from django.urls import path
from . import views

urlpatterns = [
    path("blog/<int:year>/", views.year_archive, {"foo": "bar"}),
]
```

在这个示例中，对于发往 `/blog/2005/` 的请求，Django 会调用 `views.year_archive(request, year=2005, foo='bar')`。

这项技术被用在[联合供稿框架](https://docs.djangoproject.com/en/6.1/ref/contrib/syndication/)中，用于向视图传递元数据和选项。

> **处理冲突**
>
> 有可能某个 URL 模式既捕获了命名的关键字参数，又在其额外参数字典中传入了同名的参数。当这种情况发生时，字典中的参数会被使用，而不是 URL 中捕获的参数。

### 向 `include()` 传递额外选项

同样地，你可以向 [`include()`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.urls.include) 传递额外选项，被包含的 URLconf 中的每一行都会收到这些额外选项。

例如，下面这两组 URLconf 在功能上是相同的：

第一组：

```python
# main.py
from django.urls import include, path

urlpatterns = [
    path("blog/", include("inner"), {"blog_id": 3}),
]

# inner.py
from django.urls import path
from mysite import views

urlpatterns = [
    path("archive/", views.archive),
    path("about/", views.about),
]
```

第二组：

```python
# main.py
from django.urls import include, path
from mysite import views

urlpatterns = [
    path("blog/", include("inner")),
]

# inner.py
from django.urls import path

urlpatterns = [
    path("archive/", views.archive, {"blog_id": 3}),
    path("about/", views.about, {"blog_id": 3}),
]
```

请注意，额外选项会*始终*被传给被包含的 URLconf 中的*每一*行，无论该行的视图是否真的接受这些选项。出于这个原因，这项技术只在你确信被包含的 URLconf 中的每个视图都接受你所传入的额外选项时才有用。

## URL 的反向解析

在 Django 项目中工作时，一个常见的需求是获取 URL 的最终形式，既用于嵌入生成的内容（视图和静态资源 URL、展示给用户的 URL 等），也用于在服务器端处理跳转流程（重定向等）。

强烈建议避免把这些 URL 硬编码（这是一种费时、不可扩展且易出错的策略）。同样危险的是设计临时机制来生成 URL，与 URLconf 所描述的设计并行，这可能产生随时间推移而失效的 URL。

换句话说，我们需要的是一种 DRY 机制。除了其他优点之外，它还允许 URL 设计演进，而不必遍览整个项目源代码去搜索并替换过时的 URL。

我们用来获取 URL 的主要信息，是负责处理它的视图的标识（例如名称）。其他必然参与查找正确 URL 的信息是视图参数的类型（位置、关键字）和值。

Django 提供了一种解决方案，使 URL 映射器成为 URL 设计的唯一仓库。你把自己 URLconf 交给它，然后它就能双向使用：

- 从用户/浏览器请求的 URL 出发，它调用正确的 Django 视图，并按需提供参数及从 URL 中提取的值。
- 从相应 Django 视图的标识以及将传给它的参数值出发，获得关联的 URL。

第一种是我们在前面几节中一直在讨论的用法。第二种就是所谓的 *URL 反向解析*、*反向 URL 匹配*、*反向 URL 查找*，或简称为 *URL 反向解析*（reverse）。

Django 提供了用于执行 URL 反向解析的工具，它们与需要 URL 的各层次相对应：

- 在模板中：使用 [`url`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-url) 模板标签。
- 在 Python 代码中：使用 [`reverse()`](https://docs.djangoproject.com/en/6.1/ref/urlresolvers/#django.urls.reverse) 函数。
- 在处理 Django 模型实例 URL 的更高层代码中：使用 [`get_absolute_url()`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model.get_absolute_url) 方法。

### 示例

再次考虑这个 URLconf 条目：

```python
from django.urls import path

from . import views

urlpatterns = [
    # ...
    path("articles/<int:year>/", views.year_archive, name="news-year-archive"),
    # ...
]
```

按照这个设计，对应年份 *nnnn* 的归档 URL 是 `/articles/<nnnn>/`。

你可以在模板代码中用以下方式获取它们：

```html+django
<a href="{% url 'news-year-archive' 2012 %}">2012 Archive</a>
{# Or with the year in a template context variable: #}
<ul>
{% for yearvar in year_list %}
<li><a href="{% url 'news-year-archive' yearvar %}">{{ yearvar }} Archive</a></li>
{% endfor %}
</ul>
```

或者在 Python 代码中：

```python
from django.http import HttpResponseRedirect
from django.urls import reverse

def redirect_to_year(request):
    # ...
    year = 2006
    # ...
    return HttpResponseRedirect(reverse("news-year-archive", args=(year,)))
```

如果由于某种原因，决定要改变发布年度文章归档内容的 URL，那么你只需要修改 URLconf 中的那个条目。

在某些视图具有通用性质的场景中，URL 与视图之间可能存在多对一关系。对于这些情况，在需要反向解析 URL 时，视图名称就不足以作为它的标识。请阅读下一节以了解 Django 为此提供的解决方案。

## 为 URL 模式命名

要执行 URL 反向解析，你需要使用上面示例中那样的**命名 URL 模式**。用于 URL 名称的字符串可以包含你喜欢的任何字符。你并不局限于有效的 Python 名称。

在为 URL 模式命名时，要选择不太可能与其他应用所选择的名称冲突的名字。如果你把自己的 URL 模式命名为 `comment`，而另一个应用做了同样的事，那么 [`reverse()`](https://docs.djangoproject.com/en/6.1/ref/urlresolvers/#django.urls.reverse) 找到的 URL 就取决于在你的项目 `urlpatterns` 列表中哪个模式排最后。

给 URL 名称加一个前缀（或许派生自应用名，例如用 `myapp-comment` 而不是 `comment`），可以降低冲突的可能性。

如果你想要覆盖某个视图，可以有意选择与其他应用*相同的 URL 名称*。例如，一个常见的用例是覆盖 [`LoginView`](../../auth/default/index.md#django.contrib.auth.views.LoginView)。Django 的某些部分和大多数第三方应用都假定该视图有一个名为 `login` 的 URL 模式。如果你有自定义登录视图并给它的 URL 取名为 `login`，那么只要它位于 `django.contrib.auth.urls` 被包含之后（如果做了包含的话）的 `urlpatterns` 中，[`reverse()`](https://docs.djangoproject.com/en/6.1/ref/urlresolvers/#django.urls.reverse) 就会找到你的自定义视图。

如果多个 URL 模式的参数不同，你也可以为它们使用同一个名称。除了 URL 名称之外，[`reverse()`](https://docs.djangoproject.com/en/6.1/ref/urlresolvers/#django.urls.reverse) 还会匹配参数的数量和关键字参数的名称。路径转换器也可以抛出 `ValueError` 来表示不匹配，细节请参见[注册自定义路径转换器](#registering-custom-path-converters)。

## URL 命名空间

### 简介

URL 命名空间让你能够唯一地反向解析[命名 URL 模式](#naming-url-patterns)，即使不同的应用使用了相同的 URL 名称。对于第三方应用来说，始终使用带命名空间的 URL 是一种好做法（我们在教程中就是这样做的）。同样，它还允许你在部署应用的多个实例时反向解析 URL。换句话说，由于单个应用的多个实例会共享命名 URL，命名空间提供了一种区分这些命名 URL 的方法。

恰当使用 URL 命名空间的 Django 应用可以为特定站点部署多次。例如，[`django.contrib.admin`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#module-django.contrib.admin) 有一个 [`AdminSite`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.AdminSite) 类，它允许你[部署多个管理后台实例](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#multiple-admin-sites)。在后面的示例中，我们将讨论把教程中的 polls 应用部署到两个不同位置的想法，以便把相同的功能提供给两组不同的受众（作者和发布者）。

URL 命名空间由两部分组成，二者都是字符串：

**应用命名空间**

它描述正在部署的应用的名称。单个应用的每个实例都会具有相同的应用命名空间。例如，Django 的 admin 应用有一个多少可以猜到应用命名空间 `'admin'`。

**实例命名空间**

它标识应用的某个具体实例。实例命名空间在你的整个项目中应当是唯一的。不过，实例命名空间可以与应用命名空间相同。这用于指定应用的默认实例。例如，默认的 Django 管理后台实例的实例命名空间是 `'admin'`。

带命名空间的 URL 使用 `':'` 运算符指定。例如，admin 应用的主索引页用 `'admin:index'` 引用。这表示命名空间 `'admin'` 以及名为 `'index'` 的 URL。

命名空间也可以嵌套。命名 URL `'sports:polls:index'` 会在命名空间 `'polls'` 中查找名为 `'index'` 的模式，而该命名空间本身定义在顶层命名空间 `'sports'` 之内。

### 反向解析带命名空间的 URL

当给定一个带命名空间的 URL（例如 `'polls:index'`）要解析时，Django 把完全限定名称拆分为若干部分，然后尝试以下查找：

1. 首先，Django 查找匹配的[应用命名空间](#term-application-namespace)（在此例中是 `'polls'`）。这会得到该应用的实例列表。
2. 如果定义了当前应用，Django 会找到并返回该实例的 URL 解析器。当前应用可以用 [`reverse()`](https://docs.djangoproject.com/en/6.1/ref/urlresolvers/#django.urls.reverse) 函数的 `current_app` 参数指定。

   [`url`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-url) 模板标签在 [`RequestContext`](https://docs.djangoproject.com/en/6.1/ref/templates/api/#django.template.RequestContext) 中使用当前被解析视图的命名空间作为当前应用。你可以通过在 [`request.current_app`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest.current_app) 属性上设置当前应用来覆盖这一默认值。
3. 如果没有当前应用，Django 会查找默认的应用实例。默认应用实例是[实例命名空间](#term-instance-namespace)与[应用命名空间](#term-application-namespace)相匹配的实例（在此例中是一个名为 `'polls'` 的 `polls` 实例）。
4. 如果没有默认的应用实例，Django 将选择该应用最后部署的实例，无论它的实例名是什么。
5. 如果所提供的命名空间在第 1 步中不匹配任何[应用命名空间](#term-application-namespace)，Django 将尝试把它作为[实例命名空间](#term-instance-namespace)直接查找。

如果有嵌套的命名空间，那么会对命名空间的每一部分重复这些步骤，直到只剩下视图名称未解析。然后视图名称将在已找到的命名空间中被解析为 URL。

#### 示例

为了演示这个解析策略的实际效果，考虑教程中 `polls` 应用的两个实例的例子：一个叫 `'author-polls'`，另一个叫 `'publisher-polls'`。假设我们已增强了该应用，使它在创建和展示投票时考虑实例命名空间。

**urls.py**

```python
from django.urls import include, path

urlpatterns = [
    path("author-polls/", include("polls.urls", namespace="author-polls")),
    path("publisher-polls/", include("polls.urls", namespace="publisher-polls")),
]
```

**polls/urls.py**

```python
from django.urls import path

from . import views

app_name = "polls"
urlpatterns = [
    path("", views.IndexView.as_view(), name="index"),
    path("<int:pk>/", views.DetailView.as_view(), name="detail"),
    ...,
]
```

使用这样的配置，可以进行以下查找：

- 如果其中一个实例是当前实例——比如，如果我们正在 `'author-polls'` 实例中渲染详情页——`'polls:index'` 将解析为 `'author-polls'` 实例的索引页；也就是说，下面两者都会得到 `"/author-polls/"`。

  在基于类的视图的方法中：

  ```python
  reverse("polls:index", current_app=self.request.resolver_match.namespace)
  ```

  而在模板中：

  ```html+django
  {% url 'polls:index' %}
  ```
- 如果没有当前实例——比如，如果我们在站点其他位置的某个页面中渲染——`'polls:index'` 将解析为最后注册的 `polls` 实例。由于没有默认实例（实例命名空间为 `'polls'`），将使用最后注册的 `polls` 实例。这将是 `'publisher-polls'`，因为它在 `urlpatterns` 中最后声明。
- `'author-polls:index'` 将始终解析为实例 `'author-polls'` 的索引页（`'publisher-polls'` 同理）。

如果还存在一个默认实例——即一个名为 `'polls'` 的实例——那么与上面的唯一区别在于没有当前实例的情形（上面列表中的第二项）。在这种情况下，`'polls:index'` 将解析为默认实例的索引页，而不是 `urlpatterns` 中最后声明的实例。

### URL 命名空间与被包含的 URLconf

被包含的 URLconf 的应用命名空间可以用两种方式指定。

第一种，你可以在被包含的 URLconf 模块中设置 `app_name` 属性，位置与 `urlpatterns` 属性同级。你必须把实际的模块或对模块的字符串引用传给 [`include()`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.urls.include)，而不是 `urlpatterns` 列表本身。

**polls/urls.py**

```python
from django.urls import path

from . import views

app_name = "polls"
urlpatterns = [
    path("", views.IndexView.as_view(), name="index"),
    path("<int:pk>/", views.DetailView.as_view(), name="detail"),
    ...,
]
```

**urls.py**

```python
from django.urls import include, path

urlpatterns = [
    path("polls/", include("polls.urls")),
]
```

在 `polls.urls` 中定义的 URL 将具有应用命名空间 `polls`。

第二种，你可以包含一个内含命名空间数据的对象。如果你 `include()` 一个由 [`path()`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.urls.path) 或 [`re_path()`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.urls.re_path) 实例组成的列表，该对象中包含的 URL 会被添加到全局命名空间。不过，你也可以 `include()` 一个包含以下内容的二元组：

```text
(<list of path()/re_path() instances>, <application namespace>)
```

例如：

```python
from django.urls import include, path

from . import views

polls_patterns = (
    [
        path("", views.IndexView.as_view(), name="index"),
        path("<int:pk>/", views.DetailView.as_view(), name="detail"),
    ],
    "polls",
)

urlpatterns = [
    path("polls/", include(polls_patterns)),
]
```

这会把指定的 URL 模式包含进给定的应用命名空间。

实例命名空间可以用 [`include()`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.urls.include) 的 `namespace` 参数指定。如果未指定实例命名空间，它将默认为被包含 URLconf 的应用命名空间。这意味着它也将成为该命名空间的默认实例。
