---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/flatpages/
source_hash: sha256:dc94cedf2a58ccb203abacbaaf18a371b2599e3e2dcc4229e192851463e15cfa
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# flatpages 应用

Django 附带一个可选的“flatpages”应用。它让你把“扁平”的 HTML 内容存储在数据库中，并通过 Django 的管理界面和 Python API 为你处理相关管理事务。

一个 flatpage 就是一个具有 URL、标题和内容的对象。你可以把它用于一次性的、特殊情况的页面，比如“关于”或“隐私政策”页面，这些页面你希望存储在数据库中，但不想为之开发一个自定义的 Django 应用。

flatpage 可以使用自定义模板，也可以使用默认的、系统范围的 flatpage 模板。它可以关联到一个或多个站点。

如果你更愿意把内容放在自定义模板中，内容字段可以选择留空。

## 安装

要安装 flatpages 应用，请按以下步骤操作：

1. 如果 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 配置中还没有 `'django.contrib.sites'`，请添加它来安装 [sites 框架](https://docs.djangoproject.com/en/6.1/ref/contrib/sites/#module-django.contrib.sites)。

   同时确保已正确设置 [`SITE_ID`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SITE_ID)，使其为该配置文件所代表站点的 ID。这通常是 `1`（即 `SITE_ID = 1`），但如果你使用 sites 框架来管理多个站点，它也可能是其他站点的 ID。
2. 把 `'django.contrib.flatpages'` 添加到 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 配置中。

然后执行以下任一操作：

3. 在 URLconf 中添加一条记录。例如：

   ```python
   urlpatterns = [
       path("pages/", include("django.contrib.flatpages.urls")),
   ]
   ```

或者：

3. 把 `'django.contrib.flatpages.middleware.FlatpageFallbackMiddleware'` 添加到 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 配置中。
4. 运行 [`manage.py migrate`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-migrate) 命令。

## 工作原理

`manage.py migrate` 会在你的数据库中创建两个表：`django_flatpage` 和 `django_flatpage_sites`。`django_flatpage` 是一个查找表，把 URL 映射到标题和一大段文本内容。`django_flatpage_sites` 把一个 flatpage 与一个站点关联起来。

### 使用 URLconf

有几种方式可以在 URLconf 中包含 flatpages。你可以为 flatpages 专门分配一个路径：

```python
urlpatterns = [
    path("pages/", include("django.contrib.flatpages.urls")),
]
```

你也可以把它设置为“全捕获”（catchall）模式。在这种情况下，把该模式放在其他 urlpatterns 的末尾很重要：

```python
from django.contrib.flatpages import views

# Your other patterns here
urlpatterns += [
    re_path(r"^(?P<url>.*/)$", views.flatpage),
]
```

> **警告**
>
> 如果你把 [`APPEND_SLASH`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-APPEND_SLASH) 设置为 `False`，你必须去掉全捕获模式中的斜杠，否则不带尾斜杠的 flatpages 将无法匹配。

另一种常见设置是把 flatpages 用于一小组已知页面，并在 [URLconf](../../../topics/http/urls/index.md) 中硬编码它们的 URL：

```python
from django.contrib.flatpages import views

urlpatterns += [
    path("about-us/", views.flatpage, kwargs={"url": "/about-us/"}, name="about"),
    path("license/", views.flatpage, kwargs={"url": "/license/"}, name="license"),
]
```

`kwargs` 参数设置 flatpage 视图中用于 `FlatPage` 模型查找的 `url` 值。

`name` 参数允许在模板中反解该 URL，例如使用 [`url`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-url) 模板标签。

### 使用中间件

[`FlatpageFallbackMiddleware`](#django.contrib.flatpages.middleware.FlatpageFallbackMiddleware) 可以完成所有工作。

**class FlatpageFallbackMiddleware[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/flatpages/middleware.py#L7)**

每当任何 Django 应用抛出 404 错误时，此中间件会作为最后的手段在 flatpages 数据库中查找所请求的 URL。具体来说，它会查找 URL 为给定值、且站点 ID 与 [`SITE_ID`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SITE_ID) 设置相对应的 flatpage。

如果找到匹配项，它会遵循以下算法：

- 如果该 flatpage 有自定义模板，则加载该模板。否则，加载模板 `flatpages/default.html`。
- 它向该模板传递一个上下文变量 `flatpage`，即该 flatpage 对象。渲染模板时它使用 [`RequestContext`](https://docs.djangoproject.com/en/6.1/ref/templates/api/#django.template.RequestContext)。

只有当结果 URL 指向有效的 flatpage 时，中间件才会追加尾斜杠并重定向（通过查看 [`APPEND_SLASH`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-APPEND_SLASH) 设置）。重定向是永久的（301 状态码）。

如果没有找到匹配项，请求会像平常一样继续处理。

中间件只会在 404 时被激活——不会针对 500 或任何其他状态码的响应。

> **Flatpages 不会应用视图中间件**
>
> 由于 `FlatpageFallbackMiddleware` 只在 URL 解析失败并产生 404 之后才被应用，它返回的响应不会应用任何[视图中间件](../../../topics/http/middleware/index.md#view-middleware)方法。只有通过正常 URL 解析成功路由到视图的请求才会应用视图中间件。

注意 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 的顺序很重要。通常，你可以把 [`FlatpageFallbackMiddleware`](#django.contrib.flatpages.middleware.FlatpageFallbackMiddleware) 放在列表的末尾。这意味着它在处理响应时最先运行，从而确保任何其他处理响应的中间件看到的是真正的 flatpage 响应，而不是 404。

有关中间件的更多内容，请阅读[中间件文档](../../../topics/http/middleware/index.md)。

> **确保你的 404 模板可以正常工作**
>
> 注意，[`FlatpageFallbackMiddleware`](#django.contrib.flatpages.middleware.FlatpageFallbackMiddleware) 只在另一个视图成功生成 404 响应之后才会介入。如果另一个视图或中间件类试图生成 404，但最终反而抛出了异常，响应就会变成 HTTP 500（“Internal Server Error”），而 [`FlatpageFallbackMiddleware`](#django.contrib.flatpages.middleware.FlatpageFallbackMiddleware) 将不会尝试提供 flatpage。

## 如何添加、更改和删除 flatpages

> **警告**
>
> 添加或编辑 flatpages 的权限应仅限于受信任的用户。flatpages 由原始 HTML 定义，Django **不会**对其做清理。因此，恶意的 flatpage 可能导致各种安全漏洞，包括权限提升。

### 通过管理界面

如果你已经激活了自动的 Django 管理界面，你应该会在管理首页看到一个“Flatpages”部分。像编辑系统中的任何其他对象一样编辑 flatpages。

`FlatPage` 模型有一个 `enable_comments` 字段，`contrib.flatpages` 并不使用它，但它可能对你的项目或第三方应用有用。它不会出现在管理界面中，但你可以通过为 `FlatPage` 注册自定义 `ModelAdmin` 来添加它：

```python
from django.contrib import admin
from django.contrib.flatpages.admin import FlatPageAdmin
from django.contrib.flatpages.models import FlatPage
from django.utils.translation import gettext_lazy as _

# Define a new FlatPageAdmin
class FlatPageAdmin(FlatPageAdmin):
    fieldsets = [
        (None, {"fields": ["url", "title", "content", "sites"]}),
        (
            _("Advanced options"),
            {
                "classes": ["collapse"],
                "fields": [
                    "enable_comments",
                    "registration_required",
                    "template_name",
                ],
            },
        ),
    ]

# Re-register FlatPageAdmin
admin.site.unregister(FlatPage)
admin.site.register(FlatPage, FlatPageAdmin)
```

### 通过 Python API

Flatpages 由标准的 [Django 模型](../../../topics/db/models/index.md)[`FlatPage`](#django.contrib.flatpages.models.FlatPage) 表示。你可以通过 [Django 数据库 API](../../../topics/db/queries/index.md) 访问 flatpage 对象。

> **检查重复的 flatpage URL。**
>
> 如果你通过自己的代码添加或修改 flatpages，你很可能需要检查同一站点内是否存在重复的 flatpage URL。管理中使用的 flatpage 表单会执行这项校验，你可以从 `django.contrib.flatpages.forms.FlatpageForm` 导入它并在自己的视图中使用。

## `FlatPage` 模型

**class models.FlatPage**

### 字段

[`FlatPage`](#django.contrib.flatpages.models.FlatPage) 对象具有以下字段：

**class models.FlatPage**

**url**

必填。不超过 100 个字符。建立索引以便更快查找。

**title**

必填。不超过 200 个字符。

**content**

可选（[`blank=True`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.blank)）。一个 [`TextField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.TextField)，通常包含页面的 HTML 内容。

**enable_comments**

布尔值。此字段默认不被 [`flatpages`](#module-django.contrib.flatpages) 使用，也不出现在管理界面中。详细说明请参见 [flatpages 管理界面部分](#flatpages-admin)。

**template_name**

可选（[`blank=True`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.blank)）。不超过 70 个字符。指定用于渲染页面的模板。如果未提供，默认为 `flatpages/default.html`。

**sites**

与 [`Site`](https://docs.djangoproject.com/en/6.1/ref/contrib/sites/#django.contrib.sites.models.Site) 的多对多关系，它决定该 flatpage 在哪些[站点](https://docs.djangoproject.com/en/6.1/ref/contrib/sites/)上可用。

### 方法

**class models.FlatPage**

**get_absolute_url()**

根据 [`url`](#django.contrib.flatpages.models.FlatPage.url) 属性返回页面的相对 URL 路径。

## Flatpage 模板

默认情况下，flatpages 通过模板 `flatpages/default.html` 渲染，但你可以为某个特定的 flatpage 覆盖它：在管理中，一个标题为“Advanced options”的折叠字段集（点击会展开）包含一个用于指定模板名称的字段。如果你通过 Python API 创建 flatpage，可以把 `FlatPage` 对象上的 `template_name` 字段设置为模板名称。

创建 `flatpages/default.html` 模板是你的责任；在你的模板目录中，创建一个 `flatpages` 目录，其中包含文件 `default.html`。

flatpage 模板会接收一个上下文变量 `flatpage`，即该 flatpage 对象。

下面是一个 `flatpages/default.html` 模板示例：

```html+django
<!DOCTYPE html>
<html lang="en">
<head>
<title>{{ flatpage.title }}</title>
</head>
<body>
{{ flatpage.content }}
</body>
</html>
```

由于你已经在 flatpage 的管理页面中输入了原始 HTML，`flatpage.title` 和 `flatpage.content` 在模板中都被标记为**不**需要[自动 HTML 转义](https://docs.djangoproject.com/en/6.1/ref/templates/language/#automatic-html-escaping)。

## 在模板中获取 [`FlatPage`](#django.contrib.flatpages.models.FlatPage) 对象列表

flatpages 应用提供了一个模板标签，允许你遍历[当前站点](https://docs.djangoproject.com/en/6.1/ref/contrib/sites/#hooking-into-current-site-from-views)上所有可用的 flatpages。

与所有自定义模板标签一样，你需要先[加载其自定义标签库](https://docs.djangoproject.com/en/6.1/ref/templates/language/#loading-custom-template-libraries)才能使用它。加载该库之后，你可以通过 [`get_flatpages`](#std-templatetag-get_flatpages) 标签获取所有当前 flatpages：

```html+django
{% load flatpages %}
{% get_flatpages as flatpages %}
<ul>
    {% for page in flatpages %}
        <li><a href="{{ page.url }}">{{ page.title }}</a></li>
    {% endfor %}
</ul>
```

### 显示 `registration_required` 的 flatpages

默认情况下，[`get_flatpages`](#std-templatetag-get_flatpages) 模板标签只会显示标记为 `registration_required = False` 的 flatpages。如果你想显示受注册保护的 flatpages，需要使用 `for` 子句指定一个已认证的用户。

例如：

```html+django
{% get_flatpages for someuser as about_pages %}
```

如果你提供的是匿名用户，[`get_flatpages`](#std-templatetag-get_flatpages) 的行为与未提供用户时相同——也就是说，它只会显示公开的 flatpages。

### 按基础 URL 限制 flatpages

可以使用一个可选参数 `starts_with` 把返回的页面限制为以特定基础 URL 开头的页面。此参数可以以字符串形式传入，也可以作为从上下文中解析的变量传入。

例如：

```html+django
{% get_flatpages '/about/' as about_pages %}
{% get_flatpages about_prefix as about_pages %}
{% get_flatpages '/about/' for someuser as about_pages %}
```

## 与 [`django.contrib.sitemaps`](https://docs.djangoproject.com/en/6.1/ref/contrib/sitemaps/#module-django.contrib.sitemaps) 集成

**class FlatPageSitemap[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/flatpages/sitemaps.py#L6)**

[`sitemaps.FlatPageSitemap`](#django.contrib.flatpages.sitemaps.FlatPageSitemap) 类会查看为当前 [`SITE_ID`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SITE_ID) 定义的所有公开可见的 [`flatpages`](#module-django.contrib.flatpages)（参见 [sites 文档](https://docs.djangoproject.com/en/6.1/ref/contrib/sites/#module-django.contrib.sites)），并在站点地图中创建条目。这些条目只包含 [`location`](https://docs.djangoproject.com/en/6.1/ref/contrib/sitemaps/#django.contrib.sitemaps.Sitemap.location) 属性——不包含 [`lastmod`](https://docs.djangoproject.com/en/6.1/ref/contrib/sitemaps/#django.contrib.sitemaps.Sitemap.lastmod)、[`changefreq`](https://docs.djangoproject.com/en/6.1/ref/contrib/sitemaps/#django.contrib.sitemaps.Sitemap.changefreq) 或 [`priority`](https://docs.djangoproject.com/en/6.1/ref/contrib/sitemaps/#django.contrib.sitemaps.Sitemap.priority)。

### 示例

下面是一个使用 [`FlatPageSitemap`](#django.contrib.flatpages.sitemaps.FlatPageSitemap) 的 URLconf 示例：

```python
from django.contrib.flatpages.sitemaps import FlatPageSitemap
from django.contrib.sitemaps.views import sitemap
from django.urls import path

urlpatterns = [
    # ...
    # the sitemap
    path(
        "sitemap.xml",
        sitemap,
        {"sitemaps": {"flatpages": FlatPageSitemap}},
        name="django.contrib.sitemaps.views.sitemap",
    ),
]
```
