---
source_url: https://docs.djangoproject.com/en/6.1/ref/csrf/
source_hash: sha256:1b306b8fdfffe498561c85d02699a6c96083096fd63c41c64bc6020c25e9a564
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 跨站请求伪造防护

CSRF 中间件和模板标签提供了易于使用的、[跨站请求伪造](https://owasp.org/www-community/attacks/csrf#overview)防护。这类攻击的发生方式是：某个恶意网站包含一个链接、表单按钮或某些 JavaScript，打算借用已登录用户的凭据，在该用户于浏览器中访问恶意站点时对你的网站执行某些操作。一种相关的攻击类型“登录 CSRF”也在防护之列，即攻击站点诱骗用户的浏览器用他人的凭据登录某个站点。

防御 CSRF 攻击的第一道防线是确保 GET 请求（以及 [**RFC 9110 第 9.2.1 节**](https://datatracker.ietf.org/doc/html/rfc9110.html#section-9.2.1)定义的其它“安全”方法）不产生副作用。通过“不安全”方法（如 POST、PUT 和 DELETE）发起的请求，则可以按[如何使用 Django 的 CSRF 防护](../../howto/csrf/index.md#using-csrf)中描述的步骤加以保护。

## 工作原理

CSRF 防护基于以下几点：

1. 一个 CSRF cookie，其值是随机密钥，其它站点无法访问。

   每当调用 `django.middleware.csrf.get_token()` 时，`CsrfViewMiddleware` 都会随响应发送这个 cookie。在其它情况下它也可能发送它。出于安全考虑，用户每次登录时该密钥的值都会改变。
2. 一个名为 ‘csrfmiddlewaretoken’ 的隐藏表单字段，出现在所有发出的 POST 表单中。

   为了防范 [BREACH](https://www.breachattack.com/) 攻击，该字段的值并非单纯的密钥。它会在每个响应中用一个掩码以不同方式打乱。掩码在每次调用 `get_token()` 时随机生成，因此表单字段的值每次都不同。

   这部分由 [`csrf_token`](../templates/builtins/index.md#std-templatetag-csrf_token) 模板标签完成。
3. 对于所有不使用 HTTP GET、HEAD、OPTIONS 或 TRACE 的入站请求，必须存在 CSRF cookie，并且 ‘csrfmiddlewaretoken’ 字段必须存在且正确。否则用户会收到 403 错误。

   验证 ‘csrfmiddlewaretoken’ 字段的值时，只会把其中的密钥（而不是完整的 token）与 cookie 值中的密钥进行比较。这样便可以使用不断变化的 token。虽然每个请求可以使用自己的 token，但密钥对所有请求都是共用的。

   这项检查由 `CsrfViewMiddleware` 完成。
4. 如果浏览器提供了 [Origin 响应头](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Origin)，`CsrfViewMiddleware` 会拿它与当前主机和 [`CSRF_TRUSTED_ORIGINS`](../settings/index.md#std-setting-CSRF_TRUSTED_ORIGINS) 设置进行核对。这提供了对跨子域攻击的防护。
5. 此外，对于 HTTPS 请求，如果没有提供 `Origin` 响应头，`CsrfViewMiddleware` 会执行严格的 referer 检查。这意味着即使某个子域可以在你的域上设置或修改 cookie，它也无法迫使用户向你的应用提交请求，因为该请求不会来自你精确的域。

   这也应对了在 HTTPS 下使用与会话无关的密钥时可能出现的一种中间人攻击，原因是客户端在与 HTTPS 站点通信时（不幸地）仍会接受 HTTP 的 `Set-Cookie` 响应头。（HTTP 请求不做 Referer 检查，因为在 HTTP 下 `Referer` 响应头的存在与否不够可靠。）

   如果设置了 [`CSRF_COOKIE_DOMAIN`](../settings/index.md#std-setting-CSRF_COOKIE_DOMAIN) 设置，则会把 referer 与它比较。你可以通过包含前导点来允许跨子域请求。例如，`CSRF_COOKIE_DOMAIN = '.example.com'` 将允许来自 `www.example.com` 和 `api.example.com` 的 POST 请求。如果未设置该项，则 referer 必须与 HTTP `Host` 响应头匹配。

   要把可接受的 referer 扩展到当前主机或 cookie 域之外，可以使用 [`CSRF_TRUSTED_ORIGINS`](../settings/index.md#std-setting-CSRF_TRUSTED_ORIGINS) 设置。

这确保了只有源自受信任域的表单才能用来回传 POST 数据。

它有意忽略 GET 请求（以及 [**RFC 9110 第 9.2.1 节**](https://datatracker.ietf.org/doc/html/rfc9110.html#section-9.2.1)定义为“安全”的其它请求）。这些请求绝不应带有任何可能有危险的副作用，因此用 GET 请求发起的 CSRF 攻击应当是无害的。[**RFC 9110 第 9.2.1 节**](https://datatracker.ietf.org/doc/html/rfc9110.html#section-9.2.1)把 POST、PUT 和 DELETE 定义为“不安全”，为了最大程度的防护，其它所有方法也被视为不安全。

CSRF 防护无法防御中间人攻击，因此请使用 [HTTPS](../../topics/security/index.md#security-recommendation-ssl) 配合 [HTTP 严格传输安全](../middleware/index.md#http-strict-transport-security)。它还假定你已经[校验了 HOST 响应头](../../topics/security/index.md#host-headers-virtual-hosting)，并且你的站点上不存在任何[跨站脚本漏洞](../../topics/security/index.md#cross-site-scripting)（因为 XSS 漏洞已经能让攻击者做到 CSRF 漏洞所允许的一切，甚至更糟）。

> **移除 `Referer` 响应头**
>
> 为避免向第三方站点泄露引荐 URL，你可能想在你站点的 `<a>` 标签上[禁用 referer](https://www.w3.org/TR/referrer-policy/#referrer-policy-delivery)。例如，你可以使用 `<meta name="referrer" content="no-referrer">` 标签，或包含 `Referrer-Policy: no-referrer` 响应头。由于 CSRF 防护在 HTTPS 请求上执行严格的 referer 检查，这些做法会导致使用“不安全”方法的请求出现 CSRF 失败。对于指向第三方站点的链接，请改用 `<a rel="noreferrer" ...>"` 之类的替代方案。

## 限制

站点内的子域能够为整个域在客户端设置 cookie。通过设置 cookie 并使用相应的 token，子域就能绕过 CSRF 防护。避免这一点的唯一方法是确保子域由受信任的用户控制（或者至少无法设置 cookie）。请注意，即使没有 CSRF，也存在其它漏洞（例如会话固定），使得把子域交给不受信任的第三方是个坏主意，而这些漏洞在当前浏览器下无法轻易修复。

## 工具函数

下面的示例假定你使用的是基于函数的视图。如果你使用的是基于类的视图，可以参考[装饰基于类的视图](../../topics/class-based-views/intro/index.md#id1)。

**csrf_exempt(*view*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/decorators/csrf.py#L50)**

这个装饰器把视图标记为不受中间件所提供的防护的约束。示例：

```python
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def my_view(request):
    return HttpResponse("Hello world")
```

**csrf_protect(*view*)**

为视图提供 [`CsrfViewMiddleware`](../middleware/index.md#django.middleware.csrf.CsrfViewMiddleware) 之防护的装饰器。

用法：

```python
from django.shortcuts import render
from django.views.decorators.csrf import csrf_protect

@csrf_protect
def my_view(request):
    c = {}
    # ...
    return render(request, "a_template.html", c)
```

**requires_csrf_token(*view*)**

通常情况下，如果 `CsrfViewMiddleware.process_view` 或 `csrf_protect` 之类的东西没有运行，[`csrf_token`](../templates/builtins/index.md#std-templatetag-csrf_token) 模板标签就无法工作。可以使用视图装饰器 `requires_csrf_token` 来确保该模板标签能够工作。这个装饰器的工作方式与 `csrf_protect` 类似，但从不拒绝入站请求。

示例：

```python
from django.shortcuts import render
from django.views.decorators.csrf import requires_csrf_token

@requires_csrf_token
def my_view(request):
    c = {}
    # ...
    return render(request, "a_template.html", c)
```

**ensure_csrf_cookie(*view*)**

这个装饰器强制视图发送 CSRF cookie。

## 设置

有若干设置可用于控制 Django 的 CSRF 行为：

- [`CSRF_COOKIE_AGE`](../settings/index.md#std-setting-CSRF_COOKIE_AGE)
- [`CSRF_COOKIE_DOMAIN`](../settings/index.md#std-setting-CSRF_COOKIE_DOMAIN)
- [`CSRF_COOKIE_HTTPONLY`](../settings/index.md#std-setting-CSRF_COOKIE_HTTPONLY)
- [`CSRF_COOKIE_NAME`](../settings/index.md#std-setting-CSRF_COOKIE_NAME)
- [`CSRF_COOKIE_PATH`](../settings/index.md#std-setting-CSRF_COOKIE_PATH)
- [`CSRF_COOKIE_SAMESITE`](../settings/index.md#std-setting-CSRF_COOKIE_SAMESITE)
- [`CSRF_COOKIE_SECURE`](../settings/index.md#std-setting-CSRF_COOKIE_SECURE)
- [`CSRF_FAILURE_VIEW`](../settings/index.md#std-setting-CSRF_FAILURE_VIEW)
- [`CSRF_HEADER_NAME`](../settings/index.md#std-setting-CSRF_HEADER_NAME)
- [`CSRF_TRUSTED_ORIGINS`](../settings/index.md#std-setting-CSRF_TRUSTED_ORIGINS)
- [`CSRF_USE_SESSIONS`](../settings/index.md#std-setting-CSRF_USE_SESSIONS)

## 常见问题

### 提交任意 CSRF token 对（cookie 与 POST 数据）是一种漏洞吗？

不是，这是有意为之的设计。在没有中间人攻击的情况下，攻击者无法把 CSRF token cookie 发送到受害者的浏览器，因此攻击要成功，就必须通过 XSS 或类似手段获取受害者浏览器的 cookie，而那样的话攻击者通常并不需要 CSRF 攻击。

有些安全审计工具会把这一点标记为问题，但如前所述，攻击者无法窃取用户浏览器的 CSRF cookie。用 Firebug、Chrome 开发者工具等“窃取”或修改*你自己的* token 并不是漏洞。

### Django 的 CSRF 防护默认不与会话关联，是个问题吗？

不是，这是有意为之的设计。不把 CSRF 防护与会话关联，使得该防护可以用于 *pastebin* 之类允许匿名用户（他们没有会话）提交的站点。

如果你希望把 CSRF token 存储在用户的会话中，请使用 [`CSRF_USE_SESSIONS`](../settings/index.md#std-setting-CSRF_USE_SESSIONS) 设置。

### 为什么用户登录后可能会遇到 CSRF 验证失败？

出于安全考虑，CSRF token 会在用户每次登录时轮换。任何在登录之前生成的、带有表单的页面都会带有旧的、无效的 CSRF token，需要重新加载。如果用户在登录后使用了后退按钮，或者在另一个浏览器标签页中登录，就可能遇到这种情况。
