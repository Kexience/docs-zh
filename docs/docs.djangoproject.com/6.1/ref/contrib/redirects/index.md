---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/redirects/
source_hash: sha256:5173c7692c9827d90b5230efa4c7ae9b22379df139b6a1e9fc5f6a3a646f8316
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 重定向应用

Django 附带一个可选的重定向应用。它让你可以把重定向存储在数据库中，并为你处理重定向。默认情况下，它使用 HTTP 响应状态码 `301 Moved Permanently`。

## 安装

要安装重定向应用，请按以下步骤操作：

1. 确保 `django.contrib.sites` 框架[已安装](../sites/index.md#enabling-the-sites-framework)。
2. 把 `'django.contrib.redirects'` 添加到 [`INSTALLED_APPS`](../../settings/index.md#std-setting-INSTALLED_APPS) 配置中。
3. 把 `'django.contrib.redirects.middleware.RedirectFallbackMiddleware'` 添加到 [`MIDDLEWARE`](../../settings/index.md#std-setting-MIDDLEWARE) 配置中。
4. 运行 [`manage.py migrate`](../../django-admin/index.md#django-admin-migrate) 命令。

## 工作原理

`manage.py migrate` 会在数据库中创建一张 `django_redirect` 表。这是一张包含 `site_id`、`old_path` 和 `new_path` 字段的查找表。

[`RedirectFallbackMiddleware`](#django.contrib.redirects.middleware.RedirectFallbackMiddleware) 完成所有工作。每当任何 Django 应用抛出 404 错误时，这个中间件会作为最后的兜底手段，在重定向数据库中检查所请求的 URL。具体来说，它会查找 `old_path` 等于给定路径、且站点 ID 与 [`SITE_ID`](../../settings/index.md#std-setting-SITE_ID) 配置对应的重定向项。

- 如果找到匹配项，且 `new_path` 非空，它会使用 301（“Moved Permanently”）重定向到 `new_path`。你可以继承 [`RedirectFallbackMiddleware`](#django.contrib.redirects.middleware.RedirectFallbackMiddleware) 并把 [`response_redirect_class`](#django.contrib.redirects.middleware.RedirectFallbackMiddleware.response_redirect_class) 设为 [`django.http.HttpResponseRedirect`](../../request-response/index.md#django.http.HttpResponseRedirect)，以改用 `302 Moved Temporarily` 重定向。
- 如果找到匹配项，但 `new_path` 为空，它会发送 410（“Gone”）HTTP 头部和空（无内容）响应。
- 如果没有找到匹配项，请求会照常继续处理。

该中间件只在 404 时被激活——不会因 500 或任何其他状态码的响应而激活。

注意 [`MIDDLEWARE`](../../settings/index.md#std-setting-MIDDLEWARE) 的顺序很重要。由于它是最后的兜底手段，通常可以把 [`RedirectFallbackMiddleware`](#django.contrib.redirects.middleware.RedirectFallbackMiddleware) 放在列表末尾。

关于中间件的更多内容，请阅读[中间件文档](../../../topics/http/middleware/index.md)。

## 如何添加、修改和删除重定向

### 通过管理界面

如果你已启用 Django 自动管理界面，应该会在管理索引页面上看到一个“Redirects”部分。你可以像编辑系统中任何其他对象一样编辑重定向。

### 通过 Python API

**class models.Redirect**

重定向由一个标准的 [Django 模型](../../../topics/db/models/index.md)表示，它位于 [django/contrib/redirects/models.py](https://github.com/django/django/blob/main/django/contrib/redirects/models.py)。你可以通过 [Django 数据库 API](../../../topics/db/queries/index.md)访问重定向对象。例如：

```pycon
>>> from django.conf import settings
>>> from django.contrib.redirects.models import Redirect
>>> # Add a new redirect.
>>> redirect = Redirect.objects.create(
...     site_id=1,
...     old_path="/contact-us/",
...     new_path="/contact/",
... )
>>> # Change a redirect.
>>> redirect.new_path = "/contact-details/"
>>> redirect.save()
>>> redirect
<Redirect: /contact-us/ ---> /contact-details/>
>>> # Delete a redirect.
>>> Redirect.objects.filter(site_id=1, old_path="/contact-us/").delete()
(1, {'redirects.Redirect': 1})
```

## 中间件

**class middleware.RedirectFallbackMiddleware**

你可以通过创建 [`RedirectFallbackMiddleware`](#django.contrib.redirects.middleware.RedirectFallbackMiddleware) 的子类并覆盖 `response_gone_class` 和/或 `response_redirect_class`，来改变该中间件使用的 [`HttpResponse`](../../request-response/index.md#django.http.HttpResponse) 类。

**response_gone_class**

当所请求的路径未找到 [`Redirect`](#django.contrib.redirects.models.Redirect)，或其 `new_path` 值为空时使用的 [`HttpResponse`](../../request-response/index.md#django.http.HttpResponse) 类。

默认为 [`HttpResponseGone`](../../request-response/index.md#django.http.HttpResponseGone)。

**response_redirect_class**

处理重定向的 [`HttpResponse`](../../request-response/index.md#django.http.HttpResponse) 类。

默认为 [`HttpResponsePermanentRedirect`](../../request-response/index.md#django.http.HttpResponsePermanentRedirect)。
