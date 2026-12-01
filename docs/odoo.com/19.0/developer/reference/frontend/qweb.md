---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/frontend/qweb.html
source_hash: sha256:32c90446d8ffa78c6bb52d776b11f7290c540f92c78f8cc9c39e0eaaa1fe6081
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# QWeb模板

QWeb是Odoo使用的主要[模板](https://en.wikipedia.org/wiki/Template_processor)引擎[2](#othertemplates)。它是一个XML模板引擎[1](#genshif)，主要用于生成[HTML](https://en.wikipedia.org/wiki/HTML)片段和页面。

模板指令被指定为以前缀`t-`开头的XML属性，例如用于[条件](#reference-qweb-conditionals)的`t-if`，元素和其他属性将被直接渲染。

为了避免元素渲染，还可以使用占位元素`<t>`，它执行其指令，但本身不生成任何输出：

```xml
<t t-if="condition">
    <p>Test</p>
</t>
```

将产生：

```xml
<p>Test</p>
```

如果`condition`为真，但：

```xml
<div t-if="condition">
    <p>Test</p>
</div>
```

将产生：

```xml
<div>
    <p>Test</p>
</div>
```

<a id="data-output"></a>

## 数据输出

QWeb的输出指令`out`将自动对输入进行HTML转义，从而在显示用户提供的内容时限制[XSS](https://en.wikipedia.org/wiki/Cross-site_scripting)风险。

`out`接受一个表达式，对其求值，并将结果注入文档中：

```xml
<p><t t-out="value"/></p>
```

在将值`value`设置为`42`的情况下渲染将产生：

```xml
<p>42</p>
```

有关更多高级主题（例如注入原始HTML等），请参阅[高级输出](#reference-qweb-advanced-output)。

<a id="conditionals"></a>

## 条件

QWeb具有条件指令`if`，它对作为属性值给出的表达式求值：

```xml
<div>
    <t t-if="condition">
        <p>ok</p>
    </t>
</div>
```

如果条件为真，则渲染该元素：

```xml
<div>
    <p>ok</p>
</div>
```

但如果条件为假，则将其从结果中移除：

```xml
<div>
</div>
```

条件渲染适用于指令的承载者，该承载者不必是`<t>`：

```xml
<div>
    <p t-if="condition">ok</p>
</div>
```

将给出与上一个示例相同的结果。

还可以使用额外的条件分支指令`t-elif`和`t-else`：

```xml
<div>
    <p t-if="user.birthday == today()">Happy birthday!</p>
    <p t-elif="user.login == 'root'">Welcome master!</p>
    <p t-else="">Welcome!</p>
</div>
```

<a id="loops"></a>

## 循环

QWeb具有迭代指令`foreach`，它接受一个返回要迭代的集合的表达式，以及第二个参数`t-as`，该参数提供用于迭代“当前项”的名称：

```xml
<t t-foreach="[1, 2, 3]" t-as="i">
    <p><t t-out="i"/></p>
</t>
```

将被渲染为：

```xml
<p>1</p>
<p>2</p>
<p>3</p>
```

与条件一样，`foreach`适用于带有该指令属性的元素，并且

```xml
<p t-foreach="[1, 2, 3]" t-as="i">
    <t t-out="i"/>
</p>
```

与上一个示例等效。

`foreach`可以迭代数组（当前项将是当前值）或映射（当前项将是当前键）。仍然支持对整数进行迭代（等效于对从包含0到不包含所提供整数的数组进行迭代），但已弃用。

除了通过`t-as`传递的名称外，`foreach`还为各种数据点提供了其他几个变量：

> **警告**
> `$as`将被传递给`t-as`的名称替换

`{$as}_all (deprecated)`

正在迭代的对象

> **注意**
> 此变量仅在JavaScript QWeb上可用，在Python中不可用。

`{$as}_value`

当前迭代值，对于列表和整数与`$as`相同，但对于映射，它提供值（其中`$as`提供键）

`{$as}_index`

当前迭代索引（迭代的第一项的索引为0）

`{$as}_size`

集合的大小（如果可用）

`{$as}_first`

当前项是否为迭代的第一项（等效于`{$as}_index == 0`）

`{$as}_last`

当前项是否为迭代的最后一项（等效于`{$as}_index + 1 == {$as}_size`），需要被迭代对象的大小可用

`{$as}_parity (deprecated)`

`"even"`或`"odd"`，当前迭代轮次的奇偶性

`{$as}_even (deprecated)`

一个布尔标志，指示当前迭代轮次位于偶数索引上

`{$as}_odd (deprecated)`

一个布尔标志，指示当前迭代轮次位于奇数索引上

这些提供的额外变量以及在`foreach`中创建的所有新变量仅在`foreach`的作用域内可用。如果变量存在于`foreach`的上下文之外，则在foreach结束时将值复制到全局上下文中。

```xml
<t t-set="existing_variable" t-value="False"/>
<!-- existing_variable now False -->

<p t-foreach="[1, 2, 3]" t-as="i">
    <t t-set="existing_variable" t-value="True"/>
    <t t-set="new_variable" t-value="True"/>
    <!-- existing_variable and new_variable now True -->
</p>

<!-- existing_variable always True -->
<!-- new_variable undefined -->
```

<a id="attributes"></a>

## 属性

QWeb可以即时计算属性，并将计算结果设置在输出节点上。这是通过`t-att`（属性）指令完成的，该指令存在3种不同形式：

`t-att-{$name}`

创建了一个名为`$name`的属性，对属性值求值，并将结果设置为该属性的值：

```xml
<div t-att-a="42"/>
```

将被渲染为：

```xml
<div a="42"></div>
```

`t-attf-{$name}`

与上一个相同，但参数是[格式字符串](../../glossary.md#term-format-string)，而不只是一个表达式，通常用于混合字面字符串和非字面字符串（例如类）：

```xml
<t t-foreach="[1, 2, 3]" t-as="item">
    <li t-attf-class="row {{ (item_index % 2 === 0) ? 'even' : 'odd' }}">
        <t t-out="item"/>
    </li>
</t>
```

将被渲染为：

```xml
<li class="row even">1</li>
<li class="row odd">2</li>
<li class="row even">3</li>
```

格式字符串有两种等效语法：`"plain_text {{code}}"`（又称jinja风格）和`"plain_text #{code}"`（又称ruby风格）。

`t-att=mapping`

如果参数是映射，则每个（键，值）对生成一个新属性及其值：

```xml
<div t-att="{'a': 1, 'b': 2}"/>
```

将被渲染为：

```xml
<div a="1" b="2"></div>
```

`t-att=pair`

如果参数是一个对（包含2个元素的元组或数组），则该对的第一项是属性的名称，第二项是值：

```xml
<div t-att="['a', 'b']"/>
```

将被渲染为：

```xml
<div a="b"></div>
```

<a id="setting-variables"></a>

## 设置变量

QWeb允许从模板内部创建变量，以记忆计算（以多次使用它）、为一条数据提供更清晰的名称，……

这是通过`set`指令完成的，该指令接受要创建的变量的名称。要设置的值可以通过两种方式提供：

- 包含表达式的`t-value`属性，其求值结果将被设置：
  ```xml
<t t-set="foo" t-value="2 + 1"/>
<t t-out="foo"/>
```
  将打印`3`
- 如果没有`t-value`属性，则渲染节点的正文并将其设置为变量的值：
  ```xml
<t t-set="foo">
    <li>ok</li>
</t>
<t t-out="foo"/>
```

<a id="calling-sub-templates"></a>

## 调用子模板

QWeb模板可用于顶层渲染，但也可以使用`t-call`指令从另一个模板内部使用（以避免重复或为模板的各部分命名）：

```xml
<t t-call="other-template"/>
```

这将使用父级的执行上下文调用命名模板，如果`other_template`定义为：

```xml
<p><t t-value="var"/></p>
```

上面的调用将被渲染为`<p/>`（无内容），但：

```xml
<t t-set="var" t-value="1"/>
<t t-call="other-template"/>
```

将被渲染为`<p>1</p>`。

然而，这存在从`t-call`外部可见的问题。或者，在`call`指令正文中设置的内容将在调用子模板*之前*求值，并且可以更改局部上下文：

```xml
<t t-call="other-template">
    <t t-set="var" t-value="1"/>
</t>
<!-- "var" does not exist here -->
```

`call`指令的正文可以任意复杂（不仅是`set`指令），其渲染形式将在被调用模板内作为神奇的`0`变量可用：

```xml
<div>
    This template was called with content:
    <t t-out="0"/>
</div>
```

像这样被调用：

```xml
<t t-call="other-template">
    <em>content</em>
</t>
```

将产生：

```xml
<div>
    This template was called with content:
    <em>content</em>
</div>
```

<a id="advanced-output"></a>

## 高级输出

默认情况下，`out`应对需要转义的内容进行HTML转义，以保护系统免受[XSS](https://en.wikipedia.org/wiki/Cross-site_scripting)攻击

不*需要*转义的内容将按原样注入文档中，并可能成为文档实际标记的一部分。

唯一的跨平台“安全”内容是[t-call](#reference-qweb-call)的输出或与“正文”一起使用的[t-set](#reference-qweb-set)（与`t-value`或`t-valuef`相对）。

<a id="python"></a>

### Python

通常您不必太在意：对于有意义的API，应自动生成“安全”内容，并且一切应透明地工作。

对于需要更明确的情况，以下API输出安全内容，在注入模板时默认不会被（重新）转义：

- [`HTML fields`](../backend/orm.md#odoo.fields.Html)。
- `html_escape()`和`markupsafe.escape()`（它们是别名，没有双重转义的风险）。
- `html_sanitize()`。
- `markupsafe.Markup`。
  > **警告**
  > `markupsafe.Markup`是不安全的API，它是一个*断言*，表示您希望内容是标记安全的，但不一定能检查这一点，应谨慎使用。
- `to_text()`不会将内容标记为安全，但不会从安全内容中剥离该信息。

### 强制双重转义

如果内容被标记为安全，但由于某种原因仍需要转义（例如打印HTML字段的标记），则只需将其转换回普通字符串以“剥离”安全标志，例如在Python中的`str(content)`和在Javascript中的`String(content)`。

> **注意**
> 因为`Markup`是比`Markup()`丰富得多的类型，所以某些操作将从`Markup()`中剥离安全信息，但不会从`Markup`中剥离，例如在Python中字符串连接（`'' + content`）将产生一个`Markup`，其中另一个操作数已被正确转义，而在Javascript中将产生一个`String()`，其中另一个操作数在连接*之前*未被转义。

### 已弃用的输出指令

`esc`

`out`的别名，最初对其输入进行HTML转义。尚未正式弃用，因为`out`和`esc`之间的唯一区别是后者有点不清楚／不正确。

`raw`

`out`的一个版本，它*从不*转义其内容。无论内容是否安全，都按原样发出。

> **注意**
> 15.0
>
> 请改用带有`markupsafe.Markup`值的`out`。
>
> `t-raw`已被弃用，因为随着生成内容的代码*不断*演变，可能很难跟踪它将用于标记，从而导致更复杂的审查和更危险的疏漏。

<a id="id3"></a>

## Python

### 专有指令

#### 资源包

#### “智能记录”字段格式化

` t-field`指令只能在对“智能”记录（`browse`方法的结果）执行字段访问（`a.b`）时使用。它能够根据字段类型自动格式化，并集成在网站的富文本编辑中。

`t-options`可用于自定义字段，最常见的选项是`widget`，其他选项取决于字段或小部件。

### 调试

`t-debug`

使用空值时，调用内置函数[`breakpoint()`](https://docs.python.org/3/library/functions.html#breakpoint)，该函数通常会调用调试器（默认情况下为[`pdb`](https://docs.python.org/3/library/pdb.html#module-pdb)）。

该行为可以通过[`PYTHONBREAKPOINT`](https://docs.python.org/3/using/cmdline.html#envvar-PYTHONBREAKPOINT)或[`sys.breakpointhook()`](https://docs.python.org/3/library/sys.html#sys.breakpointhook)进行配置。

### 辅助函数

#### 基于请求

QWeb在Python端的大多数用途是在控制器中（以及在HTTP请求期间），在这种情况下，可以通过调用`odoo.http.HttpRequest.render()`轻松渲染存储在数据库中的模板（作为[视图](../user_interface/view_architectures.md#reference-view-architectures-qweb)）：

```python
response = http.request.render('my-template', {
    'context_value': 42
})
```

这会自动创建一个[`Response`](../backend/http.md#odoo.http.Response)对象，该对象可以从控制器返回（或进一步自定义以适应需求）。

#### 基于视图

在比上一个辅助函数更深的层次上，是`ir.qweb`上的`_render`方法（使用数据库）和公共模块方法`render`（不使用数据库）：

`_render(id[, values])`

通过数据库标识或[外部标识](../../glossary.md#term-external-id)渲染QWeb视图／模板。模板会自动从`ir.qweb`记录加载。

`_prepare_environment`方法在渲染上下文中设置了许多默认值。`http_routing`和`website`附加模块，也有它们需要的默认值。您可以使用`minimal_qcontext=False`选项来避免此默认值，如同公共方法`render`：

`request`

当前[`Request`](../backend/http.md#odoo.http.Request)对象（如果有）

`debug`

当前请求（如果有）是否处于`debug`模式

`quote_plus`

网址编码实用函数

`json`

相应的标准库模块

`time`

相应的标准库模块

`datetime`

相应的标准库模块

`relativedelta`

请参阅模块

`keep_query`

`keep_query`辅助函数

- **参数**—— - **values**——传递给QWeb用于渲染的上下文值 - **engine**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）——用于渲染的Odoo模型的名称，可用于在本地扩展或自定义QWeb（通过基于`ir.qweb`创建带有更改的“新”qweb）

`render(template_name, values, load, **options)`

`load(ref)()`

返回etree对象，ref

<a id="javascript"></a>

## Javascript

### 专有指令

#### 定义模板

`t-name`指令只能放置在模板文件的顶层（文档根的直接子级）：

```xml
<templates>
    <t t-name="template-name">
        <!-- template code -->
    </t>
</templates>
```

它不接受其他参数，但可以与`<t>`元素或任何其他元素一起使用。对于`<t>`元素，`<t>`应具有单个子级。

模板名称是任意字符串，尽管当多个模板相关时（例如被调用的子模板），通常使用点分隔的名称来表示层次关系。

#### 模板继承

`Template inheritance is used to either:`

- 更改现有模板，例如向模板添加信息

`created by other modules.`

- 从给定的父模板创建新模板

`Template inheritance is performed via the use of two directives:`

- `t-inherit`，它是要继承的模板的名称，
- `t-inherit-mode`，它是继承的行为：它可以设置为`primary`，以从父模板创建新的子模板，或设置为`extension`，以就地更改父模板。

还可以指定可选的`t-name`指令。如果在主要模式下使用，它将是新创建模板的名称，否则它将作为注释添加到转换后的模板上，以帮助追溯继承。

对于继承本身，更改是使用xpath指令完成的。有关可用指令的完整集合，请参阅[XPATH](https://developer.mozilla.org/en-US/docs/Web/XPath)文档。

主要继承（子模板）：

```xml
<t t-name="child.template" t-inherit="base.template" t-inherit-mode="primary">
    <xpath expr="//ul" position="inside">
        <li>new element</li>
    </xpath>
</t>
```

扩展继承（就地转换）：

```xml
<t t-inherit="base.template" t-inherit-mode="extension">
    <xpath expr="//tr[1]" position="after">
        <tr><td>new cell</td></tr>
    </xpath>
</t>
```

#### 旧继承机制（已弃用）

模板继承是通过`t-extend`指令执行的，该指令接受要更改的模板的名称作为参数。

当与`t-name`结合使用时，`t-extend`指令将充当主要继承，而单独使用时将充当扩展继承。

在这两种情况下，更改都是使用任意数量的`t-jquery`子指令执行的：

```xml
<t t-extend="base.template">
    <t t-jquery="ul" t-operation="append">
        <li>new element</li>
    </t>
</t>
```

`t-jquery`指令接受一个[CSS选择器](https://api.jquery.com/category/selectors/)。该选择器用于扩展模板，以选择应用指定的`t-operation`的*上下文节点*：

`append`

节点的正文被追加到上下文节点的末尾（在上下文节点的最后一个子级之后）

`prepend`

节点的正文被前置到上下文节点（插入到上下文节点的第一个子级之前）

`before`

节点的正文被插入到上下文节点正前方

`after`

节点的正文插入到上下文节点之后

`inner`

节点的正文替换上下文节点的子节点

`replace`

节点的正文用于替换上下文节点本身

`attributes`

节点的正文应为任意数量的`attribute`元素，每个元素都带有`name`属性和一些文本内容，上下文节点的命名属性将被设置为指定值（如果已存在则替换，如果不存在则添加）

`No operation`

如果未指定`t-operation`，则模板正文将被解释为javascript代码，并以上下文节点作为`this`执行

> **警告**
> 虽然比其他操作强大得多，但这种模式也更难调试和维护，建议避免使用

### 调试

javascript版QWeb实现提供了一些调试钩子：

`t-log`

接受一个表达式参数，在渲染期间计算该表达式，并使用`console.log`记录其结果：

```xml
<t t-set="foo" t-value="42"/>
<t t-log="foo"/>
```

将在控制台打印`42`

`t-debug`

在模板渲染期间触发调试器断点：

```xml
<t t-if="a_test">
    <t t-debug=""/>
</t>
```

如果调试处于活动状态，将停止执行（确切条件取决于浏览器及其开发工具）

`t-js`

节点的正文是在模板渲染期间执行的javascript代码。接受一个`context`参数，该参数是渲染上下文在`t-js`正文中可用的名称：

```xml
<t t-set="foo" t-value="42"/>
<t t-js="ctx">
    console.log("Foo is", ctx.foo);
</t>
```

### 辅助函数

`core.qweb`

（core即`web.core`模块）[`QWeb2.Engine()`](#QWeb2.Engine)的一个实例，已加载所有模块定义的模板文件，并引用标准辅助对象`_`（下划线）、`_t`（翻译函数）和[JSON](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON)。

`core.qweb.render`可用于轻松渲染基本模块模板

<a id="api"></a>

### API

`class QWeb2.Engine()`

QWeb“渲染器”，处理QWeb的大部分逻辑（加载、解析、编译和渲染模板）。

Odoo Web在核心模块中为用户实例化一个，并将其导出到`core.qweb`。它还将各种模块的所有模板文件加载到该QWeb实例中。

[`QWeb2.Engine()`](#QWeb2.Engine)还充当“模板命名空间”。

`QWeb2.Engine.QWeb2.Engine.render(template[, context])`

将先前加载的模板渲染为字符串，使用`context`（如果提供）查找模板渲染期间访问的变量（例如要显示的字符串）。

- **参数** — - **template**（`String()`）–要渲染的模板名称 - **context**（`Object()`）–用于模板渲染的基本命名空间
- **返回** — 字符串

该引擎还公开了在某些情况下可能有用的另一个方法（例如，如果您需要单独的模板命名空间，在Odoo Web中，看板视图拥有自己的[`QWeb2.Engine()`](#QWeb2.Engine)实例，因此其模板不会与更通用的“模块”模板冲突）：

`QWeb2.Engine.QWeb2.Engine.add_template(templates)`

在QWeb实例中加载模板文件（模板集合）。模板可指定为：

`An XML string`

QWeb将尝试将其解析为XML文档，然后加载它。

`A URL`

QWeb将尝试下载URL内容，然后加载生成的XML字符串。

`A Document or Node`

QWeb将遍历文档的第一层（所提供根的子节点），并加载任何命名模板或模板重写。

[`QWeb2.Engine()`](#QWeb2.Engine)还公开了用于行为自定义的各种属性：

`QWeb2.Engine.QWeb2.Engine.prefix`

解析期间用于识别指令的前缀。字符串。默认为`t`。

`QWeb2.Engine.QWeb2.Engine.debug`

将引擎置于“调试模式”的布尔标志。通常，QWeb会拦截模板执行期间引发的任何错误。在调试模式下，它会让所有异常直接通过而不拦截。

`QWeb2.Engine.QWeb2.Engine.jQuery`

模板继承处理期间使用的jQuery实例。默认为`window.jQuery`。

`QWeb2.Engine.QWeb2.Engine.preprocess_node`

`Function`。如果存在，则在将每个DOM节点编译为模板代码之前调用。在Odoo Web中，这用于自动翻译模板中的文本内容和某些属性。默认为`null`。

[1]它在这方面类似于[Genshi](https://genshi.edgewall.org)，尽管它不使用（也不支持）[XML命名空间](https://en.wikipedia.org/wiki/XML_namespace)

[2]尽管它还使用了其他一些，原因或是历史原因，或是因为它们仍然更适合用例。Odoo 9.0仍然依赖于[Jinja](http://jinja.pocoo.org)和[Mako](https://www.makotemplates.org)。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/frontend/qweb.html
