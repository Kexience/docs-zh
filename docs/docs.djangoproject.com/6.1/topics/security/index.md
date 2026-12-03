---
source_url: https://docs.djangoproject.com/en/6.1/topics/security/
source_hash: sha256:3e7039d6c879173c92e547a73f6dd34b5fcf2c8435df2a65de2574814db471ff
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# Django 中的安全性

本文概述 Django 的安全特性。其中包括保护由 Django 驱动的站点的建议。

> **真实世界的安全**
>
> Django 的 Web 安全实现是以真实世界应用的安全性为出发点设计的。Django 是一个通用 Web 应用框架，其默认值也反映了这一点——它们不会是每一种特定情况下的最佳解决方案。特殊情况值得针对其需求给予特别关注。
>
> Web 安全需要多层防护的方法。仅仅保护单个攻击向量并不能让站点整体安全，单个看似薄弱之处也未必就会危及整个站点。在评估安全审计中的各个要点时，尤其要牢记这一点。

## 始终净化用户输入

Web 应用安全的黄金法则是绝不要信任用户控制的数据。因此，所有用户输入在你的应用中使用之前都应被净化。在 Django 中校验用户输入的细节请参见 [表单文档](../forms/index.md)。

## 跨站脚本（XSS）防护

在跨站脚本攻击中，以客户端脚本形式出现的恶意代码被注入到另一个用户的 Web 浏览器中，并在那里被执行。

这通常通过以下方式实现：

- 把恶意脚本存储在数据库中，之后它会被取出并呈现在其他用户的浏览器中，或者
- 诱使用户点击一个链接，从而导致攻击者的 JavaScript 被用户浏览器执行。

跨站脚本攻击可以来自任何不可信的数据源，包括 cookie 或 Web 服务，只要这些数据在发布到页面之前没有得到充分的净化。

