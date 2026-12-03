---
source_url: https://docs.djangoproject.com/en/6.1/ref/template-response/
source_hash: sha256:7cb05c32dd6f0a135dd4f67e3d3524b2f65f776acad6f7b7801355280490930f
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# `TemplateResponse` 与 `SimpleTemplateResponse`

标准的 [`HttpResponse`](../request-response/index.md#django.http.HttpResponse) 对象是静态结构。它们在构造时就提供了一块预渲染的内容，虽然这些内容可以被修改，但其形式并不便于进行修改。

不过，有时候允许装饰器或中间件在视图构造响应*之后*修改响应会很有用。例如，你可能想改变所使用的模板，或者向上下文中加入额外的数据。

TemplateResponse 提供了一种实现这一点的途径。与基本的 [`HttpResponse`](../request-response/index.md#django.http.HttpResponse) 对象不同，TemplateResponse 对象保留了视图为计算响应而提供的模板和上下文细节。响应的最终输出要到需要时才会计算，即在响应过程的较晚阶段。

## `SimpleTemplateResponse` 对象

**class SimpleTemplateResponse[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/response.py#L10)**

### 属性

**SimpleTemplateResponse.template_name**

要渲染的模板名称。接受依赖于后端的模板对象（例如 [`get_template()`](../../topics/templates/index.md#django.template.loader.get_template) 返回的对象）、模板名称，或模板名称列表。

示例：`['foo.html', 'path/to/bar.html']`

**SimpleTemplateResponse.context_data**

渲染模板时要使用的上下文数据。它必须是一个 [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)。

示例：`{'foo': 123}`

**SimpleTemplateResponse.rendered_content[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/response.py#L82)**

使用当前模板与上下文数据得到的响应内容的当前渲染值。

**SimpleTemplateResponse.is_rendered[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/response.py#L122)**

一个布尔值，表示响应内容是否已被渲染。

### 方法

**SimpleTemplateResponse.__init__(*template*, *context=None*, *content_type=None*, *status=None*, *charset=None*, *using=None*, *headers=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/response.py#L13)**

使用给定的模板、上下文、内容类型、HTTP 状态码和字符集实例化一个 [`SimpleTemplateResponse`](#django.template.response.SimpleTemplateResponse) 对象。

**`template`**

依赖于后端的模板对象（例如 [`get_template()`](../../topics/templates/index.md#django.template.loader.get_template) 返回的对象）、模板名称，或模板名称列表。

**`context`**

要加入模板上下文的值的 [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)。默认是一个空字典。

**`content_type`**

包含在 HTTP `Content-Type` 头中的值，包括 MIME 类型说明和字符集编码。如果指定了 `content_type`，则使用它的值。否则使用 `'text/html'`。

**`status`**

响应的 HTTP 状态码。

**`charset`**

响应将被编码为的字符集。如果未给定，将从 `content_type` 中提取；如果提取失败，则使用 [`DEFAULT_CHARSET`](../settings/index.md#std-setting-DEFAULT_CHARSET) 配置项。

**`using`**

用于加载模板的模板引擎的 [`NAME`](../settings/index.md#std-setting-TEMPLATES-NAME)。

**`headers`**

要加入响应的 HTTP 头的 [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)。

**SimpleTemplateResponse.resolve_context(*context*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/response.py#L78)**

预处理将用于渲染模板的上下文数据。接受一个上下文数据的 [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)。默认返回同一个 [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)。

覆盖此方法即可自定义上下文。

**SimpleTemplateResponse.resolve_template(*template*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/response.py#L69)**

解析要用于渲染的模板实例。接受依赖于后端的模板对象（例如 [`get_template()`](../../topics/templates/index.md#django.template.loader.get_template) 返回的对象）、模板名称，或模板名称列表。

返回要渲染的、依赖于后端的模板对象实例。

覆盖此方法即可自定义模板加载。

**SimpleTemplateResponse.add_post_render_callback()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/response.py#L94)**

添加一个在渲染完成之后被调用的回调。这个钩子可用于把某些处理操作（例如缓存）推迟到渲染完成之后。

如果 [`SimpleTemplateResponse`](#django.template.response.SimpleTemplateResponse) 已经渲染过，回调会立即被调用。

被调用时，回调会收到一个参数——渲染后的 [`SimpleTemplateResponse`](#django.template.response.SimpleTemplateResponse) 实例。

如果回调返回一个不是 `None` 的值，这个值将被用作响应，替代原来的响应对象（并且会被传给下一个渲染后回调，依此类推）。

**SimpleTemplateResponse.render()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/response.py#L105)**

把 `response.content` 设为 [`SimpleTemplateResponse.rendered_content`](#django.template.response.SimpleTemplateResponse.rendered_content) 得到的结果，运行所有渲染后回调，并返回结果响应对象。

`render()` 只会在第一次被调用时生效。后续调用会返回第一次调用得到的结果。

## `TemplateResponse` 对象

**class TemplateResponse[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/response.py#L147)**

`TemplateResponse` 是 [`SimpleTemplateResponse`](#django.template.response.SimpleTemplateResponse) 的子类，它了解当前的 [`HttpRequest`](../request-response/index.md#django.http.HttpRequest)。

### 方法

**TemplateResponse.__init__(*request*, *template*, *context=None*, *content_type=None*, *status=None*, *charset=None*, *using=None*, *headers=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/response.py#L150)**

使用给定的请求、模板、上下文、内容类型、HTTP 状态码和字符集实例化一个 [`TemplateResponse`](#django.template.response.TemplateResponse) 对象。

**`request`**

一个 [`HttpRequest`](../request-response/index.md#django.http.HttpRequest) 实例。

**`template`**

依赖于后端的模板对象（例如 [`get_template()`](../../topics/templates/index.md#django.template.loader.get_template) 返回的对象）、模板名称，或模板名称列表。

**`context`**

要加入模板上下文的值的 [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)。默认是一个空字典。

**`content_type`**

包含在 HTTP `Content-Type` 头中的值，包括 MIME 类型说明和字符集编码。如果指定了 `content_type`，则使用它的值。否则使用 `'text/html'`。

**`status`**

响应的 HTTP 状态码。

**`charset`**

响应将被编码为的字符集。如果未给定，将从 `content_type` 中提取；如果提取失败，则使用 [`DEFAULT_CHARSET`](../settings/index.md#std-setting-DEFAULT_CHARSET) 配置项。

**`using`**

用于加载模板的模板引擎的 [`NAME`](../settings/index.md#std-setting-TEMPLATES-NAME)。

**`headers`**

要加入响应的 HTTP 头的 [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)。

## 渲染过程

[`TemplateResponse`](#django.template.response.TemplateResponse) 实例在返回给客户端之前必须被渲染。渲染过程取用模板与上下文的中间表示，把它转换为最终可以发送给客户端的字节流。

`TemplateResponse` 会在三种情况下被渲染：

- 当使用 [`SimpleTemplateResponse.render()`](#django.template.response.SimpleTemplateResponse.render) 方法显式渲染 `TemplateResponse` 实例时。
- 当通过给 `response.content` 赋值而显式设置响应内容时。
- 在通过模板响应中间件之后、通过响应中间件之前。

`TemplateResponse` 只能被渲染一次。第一次调用 [`SimpleTemplateResponse.render()`](#django.template.response.SimpleTemplateResponse.render) 会设置响应的内容；后续的渲染调用不会改变响应内容。

不过，当显式给 `response.content` 赋值时，改动总是会生效。如果你想强制重新渲染内容，可以重新求值已渲染的内容，并手动设置响应的内容：

```pycon
# Set up a rendered TemplateResponse
>>> from django.template.response import TemplateResponse
>>> t = TemplateResponse(request, "original.html", {})
>>> t.render()
>>> print(t.content)
Original content

# Re-rendering doesn't change content
>>> t.template_name = "new.html"
>>> t.render()
>>> print(t.content)
Original content

# Assigning content does change, no render() call required
>>> t.content = t.rendered_content
>>> print(t.content)
New content
```

### 渲染后回调

有些操作——例如缓存——无法在未渲染的模板上执行。它们必须在完全完整且已渲染的响应上执行。

如果你使用中间件，就可以做到这一点。中间件提供了多次在视图退出时处理响应的机会。如果把行为放在响应中间件里，就能保证它在模板渲染完成之后执行。

然而，如果你使用的是装饰器，就并不存在同样的机会。装饰器中定义的行为会立即被处理。

为弥补这一点（以及任何其他类似的用例），[`TemplateResponse`](#django.template.response.TemplateResponse) 允许你注册在渲染完成时被调用的回调。借助这个回调，你可以把关键处理推迟到能保证渲染内容可用的时点。

要定义渲染后回调，请定义一个接受单个参数——response——的函数，并把该函数注册到模板响应上：

```python
from django.template.response import TemplateResponse

def my_render_callback(response):
    # Do content-sensitive processing
    do_post_processing()

def my_view(request):
    # Create a response
    response = TemplateResponse(request, "mytemplate.html", {})
    # Register the callback
    response.add_post_render_callback(my_render_callback)
    # Return the response
    return response
```

`my_render_callback()` 会在 `mytemplate.html` 渲染之后被调用，并会收到完全渲染后的 [`TemplateResponse`](#django.template.response.TemplateResponse) 实例作为参数。

如果模板已经渲染过，回调会立即被调用。

## 使用 `TemplateResponse` 与 `SimpleTemplateResponse`

[`TemplateResponse`](#django.template.response.TemplateResponse) 对象可以用于任何可以使用普通 [`django.http.HttpResponse`](../request-response/index.md#django.http.HttpResponse) 的地方。它也可以作为调用 [`render()`](../../topics/http/shortcuts/index.md#django.shortcuts.render) 的替代方案。

例如，下面的视图返回一个带模板的 [`TemplateResponse`](#django.template.response.TemplateResponse)，其上下文包含一个查询集：

```python
from django.template.response import TemplateResponse

def blog_index(request):
    return TemplateResponse(
        request, "entry_list.html", {"entries": Entry.objects.all()}
    )
```
