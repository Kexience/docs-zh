---
source_url: https://docs.djangoproject.com/en/6.1/topics/http/decorators/
source_hash: sha256:e3d34b3a28f3e224ecef4aa8aeb9e16e0eece00a101d0bcff8a080a8402ae99e
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 视图装饰器

Django 提供了若干装饰器，可以应用到视图上以支持各种 HTTP 特性。

关于如何在基于类的视图上使用这些装饰器，见[装饰类](../../class-based-views/intro/index.md#id1)。

## 允许的 HTTP 方法

[`django.views.decorators.http`](#module-django.views.decorators.http) 中的装饰器可以根据请求方法来限制对视图的访问。如果条件不满足，这些装饰器会返回一个 [`django.http.HttpResponseNotAllowed`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponseNotAllowed)。

**require_http_methods(*request_method_list*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/decorators/http.py#L20)**

要求视图只接受特定请求方法的装饰器。用法：

```python
from django.views.decorators.http import require_http_methods

@require_http_methods(["GET", "POST"])
def my_view(request):
    # I can assume now that only GET or POST requests make it this far
    # ...
    pass
```

注意请求方法应当使用大写。

**require_GET()**

要求视图只接受 GET 方法的装饰器。

**require_POST()**

要求视图只接受 POST 方法的装饰器。

**require_safe()**

要求视图只接受 GET 和 HEAD 方法的装饰器。这些方法通常被认为是“安全”的，因为它们除了获取所请求的资源之外，不应具有执行动作的含义。

> **注意**
>
> Web 服务器应当自动剥除对 HEAD 请求的响应内容而保持头部不变，所以你在视图中可以像处理 GET 请求那样处理 HEAD 请求。由于某些软件（例如链接检查器）依赖 HEAD 请求，你可能更愿意使用 `require_safe` 而不是 `require_GET`。

## 条件化视图处理

[`django.views.decorators.http`](#module-django.views.decorators.http) 中的以下装饰器可用于控制特定视图上的缓存行为。

**condition(*etag_func=None*, *last_modified_func=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/decorators/http.py#L82)**

**conditional_page()**

此装饰器把 [`ConditionalGetMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.middleware.http.ConditionalGetMiddleware) 的条件 GET 操作处理提供给一个视图。

**etag(*etag_func*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/decorators/http.py#L163)**

**last_modified(*last_modified_func*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/decorators/http.py#L167)**

这些装饰器可用于生成 `ETag` 和 `Last-Modified` 头部；见[条件化视图处理](../../conditional-view-processing/index.md)。

## GZip 压缩

[`django.views.decorators.gzip`](#module-django.views.decorators.gzip) 中的装饰器以单个视图为粒度控制内容压缩。

**gzip_page()**

如果浏览器允许 gzip 压缩，此装饰器会压缩内容。它会相应地设置 `Vary` 头部，使缓存基于 `Accept-Encoding` 头部来存储。

## Vary 头部

[`django.views.decorators.vary`](#module-django.views.decorators.vary) 中的装饰器可用于基于特定的请求头部控制缓存。

**vary_on_cookie(*func*)**

**vary_on_headers(**headers*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/decorators/vary.py#L7)**

`Vary` 头部定义了缓存机制在构建其缓存键时应当考虑哪些请求头部。

见[使用 vary 头部](../../cache/index.md#using-vary-headers)。

## 缓存

[`django.views.decorators.cache`](#module-django.views.decorators.cache) 中的装饰器控制服务端和客户端缓存。

**cache_control(***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/decorators/cache.py#L39)**

此装饰器通过把所有关键字参数添加到响应的 `Cache-Control` 头部来修补它。关于具体的变换细节，见 [`patch_cache_control()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.cache.patch_cache_control)。

**never_cache(*view_func*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/decorators/cache.py#L62)**

此装饰器会添加一个值为当前日期/时间的 `Expires` 头部。

此装饰器会向响应添加 `Cache-Control: max-age=0, no-cache, no-store,
must-revalidate, private` 头部，以表明某个页面绝不应被缓存。

每个头部只有在尚未设置时才会被添加。

## 通用

[`django.views.decorators.common`](#module-django.views.decorators.common) 中的装饰器允许以单个视图为粒度定制 [`CommonMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.middleware.common.CommonMiddleware) 的行为。

**no_append_slash()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/decorators/common.py#L5)**

此装饰器允许把单个视图排除在 [`APPEND_SLASH`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-APPEND_SLASH) 的 URL 规范化之外。