Django 模板通过 [自动转义有风险的字符](https://docs.djangoproject.com/en/6.1/ref/templates/language/#automatic-html-escaping)（也就是说，那些可能被浏览器*解释*而产生恶意效果的 HTML 字符，反而会被安全地*显示*出来）来为大多数跨站脚本攻击提供防护。

不过，应当理解这种保护的程度及其局限。

开发者的意图与浏览器解释 HTML 的方式之间的歧义，可能使客户端面临非预期的代码执行。假设开发者创建了：

```text
<style class={{ var }}>...</style>
```

其中 `var` 预期包含类似 `'class1'` 的内容。但如果 `var` 被设为 `'class1 onmouseover=javascript:func()'`，那么由于浏览器解释这段不完美 HTML 的方式存在差异，就可能导致未经授权的 JavaScript 执行。

显式的模板设计——不让变量来提供引号：

```html+django
<style class="{{ var }}">...</style>
```

就能消除这种可能性。

在使用自定义模板标签的 `is_safe` 属性、[`safe`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatefilter-safe) 模板标签、[`mark_safe`](https://docs.djangoproject.com/en/6.1/ref/utils/#module-django.utils.safestring) 以及关闭自动转义时，格外小心也很重要。

Django 内置的转义旨在保护 HTML 输出。如果你使用模板系统输出 HTML 之外的内容，那么需要转义的字符和字符串可能完全不同。

此外，在把 HTML 存储到数据库时要非常小心，尤其是当这些 HTML 会被取出并显示时。除非保证该 HTML 来自可信来源——用户输入*不是*可信来源——否则存储的 HTML 都应被检查并净化，最好在输入和输出时都做。

## 跨站请求伪造（CSRF）防护

CSRF 攻击使恶意用户能够在另一个用户不知情或未同意的情况下，使用该用户的凭证执行操作。

Django 对大多数类型的 CSRF 攻击都有内置防护，前提是你在适当的地方 [启用并使用了它](https://docs.djangoproject.com/en/6.1/howto/csrf/#using-csrf)。不过，与任何缓解技术一样，它也有局限。例如，可以全局地或针对特定视图禁用 CSRF 模块。你只应在清楚自己在做什么的情况下这样做。如果你的站点有不受你控制的子域，还有其他 [局限](https://docs.djangoproject.com/en/6.1/ref/csrf/#csrf-limitations)。

[CSRF 防护的工作原理](https://docs.djangoproject.com/en/6.1/ref/csrf/#how-csrf-works) 是检查每个 POST 请求中的密钥。这确保恶意用户无法把表单 POST “重放”到你的网站，并让另一个已登录用户在不知情的情况下提交该表单。恶意用户必须知道这个密钥，而它是用户特定的（使用 cookie）。

当以 [HTTPS](#security-recommendation-ssl) 部署时，`CsrfViewMiddleware` 会检查 HTTP referer 头是否被设置为同一来源（包括子域和端口）上的 URL。由于 HTTPS 提供了额外的安全性，务必确保在可用的地方让连接使用 HTTPS，方法是转发不安全的连接请求，并为受支持的浏览器使用 HSTS。

除非绝对必要，否则要非常小心用 `csrf_exempt` 装饰器标记视图。

## SQL 注入防护

SQL 注入是一种攻击类型，恶意用户能够对数据库执行任意 SQL 代码。这可能导致记录被删除或数据泄露。

Django 的查询集通过使用查询参数化构造查询，从而免受 SQL 注入攻击。查询的 SQL 代码与查询的参数分开定义。由于参数可能由用户提供、因而并不安全，它们会被底层数据库驱动转义。

Django 也赋予开发者编写 [原始查询](../db/sql/index.md#executing-raw-queries) 或执行 [自定义 sql](../db/sql/index.md#executing-custom-sql) 的能力。这些能力应谨慎使用，你应始终小心正确地转义用户能够控制的任何参数。此外，在使用 [`extra()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.extra) 和 [`RawSQL`](https://docs.djangoproject.com/en/6.1/ref/models/expressions/#django.db.models.expressions.RawSQL) 时应保持谨慎。

## 点击劫持防护

点击劫持是一种攻击类型，恶意站点把另一个站点包裹在一个框架中。这种攻击可能导致毫无戒心的用户在目标站点上被骗执行非预期的操作。

Django 以 [`X-Frame-Options 中间件`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.middleware.clickjacking.XFrameOptionsMiddleware) 的形式包含 [点击劫持防护](https://docs.djangoproject.com/en/6.1/ref/clickjacking/#clickjacking-prevention)，在受支持的浏览器中，它可以阻止站点被渲染在框架内。可以按视图禁用该防护，也可以配置发送的确切响应头值。

强烈建议任何不需要让页面被第三方站点包裹在框架中的站点使用该中间件，或者只需要对站点的一小部分允许这种包裹的站点也应使用它。

## SSL/HTTPS

出于安全考虑，把站点部署在 HTTPS 之后总是更好的。没有它，恶意网络用户就可能嗅探认证凭证或客户端与服务器之间传输的任何其他信息，在某些情况下——**主动的**网络攻击者——还能篡改任一方发送的数据。

如果你想要 HTTPS 提供的保护，并且已在服务器上启用它，还有一些额外步骤你可能需要做：

- 如有必要，设置 [`SECURE_PROXY_SSL_HEADER`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECURE_PROXY_SSL_HEADER)，确保你已彻底理解其中的警告。不这样做可能导致 CSRF 漏洞，而做错也同样危险！
- 把 [`SECURE_SSL_REDIRECT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECURE_SSL_REDIRECT) 设为 `True`，从而把通过 HTTP 的请求重定向到 HTTPS。

  请注意 [`SECURE_PROXY_SSL_HEADER`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECURE_PROXY_SSL_HEADER) 下的注意事项。对于反向代理的情况，配置主 Web 服务器来做 HTTPS 重定向可能更简单或更安全。
- 使用“安全”cookie。

  如果浏览器最初通过 HTTP 连接（这是大多数浏览器的默认行为），现有的 cookie 就可能泄露。出于这个原因，你应把 [`SESSION_COOKIE_SECURE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_COOKIE_SECURE) 和 [`CSRF_COOKIE_SECURE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CSRF_COOKIE_SECURE) 设置都设为 `True`。这会指示浏览器只通过 HTTPS 连接发送这些 cookie。注意这意味着会话在 HTTP 下将无法工作，而 CSRF 防护会阻止在 HTTP 下接受任何 POST 数据（如果你把所有 HTTP 流量都重定向到 HTTPS，这没什么问题）。
- 使用 [HTTP 严格传输安全](https://docs.djangoproject.com/en/6.1/ref/middleware/#http-strict-transport-security)（HSTS）

  HSTS 是一个 HTTP 头，它告知浏览器将来对某个特定站点的所有连接都应始终使用 HTTPS。结合把通过 HTTP 的请求重定向到 HTTPS，这将确保只要成功建立过一次连接，之后的连接就总能享受 SSL 带来的额外安全性。HSTS 既可以通过 [`SECURE_HSTS_SECONDS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECURE_HSTS_SECONDS)、[`SECURE_HSTS_INCLUDE_SUBDOMAINS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECURE_HSTS_INCLUDE_SUBDOMAINS) 和 [`SECURE_HSTS_PRELOAD`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECURE_HSTS_PRELOAD) 来配置，也可以在 Web 服务器上配置。

## Host 头校验

在某些情况下，Django 会使用客户端提供的 `Host` 头来构造 URL。虽然这些值会被净化以防止跨站脚本攻击，但伪造的 `Host` 值可用于跨站请求伪造、缓存污染攻击，以及污染电子邮件中的链接。

因为即便是看起来安全的 Web 服务器配置也容易受到伪造 `Host` 头的影响，Django 会在 [`django.http.HttpRequest.get_host()`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest.get_host) 方法中根据 [`ALLOWED_HOSTS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-ALLOWED_HOSTS) 设置来校验 `Host` 头。

这种校验只通过 [`get_host()`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest.get_host) 生效；如果你的代码直接从 `request.META` 访问 `Host` 头，你就绕过了这层安全防护。

更多细节请参见完整的 [`ALLOWED_HOSTS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-ALLOWED_HOSTS) 文档。

> **警告**
>
> 本文档的早期版本建议配置你的 Web 服务器，以确保它校验传入的 HTTP `Host` 头。虽然这仍是一个建议，但在许多常见的 Web 服务器中，看似会校验 `Host` 头的配置实际上可能并没有这么做。例如，即使 Apache 被配置为从设置了 `ServerName` 的非默认虚拟主机提供你的 Django 站点，仍然可能有 HTTP 请求匹配到这个虚拟主机并提供伪造的 `Host` 头。因此，Django 现在要求你显式设置 [`ALLOWED_HOSTS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-ALLOWED_HOSTS)，而不是依赖 Web 服务器配置。

此外，如果你的配置需要，Django 还要求你显式启用对 `X-Forwarded-Host` 头的支持（通过 [`USE_X_FORWARDED_HOST`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-USE_X_FORWARDED_HOST) 设置）。

## 参照来源策略

浏览器使用 `Referer` 头作为一种向站点发送关于用户如何到达那里的信息的方式。通过设置*参照来源策略*（Referrer Policy），你可以帮助保护用户的隐私，限制在哪些情况下设置 `Referer` 头。详情请参见 [安全中间件参考中的参照来源策略一节](https://docs.djangoproject.com/en/6.1/ref/middleware/#referrer-policy)。

## 跨源打开者策略

跨源打开者策略（COOP）头允许浏览器把顶层窗口与其他文档隔离开，将它们放入不同的上下文组，使它们无法直接与顶层窗口交互。如果某个受 COOP 保护的文档打开了一个跨源弹出窗口，该弹出窗口的 `window.opener` 属性将是 `null`。COOP 可防护跨源攻击。详情请参见 [安全中间件参考中的跨源打开者策略一节](https://docs.djangoproject.com/en/6.1/ref/middleware/#cross-origin-opener-policy)。

## 跨源资源共享（CORS）

跨源资源共享（CORS）控制哪些来源被允许通过浏览器访问你站点的资源。Django 不包含对 CORS 头的内置支持。

> **有社区维护的解决方案！**
>
> Django 拥有活跃的生态系统。[社区生态系统](https://www.djangoproject.com/community/ecosystem/#security-middleware) 页面上列出了 CORS 和中间件解决方案。Django Packages 的 [安全网格](https://djangopackages.org/grids/g/security/) 有更多选择！

## 会话安全

类似于 [CSRF 的局限](https://docs.djangoproject.com/en/6.1/ref/csrf/#csrf-limitations) 要求站点部署成不可信用户无法访问任何子域，[`django.contrib.sessions`](../http/sessions/index.md#module-django.contrib.sessions) 也有局限。详情请参见 [会话主题指南中关于安全的一节](../http/sessions/index.md#topics-session-security)。

## 用户上传的内容

> **注意**
>
> 考虑 [从云服务或 CDN 提供静态文件](https://docs.djangoproject.com/en/6.1/howto/static-files/deployment/#staticfiles-from-cdn)，以避免其中的一些问题。

- 如果你的站点接受文件上传，强烈建议你在 Web 服务器配置中把这些上传限制在合理的大小，以防止拒绝服务（DOS）攻击。在 Apache 中，可以很容易地用 [LimitRequestBody](https://httpd.apache.org/docs/2.4/mod/core.html#limitrequestbody) 指令来设置。你不应仅依赖 [`DATA_UPLOAD_MAX_MEMORY_SIZE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATA_UPLOAD_MAX_MEMORY_SIZE) 或 [`FILE_UPLOAD_MAX_MEMORY_SIZE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-FILE_UPLOAD_MAX_MEMORY_SIZE)。
- 如果你自己提供静态文件，请确保像 Apache 的 `mod_php` 这样会把静态文件当作代码执行的处理器被禁用。你不会希望用户能够通过上传并请求一个特制的文件来执行任意代码。
- 当 Django 的媒体上传处理所处理的媒体以不遵循安全最佳实践的方式被提供时，会带来一些漏洞。具体来说，如果一个 HTML 文件包含有效的 PNG 头，后面跟着恶意 HTML，它就可以作为图片被上传。该文件会通过 Django 用于 [`ImageField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ImageField) 图像处理的库（Pillow）的校验。当这个文件随后显示给用户时，它可能会根据你的 Web 服务器的类型和配置而被当作 HTML 显示。

  在框架层面不存在能够安全校验所有用户上传文件内容的万无一失的技术方案，不过你可以采取一些其他步骤来缓解这些攻击：

  1. 有一类攻击可以通过始终从独立的顶级或二级域名提供用户上传内容来防止。这可以阻止任何被 [同源策略](https://en.wikipedia.org/wiki/Same-origin_policy) 保护（例如跨站脚本）所拦截的漏洞利用。例如，如果你的站点运行在 `example.com` 上，你会希望从类似 `usercontent-example.com` 的地方提供上传内容（[`MEDIA_URL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MEDIA_URL) 设置）。像 `usercontent.example.com` 这样的子域来提供内容*并不*足够。
  2. 在此基础上，应用可以选择为用户上传的文件定义一个允许的文件扩展名列表，并配置 Web 服务器只提供这类文件。

## 表单提交

- 包含文件的表单提交不受 [`DATA_UPLOAD_MAX_MEMORY_SIZE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATA_UPLOAD_MAX_MEMORY_SIZE) 的限制。在 ASGI 下，整个请求可能在执行任何文件大小校验之前就被暂存到磁盘。强烈建议你在 Web 服务器配置中限制请求体的最大大小，以防止拒绝服务（DOS）攻击。

## 内容安全策略

Django 6.0 新增。

内容安全策略（CSP）是一种浏览器安全机制，帮助保护 Web 应用免受诸如跨站脚本（XSS）和其他内容注入攻击之类的威胁。

CSP 允许 Web 应用定义哪些内容来源是可信的，指示浏览器只从那些来源加载、执行或渲染资源。这实际上创建了一个内容来源的允许列表，降低了恶意代码执行的风险。

启用 CSP 的主要好处包括：

1. 通过阻止内联脚本并限制外部脚本加载来缓解 XSS 攻击。
2. 控制可以加载哪些外部资源（例如图片、字体、样式表）。
3. 防止你的站点被非预期地嵌入框架，以防护点击劫持。
4. 把违规报告发送到指定的端点，从而支持监控和调试。

关于配置说明，请参见 [使用 CSP](https://docs.djangoproject.com/en/6.1/howto/csp/#csp-config) 文档；关于指令和设置的细节，请参阅 [CSP 概述](https://docs.djangoproject.com/en/6.1/ref/csp/#csp-overview)。

### 局限与注意事项

尽管 CSP 是一种强大的安全机制，但理解它的局限和影响仍然很重要，特别是在 Django 中使用它时：

- 策略排除的风险：避免把特定路径或响应排除在 CSP 保护之外。由于浏览器的同源策略，一个未受保护的页面上的漏洞（例如允许任意脚本注入的页面）可能被用来攻击受保护的页面。排除*任何*路由都可能显著削弱站点整体的 CSP 保护。
- 性能开销：虽然通常可以忽略，但 CSP 会增加一些处理开销。Nonce 生成会为每个适用的请求涉及安全随机性。对于高流量应用或资源受限的环境，请相应地测量性能影响。
- 浏览器支持：虽然 CSP 第 1 级和第 2 级被广泛支持，但较新的指令（CSP 第 3 级及以上）或复杂的策略行为在不同浏览器中可能有所差异。请在你计划支持的环境中测试你的策略。

尽管有这些局限，CSP 仍然是 Web 应用重要且推荐的一层安全防护。理解它的约束将帮助你设计更有效、更可靠的部署。

## 其他安全主题

虽然 Django 开箱即提供了良好的安全防护，但正确部署你的应用并利用 Web 服务器、操作系统和其他组件的安全防护仍然很重要。

- 确保你的 Python 代码位于 Web 服务器的根目录之外。这将确保你的 Python 代码不会被意外地作为纯文本提供（或被意外执行）。
- 小心处理任何 [用户上传的文件](https://docs.djangoproject.com/en/6.1/ref/models/fields/#file-upload-security)。
- Django 不会对认证用户的请求进行限流。为了防止针对认证系统的暴力破解攻击，你可以考虑部署一个 Django 插件或 Web 服务器模块来对这些请求限流。
- 对你的 [`SECRET_KEY`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECRET_KEY)，以及在使用中的 [`SECRET_KEY_FALLBACKS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECRET_KEY_FALLBACKS) 保密。
- 用防火墙限制你的缓存系统和数据库的可访问性是个好主意。
- 看看开放 Web 应用安全项目（OWASP）的 [十大列表](https://owasp.org/Top10/)，它列出了 Web 应用中一些常见的漏洞。虽然 Django 有工具可以处理其中一些问题，但其他问题必须在你的项目设计中加以考虑。
- Mozilla 讨论了关于 [Web 安全](https://infosec.mozilla.org/guidelines/web_security.html) 的各种主题。他们的页面还包含适用于任何系统的安全原则。
