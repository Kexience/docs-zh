---
source_url: https://docs.djangoproject.com/en/6.1/howto/csrf/
source_hash: sha256:3260351e9c1e82bc9484a72cc54d0f9a9a6745355c3f048cf9dd4d17c1b17b2c
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 如何使用 Django 的 CSRF 防护

要在视图中利用 CSRF 防护，请遵循以下步骤：

1. 默认情况下，CSRF 中间件已在 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 配置中启用。如果你覆盖了该配置，请记住 `'django.middleware.csrf.CsrfViewMiddleware'` 应当位于任何假定 CSRF 攻击已被处理的视图中间件之前。

   如果你禁用了它（不推荐这样做），可以对想要保护的特定视图使用 [`csrf_protect()`](https://docs.djangoproject.com/en/6.1/ref/csrf/#django.views.decorators.csrf.csrf_protect)（见下文）。
2. 在任何使用 POST 表单的模板中，如果该表单向内部 URL 提交，请在 `<form>` 元素内使用 [`csrf_token`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-csrf_token) 标签，例如：

   ```html+django
   <form method="post">{% csrf_token %}
   ```

   对于目标为外部 URL 的 POST 表单不应这样做，因为那会导致 CSRF 令牌泄漏，从而产生漏洞。
3. 在相应的视图函数中，确保使用 [`RequestContext`](https://docs.djangoproject.com/en/6.1/ref/templates/api/#django.template.RequestContext) 渲染响应，以便 `{% csrf_token %}` 能正常工作。如果你使用的是 [`render()`](../../topics/http/shortcuts/index.md#django.shortcuts.render) 函数、通用视图或 contrib 应用，那么你已经无需担心，因为它们都使用 `RequestContext`。

## 在 AJAX 中使用 CSRF 防护

上述方法虽然可用于 AJAX POST 请求，但有一些不便之处：你必须在每个 POST 请求中记得把 CSRF 令牌作为 POST 数据传入。因此，还有一种替代方法：在每个 XMLHttpRequest 上，把自定义的 `X-CSRFToken` 头部（由 [`CSRF_HEADER_NAME`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CSRF_HEADER_NAME) 配置指定）设置为 CSRF 令牌的值。这通常更容易，因为许多 JavaScript 框架提供了钩子，允许在每个请求上设置头部。

首先，你必须获取 CSRF 令牌。具体做法取决于是否启用了 [`CSRF_USE_SESSIONS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CSRF_USE_SESSIONS) 和 [`CSRF_COOKIE_HTTPONLY`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CSRF_COOKIE_HTTPONLY) 配置。

### 当 [`CSRF_USE_SESSIONS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CSRF_USE_SESSIONS) 和 [`CSRF_COOKIE_HTTPONLY`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CSRF_COOKIE_HTTPONLY) 为 `False` 时获取令牌

推荐的令牌来源是 `csrftoken` cookie，如果你按上文所述为视图启用了 CSRF 防护，它就会被设置。

CSRF 令牌 cookie 默认名为 `csrftoken`，但你可以通过 [`CSRF_COOKIE_NAME`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CSRF_COOKIE_NAME) 配置控制 cookie 名称。

可以这样获取令牌：

```javascript
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            // Does this cookie string begin with the name we want?
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}
const csrftoken = getCookie('csrftoken');
```

上面的代码可以通过使用 [JavaScript Cookie 库](https://github.com/js-cookie/js-cookie/)替换 `getCookie` 来简化：

```javascript
const csrftoken = Cookies.get('csrftoken');
```

> **备注**
>
> CSRF 令牌也以掩码形式存在于 DOM 中，但只有在模板中通过 [`csrf_token`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-csrf_token) 显式包含时才会如此。cookie 包含规范的、未加掩码的令牌。[`CsrfViewMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.middleware.csrf.CsrfViewMiddleware) 会接受其中任意一个。不过，为防范 [BREACH](https://www.breachattack.com/) 攻击，建议使用掩码令牌。

> **警告**
>
> 如果你的视图没有渲染包含 [`csrf_token`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-csrf_token) 模板标签的模板，Django 可能不会设置 CSRF 令牌 cookie。这种情况在表单被动态添加到页面时很常见。为处理这种情况，Django 提供了一个强制设置该 cookie 的视图装饰器：[`ensure_csrf_cookie()`](https://docs.djangoproject.com/en/6.1/ref/csrf/#django.views.decorators.csrf.ensure_csrf_cookie)。

### 当 [`CSRF_USE_SESSIONS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CSRF_USE_SESSIONS) 或 [`CSRF_COOKIE_HTTPONLY`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CSRF_COOKIE_HTTPONLY) 为 `True` 时获取令牌

如果你启用了 [`CSRF_USE_SESSIONS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CSRF_USE_SESSIONS) 或 [`CSRF_COOKIE_HTTPONLY`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CSRF_COOKIE_HTTPONLY)，则必须在 HTML 中包含 CSRF 令牌，并用 JavaScript 从 DOM 中读取该令牌：

```html+django
{% csrf_token %}
<script>
const csrftoken = document.querySelector('[name=csrfmiddlewaretoken]').value;
</script>
```

### 在 AJAX 请求上设置令牌

最后，你需要在自己的 AJAX 请求上设置该头部。使用 [fetch()](https://developer.mozilla.org/en-US/docs/Web/API/fetch) API：

```javascript
const request = new Request(
    /* URL */,
    {
        method: 'POST',
        headers: {'X-CSRFToken': csrftoken},
        mode: 'same-origin' // Do not send CSRF token to another domain.
    }
);
fetch(request).then(function(response) {
    // ...
});
```

## 在 Jinja2 模板中使用 CSRF 防护

Django 的 [`Jinja2`](../../topics/templates/index.md#django.template.backends.jinja2.Jinja2) 模板后端会在所有模板的上下文中添加 `{{ csrf_input }}`，它等价于 Django 模板语言中的 `{% csrf_token %}`。例如：

```html+jinja
<form method="post">{{ csrf_input }}
```

## 使用装饰器方式

与其把 `CsrfViewMiddleware` 作为一刀切的防护，你可以对需要防护的特定视图使用 [`csrf_protect()`](https://docs.djangoproject.com/en/6.1/ref/csrf/#django.views.decorators.csrf.csrf_protect) 装饰器，它具有完全相同的功能。它必须**同时**用于把 CSRF 令牌插入输出的视图，以及接受 POST 表单数据的视图。（这通常是同一个视图函数，但不总是）。

**不推荐**单独使用该装饰器，因为一旦忘记使用，就会留下安全漏洞。两者同时使用的“双保险”策略没有问题，且开销极小。

## 处理被拒绝的请求

默认情况下，如果传入请求未通过 `CsrfViewMiddleware` 执行的检查，就会向用户发送“403 Forbidden”响应。这通常只应在确实存在跨站请求伪造，或由于编程错误导致 POST 表单未包含 CSRF 令牌时才会看到。

不过，该错误页面并不友好，因此你可能希望提供自己的视图来处理这种情况。为此，请设置 [`CSRF_FAILURE_VIEW`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CSRF_FAILURE_VIEW) 配置。

CSRF 失败会以警告级别记录到 [django.security.csrf](https://docs.djangoproject.com/en/6.1/ref/logging/#django-security-logger) 日志器。

## 结合缓存使用 CSRF 防护

如果模板使用了 [`csrf_token`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-csrf_token) 模板标签（或以其他方式调用了 `get_token` 函数），`CsrfViewMiddleware` 会在响应中添加一个 cookie 和 `Vary: Cookie` 头部。这意味着如果按规定使用缓存中间件（`UpdateCacheMiddleware` 位于所有其他中间件之前），该中间件就能与缓存中间件良好配合。

但是，如果你对单个视图使用缓存装饰器，CSRF 中间件此时还无法设置 Vary 头部或 CSRF cookie，响应会在两者都缺失的情况下被缓存。在这种情况下，对于任何需要插入 CSRF 令牌的视图，你都应先使用 [`django.views.decorators.csrf.csrf_protect()`](https://docs.djangoproject.com/en/6.1/ref/csrf/#django.views.decorators.csrf.csrf_protect) 装饰器：

```python
from django.views.decorators.cache import cache_page
from django.views.decorators.csrf import csrf_protect

@cache_page(60 * 15)
@csrf_protect
def my_view(request): ...
```

如果你使用的是基于类的视图，可以参考[装饰基于类的视图](../../topics/class-based-views/intro/index.md#id1)。

## 测试与 CSRF 防护

`CsrfViewMiddleware` 通常会给测试视图函数带来很大障碍，因为每个 POST 请求都必须发送 CSRF 令牌。为此，Django 用于测试的 HTTP 客户端已被修改，会在请求上设置一个标志，从而放宽该中间件和 `csrf_protect` 装饰器，使它们不再拒绝请求。在其他所有方面（例如发送 cookie 等），它们的行为都相同。

如果出于某种原因你*希望*测试客户端执行 CSRF 检查，可以创建一个强制执行 CSRF 检查的测试客户端实例：

```pycon
>>> from django.test import Client
>>> csrf_client = Client(enforce_csrf_checks=True)
```

## 边界情况

某些视图可能有特殊需求，意味着它们不符合这里设想的常规模式。在这些情况下，有一些实用工具可能会派上用场。下面一节描述了可能需要它们的情景。

### 仅对少数视图禁用 CSRF 防护

大多数视图需要 CSRF 防护，但少数不需要。

解决方案：与其禁用中间件并给所有需要它的视图应用 `csrf_protect`，不如启用中间件并使用 [`csrf_exempt()`](https://docs.djangoproject.com/en/6.1/ref/csrf/#django.views.decorators.csrf.csrf_exempt)。

### 在未使用 `CsrfViewMiddleware.process_view()` 时设置令牌

有些情况下 `CsrfViewMiddleware.process_view` 可能在你的视图运行之前没有运行——例如 404 和 500 处理器——但你仍然需要在表单中使用 CSRF 令牌。

解决方案：使用 [`requires_csrf_token()`](https://docs.djangoproject.com/en/6.1/ref/csrf/#django.views.decorators.csrf.requires_csrf_token)

### 在未受保护的视图中包含 CSRF 令牌

可能有些视图未受保护，已被 `csrf_exempt` 豁免，但仍然需要包含 CSRF 令牌。

解决方案：先使用 [`csrf_exempt()`](https://docs.djangoproject.com/en/6.1/ref/csrf/#django.views.decorators.csrf.csrf_exempt)，再使用 [`requires_csrf_token()`](https://docs.djangoproject.com/en/6.1/ref/csrf/#django.views.decorators.csrf.requires_csrf_token)。（即 `requires_csrf_token` 应是最内层的装饰器）。

### 仅针对一条路径保护视图

某个视图只在某一组条件下需要 CSRF 防护，其余时间则不能有该防护。

解决方案：对整个视图函数使用 [`csrf_exempt()`](https://docs.djangoproject.com/en/6.1/ref/csrf/#django.views.decorators.csrf.csrf_exempt)，对其内部需要保护的路径使用 [`csrf_protect()`](https://docs.djangoproject.com/en/6.1/ref/csrf/#django.views.decorators.csrf.csrf_protect)。示例：

```python
from django.views.decorators.csrf import csrf_exempt, csrf_protect

@csrf_exempt
def my_view(request):
    @csrf_protect
    def protected_path(request):
        do_something()

    if some_condition():
        return protected_path(request)
    else:
        do_something_else()
```

### 保护不使用 HTML 表单而通过 AJAX 发起请求的页面

页面通过 AJAX 发起 POST 请求，而该页面没有带 [`csrf_token`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-csrf_token) 的 HTML 表单来触发发送所需的 CSRF cookie。

解决方案：在发送该页面的视图上使用 [`ensure_csrf_cookie()`](https://docs.djangoproject.com/en/6.1/ref/csrf/#django.views.decorators.csrf.ensure_csrf_cookie)。

## 可复用应用中的 CSRF 防护

由于开发者有可能关掉 `CsrfViewMiddleware`，contrib 应用中所有相关视图都使用 `csrf_protect` 装饰器，以确保这些应用免遭 CSRF 攻击。建议其他希望获得同样保障的可复用应用的开发者也对其视图使用 `csrf_protect` 装饰器。
