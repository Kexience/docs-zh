---
source_url: https://docs.djangoproject.com/en/6.1/ref/clickjacking/
source_hash: sha256:f920d2dc58725d09b18bf5b31016c4b31c25bdedf63418dada3676b96f1de08f
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 点击劫持防护

点击劫持中间件与装饰器提供了易于使用的防护，抵御[点击劫持](https://en.wikipedia.org/wiki/Clickjacking)。这类攻击发生在恶意站点诱骗用户点击另一个站点的隐藏元素时，该站点被加载在隐藏的 frame 或 iframe 中。

## 点击劫持的一个例子

假设一家在线商店有一个页面，已登录的用户可以在其中点击“立即购买”来购买商品。为方便起见，某用户选择始终保持登录状态。攻击者的站点可能会在自己的某个页面上创建一个“我喜欢小马”按钮，并把商店的页面加载到一个透明的 iframe 中，使“立即购买”按钮不可见地覆盖在“我喜欢小马”按钮之上。如果用户访问攻击者的站点，点击“我喜欢小马”就会导致意外点击到“立即购买”按钮，并在不知情的情况下购买该商品。

## 防止点击劫持

现代浏览器会遵循 [X-Frame-Options](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/X-Frame-Options) HTTP 头，该头指明资源是否允许在 frame 或 iframe 中加载。如果响应中包含该头且值为 `SAMEORIGIN`，那么只有当请求来自同一站点时，浏览器才会在 frame 中加载该资源。如果该头被设为 `DENY`，那么无论请求来自哪个站点，浏览器都会阻止该资源在 frame 中加载。

Django 提供了几种方式来在你站点的响应中包含该头：

1. 一个在所有响应中设置该头的中间件。
2. 一组视图装饰器，可用于覆盖中间件，或仅为某些视图设置该头。

只有当响应中尚未包含 `X-Frame-Options` HTTP 头时，中间件或视图装饰器才会设置它。

## 如何使用

### 为所有响应设置 `X-Frame-Options`

要为站点中的所有响应设置相同的 `X-Frame-Options` 值，请把 `'django.middleware.clickjacking.XFrameOptionsMiddleware'` 加到 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE)：

```python
MIDDLEWARE = [
    ...,
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    ...,
]
```

该中间件在 [`startproject`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-startproject) 生成的配置文件中已启用。

默认情况下，该中间件会为每个外发的 `HttpResponse` 把 `X-Frame-Options` 头设为 `DENY`。如果你希望为该头使用其他值，请设置 [`X_FRAME_OPTIONS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-X_FRAME_OPTIONS) 配置项：

```python
X_FRAME_OPTIONS = "SAMEORIGIN"
```

使用中间件时，可能有些视图你**不**希望设置 `X-Frame-Options` 头。对于这些情况，你可以使用一个视图装饰器告知中间件不要设置该头：

```python
from django.http import HttpResponse
from django.views.decorators.clickjacking import xframe_options_exempt

@xframe_options_exempt
def ok_to_load_in_a_frame(request):
    return HttpResponse("This page is safe to load in a frame on any site.")
```

> **说明**
>
> 如果你想在 frame 或 iframe 中提交表单或访问会话 cookie，可能需要修改 [`CSRF_COOKIE_SAMESITE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CSRF_COOKIE_SAMESITE) 或 [`SESSION_COOKIE_SAMESITE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_COOKIE_SAMESITE) 配置。

### 按视图设置 `X-Frame-Options`

要按视图设置 `X-Frame-Options` 头，Django 提供以下装饰器：

```python
from django.http import HttpResponse
from django.views.decorators.clickjacking import xframe_options_deny
from django.views.decorators.clickjacking import xframe_options_sameorigin

@xframe_options_deny
def view_one(request):
    return HttpResponse("I won't display in any frame!")

@xframe_options_sameorigin
def view_two(request):
    return HttpResponse("Display in a frame if it's from the same origin as me.")
```

请注意，你可以把装饰器与中间件结合使用。使用装饰器会覆盖中间件。

## 局限性

`X-Frame-Options` 头只能在[现代浏览器](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/X-Frame-Options#browser_compatibility)中防止点击劫持。
