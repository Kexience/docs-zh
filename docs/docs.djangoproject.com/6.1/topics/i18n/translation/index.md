---
source_url: https://docs.djangoproject.com/en/6.1/topics/i18n/translation/
source_hash: sha256:d8e5c43cd65a4bcd09d6e951ab68e43349aa22d2b406b9c3382247fb3e2313f8
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 翻译

## 概述

为了让 Django 项目可翻译，你必须在 Python 代码和模板中添加少量钩子。这些钩子称为[翻译字符串](../index.md#term-translation-string)。它们告诉 Django：“这段文本应当翻译成最终用户的语言，如果该语言中存在这段文本的翻译。”标记可翻译字符串是你的职责；系统只能翻译它已知的字符串。

接着，Django 提供了工具把这些翻译字符串提取到一个[消息文件](../index.md#term-message-file)中。这个文件是译者以目标语言提供翻译字符串对应内容的一种便捷方式。译者填写好消息文件后，必须对其进行编译。这一过程依赖 GNU gettext 工具集。

完成之后，Django 会根据用户的语言偏好，为每种可用语言即时地翻译 Web 应用。

Django 的国际化钩子默认开启，这意味着框架的某些位置会有一些与 i18n 相关的开销。如果你不使用国际化，就应当花两秒钟在配置文件中设置 [`USE_I18N = False`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-USE_I18N)。这样 Django 会做一些优化，不再加载国际化机制。

> **注意**
>
> 请确保你已为项目激活了翻译（最快的方法是检查 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 中是否包含 [`django.middleware.locale.LocaleMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.middleware.locale.LocaleMiddleware)）。如果还没有，请参见 [Django 如何发现语言偏好](#how-django-discovers-language-preference)。

## 国际化：在 Python 代码中

### 标准翻译

使用函数 [`gettext()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.translation.gettext) 指定翻译字符串。惯例是把它导入为更短的别名 `_`，以少打些字。

> **注意**
>
> Python 标准库的 `gettext` 模块会把 `_()` 安装到全局命名空间，作为 `gettext()` 的别名。在 Django 中，出于几个原因，我们选择不遵循这一做法：
>
> 1. 有时，你应当把 [`gettext_lazy()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.translation.gettext_lazy) 用作特定文件的默认翻译方法。如果全局命名空间中没有 `_()`，开发者就必须思考哪个翻译函数最合适。
> 2. 下划线字符（`_`）在 Python 交互式 shell 和 doctest 测试中用于表示“上一个结果”。安装全局的 `_()` 函数会造成干扰。显式地把 `gettext()` 导入为 `_()` 可以避免这个问题。

> **哪些函数可以别名为 `_`？**
>
> 由于 `xgettext`（[`makemessages`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-makemessages) 使用它）的工作方式，只有接受单个字符串参数的函数才能导入为 `_`：
>
> - [`gettext()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.translation.gettext)
> - [`gettext_lazy()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.translation.gettext_lazy)

在这个示例中，文本 `"Welcome to my site."` 被标记为翻译字符串：

```python
from django.http import HttpResponse
from django.utils.translation import gettext as _

def my_view(request):
    output = _("Welcome to my site.")
    return HttpResponse(output)
```

你也可以不用别名编写这段代码。这个示例与前一个完全相同：

```python
from django.http import HttpResponse
from django.utils.translation import gettext

def my_view(request):
    output = gettext("Welcome to my site.")
    return HttpResponse(output)
```

翻译作用于计算出的值。这个示例与前两个完全相同：

```python
def my_view(request):
    words = ["Welcome", "to", "my", "site."]
    output = _(" ".join(words))
    return HttpResponse(output)
```

翻译作用于变量。同样，这里有一个完全相同的示例：

```python
def my_view(request):
    sentence = "Welcome to my site."
    output = _(sentence)
    return HttpResponse(output)
```

（像前两个示例那样使用变量或计算值，需要注意的是 Django 的翻译字符串检测工具 [`django-admin makemessages`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-makemessages) 无法找到这些字符串。关于 [`makemessages`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-makemessages) 的更多内容见后文。）

传给 `_()` 或 `gettext()` 的字符串可以带有占位符，使用 Python 标准的命名字符串插值语法指定。例如：

```python
def my_view(request, m, d):
    output = _("Today is %(month)s %(day)s.") % {"month": m, "day": d}
    return HttpResponse(output)
```

这种技术允许特定语言的译文重新排列占位符文本。例如，英文译文可能是 `"Today is November 26."`，而西班牙文译文可能是 `"Hoy es 26 de noviembre."`——月份和日的占位符位置互换。

因此，只要你有多个参数，就应当使用命名字符串插值（例如 `%(day)s`）而不是位置插值（例如 `%s` 或 `%d`）。如果使用位置插值，译文就无法重新排列占位符文本。

由于字符串提取由 `xgettext` 命令完成，Django 只支持 `gettext` 支持的语法。Python 的 [f-string](https://docs.python.org/3/reference/lexical_analysis.html#f-strings) 不能直接与 `gettext` 函数一起使用，因为 f-string 表达式在到达 `gettext` 之前就已求值。这意味着 `_(f"Welcome {name}")` 不会按预期工作，因为变量在翻译发生之前就被替换了。请改用命名字符串插值：

```python
# Good
_("Welcome %(name)s") % {"name": name}

# Good
_("Welcome {name}").format(name=name)

# Bad
_(f"Welcome {name}")  # f-string evaluated before translation.
```

JavaScript 模板字符串需要 `gettext` 0.21+。

### 给译者的注释

如果你想给译者提供关于某个可翻译字符串的提示，可以在字符串前一行添加以 `Translators` 关键字开头的注释，例如：

```python
def my_view(request):
    # Translators: This message appears on the home page only
    output = gettext("Welcome to my site.")
```

该注释随后会出现在生成的 `.po` 文件中，关联到位于它下方的可翻译结构，也应会被大多数翻译工具显示。

> **注意**
>
> 顺带说明，下面是生成的 `.po` 文件中相应的片段：
>
> ```po
> #. Translators: This message appears on the home page only
> # path/to/python/file.py:123
> msgid "Welcome to my site."
> msgstr ""
> ```

这在模板中同样有效。更多细节请参见[模板中给译者的注释](#translator-comments-in-templates)。

### 把字符串标记为不翻译

使用函数 [`django.utils.translation.gettext_noop()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.translation.gettext_noop) 把字符串标记为翻译字符串但不翻译它。该字符串稍后从变量翻译。

如果你有一些常量字符串，因为它们要在系统或用户之间交换（例如数据库中的字符串）而应当以源语言存储，但应当在尽可能晚的时刻（例如把字符串呈现给用户时）才翻译，就可以使用这个函数。

### 复数形式

使用函数 [`django.utils.translation.ngettext()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.translation.ngettext) 指定复数形式的消息。

`ngettext()` 接受三个参数：单数翻译字符串、复数翻译字符串和对象数量。

当你的 Django 应用需要本地化到这样的语言时，这个函数很有用：这些语言中[复数形式](https://www.gnu.org/software/gettext/manual/gettext.html#Plural-forms)的数量和复杂程度都超过英语所用的两种形式（“object”用于单数，“objects”用于 `count` 不等于一的全部情况，无论其值是多少。）

例如：

```python
from django.http import HttpResponse
from django.utils.translation import ngettext

def hello_world(request, count):
    page = ngettext(
        "there is %(count)d object",
        "there are %(count)d objects",
        count,
    ) % {
        "count": count,
    }
    return HttpResponse(page)
```

在这个示例中，对象数量以 `count` 变量的形式传给各翻译语言。

注意，复数形式很复杂，而且在每种语言中的工作方式不同。把 `count` 与 1 比较并不总是正确的规则。这段代码看起来精巧，但对某些语言会产生错误的结果：

```python
from django.utils.translation import ngettext
from myapp.models import Report

count = Report.objects.count()
if count == 1:
    name = Report._meta.verbose_name
else:
    name = Report._meta.verbose_name_plural

text = ngettext(
    "There is %(count)d %(name)s available.",
    "There are %(count)d %(name)s available.",
    count,
) % {"count": count, "name": name}
```

不要试图实现你自己的单复数逻辑；它不会正确。遇到这种情况，可以考虑如下做法：

```python
text = ngettext(
    "There is %(count)d %(name)s object available.",
    "There are %(count)d %(name)s objects available.",
    count,
) % {
    "count": count,
    "name": Report._meta.verbose_name,
}
```

> **注意**
>
> 使用 `ngettext()` 时，请确保为字面量中包含的每个外推变量使用同一个名称。在上面的示例中，注意我们在两个翻译字符串中都使用了 `name` 这个 Python 变量。下面这个示例除了如前所述在某些语言中不正确之外，还会失败：
>
> ```python
> text = ngettext(
>     "There is %(count)d %(name)s available.",
>     "There are %(count)d %(plural_name)s available.",
>     count,
> ) % {
>     "count": Report.objects.count(),
>     "name": Report._meta.verbose_name,
>     "plural_name": Report._meta.verbose_name_plural,
> }
> ```
>
> 运行 [`django-admin
> compilemessages`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-compilemessages) 时你会得到错误：
>
> ```pytb
> a format specification for argument 'name', as in 'msgstr[0]', doesn't exist in 'msgid'
> ```

### 上下文标记

有时词有多个含义，例如英语中的 `"May"`，它既指月份名，也指一个动词。为了让译者能够在不同上下文中正确翻译这些词，你可以使用 [`django.utils.translation.pgettext()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.translation.pgettext) 函数，或者当字符串需要复数形式时使用 [`django.utils.translation.npgettext()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.translation.npgettext) 函数。两者都以一个上下文字符串作为第一个变量。

在生成的 `.po` 文件中，同一字符串有多少个不同的上下文标记，它就会出现多少次（上下文会出现在 `msgctxt` 行上），从而让译者可以为每一处给出不同的译文。

例如：

```python
from django.utils.translation import pgettext

month = pgettext("month name", "May")
```

或者：

```python
from django.db import models
from django.utils.translation import pgettext_lazy

class MyThing(models.Model):
    name = models.CharField(
        help_text=pgettext_lazy("help text for MyThing model", "This is the help text")
    )
```

在 `.po` 文件中会显示为：

```po
msgctxt "month name"
msgid "May"
msgstr ""
```

上下文标记也受 [`translate`](#std-templatetag-translate) 和 [`blocktranslate`](#std-templatetag-blocktranslate) 模板标签支持。

### 惰性翻译

使用 [`django.utils.translation`](https://docs.djangoproject.com/en/6.1/ref/utils/#module-django.utils.translation) 中翻译函数的惰性版本（很容易通过名称中的 `lazy` 后缀识别）来惰性翻译字符串——在被访问时翻译，而不是在被调用时翻译。

这些函数存储的是对字符串的惰性引用——而不是实际的译文。真正的翻译会在该字符串于字符串上下文中使用时（例如在模板渲染时）完成。

当对这些函数的调用位于模块加载时执行的代码路径中时，这一点至关重要。

在定义模型、表单和模型表单时很容易出现这种情况，因为 Django 实现它们的方式使其字段实际上是类级属性。因此，在以下情况下务必使用惰性翻译：

#### 模型字段和关系的 `verbose_name` 与 `help_text` 选项值

例如，要翻译下面模型中 *name* 字段的帮助文本，请这样做：

```python
from django.db import models
from django.utils.translation import gettext_lazy as _

class MyThing(models.Model):
    name = models.CharField(help_text=_("This is the help text"))
```

你可以通过 [`verbose_name`](https://docs.djangoproject.com/en/6.1/ref/models/options/#django.db.models.Options.verbose_name) 选项，把 [`ForeignKey`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ForeignKey)、[`ManyToManyField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ManyToManyField) 或 [`OneToOneField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.OneToOneField) 关系的名称标记为可翻译：

```python
class MyThing(models.Model):
    kind = models.ForeignKey(
        ThingKind,
        on_delete=models.CASCADE,
        related_name="kinds",
        verbose_name=_("kind"),
    )
```

就像你在 [`verbose_name`](https://docs.djangoproject.com/en/6.1/ref/models/options/#django.db.models.Options.verbose_name) 中所做的那样，你应当为该关系提供一个以小写开头的详细名称文本，因为 Django 会在需要时自动把它转为标题式大小写。

#### 模型的 verbose name 值

建议始终显式提供 [`verbose_name`](https://docs.djangoproject.com/en/6.1/ref/models/options/#django.db.models.Options.verbose_name) 和 [`verbose_name_plural`](https://docs.djangoproject.com/en/6.1/ref/models/options/#django.db.models.Options.verbose_name_plural) 选项，而不要依赖 Django 通过查看模型类名所做的、以英语为中心且有些幼稚的兜底推断：

```python
from django.db import models
from django.utils.translation import gettext_lazy as _

class MyThing(models.Model):
    name = models.CharField(_("name"), help_text=_("This is the help text"))

    class Meta:
        verbose_name = _("my thing")
        verbose_name_plural = _("my things")
```

#### 模型方法的 `@display` 装饰器 `description` 参数

对于模型方法，你可以通过 [`display()`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.display) 装饰器的 `description` 参数向 Django 和管理后台提供译文：

```python
from django.contrib import admin
from django.db import models
from django.utils.translation import gettext_lazy as _

class MyThing(models.Model):
    kind = models.ForeignKey(
        ThingKind,
        on_delete=models.CASCADE,
        related_name="kinds",
        verbose_name=_("kind"),
    )

    @admin.display(description=_("Is it a mouse?"))
    def is_mouse(self):
        return self.kind.type == MOUSE_TYPE
```

### 使用惰性翻译对象

在其他 Django 代码中，凡是你可以使用字符串（[`str`](https://docs.python.org/3/builtins/stdtypes.html#str) 对象）的地方，都可以使用 `gettext_lazy()` 调用的结果，但它可能无法与任意的 Python 代码配合使用。例如，下面的代码不会工作，因为 [requests](https://pypi.org/project/requests/) 库不处理 `gettext_lazy` 对象：

```python
body = gettext_lazy("I \u2764 Django")  # (Unicode :heart:)
requests.post("https://example.com/send", data={"body": body})
```

你可以先把 `gettext_lazy()` 对象转换为文本字符串，再传给非 Django 代码，从而避免这类问题：

```python
requests.post("https://example.com/send", data={"body": str(body)})
```

如果你不喜欢冗长的 `gettext_lazy` 名称，可以像这样把它别名为 `_`（下划线）：

```python
from django.db import models
from django.utils.translation import gettext_lazy as _

class MyThing(models.Model):
    name = models.CharField(help_text=_("This is the help text"))
```

使用 `gettext_lazy()` 和 `ngettext_lazy()` 在模型和工具函数中标记字符串是常见操作。在代码的其他位置处理这些对象时，你应当确保不要意外地把它们转换成字符串，因为它们应当尽可能晚地转换（以便生效的是正确的区域设置）。这就必须使用下面介绍的辅助函数。

#### 惰性翻译与复数

对复数形式的字符串（`n[p]gettext_lazy`）使用惰性翻译时，通常你在定义字符串时并不知道 `number` 参数。因此，你可以用键名而不是整数作为 `number` 参数传入。随后在字符串插值期间，`number` 会用该键在字典中查找。示例如下：

```python
from django import forms
from django.core.exceptions import ValidationError
from django.utils.translation import ngettext_lazy

class MyForm(forms.Form):
    error_message = ngettext_lazy(
        "You only provided %(num)d argument",
        "You only provided %(num)d arguments",
        "num",
    )

    def clean(self):
        # ...
        if error:
            raise ValidationError(self.error_message % {"num": number})
```

如果字符串恰好包含一个无名占位符，你可以直接用 `number` 参数进行插值：

```python
class MyForm(forms.Form):
    error_message = ngettext_lazy(
        "You provided %d argument",
        "You provided %d arguments",
    )

    def clean(self):
        # ...
        if error:
            raise ValidationError(self.error_message % number)
```

#### 格式化字符串：`format_lazy()`

当 `format_string` 或传给 [`str.format()`](https://docs.python.org/3/builtins/stdtypes.html#str.format) 的任何参数包含惰性翻译对象时，Python 的 [`str.format()`](https://docs.python.org/3/builtins/stdtypes.html#str.format) 方法将无法工作。这时你可以改用 [`django.utils.text.format_lazy()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.text.format_lazy)，它会创建一个惰性对象，只有在结果被包含进字符串时才运行 `str.format()` 方法。例如：

```python
from django.utils.text import format_lazy
from django.utils.translation import gettext_lazy

...
name = gettext_lazy("John Lennon")
instrument = gettext_lazy("guitar")
result = format_lazy("{name}: {instrument}", name=name, instrument=instrument)
```

在这种情况下，`result` 中的惰性翻译只有在 `result` 本身被用于字符串中（通常是在模板渲染时）时才会被转换为字符串。

#### 惰性在延迟翻译中的其他用法

对于任何其他你希望延迟翻译、但必须把可翻译字符串作为参数传给另一个函数的情况，你可以自己把这个函数包在惰性调用里。例如：

```python
from django.utils.functional import lazy
from django.utils.translation import gettext_lazy as _

def to_lower(string):
    return string.lower()

to_lower_lazy = lazy(to_lower, str)
```

然后稍后：

```python
lazy_string = to_lower_lazy(_("My STRING!"))
```

### 语言的本地化名称

**get_language_info(*lang_code*)[[源码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/translation/__init__.py#L269)**

`get_language_info()` 函数提供关于语言的详细信息：

```pycon
>>> from django.utils.translation import activate, get_language_info
>>> activate("fr")
>>> li = get_language_info("de")
>>> print(li["name"], li["name_local"], li["name_translated"], li["bidi"])
German Deutsch Allemand False
```

字典的 `name`、`name_local` 和 `name_translated` 属性分别包含该语言的英文名称、该语言自身的名称，以及你当前激活语言中的名称。`bidi` 属性仅对双向语言为 True。

语言信息的来源是 `django.conf.locale` 模块。模板代码也可以类似地访问这些信息。见下文。

## 国际化：在模板代码中

[Django 模板](https://docs.djangoproject.com/en/6.1/ref/templates/language/)中的翻译使用两个模板标签，语法与 Python 代码中略有不同。为了让模板能使用这些标签，请在模板顶部附近放入 `{% load i18n %}`。与所有模板标签一样，这个标签需要在使用翻译的所有模板中加载，即使是那些从已经加载了 `i18n` 标签的其他模板继承而来的模板也一样。

> **警告**
>
> 翻译后的字符串在模板中渲染时不会被转义。这允许你在译文中包含 HTML，例如用于强调，但可能危险的字符（例如 `"`）也会被原样渲染。

### `translate` 模板标签

`{% translate %}` 模板标签翻译常量字符串（用单引号或双引号括起）或变量内容：

```html+django
<title>{% translate "This is the title." %}</title>
<title>{% translate myvar %}</title>
```

如果存在 `noop` 选项，变量查找仍会发生，但翻译会被跳过。这在“占位”那些将来需要翻译的内容时很有用：

```html+django
<title>{% translate "myvar" noop %}</title>
```

在内部，内联翻译使用 [`gettext()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.translation.gettext) 调用。

如果向该标签传入了模板变量（上面的 `myvar`），标签会先在运行时把该变量解析为字符串，然后在消息目录中查找该字符串。

不能在 `{% translate %}` 内的字符串中混用模板变量。如果你的翻译需要带变量（占位符）的字符串，请改用 [`{% blocktranslate %}`](#std-templatetag-blocktranslate)。

如果你想获取翻译后的字符串而不显示它，可以使用以下语法：

```html+django
{% translate "This is the title" as the_title %}

<title>{{ the_title }}</title>
<meta name="description" content="{{ the_title }}">
```

实际上，你会用它来获得一个可在模板中多处使用的字符串，或者让输出可作为其他模板标签或过滤器的参数：

```html+django
{% translate "starting point" as start %}
{% translate "end point" as end %}
{% translate "La Grande Boucle" as race %}

<h1>
  <a href="/" title="{% blocktranslate %}Back to '{{ race }}' homepage{% endblocktranslate %}">{{ race }}</a>
</h1>
<p>
{% for stage in tour_stages %}
    {% cycle start end %}: {{ stage }}{% if forloop.counter|divisibleby:2 %}<br>{% else %}, {% endif %}
{% endfor %}
</p>
```

`{% translate %}` 还通过 `context` 关键字支持[上下文标记](#contextual-markers)：

```html+django
{% translate "May" context "month name" %}
```

### `blocktranslate` 模板标签

与 [`translate`](#std-templatetag-translate) 标签相反，`blocktranslate` 标签允许你利用占位符，标记由字面量和变量内容组成的复杂句子以便翻译：

```html+django
{% blocktranslate %}This string will have {{ value }} inside.{% endblocktranslate %}
```

要翻译模板表达式——比如访问对象属性或使用模板过滤器——你需要把该表达式绑定到一个局部变量，以便在翻译块内使用。示例：

```html+django
{% blocktranslate with amount=article.price %}
That will cost $ {{ amount }}.
{% endblocktranslate %}

{% blocktranslate with myvar=value|filter %}
This will have {{ myvar }} inside.
{% endblocktranslate %}
```

你可以在单个 `blocktranslate` 标签内使用多个表达式：

```html+django
{% blocktranslate with book_t=book|title author_t=author|title %}
This is {{ book_t }} by {{ author_t }}
{% endblocktranslate %}
```

> **注意**
>
> 之前那种更冗长的格式仍然受支持：`{% blocktranslate with book|title as book_t and author|title as author_t %}`

其他块标签（例如 [`{% for %}`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-for) 或 [`{% if %}`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-if)）不允许出现在 `blocktranslate` 标签内。

如果解析某个块参数失败，`blocktranslate` 会通过 [`deactivate_all()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.translation.deactivate_all) 函数临时停用当前激活的语言，从而回退到默认语言。

这个标签也支持复数形式。使用方法：

- 指定并绑定一个名为 `count` 的计数值。这个值将用于选择正确的复数形式。
- 同时指定单数形式和复数形式，在 `{% blocktranslate %}` 和 `{% endblocktranslate %}` 标签之间用 `{% plural %}` 标签分隔它们。

一个示例：

```html+django
{% blocktranslate count counter=list|length %}
There is {{ counter }} {{ name }} object.
{% plural %}
There are {{ counter }} {{ name }} objects.
{% endblocktranslate %}
```

一个更复杂的示例：

```html+django
{% blocktranslate with amount=article.price count years=i.length %}
That will cost $ {{ amount }} per year.
{% plural %}
That will cost $ {{ amount }} per {{ years }} years.
{% endblocktranslate %}
```

当你同时使用复数形式功能，并且在计数值之外还把值绑定到局部变量时，请记住 `blocktranslate` 结构在内部会被转换为 `ngettext` 调用。这意味着[关于 ngettext 变量的注意事项](#pluralization-var-notes)同样适用。

反向 URL 查找无法在 `blocktranslate` 内进行，应当事先获取（并存储）：

```html+django
{% url 'path.to.view' arg arg2 as the_url %}
{% blocktranslate %}
This is a URL: {{ the_url }}
{% endblocktranslate %}
```

如果你想获取翻译后的字符串而不显示它，可以使用以下语法：

```html+django
{% blocktranslate asvar the_title %}The title is {{ title }}.{% endblocktranslate %}
<title>{{ the_title }}</title>
<meta name="description" content="{{ the_title }}">
```

实际上，你会用它来获得一个可在模板中多处使用的字符串，或者让输出可作为其他模板标签或过滤器的参数。

`{% blocktranslate %}` 还通过 `context` 关键字支持[上下文标记](#contextual-markers)：

```html+django
{% blocktranslate with name=user.username context "greeting" %}Hi {{ name }}{% endblocktranslate %}
```

`{% blocktranslate %}` 支持的另一个功能是 `trimmed` 选项。这个选项会去掉 `{% blocktranslate %}` 标签内容开头和结尾的换行符，替换每行开头和结尾的空白，并用空格字符把所有行合并为一行。这在为 `{% blocktranslate %}` 标签的内容缩进时非常有用，可以避免缩进字符最终出现在 `.po` 文件中的对应条目里，从而让翻译过程更轻松。

例如，下面的 `{% blocktranslate %}` 标签：

```html+django
{% blocktranslate trimmed %}
  First sentence.
  Second paragraph.
{% endblocktranslate %}
```

会在 `.po` 文件中产生条目 `"First sentence. Second paragraph."`；而如果未指定 `trimmed` 选项，则会产生 `"\n  First sentence.\n  Second paragraph.\n"`。

### 传给标签和过滤器的字符串字面量

你可以使用熟悉的 `_()` 语法，翻译作为参数传给标签和过滤器的字符串字面量：

```html+django
{% some_tag _("Page not found") value|yesno:_("yes,no") %}
```

在这种情况下，标签和过滤器看到的都是翻译后的字符串，因此它们无需了解翻译。

> **注意**
>
> 在这个示例中，传给翻译基础设施的字符串是 `"yes,no"`，而不是两个单独的字符串 `"yes"` 和 `"no"`。翻译后的字符串需要包含逗号，这样过滤器的解析代码才知道如何拆分参数。例如，德语译者可能会把 `"yes,no"` 翻译为 `"ja,nein"`（保持逗号不变）。

### 模板中给译者的注释

就像 [Python 代码](#translator-comments)中一样，这些给译者的注释可以用注释来指定，既可以借助 [`comment`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-comment) 标签：

```html+django
{% comment %}Translators: View verb{% endcomment %}
{% translate "View" %}

{% comment %}Translators: Short intro blurb{% endcomment %}
<p>{% blocktranslate %}A multiline translatable
literal.{% endblocktranslate %}</p>
```

也可以借助 `{#` … `#}` [单行注释结构](https://docs.djangoproject.com/en/6.1/ref/templates/language/#template-comments)：

```html+django
{# Translators: Label of a button that triggers search #}
<button type="submit">{% translate "Go" %}</button>

{# Translators: This is a text of the base template #}
{% blocktranslate %}Ambiguous translatable block of text{% endblocktranslate %}
```

> **注意**
>
> 顺带说明，下面是生成的 `.po` 文件中相应的片段：
>
> ```po
> #. Translators: View verb
> # path/to/template/file.html:10
> msgid "View"
> msgstr ""
>
> #. Translators: Short intro blurb
> # path/to/template/file.html:13
> msgid ""
> "A multiline translatable"
> "literal."
> msgstr ""
>
> # ...
>
> #. Translators: Label of a button that triggers search
> # path/to/template/file.html:100
> msgid "Go"
> msgstr ""
>
> #. Translators: This is a text of the base template
> # path/to/template/file.html:103
> msgid "Ambiguous translatable block of text"
> msgstr ""
> ```

### 在模板中切换语言

如果你想在模板中选择语言，可以使用 `language` 模板标签：

```html+django
{% load i18n %}

{% get_current_language as LANGUAGE_CODE %}
<!-- Current language: {{ LANGUAGE_CODE }} -->
<p>{% translate "Welcome to our page" %}</p>

{% language 'en' %}
    {% get_current_language as LANGUAGE_CODE %}
    <!-- Current language: {{ LANGUAGE_CODE }} -->
    <p>{% translate "Welcome to our page" %}</p>
{% endlanguage %}
```

“Welcome to our page”第一次出现时使用当前语言，而第二次将始终是英语。

### 其他标签

这些标签也需要 `{% load i18n %}`。

#### `get_available_languages`

`{% get_available_languages as LANGUAGES %}` 返回一个元组列表，其中第一个元素是[语言代码](../index.md#term-language-code)，第二个是语言名称（已翻译成当前激活的区域设置）。

#### `get_current_language`

`{% get_current_language as LANGUAGE_CODE %}` 以字符串形式返回当前用户的首选语言。例如：`en-us`。参见 [Django 如何发现语言偏好](#how-django-discovers-language-preference)。

#### `get_current_language_bidi`

`{% get_current_language_bidi as LANGUAGE_BIDI %}` 返回当前区域设置的文字方向。如果为 `True`，则是从右到左的语言，例如希伯来语、阿拉伯语。如果为 `False`，则是从左到右的语言，例如英语、法语、德语等。

#### `i18n` 上下文处理器

如果你启用 [`django.template.context_processors.i18n`](https://docs.djangoproject.com/en/6.1/ref/templates/api/#django.template.context_processors.i18n) 上下文处理器，那么每个 `RequestContext` 都可以访问上文定义的 `LANGUAGES`、`LANGUAGE_CODE` 和 `LANGUAGE_BIDI`。

#### `get_language_info`

你也可以使用提供的模板标签和过滤器获取任何可用语言的信息。要获取单个语言的信息，请使用 `{% get_language_info %}` 标签：

```html+django
{% get_language_info for LANGUAGE_CODE as lang %}
{% get_language_info for "pl" as lang %}
```

然后你就可以访问这些信息：

```html+django
Language code: {{ lang.code }}<br>
Name of language: {{ lang.name_local }}<br>
Name in English: {{ lang.name }}<br>
Bi-directional: {{ lang.bidi }}
Name in the active language: {{ lang.name_translated }}
```

#### `get_language_info_list`

你还可以使用 `{% get_language_info_list %}` 模板标签获取一组语言（例如 [`LANGUAGES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LANGUAGES) 中指定的激活语言）的信息。如何使用 `{% get_language_info_list %}` 显示语言选择器的示例，请参见[关于 set_language 重定向视图的一节](#set-language-redirect-view)。

除了 [`LANGUAGES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LANGUAGES) 风格的元组列表之外，`{% get_language_info_list %}` 还支持语言代码列表。如果你在视图中这样做：

```python
context = {"available_languages": ["en", "es", "fr"]}
return render(request, "mytemplate.html", context)
```

就可以在模板中遍历这些语言：

```html+django
{% get_language_info_list for available_languages as langs %}
{% for lang in langs %} ... {% endfor %}
```

#### 模板过滤器

还有一些为方便起见提供的过滤器：

- `{{ LANGUAGE_CODE|language_name }}`（“German”）
- `{{ LANGUAGE_CODE|language_name_local }}`（“Deutsch”）
- `{{ LANGUAGE_CODE|language_bidi }}`（False）
- `{{ LANGUAGE_CODE|language_name_translated }}`（“německy”，当激活语言为捷克语时）

## 国际化：在 JavaScript 代码中

为 JavaScript 添加翻译会带来一些问题：

- JavaScript 代码无法访问 `gettext` 实现。
- JavaScript 代码无法访问 `.po` 或 `.mo` 文件；它们需要由服务器提供。
- JavaScript 的翻译目录应当尽可能小。

Django 为这些问题提供了一套集成解决方案：它把译文传给 JavaScript，因此你可以在 JavaScript 内部调用 `gettext` 等函数。

这些问题的主要解决方案是下面的 `JavaScriptCatalog` 视图，它会生成一个 JavaScript 代码库，其中包含模仿 `gettext` 接口的函数，以及一个翻译字符串数组。

### `JavaScriptCatalog` 视图

**class JavaScriptCatalog[[源码]](https://github.com/django/django/blob/stable/6.1.x/django/views/i18n.py#L98)**

一个生成 JavaScript 代码库的视图，该代码库包含模仿 `gettext` 接口的函数，以及一个翻译字符串数组。

**属性**

**domain**

包含要添加到视图输出中的字符串的翻译域。默认为 `'djangojs'`。

**packages**

已安装应用中的应用名称列表（[`AppConfig.name`](https://docs.djangoproject.com/en/6.1/ref/applications/#django.apps.AppConfig.name)）。这些应用应当包含 `locale` 目录。所有这些目录以及 [`LOCALE_PATHS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LOCALE_PATHS) 中找到的所有目录（它们始终被包含）会合并为一个目录。默认为 `None`，表示把所有 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 中所有可用的译文都提供到 JavaScript 输出中。

**使用默认值的示例**：

```python
from django.views.i18n import JavaScriptCatalog

urlpatterns = [
    path("jsi18n/", JavaScriptCatalog.as_view(), name="javascript-catalog"),
]
```

**使用自定义 packages 的示例**：

```python
urlpatterns = [
    path(
        "jsi18n/myapp/",
        JavaScriptCatalog.as_view(packages=["your.app.label"]),
        name="javascript-catalog",
    ),
]
```

如果你的根 URLconf 使用了 [`i18n_patterns()`](#django.conf.urls.i18n.i18n_patterns)，那么 `JavaScriptCatalog` 也必须用 `i18n_patterns()` 包裹，才能正确生成目录。

**使用** `i18n_patterns()` **的示例**：

```python
from django.conf.urls.i18n import i18n_patterns

urlpatterns = i18n_patterns(
    path("jsi18n/", JavaScriptCatalog.as_view(), name="javascript-catalog"),
)
```

译文的优先级是这样的：`packages` 参数中靠后出现的包比靠前出现的包具有更高的优先级。在同一个字面量存在冲突译文的情况下，这一点很重要。

如果你在一个站点上使用了多个 `JavaScriptCatalog` 视图，并且其中一些定义了相同的字符串，那么最后加载的目录中的字符串优先。

### 使用 JavaScript 翻译目录

要使用该目录，请像这样引入动态生成的脚本：

```html+django
<script src="{% url 'javascript-catalog' %}"></script>
```

这会使用反向 URL 查找来找到 JavaScript 目录视图的 URL。目录加载后，你的 JavaScript 代码可以使用以下方法：

- `gettext`
- `ngettext`
- `interpolate`
- `get_format`
- `gettext_noop`
- `pgettext`
- `npgettext`
- `pluralidx`

#### `gettext`

`gettext` 函数的行为类似于你的 Python 代码中标准的 `gettext` 接口：

```python
document.write(gettext("this is to be translated"))
```

#### `ngettext`

`ngettext` 函数提供用于把单词和短语变为复数形式的接口：

```javascript
const objectCount = 1 // or 0, or 2, or 3, ...
const string = ngettext(
    'literal for the singular case',
    'literal for the plural case',
    objectCount
);
```

#### `interpolate`

`interpolate` 函数支持动态填充格式字符串。插值语法借自 Python，因此 `interpolate` 函数同时支持位置插值和命名插值：

- 位置插值：`obj` 包含一个 JavaScript Array 对象，其元素值会按它们出现的相同顺序依次插入到对应的 `fmt` 占位符中。例如：

  ```javascript
  const formats = ngettext(
    'There is %s object. Remaining: %s',
    'There are %s objects. Remaining: %s',
    11
  );
  const string = interpolate(formats, [11, 20]);
  // string is 'There are 11 objects. Remaining: 20'
  ```
- 命名插值：通过把可选的布尔参数 `named` 传为 `true` 来选择此模式。`obj` 包含一个 JavaScript 对象或关联数组。例如：

  ```javascript
  const data = {
    count: 10,
    total: 50
  };

  const formats = ngettext(
      'Total: %(total)s, there is %(count)s object',
      'there are %(count)s of a total of %(total)s objects',
      data.count
  );
  const string = interpolate(formats, data, true);
  ```

不过，你不应在字符串插值上做过头：这仍然是 JavaScript，所以代码必须反复进行正则表达式替换。这不如 Python 中的字符串插值快，因此请只在确实需要的情况下使用（例如配合 `ngettext` 生成恰当的复数形式）。

#### `get_format`

`get_format` 函数可以访问配置好的 i18n 格式化配置，并能获取给定配置名称的格式字符串：

```javascript
document.write(get_format('DATE_FORMAT'));
// 'N j, Y'
```

它可以访问以下配置：

- [`DATE_FORMAT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATE_FORMAT)
- [`DATE_INPUT_FORMATS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATE_INPUT_FORMATS)
- [`DATETIME_FORMAT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATETIME_FORMAT)
- [`DATETIME_INPUT_FORMATS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATETIME_INPUT_FORMATS)
- [`DECIMAL_SEPARATOR`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DECIMAL_SEPARATOR)
- [`FIRST_DAY_OF_WEEK`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-FIRST_DAY_OF_WEEK)
- [`MONTH_DAY_FORMAT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MONTH_DAY_FORMAT)
- [`NUMBER_GROUPING`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-NUMBER_GROUPING)
- [`SHORT_DATE_FORMAT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SHORT_DATE_FORMAT)
- [`SHORT_DATETIME_FORMAT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SHORT_DATETIME_FORMAT)
- [`THOUSAND_SEPARATOR`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-THOUSAND_SEPARATOR)
- [`TIME_FORMAT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TIME_FORMAT)
- [`TIME_INPUT_FORMATS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TIME_INPUT_FORMATS)
- [`YEAR_MONTH_FORMAT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-YEAR_MONTH_FORMAT)

这对于与 Python 渲染的值保持格式一致很有用。

#### `gettext_noop`

这个函数模拟 `gettext` 函数，但什么也不做，只返回传给它的内容：

```python
document.write(gettext_noop("this will not be translated"))
```

这在为代码中将来需要翻译的部分占位时很有用。

#### `pgettext`

`pgettext` 函数的行为类似 Python 版本（[`pgettext()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.translation.pgettext)），提供一个带上下文的译文单词：

```python
document.write(pgettext("month name", "May"))
```

#### `npgettext`

`npgettext` 函数的行为同样类似 Python 版本（[`npgettext()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.translation.npgettext)），提供一个**带复数形式**的上下文译文单词：

```javascript
document.write(npgettext('group', 'party', 1));
// party
document.write(npgettext('group', 'party', 2));
// parties
```

#### `pluralidx`

`pluralidx` 函数的工作方式类似于 [`pluralize`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatefilter-pluralize) 模板过滤器，用于判断给定的 `count` 是否应使用单词的复数形式：

```javascript
document.write(pluralidx(0));
// true
document.write(pluralidx(1));
// false
document.write(pluralidx(2));
// true
```

在最简单的情况下，如果不需要自定义复数形式，对于整数 `1` 它返回 `false`，对于所有其他数字返回 `true`。

不过，复数形式在所有语言中都不是这么简单。如果该语言不支持复数形式，则会提供一个空值。

此外，如果复数形式有复杂的规则，目录视图会渲染一个条件表达式。它的求值结果要么是 `true`（应当使用复数形式），要么是 `false`（**不**应使用复数形式）。

### `JSONCatalog` 视图

**class JSONCatalog[[源码]](https://github.com/django/django/blob/stable/6.1.x/django/views/i18n.py#L234)**

为了用另一个客户端库处理翻译，你可能想利用 `JSONCatalog` 视图。它类似于 [`JavaScriptCatalog`](#django.views.i18n.JavaScriptCatalog)，但返回 JSON 响应。

关于 `domain` 和 `packages` 属性的可能取值和用法，请参见 [`JavaScriptCatalog`](#django.views.i18n.JavaScriptCatalog) 的文档。

响应格式如下：

```text
{
    "catalog": {
        # Translations catalog
    },
    "formats": {
        # Language formats for date, time, etc.
    },
    "plural": "..."  # Expression for plural forms, or null.
}
```

### 关于性能的说明

各种 JavaScript/JSON i18n 视图在每次请求时都会从 `.mo` 文件生成目录。由于它的输出是恒定的（至少对于站点的某个给定版本是如此），它是缓存的良好候选对象。

服务器端缓存会降低 CPU 负载。它很容易用 [`cache_page()`](../../cache/index.md#django.views.decorators.cache.cache_page) 装饰器实现。要在译文发生变化时触发缓存失效，请提供一个依赖版本的键前缀（如下例所示），或者把视图映射到一个依赖版本的 URL：

```python
from django.views.decorators.cache import cache_page
from django.views.i18n import JavaScriptCatalog

# The value returned by get_version() must change when translations change.
urlpatterns = [
    path(
        "jsi18n/",
        cache_page(86400, key_prefix="jsi18n-%s" % get_version())(
            JavaScriptCatalog.as_view()
        ),
        name="javascript-catalog",
    ),
]
```

客户端缓存会节省带宽并让你的站点加载更快。如果你使用 ETag（[`ConditionalGetMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.middleware.http.ConditionalGetMiddleware)），那就已经覆盖到了。否则，你可以应用[条件装饰器](../../conditional-view-processing/index.md#conditional-decorators)。在下面的示例中，每当你重启应用服务器，缓存都会失效：

```python
from django.utils import timezone
from django.views.decorators.http import last_modified
from django.views.i18n import JavaScriptCatalog

last_modified_date = timezone.now()

urlpatterns = [
    path(
        "jsi18n/",
        last_modified(lambda req, **kw: last_modified_date)(
            JavaScriptCatalog.as_view()
        ),
        name="javascript-catalog",
    ),
]
```

你甚至可以在部署流程中预先生成 JavaScript 目录，并将其作为静态文件提供。这种彻底的做法在 [django-statici18n](https://pypi.org/project/django-statici18n/) 中实现。

## 国际化：在 URL 模式中

Django 提供两种机制来国际化 URL 模式：

- 把语言前缀添加到 URL 模式的根部，使 [`LocaleMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.middleware.locale.LocaleMiddleware) 能够从请求的 URL 中检测要激活的语言。
- 借助 [`django.utils.translation.gettext_lazy()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.translation.gettext_lazy) 函数让 URL 模式本身可翻译。

> **警告**
>
> 使用其中任一功能都要求为每个请求设置一个激活的语言；换句话说，你需要在 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 配置中包含 [`django.middleware.locale.LocaleMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.middleware.locale.LocaleMiddleware)。

### URL 模式中的语言前缀

**i18n_patterns(**urls*, *prefix_default_language=True*)[[源码]](https://github.com/django/django/blob/stable/6.1.x/django/conf/urls/i18n.py#L8)**

这个函数可以用在根 URLconf 中，Django 会自动把当前激活的语言代码加在 [`i18n_patterns()`](#django.conf.urls.i18n.i18n_patterns) 内定义的所有 URL 模式前面。

把 `prefix_default_language` 设为 `False` 会去掉默认语言（[`LANGUAGE_CODE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LANGUAGE_CODE)）的前缀。这在为已有站点添加翻译时很有用，可以保持当前的 URL 不变。

示例 URL 模式：

```python
from django.conf.urls.i18n import i18n_patterns
from django.urls import include, path

from about import views as about_views
from news import views as news_views
from sitemap.views import sitemap

urlpatterns = [
    path("sitemap.xml", sitemap, name="sitemap-xml"),
]

news_patterns = (
    [
        path("", news_views.index, name="index"),
        path("category/<slug:slug>/", news_views.category, name="category"),
        path("<slug:slug>/", news_views.details, name="detail"),
    ],
    "news",
)

urlpatterns += i18n_patterns(
    path("about/", about_views.main, name="about"),
    path("news/", include(news_patterns, namespace="news")),
)
```

定义这些 URL 模式后，Django 会自动把语言前缀加到由 `i18n_patterns` 函数添加的 URL 模式上。例如：

```pycon
>>> from django.urls import reverse
>>> from django.utils.translation import activate

>>> activate("en")
>>> reverse("sitemap-xml")
'/sitemap.xml'
>>> reverse("news:index")
'/en/news/'

>>> activate("nl")
>>> reverse("news:detail", kwargs={"slug": "news-slug"})
'/nl/news/news-slug/'
```

当 `prefix_default_language=False` 且 `LANGUAGE_CODE='en'` 时，URL 将是：

```pycon
>>> activate("en")
>>> reverse("news:index")
'/news/'

>>> activate("nl")
>>> reverse("news:index")
'/nl/news/'
```

> **警告**
>
> [`i18n_patterns()`](#django.conf.urls.i18n.i18n_patterns) 只允许用在根 URLconf 中。在被包含的 URLconf 内使用它会抛出 [`ImproperlyConfigured`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.core.exceptions.ImproperlyConfigured) 异常。

> **警告**
>
> 请确保你没有可能与自动添加的语言前缀冲突的无前缀 URL 模式。

### 翻译 URL 模式

URL 模式也可以用 [`gettext_lazy()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.translation.gettext_lazy) 函数标记为可翻译。例如：

```python
from django.conf.urls.i18n import i18n_patterns
from django.urls import include, path
from django.utils.translation import gettext_lazy as _

from about import views as about_views
from news import views as news_views
from sitemaps.views import sitemap

urlpatterns = [
    path("sitemap.xml", sitemap, name="sitemap-xml"),
]

news_patterns = (
    [
        path("", news_views.index, name="index"),
        path(_("category/<slug:slug>/"), news_views.category, name="category"),
        path("<slug:slug>/", news_views.details, name="detail"),
    ],
    "news",
)

urlpatterns += i18n_patterns(
    path(_("about/"), about_views.main, name="about"),
    path(_("news/"), include(news_patterns, namespace="news")),
)
```

创建好译文后，[`reverse()`](https://docs.djangoproject.com/en/6.1/ref/urlresolvers/#django.urls.reverse) 函数会返回激活语言中的 URL。例如：

```pycon
>>> from django.urls import reverse
>>> from django.utils.translation import activate

>>> activate("en")
>>> reverse("news:category", kwargs={"slug": "recent"})
'/en/news/category/recent/'

>>> activate("nl")
>>> reverse("news:category", kwargs={"slug": "recent"})
'/nl/nieuws/categorie/recent/'
```

> **警告**
>
> 在大多数情况下，最好只在带语言代码前缀的模式块中（使用 [`i18n_patterns()`](#django.conf.urls.i18n.i18n_patterns)）使用翻译后的 URL，以避免粗心翻译的 URL 与非翻译的 URL 模式发生冲突。

### 在模板中反转

如果本地化的 URL 在模板中被反转，它们始终使用当前语言。要链接到另一种语言的 URL，请使用 [`language`](#std-templatetag-language) 模板标签。它会在所包围的模板区段中启用给定的语言：

```html+django
{% load i18n %}

{% get_available_languages as languages %}

{% translate "View this category in:" %}
{% for lang_code, lang_name in languages %}
    {% language lang_code %}
    <a href="{% url 'category' slug=category.slug %}">{{ lang_name }}</a>
    {% endlanguage %}
{% endfor %}
```

[`language`](#std-templatetag-language) 标签只接受语言代码作为唯一的参数。

## 本地化：如何创建语言文件

一旦应用中的字符串字面量被标记为日后再翻译，就需要写出（或取得）译文本身。下面说明如何进行。

### 消息文件

第一步是为一种新语言创建[消息文件](../index.md#term-message-file)。消息文件是一个纯文本文件，代表单一语言，其中包含所有可用的翻译字符串以及它们在给定语言中应当如何表示。消息文件的扩展名是 `.po`。

Django 附带一个工具 [`django-admin makemessages`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-makemessages)，可自动创建和维护这些文件。

> **Gettext 工具集**
>
> `makemessages` 命令（以及后文讨论的 `compilemessages`）使用 GNU gettext 工具集中的命令：`xgettext`、`msgfmt`、`msgmerge` 和 `msguniq`。
>
> 支持的 `gettext` 工具最低版本是 0.19。

要创建或更新消息文件，请运行以下命令：

```bash
django-admin makemessages -l de
```

……其中 `de` 是你要创建的消息文件的[区域名称](../index.md#term-locale-name)。例如，巴西葡萄牙语用 `pt_BR`，奥地利德语用 `de_AT`，印度尼西亚语用 `id`。

这个脚本应当从以下两个位置之一运行：

- 你的 Django 项目的根目录（包含 `manage.py` 的那个目录）。
- 你的某个 Django 应用的根目录。

脚本会遍历你的项目源代码树或应用源代码树，提取出所有标记为可翻译的字符串（参见 [Django 如何发现翻译](#how-django-discovers-translations)，并确保 [`LOCALE_PATHS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LOCALE_PATHS) 配置正确）。它会在 `locale/LANG/LC_MESSAGES` 目录中创建（或更新）消息文件。在 `de` 示例中，文件将是 `locale/de/LC_MESSAGES/django.po`。

当你从项目根目录运行 `makemessages` 时，提取出的字符串会被自动分发到相应的消息文件中。也就是说，从含有 `locale` 目录的应用的文件中提取的字符串，会写入该目录下的消息文件。从不含任何 `locale` 目录的应用的文件中提取的字符串，要么写入 [`LOCALE_PATHS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LOCALE_PATHS) 中列在最前面的目录下的消息文件，要么在 [`LOCALE_PATHS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LOCALE_PATHS) 为空时产生错误。

默认情况下，[`django-admin makemessages`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-makemessages) 会检查所有扩展名为 `.html`、`.txt` 或 `.py` 的文件。如果你想覆盖这一默认行为，请使用 [`--extension`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#cmdoption-makemessages-extension) 或 `-e` 选项指定要检查的文件扩展名：

```bash
django-admin makemessages -l de -e txt
```

多个扩展名用逗号分隔，和/或多次使用 `-e` 或 `--extension`：

```bash
django-admin makemessages -l de -e html,txt -e xml
```

> **警告**
>
> [从 JavaScript 源代码创建消息文件](#creating-message-files-from-js-code)时，你需要使用特殊的 `djangojs` 域，**而不是** `-e js`。

> **使用 Jinja2 模板？**
>
> [`makemessages`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-makemessages) 不理解 Jinja2 模板的语法。要从包含 Jinja2 模板的项目中提取字符串，请改用 [Babel](https://babel.pocoo.org/en/latest/) 的 [Message Extracting](https://babel.pocoo.org/en/latest/messages.html#message-extraction)。
>
> 下面是一个 `babel.cfg` 配置文件示例：
>
> ```ini
> # Extraction from Python source files
> [python: **.py]
>
> # Extraction from Jinja2 templates
> [jinja2: **.jinja]
> extensions = jinja2.ext.with_
> ```
>
> 请务必列出你正在使用的所有扩展名！否则 Babel 将无法识别这些扩展定义的标签，并会完全忽略包含它们的 Jinja2 模板。
>
> Babel 提供的功能与 [`makemessages`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-makemessages) 类似，通常可以替代它，并且不依赖 `gettext`。更多信息请阅读其关于[处理消息目录](https://babel.pocoo.org/en/latest/messages.html)的文档。

> **没有 gettext？**
>
> 如果你没有安装 `gettext` 工具集，[`makemessages`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-makemessages) 会创建空文件。若是这种情况，请安装 `gettext` 工具集，或者如果有英文消息文件（`locale/en/LC_MESSAGES/django.po`），就复制它并用作起点，那是一个空的翻译文件。

> **在 Windows 上工作？**
>
> 如果你使用 Windows，并且需要安装 GNU gettext 工具集才能让 [`makemessages`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-makemessages) 工作，请参见 [Windows 上的 gettext](#gettext-on-windows) 获取更多信息。

每个 `.po` 文件都包含少量元数据，例如翻译维护者的联系信息，但文件的大部分内容是**消息**列表——即翻译字符串与特定语言的实际译文之间的映射。

例如，如果你的 Django 应用中有针对文本 `"Welcome to my site."` 的翻译字符串，像这样：

```python
_("Welcome to my site.")
```

……那么 [`django-admin makemessages`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-makemessages) 会创建一个包含以下片段的 `.po` 文件——一条消息：

```po
#: path/to/python/module.py:23
msgid "Welcome to my site."
msgstr ""
```

简要说明：

- `msgid` 是翻译字符串，出现在源代码中。不要改动它。
- `msgstr` 是你放置特定语言译文的地方。它一开始是空的，因此修改它是你的职责。请确保在译文两侧保留引号。
- 为方便起见，每条消息都会以一行以 `#` 开头、位于 `msgid` 行上方的注释形式，包含提取该翻译字符串的文件名和行号。

长消息是一种特殊情况。此时，`msgstr`（或 `msgid`）之后直接跟着的第一个字符串是空字符串。然后内容本身会被写在后续几行中，每行一个字符串。这些字符串会直接拼接在一起。别忘了字符串内部的行尾空格，否则它们会在没有空白的情况下粘在一起！

> **注意字符集**
>
> 由于 `gettext` 工具在内部的工作方式，并且我们希望在 Django 核心和你的应用中允许非 ASCII 源字符串，你**必须**把 `.po` 文件的编码设为 UTF-8（创建 `.po` 文件时的默认值）。这意味着所有人都将使用相同的编码，这在 Django 处理 `.po` 文件时很重要。

> **模糊条目**
>
> [`makemessages`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-makemessages) 有时会生成标记为 fuzzy 的翻译条目，例如当译文是从先前翻译过的字符串推断出来的时候。默认情况下，模糊条目**不会**被 [`compilemessages`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-compilemessages) 处理。

要重新检查所有源代码和模板中的新翻译字符串，并为**所有**语言更新所有消息文件，请运行：

```bash
django-admin makemessages -a
```

### 编译消息文件

创建好消息文件之后——以及每次修改它之后——你都需要把它编译成更高效的形式，以供 `gettext` 使用。请用 [`django-admin compilemessages`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-compilemessages) 工具完成这件事。

这个工具会遍历所有可用的 `.po` 文件并创建 `.mo` 文件，这些是经过优化以供 `gettext` 使用的二进制文件。在你运行 [`django-admin makemessages`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-makemessages) 的同一个目录中，像这样运行 [`django-admin compilemessages`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-compilemessages)：

```bash
django-admin compilemessages
```

就这样。你的译文已准备就绪。

> **在 Windows 上工作？**
>
> 如果你使用 Windows，并且需要安装 GNU gettext 工具集才能让 [`django-admin compilemessages`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-compilemessages) 工作，请参见 [Windows 上的 gettext](#gettext-on-windows) 获取更多信息。

> **`.po` 文件：编码与 BOM 的使用。**
>
> Django 只支持以 UTF-8 编码且不带任何 BOM（字节顺序标记）的 `.po` 文件，因此如果你的文本编辑器默认会在文件开头添加这类标记，你需要重新配置它。

### 疑难解答：`gettext()` 错误地在含百分号的字符串中检测到 `python-format`

在某些情况下，例如字符串中含有一个百分号后跟一个空格再跟一个[字符串转换类型](https://docs.python.org/3/builtins/stdtypes.html#old-string-formatting)（例如 `_("10% interest")`），[`gettext()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.translation.gettext) 会错误地把字符串标记为 `python-format`。

如果你尝试编译带有错误标记字符串的消息文件，会得到类似 `number of format specifications in 'msgid' and
'msgstr' does not match` 或 `'msgstr' is not a valid Python format string,
unlike 'msgid'` 的错误信息。

要绕过这个问题，你可以再加一个百分号来转义百分号：

```python
from django.utils.translation import gettext as _

output = _("10%% interest")
```

或者你可以使用 `no-python-format`，让所有百分号都被当作字面量处理：

```python
# xgettext:no-python-format
output = _("10% interest")
```

### 从 JavaScript 源代码创建消息文件

你和其他 Django 消息文件一样地创建和更新消息文件——使用 [`django-admin makemessages`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-makemessages) 工具。唯一的区别是，你需要用 gettext 术语中称为域的东西显式指定，这里就是 `djangojs` 域，方法是提供 `-d djangojs` 参数，像这样：

```bash
django-admin makemessages -d djangojs -l de
```

这会为德语创建或更新 JavaScript 的消息文件。更新消息文件后，像处理普通 Django 消息文件那样运行 [`django-admin compilemessages`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-compilemessages)。

### Windows 上的 `gettext`

只有那些想要提取消息 ID 或编译消息文件（`.po`）的人才需要这个。翻译工作本身涉及编辑这类已有文件，但如果你想创建自己的消息文件，或者想测试或编译改动过的消息文件，请下载[预编译的二进制安装程序](https://mlocati.github.io/articles/gettext-iconv-windows.html)。

你也可以使用从别处获得的 `gettext` 二进制文件，只要 `xgettext --version` 命令能正常工作。如果在 Windows 命令提示符下输入 `xgettext
--version` 会导致弹出窗口提示“`xgettext.exe` 已生成错误，将被 Windows 关闭”，则不要试图用该 `gettext` 包配合 Django 的翻译工具。

### 自定义 `makemessages` 命令

如果你想向 `xgettext` 传递额外参数，需要创建一个自定义的 [`makemessages`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-makemessages) 命令，并覆盖其 `xgettext_options` 属性：

```python
from django.core.management.commands import makemessages

class Command(makemessages.Command):
    xgettext_options = makemessages.Command.xgettext_options + ["--keyword=mytrans"]
```

如果你需要更大的灵活性，还可以为自定义的 [`makemessages`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-makemessages) 命令添加一个新参数：

```python
from django.core.management.commands import makemessages

class Command(makemessages.Command):
    def add_arguments(self, parser):
        super().add_arguments(parser)
        parser.add_argument(
            "--extra-keyword",
            dest="xgettext_keywords",
            action="append",
        )

    def handle(self, *args, **options):
        xgettext_keywords = options.pop("xgettext_keywords")
        if xgettext_keywords:
            self.xgettext_options = makemessages.Command.xgettext_options[:] + [
                "--keyword=%s" % kwd for kwd in xgettext_keywords
            ]
        super().handle(*args, **options)
```

## 杂项

### `set_language` 重定向视图

**set_language(*request*)[[源码]](https://github.com/django/django/blob/stable/6.1.x/django/views/i18n.py#L30)**

为方便起见，Django 附带了一个视图 [`django.views.i18n.set_language()`](#django.views.i18n.set_language)，它设置用户的语言偏好，并重定向到给定的 URL，或者默认返回上一页。

要激活这个视图，请把下面这行添加到你的 URLconf 中：

```python
path("i18n/", include("django.conf.urls.i18n")),
```

（注意，这个示例让该视图在 `/i18n/setlang/` 可用。）

> **警告**
>
> 请确保不要把上面的 URL 包含在 [`i18n_patterns()`](#django.conf.urls.i18n.i18n_patterns) 内——它自身必须与语言无关才能正确工作。

该视图期望通过 `POST` 方法调用，并在请求中设置一个 `language` 参数。视图会把语言选择保存在一个默认名为 `django_language` 的 cookie 中。（名称可以通过 [`LANGUAGE_COOKIE_NAME`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LANGUAGE_COOKIE_NAME) 配置更改。）

设置语言选择后，Django 会在 `POST` 或 `GET` 数据中查找 `next` 参数。如果找到，并且 Django 认为它是安全的 URL（即它不指向其他主机且使用安全的方案），就会执行到该 URL 的重定向。否则，Django 可能会退回到把用户重定向到 `Referer` 头中的 URL；如果该头未设置，则重定向到 `/`，具体取决于请求的性质：

- 如果请求接受 HTML 内容（依据其 `Accept` HTTP 头），则总会执行回退。
- 如果请求不接受 HTML，则只有设置了 `next` 参数时才执行回退。否则将返回 204 状态码（No Content）。

下面是 HTML 模板代码示例：

```html+django
{% load i18n %}

<form action="{% url 'set_language' %}" method="post">{% csrf_token %}
    <input name="next" type="hidden" value="{{ redirect_to }}">
    <select name="language">
        {% get_current_language as LANGUAGE_CODE %}
        {% get_available_languages as LANGUAGES %}
        {% get_language_info_list for LANGUAGES as languages %}
        {% for language in languages %}
            <option value="{{ language.code }}"{% if language.code == LANGUAGE_CODE %} selected{% endif %}>
                {{ language.name_local }} ({{ language.code }})
            </option>
        {% endfor %}
    </select>
    <input type="submit" value="Go">
</form>
```

在这个示例中，Django 在 `redirect_to` 上下文变量中查找用户将被重定向到的页面 URL。

### 显式设置激活语言

你可能想为当前会话显式设置激活的语言。例如，用户的语言偏好可能是从另一个系统取得的。你已经接触过 [`django.utils.translation.activate()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.translation.activate)。它只作用于当前线程。要把语言在整个会话期间持久化到 cookie 中，请在响应上设置 [`LANGUAGE_COOKIE_NAME`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LANGUAGE_COOKIE_NAME) cookie：

```python
from django.conf import settings
from django.http import HttpResponse
from django.utils import translation

user_language = "fr"
translation.activate(user_language)
response = HttpResponse(...)
response.set_cookie(settings.LANGUAGE_COOKIE_NAME, user_language)
```

你通常想两者都用：[`django.utils.translation.activate()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.translation.activate) 更改此线程的语言，而设置 cookie 让这一偏好在将来的请求中持久保留。

### 在视图和模板之外使用翻译

虽然 Django 提供了丰富的 i18n 工具供视图和模板使用，但它并不把使用范围限制在 Django 专有代码中。Django 的翻译机制可用于把任意文本翻译成 Django 支持的任何语言（当然，前提是存在合适的翻译目录）。你可以加载一个翻译目录、激活它，并把文本翻译成你选择的语言，但请记得切回原来的语言，因为激活翻译目录是按线程进行的，这种改动会影响在同一线程中运行的代码。

例如：

```python
from django.utils import translation

def welcome_translated(language):
    cur_language = translation.get_language()
    try:
        translation.activate(language)
        text = translation.gettext("welcome")
    finally:
        translation.activate(cur_language)
    return text
```

用值 `'de'` 调用这个函数会返回 `"Willkommen"`，无论 [`LANGUAGE_CODE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LANGUAGE_CODE) 和中间件设置的语言是什么。

特别值得关注的函数有：[`django.utils.translation.get_language()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.translation.get_language)，返回当前线程使用的语言；[`django.utils.translation.activate()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.translation.activate)，为当前线程激活一个翻译目录；以及 [`django.utils.translation.check_for_language()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.translation.check_for_language)，检查 Django 是否支持给定语言。

为了帮助编写更简洁的代码，还有一个上下文管理器 [`django.utils.translation.override()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.translation.override)，它在进入时保存当前语言，在退出时恢复。借助它，上面的示例变成：

```python
from django.utils import translation

def welcome_translated(language):
    with translation.override(language):
        return translation.gettext("welcome")
```

### 语言 cookie

可以用若干配置来调整语言 cookie 的选项：

- [`LANGUAGE_COOKIE_NAME`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LANGUAGE_COOKIE_NAME)
- [`LANGUAGE_COOKIE_AGE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LANGUAGE_COOKIE_AGE)
- [`LANGUAGE_COOKIE_DOMAIN`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LANGUAGE_COOKIE_DOMAIN)
- [`LANGUAGE_COOKIE_HTTPONLY`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LANGUAGE_COOKIE_HTTPONLY)
- [`LANGUAGE_COOKIE_PATH`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LANGUAGE_COOKIE_PATH)
- [`LANGUAGE_COOKIE_SAMESITE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LANGUAGE_COOKIE_SAMESITE)
- [`LANGUAGE_COOKIE_SECURE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LANGUAGE_COOKIE_SECURE)

### 翻译存储在模型中的文本

目前 Django 不支持翻译存储在模型中的文本。不过，[社区生态系统](https://www.djangoproject.com/community/ecosystem/#internationalization-localization)页面上有社区维护的解决方案。Django Packages 的[国际化网格](https://djangopackages.org/grids/g/i18n/)还为你提供了更多选择！

## 实现说明

### Django 翻译的特殊之处

Django 的翻译机制使用 Python 自带的标准 `gettext` 模块。如果你了解 `gettext`，可能会注意到 Django 做翻译的方式有这些特殊之处：

- 字符串域是 `django` 或 `djangojs`。这个字符串域用于区分把数据存储在同一消息文件库（通常是 `/usr/share/locale/`）中的不同程序。`django` 域用于 Python 和模板的翻译字符串，并被加载到全局翻译目录中。`djangojs` 域只用于 JavaScript 翻译目录，以确保这些目录尽可能小。
- Django 并不单独使用 `xgettext`。它使用围绕 `xgettext` 和 `msgfmt` 的 Python 封装。这主要是为了方便。

### Django 如何发现语言偏好

准备好译文之后——或者，如果你想使用 Django 自带的译文——你需要为你的应用激活翻译。

在幕后，Django 有一个非常灵活的模型来决定应当使用哪种语言——安装范围内、针对特定用户，或两者兼顾。

要设置安装范围的语言偏好，请设置 [`LANGUAGE_CODE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LANGUAGE_CODE)。Django 把这种语言用作默认翻译——当通过区域设置中间件所采用的方法（见下文）找不到更匹配的译文时的最后尝试。

如果你想要的只是用母语运行 Django，只需设置 [`LANGUAGE_CODE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LANGUAGE_CODE)，并确保相应的[消息文件](../index.md#term-message-file)及其编译版本（`.mo`）存在即可。

如果你想让每个用户各自指定其偏好的语言，那么还需要使用 `LocaleMiddleware`。`LocaleMiddleware` 根据请求中的数据启用语言选择。它为每个用户定制内容。

要使用 `LocaleMiddleware`，请把 `'django.middleware.locale.LocaleMiddleware'` 添加到你的 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 配置中。由于中间件顺序很重要，请遵循以下指导：

- 确保它是最先安装的中间件之一。
- 它应当位于 `SessionMiddleware` 之后，因为 `LocaleMiddleware` 会使用会话数据。并且它应当位于 `CommonMiddleware` 之前，因为 `CommonMiddleware` 需要一个已激活的语言才能解析请求的 URL。
- 如果你使用 `CacheMiddleware`，请把 `LocaleMiddleware` 放在它之后。

例如，你的 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 可能像这样：

```python
MIDDLEWARE = [
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.locale.LocaleMiddleware",
    "django.middleware.common.CommonMiddleware",
]
```

（关于中间件的更多内容，请参见[中间件文档](../../http/middleware/index.md)。）

`LocaleMiddleware` 按以下算法尝试确定用户的语言偏好：

- 首先，它在请求的 URL 中查找语言前缀。只有你在根 URLconf 中使用 `i18n_patterns` 函数时才会执行这一步。关于语言前缀以及如何国际化 URL 模式的更多信息，请参见[国际化：在 URL 模式中](#url-internationalization)。
- 如果找不到，它会查找 cookie。

  所用 cookie 的名称由 [`LANGUAGE_COOKIE_NAME`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LANGUAGE_COOKIE_NAME) 配置设置。（默认名称是 `django_language`。）
- 如果还找不到，它会查看 `Accept-Language` HTTP 头。这个头由你的浏览器发送，按优先级顺序告诉服务器你偏好哪种（些）语言。Django 会依次尝试该头中的每种语言，直到找到一种有可用译文的语言。
- 如果仍然找不到，它会使用全局的 [`LANGUAGE_CODE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LANGUAGE_CODE) 配置。

说明：

- 在上述每个位置，语言偏好都应当是字符串形式的标准[语言格式](../index.md#term-language-code)。例如，巴西葡萄牙语是 `pt-br`。
- 如果基础语言可用但指定的子语言不可用，Django 会使用基础语言。例如，如果用户指定 `de-at`（奥地利德语），但 Django 只有 `de` 可用，Django 就会使用 `de`。
- 只有 [`LANGUAGES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LANGUAGES) 配置中列出的语言才能被选中。如果你想把语言选择限制在所提供语言的子集内（因为你的应用并不提供所有这些语言），请把 [`LANGUAGES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LANGUAGES) 设为一份语言列表。例如：

  ```python
  LANGUAGES = [
      ("de", _("German")),
      ("en", _("English")),
  ]
  ```

  这个示例把可供自动选择的语言限制为德语和英语（以及任何子语言，例如 `de-ch` 或 `en-us`）。
- 如果你像上一条所述定义了自定义的 [`LANGUAGES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LANGUAGES) 配置，你可以把语言名称标记为翻译字符串——但要使用 [`gettext_lazy()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.translation.gettext_lazy) 而不是 [`gettext()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.translation.gettext)，以避免循环导入。

  下面是一个示例配置文件：

  ```python
  from django.utils.translation import gettext_lazy as _

  LANGUAGES = [
      ("de", _("German")),
      ("en", _("English")),
  ]
  ```

`LocaleMiddleware` 确定用户偏好后，会通过每个 [`HttpRequest`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest) 的 `request.LANGUAGE_CODE` 提供这一偏好。你可以在视图代码中随意读取这个值。下面是一个示例：

```python
from django.http import HttpResponse

def hello_world(request, count):
    if request.LANGUAGE_CODE == "de-at":
        return HttpResponse("You prefer to read Austrian German.")
    else:
        return HttpResponse("You prefer to read another language.")
```

请注意，在静态（无中间件）翻译下，语言位于 `settings.LANGUAGE_CODE`，而在动态（中间件）翻译下，它位于 `request.LANGUAGE_CODE`。

### Django 如何发现翻译

在运行时，Django 会构建一个内存中的字面量与译文的统一目录。为实现这一点，它按以下关于检查不同文件路径以加载编译后[消息文件](../index.md#term-message-file)（`.mo`）的顺序以及同一字面量多个译文的优先级的算法来查找译文：

1. [`LOCALE_PATHS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LOCALE_PATHS) 中列出的目录具有最高优先级，其中靠前出现的比靠后出现的优先级更高。
2. 然后，它在 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 中列出的每个已安装应用里查找并使用 `locale` 目录（如果存在）。靠前出现的比靠后出现的优先级更高。
3. 最后，使用 Django 提供的、位于 [django/conf/locale](https://github.com/django/django/blob/main/django/conf/locale) 的基础译文作为回退。

> **另见**
>
> JavaScript 资源中所包含字面量的译文按类似但不完全相同的算法查找。更多细节请参见 [`JavaScriptCatalog`](#django.views.i18n.JavaScriptCatalog)。
>
> 如果你同时设置了 [`FORMAT_MODULE_PATH`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-FORMAT_MODULE_PATH)，还可以把[自定义格式文件](../formatting/index.md#custom-format-files)放入 [`LOCALE_PATHS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LOCALE_PATHS) 目录。

在所有情况下，包含译文的目录名都应当使用[区域名称](../index.md#term-locale-name)记法命名。例如 `de`、`pt_BR`、`es_AR` 等。地区性语言变体中未翻译的字符串会使用通用语言的译文。例如，未翻译的 `pt_BR` 字符串会使用 `pt` 的译文。

这样一来，你就可以编写包含自身译文的应用，也可以覆盖项目中的基础译文。或者，你可以用多个应用组成一个大项目，并把所有译文放进一个专为你所组合的项目而设的大公共消息文件中。怎么选由你决定。

所有消息文件仓库的结构都一样。它们是：

- 你配置文件中 [`LOCALE_PATHS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LOCALE_PATHS) 列出的所有路径中都会查找 `<language>/LC_MESSAGES/django.(po|mo)`
- `$APPPATH/locale/<language>/LC_MESSAGES/django.(po|mo)`
- `$PYTHONPATH/django/conf/locale/<language>/LC_MESSAGES/django.(po|mo)`

要创建消息文件，你使用 [`django-admin makemessages`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-makemessages) 工具。而要生成供 `gettext` 使用的二进制 `.mo` 文件，你使用 [`django-admin compilemessages`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-compilemessages)。

你也可以运行 [`django-admin compilemessages
--settings=path.to.settings`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-compilemessages)，让编译器处理你 [`LOCALE_PATHS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LOCALE_PATHS) 配置中的所有目录。

### 使用非英语的基础语言

Django 作了一般性假设：可翻译项目中的原始字符串是用英语写成的。你可以选择另一种语言，但必须了解某些限制：

- `gettext` 只为原始消息提供两种复数形式，因此如果基础语言的复数规则与英语不同，你还需要为基础语言提供一份译文，以包含所有复数形式。
- 当激活英语变体而英语字符串缺失时，回退语言将不是项目的 [`LANGUAGE_CODE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LANGUAGE_CODE)，而是原始字符串。例如，一个英语用户访问 [`LANGUAGE_CODE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LANGUAGE_CODE) 设为西班牙语、而原始字符串用俄语写成的站点时，看到的将是俄语文本而不是西班牙语文本。
