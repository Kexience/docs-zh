---
source_url: https://docs.djangoproject.com/en/6.1/howto/csp/
source_hash: sha256:5b297ef3aa6ccb7d4702bd5e21db73a907b243e630b003c453e8f5ce72b4d3b3
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 如何使用 Django 的内容安全策略

## 基本配置

要在 Django 项目中启用内容安全策略（Content Security Policy，CSP）：

1. 把 CSP 中间件添加到 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 配置中：

   ```python
   MIDDLEWARE = [
       # ...
       "django.middleware.csp.ContentSecurityPolicyMiddleware",
       # ...
   ]
   ```
2. 使用 [`SECURE_CSP`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECURE_CSP) 或 [`SECURE_CSP_REPORT_ONLY`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECURE_CSP_REPORT_ONLY)（或两者）在 `settings.py` 中配置 CSP 策略。[CSP 配置文档](https://docs.djangoproject.com/en/6.1/ref/csp/#csp-settings)详细说明了这两者的区别：

   ```python
   from django.utils.csp import CSP

   # To enforce a CSP policy:
   SECURE_CSP = {
       "default-src": [CSP.SELF],
       # Add more directives to be enforced.
   }

   # Or for report-only mode:
   SECURE_CSP_REPORT_ONLY = {
       "default-src": [CSP.SELF],
       # Add more directives as needed.
       "report-uri": "/path/to/reports-endpoint/",
   }
   ```

## nonce 配置

要在 CSP 策略中使用 nonce，除基本配置之外，还需要：

1. 在 CSP 配置中包含 [`NONCE`](https://docs.djangoproject.com/en/6.1/ref/csp/#django.utils.csp.CSP.NONCE) 占位符值。这仅适用于 `script-src` 或 `style-src` 指令：

   ```python
   from django.utils.csp import CSP

   SECURE_CSP = {
       "default-src": [CSP.SELF],
       # Allow self-hosted scripts and script tags with matching `nonce` attr.
       "script-src": [CSP.SELF, CSP.NONCE],
       # Example of the less secure 'unsafe-inline' option.
       "style-src": [CSP.SELF, CSP.UNSAFE_INLINE],
   }
   ```
2. 把 [`csp()`](https://docs.djangoproject.com/en/6.1/ref/templates/api/#django.template.context_processors.csp) 上下文处理器添加到 [`TEMPLATES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES) 配置中。这样生成的 nonce 值就可以在 Django 模板中通过 `csp_nonce` 上下文变量使用：

   ```python
   TEMPLATES = [
       {
           "BACKEND": "django.template.backends.django.DjangoTemplates",
           "OPTIONS": {
               "context_processors": [
                   # ...
                   "django.template.context_processors.csp",
               ],
           },
       },
   ]
   ```
3. 在模板中，把 nonce 添加到需要它的元素上：

   对于内联的 `<style>` 或 `<script>` 标签，直接使用 `csp_nonce` 上下文变量：

   ```html+django
   <style nonce="{{ csp_nonce }}">
     /* These inline styles will be allowed. */
   </style>

   <script nonce="{{ csp_nonce }}">
     // This inline JavaScript will be allowed.
   </script>
   ```

   对于外部的 `<script src="...">` 和 `<link rel="stylesheet">` 元素，使用 [`csp_nonce_attr`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-csp_nonce_attr) 模板标签：

   ```html+django
   <script src="/path/to/script.js" {% csp_nonce_attr %}></script>
   <link rel="stylesheet" href="/path/to/style.css" {% csp_nonce_attr %}>
   ```

   若要用 nonce 渲染 [`Media`](../../topics/forms/media/index.md#django.forms.Media) 对象的资源并为每个元素应用 nonce，请把该对象传给 [`csp_nonce_attr`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-csp_nonce_attr) 标签：

   ```html+django
   {% csp_nonce_attr form.media %}
   ```

   Django 6.1 中的变更：

   添加了 [`csp_nonce_attr`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-csp_nonce_attr) 模板标签，其中包括对渲染 [`Media`](../../topics/forms/media/index.md#django.forms.Media) 对象的支持。

> **缓存与 nonce 复用**
>
> 当模板中使用了 nonce 时，[`ContentSecurityPolicyMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.middleware.csp.ContentSecurityPolicyMiddleware) 会自动生成唯一的 nonce，并把相应的 `nonce-<value>` 源表达式插入 `Content-Security-Policy`（或 `Content-Security-Policy-Report-Only`）响应头部。
>
> 为确保行为正确，请确保 HTML 与头部都在同一个请求中生成，而不是从缓存中提供。有关实现细节和重要的缓存注意事项，请参阅 [nonce 使用](https://docs.djangoproject.com/en/6.1/ref/csp/#csp-nonce)的参考文档。
