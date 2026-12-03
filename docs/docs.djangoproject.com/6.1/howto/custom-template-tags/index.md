---
source_url: https://docs.djangoproject.com/en/6.1/howto/custom-template-tags/
source_hash: sha256:b921b4f39a1980172e48f00e79e47dda76a749d22efb4269c3334bfd9d669924
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 如何创建自定义模板标签和过滤器

Django 的模板语言自带各种各样的[内置标签和过滤器](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/)，旨在满足应用的展示逻辑需求。尽管如此，你仍可能发现自己需要核心模板原语集合未覆盖的功能。你可以用 Python 定义自定义标签和过滤器来扩展模板引擎，然后用 [`{% load %}`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-load) 标签使它们可用于你的模板。

## 代码布局

指定自定义模板标签和过滤器最常见的位置是在某个 Django 应用内。如果它们与某个已有应用相关，把它们捆绑在那里是合理的；否则，可以把它们添加到一个新应用中。当某个 Django 应用被添加到 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 时，它在下面描述的常规位置定义的所有标签都会自动可在模板中加载。

该应用应包含一个 `templatetags` 目录，与 `models.py`、`views.py` 等处于同一层级。如果它还不存在，请创建它——别忘了 `__init__.py` 文件，以确保该目录被视为一个 Python 包。

> **开发服务器不会自动重启**
>
> 添加 `templatetags` 模块后，你需要在模板中使用这些标签或过滤器之前重启服务器。

你的自定义标签和过滤器将放在 `templatetags` 目录内的一个模块中。该模块文件的名称就是你稍后用来加载标签的名称，所以要小心选择一个不会与另一个应用中的自定义标签和过滤器冲突的名称。

例如，如果你的自定义标签／过滤器位于名为 `poll_extras.py` 的文件中，你的应用布局可能像这样：

```text
polls/
    __init__.py
    models.py
    templatetags/
        __init__.py
        poll_extras.py
    views.py
```

而在你的模板中你会这样使用：

```html+django
{% load poll_extras %}
```

包含自定义标签的应用必须位于 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 中，[`{% load %}`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-load) 标签才能工作。这是一项安全特性：它允许你在单台主机上承载许多模板库的 Python 代码，而不必为每个 Django 安装启用对它们的全部访问。

`templatetags` 包中放置多少个模块没有限制。只需记住，[`{% load %}`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-load) 语句会加载给定 Python 模块名对应的标签／过滤器，而不是应用的名称。

要成为有效的标签库，该模块必须包含一个名为 `register` 的模块级变量，它是一个 `template.Library` 实例，所有标签和过滤器都在其中注册。因此，在你的模块顶部附近，放入以下内容：

```python
from django import template

register = template.Library()
```

