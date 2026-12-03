---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/messages/
source_hash: sha256:9a20fd9789a5ef330eaae2035189b777da072b1fdc7057ab787697834aa6dd73
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 消息框架

在 Web 应用中，常常需要在处理表单或其他类型的用户输入之后，向用户显示一次性的通知消息（也称为“闪现消息”，flash message）。

为此，Django 完整支持基于 cookie 和会话的消息机制，匿名用户和已认证用户均可使用。消息框架允许你在一次请求中临时存储消息，并在随后的请求（通常是下一个请求）中取出并显示。每条消息都带有一个特定的 `level` 标签，用于决定其优先级（例如 `info`、`warning` 或 `error`）。

## 启用消息功能

消息功能通过一个[中间件](../../middleware/index.md)类和对应的[上下文处理器](../../templates/api/index.md)实现。

由 `django-admin startproject` 生成的默认 `settings.py` 已经包含了启用消息功能所需的全部配置：

- [`INSTALLED_APPS`](../../settings/index.md#std-setting-INSTALLED_APPS) 中含有 `'django.contrib.messages'`。
- [`MIDDLEWARE`](../../settings/index.md#std-setting-MIDDLEWARE) 中含有 `'django.contrib.sessions.middleware.SessionMiddleware'` 和 `'django.contrib.messages.middleware.MessageMiddleware'`。

  默认的[存储后端](#message-storage-backends)依赖于[会话](../../../topics/http/sessions/index.md)。这就是为什么必须启用 `SessionMiddleware`，并且它要在 [`MIDDLEWARE`](../../settings/index.md#std-setting-MIDDLEWARE) 中排在 `MessageMiddleware` 之前。
- [`TEMPLATES`](../../settings/index.md#std-setting-TEMPLATES) 配置中定义的 `DjangoTemplates` 后端的 `'context_processors'` 选项含有 `'django.contrib.messages.context_processors.messages'`。

如果你不想使用消息功能，可以把 `'django.contrib.messages'` 从 [`INSTALLED_APPS`](../../settings/index.md#std-setting-INSTALLED_APPS) 中移除，从 [`MIDDLEWARE`](../../settings/index.md#std-setting-MIDDLEWARE) 中移除 `MessageMiddleware` 那一行，并从 [`TEMPLATES`](../../settings/index.md#std-setting-TEMPLATES) 中移除 `messages` 上下文处理器。

## 配置消息引擎

### 存储后端

消息框架可以使用不同的后端来存储临时消息。

Django 在 [`django.contrib.messages`](#module-django.contrib.messages) 中提供了三个内置的存储类：

**class storage.session.SessionStorage**

该类把所有消息存储在请求的会话中。因此它需要 Django 的 `contrib.sessions` 应用。

**class storage.cookie.CookieStorage**

该类把消息数据存储在 cookie 中（用密钥哈希签名以防篡改），以便通知可以跨请求保留。如果 cookie 数据大小超过 2048 字节，旧消息会被丢弃。

**class storage.fallback.FallbackStorage**

该类首先使用 `CookieStorage`，对于无法放入单个 cookie 的消息，回退使用 `SessionStorage`。它同样需要 Django 的 `contrib.sessions` 应用。

这种行为尽可能地避免写入会话。在一般情况下，它应该能提供最佳性能。

[`FallbackStorage`](#django.contrib.messages.storage.fallback.FallbackStorage) 是默认的存储类。如果它不适合你的需求，可以把 [`MESSAGE_STORAGE`](../../settings/index.md#std-setting-MESSAGE_STORAGE) 设置为某个存储类的完整导入路径来选择其他存储类，例如：

```python
MESSAGE_STORAGE = "django.contrib.messages.storage.cookie.CookieStorage"
```

**class storage.base.BaseStorage**

要编写自己的存储类，请继承 `django.contrib.messages.storage.base` 中的 `BaseStorage` 类，并实现 `_get` 和 `_store` 方法。

### 消息级别

消息框架基于一种可配置的级别架构，类似 Python logging 模块的架构。消息级别允许你按类型对消息进行分组，从而在视图和模板中分别过滤或显示它们。

内置级别可以直接从 `django.contrib.messages` 导入，它们是：

| 常量 | 用途 |
|---|---|
| `DEBUG` | 与开发相关的消息，在生产部署中会被忽略（或移除） |
| `INFO` | 面向用户的信息性消息 |
| `SUCCESS` | 某个操作成功，例如“Your profile was updated successfully” |
| `WARNING` | 尚未发生失败，但可能即将发生 |
| `ERROR` | 某个操作**未**成功，或发生了其他失败 |

可以用 [`MESSAGE_LEVEL`](../../settings/index.md#std-setting-MESSAGE_LEVEL) 配置来改变最低记录级别（也可以[按请求改变](#changing-the-minimum-recorded-level-per-request)）。尝试添加低于该级别的消息将被忽略。

### 消息标签

消息标签是消息级别的字符串表示，再加上直接在视图中添加的额外标签（详情见下文[添加额外消息标签](#adding-extra-message-tags)）。标签存储在一个字符串中，以空格分隔。通常，消息标签被用作 CSS 类，以便根据消息类型自定义消息样式。默认情况下，每个级别都有一个标签，即其自身常量的小写形式：

| 级别常量 | 标签 |
|---|---|
| `DEBUG` | `debug` |
| `INFO` | `info` |
| `SUCCESS` | `success` |
| `WARNING` | `warning` |
| `ERROR` | `error` |

要改变某个消息级别（内置或自定义）的默认标签，请把 [`MESSAGE_TAGS`](../../settings/index.md#std-setting-MESSAGE_TAGS) 配置设为一个字典，其中包含你希望改变的级别。由于这会扩展默认标签，你只需为想要覆盖的级别提供标签：

```python
from django.contrib.messages import constants as messages

MESSAGE_TAGS = {
    messages.INFO: "",
    50: "critical",
}
```

## 在视图和模板中使用消息

**add_message(*request*, *level*, *message*, *extra_tags=''*, *fail_silently=False*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/messages/api.py#L22)**

### 添加消息

要添加消息，请调用：

```python
from django.contrib import messages

messages.add_message(request, messages.INFO, "Hello world.")
```

一些快捷方法提供了添加带有常用标签（在消息中通常表示为 HTML 类）的消息的标准方式：

```python
messages.debug(request, "%s SQL statements were executed." % count)
messages.info(request, "Three credits remain in your account.")
messages.success(request, "Profile details updated.")
messages.warning(request, "Your account expires in three days.")
messages.error(request, "Document deleted.")
```

### 显示消息

**get_messages(*request*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/messages/api.py#L43)**

**在模板中**，可以这样使用：

```html+django
{% if messages %}
<ul class="messages">
    {% for message in messages %}
    <li{% if message.tags %} class="{{ message.tags }}"{% endif %}>{{ message }}</li>
    {% endfor %}
</ul>
{% endif %}
```

如果你使用上下文处理器，模板应当用 `RequestContext` 渲染。否则，请确保模板上下文中可以访问 `messages`。

即使你知道只有一条消息，也仍然应该遍历 `messages` 序列，否则消息存储不会为下一个请求清空。

上下文处理器还提供了一个 `DEFAULT_MESSAGE_LEVELS` 变量，它是消息级别名称到其数值的映射：

```html+django
{% if messages %}
<ul class="messages">
    {% for message in messages %}
    <li{% if message.tags %} class="{{ message.tags }}"{% endif %}>
        {% if message.level == DEFAULT_MESSAGE_LEVELS.ERROR %}Important: {% endif %}
        {{ message }}
    </li>
    {% endfor %}
</ul>
{% endif %}
```

**在模板之外**，可以使用 [`get_messages()`](#django.contrib.messages.get_messages)：

```python
from django.contrib.messages import get_messages

storage = get_messages(request)
for message in storage:
    do_something_with_the_message(message)
```

例如，你可以取出所有消息，改为在 [JSONResponseMixin](../../../topics/class-based-views/mixins/index.md#jsonresponsemixin-example) 中返回它们，而不是使用 [`TemplateResponseMixin`](../../class-based-views/mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin)。

[`get_messages()`](#django.contrib.messages.get_messages) 将返回所配置存储后端的一个实例。

### `Message` 类

**class Message[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/messages/storage/base.py#L8)**

当你在模板中遍历消息列表时，得到的是 `Message` 类的实例。它们只有几个属性：

- `message`：消息的实际文本。
- `level`：一个描述消息类型的整数（见上文[消息级别](#message-levels)一节）。
- `tags`：一个字符串，把消息的所有标签（`extra_tags` 和 `level_tag`）以空格连接起来。
- `extra_tags`：一个字符串，包含该消息的自定义标签，以空格分隔。默认为空。
- `level_tag`：级别的字符串表示。默认是相关常量名称的小写形式，但如有需要，可以通过 [`MESSAGE_TAGS`](../../settings/index.md#std-setting-MESSAGE_TAGS) 配置来改变它。

### 创建自定义消息级别

消息级别不过是整数，因此你可以定义自己的级别常量，并用它们来创建更加个性化的用户反馈，例如：

```python
CRITICAL = 50

def my_view(request):
    messages.add_message(request, CRITICAL, "A serious error occurred.")
```

创建自定义消息级别时，应注意避免与已有级别的值重叠。内置级别的值为：

| 级别常量 | 值 |
|---|---|
| `DEBUG` | 10 |
| `INFO` | 20 |
| `SUCCESS` | 25 |
| `WARNING` | 30 |
| `ERROR` | 40 |

如果你需要在 HTML 或 CSS 中识别自定义级别，必须通过 [`MESSAGE_TAGS`](../../settings/index.md#std-setting-MESSAGE_TAGS) 配置提供一个映射。

> **注意**
>
> 如果你正在编写可复用的应用，建议只使用内置的[消息级别](#message-levels)，而不要依赖任何自定义级别。

### 按请求改变最低记录级别

可以通过 `set_level` 方法为每个请求设置最低记录级别：

```python
from django.contrib import messages

# Change the messages level to ensure the debug message is added.
messages.set_level(request, messages.DEBUG)
messages.debug(request, "Test message...")

# In another request, record only messages with a level of WARNING and higher
messages.set_level(request, messages.WARNING)
messages.success(request, "Your profile was updated.")  # ignored
messages.warning(request, "Your account is about to expire.")  # recorded

# Set the messages level back to default.
messages.set_level(request, None)
```

同样，可以用 `get_level` 取得当前生效的级别：

```python
from django.contrib import messages

current_level = messages.get_level(request)
```

关于最低记录级别如何起作用的更多信息，见上文[消息级别](#message-levels)。

### 添加额外消息标签

为了更直接地控制消息标签，你可以选择性地为任何添加方法提供一个包含额外标签的字符串：

```python
messages.add_message(request, messages.INFO, "Over 9000!", extra_tags="dragonball")
messages.error(request, "Email box full", extra_tags="email")
```

额外标签会添加在该级别的默认标签之前，并以空格分隔。

### 消息框架被禁用时静默失败

如果你正在编写可复用的应用（或其他代码），想包含消息功能，但又不希望用户在不想用时必须启用它，可以给 `add_message` 系列的任何方法传入额外的关键字参数 `fail_silently=True`。例如：

```python
messages.add_message(
    request,
    messages.SUCCESS,
    "Profile details updated.",
    fail_silently=True,
)
messages.info(request, "Hello world.", fail_silently=True)
```

> **注意**
>
> 设置 `fail_silently=True` 只是隐藏了原本会在消息框架被禁用、且有人尝试使用 `add_message` 系列方法之一时发生的 `MessageFailure`。它不会隐藏因其他原因可能发生的失败。

### 在基于类的视图中添加消息

**class views.SuccessMessageMixin**

为基于 [`FormView`](../../class-based-views/generic-editing/index.md#django.views.generic.edit.FormView) 的类添加一个成功消息属性

**get_success_message(*cleaned_data*)**

`cleaned_data` 是表单清洗后的数据，用于字符串格式化

**示例 views.py**：

```python
from django.contrib.messages.views import SuccessMessageMixin
from django.views.generic.edit import CreateView
from myapp.models import Author

class AuthorCreateView(SuccessMessageMixin, CreateView):
    model = Author
    success_url = "/success/"
    success_message = "%(name)s was created successfully"
```

`form` 清洗后的数据可以通过 `%(field_name)s` 语法用于字符串插值。对于 ModelForm，如果你需要访问已保存 `object` 的字段，请覆盖 [`get_success_message()`](#django.contrib.messages.views.SuccessMessageMixin.get_success_message) 方法。

**ModelForm 的示例 views.py**：

```python
from django.contrib.messages.views import SuccessMessageMixin
from django.views.generic.edit import CreateView
from myapp.models import ComplicatedModel

class ComplicatedCreateView(SuccessMessageMixin, CreateView):
    model = ComplicatedModel
    success_url = "/success/"
    success_message = "%(calculated_field)s was created successfully"

    def get_success_message(self, cleaned_data):
        return self.success_message % dict(
            cleaned_data,
            calculated_field=self.object.calculated_field,
        )
```

## 消息的过期

消息会被标记为在遍历存储实例时清除（并在处理响应时清除）。

为避免消息被清除，你可以在遍历之后把消息存储设为 `False`：

```python
storage = messages.get_messages(request)
for message in storage:
    do_something_with(message)
storage.used = False
```

## 并行请求的行为

由于 cookie（以及由此而来的会话）的工作方式，**当同一客户端并行发起多个设置或获取消息的请求时，任何使用 cookie 或会话的后端的行为都是未定义的**。例如，如果客户端在一个窗口（或标签页）中发起一个创建消息的请求，然后在第一个窗口重定向之前，又在另一个窗口中发起一个获取未遍历消息的请求，那么该消息可能会出现在第二个窗口中，而不是可能预期出现的第一个窗口。

简而言之，当涉及来自同一客户端的多个并发请求时，消息不保证会投递到创建它的同一个窗口，某些情况下甚至可能根本不会投递。请注意，这在大多数应用中通常不成问题，而在 HTML5 中将成为无关紧要的事情，因为每个窗口/标签页都有各自的浏览上下文。

## 配置

有几个[配置项](../../settings/index.md#settings-messages)可以让你控制消息的行为：

- [`MESSAGE_LEVEL`](../../settings/index.md#std-setting-MESSAGE_LEVEL)
- [`MESSAGE_STORAGE`](../../settings/index.md#std-setting-MESSAGE_STORAGE)
- [`MESSAGE_TAGS`](../../settings/index.md#std-setting-MESSAGE_TAGS)

对于使用 cookie 的后端，cookie 的配置取自会话 cookie 的配置：

- [`SESSION_COOKIE_DOMAIN`](../../settings/index.md#std-setting-SESSION_COOKIE_DOMAIN)
- [`SESSION_COOKIE_SECURE`](../../settings/index.md#std-setting-SESSION_COOKIE_SECURE)
- [`SESSION_COOKIE_HTTPONLY`](../../settings/index.md#std-setting-SESSION_COOKIE_HTTPONLY)

## 测试

该模块提供了一个量身定制的测试断言方法，用于测试附加到 [`HttpResponse`](../../request-response/index.md#django.http.HttpResponse) 上的消息。

要使用这个断言，请把 `MessagesTestMixin` 添加到类层次结构中：

```python
from django.contrib.messages.test import MessagesTestMixin
from django.test import TestCase

class MsgTestCase(MessagesTestMixin, TestCase):
    pass
```

然后，在你的测试中继承 `MsgTestCase`。

**MessagesTestMixin.assertMessages(*response*, *expected_messages*, *ordered=True*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/messages/test.py#L8)**

断言添加到 [`response`](../../request-response/index.md#django.http.HttpResponse) 的 [`messages`](#module-django.contrib.messages) 与 `expected_messages` 匹配。

`expected_messages` 是一个 [`Message`](#django.contrib.messages.Message) 对象的列表。

默认情况下，比较依赖顺序。你可以把 `ordered` 参数设为 `False` 来禁用这一点。
