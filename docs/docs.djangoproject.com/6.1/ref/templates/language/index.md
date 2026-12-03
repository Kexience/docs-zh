---
source_url: https://docs.djangoproject.com/en/6.1/ref/templates/language/
source_hash: sha256:990ccb430ec4bc85b36f2fcdad686495e7b0172c84e2d6eea921368746ca3766
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# Django 模板语言

本文档说明 Django 模板系统的语言语法。如果你想要关于它如何工作以及如何扩展它的更技术性的视角，请参阅 [Django 模板语言：面向 Python 程序员](../api/index.md)。

Django 的模板语言旨在在强大与易用之间取得平衡。它的设计目标是让习惯使用 HTML 的人感到舒适。如果你接触过其他基于文本的模板语言，例如 [Smarty](https://www.smarty.net/) 或 [Jinja2](https://palletsprojects.com/p/jinja/)，你应该会对 Django 的模板感到非常熟悉。

> **理念**
>
> 如果你有编程背景，或者习惯于把编程代码直接混入 HTML 的语言，那么你要记住：Django 模板系统并不是简单地把 Python 嵌入 HTML。这是有意设计的：模板系统意在表达表现层，而不是程序逻辑。
>
> Django 模板系统提供的标签在功能上类似于某些编程结构——用于布尔测试的 [`if`](../builtins/index.md#std-templatetag-if) 标签、用于循环的 [`for`](../builtins/index.md#std-templatetag-for) 标签等等——但这些标签并不是简单地作为相应的 Python 代码执行，模板系统也不会执行任意的 Python 表达式。默认只支持下面列出的标签、过滤器和语法（不过你可以按需为模板语言添加[自己的扩展](../../../howto/custom-template-tags/index.md)）。

## 模板

模板是一个文本文件。它可以生成任何基于文本的格式（HTML、XML、CSV 等）。

模板包含**变量**，它在模板求值时被替换为值；还包含**标签**，它控制模板的逻辑。

下面是一个说明了若干基础概念的最小模板。每个元素都会在本文档后面解释。

```html+django
{% extends "base_generic.html" %}

{% block title %}{{ section.title }}{% endblock %}

{% block content %}
<h1>{{ section.title }}</h1>

{% for story in story_list %}
<h2>
  <a href="{{ story.get_absolute_url }}">
    {{ story.headline|upper }}
  </a>
</h2>
<p>{{ story.tease|truncatewords:"100" }}</p>
{% endfor %}
{% endblock %}
```

> **理念**
>
> 为什么要使用基于文本的模板，而不是基于 XML 的模板（例如 Zope 的 TAL）？我们希望 Django 的模板语言不仅能用于 XML/HTML 模板。你可以把模板语言用于任何基于文本的格式，例如电子邮件、JavaScript 和 CSV。

## 变量

变量看起来像这样：`{{ variable }}`。当模板引擎遇到变量时，它会求值该变量并用结果替换它。变量名由字母数字字符和下划线（`"_"`）的任意组合构成，但不能以下划线开头，也不能是数字。点号（`"."`）也会出现在变量部分中，不过如下文所示，它有特殊含义。重要的是，*变量名中不能有空格或标点字符。*

使用点号（`.`）访问变量的属性。

> **幕后机理**
>
> 从技术上说，当模板系统遇到点号时，它会按以下顺序尝试查找：
>
> - 字典查找
> - 属性或方法查找
> - 数字索引查找
>
> 如果得到的值是可调用的，则会不带参数地调用它。调用的结果成为模板值。
>
> 这个查找顺序对覆盖了字典查找的对象可能造成一些意外行为。例如，考虑下面这段试图遍历 `collections.defaultdict` 的代码：
>
> ```html+django
> {% for k, v in defaultdict.items %}
>     Do something with k and v here...
> {% endfor %}
> ```
>
> 因为字典查找先发生，所以该行为会生效，提供一个默认值，而不是使用原本想要的 `.items()` 方法。在这种情况下，可以考虑先转换为字典。

在上面的例子中，`{{ section.title }}` 会被替换为 `section` 对象的 `title` 属性。

如果你使用一个不存在的变量，模板系统会插入 `string_if_invalid` 选项的值，它默认为 `''`（空字符串）。

请注意，在 `{{ foo.bar }}` 这样的模板表达式中，“bar”会被解释为字面字符串，而不会使用名为“bar”的变量的值，即使模板上下文中存在该变量。

以下划线开头的变量属性可能无法访问，因为它们通常被视为私有。

## 过滤器

你可以使用**过滤器**修改变量以便显示。

过滤器看起来像这样：`{{ name|lower }}`。这会显示 `{{ name }}` 变量经过 [`lower`](../builtins/index.md#std-templatefilter-lower) 过滤器（把文本转换为小写）之后的值。使用管道符（`|`）来应用过滤器。

过滤器可以“链式”使用。一个过滤器的输出会被应用到下一个。`{{ text|escape|linebreaks }}` 是一个常见的惯用法，用于转义文本内容，然后把换行转换为 `<p>` 标签。

有些过滤器接受参数。过滤器参数看起来像这样：`{{ bio|truncatewords:30 }}`。这会显示 `bio` 变量的前 30 个词。

包含空格的过滤器参数必须加引号；例如，要用逗号加空格连接一个列表，你会使用 `{{ list|join:", " }}`。

Django 提供了大约六十个内置模板过滤器。你可以在[内置过滤器参考](../builtins/index.md#ref-templates-builtins-filters)中读到它们的全部内容。为了让你先尝尝有哪些可用，下面列出一些较常用的模板过滤器：

**[`default`](../builtins/index.md#std-templatefilter-default)**

如果变量为假或为空，则使用给定的默认值。否则使用变量的值。例如：

```html+django
{{ value|default:"nothing" }}
```

如果 `value` 未提供或为空，上面的内容会显示“`nothing`”。

**[`length`](../builtins/index.md#std-templatefilter-length)**

返回值的长度。它既适用于字符串，也适用于列表。例如：

```html+django
{{ value|length }}
```

如果 `value` 是 `['a', 'b', 'c', 'd']`，输出将是 `4`。

**[`filesizeformat`](../builtins/index.md#std-templatefilter-filesizeformat)**

把值格式化为“人类可读”的文件大小（即 `'13 KB'`、`'4.1 MB'`、`'102 bytes'` 等）。例如：

```html+django
{{ value|filesizeformat }}
```

如果 `value` 是 123456789，输出将是 `117.7 MB`。

再次说明，这些只是几个例子；完整列表请参阅[内置过滤器参考](../builtins/index.md#ref-templates-builtins-filters)。

你也可以创建自己的自定义模板过滤器；请参阅[如何创建自定义模板标签与过滤器](../../../howto/custom-template-tags/index.md)。

> **参见**
>
> Django 的管理后台可以包含给定站点所有可用模板标签与过滤器的完整参考。请参阅 [Django 管理后台文档生成器](../../contrib/admin/admindocs/index.md)。

## 标签

标签看起来像这样：`{% tag %}`。标签比变量更复杂：有些在输出中创建文本，有些通过执行循环或逻辑来控制流程，还有些把外部信息加载到模板中供后续变量使用。

有些标签需要开始和结束标签（即 `{% tag %} ... tag contents ... {% endtag %}`）。

Django 自带大约两打内置模板标签。你可以在[内置标签参考](../builtins/index.md#ref-templates-builtins-tags)中读到它们的全部内容。为了让你先尝尝有哪些可用，下面列出一些较常用的标签：

**[`for`](../builtins/index.md#std-templatetag-for)**

遍历数组中的每一项。例如，要显示 `athlete_list` 中提供的运动员列表：

```html+django
<ul>
{% for athlete in athlete_list %}
    <li>{{ athlete.name }}</li>
{% endfor %}
</ul>
```

**[`if`](../builtins/index.md#std-templatetag-if)、`elif` 和 `else`**

对变量求值，如果该变量为“真”，则显示块的内容：

```html+django
{% if athlete_list %}
    Number of athletes: {{ athlete_list|length }}
{% elif athlete_in_locker_room_list %}
    Athletes should be out of the locker room soon!
{% else %}
    No athletes.
{% endif %}
```

在上面的例子中，如果 `athlete_list` 不为空，运动员数量会由 `{{ athlete_list|length }}` 变量显示。否则，如果 `athlete_in_locker_room_list` 不为空，会显示消息“Athletes should be out…”。如果两个列表都为空，会显示“No athletes.”。

你也可以在 [`if`](../builtins/index.md#std-templatetag-if) 标签中使用过滤器和各种运算符：

```html+django
{% if athlete_list|length > 1 %}
   Team: {% for athlete in athlete_list %} ... {% endfor %}
{% else %}
   Athlete: {{ athlete_list.0.name }}
{% endif %}
```

虽然上面的例子可以工作，但要注意大多数模板过滤器返回字符串，因此使用过滤器进行数学比较通常不会按你的预期工作。[`length`](../builtins/index.md#std-templatefilter-length) 是一个例外。

**[`block`](../builtins/index.md#std-templatetag-block) 和 [`extends`](../builtins/index.md#std-templatetag-extends)**

建立[模板继承](#id1)（见下文），这是一种减少模板中“样板内容”的强大方式。

再次说明，以上只是整个列表中的一部分；完整列表请参阅[内置标签参考](../builtins/index.md#ref-templates-builtins-tags)。

你也可以创建自己的自定义模板标签；请参阅[如何创建自定义模板标签与过滤器](../../../howto/custom-template-tags/index.md)。

> **参见**
>
> Django 的管理后台可以包含给定站点所有可用模板标签与过滤器的完整参考。请参阅 [Django 管理后台文档生成器](../../contrib/admin/admindocs/index.md)。

## 注释

要注释掉模板中某行的一部分，请使用注释语法：`{# #}`。

例如，这个模板会渲染为 `'hello'`：

```html+django
{# greeting #}hello
```

注释可以包含任何模板代码，无论有效与否。例如：

```html+django
{# {% if foo %}bar{% else %} #}
```

此语法只能用于单行注释（`{#` 与 `#}` 定界符之间不允许有换行）。如果你需要注释掉模板中的多行部分，请参阅 [`comment`](../builtins/index.md#std-templatetag-comment) 标签。

## 模板继承

Django 模板引擎最强大——因而也最复杂——的部分是模板继承。模板继承让你可以构建一个基础“骨架”模板，其中包含站点的所有公共元素，并定义子模板可以覆盖的**块**。

让我们从一个例子开始看模板继承：

```html+django
<!DOCTYPE html>
<html lang="en">
<head>
    <link rel="stylesheet" href="style.css">
    <title>{% block title %}My amazing site{% endblock %}</title>
</head>

<body>
    <div id="sidebar">
        {% block sidebar %}
        <ul>
            <li><a href="/">Home</a></li>
            <li><a href="/blog/">Blog</a></li>
        </ul>
        {% endblock %}
    </div>

    <div id="content">
        {% block content %}{% endblock %}
    </div>
</body>
</html>
```

这个模板我们称之为 `base.html`，它定义了一个你可能用于两栏页面的 HTML 骨架文档。“子”模板的任务是用内容填充这些空块。

在这个例子中，[`block`](../builtins/index.md#std-templatetag-block) 标签定义了三个子模板可以填充的块。[`block`](../builtins/index.md#std-templatetag-block) 标签所做的只是告诉模板引擎，子模板可以覆盖模板的这些部分。

子模板可能看起来像这样：

```html+django
{% extends "base.html" %}

{% block title %}My amazing blog{% endblock %}

{% block content %}
{% for entry in blog_entries %}
    <h2>{{ entry.title }}</h2>
    <p>{{ entry.body }}</p>
{% endfor %}
{% endblock %}
```

[`extends`](../builtins/index.md#std-templatetag-extends) 标签在这里是关键。它告诉模板引擎，此模板“扩展”另一个模板。当模板系统求值此模板时，它首先定位父模板——在本例中是“base.html”。

此时，模板引擎会注意到 `base.html` 中的三个 [`block`](../builtins/index.md#std-templatetag-block) 标签，并用子模板的内容替换这些块。根据 `blog_entries` 的值，输出可能像这样：

```html+django
<!DOCTYPE html>
<html lang="en">
<head>
    <link rel="stylesheet" href="style.css">
    <title>My amazing blog</title>
</head>

<body>
    <div id="sidebar">
        <ul>
            <li><a href="/">Home</a></li>
            <li><a href="/blog/">Blog</a></li>
        </ul>
    </div>

    <div id="content">
        <h2>Entry one</h2>
        <p>This is my first entry.</p>

        <h2>Entry two</h2>
        <p>This is my second entry.</p>
    </div>
</body>
</html>
```

注意，由于子模板没有定义 `sidebar` 块，因此取而代之使用了父模板中的值。父模板中 `{% block %}` 标签内的内容始终被用作后备内容。

你可以使用任意多层继承。使用继承的一种常见方式是下面这种三层方法：

- 创建一个 `base.html` 模板，包含站点的主要外观与风格。
- 为站点的每个“区段”创建一个 `base_SECTIONNAME.html` 模板。例如 `base_news.html`、`base_sports.html`。这些模板都扩展 `base.html`，并包含区段特有的样式／设计。
- 为每种页面类型创建单独的模板，例如新闻文章或博客条目。这些模板扩展相应的区段模板。

这种方法最大化了代码复用，并有助于向共享内容区域（例如全站导航）添加条目。

以下是一些使用继承的技巧：

- 如果你在模板中使用 [`{% extends %}`](../builtins/index.md#std-templatetag-extends)，它必须是该模板中的第一个模板标签。否则模板继承不会生效。
- 基础模板中的 [`{% block %}`](../builtins/index.md#std-templatetag-block) 标签越多越好。记住，子模板不必定义所有父块，因此你可以在许多块中填入合理的默认值，之后再只定义需要的那些。钩子多一些比少一些更好。
- 如果你发现自己在多个模板中重复相同的内容，这大概意味着你应该把该内容移到父模板的 `{% block %}` 中。
- 如果你需要取得父模板中块的内容，`{{ block.super }}` 变量可以做到。当你想在父块内容的基础上追加内容而不是完全覆盖它时，这很有用。使用 `{{ block.super }}` 插入的数据不会被自动转义（见[下一节](#automatic-html-escaping)），因为它在父模板中已经（如果需要的话）被转义过了。
- 通过使用与你所继承的模板相同的名称，[`{% extends %}`](../builtins/index.md#std-templatetag-extends) 可以在继承模板的同时覆盖它。与 `{{ block.super }}` 结合，这可以成为进行小幅定制的强大方式。完整示例请参阅《覆盖模板》操作指南中的[扩展被覆盖的模板](../../../howto/overriding-templates/index.md#extending-an-overridden-template)。
- 使用模板标签 `as` 语法在 [`{% block %}`](../builtins/index.md#std-templatetag-block) 之外创建的变量，不能在块内使用。例如，下面这个模板不会渲染任何内容：

  ```html+django
  {% translate "Title" as title %}
  {% block content %}{{ title }}{% endblock %}
  ```
- 为了更易读，你可以选择给 `{% endblock %}` 标签一个*名称*。例如：

  ```html+django
  {% block content %}
  ...
  {% endblock content %}
  ```

  在较大的模板中，这种技巧有助于看清哪些 `{% block %}` 标签正在被关闭。
- [`{% block %}`](../builtins/index.md#std-templatetag-block) 标签会先被求值。这就是为什么无论外围标签的真值如何，块的内容总会被覆盖。例如，这个模板*总是*会覆盖 `title` 块的内容：

  ```html+django
  {% if change_title %}
      {% block title %}Hello!{% endblock title %}
  {% endif %}
  ```

最后要注意，你不能在同一个模板中定义多个同名的 [`block`](../builtins/index.md#std-templatetag-block) 标签。存在这一限制是因为块标签在“两个”方向上工作。也就是说，块标签不仅提供一个可填充的洞——它还在*父*模板中定义了填充该洞的内容。如果一个模板中有两个同名的 [`block`](../builtins/index.md#std-templatetag-block) 标签，该模板的父模板就不知道应该使用哪个块的内容。

## 模板片段

Django 6.0 中的新增功能。

模板片段（template partial）在模板文件内定义可复用的模板片段。它们是自包含的组件，可以在同一个模板中多次渲染，有助于避免重复并保持一致输出。

### 基本语法

可以使用 [`partialdef`](../builtins/index.md#std-templatetag-partialdef) 标签定义一个片段：

**authors.html**

```html+django
{% partialdef user-info %}
    <div id="user-info-{{ user.username }}">
        <h3>{{ user.name }}</h3>
        <p>{{ user.bio }}</p>
    </div>
{% endpartialdef %}
```

为了更易读，可以在 `{% endpartialdef %}` 结束标签中包含名称：

```html+django
{% partialdef user-info %}
    {# ... #}
{% endpartialdef user-info %}
```

模板片段可以使用 [`partial`](../builtins/index.md#std-templatetag-partial) 标签渲染：

```html+django
{% partial user-info %}
```

### 片段复用

一个模板片段可以多次复用：

**authors.html**

```html+django
{% block content %}
    <h2>Authors</h2>
    {% for user in authors %}
        {% partial user-info %}
    {% endfor %}

    <h2>Editors</h2>
    {% for user in editors %}
        {% partial user-info %}
    {% endfor %}
{% endblock %}
```

每次使用具名片段时，都会以当前的模板上下文渲染该片段的内容。

### 内联片段

使用 `inline` 参数可以就地定义并渲染模板片段。这既定义了供后续复用的片段，又立即在其定义处渲染它：

```html+django
{# Define and render immediately. #}
{% partialdef user-info inline %}
    <div id="user-info-{{ user.username }}">
        <h3>{{ user.name }}</h3>
        <p>{{ user.bio }}</p>
    </div>
{% endpartialdef %}

{# Other page content here. #}

{# Reuse later elsewhere in the template. #}
<section class="featured-authors">
    <h2>Featured Authors</h2>
    {% for user in featured %}
        {% partial user-info %}
    {% endfor %}
</section>
```

### 直接访问片段

用 [`partialdef`](../builtins/index.md#std-templatetag-partialdef) 定义的模板片段可以通过 `template.html#partial_name` 语法，在模板加载或包含时直接访问。

例如，使用 [`render()`](../../../topics/http/shortcuts/index.md#django.shortcuts.render) 快捷函数，下面的代码只渲染 `authors.html` 模板中定义的名为 `user-info` 的片段：

```python
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404, render

def user_info_partial(request, user_id):
    user = get_object_or_404(User, id=user_id)
    return render(request, "authors.html#user-info", {"user": user})
```

这种方法对于用渲染后的模板片段只更新页面特定部分的 AJAX 风格请求特别有用。

模板片段也可以使用 [`include`](../builtins/index.md#std-templatetag-include) 模板标签并加上相同的 `#` 指令来包含：

```html+django
{% include "authors.html#user-info" %}
```

### 上下文处理

模板片段使用当前的模板上下文渲染。它们在循环中以及使用上下文变量时都能按预期工作：

```html+django
{% for user in users %}
    {% partial user-info %}
{% endfor %}
```

可以使用 [`with`](../builtins/index.md#std-templatetag-with) 标签调整上下文变量：

```html+django
{% with user=featured_author %}
    <h2>Featured Author of the Month</h2>
    {% partial user-info %}
{% endwith %}
```

## 自动 HTML 转义

从模板生成 HTML 时，始终存在变量包含影响结果 HTML 的字符的风险。例如，考虑这个模板片段：

```html+django
Hello, {{ name }}
```

乍看之下，这似乎是显示用户名字的一种无害方式，但想想如果用户把自己的名字输入成这样会发生什么：

```html+django
<script>alert('hello')</script>
```

使用这个名字值，模板会被渲染为：

```html+django
Hello, <script>alert('hello')</script>
```

……这意味着浏览器会弹出一个 JavaScript 警告框！

类似地，如果名字中含有 `'<'` 符号，像这样呢？

```html
<b>username
```

那会导致模板被渲染成这样：

```html+django
Hello, <b>username
```

……而这又会导致网页的其余部分变成粗体！

显然，不应盲目信任用户提交的数据并把它直接插入你的网页，因为恶意用户可以利用这种漏洞做出潜在的有害行为。这类安全漏洞被称为[跨站脚本](https://en.wikipedia.org/wiki/Cross-site_scripting)（XSS）攻击。

为避免这个问题，你有两个选择：

- 第一，确保对每个不可信的变量运行 [`escape`](../builtins/index.md#std-templatefilter-escape) 过滤器（下文有文档），它会把可能有危害的 HTML 字符转换为无害字符。这曾是 Django 最初几年的默认做法，但问题在于它把责任压在*你*——开发者／模板作者——身上，要确保转义一切。忘记转义数据是很容易的。
- 第二，你可以利用 Django 的自动 HTML 转义。本节余下部分将说明自动转义如何工作。

在 Django 中默认情况下，每个模板都会自动转义每个变量标签的输出。具体来说，以下五个字符会被转义：

- `<` 转换为 `&lt;`
- `>` 转换为 `&gt;`
- `'`（单引号）转换为 `&#x27;`
- `"`（双引号）转换为 `&quot;`
- `&` 转换为 `&amp;`

再次强调，这种行为默认开启。如果你使用 Django 的模板系统，你就受到保护。

### 如何关闭它

如果你不希望数据被自动转义——在站点级、模板级或变量级——可以用几种方式关闭它。

为什么要关闭它？因为有时候模板变量包含你*打算*作为原始 HTML 渲染的数据，这种情况下你不希望其内容被转义。例如，你可能在数据库中存了一段 HTML，并希望直接把它嵌入模板。又或者，你用 Django 的模板系统生成*非* HTML 的文本——例如电子邮件消息。

#### 针对单个变量

要为单个变量禁用自动转义，请使用 [`safe`](../builtins/index.md#std-templatefilter-safe) 过滤器：

```html+django
This will be escaped: {{ data }}
This will not be escaped: {{ data|safe }}
```

把 *safe* 理解为*免于进一步转义*或*可以安全地解释为 HTML*的简写。在这个例子中，如果 `data` 含有 `'<b>'`，输出将是：

```html+django
This will be escaped: &lt;b&gt;
This will not be escaped: <b>
```

#### 针对模板块

要控制某个模板的自动转义，请把该模板（或模板的特定部分）包裹在 [`autoescape`](../builtins/index.md#std-templatetag-autoescape) 标签中，像这样：

```html+django
{% autoescape off %}
    Hello {{ name }}
{% endautoescape %}
```

[`autoescape`](../builtins/index.md#std-templatetag-autoescape) 标签接受 `on` 或 `off` 作为参数。有时候，你可能希望在自动转义本来会被禁用时强制开启它。下面是一个示例模板：

```html+django
Auto-escaping is on by default. Hello {{ name }}

{% autoescape off %}
    This will not be auto-escaped: {{ data }}.

    Nor this: {{ other_data }}
    {% autoescape on %}
        Auto-escaping applies again: {{ name }}
    {% endautoescape %}
{% endautoescape %}
```

自动转义标签会像所有块标签一样，把它的效果传递给扩展当前模板的模板，以及通过 [`include`](../builtins/index.md#std-templatetag-include) 标签包含的模板。例如：

**base.html**

```html+django
{% autoescape off %}
<h1>{% block title %}{% endblock %}</h1>
{% block content %}
{% endblock %}
{% endautoescape %}
```

**child.html**

```html+django
{% extends "base.html" %}
{% block title %}This &amp; that{% endblock %}
{% block content %}{{ greeting }}{% endblock %}
```

由于基础模板中关闭了自动转义，子模板中也会关闭它，因此当 `greeting` 变量包含字符串 `<b>Hello!</b>` 时，渲染出的 HTML 如下：

```html+django
<h1>This &amp; that</h1>
<b>Hello!</b>
```

### 说明

一般来说，模板作者不需要太担心自动转义。Python 侧的开发者（编写视图和自定义过滤器的人）需要考虑数据不应被转义的场合，并适当地标记数据，好让模板中的一切开箱即用。

如果你创建的模板可能会在不确定自动转义是否启用的情形下使用，那么就给任何需要转义的变量加上 [`escape`](../builtins/index.md#std-templatefilter-escape) 过滤器。当自动转义开启时，[`escape`](../builtins/index.md#std-templatefilter-escape) 过滤器不会*双重转义*数据——[`escape`](../builtins/index.md#std-templatefilter-escape) 过滤器不影响已被自动转义的变量。

### 字符串字面量与自动转义

正如前面提到的，过滤器参数可以是字符串：

```html+django
{{ data|default:"This is a string literal." }}
```

所有字符串字面量都会**不经**任何自动转义地插入模板——它们的作用就像都经过 [`safe`](../builtins/index.md#std-templatefilter-safe) 过滤器一样。这样做的理由是，模板作者控制着字符串字面量的内容，因此可以在编写模板时确保文本被正确转义。

这意味着你应该这样写：

```html+django
{{ data|default:"3 &lt; 2" }}
```

……而不是：

```html+django
{{ data|default:"3 < 2" }}  {# Bad! Don't do this. #}
```

这不会影响变量本身传来的数据。如果必要，变量内容仍会被自动转义，因为它们超出了模板作者的控制范围。

## 访问方法调用

附加到对象上的大多数方法调用也可以在模板中使用。这意味着模板能访问的远不止类属性（例如字段名）和从视图传入的变量。例如，Django ORM 提供了[“entry_set”](../../../topics/db/queries/index.md#topics-db-queries-related)语法，用于找出通过外键关联的对象集合。因此，给定一个名为“comment”的模型，它与名为“task”的模型有外键关系，你可以像这样遍历附加到某个任务上的所有评论：

```html+django
{% for comment in task.comment_set.all %}
    {{ comment }}
{% endfor %}
```

类似地，[QuerySet](../../models/querysets/index.md) 提供 `count()` 方法，用于统计其包含的对象数量。因此，你可以这样获得与当前任务相关的所有评论数量：

```html+django
{{ task.comment_set.all.count }}
```

你也可以访问在自己的模型上显式定义的方法：

**models.py**

```python
class Task(models.Model):
    def foo(self):
        return "bar"
```

**template.html**

```html+django
{{ task.foo }}
```

由于 Django 有意限制模板语言中可用的逻辑处理量，因此无法向从模板中访问的方法调用传递参数。数据应在视图中计算好，再传给模板显示。

## 自定义标签与过滤器库

某些应用提供了自定义标签与过滤器库。要在模板中使用它们，请确保该应用位于 [`INSTALLED_APPS`](../../settings/index.md#std-setting-INSTALLED_APPS) 中（本例中我们会加入 `'django.contrib.humanize'`），然后在模板中使用 [`load`](../builtins/index.md#std-templatetag-load) 标签：

```html+django
{% load humanize %}

{{ 45000|intcomma }}
```

在上面的例子中，[`load`](../builtins/index.md#std-templatetag-load) 标签加载 `humanize` 标签库，从而使 `intcomma` 过滤器可供使用。如果你启用了 [`django.contrib.admindocs`](../../contrib/admin/admindocs/index.md#module-django.contrib.admindocs)，可以在管理后台的文档区域找到你的安装中自定义库的列表。

[`load`](../builtins/index.md#std-templatetag-load) 标签可以接受多个库名称，用空格分隔。示例：

```html+django
{% load humanize i18n %}
```

有关编写自定义模板库的信息，请参阅[如何创建自定义模板标签与过滤器](../../../howto/custom-template-tags/index.md)。

### 自定义库与模板继承

当你加载自定义标签或过滤器库时，这些标签／过滤器只对当前模板可用——对模板继承路径上的任何父模板或子模板都不可用。

例如，如果模板 `foo.html` 中有 `{% load humanize %}`，那么子模板（例如含有 `{% extends "foo.html" %}` 的模板）将*无法*访问 humanize 模板标签与过滤器。子模板要负责自己的 `{% load humanize %}`。

这是出于可维护性与清晰性考虑的特性。

> **参见**
>
> **[模板参考](../index.md)**
>
> 涵盖内置标签、内置过滤器、使用替代模板语言等内容。
