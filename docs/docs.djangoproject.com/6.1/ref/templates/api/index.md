---
source_url: https://docs.djangoproject.com/en/6.1/ref/templates/api/
source_hash: sha256:41eb71cc4a17222dae0d5ce8494a5836826980e5ad2207b6947ed759cba055f1
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# Django 模板语言：面向 Python 程序员

本文档从技术角度说明 Django 模板系统——它如何工作以及如何扩展它。如果你在寻找语言语法的参考，请参阅 [Django 模板语言](../language/index.md)。

本文档假定你理解模板、上下文、变量、标签和渲染。如果你不熟悉这些概念，请从 [Django 模板语言入门](../../../topics/templates/index.md#template-language-intro)开始。

## 概览

在 Python 中使用模板系统是一个三步流程：

1. 配置一个 [`Engine`](#django.template.Engine)。
2. 把模板代码编译为一个 [`Template`](#django.template.Template)。
3. 用 [`Context`](#django.template.Context) 渲染模板。

对于上述每一步，Django 项目通常依赖[高层的、与后端无关的 API](../../../topics/templates/index.md#template-engines)，而不是模板系统的底层 API：

1. 对于 [`TEMPLATES`](../../settings/index.md#std-setting-TEMPLATES) 配置中的每个 [`DjangoTemplates`](../../../topics/templates/index.md#django.template.backends.django.DjangoTemplates) 后端，Django 会实例化一个 [`Engine`](#django.template.Engine)。[`DjangoTemplates`](../../../topics/templates/index.md#django.template.backends.django.DjangoTemplates) 包裹 [`Engine`](#django.template.Engine) 并把它适配到通用的模板后端 API。
2. [`django.template.loader`](../../../topics/templates/index.md#module-django.template.loader) 模块提供诸如 [`get_template()`](../../../topics/templates/index.md#django.template.loader.get_template) 之类的函数来加载模板。它们返回一个 `django.template.backends.django.Template`，它包裹了实际的 [`django.template.Template`](#django.template.Template)。
3. 上一步得到的 `Template` 有一个 [`render()`](../../../topics/templates/index.md#django.template.backends.base.Template.render) 方法，它把上下文以及可能的请求整理为 [`Context`](#django.template.Context)，并把渲染委托给底层的 [`Template`](#django.template.Template)。

## 配置引擎

如果你使用的是 [`DjangoTemplates`](../../../topics/templates/index.md#django.template.backends.django.DjangoTemplates) 后端，这大概不是你要找的文档。下文描述的 `Engine` 类实例可以通过该后端的 `engine` 属性访问，下文提到的任何属性默认值都会被 [`DjangoTemplates`](../../../topics/templates/index.md#django.template.backends.django.DjangoTemplates) 传入的值覆盖。

**class Engine(*dirs=None*, *app_dirs=False*, *context_processors=None*, *debug=False*, *loaders=None*, *string_if_invalid=''*, *file_charset='utf-8'*, *libraries=None*, *builtins=None*, *autoescape=True*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/engine.py#L13)**

实例化 `Engine` 时，所有参数都必须以关键字参数形式传入：

- `dirs` 是引擎应查找模板源文件的目录列表。它用于配置 [`filesystem.Loader`](#django.template.loaders.filesystem.Loader)。

  它默认为空列表。
- `app_dirs` 只影响 `loaders` 的默认值。见下文。

  它默认为 `False`。
- `autoescape` 控制是否启用 HTML 自动转义。

  它默认为 `True`。

  > **警告**
  >
  > 只有在你渲染非 HTML 模板时才应把它设为 `False`！
- `context_processors` 是一组指向可调用对象的点分 Python 路径列表，当模板带请求渲染时用它们填充上下文。这些可调用对象接受请求对象作为参数，并返回一个要合并到上下文中的项的 [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)。

  它默认为空列表。

  更多信息请参阅 [`RequestContext`](#django.template.RequestContext)。
- `debug` 是一个布尔值，用于开启／关闭模板调试模式。如果为 `True`，模板引擎会存储额外的调试信息，可用于显示模板渲染期间引发的任何异常的详细报告。

  它默认为 `False`。
- `loaders` 是以字符串形式指定的模板加载器类列表。每个 `Loader` 类都知道如何从特定来源导入模板。可选地，可以用元组取代字符串。元组中的第一项应为 `Loader` 类名，后续项会在初始化时传给 `Loader`。

  它默认是一个包含以下内容的列表：

  - `'django.template.loaders.filesystem.Loader'`
  - `'django.template.loaders.app_directories.Loader'`，当且仅当 `app_dirs` 为 `True` 时。

  这些加载器随后会被包裹在 [`django.template.loaders.cached.Loader`](#django.template.loaders.cached.Loader) 中。

  详情请参阅[加载器类型](#template-loaders)。
- `string_if_invalid` 是模板系统处理无效（例如拼错）变量时应使用的输出字符串。

  它默认为空字符串。

  详情请参阅[无效变量的处理方式](#invalid-template-variables)。
- `file_charset` 是读取磁盘上模板文件所使用的字符集。

  它默认为 `'utf-8'`。
- `'libraries'`：一个字典，包含要向模板引擎注册的模板标签模块的标签与点分 Python 路径。它用于添加新库，或为已有的库提供备用标签。例如：

  ```python
  Engine(
      libraries={
          "myapp_tags": "path.to.myapp.tags",
          "admin.urls": "django.contrib.admin.templatetags.admin_urls",
      },
  )
  ```

  可以把对应的字典键传给 [`{% load %}`](../builtins/index.md#std-templatetag-load) 标签来加载这些库。
- `'builtins'`：一组点分 Python 路径列表，指向要添加到[内置](../builtins/index.md)中的模板标签模块。例如：

  ```python
  Engine(
      builtins=["myapp.builtins"],
  )
  ```

  内置库中的标签与过滤器无需先调用 [`{% load %}`](../builtins/index.md#std-templatetag-load) 标签即可使用。

**static Engine.get_default()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/engine.py#L89)**

从第一个已配置的 [`DjangoTemplates`](../../../topics/templates/index.md#django.template.backends.django.DjangoTemplates) 引擎返回其底层的 [`Engine`](#django.template.Engine)。如果未配置任何引擎，则引发 [`ImproperlyConfigured`](../../exceptions/index.md#django.core.exceptions.ImproperlyConfigured)。

它用于保留那些依赖全局可用、隐式配置的引擎的 API。强烈不建议用于任何其他用途。

**Engine.from_string(*template_code*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/engine.py#L165)**

编译给定的模板代码并返回一个 [`Template`](#django.template.Template) 对象。

**Engine.get_template(*template_name*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/engine.py#L172)**

加载给定名称的模板，编译它并返回一个 [`Template`](#django.template.Template) 对象。

**Engine.select_template(*template_name_list*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/engine.py#L219)**

与 [`get_template()`](#django.template.Engine.get_template) 类似，区别在于它接受一个名称列表，并返回找到的第一个模板。

## 加载模板

创建 [`Template`](#django.template.Template) 的推荐方式是调用 [`Engine`](#django.template.Engine) 的工厂方法：[`get_template()`](#django.template.Engine.get_template)、[`select_template()`](#django.template.Engine.select_template) 和 [`from_string()`](#django.template.Engine.from_string)。

在 [`TEMPLATES`](../../settings/index.md#std-setting-TEMPLATES) 配置定义了 [`DjangoTemplates`](../../../topics/templates/index.md#django.template.backends.django.DjangoTemplates) 引擎的 Django 项目中，可以直接实例化一个 [`Template`](#django.template.Template)。如果定义了多个 [`DjangoTemplates`](../../../topics/templates/index.md#django.template.backends.django.DjangoTemplates) 引擎，将使用第一个。

**class Template[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/base.py#L141)**

该类位于 `django.template.Template`。构造函数接受一个参数——原始模板代码：

```python
from django.template import Template

template = Template("My name is {{ my_name }}.")
```

> **幕后机理**
>
> 系统只解析你的原始模板代码一次——即在你创建 `Template` 对象时。此后，为了性能，它会以树结构的形式存储在内部。
>
> 就连解析本身也相当快。大部分解析都是通过一次调用一个简短的正则表达式完成的。

## 渲染上下文

一旦有了已编译的 [`Template`](#django.template.Template) 对象，就可以用它渲染上下文。你可以复用同一个模板，用不同的上下文多次渲染它。

**class Context(*dict_=None*, *autoescape=True*, *use_l10n=None*, *use_tz=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/context.py#L141)**

`django.template.Context` 的构造函数接受一个可选参数——一个把变量名映射到变量值的字典。

也可以指定三个可选的关键字参数：

- `autoescape` 控制是否启用 HTML 自动转义。

  它默认为 `True`。

  > **警告**
  >
  > 只有在你渲染非 HTML 模板时才应把它设为 `False`！
- `use_l10n` 覆盖值是否默认被本地化。如果设为 `True`，数字和日期将根据区域设置格式化。

  它默认为 `None`。

  详情请参阅[控制模板中的本地化](../../../topics/i18n/formatting/index.md#topic-l10n-templates)。
- `use_tz` 覆盖日期在模板中渲染时是否转换为本地时间。如果设为 `True`，所有日期都将使用本地时区渲染。它的优先级高于 [`USE_TZ`](../../settings/index.md#std-setting-USE_TZ)。

  它默认为 `None`。

  详情请参阅[模板中的时区感知输出](../../../topics/i18n/timezones/index.md#time-zones-in-templates)。

用法示例请参阅下文的[玩转 Context 对象](#playing-with-context)。

**Template.render(*context*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/base.py#L168)**

用 [`Context`](#django.template.Context) 调用 [`Template`](#django.template.Template) 对象的 `render()` 方法来“填充”模板：

```pycon
>>> from django.template import Context, Template
>>> template = Template("My name is {{ my_name }}.")

>>> context = Context({"my_name": "Adrian"})
>>> template.render(context)
"My name is Adrian."

>>> context = Context({"my_name": "Dolores"})
>>> template.render(context)
"My name is Dolores."
```

### 变量与查找

变量名必须由任意字母（A-Z）、任意数字（0-9）、下划线（但不能以下划线开头）或点号构成。

点号在模板渲染中有特殊含义。变量名中的点号表示一次**查找**。具体来说，当模板系统在变量名中遇到点号时，它会按以下顺序尝试查找：

- 字典查找。示例：`foo["bar"]`
- 属性查找。示例：`foo.bar`
- 列表索引查找。示例：`foo[bar]`

请注意，在 `{{ foo.bar }}` 这样的模板表达式中，“bar”会被解释为字面字符串，而不会使用名为“bar”的变量的值，即使模板上下文中存在该变量。

模板系统使用第一个成功的查找类型。这是短路逻辑。下面是几个例子：

```pycon
>>> from django.template import Context, Template
>>> t = Template("My name is {{ person.first_name }}.")
>>> d = {"person": {"first_name": "Joe", "last_name": "Johnson"}}
>>> t.render(Context(d))
"My name is Joe."

>>> class PersonClass:
...     pass
...
>>> p = PersonClass()
>>> p.first_name = "Ron"
>>> p.last_name = "Nasty"
>>> t.render(Context({"person": p}))
"My name is Ron."

>>> t = Template("The first stooge in the list is {{ stooges.0 }}.")
>>> c = Context({"stooges": ["Larry", "Curly", "Moe"]})
>>> t.render(c)
"The first stooge in the list is Larry."
```

如果变量的任何部分是可调用的，模板系统会尝试调用它。例如：

```pycon
>>> class PersonClass2:
...     def name(self):
...         return "Samantha"
...
>>> t = Template("My name is {{ person.name }}.")
>>> t.render(Context({"person": PersonClass2}))
"My name is Samantha."
```

可调用变量比只需直接查找的变量稍微复杂一些。以下是几点需要注意的事项：

- 如果变量在被调用时引发异常，该异常会被传播，除非该异常有一个值为 `True` 的 `silent_variable_failure` 属性。如果该异常*确实*有值为 `True` 的 `silent_variable_failure` 属性，变量将渲染为引擎的 `string_if_invalid` 配置项的值（默认为空字符串）。例如：

  ```pycon
  >>> t = Template("My name is {{ person.first_name }}.")
  >>> class PersonClass3:
  ...     def first_name(self):
  ...         raise AssertionError("foo")
  ...
  >>> p = PersonClass3()
  >>> t.render(Context({"person": p}))
  Traceback (most recent call last):
  ...
  AssertionError: foo

  >>> class SilentAssertionError(Exception):
  ...     silent_variable_failure = True
  ...
  >>> class PersonClass4:
  ...     def first_name(self):
  ...         raise SilentAssertionError
  ...
  >>> p = PersonClass4()
  >>> t.render(Context({"person": p}))
  "My name is ."
  ```

  请注意，[`django.core.exceptions.ObjectDoesNotExist`](../../exceptions/index.md#django.core.exceptions.ObjectDoesNotExist) 是所有 Django 数据库 API `DoesNotExist` 异常的基类，它带有 `silent_variable_failure = True`。因此，如果你把 Django 模板与 Django 模型对象一起使用，任何 `DoesNotExist` 异常都会静默失败。
- 只有没有必需参数的变量才能被调用。否则，系统会返回引擎的 `string_if_invalid` 选项的值。

- 调用某些变量可能产生副作用，允许模板系统访问它们要么愚蠢，要么是安全漏洞。

  一个很好的例子是每个 Django 模型对象上的 [`delete()`](../../models/instances/index.md#django.db.models.Model.delete) 方法。不应允许模板系统做这样的事情：

  ```html+django
  I will now delete this valuable data. {{ data.delete }}
  ```

  为防止这种情况，请在可调用变量上设置 `alters_data` 属性。如果变量设置了 `alters_data=True`，模板系统就不会调用它，而是无条件地把该变量替换为 `string_if_invalid`。Django 模型对象上动态生成的 [`delete()`](../../models/instances/index.md#django.db.models.Model.delete) 和 [`save()`](../../models/instances/index.md#django.db.models.Model.save) 方法会自动获得 `alters_data=True`。例如：

  ```python
  def sensitive_function(self):
      self.database_record.delete()

  sensitive_function.alters_data = True
  ```
- 有时你可能出于其他原因想要关闭这一特性，并告诉模板系统无论如何都不要调用某个变量。为此，请在可调用对象上设置值为 `True` 的 `do_not_call_in_templates` 属性。模板系统随后会表现得就像你的变量不可调用一样（例如允许你访问该可调用对象的属性）。

### 无效变量的处理方式

一般来说，如果变量不存在，模板系统会插入引擎的 `string_if_invalid` 配置项的值，它默认为 `''`（空字符串）。

应用于无效变量的过滤器只有在 `string_if_invalid` 设为 `''`（空字符串）时才会被应用。如果 `string_if_invalid` 设为任何其他值，变量过滤器将被忽略。

对于 `if`、`for` 和 `regroup` 模板标签，这一行为略有不同。如果向这些模板标签之一提供了无效变量，该变量会被解释为 `None`。在这些模板标签内部，过滤器始终会应用于无效变量。

如果 `string_if_invalid` 包含 `'%s'`，该格式标记会被替换为无效变量的名称。

> **仅用于调试目的！**
>
> 虽然 `string_if_invalid` 可能是一个有用的调试工具，但把它作为“开发默认值”开启是个坏主意。
>
> 许多模板（包括 Django 自带的一些模板）都依赖模板系统在遇到不存在的变量时保持沉默。如果你给 `string_if_invalid` 赋了 `''` 之外的值，这些模板和站点会出现渲染问题。
>
> 一般来说，只有在调试特定模板问题时才应启用 `string_if_invalid`，调试完成后就应清除。

### 内置变量

每个上下文都包含 `True`、`False` 和 `None`。如你所料，这些变量解析为相应的 Python 对象。

### 字符串字面量的限制

Django 的模板语言无法转义它自身语法所使用的字符。例如，如果你需要输出 `{%` 和 `%}` 这样的字符序列，就需要使用 [`templatetag`](../builtins/index.md#std-templatetag-templatetag) 标签。

如果你想在模板过滤器或标签参数中包含这些序列，也存在类似问题。例如，解析块标签时，Django 的模板解析器会在 `{%` 之后查找第一次出现的 `%}`。这阻止了把 `"%}"` 用作字符串字面量。例如，以下表达式会引发 `TemplateSyntaxError`：

```html+django
{% include "template.html" tvar="Some string literal with %} in it." %}

{% with tvar="Some string literal with %} in it." %}{% endwith %}
```

在过滤器参数中使用保留序列也会触发同样的问题：

```html+django
{{ some.variable|default:"}}" }}
```

如果你需要使用包含这些序列的字符串，可以把它们存到模板变量中，或者使用自定义模板标签或过滤器来绕过这一限制。

## 玩转 `Context` 对象

大多数时候，你会通过把填充好的字典传给 `Context()` 来实例化 [`Context`](#django.template.Context) 对象。不过，在 `Context` 对象实例化之后，你也可以使用标准的字典语法向其中添加和删除项：

```pycon
>>> from django.template import Context
>>> c = Context({"foo": "bar"})
>>> c["foo"]
'bar'
>>> del c["foo"]
>>> c["foo"]
Traceback (most recent call last):
...
KeyError: 'foo'
>>> c["newvariable"] = "hello"
>>> c["newvariable"]
'hello'
```

**Context.get(*key*, *otherwise=None*)**

如果 `key` 在上下文中，返回 `key` 的值，否则返回 `otherwise`。

**Context.setdefault(*key*, *default=None*)**

如果 `key` 在上下文中，返回它的值。否则以 `default` 为值插入 `key`，并返回 `default`。

**Context.pop()**

**Context.push()**

**exception ContextPopException[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/context.py#L8)**

`Context` 对象是一个栈。也就是说，你可以对它 `push()` 和 `pop()`。如果你 `pop()` 得太多，它会引发 `django.template.ContextPopException`：

```pycon
>>> c = Context()
>>> c["foo"] = "first level"
>>> c.push()
{}
>>> c["foo"] = "second level"
>>> c["foo"]
'second level'
>>> c.pop()
{'foo': 'second level'}
>>> c["foo"]
'first level'
>>> c["foo"] = "overwritten"
>>> c["foo"]
'overwritten'
>>> c.pop()
Traceback (most recent call last):
...
ContextPopException
```

你也可以把 `push()` 用作上下文管理器，以确保调用一个与之匹配的 `pop()`。

```pycon
>>> c = Context()
>>> c["foo"] = "first level"
>>> with c.push():
...     c["foo"] = "second level"
...     c["foo"]
...
'second level'
>>> c["foo"]
'first level'
```

传给 `push()` 的所有参数都会被传给用于构建新上下文层的 `dict` 构造函数。

```pycon
>>> c = Context()
>>> c["foo"] = "first level"
>>> with c.push(foo="second level"):
...     c["foo"]
...
'second level'
>>> c["foo"]
'first level'
```

**Context.update(*other_dict*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/context.py#L170)**

除 `push()` 和 `pop()` 之外，`Context` 对象还定义了 `update()` 方法。它的工作方式与 `push()` 类似，但接受一个字典作为参数，并把该字典（而不是空字典）压入栈中。

```pycon
>>> c = Context()
>>> c["foo"] = "first level"
>>> c.update({"foo": "updated"})
{'foo': 'updated'}
>>> c["foo"]
'updated'
>>> c.pop()
{'foo': 'updated'}
>>> c["foo"]
'first level'
```

与 `push()` 一样，你可以把 `update()` 用作上下文管理器，以确保调用一个与之匹配的 `pop()`。

```pycon
>>> c = Context()
>>> c["foo"] = "first level"
>>> with c.update({"foo": "second level"}):
...     c["foo"]
...
'second level'
>>> c["foo"]
'first level'
```

把 `Context` 当作栈使用在[某些自定义模板标签](../../../howto/custom-template-tags/index.md#howto-writing-custom-template-tags)中很方便。

**Context.flatten()**

使用 `flatten()` 方法，你可以把整个 `Context` 栈（包括内置变量）取成一个字典。

```pycon
>>> c = Context()
>>> c["foo"] = "first level"
>>> c.update({"bar": "second level"})
{'bar': 'second level'}
>>> c.flatten()
{'True': True, 'None': None, 'foo': 'first level', 'False': False, 'bar': 'second level'}
```

`flatten()` 方法在内部也用于使 `Context` 对象可比较。

```pycon
>>> c1 = Context()
>>> c1["foo"] = "first level"
>>> c1["bar"] = "second level"
>>> c2 = Context()
>>> c2.update({"bar": "second level", "foo": "first level"})
{'foo': 'first level', 'bar': 'second level'}
>>> c1 == c2
True
```

`flatten()` 的结果在单元测试中可用于把 `Context` 与 `dict` 进行比较：

```python
class ContextTest(unittest.TestCase):
    def test_against_dictionary(self):
        c1 = Context()
        c1["update"] = "value"
        self.assertEqual(
            c1.flatten(),
            {
                "True": True,
                "None": None,
                "False": False,
                "update": "value",
            },
        )
```

### 使用 `RequestContext`

**class RequestContext(*request*, *dict_=None*, *processors=None*, *use_l10n=None*, *use_tz=None*, *autoescape=True*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/context.py#L224)**

Django 附带一个特殊的 [`Context`](#django.template.Context) 类，`django.template.RequestContext`，它的行为与普通的 `django.template.Context` 略有不同。第一个区别是它把 [`HttpRequest`](../../request-response/index.md#django.http.HttpRequest) 作为第一个参数。例如：

```python
c = RequestContext(
    request,
    {
        "foo": "bar",
    },
)
```

第二个区别是，它会根据引擎的 `context_processors` 配置项，自动用一些变量填充上下文。

`context_processors` 选项是一个可调用对象列表——称为**上下文处理器**——它们接受请求对象作为参数，并返回一个要合并到上下文中的项的字典。在默认生成的配置文件中，默认模板引擎包含以下上下文处理器：

```python
[
    "django.template.context_processors.request",
    "django.contrib.auth.context_processors.auth",
    "django.contrib.messages.context_processors.messages",
]
```

除这些之外，[`RequestContext`](#django.template.RequestContext) 始终启用 `'django.template.context_processors.csrf'`。这是一个与安全相关的上下文处理器，管理后台和其他 contrib 应用需要它；为防止意外配置错误，它被刻意硬编码进去，无法在 `context_processors` 选项中关闭。

每个处理器按顺序应用。这意味着，如果一个处理器向上下文添加了某个变量，而第二个处理器添加了同名的变量，第二个会覆盖第一个。下面解释各默认处理器。

> **上下文处理器何时应用**
>
> 上下文处理器应用在上下文数据之上。这意味着上下文处理器可能覆盖你传给 [`Context`](#django.template.Context) 或 [`RequestContext`](#django.template.RequestContext) 的变量，因此要注意避免变量名与上下文处理器提供的名称重叠。
>
> 如果你希望上下文数据的优先级高于上下文处理器，请使用以下模式：
>
> ```python
> from django.template import RequestContext
>
> request_context = RequestContext(request)
> request_context.push({"my_name": "Adrian"})
> ```
>
> Django 这样做是为了让上下文数据能在 [`render()`](../../../topics/http/shortcuts/index.md#django.shortcuts.render) 和 [`TemplateResponse`](../../template-response/index.md#django.template.response.TemplateResponse) 这类 API 中覆盖上下文处理器。

此外，你可以使用可选的第三个位置参数 `processors` 给 [`RequestContext`](#django.template.RequestContext) 提供额外的处理器列表。在这个例子中，[`RequestContext`](#django.template.RequestContext) 实例会得到一个 `ip_address` 变量：

```python
from django.http import HttpResponse
from django.template import RequestContext, Template

def ip_address_processor(request):
    return {"ip_address": request.META["REMOTE_ADDR"]}

def client_ip_view(request):
    template = Template("{{ title }}: {{ ip_address }}")
    context = RequestContext(
        request,
        {
            "title": "Your IP Address",
        },
        [ip_address_processor],
    )
    return HttpResponse(template.render(context))
```

### 内置模板上下文处理器

以下是每个内置处理器的作用：

#### `django.contrib.auth.context_processors.auth`

**auth(*request*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/context_processors.py#L49)**

如果启用了此处理器，每个 `RequestContext` 都会包含以下变量：

- `user` – 一个 `auth.User` 实例，表示当前已登录的用户（如果客户端未登录，则是一个 `AnonymousUser` 实例）。
- `perms` – 一个 `django.contrib.auth.context_processors.PermWrapper` 实例，表示当前已登录用户所具有的权限。

#### `django.template.context_processors.debug`

**debug(*request*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/context_processors.py#L38)**

如果启用了此处理器，每个 `RequestContext` 都会包含以下两个变量——但仅当你的 [`DEBUG`](../../settings/index.md#std-setting-DEBUG) 配置为 `True`，且请求的 IP 地址（`request.META['REMOTE_ADDR']`）在 [`INTERNAL_IPS`](../../settings/index.md#std-setting-INTERNAL_IPS) 配置中时：

- `debug` – `True`。你可以在模板中用它来判断是否处于 [`DEBUG`](../../settings/index.md#std-setting-DEBUG) 模式。
- `sql_queries` – 一个由 `{'sql': ..., 'time': ...}` 字典组成的列表，表示请求到目前为止发生的每条 SQL 查询及其耗时。该列表先按数据库别名排序，再按查询排序。它在访问时惰性生成。

#### `django.template.context_processors.i18n`

**i18n(*request*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/context_processors.py#L60)**

如果启用了此处理器，每个 `RequestContext` 都会包含以下变量：

- `LANGUAGES` – [`LANGUAGES`](../../settings/index.md#std-setting-LANGUAGES) 配置的值。
- `LANGUAGE_BIDI` – 如果当前语言是从右到左的语言（例如希伯来语、阿拉伯语），则为 `True`；如果是从左到右的语言（例如英语、法语、德语），则为 `False`。
- `LANGUAGE_CODE` – `request.LANGUAGE_CODE`（如果存在）。否则为 [`LANGUAGE_CODE`](../../settings/index.md#std-setting-LANGUAGE_CODE) 配置的值。

生成相同值的模板标签请参阅 [i18n 模板标签](../../../topics/i18n/translation/index.md#i18n-template-tags)。

#### `django.template.context_processors.media`

如果启用了此处理器，每个 `RequestContext` 都会包含一个变量 `MEDIA_URL`，提供 [`MEDIA_URL`](../../settings/index.md#std-setting-MEDIA_URL) 配置的值。

#### `django.template.context_processors.static`

**static(*request*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/context_processors.py#L76)**

如果启用了此处理器，每个 `RequestContext` 都会包含一个变量 `STATIC_URL`，提供 [`STATIC_URL`](../../settings/index.md#std-setting-STATIC_URL) 配置的值。

#### `django.template.context_processors.csrf`

此处理器添加一个 [`csrf_token`](../builtins/index.md#std-templatetag-csrf_token) 模板标签所需的令牌，用于防护[跨站请求伪造](../../csrf/index.md)。

它始终由 [`RequestContext`](#django.template.RequestContext) 启用，无法禁用。你不需要把它包含在 `context_processors` 中。

#### `django.template.context_processors.csp`

**csp(*request*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/context_processors.py#L94)**

Django 6.0 中的新增功能。

如果启用了此处理器，每个 `RequestContext` 都会包含一个变量 `csp_nonce`，提供一个安全生成、针对具体请求的 nonce，适合在内容安全策略下使用。详情请参阅 [CSP nonce 用法](../../csp/index.md#csp-nonce)。

#### `django.template.context_processors.request`

如果启用了此处理器，每个 `RequestContext` 都会包含一个变量 `request`，即当前的 [`HttpRequest`](../../request-response/index.md#django.http.HttpRequest)。

#### `django.template.context_processors.tz`

**tz(*request*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/context_processors.py#L70)**

如果启用了此处理器，每个 `RequestContext` 都会包含一个变量 `TIME_ZONE`，提供当前活动时区的名称。

#### `django.contrib.messages.context_processors.messages`

如果启用了此处理器，每个 `RequestContext` 都会包含以下两个变量：

- `messages` – 通过[消息框架](../../contrib/messages/index.md)设置的消息列表（以字符串形式）。
- `DEFAULT_MESSAGE_LEVELS` – 消息级别名称到[其数值](../../contrib/messages/index.md#message-level-constants)的映射。

### 编写自己的上下文处理器

上下文处理器有一个简单的接口：它是一个 Python 函数，接受一个参数——一个 [`HttpRequest`](../../request-response/index.md#django.http.HttpRequest) 对象——并返回一个会被加入模板上下文的字典。

例如，要把 [`DEFAULT_FROM_EMAIL`](../../settings/index.md#std-setting-DEFAULT_FROM_EMAIL) 配置加入每个上下文：

```python
from django.conf import settings

def from_email(request):
    return {
        "DEFAULT_FROM_EMAIL": settings.DEFAULT_FROM_EMAIL,
    }
```

自定义上下文处理器可以放在代码库中的任何位置。Django 只关心你的自定义上下文处理器由 [`TEMPLATES`](../../settings/index.md#std-setting-TEMPLATES) 配置中的 `'context_processors'` 选项指向——或者在你直接使用 [`Engine`](#django.template.Engine) 时，由它的 `context_processors` 参数指向。

## 加载模板

一般来说，你会把模板存放在文件系统的文件中，而不是自己使用低层的 [`Template`](#django.template.Template) API。请把模板保存到被指定为**模板目录**的目录中。

Django 会在多个位置搜索模板目录，具体取决于你的模板加载配置（见下文的“加载器类型”），但指定模板目录最基本的方式是使用 [`DIRS`](../../settings/index.md#std-setting-TEMPLATES-DIRS) 选项。

### [`DIRS`](../../settings/index.md#std-setting-TEMPLATES-DIRS) 选项

通过在配置文件的 [`TEMPLATES`](../../settings/index.md#std-setting-TEMPLATES) 配置中使用 [`DIRS`](../../settings/index.md#std-setting-TEMPLATES-DIRS) 选项——或者 [`Engine`](#django.template.Engine) 的 `dirs` 参数——来告诉 Django 你的模板目录是什么。它应设为一个字符串列表，包含指向你的模板目录的完整路径：

```python
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [
            "/home/html/templates/lawrence.com",
            "/home/html/templates/default",
        ],
    },
]
```

只要目录和模板对 Web 服务器可读，你的模板可以放在任何你想要的位置。它们可以有任何你想要的扩展名，例如 `.html` 或 `.txt`，也可以完全没有扩展名。

请注意，这些路径应使用 Unix 风格的正斜杠，即使在 Windows 上也是如此。

### 加载器类型

默认情况下，Django 使用基于文件系统的模板加载器，但 Django 还附带其他几个模板加载器，它们知道如何从其他来源加载模板。

其中一些其他加载器默认被禁用，但你可以通过在 [`TEMPLATES`](../../settings/index.md#std-setting-TEMPLATES) 配置中给 `DjangoTemplates` 后端添加 `'loaders'` 选项，或者给 [`Engine`](#django.template.Engine) 传入 `loaders` 参数来激活它们。`loaders` 应是一个字符串或元组的列表，其中每一项表示一个模板加载器类。以下是 Django 自带的模板加载器：

`django.template.loaders.filesystem.Loader`

**class filesystem.Loader**

根据 [`DIRS`](../../settings/index.md#std-setting-TEMPLATES-DIRS) 从文件系统加载模板。

此加载器默认启用。不过，在你把 [`DIRS`](../../settings/index.md#std-setting-TEMPLATES-DIRS) 设为非空列表之前，它不会找到任何模板：

```python
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
    }
]
```

你也可以覆盖 `'DIRS'`，为某个特定的文件系统加载器指定具体目录：

```python
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "OPTIONS": {
            "loaders": [
                (
                    "django.template.loaders.filesystem.Loader",
                    [BASE_DIR / "templates"],
                ),
            ],
        },
    }
]
```

`django.template.loaders.app_directories.Loader`

**class app_directories.Loader**

从文件系统上的 Django 应用加载模板。对于 [`INSTALLED_APPS`](../../settings/index.md#std-setting-INSTALLED_APPS) 中的每个应用，该加载器会查找 `templates` 子目录。如果该目录存在，Django 就会在那里查找模板。

这意味着你可以把模板与各个应用存放在一起。这也有助于随 Django 应用一起分发默认模板。

例如，对于这个配置：

```python
INSTALLED_APPS = ["myproject.polls", "myproject.music"]
```

……那么 `get_template('foo.html')` 会按以下顺序在这些目录中查找 `foo.html`：

- `/path/to/myproject/polls/templates/`
- `/path/to/myproject/music/templates/`

……并使用它先找到的那个。

[`INSTALLED_APPS`](../../settings/index.md#std-setting-INSTALLED_APPS) 的顺序很重要！例如，如果你想定制 Django 管理后台，你可能会选择在 `myproject.polls` 中用自己的 `admin/base_site.html` 覆盖来自 `django.contrib.admin` 的标准 `admin/base_site.html` 模板。那么你必须确保 `myproject.polls` 在 [`INSTALLED_APPS`](../../settings/index.md#std-setting-INSTALLED_APPS) 中排在 `django.contrib.admin` *之前*，否则会先加载 `django.contrib.admin` 的模板，而你的会被忽略。

注意，该加载器在首次运行时执行了一项优化：它会缓存哪些 [`INSTALLED_APPS`](../../settings/index.md#std-setting-INSTALLED_APPS) 包拥有 `templates` 子目录的列表。

你可以通过把 [`APP_DIRS`](../../settings/index.md#std-setting-TEMPLATES-APP_DIRS) 设为 `True` 来启用此加载器：

```python
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "APP_DIRS": True,
    }
]
```

`django.template.loaders.cached.Loader`

**class cached.Loader**

虽然 Django 模板系统相当快，但如果每次渲染模板时都需要读取并编译它们，这些开销会累积起来。

你可以用一个由它所应包裹的其他加载器组成的列表来配置缓存模板加载器。被包裹的加载器用于在首次遇到未知模板时定位它们。缓存加载器随后把已编译的 `Template` 存入内存。对同一模板的后续加载请求会返回缓存的 `Template` 实例。

如果没有指定 [`OPTIONS['loaders']`](../../settings/index.md#std-setting-TEMPLATES-OPTIONS)，此加载器会自动启用。

你可以像这样使用配置手动为某些自定义模板加载器指定模板缓存：

```python
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "OPTIONS": {
            "loaders": [
                (
                    "django.template.loaders.cached.Loader",
                    [
                        "django.template.loaders.filesystem.Loader",
                        "django.template.loaders.app_directories.Loader",
                        "path.to.custom.Loader",
                    ],
                ),
            ],
        },
    }
]
```

> **注意**
>
> Django 所有内置模板标签都可以安全地与缓存加载器一起使用，但如果你使用的是来自第三方包的自定义模板标签，或是你自己编写的自定义模板标签，你应确保每个标签的 `Node` 实现是线程安全的。更多信息请参阅[模板标签线程安全注意事项](../../../howto/custom-template-tags/index.md#template-tag-thread-safety)。

`django.template.loaders.locmem.Loader`

**class locmem.Loader**

从 Python 字典加载模板。这对测试很有用。

此加载器把模板字典作为它的第一个参数：

```python
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "OPTIONS": {
            "loaders": [
                (
                    "django.template.loaders.locmem.Loader",
                    {
                        "index.html": "content here",
                    },
                ),
            ],
        },
    }
]
```

此加载器默认被禁用。

Django 按 `'loaders'` 选项的顺序使用模板加载器。它会依次使用每个加载器，直到某个加载器找到匹配项。

## 自定义加载器

可以使用自定义模板加载器从额外的来源加载模板。自定义 `Loader` 类应继承 `django.template.loaders.base.Loader`，并定义 `get_contents()` 和 `get_template_sources()` 方法。

### 加载器方法

**class Loader[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/loaders/base.py#L4)**

从给定的来源（例如文件系统或数据库）加载模板。

**get_template_sources(*template_name*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/loaders/base.py#L37)**

该方法接受一个 `template_name`，并为每个可能的来源生成 [`Origin`](#django.template.base.Origin) 实例。

例如，文件系统加载器可能收到 `'index.html'` 作为 `template_name` 参数。此方法会为该加载器所查看的每个模板目录中出现的 `index.html` 完整路径生成来源。

该方法不需要验证模板在给定路径上是否存在，但应确保路径有效。例如，文件系统加载器会确保路径位于有效的模板目录之下。

**get_contents(*origin*)**

给定一个 [`Origin`](#django.template.base.Origin) 实例，返回模板的内容。

文件系统加载器会在这里从文件系统读取内容，数据库加载器则会从数据库读取。如果不存在匹配的模板，这里应引发 [`TemplateDoesNotExist`](../../../topics/templates/index.md#django.template.TemplateDoesNotExist) 错误。

**get_template(*template_name*, *skip=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/loaders/base.py#L8)**

通过遍历 [`get_template_sources()`](#django.template.loaders.base.Loader.get_template_sources) 的结果并调用 [`get_contents()`](#django.template.loaders.base.Loader.get_contents)，为给定 `template_name` 返回 `Template` 对象。它会返回第一个匹配的模板。如果未找到模板，则引发 [`TemplateDoesNotExist`](../../../topics/templates/index.md#django.template.TemplateDoesNotExist)。

可选的 `skip` 参数是一个在扩展模板时要忽略的来源列表。它允许模板扩展同名的其他模板。它也用于避免递归错误。

一般来说，为自定义模板加载器定义 [`get_template_sources()`](#django.template.loaders.base.Loader.get_template_sources) 和 [`get_contents()`](#django.template.loaders.base.Loader.get_contents) 就足够了。`get_template()` 通常不需要覆盖。

> **自己动手构建**
>
> 示例请阅读 [Django 内置加载器的源代码](https://github.com/django/django/blob/main/django/template/loaders)。

## 模板来源

模板有一个 `origin`，其中的属性取决于模板加载的来源。

**class Origin(*name*, *template_name=None*, *loader=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/template/base.py#L113)**

**name**

模板加载器返回的模板路径。对于从文件系统读取的加载器，这是模板的完整路径。

如果模板是直接实例化的，而不是通过模板加载器，那么它是一个字符串值 `<unknown_source>`。

**template_name**

传给模板加载器的模板相对路径。

如果模板是直接实例化的，而不是通过模板加载器，那么它为 `None`。

**loader**

构造此 `Origin` 的模板加载器实例。

如果模板是直接实例化的，而不是通过模板加载器，那么它为 `None`。

[`django.template.loaders.cached.Loader`](#django.template.loaders.cached.Loader) 要求它包裹的所有加载器都设置此属性，通常是通过用 `loader=self` 实例化 `Origin` 来实现。
