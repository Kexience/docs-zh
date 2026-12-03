---
source_url: https://docs.djangoproject.com/en/6.1/topics/forms/media/
source_hash: sha256:dbd0cd091937c321600a8d83fc96fb07ec5c954ce09677f5cddb6dacd1588732
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 表单资源（`Media` 类）

渲染一个美观且易用的 Web 表单，所需的不止 HTML —— 还需要 CSS 样式表；如果你想使用花哨的部件（widget），可能还需要在每个页面中包含一些 JavaScript。某个给定页面究竟需要哪些 CSS 和 JavaScript 的组合，取决于该页面上使用的部件。

资源（asset）定义就是为此而生的。Django 允许你把不同的文件（比如样式表和脚本）与需要这些资源的表单和部件关联起来。例如，如果你想用日历来渲染 DateField，可以定义一个自定义的 Calendar 部件。这个部件随后可以与渲染日历所需的 CSS 和 JavaScript 关联起来。当 Calendar 部件在某个表单中被使用时，Django 能够识别出所需的 CSS 和 JavaScript 文件，并以适合包含在你的网页中的形式提供这些文件名列表。

> **资源与 Django 管理后台**
>
> Django 管理后台应用为日历、过滤式选择框等定义了许多定制的部件。这些部件定义了各自的资源需求，而 Django 管理后台会用这些定制部件取代 Django 的默认部件。管理后台的模板只会包含渲染任意给定页面上的部件所必需的那些文件。
>
> 如果你喜欢 Django 管理后台使用的部件，尽可以在你自己的应用中使用它们！它们全都存放在 `django.contrib.admin.widgets` 中。

> **用哪个 JavaScript 工具包？**
>
> 世界上存在许多 JavaScript 工具包，其中很多都带有可用于增强你的应用的部件（比如日历部件）。Django 有意不去推崇任何某一个 JavaScript 工具包。每个工具包都有各自的相对优势和弱点——用哪个工具包适合你的需求就用哪个。Django 能够与任何 JavaScript 工具包集成。

## 以静态方式定义资源

定义资源最简单的方式是使用静态定义。用这种方式时，声明是一个内部的 `Media` 类。这个内部类的属性定义了需求。

下面是一个例子：

```python
from django import forms

class CalendarWidget(forms.TextInput):
    class Media:
        css = {
            "all": ["pretty.css"],
        }
        js = ["animations.js", "actions.js"]
```

这段代码定义了一个 `CalendarWidget`，它基于 `TextInput`。每当 CalendarWidget 在某个表单上被使用，该表单就会被要求包含 CSS 文件 `pretty.css` 以及 JavaScript 文件 `animations.js` 和 `actions.js`。

这个静态定义会在运行时被转换为一个名为 `media` 的部件属性。`CalendarWidget` 实例的资源列表可以通过这个属性获取：

```pycon
>>> w = CalendarWidget()
>>> print(w.media)
<link href="https://static.example.com/pretty.css" media="all" rel="stylesheet">
<script src="https://static.example.com/animations.js"></script>
<script src="https://static.example.com/actions.js"></script>
```

下面列出了所有可能的 `Media` 选项。其中没有必填选项。

### `css`

一个字典，描述各种输出媒介所需的 CSS 文件。