另外，模板标签模块也可以通过 [`DjangoTemplates`](../../topics/templates/index.md#django.template.backends.django.DjangoTemplates) 的 `'libraries'` 参数注册。如果你希望在加载模板标签时使用与模板标签模块名不同的标签，这会很有用。它还使你无需安装应用就能注册标签。

> **幕后原理**
>
> 想找大量示例，请阅读 Django 默认过滤器和标签的源代码。它们分别位于 [django/template/defaultfilters.py](https://github.com/django/django/blob/main/django/template/defaultfilters.py) 和 [django/template/defaulttags.py](https://github.com/django/django/blob/main/django/template/defaulttags.py)。
>
> 有关 [`load`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-load) 标签的更多信息，请阅读其文档。

## 编写自定义模板过滤器

自定义过滤器是接受一个或两个参数的 Python 函数：

- 变量的值（输入）——不一定是字符串。
- 参数的值——这可以有默认值，或完全省略。

例如，在过滤器 `{{ var|foo:"bar" }}` 中，过滤器 `foo` 会收到变量 `var` 和参数 `"bar"`。

由于模板语言不提供异常处理，模板过滤器抛出的任何异常都会表现为服务器错误。因此，如果有合理的回退值可返回，过滤器函数应避免抛出异常。对于表示模板中明显 bug 的输入，抛出异常可能仍比静默失败（从而掩盖该 bug）更好。

下面是一个过滤器定义示例：

```python
def cut(value, arg):
    """Removes all values of arg from the given string"""
    return value.replace(arg, "")
```

下面是该过滤器如何使用的示例：

```html+django
{{ somevariable|cut:"0" }}
```

大多数过滤器不接受参数。在这种情况下，请在你的函数中省略该参数：

```python
def lower(value):  # Only one argument.
    """Converts a string into all lowercase"""
    return value.lower()
```

### 注册自定义过滤器

**django.template.Library.filter()**

编写好过滤器定义后，你需要把它注册到你的 `Library` 实例，使其可用于 Django 的模板语言：

```python
register.filter("cut", cut)
register.filter("lower", lower)
```

`Library.filter()` 方法接受两个参数：

1. 过滤器的名称——一个字符串。
2. 编译函数——一个 Python 函数（不是函数的字符串名称）。

你也可以把 `register.filter()` 用作装饰器：

```python
@register.filter(name="cut")
def cut(value, arg):
    return value.replace(arg, "")

@register.filter
def lower(value):
    return value.lower()
```

如果你像上面的第二个示例那样省略 `name` 参数，Django 会使用函数名作为过滤器名称。

最后，`register.filter()` 还接受三个关键字参数：`is_safe`、`needs_autoescape` 和 `expects_localtime`。这些参数在下面的[过滤器与自动转义](#filters-auto-escaping)和[过滤器与时区](#filters-timezones)中描述。

### 期望字符串的模板过滤器

**django.template.defaultfilters.stringfilter()**

如果你要编写一个只期望第一个参数为字符串的模板过滤器，应使用 `stringfilter` 装饰器。它会在把对象传给你的函数之前将其转换为字符串值：

```python
from django import template
from django.template.defaultfilters import stringfilter

register = template.Library()

@register.filter
@stringfilter
def lower(value):
    return value.lower()
```

这样，你就能把（比如说）一个整数传给这个过滤器，而不会引发 `AttributeError`（因为整数没有 `lower()` 方法）。

### 过滤器与自动转义

编写自定义过滤器时，请考虑过滤器将如何与 Django 的自动转义行为交互。注意模板代码中可以传递两种类型的字符串：

- **原始字符串**是原生 Python 字符串。在输出时，如果自动转义生效，它们会被转义；否则原样呈现。
- **安全字符串**是已标记为在输出时免于进一步转义的字符串。任何必要的转义已经完成。它们通常用于包含原始 HTML 且希望在客户端按原样解释的输出。

在内部，这些字符串的类型是 [`SafeString`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.safestring.SafeString)。你可以用类似这样的代码检测它们：

  ```python
  from django.utils.safestring import SafeString

  if isinstance(value, SafeString):
      # Do something with the "safe" string.
      ...
  ```

模板过滤器代码属于以下两种情况之一：

1. 你的过滤器不会向结果中引入原本不存在的 HTML 不安全字符（`<`、`>`、`'`、`"` 或 `&`）。在这种情况下，你可以让 Django 处理所有自动转义事宜。你只需在注册过滤器函数时把 `is_safe` 标志设为 `True`，如下所示：

   ```python
   @register.filter(is_safe=True)
   def myfilter(value):
       return value
   ```

   该标志告诉 Django：如果有“安全”字符串传入你的过滤器，结果仍然是“安全”的；如果传入的是非安全字符串，Django 会在必要时自动转义它。

   你可以把它理解为“这个过滤器是安全的——它不会引入任何不安全 HTML 的可能”。

   `is_safe` 之所以必要，是因为有大量普通字符串操作会把 `SafeData` 对象变回普通的 `str` 对象，而与其试图捕获所有这类情况（那会非常困难），Django 选择在过滤器完成之后修复损坏。

   例如，假设你有一个过滤器，在任何输入的末尾添加字符串 `xx`。由于这不会给结果引入危险的 HTML 字符（除了原本已有的），你应该用 `is_safe` 标记你的过滤器：

   ```python
   @register.filter(is_safe=True)
   def add_xx(value):
       return "%sxx" % value
   ```

   当该过滤器在启用了自动转义的模板中使用时，只要输入尚未被标记为“安全”，Django 就会转义输出。

   默认情况下，`is_safe` 为 `False`，你可以在不需要它的过滤器中省略它。

   在判断你的过滤器是否真的让安全字符串保持安全时要小心。如果你在*移除*字符，你可能会无意中在结果中留下不配对的 HTML 标签或实体。例如，从输入中移除 `>` 可能把 `<a>` 变成 `<a`，这在输出时需要被转义以避免引发问题。同样，移除分号（`;`）可能把 `&amp;` 变成 `&amp`，它不再是有效的实体，因此需要进一步转义。大多数情况不会这么棘手，但在审查代码时请留意这类问题。

   把过滤器标记为 `is_safe` 会把过滤器的返回值强制转换为字符串。如果你的过滤器应返回布尔值或其他非字符串值，标记为 `is_safe` 可能会产生意外后果（例如把布尔值 False 转换为字符串 ‘False’）。
2. 另外，你的过滤器代码可以自行处理任何必要的转义。当你向结果中引入新的 HTML 标记时，这是必需的。你希望把输出标记为免于进一步转义，以免你的 HTML 标记被进一步转义，因此你需要自己处理输入。

   要把输出标记为安全字符串，请使用 [`django.utils.safestring.mark_safe()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.safestring.mark_safe)。

   但要小心。你需要做的不仅仅是将输出标记为安全。你需要确保它确实*是*安全的，而具体做法取决于自动转义是否生效。思路是编写能在自动转义开启或关闭的模板中都能工作的过滤器，以便让模板作者更省心。

   为了让你的过滤器知道当前的自动转义状态，请在注册过滤器函数时把 `needs_autoescape` 标志设为 `True`。（如果你不指定该标志，它默认为 `False`）。该标志告诉 Django：你的过滤器函数希望接收一个额外的关键字参数 `autoescape`，如果自动转义生效则为 `True`，否则为 `False`。建议把 `autoescape` 参数的默认值设为 `True`，这样如果你从 Python 代码调用该函数，默认就会启用转义。

   例如，让我们编写一个强调字符串首字符的过滤器：

   ```python
   from django import template
   from django.utils.html import conditional_escape
   from django.utils.safestring import mark_safe

   register = template.Library()

   @register.filter(needs_autoescape=True)
   def initial_letter_filter(text, autoescape=True):
       first, other = text[0], text[1:]
       if autoescape:
           esc = conditional_escape
       else:
           esc = lambda x: x
       result = "<strong>%s</strong>%s" % (esc(first), esc(other))
       return mark_safe(result)
   ```

   `needs_autoescape` 标志和 `autoescape` 关键字参数意味着我们的函数会知道过滤器被调用时自动转义是否生效。我们用 `autoescape` 来决定输入数据是否需要经过 `django.utils.html.conditional_escape`。（在后一种情况下，我们使用恒等函数作为“转义”函数。）`conditional_escape()` 函数类似 `escape()`，区别在于它只转义**不是** `SafeData` 实例的输入。如果把 `SafeData` 实例传给 `conditional_escape()`，数据会原样返回。

   最后，在上面的示例中，我们记得把结果标记为安全，以便我们的 HTML 被直接插入模板而不被进一步转义。

   在这种情况下无需担心 `is_safe` 标志（尽管包含它也无妨）。每当你手动处理自动转义问题并返回安全字符串时，`is_safe` 标志都不会有任何改变。

> **警告**
>
> 复用内置过滤器时避免 XSS 漏洞
>
> Django 的内置过滤器默认 `autoescape=True`，以获得恰当的自动转义行为并避免跨站脚本漏洞。
>
> 在较早版本的 Django 中，复用 Django 内置过滤器时要小心，`autoescape` 默认为 `None`。你需要传入 `autoescape=True` 才能获得自动转义。
>
> 例如，如果你想编写一个名为 `urlize_and_linebreaks` 的自定义过滤器，组合 [`urlize`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatefilter-urlize) 和 [`linebreaksbr`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatefilter-linebreaksbr) 过滤器，该过滤器看起来会像：
>
> ```python
> from django.template.defaultfilters import linebreaksbr, urlize
>
>
> @register.filter(needs_autoescape=True)
> def urlize_and_linebreaks(text, autoescape=True):
>     return linebreaksbr(urlize(text, autoescape=autoescape), autoescape=autoescape)
> ```
>
> 那么：
>
> ```html+django
> {{ comment|urlize_and_linebreaks }}
> ```
>
> 将等价于：
>
> ```html+django
> {{ comment|urlize|linebreaksbr }}
> ```

### 过滤器与时区

如果你编写操作 [`datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime) 对象的自定义过滤器，通常应注册它并把 `expects_localtime` 标志设为 `True`：

```python
@register.filter(expects_localtime=True)
def businesshours(value):
    try:
        return 9 <= value.hour < 17
    except AttributeError:
        return ""
```

设置该标志后，如果你过滤器的第一个参数是带时区的 datetime，Django 会在适当时机根据[模板中时区转换规则](../../topics/i18n/timezones/index.md#time-zones-in-templates)把它转换为当前时区，然后再传给你的过滤器。

## 编写自定义模板标签

标签比过滤器更复杂，因为标签可以做任何事。Django 提供了许多快捷方式，让大多数类型的标签写起来更容易。我们首先探讨那些快捷方式，然后解释在快捷方式不够强大时如何从头编写一个标签。

### 简单标签

**django.template.Library.simple_tag()**

许多模板标签接受若干参数——字符串或模板变量——并在仅基于输入参数和一些外部信息做了一些处理之后返回结果。例如，一个 `current_time` 标签可能接受一个格式字符串，并以相应格式把时间作为字符串返回。

为了简化这类标签的创建，Django 提供了一个辅助函数 `simple_tag`。这个函数是 `django.template.Library` 的一个方法，它接受一个可接受任意数量参数的函数，把它包装进一个 `render` 函数以及上面提到的其它必要部分，并注册到模板系统中。

我们的 `current_time` 函数因此可以这样写：

```python
import datetime
from django import template

register = template.Library()

@register.simple_tag
def current_time(format_string):
    return datetime.datetime.now().strftime(format_string)
```

关于 `simple_tag` 辅助函数，有几点需要注意：

- 检查必需参数个数等工作在我们的函数被调用时已经完成了，所以我们不需要自己做。
- 参数周围的引号（如果有的话）已经被剥离了，所以我们收到的是一个普通字符串。
- 如果参数是模板变量，传给我们的函数的是该变量的当前值，而不是变量本身。

与其它标签工具不同，如果模板上下文处于自动转义模式，`simple_tag` 会通过 [`conditional_escape()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.html.conditional_escape) 传递其输出，以确保 HTML 正确并保护你免受 XSS 漏洞影响。

如果不希望进行额外转义，你需要使用 [`mark_safe()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.safestring.mark_safe)，前提是你绝对确定自己的代码不含 XSS 漏洞。对于构建小型 HTML 片段，强烈建议使用 [`format_html()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.html.format_html) 而不是 `mark_safe()`。

如果你的模板标签需要访问当前上下文，可以在注册标签时使用 `takes_context` 参数：

```python
@register.simple_tag(takes_context=True)
def current_time(context, format_string):
    timezone = context["timezone"]
    return your_get_current_time_method(timezone, format_string)
```

注意第一个参数*必须*叫作 `context`。

关于 `takes_context` 选项如何工作的更多信息，参见[包含标签](#howto-custom-template-tags-inclusion-tags)一节。

如果你需要重命名标签，可以为它提供一个自定义名称：

```python
register.simple_tag(lambda x: x - 1, name="minusone")

@register.simple_tag(name="minustwo")
def some_function(value):
    return value - 2
```

`simple_tag` 函数可以接受任意数量的位置参数或关键字参数。例如：

```python
@register.simple_tag
def my_tag(a, b, *args, **kwargs):
    warning = kwargs["warning"]
    profile = kwargs["profile"]
    ...
    return ...
```

然后在模板中，可以向该模板标签传递任意数量的参数，以空格分隔。和在 Python 中一样，关键字参数的值用等号（”`=`”）设置，并且必须放在位置参数之后。例如：

```html+django
{% my_tag 123 "abcd" book.title warning=message|lower profile=user.profile %}
```

可以把标签结果存入模板变量，而不是直接输出它。做法是使用 `as` 参数后跟变量名。这样做让你可以在自己认为合适的地方输出内容：

```html+django
{% current_time "%Y-%m-%d %I:%M %p" as the_time %}
<p>The time is {{ the_time }}.</p>
```

### 简单块标签

**django.template.Library.simple_block_tag()**

当需要把渲染后的模板的一部分传入自定义标签时，Django 提供了 `simple_block_tag` 辅助函数来完成这件事。与 [`simple_tag()`](#django.template.Library.simple_tag) 类似，这个函数接受一个自定义标签函数，但多了一个 `content` 参数，其中包含标签内部定义的已渲染内容。这让动态的模板片段可以轻松融入自定义标签。

例如，一个创建图表的自定义块标签可以像这样：

```python
from django import template
from myapp.charts import render_chart

register = template.Library()

@register.simple_block_tag
def chart(content):
    return render_chart(source=content)
```

`content` 参数包含 `{% chart %}` 和 `{% endchart %}` 标签之间的所有内容：

```html+django
{% chart %}
  digraph G {
      label = "Chart for {{ request.user }}"
      A -> {B C}
  }
{% endchart %}
```

如果 `content` 块内还有其它模板标签或变量，它们会在传给标签函数之前先被渲染。在上面的例子中，`render_chart` 被调用时 `request.user` 已经解析完毕。

块标签以 `end{name}` 关闭（例如 `endchart`）。这可以用 `end_name` 参数自定义：

```python
@register.simple_block_tag(end_name="endofchart")
def chart(content):
    return render_chart(source=content)
```

这将要求这样的模板定义：

```html+django
{% chart %}
  digraph G {
      label = "Chart for {{ request.user }}"
      A -> {B C}
  }
{% endofchart %}
```

关于 `simple_block_tag`，有几点需要注意：

- 第一个参数必须叫作 `content`，它将包含模板标签的内容，形式为渲染后的字符串。
- 传给标签的变量不包含在内容的渲染上下文中，这与使用 `{% with %}` 标签时不同。

就像[简单标签](#howto-custom-template-tags-simple-tags)一样，`simple_block_tag` 会：

- 校验参数的数量和质量。
- 必要时剥离参数中的引号。
- 相应地转义输出。
- 支持在注册时传入 `takes_context=True` 以访问上下文。注意在这种情况下，自定义函数的第一个参数*必须*叫作 `context`，而 `content` 必须紧随其后。
- 支持在注册时传入 `name` 参数来重命名标签。
- 支持接受任意数量的位置参数或关键字参数。
- 支持使用 `as` 变体把结果存入模板变量。

> **内容转义**
>
> `simple_block_tag` 在自动转义方面与 `simple_tag` 表现类似。关于转义与安全性的细节，请参考 `simple_tag`。由于 `content` 参数已由 Django 渲染过，它已经被转义了。

#### 一个完整的例子

考虑一个自定义模板标签，它生成一个消息框，支持多个消息级别以及超出简单短语的内容。这可以用一个 `simple_block_tag` 实现如下：

**testapp/templatetags/testapptags.py**

```python
from django import template
from django.utils.html import format_html

register = template.Library()

@register.simple_block_tag(takes_context=True)
def msgbox(context, content, level):
    format_kwargs = {
        "level": level.lower(),
        "level_title": level.capitalize(),
        "content": content,
        "open": " open" if level.lower() == "error" else "",
        "site": context.get("site", "My Site"),
    }
    result = """
    <div class="msgbox {level}">
      <details{open}>
        <summary>
          <strong>{level_title}</strong>: Please read for <i>{site}</i>
        </summary>
        <p>
          {content}
        </p>
      </details>
    </div>
    """
    return format_html(result, **format_kwargs)
```

当与一个最小的视图和相应的模板配合使用时，如下所示：

**testapp/views.py**

```python
from django.shortcuts import render

def simpleblocktag_view(request):
    return render(request, "test.html", context={"site": "Important Site"})
```

**testapp/templates/test.html**

```html+django
{% extends "base.html" %}

{% load testapptags %}

{% block content %}

  {% msgbox level="error" %}
    Please fix all errors. Further documentation can be found at
    <a href="http://example.com">Docs</a>.
  {% endmsgbox %}

  {% msgbox level="info" %}
    More information at: <a href="http://othersite.com">Other Site</a>/
  {% endmsgbox %}

{% endblock %}
```

渲染输出会生成以下 HTML：

```html
<div class="msgbox error">
  <details open>
    <summary>
      <strong>Error</strong>: Please read for <i>Important Site</i>
    </summary>
    <p>
      Please fix all errors. Further documentation can be found at
      <a href="http://example.com">Docs</a>.
    </p>
  </details>
</div>

<div class="msgbox info">
  <details>
    <summary>
      <strong>Info</strong>: Please read for <i>Important Site</i>
    </summary>
    <p>
      More information at: <a href="http://othersite.com">Other Site</a>
    </p>
  </details>
</div>
```

### 包含标签

**django.template.Library.inclusion_tag()**

另一种常见的模板标签是通过渲染*另一个*模板来展示某些数据。例如，Django 的 admin 界面使用自定义模板标签在 “add/change” 表单页底部显示按钮。那些按钮看起来总是一样，但链接目标会根据正在编辑的对象而变化——所以它们是用一个小模板填充当前对象细节的完美案例。（在 admin 中，这就是 `submit_row` 标签。）

这类标签被称为“包含标签”。

编写包含标签大概最好用示例来演示。我们来写一个标签，为给定的 `Poll` 对象输出一个选项列表，就像[教程](../../intro/tutorial02/index.md#creating-models)中创建的那样。我们将这样使用该标签：

```html+django
{% show_results poll %}
```

……输出会是这样的：

```html
<ul>
  <li>First choice</li>
  <li>Second choice</li>
  <li>Third choice</li>
</ul>
```

首先，定义接受参数并为结果生成数据字典的函数。这里的关键点是，我们只需要返回一个字典，而不是更复杂的东西。它将作为模板片段的模板上下文。例如：

```python
def show_results(poll):
    choices = poll.choice_set.all()
    return {"choices": choices}
```

接下来，创建用于渲染标签输出的模板。这个模板是标签的固定特性：它由标签编写者指定，而不是模板设计者。按照我们的例子，这个模板非常短：

```html+django
<ul>
{% for choice in choices %}
    <li> {{ choice }} </li>
{% endfor %}
</ul>
```

现在，通过在 `Library` 对象上调用 `inclusion_tag()` 方法创建并注册包含标签。按照我们的例子，如果上面的模板位于模板加载器会搜索的某个目录中，文件名为 `results.html`，我们会这样注册标签：

```python
# Here, register is a django.template.Library instance, as before
@register.inclusion_tag("results.html")
def show_results(poll): ...
```

另一种方式是使用 [`django.template.Template`](https://docs.djangoproject.com/en/6.1/ref/templates/api/#django.template.Template) 实例注册包含标签：

```python
from django.template.loader import get_template

t = get_template("results.html")
register.inclusion_tag(t)(show_results)
```

……在初次创建该函数时。

有时，你的包含标签可能需要大量参数，这让模板作者传入所有参数并记住它们的顺序很痛苦。为解决这个问题，Django 为包含标签提供了一个 `takes_context` 选项。如果你在创建模板标签时指定 `takes_context`，该标签将没有必需参数，而底层的 Python 函数将有一个参数——即标签被调用时的模板上下文。

例如，假设你在写一个包含标签，它总是用于包含 `home_link` 和 `home_title` 变量的上下文中，这两个变量指向主页。Python 函数看起来会是这样：

```python
@register.inclusion_tag("link.html", takes_context=True)
def jump_link(context):
    return {
        "link": context["home_link"],
        "title": context["home_title"],
    }
```

注意函数的第一个参数*必须*叫作 `context`。

在那行 `register.inclusion_tag()` 中，我们指定了 `takes_context=True` 和模板名称。模板 `link.html` 可能看起来像这样：

```html+django
Jump directly to <a href="{{ link }}">{{ title }}</a>.
```

然后，每当你想使用那个自定义标签时，加载它的库并不带任何参数地调用它，像这样：

```html+django
{% jump_link %}
```

注意当你使用 `takes_context=True` 时，不需要向模板标签传递参数。它会自动获得对上下文的访问权。

`takes_context` 参数默认为 `False`。当它设为 `True` 时，标签会收到上下文对象，如本例所示。这就是本例与前一个 `inclusion_tag` 示例之间唯一的区别。

`inclusion_tag` 函数可以接受任意数量的位置参数或关键字参数。例如：

```python
@register.inclusion_tag("my_template.html")
def my_tag(a, b, *args, **kwargs):
    warning = kwargs["warning"]
    profile = kwargs["profile"]
    ...
    return ...
```

然后在模板中，可以向该模板标签传递任意数量的参数，以空格分隔。和在 Python 中一样，关键字参数的值用等号（”`=`”）设置，并且必须放在位置参数之后。例如：

```html+django
{% my_tag 123 "abcd" book.title warning=message|lower profile=user.profile %}
```

### 高级自定义模板标签

有时，用于创建自定义模板标签的基本功能还不够。别担心，Django 让你完全访问从头构建模板标签所需的内部机制。

### 快速概览

模板系统分两步工作：编译和渲染。要定义自定义模板标签，你需要指定编译如何工作以及渲染如何工作。

当 Django 编译模板时，它把原始模板文本拆分成*节点*。每个节点都是 `django.template.Node` 的实例，并有一个 `render()` 方法。编译后的模板是一个 `Node` 对象的列表。当你对编译后的模板对象调用 `render()` 时，模板会用给定的上下文调用其节点列表中每个 `Node` 的 `render()`。所有结果被拼接在一起，形成模板的输出。

因此，要定义自定义模板标签，你需要指定原始模板标签如何被转换为 `Node`（编译函数），以及该节点的 `render()` 方法做什么。

### 编写编译函数

对于模板解析器遇到的每个模板标签，它都会用标签内容和解析器对象本身调用一个 Python 函数。这个函数负责根据标签内容返回一个 `Node` 实例。

例如，我们来写一个我们自己的模板标签 `{% current_time %}` 的完整实现，它显示当前日期／时间，按照标签中给定的参数以 [`strftime()`](https://docs.python.org/3/library/time.html#time.strftime) 语法格式化。在动手之前先决定标签语法是个好主意。在我们的例子中，假设该标签应当这样使用：

```html+django
<p>The time is {% current_time "%Y-%m-%d %I:%M %p" %}.</p>
```

这个函数的解析器应当抓取参数并创建一个 `Node` 对象：

```python
from django import template

def do_current_time(parser, token):
    try:
        # split_contents() knows not to split quoted strings.
        tag_name, format_string = token.split_contents()
    except ValueError:
        raise template.TemplateSyntaxError(
            "%r tag requires a single argument" % token.contents.split()[0]
        )
    if not (format_string[0] == format_string[-1] and format_string[0] in ('"', "'")):
        raise template.TemplateSyntaxError(
            "%r tag's argument should be in quotes" % tag_name
        )
    return CurrentTimeNode(format_string[1:-1])
```

说明：

- `parser` 是模板解析器对象。在本例中我们不需要它。
- `token.contents` 是标签原始内容的字符串。在我们的例子中，它是 `'current_time "%Y-%m-%d %I:%M %p"'`。
- `token.split_contents()` 方法按空格分隔参数，同时保持带引号的字符串完整。更直接的 `token.contents.split()` 就不那么健壮，因为它会天真地在*所有*空格处分割，包括引号字符串内部的空格。始终使用 `token.split_contents()` 是个好主意。
- 这个函数负责对任何语法错误抛出 `django.template.TemplateSyntaxError`，并带上有用的消息。
- `TemplateSyntaxError` 异常使用 `tag_name` 变量。不要在错误消息中硬编码标签的名称，因为那会把标签的名称与你的函数耦合起来。`token.contents.split()[0]` *总是*你的标签的名称——即使标签没有参数。
- 该函数返回一个 `CurrentTimeNode`，其中包含该节点需要了解的关于此标签的所有信息。在这个例子中，它传入参数——`"%Y-%m-%d %I:%M %p"`。模板标签前后的引号已通过 `format_string[1:-1]` 被移除。
- 解析过程非常底层。Django 开发者曾尝试在这个解析系统之上编写小型框架，使用 EBNF 文法之类的方法，但那些实验让模板引擎太慢了。它之所以底层，是因为那样最快。

### 编写渲染器

编写自定义标签的第二步是定义一个带有 `render()` 方法的 `Node` 子类。

继续上面的例子，我们需要定义 `CurrentTimeNode`：

```python
import datetime
from django import template

class CurrentTimeNode(template.Node):
    def __init__(self, format_string):
        self.format_string = format_string

    def render(self, context):
        return datetime.datetime.now().strftime(self.format_string)
```

说明：

- `__init__()` 从 `do_current_time()` 获得 `format_string`。始终通过 `Node` 的 `__init__()` 把任何选项／参数／实参传给 `Node`。
- `render()` 方法是实际工作发生的地方。
- `render()` 通常应当静默失败，尤其是在生产环境中。不过在有些情况下，特别是当 `context.template.engine.debug` 为 `True` 时，这个方法可以抛出异常以便于调试。例如，若干核心标签在收到错误数量或类型的参数时会抛出 `django.template.TemplateSyntaxError`。

最终，这种编译与渲染的解耦带来了高效的模板系统，因为一个模板可以渲染多个上下文而不必被多次解析。

### 自动转义注意事项

模板标签的输出**不会**自动经过自动转义过滤器（如前所述，[`simple_tag()`](#django.template.Library.simple_tag) 除外）。然而，在编写模板标签时，你仍应记住几件事。

如果你的模板标签的 `render()` 方法把结果存入上下文变量（而不是以字符串形式返回结果），它应当注意在合适的时候调用 `mark_safe()`。当该变量最终被渲染时，它会受当时生效的自动转义设置影响，因此本应免受进一步转义的内容需要被标记为安全。

另外，如果你的模板标签创建了一个新上下文来执行某些子渲染，请把自动转义属性设为当前上下文的值。`Context` 类的 `__init__` 方法接受一个名为 `autoescape` 的参数，你可以用于此目的。例如：

```python
from django.template import Context

def render(self, context):
    # ...
    new_context = Context({"var": obj}, autoescape=context.autoescape)
    # ... Do something with new_context ...
```

这不是很常见的情况，但如果你自己渲染模板，它很有用。例如：

```python
def render(self, context):
    t = context.template.engine.get_template("small_fragment.html")
    return t.render(Context({"var": obj}, autoescape=context.autoescape))
```

在这个例子中，如果我们忘了把当前的 `context.autoescape` 值传给新的 `Context`，结果将*总是*被自动转义；如果该模板标签用在 [`{% autoescape off %}`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-autoescape) 块内，这可能不是期望的行为。

### 线程安全注意事项

节点一旦被解析，它的 `render` 方法就可能被调用任意多次。由于 Django 有时运行在多线程环境中，单个节点可能同时用不同的上下文响应两个不同的请求进行渲染。因此，确保你的模板标签是线程安全的很重要。

要确保你的模板标签是线程安全的，你绝不应把状态信息存储在节点本身上。例如，Django 提供了一个内置的 [`cycle`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-cycle) 模板标签，它在每次渲染时在一组给定字符串中轮转：

```html+django
{% for o in some_list %}
    <tr class="{% cycle 'row1' 'row2' %}">
        ...
    </tr>
{% endfor %}
```

`CycleNode` 的一个天真实现可能像这样：

```python
import itertools
from django import template

class CycleNode(template.Node):
    def __init__(self, cyclevars):
        self.cycle_iter = itertools.cycle(cyclevars)

    def render(self, context):
        return next(self.cycle_iter)
```

但是，假设我们有两个模板同时渲染上面的模板片段：

1. 线程 1 执行它的第一次循环迭代，`CycleNode.render()` 返回 ‘row1’
2. 线程 2 执行它的第一次循环迭代，`CycleNode.render()` 返回 ‘row2’
3. 线程 1 执行它的第二次循环迭代，`CycleNode.render()` 返回 ‘row1’
4. 线程 2 执行它的第二次循环迭代，`CycleNode.render()` 返回 ‘row2’

CycleNode 在迭代，但它是全局地迭代。就线程 1 和线程 2 而言，它总是返回相同的值。这不是我们想要的！

为解决这个问题，Django 提供了一个 `render_context`，它与当前正在渲染的模板的 `context` 相关联。`render_context` 的行为像一个 Python 字典，应当用于在 `render` 方法的多次调用之间存储 `Node` 状态。

我们来重构 `CycleNode` 的实现，以使用 `render_context`：

```python
class CycleNode(template.Node):
    def __init__(self, cyclevars):
        self.cyclevars = cyclevars

    def render(self, context):
        if self not in context.render_context:
            context.render_context[self] = itertools.cycle(self.cyclevars)
        cycle_iter = context.render_context[self]
        return next(cycle_iter)
```

注意，把在 `Node` 整个生命周期内不会改变的全局信息存为属性是完全安全的。就 `CycleNode` 而言，`cyclevars` 参数在 `Node` 被实例化之后不会改变，所以我们不需要把它放进 `render_context`。但特定于当前正在渲染的模板的状态信息，例如 `CycleNode` 的当前迭代，应当存储在 `render_context` 中。

> **注意**
>
> 注意我们如何用 `self` 在 `render_context` 中限定 `CycleNode` 特有的信息。一个给定模板中可能有多个 `CycleNode`，所以我们需要小心，不要覆盖另一个节点的状态信息。最简单的方法是始终使用 `self` 作为 `render_context` 的键。如果你要跟踪多个状态变量，请把 `render_context[self]` 做成一个字典。

### 注册标签

最后，把标签注册到你的模块的 `Library` 实例中，如上面[编写自定义模板标签](#howto-writing-custom-template-tags)所述。例如：

```python
register.tag("current_time", do_current_time)
```

`tag()` 方法接受两个参数：

1. 模板标签的名称——一个字符串。如果省略，将使用编译函数的名称。
2. 编译函数——一个 Python 函数（不是函数名称的字符串）。

与过滤器注册一样，也可以把它用作装饰器：

```python
@register.tag(name="current_time")
def do_current_time(parser, token): ...

@register.tag
def shout(parser, token): ...
```

如果你像上面第二个例子那样省略 `name` 参数，Django 会把函数名用作标签名。

### 向标签传递模板变量

虽然你可以用 `token.split_contents()` 向模板标签传递任意数量的参数，但这些参数都会被当作字符串字面量解包。要把动态内容（模板变量）作为参数传给模板标签，需要多做一点工作。

前面的例子把当前时间格式化成字符串并返回该字符串，但假设你想传入某个对象上的 [`DateTimeField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.DateTimeField)，让模板标签格式化该日期时间：

```html+django
<p>This post was last updated at {% format_time blog_entry.date_updated "%Y-%m-%d %I:%M %p" %}.</p>
```

最初，`token.split_contents()` 会返回三个值：

1. 标签名 `format_time`。
2. 字符串 `'blog_entry.date_updated'`（不带周围的引号）。
3. 格式化字符串 `'"%Y-%m-%d %I:%M %p"'`。`split_contents()` 的返回值会包含这类字符串字面量前后的引号。

现在你的标签应当开始看起来像这样：

```python
from django import template

def do_format_time(parser, token):
    try:
        # split_contents() knows not to split quoted strings.
        tag_name, date_to_be_formatted, format_string = token.split_contents()
    except ValueError:
        raise template.TemplateSyntaxError(
            "%r tag requires exactly two arguments" % token.contents.split()[0]
        )
    if not (format_string[0] == format_string[-1] and format_string[0] in ('"', "'")):
        raise template.TemplateSyntaxError(
            "%r tag's argument should be in quotes" % tag_name
        )
    return FormatTimeNode(date_to_be_formatted, format_string[1:-1])
```

你还必须修改渲染器，以获取 `blog_entry` 对象的 `date_updated` 属性的实际内容。这可以通过使用 `django.template` 中的 `Variable()` 类来完成。

要使用 `Variable` 类，用待解析变量的名称实例化它，然后调用 `variable.resolve(context)`。例如：

```python
class FormatTimeNode(template.Node):
    def __init__(self, date_to_be_formatted, format_string):
        self.date_to_be_formatted = template.Variable(date_to_be_formatted)
        self.format_string = format_string

    def render(self, context):
        try:
            actual_date = self.date_to_be_formatted.resolve(context)
            return actual_date.strftime(self.format_string)
        except template.VariableDoesNotExist:
            return ""
```

如果变量解析无法在页面当前上下文中解析传给它的字符串，它会抛出 `VariableDoesNotExist` 异常。

### 在上下文中设置变量

上面的例子输出一个值。一般来说，如果你的模板标签设置模板变量而不是输出值，会更灵活。这样，模板作者就可以复用你的模板标签所创建的值。

要在上下文中设置变量，请在 `render()` 方法中对上下文对象使用字典赋值。下面是 `CurrentTimeNode` 的一个更新版本，它设置模板变量 `current_time` 而不是输出它：

```python
import datetime
from django import template

class CurrentTimeNode2(template.Node):
    def __init__(self, format_string):
        self.format_string = format_string

    def render(self, context):
        context["current_time"] = datetime.datetime.now().strftime(self.format_string)
        return ""
```

注意 `render()` 返回空字符串。`render()` 应当总是返回字符串输出。如果模板标签只做设置变量这一件事，`render()` 应当返回空字符串。

下面是你如何使用这个新版本的标签：

```html+django
{% current_time "%Y-%m-%d %I:%M %p" %}<p>The time is {{ current_time }}.</p>
```

> **上下文中的变量作用域**
>
> 在上下文中设置的任何变量只在模板中它被赋值的同一个 `block` 内可用。这个行为是有意的；它为变量提供了一个作用域，使它们不会与其它块中的上下文冲突。

但是，`CurrentTimeNode2` 有个问题：变量名 `current_time` 是硬编码的。这意味着你需要确保模板的其它任何地方都不使用 `{{ current_time }}`，因为 `{% current_time %}` 会盲目覆盖该变量的值。更干净的解决办法是让模板标签指定输出变量的名称，像这样：

```html+django
{% current_time "%Y-%m-%d %I:%M %p" as my_current_time %}
<p>The current time is {{ my_current_time }}.</p>
```

要做到这一点，你需要重构编译函数和 `Node` 类，像这样：

```python
import re

class CurrentTimeNode3(template.Node):
    def __init__(self, format_string, var_name):
        self.format_string = format_string
        self.var_name = var_name

    def render(self, context):
        context[self.var_name] = datetime.datetime.now().strftime(self.format_string)
        return ""

def do_current_time(parser, token):
    # This version uses a regular expression to parse tag contents.
    try:
        # Splitting by None == splitting by spaces.
        tag_name, arg = token.contents.split(None, 1)
    except ValueError:
        raise template.TemplateSyntaxError(
            "%r tag requires arguments" % token.contents.split()[0]
        )
    m = re.search(r"(.*?) as (\w+)", arg)
    if not m:
        raise template.TemplateSyntaxError("%r tag had invalid arguments" % tag_name)
    format_string, var_name = m.groups()
    if not (format_string[0] == format_string[-1] and format_string[0] in ('"', "'")):
        raise template.TemplateSyntaxError(
            "%r tag's argument should be in quotes" % tag_name
        )
    return CurrentTimeNode3(format_string[1:-1], var_name)
```

这里的区别是 `do_current_time()` 抓取格式字符串和变量名，把两者都传给 `CurrentTimeNode3`。

最后，如果你只需要为自己的上下文更新型模板标签提供简单语法，考虑使用 [`simple_tag()`](#django.template.Library.simple_tag) 快捷方式，它支持把标签结果赋给模板变量。

### 解析直到另一个块标签

模板标签可以协同工作。例如，标准的 [`{% comment %}`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-comment) 标签隐藏直到 `{% endcomment %}` 之前的所有内容。要创建这样的模板标签，请在编译函数中使用 `parser.parse()`。

下面是 `{% comment %}` 标签的一个简化实现可能的样子：

```python
def do_comment(parser, token):
    nodelist = parser.parse(("endcomment",))
    parser.delete_first_token()
    return CommentNode()

class CommentNode(template.Node):
    def render(self, context):
        return ""
```

> **注意**
>
> [`{% comment %}`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-comment) 的实际实现略有不同，它允许在 `{% comment %}` 和 `{% endcomment %}` 之间出现损坏的模板标签。它通过调用 `parser.skip_past('endcomment')` 而不是 `parser.parse(('endcomment',))` 再跟上 `parser.delete_first_token()` 来做到这一点，从而避免生成节点列表。

`parser.parse()` 接受一个块标签名称的元组，表示*解析到哪些标签为止*。它返回一个 `django.template.NodeList` 实例，即解析器在遇到元组中命名的任何标签*之前*遇到的所有 `Node` 对象的列表。

在上面例子中的 `"nodelist = parser.parse(('endcomment',))"` 里，`nodelist` 是 `{% comment %}` 和 `{% endcomment %}` 之间所有节点的列表，不含 `{% comment %}` 和 `{% endcomment %}` 本身。

调用 `parser.parse()` 之后，解析器还没有“消耗”`{% endcomment %}` 标签，所以代码需要显式调用 `parser.delete_first_token()`。

`CommentNode.render()` 返回空字符串。`{% comment %}` 和 `{% endcomment %}` 之间的任何内容都被忽略。

### 解析直到另一个块标签，并保存内容

在前面的例子中，`do_comment()` 丢弃了 `{% comment %}` 和 `{% endcomment %}` 之间的所有内容。除了这样做，还可以对块标签之间的代码做点什么。

例如，这里有一个自定义模板标签 `{% upper %}`，它把它自己与 `{% endupper %}` 之间的所有内容转换为大写。

用法：

```html+django
{% upper %}This will appear in uppercase, {{ your_name }}.{% endupper %}
```

与前一个例子一样，我们使用 `parser.parse()`。但这次，我们把得到的 `nodelist` 传给 `Node`：

```python
def do_upper(parser, token):
    nodelist = parser.parse(("endupper",))
    parser.delete_first_token()
    return UpperNode(nodelist)

class UpperNode(template.Node):
    def __init__(self, nodelist):
        self.nodelist = nodelist

    def render(self, context):
        output = self.nodelist.render(context)
        return output.upper()
```

这里唯一的新概念是 `UpperNode.render()` 中的 `self.nodelist.render(context)`。

关于更复杂的渲染示例，参见 [django/template/defaulttags.py](https://github.com/django/django/blob/main/django/template/defaulttags.py) 中 [`{% for %}`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-for) 的源代码，以及 [django/template/smartif.py](https://github.com/django/django/blob/main/django/template/smartif.py) 中 [`{% if %}`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-if) 的源代码。
