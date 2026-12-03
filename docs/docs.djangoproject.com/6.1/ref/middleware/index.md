---
source_url: https://docs.djangoproject.com/en/6.1/ref/middleware/
source_hash: sha256:b0f5d2eb5a2f195013ba3fbc28222141617e1d2f84b11ff72b2d8aa1267bc59e
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 中间件

本文档说明 Django 自带的所有中间件组件。关于如何使用它们以及如何编写你自己的中间件，参见[中间件使用指南](../../topics/http/middleware/index.md)。

## 可用的中间件

### 缓存中间件

**class UpdateCacheMiddleware[[source]](https://github.com/django/django/blob/stable/6.1.x/django/middleware/cache.py#L64)**

**class FetchFromCacheMiddleware[[source]](https://github.com/django/django/blob/stable/6.1.x/django/middleware/cache.py#L147)**

启用站点级缓存。如果启用这些中间件，每个由 Django 驱动的页面都会被缓存，时长由 [`CACHE_MIDDLEWARE_SECONDS`](../settings/index.md#std-setting-CACHE_MIDDLEWARE_SECONDS) 配置决定。参见[缓存文档](../../topics/cache/index.md)。

### “通用”中间件

**class CommonMiddleware[[source]](https://github.com/django/django/blob/stable/6.1.x/django/middleware/common.py#L13)**

**response_redirect_class**

默认为 [`HttpResponsePermanentRedirect`](../request-response/index.md#django.http.HttpResponsePermanentRedirect)。继承 `CommonMiddleware` 并覆盖该属性，以自定义此中间件发出的重定向。

为完美主义者添加了一些便利功能：

- 禁止 [`DISALLOWED_USER_AGENTS`](../settings/index.md#std-setting-DISALLOWED_USER_AGENTS) 配置中列出的用户代理访问，该配置应是一个已编译正则表达式对象的列表。
- 基于 [`APPEND_SLASH`](../settings/index.md#std-setting-APPEND_SLASH) 和 [`PREPEND_WWW`](../settings/index.md#std-setting-PREPEND_WWW) 配置执行 URL 重写。

  如果 [`APPEND_SLASH`](../settings/index.md#std-setting-APPEND_SLASH) 为 `True`，初始 URL 不以斜杠结尾，并且在 URLconf 中找不到它，那么在末尾追加一个斜杠形成新的 URL。如果这个新 URL 在 URLconf 中能找到，Django 就把请求重定向到这个新 URL。否则，初始 URL 按常规处理。

  例如，如果你没有 `foo.com/bar` 的有效 URL 模式，但*确实*有 `foo.com/bar/` 的有效模式，那么 `foo.com/bar` 会被重定向到 `foo.com/bar/`。

  如果 [`PREPEND_WWW`](../settings/index.md#std-setting-PREPEND_WWW) 为 `True`，缺少开头 “www.” 的 URL 会被重定向到带有开头 “www.” 的同一 URL。

  这两个选项都意在规范化 URL。其理念是每个 URL 应该只存在于一个且唯一一个位置。严格来说，URL `foo.com/bar` 与 `foo.com/bar/` 是不同的——搜索引擎索引器会把它们当作两个不同的 URL——所以规范化 URL 是最佳实践。

  如有必要，可以使用 [`no_append_slash()`](../../topics/http/decorators/index.md#django.views.decorators.common.no_append_slash) 装饰器让个别视图不适用 `APPEND_SLASH` 行为：

  ```python
  from django.views.decorators.common import no_append_slash

  @no_append_slash
  def sensitive_fbv(request, *args, **kwargs):
      """View to be excluded from APPEND_SLASH."""
      return HttpResponse()
  ```
- 为非流式响应设置 `Content-Length` 头。

**class BrokenLinkEmailsMiddleware[[source]](https://github.com/django/django/blob/stable/6.1.x/django/middleware/common.py#L120)**

- 向 [`MANAGERS`](../settings/index.md#std-setting-MANAGERS) 发送坏链通知邮件（参见[如何管理错误报告](../../howto/error-reporting/index.md)）。

### GZip 中间件

**class GZipMiddleware[[source]](https://github.com/django/django/blob/stable/6.1.x/django/middleware/gzip.py#L9)**

**max_random_bytes**

默认为 100。继承 `GZipMiddleware` 并覆盖该属性，以更改压缩响应中附带的最大随机字节数。

> **注意**
>
> 安全研究人员发现，当网站使用压缩技术（包括 `GZipMiddleware`）时，站点可能会暴露在多种可能的攻击之下。
>
> 为缓解攻击，Django 实现了一种称为 *Heal The Breach (HTB)* 的技术。它给每个响应添加最多 100 字节（参见 [`max_random_bytes`](#django.middleware.gzip.GZipMiddleware.max_random_bytes)）的随机字节，以降低攻击的有效性。
>
> 更多细节参见 [BREACH 论文（PDF）](https://www.breachattack.com/resources/BREACH%20-%20SSL,%20gone%20in%2030%20seconds.pdf)、[breachattack.com](https://www.breachattack.com/) 以及 [Heal The Breach (HTB) 论文](https://ieeexplore.ieee.org/document/9754554)。

对于支持 GZip 压缩的浏览器（所有现代浏览器），`django.middleware.gzip.GZipMiddleware` 会压缩内容。

此中间件应放在任何需要读写响应体的其他中间件之前，以便压缩在其后进行。

如果满足以下任一条件，它就**不会**压缩内容：

- 内容体长度小于 200 字节。
- 响应已经设置了 `Content-Encoding` 头。
- 请求（浏览器）没有发送包含 `gzip` 的 `Accept-Encoding` 头。

如果响应有 `ETag` 头，ETag 会被改成弱 ETag，以符合 [**RFC 9110 第 8.8.1 节**](https://datatracker.ietf.org/doc/html/rfc9110.html#section-8.8.1)。

你可以使用 [`gzip_page()`](../../topics/http/decorators/index.md#django.views.decorators.gzip.gzip_page) 装饰器对个别视图应用 GZip 压缩。

### 条件 GET 中间件

**class ConditionalGetMiddleware[[source]](https://github.com/django/django/blob/stable/6.1.x/django/middleware/http.py#L6)**

处理条件 GET 操作。如果响应没有 `ETag` 头，中间件会在需要时添加一个。如果响应有 `ETag` 或 `Last-Modified` 头，而请求有 `If-None-Match` 或 `If-Modified-Since`，则响应会被替换为 [`HttpResponseNotModified`](../request-response/index.md#django.http.HttpResponseNotModified)。

你可以使用 [`conditional_page()`](../../topics/http/decorators/index.md#django.views.decorators.http.conditional_page) 装饰器对个别视图处理条件 GET 操作。

### 区域设置中间件

**class LocaleMiddleware[[source]](https://github.com/django/django/blob/stable/6.1.x/django/middleware/locale.py#L10)**

**response_redirect_class**

默认为 [`HttpResponseRedirect`](../request-response/index.md#django.http.HttpResponseRedirect)。继承 `LocaleMiddleware` 并覆盖该属性，以自定义此中间件发出的重定向。

基于请求中的数据启用语言选择。它为每个用户定制内容。参见[国际化文档](../../topics/i18n/translation/index.md)。

### 消息中间件

**class MessageMiddleware[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/messages/middleware.py#L6)**

启用基于 cookie 和会话的消息支持。参见[消息文档](../contrib/messages/index.md)。

### 安全中间件

> **警告**
>
> 如果你的部署环境允许，通常最好让前端 Web 服务器执行 `SecurityMiddleware` 提供的功能。这样，如果有不由 Django 提供的请求（例如静态媒体或用户上传的文件），它们也会获得与对你的 Django 应用的请求相同的保护。

**class SecurityMiddleware[[source]](https://github.com/django/django/blob/stable/6.1.x/django/middleware/security.py#L8)**

`django.middleware.security.SecurityMiddleware` 为请求/响应周期提供了若干安全增强。每一项都可以通过配置独立启用或禁用。

- [`SECURE_CONTENT_TYPE_NOSNIFF`](../settings/index.md#std-setting-SECURE_CONTENT_TYPE_NOSNIFF)
- [`SECURE_CROSS_ORIGIN_OPENER_POLICY`](../settings/index.md#std-setting-SECURE_CROSS_ORIGIN_OPENER_POLICY)
- [`SECURE_HSTS_INCLUDE_SUBDOMAINS`](../settings/index.md#std-setting-SECURE_HSTS_INCLUDE_SUBDOMAINS)
- [`SECURE_HSTS_PRELOAD`](../settings/index.md#std-setting-SECURE_HSTS_PRELOAD)
- [`SECURE_HSTS_SECONDS`](../settings/index.md#std-setting-SECURE_HSTS_SECONDS)
- [`SECURE_REDIRECT_EXEMPT`](../settings/index.md#std-setting-SECURE_REDIRECT_EXEMPT)
- [`SECURE_REFERRER_POLICY`](../settings/index.md#std-setting-SECURE_REFERRER_POLICY)
- [`SECURE_SSL_HOST`](../settings/index.md#std-setting-SECURE_SSL_HOST)
- [`SECURE_SSL_REDIRECT`](../settings/index.md#std-setting-SECURE_SSL_REDIRECT)

#### HTTP 严格传输安全

对于只应通过 HTTPS 访问的站点，你可以通过设置[“Strict-Transport-Security”头](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Strict-Transport-Security)，指示现代浏览器在给定时间内拒绝通过不安全的连接连接到你的域名。这会减少你受某些剥离 SSL 的中间人（MITM）攻击影响的风险。

如果你把 [`SECURE_HSTS_SECONDS`](../settings/index.md#std-setting-SECURE_HSTS_SECONDS) 配置设为非零整数值，`SecurityMiddleware` 会为你在所有 HTTPS 响应上设置此头。

启用 HSTS 时，最好先使用较小的值进行测试，例如 [`SECURE_HSTS_SECONDS = 3600`](../settings/index.md#std-setting-SECURE_HSTS_SECONDS) 表示一小时。每当 Web 浏览器看到你站点的 HSTS 头，它都会在给定时间段内拒绝与你的域名进行非安全（使用 HTTP）的通信。一旦你确认站点上所有资源都是安全提供的（即 HSTS 没有破坏任何东西），最好增大这个值，以便不常访问的访客也能受到保护（31536000 秒，即 1 年，很常见）。

此外，如果你把 [`SECURE_HSTS_INCLUDE_SUBDOMAINS`](../settings/index.md#std-setting-SECURE_HSTS_INCLUDE_SUBDOMAINS) 配置设为 `True`，`SecurityMiddleware` 会把 `includeSubDomains` 指令添加到 `Strict-Transport-Security` 头。推荐这样做（前提是所有子域都只通过 HTTPS 提供），否则你的站点仍可能因与某个子域的不安全连接而存在漏洞。

如果你希望把你的站点提交到[浏览器预加载列表](https://hstspreload.org/)，请把 [`SECURE_HSTS_PRELOAD`](../settings/index.md#std-setting-SECURE_HSTS_PRELOAD) 配置设为 `True`。这会把 `preload` 指令追加到 `Strict-Transport-Security` 头。

> **警告**
>
> HSTS 策略适用于你的整个域名，而不只是你设置该头的那条响应的 URL。因此，只有当你整个域名都只通过 HTTPS 提供时，才应使用它。
>
> 正确遵循 HSTS 头的浏览器会拒绝让用户绕过警告去连接证书已过期、自签名或其他无效 SSL 证书的站点。如果你使用 HSTS，请确保你的证书状态良好并能一直保持良好！

> **注意**
>
> 如果你部署在负载均衡器或反向代理服务器后面，而 `Strict-Transport-Security` 头没有被添加到响应中，这可能是因为 Django 没有意识到它处在安全连接上；你可能需要设置 [`SECURE_PROXY_SSL_HEADER`](../settings/index.md#std-setting-SECURE_PROXY_SSL_HEADER) 配置。

#### 来源策略

浏览器使用 [Referer 头](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Referer)作为一种向站点发送用户如何到达该站点的信息的方式。当用户点击链接时，浏览器会发送链接页面的完整 URL 作为来源（referrer）。虽然这在某些用途上有用——比如弄清谁在链接到你的站点——但它也会带来隐私顾虑，因为会告知一个站点用户正在访问另一个站点。

有些浏览器能够接受关于在用户点击链接时是否应发送 HTTP `Referer` 头的提示；这个提示通过 [Referrer-Policy 头](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Referrer-Policy)提供。此头可以向浏览器建议三种行为之一：

- 完整 URL：在 `Referer` 头中发送整个 URL。例如，如果用户正在访问 `https://example.com/page.html`，`Referer` 头会包含 `"https://example.com/page.html"`。
- 仅来源：只在来源中发送“来源（origin）”。来源由协议、主机和（可选的）端口号组成。例如，如果用户正在访问 `https://example.com/page.html`，来源会是 `https://example.com/`。
- 无来源：完全不发送 `Referer` 头。

此头可以告诉浏览器留意两类条件：

- 同源与跨源：从 `https://example.com/1.html` 到 `https://example.com/2.html` 的链接是同源的。从 `https://example.com/page.html` 到 `https://not.example.com/page.html` 的链接是跨源的。
- 协议降级：如果包含链接的页面通过 HTTPS 提供，而被链接的页面不是通过 HTTPS 提供，就发生了降级。

> **警告**
>
> 当你的站点通过 HTTPS 提供时，[Django 的 CSRF 保护系统](../csrf/index.md#how-csrf-works)要求存在 `Referer` 头，因此完全禁用 `Referer` 头会干扰 CSRF 保护。要在保持 CSRF 保护的同时获得禁用 `Referer` 头的大部分好处，可以考虑只启用同源来源。

`SecurityMiddleware` 可以基于 [`SECURE_REFERRER_POLICY`](../settings/index.md#std-setting-SECURE_REFERRER_POLICY) 配置为你设置 `Referrer-Policy` 头（注意拼写：当用户点击链接时浏览器发送的是 `Referer` 头，但指示浏览器是否发送它的那个头拼作 `Referrer-Policy`）。此配置的有效值是：

**`no-referrer`**

指示浏览器对在此站点上点击的链接不发送任何来源。

**`no-referrer-when-downgrade`**

指示浏览器发送完整 URL 作为来源，但仅在未发生协议降级时这样做。

**`origin`**

指示浏览器只发送来源（origin），而不是完整 URL，作为来源信息。

**`origin-when-cross-origin`**

指示浏览器对同源链接发送完整 URL 作为来源，对跨源链接只发送来源（origin）。

**`same-origin`**

指示浏览器发送完整 URL，但仅对同源链接这样做。跨源链接不会发送任何来源。

**`strict-origin`**

指示浏览器只发送来源（origin）而不是完整 URL，并在发生协议降级时不发送任何来源。

**`strict-origin-when-cross-origin`**

指示浏览器在链接为同源且未发生协议降级时发送完整 URL；在链接为跨源且未发生协议降级时只发送来源（origin）；在发生协议降级时不发送任何来源。

**`unsafe-url`**

指示浏览器总是发送完整 URL 作为来源。

> **未知的策略值**
>
> 当用户代理[不认识](https://w3c.github.io/webappsec-referrer-policy/#unknown-policy-values)某个策略值时，可以指定多个策略值来提供回退。最靠后的、能被理解的值优先。为支持这一点，[`SECURE_REFERRER_POLICY`](../settings/index.md#std-setting-SECURE_REFERRER_POLICY) 可以接受可迭代对象或以逗号分隔的字符串。

#### 跨源打开者策略

有些浏览器能够根据 [Cross-Origin-Opener Policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Cross-Origin-Opener-Policy)（COOP）头的值，把顶层窗口放到独立的浏览上下文组中，从而将其与其他文档隔离。如果以这种方式隔离的文档打开一个跨源弹出窗口，该弹出窗口的 `window.opener` 属性会是 `null`。使用 COOP 隔离窗口是一种针对跨源攻击的纵深防御保护，尤其是像 Spectre 这类允许把加载到共享浏览上下文中的数据窃取出去的攻击。

`SecurityMiddleware` 可以基于 [`SECURE_CROSS_ORIGIN_OPENER_POLICY`](../settings/index.md#std-setting-SECURE_CROSS_ORIGIN_OPENER_POLICY) 配置为你设置 `Cross-Origin-Opener-Policy` 头。此配置的有效值是：

**`same-origin`**

把浏览上下文专属于同源文档。跨源文档不会加载到同一个浏览上下文中。这是默认值，也是最安全的选项。

**`same-origin-allow-popups`**

把浏览上下文限定为同源文档，或那些没有设置 COOP、或把 COOP 设为 `unsafe-none` 以选择退出隔离的文档。

**`unsafe-none`**

允许把该文档添加到其打开者的浏览上下文组，除非打开者自身的 COOP 为 `same-origin` 或 `same-origin-allow-popups`。

#### `X-Content-Type-Options: nosniff`

有些浏览器会尝试猜测它们所获取资源的内容类型，从而覆盖 `Content-Type` 头。虽然这有助于显示服务器配置不当的站点，但也可能带来安全风险。

如果你的站点提供用户上传的文件，恶意用户可以上传一个精心构造的文件，当你认为它是无害内容时，浏览器却把它解释为 HTML 或 JavaScript。

要防止浏览器猜测内容类型并强制它始终使用 `Content-Type` 头中提供的类型，你可以传入 [X-Content-Type-Options: nosniff](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/X-Content-Type-Options) 头。如果 [`SECURE_CONTENT_TYPE_NOSNIFF`](../settings/index.md#std-setting-SECURE_CONTENT_TYPE_NOSNIFF) 配置为 `True`，`SecurityMiddleware` 会对所有响应这样做。

注意，在大多数 Django 不参与提供用户上传文件的部署环境中，这个配置帮不上你。例如，如果你的 [`MEDIA_URL`](../settings/index.md#std-setting-MEDIA_URL) 由前端 Web 服务器（nginx、Apache 等）直接提供，那么你会想在那里设置此头。另一方面，如果你使用 Django 做类似“要求授权才能下载文件”的事情，而且无法用 Web 服务器设置该头，那么这个配置就会有用。

#### SSL 重定向

如果你的站点同时提供 HTTP 和 HTTPS 连接，大多数用户默认会使用不安全的连接。为了获得最佳安全性，你应把所有 HTTP 连接重定向到 HTTPS。

如果你把 [`SECURE_SSL_REDIRECT`](../settings/index.md#std-setting-SECURE_SSL_REDIRECT) 配置设为 True，`SecurityMiddleware` 会永久（HTTP 301）把所有 HTTP 连接重定向到 HTTPS。

> **注意**
>
> 出于性能原因，最好在 Django 之外、在前端负载均衡器或反向代理服务器（例如 [nginx](https://nginx.org/)）上做这些重定向。[`SECURE_SSL_REDIRECT`](../settings/index.md#std-setting-SECURE_SSL_REDIRECT) 是为那些没有这种选项的部署环境准备的。

如果 [`SECURE_SSL_HOST`](../settings/index.md#std-setting-SECURE_SSL_HOST) 配置有值，所有重定向都会发往该主机，而不是原来请求的主机。

如果你的站点上有少数页面应可通过 HTTP 访问、不应被重定向到 HTTPS，你可以在 [`SECURE_REDIRECT_EXEMPT`](../settings/index.md#std-setting-SECURE_REDIRECT_EXEMPT) 配置中列出匹配这些 URL 的正则表达式。

> **注意**
>
> 如果你部署在负载均衡器或反向代理服务器后面，而 Django 似乎无法判断某个请求实际上已经是安全的，你可能需要设置 [`SECURE_PROXY_SSL_HEADER`](../settings/index.md#std-setting-SECURE_PROXY_SSL_HEADER) 配置。

### 会话中间件

**class SessionMiddleware[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/sessions/middleware.py#L12)**

启用会话支持。参见[会话文档](../../topics/http/sessions/index.md)。

### 站点中间件

**class CurrentSiteMiddleware[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/sites/middleware.py#L6)**

向每个传入的 `HttpRequest` 对象添加表示当前站点的 `site` 属性。参见[站点文档](../contrib/sites/index.md#site-middleware)。

### 认证中间件

**class AuthenticationMiddleware[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/middleware.py#L29)**

向每个传入的 `HttpRequest` 对象添加表示当前登录用户的 `user` 属性。参见 [Web 请求中的认证](../../topics/auth/default/index.md#auth-web-requests)。

**class LoginRequiredMiddleware[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/middleware.py#L43)**

继承该中间件并覆盖以下属性和方法，以自定义对未认证请求的行为。

**redirect_field_name**

默认为 `"next"`。

**get_login_url()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/middleware.py#L61)**

返回未认证请求将被重定向到的 URL。该结果是 [`login_required()`](../../topics/auth/default/index.md#django.contrib.auth.decorators.login_required) 装饰器上设置的 `login_url`（如果不是 `None`），或 [`settings.LOGIN_URL`](../settings/index.md#std-setting-LOGIN_URL)。

**get_redirect_field_name()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/middleware.py#L71)**

返回查询参数的名称，该参数包含用户成功登录后应被重定向到的 URL。该结果是 [`login_required()`](../../topics/auth/default/index.md#django.contrib.auth.decorators.login_required) 装饰器上设置的 `redirect_field_name`（如果不是 `None`），或 [`redirect_field_name`](#django.contrib.auth.middleware.LoginRequiredMiddleware.redirect_field_name)。如果返回 `None`，则不会添加查询参数。

把所有未认证请求重定向到登录页，除了用 [`login_not_required()`](../../topics/auth/default/index.md#django.contrib.auth.decorators.login_not_required) 排除的视图。登录页默认是 [`settings.LOGIN_URL`](../settings/index.md#std-setting-LOGIN_URL)，但可以自定义。

通过把此中间件添加到 [`MIDDLEWARE`](../settings/index.md#std-setting-MIDDLEWARE) 配置中、并放在 [`AuthenticationMiddleware`](#django.contrib.auth.middleware.AuthenticationMiddleware) **之后**来启用它：

```python
MIDDLEWARE = [
    "...",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.auth.middleware.LoginRequiredMiddleware",
    "...",
]
```

使用 [`login_not_required()`](../../topics/auth/default/index.md#django.contrib.auth.decorators.login_not_required) 让某个视图公开，允许未认证请求。例如：

```python
from django.contrib.auth.decorators import login_not_required

@login_not_required
def contact_us(request): ...
```

用 [`login_required()`](../../topics/auth/default/index.md#django.contrib.auth.decorators.login_required) 装饰器分别设置 `login_url` 或 `redirect_field_name`，为已认证视图自定义登录 URL 或字段名。例如：

```python
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.views.generic import View

@login_required(login_url="/books/login/", redirect_field_name="redirect_to")
def book_dashboard(request): ...

@method_decorator(
    login_required(login_url="/books/login/", redirect_field_name="redirect_to"),
    name="dispatch",
)
class BookMetrics(View):
    pass
```

> **确保你的登录视图本身不要求登录。**
>
> 为防止无限重定向，请确保你已[允许对登录视图的未认证请求](../../topics/auth/default/index.md#disable-login-required-middleware-for-views)。

**class RemoteUserMiddleware[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/middleware.py#L93)**

用于利用 Web 服务器提供的认证的中间件。使用细节（包括安全方面的考虑）参见[如何使用 REMOTE_USER 认证](../../howto/auth-remote-user/index.md)。

**class PersistentRemoteUserMiddleware[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/middleware.py#L281)**

用于利用 Web 服务器提供的认证的中间件，仅在登录页上启用。使用细节（包括安全方面的考虑）参见[仅在登录页上使用 REMOTE_USER](../../howto/auth-remote-user/index.md#persistent-remote-user-middleware-howto)。

### CSRF 保护中间件

**class CsrfViewMiddleware[[source]](https://github.com/django/django/blob/stable/6.1.x/django/middleware/csrf.py#L165)**

通过给 POST 表单添加隐藏表单字段并检查请求中是否带有正确值，添加对跨站请求伪造的防护。参见[跨站请求伪造防护文档](../csrf/index.md)。

你可以使用 [`csrf_protect()`](../csrf/index.md#django.views.decorators.csrf.csrf_protect) 装饰器为个别视图添加跨站请求伪造防护。

### `X-Frame-Options` 中间件

**class XFrameOptionsMiddleware[[source]](https://github.com/django/django/blob/stable/6.1.x/django/middleware/clickjacking.py#L12)**

简单的[通过 X-Frame-Options 头实现的点击劫持防护](../clickjacking/index.md)。

### 内容安全策略中间件

**class ContentSecurityPolicyMiddleware[[source]](https://github.com/django/django/blob/stable/6.1.x/django/middleware/csp.py#L10)**

Django 6.0 中的新功能。

添加对内容安全策略（Content Security Policy，CSP）的支持，它通过控制浏览器中可以加载的内容来源，帮助缓解跨站脚本（XSS）和数据注入攻击等风险。关于配置策略的细节，参见[概览](../csp/index.md#csp-overview)文档。

根据可用的配置，此中间件会在响应上设置以下头：

- `Content-Security-Policy`，基于 [`SECURE_CSP`](../settings/index.md#std-setting-SECURE_CSP)。
- `Content-Security-Policy-Report-Only`，基于 [`SECURE_CSP_REPORT_ONLY`](../settings/index.md#std-setting-SECURE_CSP_REPORT_ONLY)。

## 中间件顺序

以下是关于各种 Django 中间件类顺序的一些提示：

1. [`SecurityMiddleware`](#django.middleware.security.SecurityMiddleware)

   如果你要开启 SSL 重定向，它应位于列表顶部附近，这样可以避免经过一堆其他不必要的中间件。
2. [`UpdateCacheMiddleware`](#django.middleware.cache.UpdateCacheMiddleware)

   位于那些修改 `Vary` 头的中间件（`SessionMiddleware`、`GZipMiddleware`、`LocaleMiddleware`）之前。
3. [`GZipMiddleware`](#django.middleware.gzip.GZipMiddleware)

   位于任何可能更改或使用响应体的中间件之前。

   位于 `UpdateCacheMiddleware` 之后：会修改 `Vary` 头。
4. [`SessionMiddleware`](#django.contrib.sessions.middleware.SessionMiddleware)

   如果你使用 [`CSRF_USE_SESSIONS`](../settings/index.md#std-setting-CSRF_USE_SESSIONS)，它应位于任何可能抛出异常以触发错误视图（例如 [`PermissionDenied`](../exceptions/index.md#django.core.exceptions.PermissionDenied)）的中间件之前。

   位于 `UpdateCacheMiddleware` 之后：会修改 `Vary` 头。
5. [`ConditionalGetMiddleware`](#django.middleware.http.ConditionalGetMiddleware)

   位于任何可能更改响应的中间件之前（它会设置 `ETag` 头）。

   位于 `GZipMiddleware` 之后，这样它就不会为 gzip 压缩后的内容计算 `ETag` 头。
6. [`LocaleMiddleware`](#django.middleware.locale.LocaleMiddleware)

   最靠前的几个之一，位于 `SessionMiddleware`（使用会话数据）和 `UpdateCacheMiddleware`（修改 `Vary` 头）之后。
7. [`CommonMiddleware`](#django.middleware.common.CommonMiddleware)

   位于任何可能更改响应的中间件之前（它会设置 `Content-Length` 头）。出现在 `CommonMiddleware` 之前并且会更改响应的中间件必须重置 `Content-Length`。

   靠近顶部：当 [`APPEND_SLASH`](../settings/index.md#std-setting-APPEND_SLASH) 或 [`PREPEND_WWW`](../settings/index.md#std-setting-PREPEND_WWW) 设为 `True` 时，它会执行重定向。

   如果你使用 [`CSRF_USE_SESSIONS`](../settings/index.md#std-setting-CSRF_USE_SESSIONS)，它应位于 `SessionMiddleware` 之后。
8. [`CsrfViewMiddleware`](#django.middleware.csrf.CsrfViewMiddleware)

   位于任何假定 CSRF 攻击已被处理的视图中间件之前。

   位于 [`RemoteUserMiddleware`](#django.contrib.auth.middleware.RemoteUserMiddleware) 之前，或位于任何其他可能在向下调用中间件链之前执行登录、从而轮换 CSRF 令牌的认证中间件之前。

   如果你使用 [`CSRF_USE_SESSIONS`](../settings/index.md#std-setting-CSRF_USE_SESSIONS)，它应位于 `SessionMiddleware` 之后。
9. [`AuthenticationMiddleware`](#django.contrib.auth.middleware.AuthenticationMiddleware)

   位于 `SessionMiddleware` 之后：使用会话存储。
10. [`LoginRequiredMiddleware`](#django.contrib.auth.middleware.LoginRequiredMiddleware)

    位于 `AuthenticationMiddleware` 之后：使用 user 对象。
11. [`MessageMiddleware`](#django.contrib.messages.middleware.MessageMiddleware)

    位于 `SessionMiddleware` 之后：可以使用基于会话的存储。
12. [`FetchFromCacheMiddleware`](#django.middleware.cache.FetchFromCacheMiddleware)

    位于任何修改 `Vary` 头的中间件之后：该头用于为缓存哈希键选取值。
13. [`ContentSecurityPolicyMiddleware`](#django.middleware.csp.ContentSecurityPolicyMiddleware)

    可以放在靠近底部的位置，但由于 [csp_nonce](../csp/index.md#csp-nonce) 是惰性生成的，请确保任何访问它的中间件都排在其后，这样 nonce 会在此中间件构建响应头之前生成。
14. [`FlatpageFallbackMiddleware`](../contrib/flatpages/index.md#django.contrib.flatpages.middleware.FlatpageFallbackMiddleware)

    应靠近底部，因为它是最后兜底类型的中间件。
15. [`RedirectFallbackMiddleware`](../contrib/redirects/index.md#django.contrib.redirects.middleware.RedirectFallbackMiddleware)

    应靠近底部，因为它是最后兜底类型的中间件。
