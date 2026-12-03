---
source_url: https://docs.djangoproject.com/en/6.1/howto/error-reporting/
source_hash: sha256:c842aa620cd772e96e9568a2da6cee8caa9f7a811cbc84246114ca2bcfe7fcf6
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 如何管理错误报告

当你运行一个公开站点时，你应当始终关闭 [`DEBUG`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEBUG) 配置。这会让服务器运行得快得多，也会防止恶意用户看到错误页面可能泄漏的关于你应用的细节。

然而，把 [`DEBUG`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEBUG) 设为 `False` 运行意味着你永远看不到站点产生的错误——大家反而会看到你的公开错误页面。你需要跟踪部署站点中发生的错误，因此可以配置 Django 生成包含这些错误细节的报告。

## 电子邮件报告

### 服务器错误

当 [`DEBUG`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEBUG) 为 `False` 时，只要你的代码抛出未处理的异常并导致内部服务器错误（严格地说，是任何 HTTP 状态码为 500 或更大的响应），Django 就会向 [`ADMINS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-ADMINS) 配置中列出的用户发送电子邮件。这能让管理员立即收到任何错误通知。[`ADMINS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-ADMINS) 会收到错误描述、完整的 Python 回溯信息，以及导致该错误的 HTTP 请求的细节。

> **注意**
>
> 为了发送电子邮件，Django 需要一些配置来告诉它如何连接你的邮件服务器。至少，你需要指定 [`EMAIL_HOST`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_HOST)，可能还需要 [`EMAIL_HOST_USER`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_HOST_USER) 和 [`EMAIL_HOST_PASSWORD`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_HOST_PASSWORD)，不过根据你邮件服务器的配置，可能还需要其它配置。关于与电子邮件相关的配置的完整列表，请查阅 [Django 配置文档](https://docs.djangoproject.com/en/6.1/ref/settings/)。

默认情况下，Django 会从 `root@localhost` 发送电子邮件。然而，一些邮件提供商拒绝所有来自此地址的邮件。要使用不同的发件人地址，请修改 [`SERVER_EMAIL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SERVER_EMAIL) 配置。

要激活这一行为，请把收件人的电子邮件地址放进 [`ADMINS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-ADMINS) 配置中。

> **参见**
>
> 服务器错误邮件是通过日志框架发送的，所以你可以通过[自定义日志配置](../../topics/logging/index.md)来自定义这一行为。

### 404 错误

Django 也可以配置为针对断开的链接（404 “页面未找到”错误）发送电子邮件。Django 在以下情况下发送关于 404 错误的邮件：

- [`DEBUG`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEBUG) 为 `False`；
- 你的 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 配置包含 [`django.middleware.common.BrokenLinkEmailsMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.middleware.common.BrokenLinkEmailsMiddleware)。

如果满足这些条件，只要你的代码抛出 404 且请求带有 referer，Django 就会向 [`MANAGERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MANAGERS) 配置中列出的用户发送电子邮件。对于没有 referer 的 404，它不会费心发邮件——那通常是人们手动输入了错误的 URL 或有问题的网络机器人。当 referer 与请求的 URL 相同时，它也会忽略 404，因为这种行为同样来自有问题的网络机器人。

> **注意**
>
> [`BrokenLinkEmailsMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.middleware.common.BrokenLinkEmailsMiddleware) 必须出现在拦截 404 错误的其它中间件之前，例如 [`LocaleMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.middleware.locale.LocaleMiddleware) 或 [`FlatpageFallbackMiddleware`](../../ref/contrib/flatpages/index.md#django.contrib.flatpages.middleware.FlatpageFallbackMiddleware)。请把它放在 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 配置的靠前位置。

你可以通过调整 [`IGNORABLE_404_URLS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-IGNORABLE_404_URLS) 配置来告诉 Django 停止报告特定的 404。它应当是一个已编译正则表达式对象的列表。例如：

```python
import re

IGNORABLE_404_URLS = [
    re.compile(r"\.(php|cgi)$"),
    re.compile(r"^/phpmyadmin/"),
]
```

在这个例子中，对任何以 `.php` 或 `.cgi` 结尾的 URL 的 404 都*不会*被报告。任何以 `/phpmyadmin/` 开头的 URL 也不会被报告。

下面的例子展示了如何排除浏览器和爬虫经常请求的一些常规 URL：

```python
import re

IGNORABLE_404_URLS = [
    re.compile(r"^/apple-touch-icon.*\.png$"),
    re.compile(r"^/favicon\.ico$"),
    re.compile(r"^/robots\.txt$"),
]
```

（注意这些是正则表达式，所以我们在句点前加了反斜杠来转义它们。）

如果你希望进一步自定义 [`django.middleware.common.BrokenLinkEmailsMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.middleware.common.BrokenLinkEmailsMiddleware) 的行为（例如忽略来自网络爬虫的请求），你应当继承它并覆盖它的方法。

> **参见**
>
> 404 错误是通过日志框架记录的。默认情况下，这些日志记录会被忽略，但你可以编写一个处理器并[相应地配置日志](../../topics/logging/index.md)，把它们用于错误报告。

## 过滤错误报告

> **警告**
>
> 过滤敏感数据是一个难题，几乎不可能保证敏感数据不会泄漏到错误报告中。因此，错误报告只应对受信任的团队成员可用，并且你应当避免通过互联网以未加密的方式（例如通过电子邮件）传输错误报告。

### 过滤敏感信息

错误报告对调试错误非常有帮助，所以一般来说，尽可能多地记录关于这些错误的相关信息是有用的。例如，默认情况下 Django 会记录所抛出异常的[完整回溯](https://en.wikipedia.org/wiki/Stack_trace)、每个[回溯帧](https://en.wikipedia.org/wiki/Stack_frame)的局部变量，以及 [`HttpRequest`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest) 的[属性](https://docs.djangoproject.com/en/6.1/ref/request-response/#httprequest-attributes)。

然而，有时某些类型的信息可能过于敏感，因而不适合被记录，例如用户的 password 或信用卡号。因此，除了按 [`DEBUG`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEBUG) 文档所述过滤掉看起来敏感的配置之外，Django 还提供了一组函数装饰器，帮助你控制在生产环境（即 [`DEBUG`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEBUG) 设为 `False` 的环境）中哪些信息应从错误报告中过滤掉：[`sensitive_variables()`](#django.views.decorators.debug.sensitive_variables) 和 [`sensitive_post_parameters()`](#django.views.decorators.debug.sensitive_post_parameters)。

**sensitive_variables(**variables*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/decorators/debug.py#L10)**

如果你代码中的某个函数（视图或任何常规回调）使用了可能包含敏感信息的局部变量，你可以使用 `sensitive_variables` 装饰器阻止这些变量的值出现在错误报告中：

```python
from django.views.decorators.debug import sensitive_variables

@sensitive_variables("user", "pw", "cc")
def process_info(user):
    pw = user.pass_word
    cc = user.credit_card_number
    name = user.name
    ...
```

在上面的例子中，`user`、`pw` 和 `cc` 变量的值将在错误报告中被隐藏并替换为星号（`**********`），而 `name` 变量的值会被披露。

要系统地从错误日志中隐藏某个函数的所有局部变量，请不要给 `sensitive_variables` 装饰器提供任何参数：

```python
@sensitive_variables()
def my_function(): ...
```

> **使用多个装饰器时**
>
> 如果你想隐藏的变量同时也是一个函数参数（例如下面例子中的 ‘`user`’），并且被装饰的函数有多个装饰器，那么请确保把 `@sensitive_variables` 放在装饰器链的顶部。这样它在经过其它装饰器传递时也会隐藏该函数参数：
>
> ```python
> @sensitive_variables("user", "pw", "cc")
> @some_decorator
> @another_decorator
> def process_info(user): ...
> ```

**sensitive_post_parameters(**parameters*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/decorators/debug.py#L81)**

如果你某个视图接收的 [`HttpRequest`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest) 对象带有可能包含敏感信息的 [`POST`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest.POST) 参数，你可以使用 `sensitive_post_parameters` 装饰器阻止这些参数的值出现在错误报告中：

```python
from django.views.decorators.debug import sensitive_post_parameters

@sensitive_post_parameters("pass_word", "credit_card_number")
def record_user_profile(request):
    UserProfile.create(
        user=request.user,
        password=request.POST["pass_word"],
        credit_card=request.POST["credit_card_number"],
        name=request.POST["name"],
    )
    ...
```

在上面的例子中，`pass_word` 和 `credit_card_number` 这两个 POST 参数的值将在错误报告中对请求的表示里被隐藏并替换为星号（`**********`），而 `name` 参数的值会被披露。

要系统地在错误报告中隐藏某个请求的所有 POST 参数，请不要给 `sensitive_post_parameters` 装饰器提供任何参数：

```python
@sensitive_post_parameters()
def my_view(request): ...
```

对于某些 [`django.contrib.auth.views`](../../topics/auth/default/index.md#module-django.contrib.auth.views) 视图（`login`、`password_reset_confirm`、`password_change`，以及 `auth` admin 中的 `add_view` 和 `user_change_password`），所有 POST 参数都会被系统地从错误报告中过滤掉，以防泄漏用户密码等敏感信息。

### 自定义错误报告

[`sensitive_variables()`](#django.views.decorators.debug.sensitive_variables) 和 [`sensitive_post_parameters()`](#django.views.decorators.debug.sensitive_post_parameters) 所做的全部事情，分别是给被装饰的函数标注敏感变量的名称，以及给 `HttpRequest` 对象标注敏感 POST 参数的名称，以便这块敏感信息之后在发生错误时可以从报告中过滤掉。实际的过滤由 Django 的默认错误报告器过滤器完成：[`django.views.debug.SafeExceptionReporterFilter`](#django.views.debug.SafeExceptionReporterFilter)。该过滤器使用装饰器的标注，在生成错误报告时把相应的值替换为星号（`**********`）。如果你希望为整个站点覆盖或自定义这一默认行为，你需要定义自己的过滤器类，并通过 [`DEFAULT_EXCEPTION_REPORTER_FILTER`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEFAULT_EXCEPTION_REPORTER_FILTER) 配置告诉 Django 使用它：

```python
DEFAULT_EXCEPTION_REPORTER_FILTER = "path.to.your.CustomExceptionReporterFilter"
```

你也可以通过设置 `HttpRequest` 的 `exception_reporter_filter` 属性，以更细粒度的方式控制在任何给定视图中使用哪个过滤器：

```python
def my_view(request):
    if request.user.is_authenticated:
        request.exception_reporter_filter = CustomExceptionReporterFilter()
    ...
```

你的自定义过滤器类需要继承 [`django.views.debug.SafeExceptionReporterFilter`](#django.views.debug.SafeExceptionReporterFilter)，并可以覆盖以下属性和方法：

**class SafeExceptionReporterFilter[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/debug.py#L112)**

**cleansed_substitute**

用于替换敏感值的字符串值。默认情况下，它把敏感变量的值替换为星号（`**********`）。

**hidden_settings**

一个已编译的正则表达式对象，用于匹配被视为敏感的配置和 `request.META` 值。默认等同于：

```python
import re

re.compile(r"API|AUTH|TOKEN|KEY|SECRET|PASS|SIGNATURE|HTTP_COOKIE", flags=re.IGNORECASE)
```

**is_active(*request*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/debug.py#L179)**

返回 `True` 以在 [`get_post_parameters()`](#django.views.debug.SafeExceptionReporterFilter.get_post_parameters) 和 [`get_traceback_frame_variables()`](#django.views.debug.SafeExceptionReporterFilter.get_traceback_frame_variables) 中激活过滤。默认情况下，如果 [`DEBUG`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEBUG) 为 `False`，过滤器就是激活的。注意，如 [`DEBUG`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEBUG) 文档所述，敏感的 `request.META` 值总是与敏感的配置值一起被过滤。

**get_post_parameters(*request*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/debug.py#L212)**

返回过滤后的 POST 参数字典。敏感值被替换为 [`cleansed_substitute`](#django.views.debug.SafeExceptionReporterFilter.cleansed_substitute)。

**get_traceback_frame_variables(*request*, *tb_frame*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/debug.py#L239)**

返回给定回溯帧的过滤后的局部变量字典。敏感值被替换为 [`cleansed_substitute`](#django.views.debug.SafeExceptionReporterFilter.cleansed_substitute)。

如果你需要在过滤之外自定义错误报告，你可以通过定义 [`DEFAULT_EXCEPTION_REPORTER`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEFAULT_EXCEPTION_REPORTER) 配置来指定一个自定义的错误报告器类：

```python
DEFAULT_EXCEPTION_REPORTER = "path.to.your.CustomExceptionReporter"
```

异常报告器负责汇编异常报告数据，并将其适当地格式化为文本或 HTML。（异常报告器在准备异常报告数据时使用 [`DEFAULT_EXCEPTION_REPORTER_FILTER`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEFAULT_EXCEPTION_REPORTER_FILTER)。）

你的自定义报告器类需要继承 [`django.views.debug.ExceptionReporter`](#django.views.debug.ExceptionReporter)。

**class ExceptionReporter[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/debug.py#L310)**

**html_template_path[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/debug.py#L314)**

一个属性，返回 [`pathlib.Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)，表示用于渲染异常 HTML 表示的模板的绝对文件系统路径。默认使用 Django 提供的模板。

**text_template_path[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/debug.py#L318)**

一个属性，返回 [`pathlib.Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)，表示用于渲染异常纯文本表示的模板的绝对文件系统路径。默认使用 Django 提供的模板。

**get_traceback_data()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/debug.py#L344)**

返回一个包含回溯信息的字典。

这是自定义异常报告的主要扩展点，例如：

```python
from django.views.debug import ExceptionReporter

class CustomExceptionReporter(ExceptionReporter):
    def get_traceback_data(self):
        data = super().get_traceback_data()
        # ... remove/add something here ...
        return data
```

**get_traceback_html()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/debug.py#L426)**

返回异常报告的 HTML 版本。

用于调试 500 HTTP 错误页的 HTML 版本。

**get_traceback_text()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/views/debug.py#L433)**

返回异常报告的纯文本版本。

用于调试 500 HTTP 错误页的纯文本版本以及电子邮件报告。

与过滤器类类似，你可以通过设置 `HttpRequest` 的 `exception_reporter_class` 属性，控制在任何给定视图中使用哪个异常报告器类：

```python
def my_view(request):
    if request.user.is_authenticated:
        request.exception_reporter_class = CustomExceptionReporter()
    ...
```

> **参见**
>
> 你也可以通过编写自定义的[异常中间件](../../topics/http/middleware/index.md#exception-middleware)来设置自定义错误报告。如果你确实编写了自定义错误处理，最好仿照 Django 内置的错误处理，只在 [`DEBUG`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEBUG) 为 `False` 时才报告／记录错误。
