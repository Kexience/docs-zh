---
source_url: https://docs.djangoproject.com/en/6.1/topics/templates/
source_hash: sha256:9662354bedd20e15c20f9639fbd91fc5d43533c34eebf88d35e659de7465aad6
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 模板

作为一个 Web 框架，Django 需要一种便捷的方式来动态生成 HTML。最常见的方法依赖模板。模板既包含所需 HTML 输出中的静态部分，也包含一些描述动态内容如何插入的特殊语法。关于用模板创建 HTML 页面的动手示例，参见 [教程第 3 部分](../../intro/tutorial03/index.md)。

Django 项目可以配置一个或多个模板引擎（如果你不使用模板，甚至可以配置零个）。Django 为其自有的模板系统提供了内置后端，这个系统被富有创意地命名为 Django 模板语言（DTL）；同时也为流行的替代方案 [Jinja2](https://jinja.palletsprojects.com/) 提供了内置后端。其他模板语言的后端可能由第三方提供。你也可以编写自己的自定义后端，参见 [自定义模板后端](https://docs.djangoproject.com/en/6.1/howto/custom-template-backend/)

无论使用哪个后端，Django 都为加载和渲染模板定义了标准 API。加载是指为给定的标识符找到模板并对其进行预处理，通常编译为内存中的表示形式。渲染是指用上下文数据对模板进行插值，并返回结果字符串。

[Django 模板语言](https://docs.djangoproject.com/en/6.1/ref/templates/language/) 是 Django 自有的模板系统。直到 Django 1.8，它都是唯一可用的内置选项。它是一个不错的模板库，尽管它相当有主见，也有几个独特之处。如果你没有迫切的理由选择其他后端，就应该使用 DTL，尤其是当你编写可插拔应用并打算分发模板时。Django 中那些包含模板的 contrib 应用，例如 [django.contrib.admin](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/)，都使用 DTL。

由于历史原因，对模板引擎的通用支持以及 Django 模板语言的实现都位于 `django.template` 命名空间下。

> **警告**
>
> 模板系统无法防御不可信的模板作者。例如，站点不应该允许用户提供自己的模板，因为模板作者可以做诸如执行 XSS 攻击、访问模板变量中可能包含敏感信息的属性之类的事情。

## Django 模板语言

### 语法

> **关于本节**
>
> 本节是 Django 模板语言语法的概述。详情请参阅 [语言语法参考](https://docs.djangoproject.com/en/6.1/ref/templates/language/)。

Django 模板是用 Django 模板语言标记的文本文件或 Python 字符串。有些结构会被模板引擎识别并解释，其中最主要的是变量和标签。

模板是带着上下文渲染的。渲染时会把变量替换为它们的值（这些值在上下文中查找），并执行标签。其余内容则原样输出。

Django 模板语言的语法涉及四种结构。

#### 变量

变量从上下文中输出一个值，上下文是类似字典的、把键映射到值的对象。

变量由 `{{` 和 `}}` 包围，像这样：

```html+django
My first name is {{ first_name }}. My last name is {{ last_name }}.
```

在上下文为 `{'first_name': 'John', 'last_name': 'Doe'}` 的情况下，这个模板渲染为：

```html+django
My first name is John. My last name is Doe.
```

字典查找、属性查找和列表索引查找都使用点号表示法实现：

```html+django
{{ my_dict.key }}
{{ my_object.attribute }}
{{ my_list.0 }}
```

如果某个变量解析为一个可调用对象，模板系统会不带参数地调用它，并用它的结果代替该可调用对象。

#### 标签

标签在渲染过程中提供任意逻辑。

这个定义故意写得含糊。例如，标签可以输出内容，可以作为控制结构（如 “if” 语句或 “for” 循环），可以从数据库中取内容，甚至可以启用对其他模板标签的访问。

标签由 `{%` 和 `%}` 包围，像这样：

```html+django
{% csrf_token %}
```

大多数标签接受参数：

```html+django
{% cycle 'odd' 'even' %}
```

有些标签需要开始标签和结束标签：

```html+django
{% if user.is_authenticated %}Hello, {{ user.username }}.{% endif %}
```

另外还提供了 [内置标签参考](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#ref-templates-builtins-tags)，以及 [编写自定义标签的说明](https://docs.djangoproject.com/en/6.1/howto/custom-template-tags/#howto-writing-custom-template-tags)。

#### 过滤器

过滤器转换变量和标签参数的值。

它们看起来像这样：

```html+django
{{ django|title }}
```

在上下文为 `{'django': 'the web framework for perfectionists with
deadlines'}` 的情况下，这个模板渲染为：

```html+django
The Web Framework For Perfectionists With Deadlines
```

有些过滤器接受一个参数：

```html+django
{{ my_date|date:"Y-m-d" }}
```

另外还提供了 [内置过滤器参考](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#ref-templates-builtins-filters)，以及 [编写自定义过滤器的说明](https://docs.djangoproject.com/en/6.1/howto/custom-template-tags/#howto-writing-custom-template-filters)。

#### 注释

注释看起来像这样：

```html+django
{# this won't be rendered #}
```

[`{% comment %}`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-comment) 标签提供多行注释。

### 组件

> **关于本节**
>
> 本节是 Django 模板语言 API 的概述。详情请参阅 [API 参考](https://docs.djangoproject.com/en/6.1/ref/templates/api/)。

#### 引擎

[`django.template.Engine`](https://docs.djangoproject.com/en/6.1/ref/templates/api/#django.template.Engine) 封装了 Django 模板系统的一个实例。直接实例化 [`Engine`](https://docs.djangoproject.com/en/6.1/ref/templates/api/#django.template.Engine) 的主要原因是在 Django 项目之外使用 Django 模板语言。

[`django.template.backends.django.DjangoTemplates`](#django.template.backends.django.DjangoTemplates) 是一个薄包装层，把 [`django.template.Engine`](https://docs.djangoproject.com/en/6.1/ref/templates/api/#django.template.Engine) 适配到 Django 的模板后端 API。

#### 模板

[`django.template.Template`](https://docs.djangoproject.com/en/6.1/ref/templates/api/#django.template.Template) 表示一个已编译的模板。模板通过 [`Engine.get_template()`](https://docs.djangoproject.com/en/6.1/ref/templates/api/#django.template.Engine.get_template) 或 [`Engine.from_string()`](https://docs.djangoproject.com/en/6.1/ref/templates/api/#django.template.Engine.from_string) 获得。

同样，`django.template.backends.django.Template` 是一个薄包装层，把 [`django.template.Template`](https://docs.djangoproject.com/en/6.1/ref/templates/api/#django.template.Template) 适配到通用模板 API。

#### 上下文

[`django.template.Context`](https://docs.djangoproject.com/en/6.1/ref/templates/api/#django.template.Context) 除了上下文数据之外还保存一些元数据。它被传给 [`Template.render()`](https://docs.djangoproject.com/en/6.1/ref/templates/api/#django.template.Template.render) 以渲染模板。

[`django.template.RequestContext`](https://docs.djangoproject.com/en/6.1/ref/templates/api/#django.template.RequestContext) 是 [`Context`](https://docs.djangoproject.com/en/6.1/ref/templates/api/#django.template.Context) 的子类，它保存当前的 [`HttpRequest`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest) 并运行模板上下文处理器。

通用 API 没有等价的概念。上下文数据通过普通的 [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict) 传入，如果需要，当前的 [`HttpRequest`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest) 则单独传入。

#### 加载器

模板加载器负责定位模板、加载它们并返回 [`Template`](https://docs.djangoproject.com/en/6.1/ref/templates/api/#django.template.Template) 对象。

Django 提供了几个 [内置模板加载器](https://docs.djangoproject.com/en/6.1/ref/templates/api/#template-loaders)，并支持 [自定义模板加载器](https://docs.djangoproject.com/en/6.1/ref/templates/api/#custom-template-loaders)。

#### 上下文处理器

上下文处理器是接收当前 [`HttpRequest`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest) 作为参数、并返回要加入渲染上下文的 [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict) 数据的函数。

它们的主要用途是把所有模板共享的公共数据加入上下文，而无需在每个视图中重复代码。

Django 提供了许多 [内置上下文处理器](https://docs.djangoproject.com/en/6.1/ref/templates/api/#context-processors)，你也可以实现自己的额外上下文处理器。

## 对模板引擎的支持

### 配置

模板引擎通过 [`TEMPLATES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES) 配置进行配置。它是一个配置列表，每个引擎对应一项。默认值是空列表。由 [`startproject`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-startproject) 命令生成的 `settings.py` 定义了一个更有用的值：

```python
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            # ... some options here ...
        },
    },
]
```

[`BACKEND`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES-BACKEND) 是实现 Django 模板后端 API 的模板引擎类的点分 Python 路径。内置后端是 [`django.template.backends.django.DjangoTemplates`](#django.template.backends.django.DjangoTemplates) 和 [`django.template.backends.jinja2.Jinja2`](#django.template.backends.jinja2.Jinja2)。

由于大多数引擎都从文件中加载模板，每个引擎的顶层配置都包含两个通用配置项：

- [`DIRS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES-DIRS) 定义一个目录列表，引擎应按照搜索顺序在这些目录中查找模板源文件。
- [`APP_DIRS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES-APP_DIRS) 告诉引擎是否应在已安装的应用内部查找模板。每个后端都为应用内部存放模板的子目录定义了一个约定名称。

虽然不常见，但也可以用不同的选项配置同一个后端的多个实例。在这种情况下，你应该为每个引擎定义一个唯一的 [`NAME`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES-NAME)。

[`OPTIONS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES-OPTIONS) 包含后端特定的配置项。

### 用法

`django.template.loader` 模块定义了两个用于加载模板的函数。

**get_template(*template_name*, *using=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/loader.py#L5)**

这个函数加载给定名称的模板，并返回一个 `Template` 对象。

返回值的具体类型取决于加载该模板的后端。每个后端都有自己的 `Template` 类。

`get_template()` 会依次尝试每个模板引擎，直到有一个成功为止。如果找不到模板，它会引发 [`TemplateDoesNotExist`](#django.template.TemplateDoesNotExist)。如果找到了模板但它包含无效语法，则会引发 [`TemplateSyntaxError`](#django.template.TemplateSyntaxError)。

模板如何被搜索和加载，取决于每个引擎的后端和配置。

如果你想把搜索限制在某个特定的模板引擎上，请在 `using` 参数中传入该引擎的 [`NAME`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES-NAME)。

**部分加载：**

使用 [`DjangoTemplates`](#django.template.backends.django.DjangoTemplates) 后端时，可以按名称加载模板中的某个特定片段。该片段应事先使用 [`partialdef`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-partialdef) 模板标签定义：

```python
from django.template.loader import get_template

# Load an entire template.
template = get_template("template.html")

# Load a specific fragment from a template.
partial = get_template("template.html#partial_name")
```

加载部分模板时，返回的对象行为与普通的 `Template` 相同，但只包含该部分的内容。

关于定义和使用模板片段的更多信息，参见 [模板部分](https://docs.djangoproject.com/en/6.1/ref/templates/language/#template-partials)。

Django 6.0 中的变化：

新增了在使用 [`DjangoTemplates`](#django.template.backends.django.DjangoTemplates) 后端时加载模板部分的支持。

**select_template(*template_name_list*, *using=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/loader.py#L22)**

`select_template()` 与 `get_template()` 类似，只是它接收一个模板名称列表。它会依次尝试每个名称，并返回第一个存在的模板。

如果加载模板失败，可能会引发 `django.template` 中定义的以下两个异常：

**exception TemplateDoesNotExist(*msg*, *tried=None*, *backend=None*, *chain=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/exceptions.py#L9)**

当找不到模板时引发此异常。它接受以下可选参数，用于填充调试页面上的 [模板事后分析](https://docs.djangoproject.com/en/6.1/howto/custom-template-backend/#template-postmortem) 信息：

**`backend`**

引发该异常的模板后端实例。

**`tried`**

查找模板时尝试过的来源列表。它的格式是由 `(origin, status)` 组成的元组列表，其中 `origin` 是一个 [类源对象](https://docs.djangoproject.com/en/6.1/howto/custom-template-backend/#template-origin-api)，`status` 是一个说明模板为何未被找到的字符串。

**`chain`**

尝试加载模板时引发的中间 [`TemplateDoesNotExist`](#django.template.TemplateDoesNotExist) 异常列表。它被诸如 [`get_template()`](#django.template.loader.get_template) 之类尝试从多个引擎加载给定模板的函数使用。

**exception TemplateSyntaxError(*msg*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/exceptions.py#L39)**

当找到了模板但它包含错误时引发此异常。

由 `get_template()` 和 `select_template()` 返回的 `Template` 对象必须提供一个具有以下签名的 `render()` 方法：

**Template.render(*context=None*, *request=None*)**

用给定的上下文渲染这个模板。

如果提供了 `context`，它必须是 [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)。如果未提供，引擎将用空上下文渲染模板。

如果提供了 `request`，它必须是 [`HttpRequest`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest)。那么引擎必须让它以及 CSRF 令牌在模板中可用。如何实现由各个后端自行决定。

下面是搜索算法的一个示例。对于这个示例，[`TEMPLATES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES) 配置如下：

```python
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [
            "/home/html/example.com",
            "/home/html/default",
        ],
    },
    {
        "BACKEND": "django.template.backends.jinja2.Jinja2",
        "DIRS": [
            "/home/html/jinja2",
        ],
    },
]
```

如果你调用 `get_template('story_detail.html')`，以下是 Django 将按顺序查找的文件：

- `/home/html/example.com/story_detail.html`（`'django'` 引擎）
- `/home/html/default/story_detail.html`（`'django'` 引擎）
- `/home/html/jinja2/story_detail.html`（`'jinja2'` 引擎）

如果你调用 `select_template(['story_253_detail.html',
'story_detail.html'])`，Django 将查找：

- `/home/html/example.com/story_253_detail.html`（`'django'` 引擎）
- `/home/html/default/story_253_detail.html`（`'django'` 引擎）
- `/home/html/jinja2/story_253_detail.html`（`'jinja2'` 引擎）
- `/home/html/example.com/story_detail.html`（`'django'` 引擎）
- `/home/html/default/story_detail.html`（`'django'` 引擎）
- `/home/html/jinja2/story_detail.html`（`'jinja2'` 引擎）

当 Django 找到一个存在的模板时，它就会停止查找。

> **使用 `django.template.loader.select_template()` 以获得更大的灵活性**
>
> 你可以使用 [`select_template()`](#django.template.loader.select_template) 实现灵活的模板加载。例如，如果你写了一篇新闻故事，并希望某些故事使用自定义模板，可以使用类似 `select_template(['story_%s_detail.html' % story.id,
> 'story_detail.html'])` 的写法。这样你就可以为单篇故事使用自定义模板，同时为没有自定义模板的故事提供后备模板。

在包含模板的每个目录中，把模板组织到子目录里是可行的 —— 而且更可取。约定是为每个 Django 应用建一个子目录，必要时再在这些子目录内部建立子目录。

为了你自己省心，请这样做。把所有模板都放在单个目录的根层级会变得很乱。

要加载位于子目录中的模板，请使用斜杠，像这样：

```python
get_template("news/story_detail.html")
```

使用与上面相同的 [`TEMPLATES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES) 配置，这会尝试加载以下模板：

- `/home/html/example.com/news/story_detail.html`（`'django'` 引擎）
- `/home/html/default/news/story_detail.html`（`'django'` 引擎）
- `/home/html/jinja2/news/story_detail.html`（`'jinja2'` 引擎）

此外，为了减少加载和渲染模板的重复劳动，Django 提供了一个自动化该过程的快捷函数。

**render_to_string(*template_name*, *context=None*, *request=None*, *using=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/loader.py#L52)**

`render_to_string()` 像 [`get_template()`](#django.template.loader.get_template) 一样加载模板，并立即调用它的 `render()` 方法。它接收以下参数。

**`template_name`**

要加载并渲染的模板名称。如果它是一个模板名称列表，Django 会使用 [`select_template()`](#django.template.loader.select_template) 而不是 [`get_template()`](#django.template.loader.get_template) 来查找模板。

**`context`**

用于作为渲染模板上下文的 [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)。

**`request`**

一个可选的 [`HttpRequest`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest)，它会在模板渲染过程中可用。

**`using`**

可选的模板引擎 [`NAME`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES-NAME)。模板搜索将被限制在该引擎中。

用法示例：

```python
from django.template.loader import render_to_string

rendered = render_to_string("my_template.html", {"foo": "bar"})
```

另请参见 [`render()`](../http/shortcuts/index.md#django.shortcuts.render) 快捷函数，它调用 [`render_to_string()`](#django.template.loader.render_to_string) 并把结果送入一个 [`HttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse)，以便从视图中返回。

最后，你可以直接使用已配置的引擎：

**engines**

模板引擎在 `django.template.engines` 中可用：

```python
from django.template import engines

django_engine = engines["django"]
template = django_engine.from_string("Hello {{ name }}!")
```

查找键 —— 本例中是 `'django'` —— 就是引擎的 [`NAME`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES-NAME)。

### 内置后端

**class DjangoTemplates[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/backends/django.py#L16)**

把 [`BACKEND`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES-BACKEND) 设为 `'django.template.backends.django.DjangoTemplates'` 即可配置一个 Django 模板引擎。

当 [`APP_DIRS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES-APP_DIRS) 为 `True` 时，`DjangoTemplates` 引擎会在已安装应用的 `templates` 子目录中查找模板。这个通用名称是为了向后兼容而保留的。

`DjangoTemplates` 引擎接受以下 [`OPTIONS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES-OPTIONS)：

- `'autoescape'`：一个布尔值，控制是否启用 HTML 自动转义。

  默认为 `True`。

  > **警告**
  >
  > 只有在渲染非 HTML 模板时才应把它设为 `False`！
- `'context_processors'`：一个点分 Python 路径列表，指向在带请求渲染模板时用于填充上下文的可调用对象。这些可调用对象接收请求对象作为参数，并返回要合并进上下文的 [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict) 项。

  默认为空列表。

  更多信息参见 [`RequestContext`](https://docs.djangoproject.com/en/6.1/ref/templates/api/#django.template.RequestContext)。
- `'debug'`：一个布尔值，用于打开/关闭模板调试模式。如果为 `True`，那么模板渲染过程中引发的任何异常都会在花哨的错误页面上显示详细报告。该报告包含模板的相关片段，并高亮相应的行。

  它默认为 [`DEBUG`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEBUG) 配置的值。
- `'loaders'`：一个点分 Python 路径列表，指向模板加载器类。每个 `Loader` 类知道如何从特定来源导入模板。可选地，可以使用元组代替字符串。元组的第一项应是 `Loader` 类名，其后的项在初始化时传给 `Loader`。

  默认值取决于 [`DIRS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES-DIRS) 和 [`APP_DIRS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES-APP_DIRS) 的值。

  详情参见 [加载器类型](https://docs.djangoproject.com/en/6.1/ref/templates/api/#template-loaders)。
- `'string_if_invalid'`：模板系统对无效（例如拼写错误）变量应使用的输出字符串。

  它默认为空字符串。

  详情参见 [无效变量如何处理](https://docs.djangoproject.com/en/6.1/ref/templates/api/#invalid-template-variables)。
- `'file_charset'`：读取磁盘上模板文件所用的字符集。

  它默认为 `'utf-8'`。
- `'libraries'`：一个字典，把标签映射到要向模板引擎注册的模板标签模块的点分 Python 路径。这可用于添加新的库，或为已有的库提供替代标签。例如：

  ```python
  OPTIONS = {
      "libraries": {
          "myapp_tags": "path.to.myapp.tags",
          "admin.urls": "django.contrib.admin.templatetags.admin_urls",
      },
  }
  ```

  可以通过把相应的字典键传给 [`{% load %}`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-load) 标签来加载库。
- `'builtins'`：一个点分 Python 路径列表，指向要添加到 [内置项](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/) 的模板标签模块。例如：

  ```python
  OPTIONS = {
      "builtins": ["myapp.builtins"],
  }
  ```

  来自内置库的标签和过滤器无需先调用 [`{% load %}`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-load) 标签即可使用。

**class Jinja2[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/backends/jinja2.py#L14)**

需要安装 [Jinja2](https://jinja.palletsprojects.com/)：

**Linux/macOS**

```console
$ python -m pip install Jinja2
```

**Windows**

```text
...\> py -m pip install Jinja2
```

把 [`BACKEND`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES-BACKEND) 设为 `'django.template.backends.jinja2.Jinja2'` 即可配置一个 [Jinja2](https://jinja.palletsprojects.com/) 引擎。

当 [`APP_DIRS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES-APP_DIRS) 为 `True` 时，`Jinja2` 引擎会在已安装应用的 `jinja2` 子目录中查找模板。

[`OPTIONS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES-OPTIONS) 中最重要的条目是 `'environment'`。它是一个点分 Python 路径，指向返回 Jinja2 环境的可调用对象。它默认为 `'jinja2.Environment'`。Django 会调用该可调用对象，并把其他选项作为关键字参数传入。此外，Django 还为几个选项添加了与 Jinja2 不同的默认值：

- `'autoescape'`：`True`
- `'loader'`：为 [`DIRS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES-DIRS) 和 [`APP_DIRS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES-APP_DIRS) 配置的加载器
- `'auto_reload'`：`settings.DEBUG`
- `'undefined'`：`DebugUndefined if settings.DEBUG else Undefined`

`Jinja2` 引擎还接受以下 [`OPTIONS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES-OPTIONS)：

- `'context_processors'`：一个点分 Python 路径列表，指向在带请求渲染模板时用于填充上下文的可调用对象。这些可调用对象接收请求对象作为参数，并返回要合并进上下文的 [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict) 项。

  默认为空列表。

  > **不鼓励在 Jinja2 模板中使用上下文处理器。**
  >
  > 上下文处理器对 Django 模板很有用，因为 Django 模板不支持带参数调用函数。由于 Jinja2 没有这个限制，建议把本会用作上下文处理器的函数，通过下面描述的 `jinja2.Environment` 放入模板可用的全局变量中。然后你就可以在模板中调用该函数：
  >
  > ```jinja
  > {{ function(request) }}
  > ```
  >
  > 有些 Django 模板上下文处理器返回固定值。对于 Jinja2 模板，这一层间接性并不必要，因为你可以直接在 `jinja2.Environment` 中添加常量。
  >
  > 为 Jinja2 添加上下文处理器的最初用例涉及：
  >
  > - 进行依赖请求的昂贵计算。
  > - 需要在每个模板中都用这个结果。
  > - 在每个模板中多次使用该结果。
  >
  > 除非满足上述所有条件，否则把函数传给模板更符合 Jinja2 的设计。

默认配置被有意保持到最小。如果模板是带请求渲染的（例如使用 [`render()`](../http/shortcuts/index.md#django.shortcuts.render) 时），`Jinja2` 后端会把全局变量 `request`、`csrf_input` 和 `csrf_token` 加入上下文。除此之外，这个后端不会创建带有 Django 特色的环境。它不了解 Django 的过滤器和标签。为了使用 Django 特有的 API，你必须把它们配置到环境中。

例如，你可以创建 `myproject/jinja2.py`，内容如下：

```python
from django.templatetags.static import static
from django.urls import reverse

from jinja2 import Environment

def environment(**options):
    env = Environment(**options)
    env.globals.update(
        {
            "static": static,
            "url": reverse,
        }
    )
    return env
```

并把 `'environment'` 选项设为 `'myproject.jinja2.environment'`。

然后你就可以在 Jinja2 模板中使用以下结构：

```html+jinja
<img src="{{ static('path/to/company-logo.png') }}" alt="Company Logo">

<a href="{{ url('admin:index') }}">Administration</a>
```

标签和过滤器的概念在 Django 模板语言和 Jinja2 中都存在，但用法不同。由于 Jinja2 支持在模板中向可调用对象传参，许多在 Django 模板中需要模板标签或过滤器的功能，在 Jinja2 模板中只需调用一个函数即可实现，如上例所示。Jinja2 的全局命名空间消除了对模板上下文处理器的需求。Django 模板语言没有与 Jinja2 测试（test）等价的功能。