字典中的值应为一个文件名元组/列表。关于如何指定这些文件的路径，详见[关于路径的一节](#form-asset-paths)。

字典的键是输出媒介类型。这些类型与 CSS 文件在媒体声明中接受的那些类型相同：‘all’、‘aural’、‘braille’、‘embossed’、‘handheld’、‘print’、‘projection’、‘screen’、‘tty’ 和 ‘tv’。如果你需要为不同媒介类型提供不同的样式表，就为每个输出媒介提供一个 CSS 文件列表。下面的例子会提供两个 CSS 选项——一个用于屏幕，一个用于打印：

```python
class Media:
    css = {
        "screen": ["pretty.css"],
        "print": ["newspaper.css"],
    }
```

如果一组 CSS 文件适用于多种输出媒介类型，字典的键可以是用逗号分隔的输出媒介类型列表。在下面的例子中，电视和投影仪将具有相同的媒体需求：

```python
class Media:
    css = {
        "screen": ["pretty.css"],
        "tv,projector": ["lo_res.css"],
        "print": ["newspaper.css"],
    }
```

如果渲染这最后一个 CSS 定义，它将变成如下 HTML：

```html+django
<link href="https://static.example.com/pretty.css" media="screen" rel="stylesheet">
<link href="https://static.example.com/lo_res.css" media="tv,projector" rel="stylesheet">
<link href="https://static.example.com/newspaper.css" media="print" rel="stylesheet">
```

#### `Stylesheet` 对象

Django 6.1 新增。

**class Stylesheet(*href*, ***attributes*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L132)**

表示一个样式表链接。`rel` 属性被设为 `"stylesheet"`。

第一个参数 `href` 是指向样式表文件的字符串路径。关于如何指定这些文件的路径，详见[关于路径的一节](#form-asset-paths)。

可选的关键字参数 `**attributes`，是设置在渲染后的 `<link>` 标签上的额外 HTML 属性。

用法示例见[以对象形式表示路径](#form-media-asset-objects)。

### `js`

一个描述所需 JavaScript 文件的元组。关于如何指定这些文件的路径，详见[关于路径的一节](#form-asset-paths)。

#### `Script` 对象

**class Script(*src*, ***attributes*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L124)**

表示一个脚本文件。

第一个参数 `src` 是指向脚本文件的字符串路径。关于如何指定这些文件的路径，详见[关于路径的一节](#form-asset-paths)。

可选的关键字参数 `**attributes`，是设置在渲染后的 `<script>` 标签上的 HTML 属性。

用法示例见[以对象形式表示路径](#form-media-asset-objects)。

### `extend`

一个布尔值，定义 `Media` 声明的继承行为。

默认情况下，任何使用静态 `Media` 定义的对象都会继承父部件关联的所有资源。无论父部件如何定义它自己的需求，都会如此。例如，如果我们把上面例子中基本的 Calendar 部件扩展一下：

```pycon
>>> class FancyCalendarWidget(CalendarWidget):
...     class Media:
...         css = {
...             "all": ["fancy.css"],
...         }
...         js = ["whizbang.js"]
...

>>> w = FancyCalendarWidget()
>>> print(w.media)
<link href="https://static.example.com/pretty.css" media="all" rel="stylesheet">
<link href="https://static.example.com/fancy.css" media="all" rel="stylesheet">
<script src="https://static.example.com/animations.js"></script>
<script src="https://static.example.com/actions.js"></script>
<script src="https://static.example.com/whizbang.js"></script>
```

FancyCalendar 部件会继承其父部件的所有资源。如果你不希望 `Media` 以这种方式被继承，就在 `Media` 声明中加上 `extend=False` 声明：

```pycon
>>> class FancyCalendarWidget(CalendarWidget):
...     class Media:
...         extend = False
...         css = {
...             "all": ["fancy.css"],
...         }
...         js = ["whizbang.js"]
...

>>> w = FancyCalendarWidget()
>>> print(w.media)
<link href="https://static.example.com/fancy.css" media="all" rel="stylesheet">
<script src="https://static.example.com/whizbang.js"></script>
```

如果你需要对继承施加更多控制，可以用[动态属性](#dynamic-property)来定义资源。动态属性让你可以完全控制哪些文件被继承、哪些不被继承。

## `Media` 作为动态属性

如果你需要对资源需求做一些更精细的操作，可以直接定义 `media` 属性。做法是定义一个返回 `forms.Media` 实例的部件属性。`forms.Media` 的构造函数接受 `css` 和 `js` 关键字参数，其格式与静态媒体定义中使用的格式相同。

例如，我们 Calendar 部件的静态定义也可以用动态方式定义：

```python
class CalendarWidget(forms.TextInput):
    @property
    def media(self):
        return forms.Media(
            css={"all": ["pretty.css"]}, js=["animations.js", "actions.js"]
        )
```

关于如何为动态 `media` 属性构造返回值，更多细节见 [Media 对象](#media-objects)一节。

## 资源定义中的路径

### 以字符串形式表示路径

用于指定资源的字符串路径可以是相对路径，也可以是绝对路径。如果路径以 `/`、`http://` 或 `https://` 开头，它会被当作绝对路径，保持原样。所有其他路径都会在前面加上相应前缀的值。如果安装了 [`django.contrib.staticfiles`](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/#module-django.contrib.staticfiles) 应用，它将被用来提供这些资源。

无论你是否使用 [`django.contrib.staticfiles`](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/#module-django.contrib.staticfiles)，渲染一个完整的网页都需要 [`STATIC_URL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATIC_URL) 和 [`STATIC_ROOT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATIC_ROOT) 配置。

为了找出应使用的前缀，Django 会检查 [`STATIC_URL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATIC_URL) 配置是否为 `None`，并自动回退到使用 [`MEDIA_URL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MEDIA_URL)。例如，如果你站点的 [`MEDIA_URL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MEDIA_URL) 是 `'https://uploads.example.com/'` 而 [`STATIC_URL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATIC_URL) 为 `None`：

```pycon
>>> from django import forms
>>> class CalendarWidget(forms.TextInput):
...     class Media:
...         css = {
...             "all": ["/css/pretty.css"],
...         }
...         js = ["animations.js", "https://othersite.com/actions.js"]
...

>>> w = CalendarWidget()
>>> print(w.media)
<link href="/css/pretty.css" media="all" rel="stylesheet">
<script src="https://uploads.example.com/animations.js"></script>
<script src="https://othersite.com/actions.js"></script>
```

但如果 [`STATIC_URL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATIC_URL) 是 `'https://static.example.com/'`：

```pycon
>>> w = CalendarWidget()
>>> print(w.media)
<link href="/css/pretty.css" media="all" rel="stylesheet">
<script src="https://static.example.com/animations.js"></script>
<script src="https://othersite.com/actions.js"></script>
```

或者如果 [`staticfiles`](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/#module-django.contrib.staticfiles) 使用 [`ManifestStaticFilesStorage`](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/#django.contrib.staticfiles.storage.ManifestStaticFilesStorage) 进行配置：

```pycon
>>> w = CalendarWidget()
>>> print(w.media)
<link href="/css/pretty.css" media="all" rel="stylesheet">
<script src="https://static.example.com/animations.27e20196a850.js"></script>
<script src="https://othersite.com/actions.js"></script>
```

### 以对象形式表示路径

资源也可以基于对象，使用 [`Script`](#django.forms.Script) 或 [`Stylesheet`](#django.forms.Stylesheet)。这样你就可以传入自定义的 HTML 属性：

```python
class Media:
    js = [
        Script(
            "https://cdn.example.com/something.min.js",
            **{
                "crossorigin": "anonymous",
                "async": True,
            },
        ),
    ]
```

如果渲染这个 Media 定义，它将变成如下 HTML：

```html+django
<script src="https://cdn.example.com/something.min.js"
        crossorigin="anonymous"
        async>
</script>
```

类似地，可以用 [`Stylesheet`](#django.forms.Stylesheet) 对象添加带自定义 HTML 属性的样式表链接：

```python
class Media:
    css = {
        "all": [
            Stylesheet(
                "https://cdn.example.com/print.css",
                crossorigin="anonymous",
                media="print",
            ),
        ]
    }
```

如果渲染这个 Media 定义，它将变成：

```html+django
<link href="https://cdn.example.com/print.css"
      crossorigin="anonymous"
      media="print"
      rel="stylesheet">
```

## `Media` 对象

**class Media[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L140)**

表示部件或表单所需的媒体资源集合。

当你查询某个部件或表单的 `media` 属性时，返回的值是一个 `forms.Media` 对象。正如我们已经看到的，`Media` 对象的字符串表示，就是把相关文件包含到你 HTML 页面 `<head>` 块中所需的 HTML。

不过，`Media` 对象还有一些其他有趣的特性。

### 资源的子集

如果你只想要某种特定类型的文件，可以用下标运算符过滤出你关注的那种媒介。例如：

```pycon
>>> w = CalendarWidget()
>>> print(w.media)
<link href="https://static.example.com/pretty.css" media="all" rel="stylesheet">
<script src="https://static.example.com/animations.js"></script>
<script src="https://static.example.com/actions.js"></script>

>>> print(w.media["css"])
<link href="https://static.example.com/pretty.css" media="all" rel="stylesheet">
```

使用下标运算符时，返回的值是一个新的 `Media` 对象——不过只包含你关注的那种媒体。

### 组合 `Media` 对象

`Media` 对象也可以相加。当两个 `Media` 对象相加时，得到的 `Media` 对象包含两者所指定资源的并集：

```pycon
>>> from django import forms
>>> class CalendarWidget(forms.TextInput):
...     class Media:
...         css = {
...             "all": ["pretty.css"],
...         }
...         js = ["animations.js", "actions.js"]
...

>>> class OtherWidget(forms.TextInput):
...     class Media:
...         js = ["whizbang.js"]
...

>>> w1 = CalendarWidget()
>>> w2 = OtherWidget()
>>> print(w1.media + w2.media)
<link href="https://static.example.com/pretty.css" media="all" rel="stylesheet">
<script src="https://static.example.com/animations.js"></script>
<script src="https://static.example.com/actions.js"></script>
<script src="https://static.example.com/whizbang.js"></script>
```

### 资源的顺序

资源被插入 DOM 的顺序往往很重要。例如，你可能有一个依赖 jQuery 的脚本。因此，组合 `Media` 对象时会尽量保留资源在各个 `Media` 类中定义的相对顺序。

例如：

```pycon
>>> from django import forms
>>> class CalendarWidget(forms.TextInput):
...     class Media:
...         js = ["jQuery.js", "calendar.js", "noConflict.js"]
...
>>> class TimeWidget(forms.TextInput):
...     class Media:
...         js = ["jQuery.js", "time.js", "noConflict.js"]
...
>>> w1 = CalendarWidget()
>>> w2 = TimeWidget()
>>> print(w1.media + w2.media)
<script src="https://static.example.com/jQuery.js"></script>
<script src="https://static.example.com/calendar.js"></script>
<script src="https://static.example.com/time.js"></script>
<script src="https://static.example.com/noConflict.js"></script>
```

以冲突的顺序组合包含资源的 `Media` 对象，会产生一个 `MediaOrderConflictWarning`。

## 表单上的 `Media`

部件并不是唯一可以拥有 `media` 定义的对象——表单也可以定义 `media`。表单上 `media` 定义的规则与部件的规则相同：声明可以是静态的或动态的；这些声明的路径规则和继承规则完全相同。

无论你是否定义了 `media` 声明，*所有* Form 对象都有 `media` 属性。此属性的默认值，就是构成该表单的所有部件的 `media` 定义相加的结果：

```pycon
>>> from django import forms
>>> class ContactForm(forms.Form):
...     date = DateField(widget=CalendarWidget)
...     name = CharField(max_length=40, widget=OtherWidget)
...

>>> f = ContactForm()
>>> f.media
<link href="https://static.example.com/pretty.css" media="all" rel="stylesheet">
<script src="https://static.example.com/animations.js"></script>
<script src="https://static.example.com/actions.js"></script>
<script src="https://static.example.com/whizbang.js"></script>
```

如果你想给表单关联额外的资源——例如用于表单布局的 CSS——就为表单添加一个 `Media` 声明：

```pycon
>>> class ContactForm(forms.Form):
...     date = DateField(widget=CalendarWidget)
...     name = CharField(max_length=40, widget=OtherWidget)
...     class Media:
...         css = {
...             "all": ["layout.css"],
...         }
...

>>> f = ContactForm()
>>> f.media
<link href="https://static.example.com/pretty.css" media="all" rel="stylesheet">
<link href="https://static.example.com/layout.css" media="all" rel="stylesheet">
<script src="https://static.example.com/animations.js"></script>
<script src="https://static.example.com/actions.js"></script>
<script src="https://static.example.com/whizbang.js"></script>
```
