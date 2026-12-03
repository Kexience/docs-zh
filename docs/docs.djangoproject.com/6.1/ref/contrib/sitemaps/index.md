---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/sitemaps/
source_hash: sha256:b8524114ba11659f291b0ba5db201a5761235a42c9466f614073c8d3bd3f7d09
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 站点地图框架

Django 附带一个高层级的站点地图生成框架，用于创建 [sitemap](https://www.sitemaps.org/) XML 文件。

## 概览

站点地图是你网站上的一个 XML 文件，它告诉搜索引擎索引器你的页面变化频率有多高，以及某些页面相对于网站上其他页面有多“重要”。这些信息有助于搜索引擎为你的网站建立索引。

Django 站点地图框架让你可以用 Python 代码表达这些信息，从而自动完成这个 XML 文件的创建。

它的工作方式与 Django 的[聚合框架](../syndication/index.md)非常相似。要创建站点地图，请编写一个 [`Sitemap`](#django.contrib.sitemaps.Sitemap) 类，并在你的 [URLconf](../../../topics/http/urls/index.md) 中指向它。

## 安装

要安装站点地图应用，请按以下步骤操作：

1. 把 `'django.contrib.sitemaps'` 添加到 [`INSTALLED_APPS`](../../settings/index.md#std-setting-INSTALLED_APPS) 配置中。
2. 确保你的 [`TEMPLATES`](../../settings/index.md#std-setting-TEMPLATES) 配置包含一个 `DjangoTemplates` 后端，且其 `APP_DIRS` 选项设为 `True`。默认情况下它就在那里，所以只有当你改动过该配置时才需要处理。
3. 确保你已安装[`站点框架`](../sites/index.md#module-django.contrib.sites)。

（注意：站点地图应用不会安装任何数据库表。它需要出现在 [`INSTALLED_APPS`](../../settings/index.md#std-setting-INSTALLED_APPS) 中的唯一原因，是让 [`Loader()`](../../templates/api/index.md#django.template.loaders.app_directories.Loader) 模板加载器能够找到默认模板。）

## 初始化

**views.sitemap(*request*, *sitemaps*, *section=None*, *template_name='sitemap.xml'*, *content_type='application/xml'*)**

要在 Django 站点上激活站点地图生成，请把这一行添加到你的 [URLconf](../../../topics/http/urls/index.md) 中：

```python
from django.contrib.sitemaps.views import sitemap

path(
    "sitemap.xml",
    sitemap,
    {"sitemaps": sitemaps},
    name="django.contrib.sitemaps.views.sitemap",
)
```

这告诉 Django 在客户端访问 `/sitemap.xml` 时构建站点地图。

站点地图文件的名称并不重要，但位置很重要。搜索引擎只会索引站点地图中位于当前 URL 层级及以下的链接。例如，如果 `sitemap.xml` 位于你的根目录，它可以引用站点中的任何 URL。但如果你的站点地图位于 `/content/sitemap.xml`，它就只能引用以 `/content/` 开头的 URL。

站点地图视图接受一个额外的必需参数：`{'sitemaps': sitemaps}`。`sitemaps` 应是一个字典，把简短的节标签（例如 `blog` 或 `news`）映射到其 [`Sitemap`](#django.contrib.sitemaps.Sitemap) 类（例如 `BlogSitemap` 或 `NewsSitemap`）。它也可以映射到某个 [`Sitemap`](#django.contrib.sitemaps.Sitemap) 类的*实例*（例如 `BlogSitemap(some_var)`）。

## `Sitemap` 类

[`Sitemap`](#django.contrib.sitemaps.Sitemap) 类是一个 Python 类，表示站点地图中某个条目“节”。例如，一个 [`Sitemap`](#django.contrib.sitemaps.Sitemap) 类可以表示你博客的所有条目，而另一个可以表示你活动日历中的所有活动。

在最简单的情况下，所有这些节会被合并到一个 `sitemap.xml` 中，但也可以使用该框架生成一个站点地图索引，它引用各个独立的站点地图文件，每个节一个。（见下文[创建站点地图索引](#creating-a-sitemap-index)。）

[`Sitemap`](#django.contrib.sitemaps.Sitemap) 类必须继承 `django.contrib.sitemaps.Sitemap`。它们可以放在你代码库中的任何位置。

## 一个示例

假设你有一个博客系统，其中有一个 `Entry` 模型，你希望站点地图包含指向你各篇博客条目的所有链接。你的站点地图类可能看起来像这样：

```python
from django.contrib.sitemaps import Sitemap
from blog.models import Entry

class BlogSitemap(Sitemap):
    changefreq = "never"
    priority = 0.5

    def items(self):
        return Entry.objects.filter(is_draft=False)

    def lastmod(self, obj):
        return obj.pub_date
```

注意：

- [`changefreq`](#django.contrib.sitemaps.Sitemap.changefreq) 和 [`priority`](#django.contrib.sitemaps.Sitemap.priority) 是分别对应 `<changefreq>` 和 `<priority>` 元素的类属性。它们可以像示例中的 [`lastmod`](#django.contrib.sitemaps.Sitemap.lastmod) 那样被设为可调用函数。
- [`items()`](#django.contrib.sitemaps.Sitemap.items) 是一个返回对象的[序列](https://docs.python.org/3/glossary.html#term-sequence)或 `QuerySet` 的方法。返回的对象会被传给与站点地图属性（[`location`](#django.contrib.sitemaps.Sitemap.location)、[`lastmod`](#django.contrib.sitemaps.Sitemap.lastmod)、[`changefreq`](#django.contrib.sitemaps.Sitemap.changefreq) 和 [`priority`](#django.contrib.sitemaps.Sitemap.priority)）对应的任何可调用方法。
- [`lastmod`](#django.contrib.sitemaps.Sitemap.lastmod) 应返回一个 [`datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime)。
- 这个示例中没有 [`location`](#django.contrib.sitemaps.Sitemap.location) 方法，但你可以提供它，以便为你的对象指定 URL。默认情况下，[`location`](#django.contrib.sitemaps.Sitemap.location) 会在每个对象上调用 `get_absolute_url()` 并返回结果。

## `Sitemap` 类参考

**class Sitemap[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/sitemaps/__init__.py#L8)**

一个 `Sitemap` 类可以定义以下方法/属性：

**items()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/sitemaps/__init__.py#L77)**

**必需。** 一个返回对象的[序列](https://docs.python.org/3/glossary.html#term-sequence)或 `QuerySet` 的方法。框架并不关心它们是*什么类型*的对象；唯一重要的是这些对象会被传给 [`location`](#django.contrib.sitemaps.Sitemap.location)、[`lastmod`](#django.contrib.sitemaps.Sitemap.lastmod)、[`changefreq`](#django.contrib.sitemaps.Sitemap.changefreq) 和 [`priority`](#django.contrib.sitemaps.Sitemap.priority) 方法。

**location[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/sitemaps/__init__.py#L80)**

**可选。** 可以是方法或属性。

如果是方法，它应返回给定对象（由 [`items()`](#django.contrib.sitemaps.Sitemap.items) 返回）的绝对路径。

如果是属性，其值应是一个字符串，表示用于 [`items()`](#django.contrib.sitemaps.Sitemap.items) 返回的*每一个*对象的绝对路径。

在两种情况下，“绝对路径”都指不包含协议或域名的 URL。示例：

- 正确：`'/foo/bar/'`
- 错误：`'example.com/foo/bar/'`
- 错误：`'https://example.com/foo/bar/'`

如果未提供 [`location`](#django.contrib.sitemaps.Sitemap.location)，框架会对 [`items`](#django.contrib.sitemaps.Sitemap.items) 返回的每个对象调用 `get_absolute_url()` 方法。

要指定 `'http'` 之外的协议，请使用 [`protocol`](#django.contrib.sitemaps.Sitemap.protocol)。

**lastmod**

**可选。** 可以是方法或属性。

如果是方法，它应接受一个参数——由 [`items()`](#django.contrib.sitemaps.Sitemap.items) 返回的对象——并返回该对象的最后修改日期/时间，类型为 [`datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime)。

如果是属性，其值应是一个 [`datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime)，表示 [`items()`](#django.contrib.sitemaps.Sitemap.items) 返回的*每一个*对象的最后修改日期/时间。

如果某个站点地图的所有条目都有 [`lastmod`](#django.contrib.sitemaps.Sitemap.lastmod)，则由 [`views.sitemap()`](#django.contrib.sitemaps.views.sitemap) 生成的站点地图会带有一个 `Last-Modified` 头部，其值等于最新的 `lastmod`。你可以启用 [`ConditionalGetMiddleware`](../../middleware/index.md#django.middleware.http.ConditionalGetMiddleware)，让 Django 对带有 `If-Modified-Since` 头部的请求做出恰当的响应，从而在站点地图未变化时不再发送它。

**paginator[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/sitemaps/__init__.py#L74)**

**可选。**

这个属性为 [`items()`](#django.contrib.sitemaps.Sitemap.items) 返回一个 [`Paginator`](../../paginator/index.md#django.core.paginator.Paginator)。如果你批量生成站点地图，可能希望把它覆盖为缓存属性，以避免多次调用 `items()`。

**changefreq**

**可选。** 可以是方法或属性。

如果是方法，它应接受一个参数——由 [`items()`](#django.contrib.sitemaps.Sitemap.items) 返回的对象——并返回该对象的变化频率，类型为字符串。

如果是属性，其值应是一个字符串，表示 [`items()`](#django.contrib.sitemaps.Sitemap.items) 返回的*每一个*对象的变化频率。

无论使用方法还是属性，[`changefreq`](#django.contrib.sitemaps.Sitemap.changefreq) 可能的值都是：

- `'always'`
- `'hourly'`
- `'daily'`
- `'weekly'`
- `'monthly'`
- `'yearly'`
- `'never'`

**priority**

**可选。** 可以是方法或属性。

如果是方法，它应接受一个参数——由 [`items()`](#django.contrib.sitemaps.Sitemap.items) 返回的对象——并返回该对象的优先级，类型为字符串或浮点数。

如果是属性，其值应为字符串或浮点数，表示 [`items()`](#django.contrib.sitemaps.Sitemap.items) 返回的*每一个*对象的优先级。

[`priority`](#django.contrib.sitemaps.Sitemap.priority) 的示例值：`0.4`、`1.0`。页面的默认优先级是 `0.5`。更多内容见 [sitemaps.org 文档](https://www.sitemaps.org/protocol.html#prioritydef)。

**protocol**

**可选。**

该属性定义站点地图中 URL 的协议（`'http'` 或 `'https'`）。如果没有设置，就使用请求站点地图时所用的协议。如果站点地图是在请求上下文之外构建的，默认值为 `'https'`。

**limit**

**可选。**

该属性定义站点地图每一页中包含的 URL 最大数量。其值不应超过 `50000`，这是 [Sitemaps 协议](https://www.sitemaps.org/protocol.html#index)允许的上限。

**i18n**

**可选。**

一个布尔属性，定义该站点地图的 URL 是否应使用你的所有 [`LANGUAGES`](../../settings/index.md#std-setting-LANGUAGES) 来生成。默认为 `False`。

**languages**

**可选。**

一个[语言代码](../../../topics/i18n/index.md#term-language-code)的[序列](https://docs.python.org/3/glossary.html#term-sequence)，在启用 [`i18n`](#django.contrib.sitemaps.Sitemap.i18n) 时用于生成备用链接。默认为 [`LANGUAGES`](../../settings/index.md#std-setting-LANGUAGES)。

**alternates**

**可选。**

一个布尔属性。与 [`i18n`](#django.contrib.sitemaps.Sitemap.i18n) 一起使用时，生成的每个 URL 都会带有一个备用链接列表，指向其他语言版本，使用 [hreflang 属性](https://developers.google.com/search/docs/advanced/crawling/localized-versions)。默认为 `False`。

**x_default**

**可选。**

一个布尔属性。当为 `True` 时，由 [`alternates`](#django.contrib.sitemaps.Sitemap.alternates) 生成的备用链接会包含一个值为 [`LANGUAGE_CODE`](../../settings/index.md#std-setting-LANGUAGE_CODE) 的 `hreflang="x-default"` 回退条目。默认为 `False`。

**get_latest_lastmod()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/sitemaps/__init__.py#L108)**

**可选。** 一个返回 [`lastmod`](#django.contrib.sitemaps.Sitemap.lastmod) 所返回的最新值的方法。这个函数用于把 `lastmod` 属性添加到[站点地图索引上下文变量](#sitemap-index-context-variables)中。

默认情况下，[`get_latest_lastmod()`](#django.contrib.sitemaps.Sitemap.get_latest_lastmod) 返回：

- 如果 [`lastmod`](#django.contrib.sitemaps.Sitemap.lastmod) 是属性：返回 [`lastmod`](#django.contrib.sitemaps.Sitemap.lastmod)。
- 如果 [`lastmod`](#django.contrib.sitemaps.Sitemap.lastmod) 是方法：返回用 [`items()`](#django.contrib.sitemaps.Sitemap.items) 返回的所有条目调用该方法所得的最新 `lastmod`。

**get_languages_for_item(*item*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/sitemaps/__init__.py#L42)**

**可选。** 一个返回该条目所显示语言代码序列的方法。默认情况下，[`get_languages_for_item()`](#django.contrib.sitemaps.Sitemap.get_languages_for_item) 返回 [`languages`](#django.contrib.sitemaps.Sitemap.languages)。

## 快捷方式

站点地图框架为一种常见情况提供了一个便捷类：

**class GenericSitemap(*info_dict*, *priority=None*, *changefreq=None*, *protocol=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/sitemaps/__init__.py#L175)**

[`django.contrib.sitemaps.GenericSitemap`](#django.contrib.sitemaps.GenericSitemap) 类允许你通过传入一个至少必须包含 `queryset` 条目的字典来创建站点地图。这个查询集将用于生成站点地图的条目。它还可以有一个 `date_field` 条目，为从 `queryset` 取出的对象指定日期字段。这将被用于所生成站点地图中的 [`lastmod`](#django.contrib.sitemaps.Sitemap.lastmod) 属性和 [`get_latest_lastmod()`](#django.contrib.sitemaps.Sitemap.get_latest_lastmod) 方法。

[`priority`](#django.contrib.sitemaps.Sitemap.priority)、[`changefreq`](#django.contrib.sitemaps.Sitemap.changefreq) 和 [`protocol`](#django.contrib.sitemaps.Sitemap.protocol) 关键字参数允许为所有 URL 指定这些属性。

### 示例

下面是一个使用 [`GenericSitemap`](#django.contrib.sitemaps.GenericSitemap) 的 [URLconf](../../../topics/http/urls/index.md) 示例：

```python
from django.contrib.sitemaps import GenericSitemap
from django.contrib.sitemaps.views import sitemap
from django.urls import path
from blog.models import Entry

info_dict = {
    "queryset": Entry.objects.all(),
    "date_field": "pub_date",
}

urlpatterns = [
    # some generic view using info_dict
    # ...
    # the sitemap
    path(
        "sitemap.xml",
        sitemap,
        {"sitemaps": {"blog": GenericSitemap(info_dict, priority=0.6)}},
        name="django.contrib.sitemaps.views.sitemap",
    ),
]
```

## 为静态视图生成站点地图

通常你希望搜索引擎爬虫索引那些既不是对象详情页也不是简单页面的视图。解决方案是在 `items` 中显式列出这些视图的 URL 名称，并在站点地图的 `location` 方法中调用 [`reverse()`](../../urlresolvers/index.md#django.urls.reverse)。例如：

```python
# sitemaps.py
from django.contrib import sitemaps
from django.urls import reverse

class StaticViewSitemap(sitemaps.Sitemap):
    priority = 0.5
    changefreq = "daily"

    def items(self):
        return ["main", "about", "license"]

    def location(self, item):
        return reverse(item)

# urls.py
from django.contrib.sitemaps.views import sitemap
from django.urls import path

from .sitemaps import StaticViewSitemap
from . import views

sitemaps = {
    "static": StaticViewSitemap,
}

urlpatterns = [
    path("", views.main, name="main"),
    path("about/", views.about, name="about"),
    path("license/", views.license, name="license"),
    # ...
    path(
        "sitemap.xml",
        sitemap,
        {"sitemaps": sitemaps},
        name="django.contrib.sitemaps.views.sitemap",
    ),
]
```

## 创建站点地图索引

**views.index(*request*, *sitemaps*, *template_name='sitemap_index.xml'*, *content_type='application/xml'*, *sitemap_url_name='django.contrib.sitemaps.views.sitemap'*)**

站点地图框架还能创建站点地图索引，它引用各个独立的站点地图文件，`sitemaps` 字典中定义的每个节一个。用法上唯一的区别是：

- 你在 URLconf 中使用两个视图：[`django.contrib.sitemaps.views.index()`](#django.contrib.sitemaps.views.index) 和 [`django.contrib.sitemaps.views.sitemap()`](#django.contrib.sitemaps.views.sitemap)。
- [`django.contrib.sitemaps.views.sitemap()`](#django.contrib.sitemaps.views.sitemap) 视图应接受一个 `section` 关键字参数。

对于上面的示例，相关的 URLconf 行会像这样：

```python
from django.contrib.sitemaps import views

urlpatterns = [
    path(
        "sitemap.xml",
        views.index,
        {"sitemaps": sitemaps},
        name="django.contrib.sitemaps.views.index",
    ),
    path(
        "sitemap-<section>.xml",
        views.sitemap,
        {"sitemaps": sitemaps},
        name="django.contrib.sitemaps.views.sitemap",
    ),
]
```

这会自动生成一个 `sitemap.xml` 文件，它引用 `sitemap-flatpages.xml` 和 `sitemap-blog.xml`。[`Sitemap`](#django.contrib.sitemaps.Sitemap) 类和 `sitemaps` 字典完全不用改动。

如果所有站点地图都有由 [`get_latest_lastmod()`](#django.contrib.sitemaps.Sitemap.get_latest_lastmod) 返回的 `lastmod`，站点地图索引会带有一个 `Last-Modified` 头部，其值等于最新的 `lastmod`。

如果你的某个站点地图包含超过 50,000 个 URL，你就应该创建一个索引文件。在这种情况下，Django 会自动对站点地图分页，索引会反映这一点。

如果你没有使用原生的站点地图视图——例如它被缓存装饰器包裹——你必须为你的站点地图视图命名，并把 `sitemap_url_name` 传给索引视图：

```python
from django.contrib.sitemaps import views as sitemaps_views
from django.views.decorators.cache import cache_page

urlpatterns = [
    path(
        "sitemap.xml",
        cache_page(86400)(sitemaps_views.index),
        {"sitemaps": sitemaps, "sitemap_url_name": "sitemaps"},
    ),
    path(
        "sitemap-<section>.xml",
        cache_page(86400)(sitemaps_views.sitemap),
        {"sitemaps": sitemaps},
        name="sitemaps",
    ),
]
```

## 模板定制

如果你希望为站点上可用的每个站点地图或站点地图索引使用不同的模板，可以在 URLconf 中通过给 `sitemap` 和 `index` 视图传入 `template_name` 参数来指定：

```python
from django.contrib.sitemaps import views

urlpatterns = [
    path(
        "custom-sitemap.xml",
        views.index,
        {"sitemaps": sitemaps, "template_name": "custom_sitemap.html"},
        name="django.contrib.sitemaps.views.index",
    ),
    path(
        "custom-sitemap-<section>.xml",
        views.sitemap,
        {"sitemaps": sitemaps, "template_name": "custom_sitemap.html"},
        name="django.contrib.sitemaps.views.sitemap",
    ),
]
```

这些视图返回 [`TemplateResponse`](../../template-response/index.md#django.template.response.TemplateResponse) 实例，允许你在渲染之前方便地定制响应数据。更多细节见 [TemplateResponse 文档](../../template-response/index.md)。

### 上下文变量

在定制 [`index()`](#django.contrib.sitemaps.views.index) 和 [`sitemap()`](#django.contrib.sitemaps.views.sitemap) 视图的模板时，你可以依赖以下上下文变量。

### 索引

变量 `sitemaps` 是一个对象列表，包含每个站点地图的 `location` 和 `lastmod` 属性。每个 URL 暴露以下属性：

- `location`：站点地图的位置（url 与页面）。
- `lastmod`：由每个站点地图的 [`get_latest_lastmod()`](#django.contrib.sitemaps.Sitemap.get_latest_lastmod) 方法填充。

### 站点地图

变量 `urlset` 是一个应出现在站点地图中的 URL 列表。每个 URL 暴露 [`Sitemap`](#django.contrib.sitemaps.Sitemap) 类中所定义的属性：

- `alternates`
- `changefreq`
- `item`
- `lastmod`
- `location`
- `priority`

当启用了 [`i18n`](#django.contrib.sitemaps.Sitemap.i18n) 和 [`alternates`](#django.contrib.sitemaps.Sitemap.alternates) 时，`alternates` 属性可用。它是每个 URL 的其他语言版本列表，包括可选的 [`x_default`](#django.contrib.sitemaps.Sitemap.x_default) 回退条目。每个备用项是一个带有 `location` 和 `lang_code` 键的字典。

每个 URL 都添加了 `item` 属性，以便更灵活地定制模板，例如 [Google 新闻站点地图](https://support.google.com/news/publisher-center/answer/9606710)。假设 Sitemap 的 [`items()`](#django.contrib.sitemaps.Sitemap.items) 会返回一个含有 `publication_data` 和 `tags` 字段的条目列表，那么类似下面这样的模板会生成一个与 Google News 兼容的站点地图：

```xml+django
<?xml version="1.0" encoding="UTF-8"?>
<urlset
  xmlns="https://www.sitemaps.org/schemas/sitemap/0.9"
  xmlns:news="https://www.google.com/schemas/sitemap-news/0.9">
{% spaceless %}
{% for url in urlset %}
  <url>
    <loc>{{ url.location }}</loc>
    {% if url.lastmod %}<lastmod>{{ url.lastmod|date:"Y-m-d" }}</lastmod>{% endif %}
    {% if url.changefreq %}<changefreq>{{ url.changefreq }}</changefreq>{% endif %}
    {% if url.priority %}<priority>{{ url.priority }}</priority>{% endif %}
    <news:news>
      {% if url.item.publication_date %}<news:publication_date>{{ url.item.publication_date|date:"Y-m-d" }}</news:publication_date>{% endif %}
      {% if url.item.tags %}<news:keywords>{{ url.item.tags }}</news:keywords>{% endif %}
    </news:news>
   </url>
{% endfor %}
{% endspaceless %}
</urlset>
```
