---
source_url: https://docs.djangoproject.com/en/6.1/ref/templates/builtins/
source_hash: sha256:749bc0d6819c7ed2fbbd918df970242d535ed029b324d6e6608bdadd944847de
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 内置模板标签与过滤器

本文档介绍 Django 的内置模板标签与过滤器。建议你使用[自动文档](../../contrib/admin/admindocs/index.md)（如果可用），因为它还会包含已安装的任何自定义标签或过滤器的文档。

## 内置标签参考

### `autoescape`

控制当前的自动转义行为。该标签接受 `on` 或 `off` 作为参数，由此决定块内是否生效自动转义。该块以 `endautoescape` 结束标签关闭。

用法示例：

```html+django
{% autoescape on %}
    {{ body }}
{% endautoescape %}
```

当自动转义生效时，所有来自变量的内容都会在放入输出之前（但在应用任何过滤器之后）经过 HTML 转义。这等同于对每个变量手动应用 [`escape`](#std-templatefilter-escape) 过滤器。

唯一的例外是那些已被标记为免于转义的变量。变量可能因为以下原因被标记为“安全”：填充变量的代码把它标记为安全，应用了 [`safe`](#std-templatefilter-safe) 或 [`escape`](#std-templatefilter-escape) 过滤器，或者它是先前某个把字符串标记为“安全”的过滤器的结果。

在禁用自动转义的范围内，链式过滤器（包括 [`escape`](#std-templatefilter-escape)）可能导致意外（但有文档说明）的结果，例如下面这样：

```html+django
{% autoescape off %}
    {{ my_list|join:", "|escape }}
{% endautoescape %}
```

上面的代码会输出 `my_list` 中连接后的元素而不进行转义。这是因为过滤器链序列先对 `my_list` 执行 [`join`](#std-templatefilter-join)（由于 `autoescape` 为 `off`，不会对每个元素应用转义），并把结果标记为安全。随后，这个安全的结果会被送入 [`escape`](#std-templatefilter-escape) 过滤器，而该过滤器不会再进行第二轮转义。

要正确转义序列中的每个元素，请使用 [`escapeseq`](#std-templatefilter-escapeseq) 过滤器：

```html+django
{% autoescape off %}
    {{ my_list|escapeseq|join:", " }}
{% endautoescape %}
```

### `block`

定义一个可被子模板覆盖的块。更多信息请参阅[模板继承](../language/index.md#template-inheritance)。

### `comment`

忽略 `{% comment %}` 与 `{% endcomment %}` 之间的一切内容。可以在第一个标签中插入可选的注释。例如，在注释掉代码以说明为何禁用该代码时，这很有用。

用法示例：

```html+django
<p>Rendered text with {{ pub_date|date:"c" }}</p>
{% comment "Optional note" %}
    <p>Commented out text with {{ create_date|date:"c" }}</p>
{% endcomment %}
```

`comment` 标签不能嵌套。

### `csrf_token`

此标签用于 CSRF 防护，如[跨站请求伪造](../../csrf/index.md)文档中所述。

### `csp_nonce_attr`

Django 6.1 中的新增功能。

当不带参数调用时，如果配置了 [`csp()`](../api/index.md#django.template.context_processors.csp) 上下文处理器，则渲染一个 `nonce="<value>"` HTML 属性，否则渲染空字符串。可在 `<script>` 或 `<link>` 元素中使用它，以便在基于 nonce 的内容安全策略下允许它们：

```html+django
<script src="/path/to/script.js" {% csp_nonce_attr %}></script>
<link rel="stylesheet" href="/path/to/style.css" {% csp_nonce_attr %}>
```

当以 [`Media`](../../../topics/forms/media/index.md#django.forms.Media) 对象作为参数调用时，渲染其资源，并为每个 `<script>` 和 `<link>` 元素应用 CSP nonce：

```html+django
{% csp_nonce_attr form.media %}
```

在两种形式下，如果未配置该上下文处理器，资源会在不带 nonce 属性的情况下渲染。

完整配置详情请参阅 [Nonce 用法](../../csp/index.md#csp-nonce)。

### `cycle`

每次遇到此标签时，产生它的参数之一。第一次遇到时产生第一个参数，第二次遇到时产生第二个参数，依此类推。所有参数用尽后，该标签循环回到第一个参数并再次产生它。

这个标签在循环中特别有用：

```html+django
{% for o in some_list %}
    <tr class="{% cycle 'row1' 'row2' %}">
        ...
    </tr>
{% endfor %}
```

第一次迭代产生的 HTML 引用类 `row1`，第二次引用 `row2`，第三次又引用 `row1`，循环的每次迭代都如此。

你也可以使用变量。例如，如果你有两个模板变量 `rowvalue1` 和 `rowvalue2`，可以像这样在它们的值之间交替：

```html+django
{% for o in some_list %}
    <tr class="{% cycle rowvalue1 rowvalue2 %}">
        ...
    </tr>
{% endfor %}
```

循环中包含的变量会被转义。你可以用以下方式禁用自动转义：

```html+django
{% for o in some_list %}
    <tr class="{% autoescape off %}{% cycle rowvalue1 rowvalue2 %}{% endautoescape %}">
        ...
    </tr>
{% endfor %}
```

你可以混合使用变量和字符串：

```html+django
{% for o in some_list %}
    <tr class="{% cycle 'row1' rowvalue2 'row3' %}">
        ...
    </tr>
{% endfor %}
```

在某些情况下，你可能想引用循环的当前值而不前进到下一个值。为此，用 “as” 给 `{% cycle %}` 标签一个名称，像这样：

```html+django
{% cycle 'row1' 'row2' as rowcolors %}
```

从那时起，你可以在模板中的任何位置，通过把循环名称作为上下文变量引用来插入循环的当前值。如果你想把循环推进到下一个值，而不依赖原来的 `cycle` 标签，可以使用另一个 `cycle` 标签并指定该变量的名称。因此，下面的模板：

```html+django
<tr>
    <td class="{% cycle 'row1' 'row2' as rowcolors %}">...</td>
    <td class="{{ rowcolors }}">...</td>
</tr>
<tr>
    <td class="{% cycle rowcolors %}">...</td>
    <td class="{{ rowcolors }}">...</td>
</tr>
```

会输出：

```html+django
<tr>
    <td class="row1">...</td>
    <td class="row1">...</td>
</tr>
<tr>
    <td class="row2">...</td>
    <td class="row2">...</td>
</tr>
```

你可以在 `cycle` 标签中使用任意数量的值，用空格分隔。用单引号（`'`）或双引号（`"`）包裹的值被视为字符串字面量，而没有引号的值被视为模板变量。

默认情况下，当你在 cycle 标签中使用 `as` 关键字时，启动循环的 `{% cycle %}` 自身也会产生循环中的第一个值。如果你想把该值用在嵌套循环或被包含的模板中，这可能会成为问题。如果你只想声明循环而不产生第一个值，可以在标签最后加上 `silent` 关键字。例如：

```html+django
{% for obj in some_list %}
    {% cycle 'row1' 'row2' as rowcolors silent %}
    <tr class="{{ rowcolors }}">{% include "subtemplate.html" %}</tr>
{% endfor %}
```

这会输出一个 `<tr>` 元素列表，其 `class` 在 `row1` 和 `row2` 之间交替。子模板将在其上下文中访问到 `rowcolors`，且该值会与包裹它的 `<tr>` 的 class 匹配。如果省略 `silent` 关键字，`row1` 和 `row2` 会作为普通文本输出在 `<tr>` 元素之外。

当在循环定义上使用 silent 关键字时，静默会自动应用于该特定 cycle 标签的所有后续使用。下面的模板会输出*什么也没有*，即使第二次调用 `{% cycle %}` 没有指定 `silent`：

```html+django
{% cycle 'row1' 'row2' as rowcolors silent %}
{% cycle rowcolors %}
```

你可以使用 [`resetcycle`](#std-templatetag-resetcycle) 标签，使 `{% cycle %}` 标签在下次遇到时从它的第一个值重新开始。

### `debug`

输出大量调试信息，包括当前上下文和已导入的模块。当 [`DEBUG`](../../settings/index.md#std-setting-DEBUG) 配置为 `False` 时，`{% debug %}` 不输出任何内容。

### `extends`

表示此模板扩展一个父模板。

此标签可以有两种用法：

- `{% extends "base.html" %}`（带引号）把字面值 `"base.html"` 用作要扩展的父模板名称。
- `{% extends variable %}` 使用 `variable` 的值。如果该变量求值为字符串，Django 会把该字符串用作父模板名称。如果该变量求值为 `Template` 对象，Django 会把该对象用作父模板。

更多信息请参阅[模板继承](../language/index.md#template-inheritance)。

通常模板名称是相对于模板加载器的根目录的。字符串参数也可以是以 `./` 或 `../` 开头的相对路径。例如，假设有以下目录结构：

```text
dir1/
    template.html
    base2.html
    my/
        base3.html
base1.html
```

在 `template.html` 中，以下路径都是有效的：

```html+django
{% extends "./base2.html" %}
{% extends "../base1.html" %}
{% extends "./my/base3.html" %}
```

### `filter`

通过一个或多个过滤器过滤块的内容。可以像变量语法那样，用管道符指定多个过滤器，过滤器也可以带参数。

注意，该块包含 `filter` 与 `endfilter` 标签之间的*所有*文本。

用法示例：

```html+django
{% filter force_escape|lower %}
    This text will be HTML-escaped, and will appear in all lowercase.
{% endfilter %}
```

> **注意**
>
> [`escape`](#std-templatefilter-escape) 与 [`safe`](#std-templatefilter-safe) 过滤器不能作为参数接受。请改用 [`autoescape`](#std-templatetag-autoescape) 标签来管理模板代码块的自动转义。

### `firstof`

输出第一个不为“假”的参数变量（即存在、不为空、不是假布尔值，也不是零数值）。如果所有传入的变量都为“假”，则输出空。

用法示例：

```html+django
{% firstof var1 var2 var3 %}
```

这等同于：

```html+django
{% if var1 %}
    {{ var1 }}
{% elif var2 %}
    {{ var2 }}
{% elif var3 %}
    {{ var3 }}
{% endif %}
```

你也可以用一个字符串字面量作为后备值，以防所有传入的变量都为假：

```html+django
{% firstof var1 var2 var3 "fallback value" %}
```

此标签会自动转义变量值。你可以用以下方式禁用自动转义：

```html+django
{% autoescape off %}
    {% firstof var1 var2 var3 "<strong>fallback value</strong>" %}
{% endautoescape %}
```

或者，如果只有部分变量应被转义，你可以使用：

```html+django
{% firstof var1 var2|safe var3 "<strong>fallback value</strong>"|safe %}
```

你可以使用语法 `{% firstof var1 var2 var3 as value %}` 把输出存到一个变量中。

### `for`

遍历数组中的每一项，使该项可在上下文变量中使用。例如，要显示 `athlete_list` 中提供的运动员列表：

```html+django
<ul>
{% for athlete in athlete_list %}
    <li>{{ athlete.name }}</li>
{% endfor %}
</ul>
```

你可以使用 `{% for obj in list reversed %}` 反向遍历列表。

如果你需要遍历一个列表的列表，可以把每个子列表中的值解包到各个变量中。例如，如果你的上下文包含一个由 (x,y) 坐标组成的、名为 `points` 的列表，你可以用下面的代码输出点的列表：

```html+django
{% for x, y in points %}
    There is a point at {{ x }},{{ y }}
{% endfor %}
```

如果你需要访问字典中的项，这同样有用。例如，如果你的上下文包含一个字典 `data`，下面的代码会显示该字典的键和值：

```html+django
{% for key, value in data.items %}
    {{ key }}: {{ value }}
{% endfor %}
```

请记住，对于点号运算符，字典键查找的优先级高于方法查找。因此，如果 `data` 字典包含名为 `'items'` 的键，`data.items` 将返回 `data['items']` 而不是 `data.items()`。如果你希望在模板中使用字典方法（`items`、`values`、`keys` 等），请避免添加与字典方法同名的键。更多关于点号运算符查找顺序的内容，请参阅[模板变量文档](../language/index.md#template-variables)。

for 循环设置了若干在循环内可用的变量：

| 变量 | 描述 |
|---|---|
| `forloop.counter` | 循环的当前迭代次数（从 1 开始索引） |
| `forloop.counter0` | 循环的当前迭代次数（从 0 开始索引） |
| `forloop.revcounter` | 从循环末尾算起的剩余迭代次数（从 1 开始索引） |
| `forloop.revcounter0` | 从循环末尾算起的剩余迭代次数（从 0 开始索引） |
| `forloop.first` | 如果这是第一次遍历循环，则为 True |
| `forloop.last` | 如果这是最后一次遍历循环，则为 True |
| `forloop.length` | 循环的长度 |
| `forloop.parentloop` | 对于嵌套循环，这是围绕当前循环的那个循环 |

Django 6.0 中的变更：

添加了变量 `forloop.length`。

### `for` … `empty`

`for` 标签可以接受一个可选的 `{% empty %}` 子句，如果给定的数组为空或找不到，则显示该子句的文本：

```html+django
<ul>
{% for athlete in athlete_list %}
    <li>{{ athlete.name }}</li>
{% empty %}
    <li>Sorry, no athletes in this list.</li>
{% endfor %}
</ul>
```

上面的内容等同于——但更简短、更清晰，而且可能更快——下面的内容：

```html+django
<ul>
  {% if athlete_list %}
    {% for athlete in athlete_list %}
      <li>{{ athlete.name }}</li>
    {% endfor %}
  {% else %}
    <li>Sorry, no athletes in this list.</li>
  {% endif %}
</ul>
```

### `if`

`{% if %}` 标签对变量求值，如果该变量为“真”（即存在、不为空，且不是假布尔值），则输出块的内容：

```html+django
{% if athlete_list %}
    Number of athletes: {{ athlete_list|length }}
{% elif athlete_in_locker_room_list %}
    Athletes should be out of the locker room soon!
{% else %}
    No athletes.
{% endif %}
```

在上面的例子中，如果 `athlete_list` 不为空，运动员数量会由 `{{ athlete_list|length }}` 变量显示。

如你所见，`if` 标签可以带一个或多个 `{% elif %}` 子句，以及一个在所有先前条件都不成立时显示的 `{% else %}` 子句。这些子句都是可选的。

#### 布尔运算符

[`if`](#std-templatetag-if) 标签可以使用 `and`、`or` 或 `not` 来测试多个变量，或对给定变量取反：

```html+django
{% if athlete_list and coach_list %}
    Both athletes and coaches are available.
{% endif %}

{% if not athlete_list %}
    There are no athletes.
{% endif %}

{% if athlete_list or coach_list %}
    There are some athletes or some coaches.
{% endif %}

{% if not athlete_list or coach_list %}
    There are no athletes or there are some coaches.
{% endif %}

{% if athlete_list and not coach_list %}
    There are some athletes and absolutely no coaches.
{% endif %}
```

允许在同一个标签中同时使用 `and` 和 `or` 子句，其中 `and` 的优先级高于 `or`，例如：

```html+django
{% if athlete_list and coach_list or cheerleader_list %}
```

会被解释为：

```python
if (athlete_list and coach_list) or cheerleader_list:
    ...
```

在 [`if`](#std-templatetag-if) 标签中使用真正的圆括号是无效语法。如果你需要用它们来表示优先级，应使用嵌套的 [`if`](#std-templatetag-if) 标签。

[`if`](#std-templatetag-if) 标签还可以使用运算符 `==`、`!=`、`<`、`>`、`<=`、`>=`、`in`、`not in`、`is` 和 `is not`，它们的工作方式如下：

##### `==` 运算符

相等。示例：

```html+django
{% if somevar == "x" %}
  This appears if variable somevar equals the string "x"
{% endif %}
```

##### `!=` 运算符

不相等。示例：

```html+django
{% if somevar != "x" %}
  This appears if variable somevar does not equal the string "x",
  or if somevar is not found in the context
{% endif %}
```

##### `<` 运算符

小于。示例：

```html+django
{% if somevar < 100 %}
  This appears if variable somevar is less than 100.
{% endif %}
```

##### `>` 运算符

大于。示例：

```html+django
{% if somevar > 0 %}
  This appears if variable somevar is greater than 0.
{% endif %}
```

##### `<=` 运算符

小于或等于。示例：

```html+django
{% if somevar <= 100 %}
  This appears if variable somevar is less than 100 or equal to 100.
{% endif %}
```

##### `>=` 运算符

大于或等于。示例：

```html+django
{% if somevar >= 1 %}
  This appears if variable somevar is greater than 1 or equal to 1.
{% endif %}
```

##### `in` 运算符

包含于。许多 Python 容器支持该运算符，用于测试给定值是否在容器中。以下是 `x in y` 会被如何解释的一些示例：

```html+django
{% if "bc" in "abcdef" %}
  This appears since "bc" is a substring of "abcdef"
{% endif %}

{% if "hello" in greetings %}
  If greetings is a list or set, one element of which is the string
  "hello", this will appear.
{% endif %}

{% if user in users %}
  If users is a QuerySet, this will appear if user is an
  instance that belongs to the QuerySet.
{% endif %}
```

##### `not in` 运算符

不包含于。这是 `in` 运算符的取反。

##### `is` 运算符

对象同一性。测试两个值是否是同一个对象。示例：

```html+django
{% if somevar is True %}
  This appears if and only if somevar is True.
{% endif %}

{% if somevar is None %}
  This appears if somevar is None, or if somevar is not found in the context.
{% endif %}
```

##### `is not` 运算符

对象同一性的取反。测试两个值是否不是同一个对象。这是 `is` 运算符的取反。示例：

```html+django
{% if somevar is not True %}
  This appears if somevar is not True, or if somevar is not found in the
  context.
{% endif %}

{% if somevar is not None %}
  This appears if and only if somevar is not None.
{% endif %}
```

#### 过滤器

你也可以在 [`if`](#std-templatetag-if) 表达式中使用过滤器。例如：

```html+django
{% if messages|length >= 100 %}
   You have lots of messages today!
{% endif %}
```

#### 复杂表达式

以上所有内容都可以组合成复杂表达式。对于这类表达式，了解求值时运算符如何分组可能很重要——也就是优先级规则。运算符的优先级从低到高依次为：

- `or`
- `and`
- `not`
- `in`
- `==`、`!=`、`<`、`>`、`<=`、`>=`

（这完全遵循 Python）。因此，例如下面这个复杂的 [`if`](#std-templatetag-if) 标签：

```html+django
{% if a == b or c == d and e %}
```

……会被解释为：

```python
(a == b) or ((c == d) and e)
```

如果你需要不同的优先级，就需要使用嵌套的 [`if`](#std-templatetag-if) 标签。考虑到那些不了解优先级规则的人，有时候这样做反而更清晰。

比较运算符不能像在 Python 或数学记号中那样“链式”使用。例如，不要使用：

```html+django
{% if a > b > c %}  (WRONG)
```

而应使用：

```html+django
{% if a > b and b > c %}
```

### `ifchanged`

检查某个值是否与循环的上一次迭代相比发生了变化。

`{% ifchanged %}` 块标签用于循环中。它有两种可能的用法。

1. 把自身渲染的内容与它先前状态比较，只在内容发生变化时显示。例如，下面的代码显示一个日期列表，只在月份变化时显示月份：

   ```html+django
   <h1>Archive for {{ year }}</h1>

   {% for date in days %}
       {% ifchanged %}<h3>{{ date|date:"F" }}</h3>{% endifchanged %}
       <a href="{{ date|date:"M/d"|lower }}/">{{ date|date:"j" }}</a>
   {% endfor %}
   ```
2. 如果给它一个或多个变量，则检查是否有任何变量发生了变化。例如，下面的代码在日期每次变化时显示日期，而在小时或日期任一发生变化时显示小时：

   ```html+django
   {% for date in days %}
       {% ifchanged date.date %} {{ date.date }} {% endifchanged %}
       {% ifchanged date.hour date.date %}
           {{ date.hour }}
       {% endifchanged %}
   {% endfor %}
   ```

`ifchanged` 标签还可以接受一个可选的 `{% else %}` 子句，在值未变化时显示：

```html+django
{% for match in matches %}
    <div style="background-color:
        {% ifchanged match.ballot_id %}
            {% cycle "red" "blue" %}
        {% else %}
            gray
        {% endifchanged %}
    ">{{ match }}</div>
{% endfor %}
```

### `include`

加载一个模板并用当前上下文渲染它。这是在模板中“包含”其他模板的一种方式。

模板名称可以是一个变量，也可以是一个硬编码（带引号）的字符串，单引号或双引号均可。

这个例子包含模板 `"foo/bar.html"` 的内容：

```html+django
{% include "foo/bar.html" %}
```

通常模板名称是相对于模板加载器的根目录的。字符串参数也可以是以 `./` 或 `../` 开头的相对路径，如 [`extends`](#std-templatetag-extends) 标签中所述。

这个例子包含名称为变量 `template_name` 中所含值的模板的内容：

```html+django
{% include template_name %}
```

该变量也可以是任何带有接受上下文的 `render()` 方法的对象。这让你可以在上下文中引用已编译的 `Template`。

此外，该变量可以是一个模板名称的可迭代对象，这种情况下会使用第一个能加载的模板，与 [`select_template()`](../../../topics/templates/index.md#django.template.loader.select_template) 一致。

被包含的模板在包含它的模板的上下文中渲染。这个例子产生输出 `"Hello, John!"`：

- 上下文：变量 `person` 设为 `"John"`，变量 `greeting` 设为 `"Hello"`。
- 模板：

  ```html+django
  {% include "name_snippet.html" %}
  ```
- `name_snippet.html` 模板：

  ```html+django
  {{ greeting }}, {{ person|default:"friend" }}!
  ```

你可以使用关键字参数向模板传递额外的上下文：

```html+django
{% include "name_snippet.html" with person="Jane" greeting="Hello" %}
```

如果你只想用提供的变量（甚至完全不用变量）渲染上下文，请使用 `only` 选项。被包含的模板将没有其他可用变量：

```html+django
{% include "name_snippet.html" with greeting="Hi" only %}
```

> **注意**
>
> [`include`](#std-templatetag-include) 标签应被视为“渲染此子模板并包含其 HTML”的实现，而不是“解析此子模板并把其内容当作父模板的一部分包含进来”。这意味着被包含的模板之间没有共享状态——每次包含都是一个完全独立的渲染过程。
>
> 块在被包含*之前*就被求值。这意味着一个包含来自另一个模板的块的模板，所包含的是*已经被求值和渲染过*的块——而不是可以被（例如）扩展模板覆盖的块。

### `load`

加载一个自定义模板标签集。

例如，下面的模板会加载位于包 `package` 中的 `somelibrary` 和 `otherlibrary` 里注册的所有标签与过滤器：

```html+django
{% load somelibrary package.otherlibrary %}
```

你也可以使用 `from` 参数从某个库中有选择地加载单个过滤器或标签。在这个例子中，名为 `foo` 和 `bar` 的模板标签／过滤器将从 `somelibrary` 加载：

```html+django
{% load foo bar from somelibrary %}
```

更多信息请参阅[自定义标签与过滤器库](../../../howto/custom-template-tags/index.md)。

### `lorem`

显示随机的“lorem ipsum”拉丁文文本。这在模板中提供示例数据时很有用。

用法：

```html+django
{% lorem [count] [method] [random] %}
```

`{% lorem %}` 标签可以带零个、一个、两个或三个参数。参数为：

| 参数 | 描述 |
|---|---|
| `count` | 一个数字（或变量），包含要生成的段落或词的数量（默认为 1）。 |
| `method` | `w` 表示词，`p` 表示 HTML 段落，`b` 表示纯文本段落块（默认为 `b`）。 |
| `random` | 单词 `random`，如果给出，生成文本时不使用通用段落（“Lorem ipsum dolor sit amet…”）。 |

示例：

- `{% lorem %}` 会输出通用的“lorem ipsum”段落。
- `{% lorem 3 p %}` 会输出通用的“lorem ipsum”段落，外加两个随机段落，每个都用 HTML `<p>` 标签包裹。
- `{% lorem 2 w random %}` 会输出两个随机拉丁词。

### `now`

使用按照给定字符串的格式显示当前日期和／或时间。这样的字符串可以包含 [`date`](#std-templatefilter-date) 过滤器一节中描述的格式说明符字符。

示例：

```html+django
It is {% now "jS F Y H:i" %}
```

请注意，如果你想使用“原始”值，可以用反斜杠转义格式字符串。在这个例子中，“o” 和 “f” 都被反斜杠转义，因为否则它们都是格式字符串，分别显示年和时间：

```html+django
It is the {% now "jS \o\f F" %}
```

这会显示为“It is the 4th of September”。

> **注意**
>
> 传入的格式也可以是预定义格式之一：[`DATE_FORMAT`](../../settings/index.md#std-setting-DATE_FORMAT)、[`DATETIME_FORMAT`](../../settings/index.md#std-setting-DATETIME_FORMAT)、[`SHORT_DATE_FORMAT`](../../settings/index.md#std-setting-SHORT_DATE_FORMAT) 或 [`SHORT_DATETIME_FORMAT`](../../settings/index.md#std-setting-SHORT_DATETIME_FORMAT)。预定义格式可能随当前区域设置以及是否启用[格式本地化](../../../topics/i18n/formatting/index.md)而变化，例如：
>
> ```html+django
> It is {% now "SHORT_DATETIME_FORMAT" %}
> ```

你也可以使用语法 `{% now "Y" as current_year %}` 把输出（作为字符串）存到一个变量中。例如，如果你想把 `{% now %}` 用在 [`blocktranslate`](../../../topics/i18n/translation/index.md#std-templatetag-blocktranslate) 这样的模板标签中，这很有用：

```html+django
{% now "Y" as current_year %}
{% blocktranslate %}Copyright {{ current_year }}{% endblocktranslate %}
```

### `partial`

Django 6.0 中的新增功能。

渲染一个用 [`partialdef`](#std-templatetag-partialdef) 定义的模板片段，在此位置插入匹配的片段。

用法：

```html+django
{% partial partial_name %}
```

`partial_name` 参数是要渲染的模板片段的名称。

在下面的例子中，定义了一个名为 `button` 的片段，然后渲染了三次：

```html+django
{% partialdef button %}
    <button>Submit</button>
{% endpartialdef %}

{% partial button %}
{% partial button %}
{% partial button %}
```

### `partialdef`

Django 6.0 中的新增功能。

定义一个可复用的模板片段，它可以在同一个模板中多次渲染，或通过[模板加载或包含](../language/index.md#template-partials-direct-access)直接访问。

用法：

```html+django
{% partialdef partial_name %}
    {# Reusable content. #}
{% endpartialdef %}
```

`partial_name` 参数是必需的，且必须是有效的模板标识符。

在下面的例子中，定义了一个名为 `card` 的新片段：

```html+django
{% partialdef card %}
    <div class="card">
        <h3>{{ title }}</h3>
        <p>{{ content }}</p>
    </div>
{% endpartialdef %}
```

这个片段随后可以使用 [`partial`](#std-templatetag-partial) 标签渲染：

```html+django
{% partial card %}
{% partial card %}
```

要[就地立即渲染片段](../language/index.md#template-partials-inline)，请使用 `inline` 选项。该片段仍会被保存，可在之后复用。

### `querystring`

根据提供的参数输出一个 URL 编码格式化的查询字符串。

此标签接受位置参数，它们必须是映射（例如 [`QueryDict`](../../request-response/index.md#django.http.QueryDict) 或 [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)）。如果没有提供位置参数，则使用 [`request.GET`](../../request-response/index.md#django.http.HttpRequest.GET) 作为构造查询字符串的默认值。

位置参数按顺序处理，而关键字参数被视为键值对，最后应用。后面的参数优先于前面的参数，从而确保最新的键值对反映在最终结果中。

结果始终包含一个前导的 `"?"`，因为此标签主要用于链接，而空结果可能会使页面无法按预期重新加载。

> **使用 `request.GET` 作为默认值**
>
> 要把 `request.GET` 用作默认的 `QueryDict` 实例，应启用 `django.template.context_processors.request` 上下文处理器。如果未启用，你必须要么显式把 `request` 对象传入模板上下文，要么给此标签提供一个 `QueryDict` 实例。

Django 6.0 中的变更：

对于空结果，会在查询字符串前加上 `?`。

#### 基本用法

```html+django
{% querystring %}
```

原样输出当前的查询字符串。因此，如果请求中的查询字符串是 `?color=green`，输出将是 `?color=green`。如果当前查询字符串为空，输出将是 `?`。

```html+django
{% querystring size="M" %}
```

输出当前的查询字符串并加上 `size` 参数。接着上一个例子，输出将是 `?color=green&size=M`。

#### 设置项

```html+django
{% querystring color="red" size="S" %}
```

在查询字符串中添加或修改参数。每个关键字参数都会被加入查询字符串，替换该键原有的任何值。例如，如果当前查询字符串是 `?color=green`，输出将是 `?color=red&size=S`。

#### 移除项

```html+django
{% querystring color=None %}
```

把值传为 `None` 会从查询字符串中移除该参数。例如，如果当前查询字符串是 `?color=green&size=M`，输出将是 `?size=M`。

#### 处理列表

```html+django
{% querystring color=my_list %}
```

如果 `my_list` 是 `["red", "blue"]`，输出将是 `?color=red&color=blue`，从而在查询字符串中保留列表结构。

#### 自定义基础 QueryDict

你可以传入自定义的 `QueryDict` 或 `dict` 实例作为位置参数，以替换 `request.GET`。当提供多个参数时，后面参数中的键值对优先于前面的。

例如，如果 `my_query_dict` 是 `<QueryDict: {'color': ['blue'], 'size': ['S']}>`，而 `my_dict` 是 `{'color': 'orange', 'fabric': 'silk', 'type': 'dress'}`，则输出 `?color=orange&size=S&fabric=silk`。

```html+django
{% querystring my_query_dict my_dict size="S" type=None %}
```

如果所有键都通过设为 `None` 被移除，则输出 `?`：

```html+django
{% querystring my_query_dict my_dict color=None size=None fabric=None type=None %}
```

类似地，如果所有位置参数都为空，且关键字参数没有贡献任何新参数，输出同样是 `?`。

Django 6.0 中的变更：

添加了对多个位置映射参数的支持。

#### 动态用法

使用此标签的一个常见例子是：在显示某一页结果时保留当前查询字符串，同时添加指向下一页和上一页结果的链接。例如，如果分页器当前在第 3 页，当前查询字符串是 `?color=blue&size=M&page=3`，下面的代码会输出 `?color=blue&size=M&page=4`：

```html+django
{% querystring page=page.next_page_number %}
```

你也可以把值存到一个变量中。例如，如果你需要指向同一页面的多个链接，可以这样定义：

```html+django
{% querystring page=page.next_page_number as next_page %}
```

### `regroup`

按共同属性重新分组一组同类对象。

这个复杂的标签最好通过例子来说明：假设 `cities` 是由字典表示的城市的列表，这些字典包含 `"name"`、`"population"` 和 `"country"` 键：

```python
cities = [
    {"name": "Mumbai", "population": "19,000,000", "country": "India"},
    {"name": "Calcutta", "population": "15,000,000", "country": "India"},
    {"name": "New York", "population": "20,000,000", "country": "USA"},
    {"name": "Chicago", "population": "7,000,000", "country": "USA"},
    {"name": "Tokyo", "population": "33,000,000", "country": "Japan"},
]
```

……而你想显示一个按国家排序的层级列表，像这样：

- India

  - Mumbai: 19,000,000
  - Calcutta: 15,000,000
- USA

  - New York: 20,000,000
  - Chicago: 7,000,000
- Japan

  - Tokyo: 33,000,000

你可以使用 `{% regroup %}` 标签按国家分组城市列表。下面的模板代码片段可以做到这一点：

```html+django
{% regroup cities by country as country_list %}

<ul>
{% for country in country_list %}
    <li>{{ country.grouper }}
    <ul>
        {% for city in country.list %}
          <li>{{ city.name }}: {{ city.population }}</li>
        {% endfor %}
    </ul>
    </li>
{% endfor %}
</ul>
```

让我们过一遍这个例子。`{% regroup %}` 接受三个参数：你想重新分组的列表、用于分组的属性，以及结果列表的名称。这里，我们按 `country` 属性重新分组 `cities` 列表，并把结果称为 `country_list`。

`{% regroup %}` 产生一个（本例中为 `country_list`）由**分组对象**组成的列表。分组对象是 [`namedtuple()`](https://docs.python.org/3/library/collections.html#collections.namedtuple) 的实例，带两个字段：

- `grouper` – 被分组的依据项（例如字符串“India”或“Japan”）。
- `list` – 该组中所有项的列表（例如所有 country=’India’ 的城市的列表）。

由于 `{% regroup %}` 产生的是 [`namedtuple()`](https://docs.python.org/3/library/collections.html#collections.namedtuple) 对象，你也可以把前面的例子写成：

```html+django
{% regroup cities by country as country_list %}

<ul>
{% for country, local_cities in country_list %}
    <li>{{ country }}
    <ul>
        {% for city in local_cities %}
          <li>{{ city.name }}: {{ city.population }}</li>
        {% endfor %}
    </ul>
    </li>
{% endfor %}
</ul>
```

请注意，`{% regroup %}` 不会对它的输入排序！我们的例子依赖于 `cities` 列表本来就是按 `country` 排序的。如果 `cities` 列表*没有*按其成员按 `country` 排序，重新分组就会天真地为同一个国家显示多个组。例如，假设 `cities` 列表被设为下面这样（注意国家并没有分在一起）：

```python
cities = [
    {"name": "Mumbai", "population": "19,000,000", "country": "India"},
    {"name": "New York", "population": "20,000,000", "country": "USA"},
    {"name": "Calcutta", "population": "15,000,000", "country": "India"},
    {"name": "Chicago", "population": "7,000,000", "country": "USA"},
    {"name": "Tokyo", "population": "33,000,000", "country": "Japan"},
]
```

以这样的 `cities` 输入，上面示例中的 `{% regroup %}` 模板代码将产生以下输出：

- India

  - Mumbai: 19,000,000
- USA

  - New York: 20,000,000
- India

  - Calcutta: 15,000,000
- USA

  - Chicago: 7,000,000
- Japan

  - Tokyo: 33,000,000

应对这个坑最简单的方法是在视图代码中确保数据按你希望显示的顺序排序。

另一种方法是，如果你的数据是字典列表，可以在模板中使用 [`dictsort`](#std-templatefilter-dictsort) 过滤器对数据排序：

```html+django
{% regroup cities|dictsort:"country" by country as country_list %}
```

#### 按其他属性分组

任何有效的模板查找都是 regroup 标签合法的分组属性，包括方法、属性、字典键和列表项。例如，如果“country”字段是指向某个带有“description”属性的类的外键，你可以使用：

```html+django
{% regroup cities by country.description as country_list %}
```

或者，如果 `country` 是一个带 `choices` 的字段，它会有一个可作属性使用的 [`get_FOO_display()`](../../models/instances/index.md#django.db.models.Model.get_FOO_display) 方法，让你能按显示字符串而不是 `choices` 键分组：

```html+django
{% regroup cities by get_country_display as country_list %}
```

现在 `{{ country.grouper }}` 会显示 `choices` 集合中的值字段，而不是键。

### `resetcycle`

重置先前的[循环](#cycle)，使其在下次遇到时从第一项重新开始。不带参数时，`{% resetcycle %}` 会重置模板中最后定义的 `{% cycle %}`。

用法示例：

```html+django
{% for coach in coach_list %}
    <h1>{{ coach.name }}</h1>
    {% for athlete in coach.athlete_set.all %}
        <p class="{% cycle 'odd' 'even' %}">{{ athlete.name }}</p>
    {% endfor %}
    {% resetcycle %}
{% endfor %}
```

这个例子会返回以下 HTML：

```html
<h1>Gareth</h1>
<p class="odd">Harry</p>
<p class="even">John</p>
<p class="odd">Nick</p>

<h1>John</h1>
<p class="odd">Andrea</p>
<p class="even">Melissa</p>
```

注意第一个块以 `class="odd"` 结束，而新的块以 `class="odd"` 开始。如果没有 `{% resetcycle %}` 标签，第二个块会以 `class="even"` 开始。

你也可以重置具名的 cycle 标签：

```html+django
{% for item in list %}
    <p class="{% cycle 'odd' 'even' as stripe %} {% cycle 'major' 'minor' 'minor' 'minor' 'minor' as tick %}">
        {{ item.data }}
    </p>
    {% ifchanged item.category %}
        <h1>{{ item.category }}</h1>
        {% if not forloop.first %}{% resetcycle tick %}{% endif %}
    {% endifchanged %}
{% endfor %}
```

在这个例子中，我们既有交替的奇数／偶数行，又每五行有一个“major”行。当类别变化时，只有那个五行的循环被重置。

### `spaceless`

移除 HTML 标签之间的空白。这包括制表符和换行符。

用法示例：

```html+django
{% spaceless %}
    <p>
        <a href="foo/">Foo</a>
    </p>
{% endspaceless %}
```

这个例子会返回以下 HTML：

```html+django
<p><a href="foo/">Foo</a></p>
```

只移除*标签*之间的空格——不移除标签与文本之间的空格。在这个例子中，`Hello` 周围的空格不会被去掉：

```html+django
{% spaceless %}
    <strong>
        Hello
    </strong>
{% endspaceless %}
```

### `templatetag`

输出用于组成模板标签的语法字符之一。

模板系统没有“转义”单个字符的概念。不过，你可以使用 `{% templatetag %}` 标签显示模板标签字符组合之一。

参数说明要输出哪个模板片段：

| 参数 | 输出 |
|---|---|
| `openblock` | `{%` |
| `closeblock` | `%}` |
| `openvariable` | `{{` |
| `closevariable` | `}}` |
| `openbrace` | `{` |
| `closebrace` | `}` |
| `opencomment` | `{#` |
| `closecomment` | `#}` |

用法示例：

```html+django
The {% templatetag openblock %} characters open a block.
```

包含这些字符的另一种方式请参阅 [`verbatim`](#std-templatetag-verbatim) 标签。

### `url`

返回与给定视图及可选参数匹配的绝对路径引用（不含域名的 URL）。结果路径中的任何特殊字符都会用 [`iri_to_uri()`](../../utils/index.md#django.utils.encoding.iri_to_uri) 编码。

这是一种在不违反 DRY 原则（不必在模板中硬编码 URL）的前提下输出链接的方式：

```html+django
{% url 'some-url-name' v1 v2 %}
```

第一个参数是 [URL 模式名称](../../../topics/http/urls/index.md#naming-url-patterns)。它可以是一个带引号的字面量，也可以是任何其他上下文变量。额外的参数是可选的，应是用空格分隔的值，它们将在 URL 中作为参数使用。上面的例子展示了传递位置参数。另一种方式是使用关键字语法：

```html+django
{% url 'some-url-name' arg1=v1 arg2=v2 %}
```

不要在同一次调用中混用位置语法和关键字语法。URLconf 所需的所有参数都应提供。

例如，假设你有一个视图 `app_views.client`，其 URLconf 接受一个客户端 ID（这里，`client()` 是视图文件 `app_views.py` 中的一个方法）。URLconf 行可能像这样：

```python
path("client/<int:id>/", app_views.client, name="app-views-client")
```

如果此应用的 URLconf 被包含进项目的 URLconf，路径像这样：

```python
path("clients/", include("project_name.app_name.urls"))
```

……那么，在模板中你可以像这样创建指向该视图的链接：

```html+django
{% url 'app-views-client' client.id %}
```

模板标签会输出字符串 `/clients/client/123/`。

请注意，如果你要反向解析的 URL 不存在，就会引发 [`NoReverseMatch`](../../exceptions/index.md#django.urls.NoReverseMatch) 异常，这会导致你的站点显示错误页面。

如果你想获取 URL 而不显示它，可以使用略有不同的调用：

```html+django
{% url 'some-url-name' arg arg2 as the_url %}

<a href="{{ the_url }}">I'm linking to {{ the_url }}</a>
```

`as var` 语法创建的变量，其作用域是 `{% url %}` 标签所在的 `{% block %}`。

如果视图缺失，这个 `{% url ... as var %}` 语法*不会*引发错误。在实践中，你会用它来链接到可选的视图：

```html+django
{% url 'some-url-name' as the_url %}
{% if the_url %}
  <a href="{{ the_url }}">Link to optional stuff</a>
{% endif %}
```

如果你想获取带命名空间的 URL，请指定完全限定名称：

```html+django
{% url 'myapp:view-name' %}
```

这会遵循常规的[命名空间 URL 解析策略](../../../topics/http/urls/index.md#topics-http-reversing-url-namespaces)，包括使用上下文提供的关于当前应用的任何提示。

> **警告**
>
> 别忘了给 URL 模式的 `name` 加上引号，否则该值会被解释为上下文变量！

### `verbatim`

阻止模板引擎渲染此块标签的内容。

一个常见用途是允许与 Django 语法冲突的 JavaScript 模板层。例如：

```html+django
{% verbatim %}
    {{if dying}}Still alive.{{/if}}
{% endverbatim %}
```

你也可以指定一个特定的结束标签，从而允许在未渲染的内容中使用 `{% endverbatim %}`：

```html+django
{% verbatim myblock %}
    Avoid template rendering via the {% verbatim %}{% endverbatim %} block.
{% endverbatim myblock %}
```

### `widthratio`

用于创建条形图之类的东西，此标签计算给定值与最大值之比，然后把该比例应用到一个常量上。

例如：

```html+django
<img src="bar.png" alt="Bar"
     height="10" width="{% widthratio this_value max_value max_width %}">
```

如果 `this_value` 是 175，`max_value` 是 200，`max_width` 是 100，上面例子中的图像宽 88 像素（因为 175/200 = .875；.875 * 100 = 87.5，向上取整为 88）。

在某些情况下，你可能想把 `widthratio` 的结果捕获到一个变量中。例如，在像下面这样的 [`blocktranslate`](../../../topics/i18n/translation/index.md#std-templatetag-blocktranslate) 中，这可能很有用：

```html+django
{% widthratio this_value max_value max_width as width %}
{% blocktranslate %}The width is: {{ width }}{% endblocktranslate %}
```

### `with`

把复杂变量缓存到一个更简单的名称下。当多次访问某个“昂贵”的方法（例如会访问数据库的方法）时，这很有用。

例如：

```html+django
{% with total=business.employees.count %}
    {{ total }} employee{{ total|pluralize }}
{% endwith %}
```

被填充的变量（上面例子中的 `total`）只在 `{% with %}` 与 `{% endwith %}` 标签之间可用。

你可以赋值多个上下文变量：

```html+django
{% with alpha=1 beta=2 %}
    ...
{% endwith %}
```

> **注意**
>
> 先前更冗长的格式仍然受支持：`{% with business.employees.count as total %}`

## 内置过滤器参考

### `add`

把参数加到值上。

例如：

```html+django
{{ value|add:"2" }}
```

如果 `value` 是 `4`，那么输出将是 `6`。

此过滤器会先尝试把两个值强制转换为整数。如果失败，它仍会尝试把两个值相加。这在某些数据类型（字符串、列表等）上可行，在另一些上则失败。如果失败，结果会是空字符串。

例如，如果我们有：

```html+django
{{ first|add:second }}
```

而 `first` 是 `[1, 2, 3]`、`second` 是 `[4, 5, 6]`，那么输出将是 `[1, 2, 3, 4, 5, 6]`。

> **警告**
>
> 能被强制转换为整数的字符串会被**相加**，而不是拼接，正如上面第一个例子那样。

### `addslashes`

在引号前添加斜杠。例如，对 CSV 中的字符串进行转义时很有用。

例如：

```html+django
{{ value|addslashes }}
```

如果 `value` 是 `"I'm using Django"`，输出将是 `"I\'m using Django"`。

### `capfirst`

把值的第一个字符大写。如果第一个字符不是字母，此过滤器没有效果。

例如：

```html+django
{{ value|capfirst }}
```

如果 `value` 是 `"django"`，输出将是 `"Django"`。

### `center`

在给定宽度的字段中把值居中。

例如：

```html+django
"{{ value|center:"15" }}"
```

如果 `value` 是 `"Django"`，输出将是 `"     Django    "`。

### `cut`

从给定字符串中移除所有出现的参数值。

例如：

```html+django
{{ value|cut:" " }}
```

如果 `value` 是 `"String with spaces"`，输出将是 `"Stringwithspaces"`。

### `date`

按照给定格式格式化日期。

所用格式与 PHP 的 [date()](https://www.php.net/manual/en/function.date.php) 函数类似，但有一些差异。

> **注意**
>
> 这些格式字符在 Django 中只用于模板。它们被设计为与 PHP 兼容，以便设计师更容易迁移。

可用的格式字符串：

| 格式字符 | 描述 | 示例输出 |
|---|---|---|
| **日** |  |  |
| `d` | 月中的第几天，2 位数字，带前导零。 | `'01'` 到 `'31'` |
| `j` | 月中的第几天，不带前导零。 | `'1'` 到 `'31'` |
| `D` | 星期几，文本形式，3 个字母。 | `'Fri'` |
| `l` | 星期几，文本形式，完整。 | `'Friday'` |
| `S` | 月中的第几天的英文序数后缀，2 个字符。 | `'st'`、`'nd'`、`'rd'` 或 `'th'` |
| `w` | 星期几，数字，不带前导零。 | `'0'`（星期日）到 `'6'`（星期六） |
| `z` | 一年中的第几天。 | `1` 到 `366` |
| **周** |  |  |
| `W` | ISO-8601 一年中的周数，周从星期一开始。 | `1`、`53` |
| **月** |  |  |
| `m` | 月份，2 位数字，带前导零。 | `'01'` 到 `'12'` |
| `n` | 月份，不带前导零。 | `'1'` 到 `'12'` |
| `M` | 月份，文本形式，3 个字母。 | `'Jan'` |
| `b` | 月份，文本形式，3 个字母，小写。 | `'jan'` |
| `E` | 月份，随区域设置变化的替代表示，通常用于长日期表示。 | `'listopada'`（对于波兰语区域，相对于 `'Listopad'`） |
| `F` | 月份，文本形式，完整。 | `'January'` |
| `N` | 美联社风格的月份缩写。专有扩展。 | `'Jan.'`、`'Feb.'`、`'March'`、`'May'` |
| `t` | 给定月份的天数。 | `28` 到 `31` |
| **年** |  |  |
| `y` | 年份，2 位数字，带前导零。 | `'00'` 到 `'99'` |
| `Y` | 年份，4 位数字，带前导零。 | `'0001'`、…、`'1999'`、…、`'9999'` |
| `L` | 布尔值，表示是否是闰年。 | `True` 或 `False` |
| `o` | ISO-8601 按周计年的年份，对应使用闰周的 ISO-8601 周数（W）。更常见的年份格式见 Y。 | `'1999'` |
| **时间** |  |  |
| `g` | 小时，12 小时制，不带前导零。 | `'1'` 到 `'12'` |
| `G` | 小时，24 小时制，不带前导零。 | `'0'` 到 `'23'` |
| `h` | 小时，12 小时制。 | `'01'` 到 `'12'` |
| `H` | 小时，24 小时制。 | `'00'` 到 `'23'` |
| `i` | 分钟。 | `'00'` 到 `'59'` |
| `s` | 秒，2 位数字，带前导零。 | `'00'` 到 `'59'` |
| `u` | 微秒。 | `000000` 到 `999999` |
| `a` | `'a.m.'` 或 `'p.m.'`（注意这与 PHP 的输出略有不同，因为它包含句点以符合美联社风格。） | `'a.m.'` |
| `A` | `'AM'` 或 `'PM'`。 | `'AM'` |
| `f` | 时间，以 12 小时制的小时和分钟表示，分钟为零时省略。专有扩展。 | `'1'`、`'1:30'` |
| `P` | 时间，以 12 小时制的小时、分钟以及 ‘a.m.’/’p.m.’ 表示，分钟为零时省略，并在适当的时候使用特殊字符串 ‘midnight’ 和 ‘noon’。专有扩展。 | `'1 a.m.'`、`'1:30 p.m.'`、`'midnight'`、`'noon'`、`'12:30 p.m.'` |
| **时区** |  |  |
| `e` | 时区名称。可能是任何格式，也可能返回空字符串，取决于该 datetime。 | `''`、`'GMT'`、`'-500'`、`'US/Eastern'` 等。 |
| `I` | 夏令时是否生效。 | `'1'` 或 `'0'` |
| `O` | 与格林尼治时间的差，以小时表示。 | `'+0200'` |
| `T` | 本机的时区。 | `'EST'`、`'MDT'` |
| `Z` | 时区偏移，以秒表示。UTC 以西时区的偏移总是负数，UTC 以东时区总是正数。 | `-43200` 到 `43200` |
| **日期／时间** |  |  |
| `c` | ISO 8601 格式。（注意：与 “Z”、“O” 或 “r” 等其他格式化器不同，如果值是朴素 datetime（见 [`datetime.tzinfo`](https://docs.python.org/3/library/datetime.html#datetime.tzinfo)），“c” 格式化器不会添加时区偏移。 | `2008-01-02T10:30:00.000123+02:00`，如果 datetime 是朴素的，则为 `2008-01-02T10:30:00.000123` |
| `r` | [**RFC 5322**](https://datatracker.ietf.org/doc/html/rfc5322.html#section-3.3) 格式的日期。 | `'Thu, 21 Dec 2000 16:01:07 +0200'` |
| `U` | 自 Unix 纪元（1970 年 1 月 1 日 00:00:00 UTC）以来的秒数。 |  |

例如：

```html+django
{{ value|date:"D d M Y" }}
```

如果 `value` 是一个 [`datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime) 对象（例如 `datetime.datetime.now()` 的结果），输出将是字符串 `'Wed 09 Jan 2008'`。

传入的格式可以是预定义格式之一 [`DATE_FORMAT`](../../settings/index.md#std-setting-DATE_FORMAT)、[`DATETIME_FORMAT`](../../settings/index.md#std-setting-DATETIME_FORMAT)、[`SHORT_DATE_FORMAT`](../../settings/index.md#std-setting-SHORT_DATE_FORMAT) 或 [`SHORT_DATETIME_FORMAT`](../../settings/index.md#std-setting-SHORT_DATETIME_FORMAT)，也可以使用上表所示格式说明符的自定义格式。注意预定义格式可能随当前区域设置而变化。

假设 [`LANGUAGE_CODE`](../../settings/index.md#std-setting-LANGUAGE_CODE) 是（例如）`"es"`，那么对于：

```html+django
{{ value|date:"SHORT_DATE_FORMAT" }}
```

输出将是字符串 `"09/01/2008"`（Django 自带的 `es` 区域的 `"SHORT_DATE_FORMAT"` 格式说明符是 `"d/m/Y"`）。

不带格式字符串使用时，会使用 `DATE_FORMAT` 格式说明符。假设配置与上一个例子相同：

```html+django
{{ value|date }}
```

输出 `9 de Enero de 2008`（`es` 区域的 `DATE_FORMAT` 格式说明符是 `r'j \d\e F \d\e Y'`）。“d” 和 “e” 都被反斜杠转义，因为否则它们都是格式字符串，分别显示日和时区名称。

你可以把 `date` 与 [`time`](#std-templatefilter-time) 过滤器结合使用，以呈现 `datetime` 值的完整表示。例如：

```html+django
{{ value|date:"D d M Y" }} {{ value|time:"H:i" }}
```

### `default`

如果值求值为 `False`，则使用给定的默认值。否则使用该值。

例如：

```html+django
{{ value|default:"nothing" }}
```

如果 `value` 是 `""`（空字符串），输出将是 `nothing`。

### `default_if_none`

如果（且仅当）值为 `None`，则使用给定的默认值。否则使用该值。

注意，如果给出的是空字符串，则*不会*使用默认值。如果你希望对空字符串也使用后备值，请使用 [`default`](#std-templatefilter-default) 过滤器。

例如：

```html+django
{{ value|default_if_none:"nothing" }}
```

如果 `value` 是 `None`，输出将是 `nothing`。

### `dictsort`

接受一个字典列表，返回按参数中给定的键排序后的该列表。

例如：

```html+django
{{ value|dictsort:"name" }}
```

如果 `value` 是：

```python
[
    {"name": "zed", "age": 19},
    {"name": "amy", "age": 22},
    {"name": "joe", "age": 31},
]
```

那么输出将是：

```python
[
    {"name": "amy", "age": 22},
    {"name": "joe", "age": 31},
    {"name": "zed", "age": 19},
]
```

你也可以做更复杂的事情，例如：

```html+django
{% for book in books|dictsort:"author.age" %}
    * {{ book.title }} ({{ book.author.name }})
{% endfor %}
```

如果 `books` 是：

```python
[
    {"title": "1984", "author": {"name": "George", "age": 45}},
    {"title": "Timequake", "author": {"name": "Kurt", "age": 75}},
    {"title": "Alice", "author": {"name": "Lewis", "age": 33}},
]
```

那么输出将是：

```html+django
* Alice (Lewis)
* 1984 (George)
* Timequake (Kurt)
```

`dictsort` 也可以按指定索引处的元素对列表的列表（或任何其他实现了 `__getitem__()` 的对象）排序。例如：

```html+django
{{ value|dictsort:0 }}
```

如果 `value` 是：

```python
[
    ("a", "42"),
    ("c", "string"),
    ("b", "foo"),
]
```

那么输出将是：

```python
[
    ("a", "42"),
    ("b", "foo"),
    ("c", "string"),
]
```

你必须把索引作为整数而不是字符串传入。以下写法会产生空输出：

```html+django
{{ values|dictsort:"0" }}
```

不支持按指定索引处的元素对字典排序。

### `dictsortreversed`

接受一个字典列表，返回按参数中给定的键逆序排序后的该列表。它的工作方式与上面的过滤器完全相同，但返回值是逆序的。

### `divisibleby`

如果值能被参数整除，则返回 `True`。

例如：

```html+django
{{ value|divisibleby:"3" }}
```

如果 `value` 是 `21`，输出将是 `True`。

### `escape`

转义字符串中的 HTML。具体来说，它进行以下替换：

- `<` 转换为 `&lt;`
- `>` 转换为 `&gt;`
- `'`（单引号）转换为 `&#x27;`
- `"`（双引号）转换为 `&quot;`
- `&` 转换为 `&amp;`

对一个原本会被自动转义结果的变量应用 `escape`，只会进行一轮转义。因此在自动转义环境中使用此函数也是安全的。如果你想进行多轮转义，请使用 [`force_escape`](#std-templatefilter-force_escape) 过滤器。

例如，当 [`autoescape`](#std-templatetag-autoescape) 关闭时，你可以对字段应用 `escape`：

```html+django
{% autoescape off %}
    {{ title|escape }}
{% endautoescape %}
```

> **把 `escape` 与其他过滤器链式使用**
>
> 正如 [`autoescape`](#std-templatetag-autoescape) 一节所述，当包含 `escape` 的多个过滤器链式使用时，如果前面的过滤器由于 [`autoescape`](#std-templatetag-autoescape) 为 `off` 而未进行转义，把潜在不安全的字符串标记为安全，就可能导致意外结果。
>
> 在这种情况下，链式的 `escape` 不会重新转义已被标记为安全的字符串。
>
> 在使用作用于序列的过滤器（例如 [`join`](#std-templatefilter-join)）时，这一点尤为重要。如果你需要转义序列中的每个元素，请使用专门的 [`escapeseq`](#std-templatefilter-escapeseq) 过滤器。

### `escapejs`

转义字符，以便作为完整的 JavaScript 字符串字面量使用，放在单引号或双引号内，如下所示。此过滤器不会使字符串安全到可用于*“JavaScript 模板字面量”*（JavaScript 反引号语法）。上面未列出的任何其他用途都不受支持。通常建议通过 HTML `data-` 属性或 [`json_script`](#std-templatefilter-json_script) 过滤器传递数据，而不是放在内嵌的 JavaScript 中。

例如：

```html+django
<script>
let myValue = '{{ value|escapejs }}'
```

### `escapeseq`

对序列中的每个元素应用 [`escape`](#std-templatefilter-escape) 过滤器。与作用于序列的其他过滤器（例如 [`join`](#std-templatefilter-join)）配合使用时很有用。例如：

```html+django
{% autoescape off %}
    {{ my_list|escapeseq|join:", " }}
{% endautoescape %}
```

### `filesizeformat`

把值格式化为“人类可读”的文件大小（即 `'13 KB'`、`'4.1 MB'`、`'102 bytes'` 等）。

例如：

```html+django
{{ value|filesizeformat }}
```

如果 `value` 是 123456789，输出将是 `117.7 MB`。

> **文件大小与 SI 单位**
>
> 严格来说，`filesizeformat` 并不符合国际单位制——后者建议在以 1024 的幂计算字节大小时使用 KiB、MiB、GiB 等（此处正是这种情况）。相反，Django 使用与更常用名称相对应的传统单位名称（KB、MB、GB 等）。

### `first`

返回列表中的第一项。

例如：

```html+django
{{ value|first }}
```

如果 `value` 是列表 `['a', 'b', 'c']`，输出将是 `'a'`。

### `floatformat`

不带参数使用时，把浮点数四舍五入到一位小数——但仅在有小数部分需要显示时。例如：

| `value` | 模板 | 输出 |
|---|---|---|
| `34.23234` | `{{ value\|floatformat }}` | `34.2` |
| `34.00000` | `{{ value\|floatformat }}` | `34` |
| `34.26000` | `{{ value\|floatformat }}` | `34.3` |

如果使用一个整数数值参数，`floatformat` 会把数字四舍五入到那么多位小数。例如：

| `value` | 模板 | 输出 |
|---|---|---|
| `34.23234` | `{{ value\|floatformat:3 }}` | `34.232` |
| `34.00000` | `{{ value\|floatformat:3 }}` | `34.000` |
| `34.26000` | `{{ value\|floatformat:3 }}` | `34.260` |

特别有用的是传 0（零）作为参数，这会把浮点数四舍五入到最接近的整数。

| `value` | 模板 | 输出 |
|---|---|---|
| `34.23234` | `{{ value\|floatformat:"0" }}` | `34` |
| `34.00000` | `{{ value\|floatformat:"0" }}` | `34` |
| `39.56000` | `{{ value\|floatformat:"0" }}` | `40` |

如果传给 `floatformat` 的参数是负数，它会把数字四舍五入到那么多位小数——但仅在有小数部分需要显示时。例如：

| `value` | 模板 | 输出 |
|---|---|---|
| `34.23234` | `{{ value\|floatformat:"-3" }}` | `34.232` |
| `34.00000` | `{{ value\|floatformat:"-3" }}` | `34` |
| `34.26000` | `{{ value\|floatformat:"-3" }}` | `34.260` |

如果传给 `floatformat` 的参数带有 `g` 后缀，它会按当前区域的 [`THOUSAND_SEPARATOR`](../../settings/index.md#std-setting-THOUSAND_SEPARATOR) 强制分组。例如，当活动区域是 `en`（英语）时：

| `value` | 模板 | 输出 |
|---|---|---|
| `34232.34` | `{{ value\|floatformat:"2g" }}` | `34,232.34` |
| `34232.06` | `{{ value\|floatformat:"g" }}` | `34,232.1` |
| `34232.00` | `{{ value\|floatformat:"-3g" }}` | `34,232` |

输出始终是本地化的（与 [`{% localize off %}`](../../../topics/i18n/formatting/index.md#std-templatetag-localize) 标签无关），除非传给 `floatformat` 的参数带有 `u` 后缀，那会强制禁用本地化。例如，当活动区域是 `pl`（波兰语）时：

| `value` | 模板 | 输出 |
|---|---|---|
| `34.23234` | `{{ value\|floatformat:"3" }}` | `34,232` |
| `34.23234` | `{{ value\|floatformat:"3u" }}` | `34.232` |

不带参数使用 `floatformat` 等同于用参数 `-1` 使用 `floatformat`。

### `force_escape`

对字符串应用 HTML 转义（详情见 [`escape`](#std-templatefilter-escape) 过滤器）。此过滤器*立即*应用，并返回一个新的、已转义的字符串。在你需要多轮转义，或想对转义结果应用其他过滤器的少见情况下，这很有用。通常情况下，你会想用 [`escape`](#std-templatefilter-escape) 过滤器。

例如，如果你想捕获由 [`linebreaks`](#std-templatefilter-linebreaks) 过滤器创建的 `<p>` HTML 元素：

```html+django
{% autoescape off %}
    {{ body|linebreaks|force_escape }}
{% endautoescape %}
```

### `get_digit`

给定一个整数，返回所请求的数字，其中 1 是最右边的数字，2 是右起第二个数字，依此类推。对于无效输入则返回原值（如果输入或参数不是整数，或者参数小于 1）。否则，输出始终是整数。

例如：

```html+django
{{ value|get_digit:"2" }}
```

如果 `value` 是 `123456789`，输出将是 `8`。

### `iriencode`

把 IRI（国际化资源标识符）转换为适合放入 URL 的字符串。如果你试图在 URL 中使用包含非 ASCII 字符的字符串，这是必要的。

对已经过 [`urlencode`](#std-templatefilter-urlencode) 过滤器的字符串使用此过滤器是安全的。

例如：

```html+django
{{ value|iriencode }}
```

如果 `value` 是 `"?test=I ♥ Django"`，输出将是 `"?test=I%20%E2%99%A5%20Django"`。

### `join`

用一个字符串连接列表，就像 Python 的 `str.join(list)`。

例如：

```html+django
{{ value|join:" // " }}
```

如果 `value` 是列表 `['a', 'b', 'c']`，输出将是字符串 `"a // b // c"`。

### `json_script`

安全地把一个 Python 对象作为 JSON 输出，包裹在 `<script>` 标签中，可供 JavaScript 直接使用。

**参数：** `<script>` 标签可选的 HTML “id”。

例如：

```html+django
{{ value|json_script:"hello-data" }}
```

如果 `value` 是字典 `{'hello': 'world'}`，输出将是：

```html
<script id="hello-data" type="application/json">{"hello": "world"}</script>
```

得到的数据可以像这样在 JavaScript 中访问：

```javascript
const value = JSON.parse(document.getElementById('hello-data').textContent);
```

通过转义 “<”、“>” 和 “&” 字符，可缓解 XSS 攻击。例如，如果 `value` 是 `{'hello': 'world</script>&amp;'}`，输出是：

```html
<script id="hello-data" type="application/json">{"hello": "world\\u003C/script\\u003E\\u0026amp;"}</script>
```

这与禁止页面内脚本执行的严格内容安全策略兼容。它也保持了被动数据与可执行代码之间的清晰分离。

### `last`

返回列表中的最后一项。

例如：

```html+django
{{ value|last }}
```

如果 `value` 是列表 `['a', 'b', 'c', 'd']`，输出将是字符串 `"d"`。

### `length`

返回值的长度。它既适用于字符串，也适用于列表。

例如：

```html+django
{{ value|length }}
```

如果 `value` 是 `['a', 'b', 'c', 'd']` 或 `"abcd"`，输出将是 `4`。

对于未定义的变量，该过滤器返回 `0`。

### `linebreaks`

用适当的 HTML 替换纯文本中的换行；单个换行变成 HTML 换行（`<br>`），换行后跟一个空行则变成段落分隔（`</p>`）。

例如：

```html+django
{{ value|linebreaks }}
```

如果 `value` 是 `Joel\nis a slug`，输出将是 `<p>Joel<br>is a slug</p>`。

### `linebreaksbr`

把一段纯文本中的所有换行都转换为 HTML 换行（`<br>`）。

例如：

```html+django
{{ value|linebreaksbr }}
```

如果 `value` 是 `Joel\nis a slug`，输出将是 `Joel<br>is a slug`。

### `linenumbers`

显示带行号的文本。

例如：

```html+django
{{ value|linenumbers }}
```

如果 `value` 是：

```html+django
one
two
three
```

输出将是：

```html+django
1. one
2. two
3. three
```

### `ljust`

在给定宽度的字段中把值左对齐。

**参数：** 字段大小

例如：

```html+django
"{{ value|ljust:"10" }}"
```

如果 `value` 是 `Django`，输出将是 `"Django    "`。

### `lower`

把字符串转换为全小写。

例如：

```html+django
{{ value|lower }}
```

如果 `value` 是 `Totally LOVING this Album!`，输出将是 `totally loving this album!`。

### `make_list`

把值转换为列表返回。对于字符串，它是字符的列表。对于整数，在创建列表之前会把参数转换为字符串。

例如：

```html+django
{{ value|make_list }}
```

如果 `value` 是字符串 `"Joel"`，输出将是列表 `['J', 'o', 'e', 'l']`。如果 `value` 是 `123`，输出将是列表 `['1', '2', '3']`。

### `phone2numeric`

把电话号码（可能包含字母）转换为其数字等价形式。

输入不必是有效的电话号码。它会乐于转换任何字符串。

例如：

```html+django
{{ value|phone2numeric }}
```

如果 `value` 是 `800-COLLECT`，输出将是 `800-2655328`。

### `pluralize`

如果值不是 `1`、`'1'` 或长度为 1 的对象，则返回一个复数后缀。默认情况下，该后缀是 `'s'`。

示例：

```html+django
You have {{ num_messages }} message{{ num_messages|pluralize }}.
```

如果 `num_messages` 是 `1`，输出将是 `You have 1 message.`。如果 `num_messages` 是 `2`，输出将是 `You have 2 messages.`

对于需要 `'s'` 之外后缀的词，你可以给过滤器提供一个替代后缀作为参数。

示例：

```html+django
You have {{ num_walruses }} walrus{{ num_walruses|pluralize:"es" }}.
```

对于不是通过简单后缀变为复数的词，你可以同时指定单数和复数后缀，用逗号分隔。

示例：

```html+django
You have {{ num_cherries }} cherr{{ num_cherries|pluralize:"y,ies" }}.
```

> **注意**
>
> 要翻译字符串并处理复数形式，请使用 [`blocktranslate`](../../../topics/i18n/translation/index.md#std-templatetag-blocktranslate)。

### `pprint`

对 [`pprint.pprint()`](https://docs.python.org/3/library/pprint.html#pprint.pprint) 的包装——实际上是为了调试。

### `random`

从给定列表中返回一个随机项。

例如：

```html+django
{{ value|random }}
```

如果 `value` 是列表 `['a', 'b', 'c', 'd']`，输出可能是 `"b"`。

### `rjust`

在给定宽度的字段中把值右对齐。

**参数：** 字段大小

例如：

```html+django
"{{ value|rjust:"10" }}"
```

如果 `value` 是 `Django`，输出将是 `"    Django"`。

### `safe`

把字符串标记为在输出前不需要进一步 HTML 转义。当自动转义关闭时，此过滤器没有效果。

> **注意**
>
> 如果你在链式使用过滤器，`safe` 之后应用的过滤器可能使内容再次变得不安全。例如，下面的代码会把变量原样输出，不进行转义：
>
> ```html+django
> {{ var|safe|escape }}
> ```

### `safeseq`

对序列中的每个元素应用 [`safe`](#std-templatefilter-safe) 过滤器。与作用于序列的其他过滤器（例如 [`join`](#std-templatefilter-join)）配合使用时很有用。例如：

```html+django
{{ some_list|safeseq|join:", " }}
```

在这种情况下你不能直接使用 [`safe`](#std-templatefilter-safe) 过滤器，因为它会先把变量转换为字符串，而不是处理序列中的各个元素。

### `slice`

返回列表的一个切片。

使用与 Python 列表切片相同的语法。介绍请参阅 [Python 文档](https://docs.python.org/3/tutorial/introduction.html#lists)。

示例：

```html+django
{{ some_list|slice:":2" }}
```

如果 `some_list` 是 `['a', 'b', 'c']`，输出将是 `['a', 'b']`。

### `slugify`

转换为 ASCII。把空格转换为连字符。移除不是字母数字、下划线或连字符的字符。转换为小写。同时去掉首尾空白。

例如：

```html+django
{{ value|slugify }}
```

如果 `value` 是 `"Joel is a slug"`，输出将是 `"joel-is-a-slug"`。

### `stringformat`

按照参数（一个字符串格式化说明符）格式化变量。该说明符使用 [printf 风格的字符串格式化](https://docs.python.org/3/builtins/stdtypes.html#old-string-formatting)语法，区别在于省略了开头的 “%”。

例如：

```html+django
{{ value|stringformat:"E" }}
```

如果 `value` 是 `10`，输出将是 `1.000000E+01`。

### `striptags`

尽一切努力剥离所有 [X]HTML 标签。

例如：

```html+django
{{ value|striptags }}
```

如果 `value` 是 `"<b>Joel</b> <button>is</button> a <span>slug</span>"`，输出将是 `"Joel is a slug"`。

> **没有安全保证**
>
> 注意 `striptags` 并不保证其输出对 HTML 安全，尤其是在输入为无效 HTML 时。因此**绝不**对 `striptags` 的输出应用 `safe` 过滤器。如果你需要更健壮的方案，可以考虑使用第三方 HTML 清理工具。

### `time`

按照给定格式格式化时间。

给定格式可以是预定义格式 [`TIME_FORMAT`](../../settings/index.md#std-setting-TIME_FORMAT)，也可以是自定义格式，与 [`date`](#std-templatefilter-date) 过滤器相同。注意预定义格式依赖于区域设置。

例如：

```html+django
{{ value|time:"H:i" }}
```

如果 `value` 等同于 `datetime.datetime.now()`，输出将是字符串 `"01:23"`。

请注意，如果你想使用“原始”值，可以用反斜杠转义格式字符串。在这个例子中，“h” 和 “m” 都被反斜杠转义，因为否则它们都是格式字符串，分别显示小时和月份：

```html+django
{{ value|time:"H\h i\m" }}
```

这会显示为 “01h 23m”。

另一个例子：

假设 [`LANGUAGE_CODE`](../../settings/index.md#std-setting-LANGUAGE_CODE) 是（例如）`"de"`，那么对于：

```html+django
{{ value|time:"TIME_FORMAT" }}
```

输出将是字符串 `"01:23"`（Django 自带的 `de` 区域的 `"TIME_FORMAT"` 格式说明符是 `"H:i"`）。

`time` 过滤器只接受格式字符串中与一天中的时间相关的参数，而不接受与日期相关的参数。如果你需要格式化 `date` 值，请改用 [`date`](#std-templatefilter-date) 过滤器（如果你需要渲染完整的 [`datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime) 值，则可以与 [`time`](#std-templatefilter-time) 一起使用）。

上述规则有一个例外：当传入一个附带时区信息的 `datetime` 值（一个[时区感知](../../../topics/i18n/timezones/index.md#naive-vs-aware-datetimes)的 `datetime` 实例）时，`time` 过滤器会接受与时区相关的[格式说明符](#date-and-time-formatting-specifiers) `'e'`、`'O'`、`'T'` 和 `'Z'`。

不带格式字符串使用时，会使用 `TIME_FORMAT` 格式说明符：

```html+django
{{ value|time }}
```

等同于：

```html+django
{{ value|time:"TIME_FORMAT" }}
```

### `timesince`

把日期格式化为从该日期起到现在的时间（例如“4 days, 6 hours”）。

接受一个可选参数，它是一个包含用作比较点的日期的变量（不带参数时，比较点是*现在*）。例如，如果 `blog_date` 是一个表示 2006 年 6 月 1 日午夜的日期实例，而 `comment_date` 是一个表示 2006 年 6 月 1 日 08:00 的日期实例，那么下面的代码会返回“8 hours”：

```html+django
{{ blog_date|timesince:comment_date }}
```

比较无偏移（朴素）与带偏移（感知）的 datetime 会返回空字符串。

最小的单位是分钟，对于相对于比较点位于未来的任何日期，都会返回“0 minutes”。

### `timeuntil`

与 `timesince` 类似，区别在于它衡量的是从现在到给定日期或 datetime 的时间。例如，如果今天是 2006 年 6 月 1 日，而 `conference_date` 是一个保存 2006 年 6 月 29 日的日期实例，那么 `{{ conference_date|timeuntil }}` 会返回“4 weeks”。

接受一个可选参数，它是一个包含用作比较点（而不是*现在*）的日期的变量。如果 `from_date` 包含 2006 年 6 月 22 日，那么下面的代码会返回“1 week”：

```html+django
{{ conference_date|timeuntil:from_date }}
```

比较无偏移（朴素）与带偏移（感知）的 datetime 会返回空字符串。

最小的单位是分钟，对于相对于比较点位于过去的任何日期，都会返回“0 minutes”。

### `title`

通过让每个词以大写字母开头、其余字符小写，把字符串转换为标题大小写。此标签不会努力让“虚词”保持小写。

例如：

```html+django
{{ value|title }}
```

如果 `value` 是 `"my FIRST post"`，输出将是 `"My First Post"`。

### `truncatechars`

如果字符串长于指定的字符数，则截断它。被截断的字符串会以可翻译的省略号字符（“…”）结尾。

**参数：** 截断到的字符数

例如：

```html+django
{{ value|truncatechars:7 }}
```

如果 `value` 是 `"Joel is a slug"`，输出将是 `"Joel i…"`。

### `truncatechars_html`

与 [`truncatechars`](#std-templatefilter-truncatechars) 类似，区别在于它能识别 HTML 标签。字符串中已打开但未在截断点之前关闭的任何标签，都会在截断后立即关闭。

例如：

```html+django
{{ value|truncatechars_html:7 }}
```

如果 `value` 是 `"<p>Joel is a slug</p>"`，输出将是 `"<p>Joel i…</p>"`。

HTML 内容中的换行会被保留。

> **输入字符串的大小**
>
> 处理大型、可能格式错误的 HTML 字符串可能消耗大量资源，并影响服务性能。

### `truncatewords`

在一定数量的词之后截断字符串。

**参数：** 截断处的词数

例如：

```html+django
{{ value|truncatewords:2 }}
```

如果 `value` 是 `"Joel is a slug"`，输出将是 `"Joel is …"`。

字符串中的换行会被移除。

### `truncatewords_html`

与 [`truncatewords`](#std-templatefilter-truncatewords) 类似，区别在于它能识别 HTML 标签。字符串中已打开但未在截断点之前关闭的任何标签，都会在截断后立即关闭。

这比 [`truncatewords`](#std-templatefilter-truncatewords) 效率低，因此只应在传入 HTML 文本时使用。

例如：

```html+django
{{ value|truncatewords_html:2 }}
```

如果 `value` 是 `"<p>Joel is a slug</p>"`，输出将是 `"<p>Joel is …</p>"`。

HTML 内容中的换行会被保留。

> **输入字符串的大小**
>
> 处理大型、可能格式错误的 HTML 字符串可能消耗大量资源，并影响服务性能。

### `unordered_list`

递归地接受一个自嵌套列表，返回一个 HTML 无序列表——*不*包含开头和结尾的 `<ul>` 标签。

该列表被假定为格式正确。例如，如果 `var` 包含 `['States', ['Kansas', ['Lawrence', 'Topeka'], 'Illinois']]`，那么 `{{ var|unordered_list }}` 会返回：

```html+django
<li>States
<ul>
        <li>Kansas
        <ul>
                <li>Lawrence</li>
                <li>Topeka</li>
        </ul>
        </li>
        <li>Illinois</li>
</ul>
</li>
```

### `upper`

把字符串转换为全大写。

例如：

```html+django
{{ value|upper }}
```

如果 `value` 是 `"Joel is a slug"`，输出将是 `"JOEL IS A SLUG"`。

### `urlencode`

为在 URL 中使用而对值进行转义。

例如：

```html+django
{{ value|urlencode }}
```

如果 `value` 是 `"https://www.example.org/foo?a=b&c=d"`，输出将是 `"https%3A//www.example.org/foo%3Fa%3Db%26c%3Dd"`。

可以提供一个可选参数，包含不应被转义的字符。

如果未提供，则假定 ‘/’ 字符是安全的。当*所有*字符都应被转义时，可以传入空字符串。例如：

```html+django
{{ value|urlencode:"" }}
```

如果 `value` 是 `"https://www.example.org/"`，输出将是 `"https%3A%2F%2Fwww.example.org%2F"`。

### `urlize`

把文本中的 URL 和电子邮件地址转换为可点击的链接。

此模板标签作用于以 `http://`、`https://` 或 `www.` 开头的链接。例如，`https://djangocon.eu` 会被转换，而 `djangocon.eu` 不会被转换。

它也支持以原始顶级域名之一（`.com`、`.edu`、`.gov`、`.int`、`.mil`、`.net` 和 `.org`）结尾的纯域名链接。例如，`djangoproject.com` 会被转换。

链接可以带有尾随标点（句点、逗号、右括号）和前导标点（左括号），`urlize` 仍会正确处理。

`urlize` 生成的链接会被添加 `rel="nofollow"` 属性。

例如：

```html+django
{{ value|urlize }}
```

如果 `value` 是 `"Check out www.djangoproject.com"`，输出将是：

```html+django
Check out <a href="http://www.djangoproject.com" rel="nofollow">www.djangoproject.com</a>
```

自 6.0 版起已弃用：未提供协议时的默认协议将在 Django 2028 中从 HTTP 改为 HTTPS。因此，输出将变成：

```html+django
Check out <a href="https://www.djangoproject.com" rel="nofollow">www.djangoproject.com</a>
```

把过渡性配置 [`URLIZE_ASSUME_HTTPS`](../../settings/index.md#std-setting-URLIZE_ASSUME_HTTPS) 设为 `True`，即可在 Django 6.x 发布周期中选择使用 HTTPS。

除网页链接外，`urlize` 还会把电子邮件地址转换为 `mailto:` 链接。如果 `value` 是 `"Send questions to foo@example.com"`，输出将是 `"Send questions to <a href="mailto:foo@example.com">foo@example.com</a>"`。

`urlize` 过滤器还接受一个可选参数 `autoescape`。如果 `autoescape` 为 `True`，链接文字和 URL 会使用 Django 内置的 [`escape`](#std-templatefilter-escape) 过滤器转义。`autoescape` 的默认值是 `True`。

> **注意**
>
> 如果对已经包含 HTML 标记的文本应用 `urlize`，或对包含单引号（`'`）的电子邮件地址应用 `urlize`，事情不会按预期工作。请只将此过滤器应用于纯文本。

### `urlizetrunc`

像 [urlize](#urlize) 一样把 URL 和电子邮件地址转换为可点击的链接，但会把长于给定字符限制的 URL 截断。

**参数：** 链接文字应被截断到的字符数，包括在必要时添加的省略号。

例如：

```html+django
{{ value|urlizetrunc:15 }}
```

如果 `value` 是 `"Check out www.djangoproject.com"`，输出将是：

```html+django
Check out <a href="http://www.djangoproject.com" rel="nofollow">www.djangoproj…</a>
```

自 6.0 版起已弃用：未提供协议时的默认协议将在 Django 2028 中从 HTTP 改为 HTTPS。因此，输出将变成：

```html+django
Check out <a href="https://www.djangoproject.com" rel="nofollow">www.djangoproj…</a>
```

把过渡性配置 [`URLIZE_ASSUME_HTTPS`](../../settings/index.md#std-setting-URLIZE_ASSUME_HTTPS) 设为 `True`，即可在 Django 6.x 发布周期中选择使用 HTTPS。

与 [urlize](#urlize) 一样，此过滤器只应应用于纯文本。

### `wordcount`

返回词的数量。

例如：

```html+django
{{ value|wordcount }}
```

如果 `value` 是 `"Joel is a slug"`，输出将是 `4`。

### `wordwrap`

按指定的行长度换行。

**参数：** 文本换行处的字符数

例如：

```html+django
{{ value|wordwrap:5 }}
```

如果 `value` 是 `Joel is a slug`，输出将是：

```html+django
Joel
is a
slug
```

### `yesno`

把 `True`、`False` 以及（可选地）`None` 的值映射到字符串 “yes”、“no”、“maybe”，或映射到作为逗号分隔列表传入的自定义映射，并根据值返回这些字符串之一：

例如：

```html+django
{{ value|yesno:"yeah,no,maybe" }}
```

| 值 | 参数 | 输出 |
|---|---|---|
| `True` |  | `yes` |
| `True` | `"yeah,no,maybe"` | `yeah` |
| `False` | `"yeah,no,maybe"` | `no` |
| `None` | `"yeah,no,maybe"` | `maybe` |
| `None` | `"yeah,no"` | `no`（如果未给出 `None` 的映射，则把 `None` 转换为 `False`） |

## 国际化标签与过滤器

Django 提供模板标签与过滤器来控制模板中[国际化](../../../topics/i18n/index.md)的各个方面。它们让你可以细粒度地控制翻译、格式化和时区转换。

### `i18n`

此库允许在模板中指定可翻译的文本。要启用它，请把 [`USE_I18N`](../../settings/index.md#std-setting-USE_I18N) 设为 `True`，然后用 `{% load i18n %}` 加载它。

请参阅[国际化：在模板代码中](../../../topics/i18n/translation/index.md#specifying-translation-strings-in-template-code)。

### `l10n`

此库提供对模板中值本地化的控制。你只需用 `{% load l10n %}` 加载该库。

请参阅[控制模板中的本地化](../../../topics/i18n/formatting/index.md#topic-l10n-templates)。

### `tz`

此库提供对模板中时区转换的控制。与 `l10n` 一样，你只需用 `{% load tz %}` 加载该库，但通常还会把 [`USE_TZ`](../../settings/index.md#std-setting-USE_TZ) 设为 `True`，以便默认发生到本地时间的转换。

请参阅[模板中的时区感知输出](../../../topics/i18n/timezones/index.md#time-zones-in-templates)。

## 其他标签与过滤器库

Django 还附带几个其他模板标签库，你必须显式地在 [`INSTALLED_APPS`](../../settings/index.md#std-setting-INSTALLED_APPS) 配置中启用它们，并在模板中用 [`{% load %}`](#std-templatetag-load) 标签启用它们。

### `django.contrib.humanize`

一组 Django 模板过滤器，用于为数据添加“人情味”。请参阅 [django.contrib.humanize](../../contrib/humanize/index.md)。

### `static`

#### `static`

为链接到保存在 [`STATIC_ROOT`](../../settings/index.md#std-setting-STATIC_ROOT) 中的静态文件，Django 附带一个 [`static`](#std-templatetag-static) 模板标签。如果安装了 [`django.contrib.staticfiles`](../../contrib/staticfiles/index.md#module-django.contrib.staticfiles) 应用，该标签会使用 [`STORAGES`](../../settings/index.md#std-setting-STORAGES) 中由 `staticfiles` 指定的存储的 `url()` 方法来提供文件。例如：

```html+django
{% load static %}
<img src="{% static 'images/hi.jpg' %}" alt="Hi!">
```

它也能够使用标准的上下文变量，例如假设有一个 `user_stylesheet` 变量被传给模板：

```html+django
{% load static %}
<link rel="stylesheet" href="{% static user_stylesheet %}" media="screen">
```

如果你想获取静态 URL 而不显示它，可以使用略有不同的调用：

```html+django
{% load static %}
{% static "images/hi.jpg" as myphoto %}
<img src="{{ myphoto }}" alt="Hi!">
```

> **使用 Jinja2 模板？**
>
> 关于在 Jinja2 中使用 `static` 标签的信息，请参阅 [`Jinja2`](../../../topics/templates/index.md#django.template.backends.jinja2.Jinja2)。

#### `get_static_prefix`

你应优先使用 [`static`](#std-templatetag-static) 模板标签，但如果你需要更精确地控制 [`STATIC_URL`](../../settings/index.md#std-setting-STATIC_URL) 注入模板的位置和方式，可以使用 [`get_static_prefix`](#std-templatetag-get_static_prefix) 模板标签：

```html+django
{% load static %}
<img src="{% get_static_prefix %}images/hi.jpg" alt="Hi!">
```

还有第二种形式，如果你需要多次使用该值，可以用它来避免额外的处理：

```html+django
{% load static %}
{% get_static_prefix as STATIC_PREFIX %}

<img src="{{ STATIC_PREFIX }}images/hi.jpg" alt="Hi!">
<img src="{{ STATIC_PREFIX }}images/hi2.jpg" alt="Hello!">
```

#### `get_media_prefix`

与 [`get_static_prefix`](#std-templatetag-get_static_prefix) 类似，`get_media_prefix` 用媒体前缀 [`MEDIA_URL`](../../settings/index.md#std-setting-MEDIA_URL) 填充一个模板变量，例如：

```html+django
{% load static %}
<body data-media-url="{% get_media_prefix %}">
```

把值存到 data 属性中，可以确保它在我们想用于 JavaScript 上下文时被适当地转义。
