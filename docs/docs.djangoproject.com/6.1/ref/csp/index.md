---
source_url: https://docs.djangoproject.com/en/6.1/ref/csp/
source_hash: sha256:1f9da73ca0c4e0d1176de62d4dc044a6d37c94d05b190df50956d7b8b3ceebb3
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 内容安全策略

Django 6.0 新增。

内容安全策略（Content Security Policy，CSP）是一项 Web 安全标准，通过限制可以加载内容的来源，帮助防止内容注入攻击。它在全面的[安全策略](../../topics/security/index.md#security-csp)中扮演重要角色。

关于在 Django 项目中的配置说明，参见[使用 CSP](../../howto/csp/index.md#csp-config) 文档。关于 CSP 的 HTTP 指南，参见 [MDN 的 CSP 指南](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP)。

## 概述

[Content-Security-Policy 规范](https://www.w3.org/TR/CSP3/)定义了两个互补的响应头：

- `Content-Security-Policy`：强制执行 CSP 策略，阻止违反所定义指令的内容。
- `Content-Security-Policy-Report-Only`：报告 CSP 违规而不阻止内容，便于进行非侵入式测试。

每个策略由一个或多个指令及其取值组成，它们共同告诉浏览器如何处理特定类型的内容。

启用 [`ContentSecurityPolicyMiddleware`](../middleware/index.md#django.middleware.csp.ContentSecurityPolicyMiddleware) 后，Django 会根据配置的[设置](#csp-settings)自动构建适当的响应头并附加到每个响应上，除非这些响应头已由其他层设置过。

## 设置

[`ContentSecurityPolicyMiddleware`](../middleware/index.md#django.middleware.csp.ContentSecurityPolicyMiddleware) 通过以下设置进行配置：

- [`SECURE_CSP`](../settings/index.md#std-setting-SECURE_CSP)：定义**强制执行的 Content Security Policy**。
- [`SECURE_CSP_REPORT_ONLY`](../settings/index.md#std-setting-SECURE_CSP_REPORT_ONLY)：定义**仅报告模式的 Content Security Policy**。

> **这些设置可以单独使用，也可以一起使用**
>
> - 单独使用 [`SECURE_CSP`](../settings/index.md#std-setting-SECURE_CSP)，强制执行一个已经测试并验证过的策略。
> - 单独使用 [`SECURE_CSP_REPORT_ONLY`](../settings/index.md#std-setting-SECURE_CSP_REPORT_ONLY) 来评估新策略，而不会干扰站点行为。该模式不会阻止违规，只会记录它们。它适用于测试和监控，但对活跃威胁不提供任何防护。
> - *同时*使用两者，以便在试验改动的同时维持一个强制执行的基线。即使对于已经很成熟的策略，持续收集报告也有助于发现回归、意外的行为变化或生产环境中的潜在篡改。

## 策略违规报告

发生 CSP 违规时，浏览器通常会把详细信息记录到开发者控制台，在开发期间提供即时反馈。若还想以编程方式接收这些报告，策略必须包含[报告指令](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy#reporting_directives)（例如 `report-uri`），以指定违规数据应发送到哪里。

Django 支持通过 [`SECURE_CSP_REPORT_ONLY`](../settings/index.md#std-setting-SECURE_CSP_REPORT_ONLY) 设置来配置这些指令，但只有当策略明确包含有效的报告指令时，浏览器才会发出报告。

Django 不提供接收、存储或处理违规报告的内置功能。要收集和分析这些报告，你必须自己实现报告端点，或集成第三方监控服务。

## CSP 常量

Django 提供了预定义常量，表示常见的 CSP 源表达式关键字，例如 `'self'`、`'none'` 和 `'unsafe-inline'`。这些常量用于设置中定义的指令取值。

它们可通过 [`CSP`](#django.utils.csp.CSP) 枚举获得，建议使用它们而不是原始字符串。这有助于避免常见错误，如拼写错误、引号不当或格式不一致，并确保符合 CSP 规范。

**class CSP[[source]](https://github.com/django/django/blob/stable/6.1.x/django/utils/csp.py#L11)**

为常见 CSP 源表达式提供标准化常量的枚举。

**NONE**

表示 `'none'`。阻止为给定指令加载资源。

**REPORT_SAMPLE**

表示 `'report-sample'`。指示浏览器在报告中包含违规代码的样本。注意这可能泄露敏感数据。

**SELF**

表示 `'self'`。允许从同一源（相同的协议、主机和端口）加载资源。

**STRICT_DYNAMIC**

表示 `'strict-dynamic'`。允许执行由受信任脚本（例如带有有效 nonce 或 hash 的脚本）加载的脚本，而无需 `'unsafe-inline'`。

**UNSAFE_EVAL**

表示 `'unsafe-eval'`。允许使用 `eval()` 及类似的 JavaScript 函数。强烈不建议使用。

**UNSAFE_HASHES**

表示 `'unsafe-hashes'`。当内联事件处理器和某些 `javascript:` URI 的内容哈希与策略规则匹配时，允许它们。需要 CSP Level 3+。

**UNSAFE_INLINE**

表示 `'unsafe-inline'`。允许执行内联脚本、样式和 `javascript:` URL。通常不建议使用，尤其是对脚本而言。

**WASM_UNSAFE_EVAL**

表示 `'wasm-unsafe-eval'`。允许编译和执行 WebAssembly 代码，而无需为脚本启用 `'unsafe-eval'`。

**NONCE**

Django 特有的占位值（`"<CSP_NONCE_SENTINEL>"`），用于 `script-src` 或 `style-src` 指令中以启用基于 nonce 的 CSP。运行时会由 [`ContentSecurityPolicyMiddleware`](../middleware/index.md#django.middleware.csp.ContentSecurityPolicyMiddleware) 把这个字符串替换为为每个请求生成的、安全的随机 nonce。详见 [Nonce 的使用](#csp-nonce)中的说明。

## 装饰器

Django 提供了装饰器，可以按视图控制 Content Security Policy 响应头。它们允许为特定视图覆盖或禁用强制执行策略或仅报告策略，在全局设置不够用时提供细粒度控制。应用这些覆盖会完全替换基础 CSP：它们不会与现有规则合并。它们可以与 [`CSP`](#django.utils.csp.CSP) 中定义的常量一起使用。

> **警告**
>
> 在任何页面上削弱或禁用 CSP 策略都可能危及整个站点的安全。由于“同源”策略，攻击者可能利用某个页面上的漏洞来访问站点的其他部分。

**csp_override(*config)(view*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/decorators/csp.py#L31)**

使用与 [`SECURE_CSP`](../settings/index.md#std-setting-SECURE_CSP) 设置相同格式的指令，覆盖被装饰视图的 `Content-Security-Policy` 响应头。

`config` 参数必须是包含所需 CSP 指令的映射。如果 `config` 是空映射（`{}`），则该视图返回的响应不会添加 CSP 强制执行响应头，实际上就是为该视图禁用了 CSP。

示例：

```python
from django.http import HttpResponse
from django.utils.csp import CSP
from django.views.decorators.csp import csp_override

@csp_override(
    {
        "default-src": [CSP.SELF],
        "img-src": [CSP.SELF, "data:"],
    }
)
def my_view(request):
    return HttpResponse("Custom Content-Security-Policy header applied")

@csp_override({})
def my_other_view(request):
    return HttpResponse("No Content-Security-Policy header added")
```

**csp_report_only_override(*config)(view*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/decorators/csp.py#L36)**

使用与 [`SECURE_CSP_REPORT_ONLY`](../settings/index.md#std-setting-SECURE_CSP_REPORT_ONLY) 设置相同格式的指令，覆盖被装饰视图的 `Content-Security-Policy-Report-Only` 响应头。

与 [`csp_override()`](#django.views.decorators.csp.csp_override) 一样，`config` 参数必须是包含所需 CSP 指令的映射。如果 `config` 是空映射（`{}`），则该视图返回的响应不会添加 CSP 仅报告响应头，实际上就是为该视图禁用了仅报告模式的 CSP。

示例：

```python
from django.http import HttpResponse
from django.utils.csp import CSP
from django.views.decorators.csp import csp_report_only_override

@csp_report_only_override(
    {
        "default-src": [CSP.SELF],
        "img-src": [CSP.SELF, "data:"],
        "report-uri": "https://mysite.com/csp-report/",
    }
)
def my_view(request):
    return HttpResponse("Custom Content-Security-Policy-Report-Only header applied")

@csp_report_only_override({})
def my_other_view(request):
    return HttpResponse("No Content-Security-Policy-Report-Only header added")
```

上面的示例假定是基于函数的视图。对于基于类的视图，参见[装饰基于类的视图的指南](../../topics/class-based-views/intro/index.md#id1)。

## Nonce 的使用

CSP nonce（“一次性使用的数字”）是为每个 HTTP 响应生成的唯一随机值。Django 支持使用 nonce 作为安全方式，允许特定的内联 `<script>` 或 `<style>` 元素执行，而无需依赖 `'unsafe-inline'`。

要启用 nonce，需在 [CSP 设置](#csp-settings)的相关指令（例如 `script-src` 或 `style-src`）中包含特殊占位符 [`NONCE`](#django.utils.csp.CSP.NONCE)。当它存在时，[`ContentSecurityPolicyMiddleware`](../middleware/index.md#django.middleware.csp.ContentSecurityPolicyMiddleware) 会生成一个 nonce，并把相应的 `nonce-<value>` 源表达式插入 CSP 响应头。

要在模板中使用这个 nonce，需要启用 [`csp()`](../templates/api/index.md#django.template.context_processors.csp) 上下文处理器。它会向模板上下文添加一个 `csp_nonce` 变量。

Django 6.1 中的变更：

新增了 [`csp_nonce_attr`](../templates/builtins/index.md#std-templatetag-csp_nonce_attr) 模板标签，包括对渲染 [`Media`](../../topics/forms/media/index.md#django.forms.Media) 对象的支持。

对于内联 `<script>` 和 `<style>` 元素，直接使用上下文变量包含 nonce：

```html+django
<script nonce="{{ csp_nonce }}">
  // This inline JavaScript will be allowed.
</script>
```

对于外部 `<script src="...">` 和 `<link rel="stylesheet">` 元素，使用 [`csp_nonce_attr`](../templates/builtins/index.md#std-templatetag-csp_nonce_attr) 模板标签：

```html+django
<script src="/path/to/script.js" {% csp_nonce_attr %}></script>
<link rel="stylesheet" href="/path/to/style.css" {% csp_nonce_attr %}>
```

要用 nonce 渲染 [`Media`](../../topics/forms/media/index.md#django.forms.Media) 对象的资源，请把该对象传给 [`csp_nonce_attr`](../templates/builtins/index.md#std-templatetag-csp_nonce_attr) 模板标签：

```html+django
{% csp_nonce_attr form.media %}
```

浏览器只会执行那些带有 `nonce=<value>` 属性、且该值与 `Content-Security-Policy`（或 `Content-Security-Policy-Report-Only`）响应头中指定的值相匹配的内联元素。该机制提供了对允许运行哪些内联代码的细粒度控制。

如果模板包含 CSP nonce，但策略中没有 [`NONCE`](#django.utils.csp.CSP.NONCE)，那么 HTML 中会包含 nonce 属性，但响应头中会缺少所需的源表达式。这种情况下，浏览器会阻止该内联脚本或样式（对于仅报告模式的配置，则会报告它）。

### Nonce 的生成与缓存

Django 的 nonce 生成是**惰性**的：只有当模板渲染期间访问了 `{{ csp_nonce }}` 时，中间件才会生成 nonce。这样避免了为不使用 nonce 的页面做不必要的工作。

然而，由于 nonce 必须每个请求唯一，使用整页缓存（例如 Django 的缓存中间件、CDN 缓存）时需要格外小心。用先前生成的 nonce 提供缓存的响应，可能导致该 nonce 在不同用户和请求之间被重复使用。虽然这类响应可能看起来仍然正常工作（因为 CSP 响应头中的 nonce 与 HTML 内容中的一致），但重复使用违背了 nonce 的初衷并削弱了安全性。

为确保基于 nonce 的策略持续有效：

- 避免缓存包含 `{{ csp_nonce }}` 或 [`csp_nonce_attr`](../templates/builtins/index.md#std-templatetag-csp_nonce_attr) 的完整响应。
- 如果必须缓存，请使用在每个请求上注入新 nonce 的策略，或者考虑重构应用以完全避免内联脚本和样式。
