---
source_url: https://docs.djangoproject.com/en/6.1/ref/forms/widgets/
source_hash: sha256:0bb6d81cbc888c859167b1d22069f2b9f1bfc6154344b6316c063a021d6ba906
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 部件

部件（widget）是 Django 对 HTML input 元素的表示。部件负责渲染 HTML，以及从与该部件对应的 GET/POST 字典中提取数据。

内置部件生成的 HTML 使用 HTML5 语法，面向 `<!DOCTYPE html>`。例如，它使用 `checked` 这样的布尔属性，而不是 XHTML 风格的 `checked='checked'`。

> **提示**
>
> 不要把部件与[表单字段](../fields/index.md)混淆。表单字段处理输入验证的逻辑，并直接在模板中使用。部件处理网页上 HTML 表单输入元素的渲染，以及原始提交数据的提取。不过，部件确实需要[分配给](#widget-to-field)表单字段。

## 指定部件

每当你在表单上指定一个字段，Django 都会使用适合所显示数据类型的默认部件。要查明哪个字段使用哪个部件，请参阅[内置字段类](../fields/index.md#built-in-fields)的文档。

然而，如果你想为某个字段使用不同的部件，可以在字段定义上使用 [`widget`](../fields/index.md#django.forms.Field.widget) 参数。例如：

```python
from django import forms

class CommentForm(forms.Form):
    name = forms.CharField()
    url = forms.URLField()
    comment = forms.CharField(widget=forms.Textarea)
```

这会指定一个带有注释的表单，注释使用较大的 [`Textarea`](#django.forms.Textarea) 部件，而不是默认的 [`TextInput`](#django.forms.TextInput) 部件。

## 为部件设置参数

许多部件都有可选的额外参数；可以在字段上定义部件时设置它们。在下面的示例中，为 [`SelectDateWidget`](#django.forms.SelectDateWidget) 设置了 [`years`](#django.forms.SelectDateWidget.years) 属性：

```python
from django import forms

BIRTH_YEAR_CHOICES = ["1980", "1981", "1982"]
FAVORITE_COLORS_CHOICES = {
    "blue": "Blue",
    "green": "Green",
    "black": "Black",
}

class SimpleForm(forms.Form):
    birth_year = forms.DateField(
        widget=forms.SelectDateWidget(years=BIRTH_YEAR_CHOICES)
    )
    favorite_colors = forms.MultipleChoiceField(
        required=False,
        widget=forms.CheckboxSelectMultiple,
        choices=FAVORITE_COLORS_CHOICES,
    )
```

关于有哪些可用部件以及它们接受哪些参数，请参阅[内置部件](#built-in-widgets)。

## 自定义部件实例

当 Django 把部件渲染为 HTML 时，它只渲染非常精简的标记——Django 不会添加类名或任何其他部件特有的属性。这意味着，例如所有 [`TextInput`](#django.forms.TextInput) 部件在你的网页上看起来都一样。

有两种自定义部件的方式：[按部件实例](#styling-widget-instances)和[按部件类](#styling-widget-classes)。

### 为部件实例设置样式

如果你想让某个部件实例看起来与其他实例不同，就需要在实例化部件对象并把它分配给表单字段时指定额外的属性（也许还要在 CSS 文件中添加一些规则）。

例如，看下面这个表单：

```python
from django import forms

class CommentForm(forms.Form):
    name = forms.CharField()
    url = forms.URLField()
    comment = forms.CharField()
```

这个表单会为 name 和 comment 字段包含 [`TextInput`](#django.forms.TextInput) 部件，为 url 字段包含 [`URLInput`](#django.forms.URLInput) 部件。每个部件都是默认渲染——没有 CSS 类，没有额外属性：

```pycon
>>> f = CommentForm(auto_id=False)
>>> print(f)
<div>Name:<input type="text" name="name" required></div>
<div>Url:<input type="url" name="url" required></div>
<div>Comment:<input type="text" name="comment" required></div>
```

在真实的网页上，你大概会想自定义它。你可能希望注释用更大的 input 元素，也可能希望 'name' 部件带有某个特殊的 CSS 类。还可以指定 'type' 属性来使用不同的 HTML5 input 类型。为此，在创建部件时使用 [`Widget.attrs`](#django.forms.Widget.attrs) 参数：

```python
class CommentForm(forms.Form):
    name = forms.CharField(widget=forms.TextInput(attrs={"class": "special"}))
    url = forms.URLField()
    comment = forms.CharField(widget=forms.TextInput(attrs={"size": "40"}))
```

你也可以在表单定义中修改部件：

```python
class CommentForm(forms.Form):
    name = forms.CharField()
    url = forms.URLField()
    comment = forms.CharField()

    name.widget.attrs.update({"class": "special"})
    comment.widget.attrs.update(size="40")
```

或者，如果该字段没有直接在表单上声明（例如模型表单字段），你可以使用 [`Form.fields`](../api/index.md#django.forms.Form.fields) 属性：

```python
class CommentForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["name"].widget.attrs.update({"class": "special"})
        self.fields["comment"].widget.attrs.update(size="40")
```

然后 Django 会在渲染输出中包含这些额外属性：

```python
>>> f = CommentForm(auto_id=False)
>>> print(f)
<div>Name:<input type="text" name="name" class="special" required></div>
<div>Url:<input type="url" name="url" required></div>
<div>Comment:<input type="text" name="comment" size="40" required></div>
```

你也可以使用 [`attrs`](#django.forms.Widget.attrs) 设置 HTML `id`。示例见 [`BoundField.id_for_label`](../api/index.md#django.forms.BoundField.id_for_label)。

### 为部件类设置样式

对于部件，可以添加资源（`css` 和 `javascript`），并更深入地自定义它们的外观和行为。

简而言之，你需要继承部件，并[定义一个 "Media" 内部类](../../../topics/forms/media/index.md#assets-as-a-static-definition)或[创建一个 "media" 属性](../../../topics/forms/media/index.md#dynamic-property)。

这些方法涉及一些较为高级的 Python 编程，详情在[表单资源](../../../topics/forms/media/index.md)主题指南中描述。

## 基础部件类

基础部件类 [`Widget`](#django.forms.Widget) 和 [`MultiWidget`](#django.forms.MultiWidget) 被所有[内置部件](#built-in-widgets)继承，可以作为自定义部件的基础。

### `Widget`

**class Widget(*attrs=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L320)**

这个抽象类无法渲染，但提供了基本属性 [`attrs`](#django.forms.Widget.attrs)。你还可以在自定义部件上实现或覆盖 [`render()`](#django.forms.Widget.render) 方法。

**attrs**

一个字典，包含要设置在渲染后部件上的 HTML 属性。

```pycon
>>> from django import forms
>>> name = forms.TextInput(attrs={"size": 10, "title": "Your name"})
>>> name.render("name", "A name")
'<input title="Your name" type="text" name="name" value="A name" size="10">'
```

如果你给属性赋值为 `True` 或 `False`，它会被渲染为 HTML5 布尔属性：

```pycon
>>> name = forms.TextInput(attrs={"required": True})
>>> name.render("name", "A name")
'<input name="name" type="text" value="A name" required>'
>>>
>>> name = forms.TextInput(attrs={"required": False})
>>> name.render("name", "A name")
'<input name="name" type="text" value="A name">'
```

**supports_microseconds**

一个默认为 `True` 的属性。如果设为 `False`，[`datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime) 和 [`time`](https://docs.python.org/3/library/datetime.html#datetime.time) 值的微秒部分会被设为 `0`。

**format_value(*value*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L344)**

清理并返回一个供部件模板使用的值。`value` 不保证是有效输入，因此子类实现应做防御性编程。

**get_context(*name*, *value*, *attrs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L361)**

返回一个字典，包含渲染部件模板时要使用的值。默认情况下，该字典包含一个键 `'widget'`，它是部件的字典表示，包含以下键：

- `'name'`：来自 `name` 参数的字段名。
- `'is_hidden'`：一个布尔值，表示该部件是否隐藏。
- `'required'`：一个布尔值，表示该部件对应的字段是否必填。
- `'value'`：[`format_value()`](#django.forms.Widget.format_value) 返回的值。
- `'attrs'`：要设置在渲染后部件上的 HTML 属性。由 [`attrs`](#django.forms.Widget.attrs) 属性和 `attrs` 参数组合而成。
- `'template_name'`：`self.template_name` 的值。

`Widget` 子类可以通过覆盖此方法提供自定义上下文值。

**id_for_label(*id_*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L397)**

给定字段的 ID，返回此部件的 HTML ID 属性，供 `<label>` 使用。如果没有可用的 ID，则返回空字符串。

这个钩子是必要的，因为某些部件有多个 HTML 元素，因而有多个 ID。在这种情况下，此方法应返回与部件标签中第一个 ID 对应的 ID 值。

**render(*name*, *value*, *attrs=None*, *renderer=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L373)**

使用给定的渲染器把部件渲染为 HTML。如果 `renderer` 为 `None`，则使用 [`FORM_RENDERER`](../../settings/index.md#std-setting-FORM_RENDERER) 配置中的渲染器。

**value_from_datadict(*data*, *files*, *name*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L387)**

给定数据字典和此部件的名称，返回此部件的值。`files` 可能包含来自 [`request.FILES`](../../request-response/index.md#django.http.HttpRequest.FILES) 的数据。如果没有提供值，则返回 `None`。另请注意，在处理表单数据期间 `value_from_datadict` 可能被多次调用，所以如果你自定义它并添加了开销较大的处理，应自行实现某种缓存机制。

**value_omitted_from_data(*data*, *files*, *name*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L394)**

给定 `data` 和 `files` 字典以及此部件的名称，返回该部件是否有数据或文件。

该方法的结果会影响模型表单中的字段是否[回退到其默认值](../../../topics/forms/modelforms/index.md#topics-modelform-save)。

特殊情况是 [`CheckboxInput`](#django.forms.CheckboxInput)、[`CheckboxSelectMultiple`](#django.forms.CheckboxSelectMultiple) 和 [`SelectMultiple`](#django.forms.SelectMultiple)，它们总是返回 `False`，因为未勾选的复选框和未选择的 `<select multiple>` 不会出现在 HTML 表单提交的数据中，因此无法知道用户是否提交了值。

**use_fieldset**

一个用于标识部件渲染时是否应被分组到带 `<legend>` 的 `<fieldset>` 中的属性。默认为 `False`，但当部件包含多个 `<input>` 标签时为 `True`，例如 [`CheckboxSelectMultiple`](#django.forms.CheckboxSelectMultiple)、[`RadioSelect`](#django.forms.RadioSelect)、[`MultiWidget`](#django.forms.MultiWidget)、[`SplitDateTimeWidget`](#django.forms.SplitDateTimeWidget) 和 [`SelectDateWidget`](#django.forms.SelectDateWidget)。

**use_required_attribute(*initial*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L409)**

给定表单字段的 `initial` 值，返回该部件能否带 `required` HTML 属性渲染。表单使用此方法以及 [`Field.required`](../fields/index.md#django.forms.Field.required) 和 [`Form.use_required_attribute`](../api/index.md#django.forms.Form.use_required_attribute) 来决定是否为每个字段显示 `required` 属性。

默认情况下，隐藏部件返回 `False`，其他情况返回 `True`。特殊情况是 [`FileInput`](#django.forms.FileInput) 和 [`ClearableFileInput`](#django.forms.ClearableFileInput)，它们在设置了 `initial` 时返回 `False`，以及 [`CheckboxSelectMultiple`](#django.forms.CheckboxSelectMultiple)，它总是返回 `False`，因为浏览器验证会要求所有复选框都被勾选，而不是至少勾选一个。

在不兼容浏览器验证的自定义部件中覆盖此方法。例如，由一个隐藏的 `textarea` 元素支持的所见即所得文本编辑器部件可能希望总是返回 `False`，以避免对隐藏字段进行浏览器验证。

### `MultiWidget`

**class MultiWidget(*widgets*, *attrs=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L999)**

一个由多个部件组成的部件。[`MultiWidget`](#django.forms.MultiWidget) 与 [`MultiValueField`](../fields/index.md#django.forms.MultiValueField) 协同工作。

[`MultiWidget`](#django.forms.MultiWidget) 有一个必需参数：

**widgets**

一个包含所需部件的可迭代对象。例如：

```pycon
>>> from django.forms import MultiWidget, TextInput
>>> widget = MultiWidget(widgets=[TextInput, TextInput])
>>> widget.render("name", ["john", "paul"])
'<input type="text" name="name_0" value="john"><input type="text" name="name_1" value="paul">'
```

你可以提供一个字典，为每个子部件的 `name` 属性指定自定义后缀。在这种情况下，对于每个 `(key, widget)` 对，键会被追加到部件的 `name` 上以生成属性值。你可以为单个键提供空字符串（`''`），以抑制某个部件的后缀。例如：

```pycon
>>> widget = MultiWidget(widgets={"": TextInput, "last": TextInput})
>>> widget.render("name", ["john", "paul"])
'<input type="text" name="name" value="john"><input type="text" name="name_last" value="paul">'
```

以及一个必需方法：

**decompress(*value*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L1076)**

此方法接收字段的一个"压缩"值，并返回一个"解压缩"值的列表。可以假定输入值有效，但不一定非空。

此方法**必须由子类实现**，而且由于值可能为空，实现必须具有防御性。

"解压缩"的理由是，有必要把表单字段的组合值"拆分"为每个部件的值。

一个例子是 [`SplitDateTimeWidget`](#django.forms.SplitDateTimeWidget) 如何把 [`datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime) 值转换为一个把日期和时间拆成两个独立值的列表：

```python
from django.forms import MultiWidget

class SplitDateTimeWidget(MultiWidget):
    # ...

    def decompress(self, value):
        if value:
            return [value.date(), value.time()]
        return [None, None]
```

> **提示**
>
> 注意 [`MultiValueField`](../fields/index.md#django.forms.MultiValueField) 有一个互补的方法 [`compress()`](../fields/index.md#django.forms.MultiValueField.compress)，其职责相反——把所有成员字段的已清理值合并为一个。

它提供了一些自定义上下文：

**get_context(*name*, *value*, *attrs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L1026)**

除了 [`Widget.get_context()`](#django.forms.Widget.get_context) 中描述的 `'widget'` 键之外，`MultiWidget` 还添加了 `widget['subwidgets']` 键。

这些可以在部件模板中循环访问：

```html+django
{% for subwidget in widget.subwidgets %}
    {% include subwidget.template_name with widget=subwidget %}
{% endfor %}
```

下面是一个示例部件，它继承 [`MultiWidget`](#django.forms.MultiWidget)，以在三个不同的选择框中分别显示日、月、年来展示日期。这个部件打算与 [`DateField`](../fields/index.md#django.forms.DateField) 一起使用，而不是 [`MultiValueField`](../fields/index.md#django.forms.MultiValueField)，因此我们实现了 [`value_from_datadict()`](#django.forms.Widget.value_from_datadict)：

```python
from datetime import date
from django import forms

class DateSelectorWidget(forms.MultiWidget):
    def __init__(self, attrs=None):
        days = {day: day for day in range(1, 32)}
        months = {month: month for month in range(1, 13)}
        years = {year: year for year in [2018, 2019, 2020]}
        widgets = [
            forms.Select(attrs=attrs, choices=days),
            forms.Select(attrs=attrs, choices=months),
            forms.Select(attrs=attrs, choices=years),
        ]
        super().__init__(widgets, attrs)

    def decompress(self, value):
        if isinstance(value, date):
            return [value.day, value.month, value.year]
        elif isinstance(value, str):
            year, month, day = value.split("-")
            return [day, month, year]
        return [None, None, None]

    def value_from_datadict(self, data, files, name):
        day, month, year = super().value_from_datadict(data, files, name)
        # DateField expects a single string that it can parse into a date.
        return "{}-{}-{}".format(year, month, day)
```

构造函数在一个列表中创建了几个 [`Select`](#django.forms.Select) 部件。`super()` 方法使用这个列表来设置部件。

必需的方法 [`decompress()`](#django.forms.MultiWidget.decompress) 把一个 `datetime.date` 值拆分为与每个部件对应的日、月、年值。如果选择了无效日期，例如不存在的 2 月 30 日，[`DateField`](../fields/index.md#django.forms.DateField) 会改为传给此方法一个字符串，因此需要解析它。最后的 `return` 处理 `value` 为 `None` 的情况，也就是我们的子部件没有任何默认值。

[`value_from_datadict()`](#django.forms.Widget.value_from_datadict) 的默认实现返回一个与每个 `Widget` 对应的值列表。当把 `MultiWidget` 与 [`MultiValueField`](../fields/index.md#django.forms.MultiValueField) 一起使用时，这是合适的。但既然我们想把这个部件与接受单个值的 [`DateField`](../fields/index.md#django.forms.DateField) 一起使用，我们覆盖了此方法。这里的实现把子部件的数据组合成 [`DateField`](../fields/index.md#django.forms.DateField) 所期望格式的字符串。

## 内置部件

Django 在 `django.forms.widgets` 模块中提供了所有基本 HTML 部件的表示，以及一些常用部件组，包括[文本输入](#text-widgets)、[各种复选框和选择器](#selector-widgets)、[上传文件](#file-upload-widgets)以及[多值输入的处理](#composite-widgets)。

### 处理文本输入的部件

这些部件使用 HTML 元素 `input` 和 `textarea`。

#### `TextInput`

**class TextInput[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L433)**

- `input_type`: `'text'`
- `template_name`: `'django/forms/widgets/text.html'`
- 渲染为：`<input type="text" ...>`

#### `NumberInput`

**class NumberInput[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L438)**

- `input_type`: `'number'`
- `template_name`: `'django/forms/widgets/number.html'`
- 渲染为：`<input type="number" ...>`

注意并非所有浏览器都支持在 `number` 输入类型中输入本地化数字。Django 本身会避免对 [`localize`](../fields/index.md#django.forms.Field.localize) 属性设为 `True` 的字段使用它们。

#### `EmailInput`

**class EmailInput[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L443)**

- `input_type`: `'email'`
- `template_name`: `'django/forms/widgets/email.html'`
- 渲染为：`<input type="email" ...>`

#### `URLInput`

**class URLInput[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L448)**

- `input_type`: `'url'`
- `template_name`: `'django/forms/widgets/url.html'`
- 渲染为：`<input type="url" ...>`

#### `ColorInput`

**class ColorInput[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L453)**

- `input_type`: `'color'`
- `template_name`:`'django/forms/widgets/color.html'`
- 渲染为：`<input type="color" ...>`

#### `SearchInput`

**class SearchInput[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L458)**

- `input_type`: `'search'`
- `template_name`: `'django/forms/widgets/search.html'`
- 渲染为：`<input type="search" ...>`

#### `TelInput`

**class TelInput[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L463)**

- `input_type`: `'tel'`
- `template_name`: `'django/forms/widgets/tel.html'`
- 渲染为：`<input type="tel" ...>`

浏览器默认不进行任何客户端验证，因为世界各地的电话号码格式差异很大。你可以通过在 [`Widget.attrs`](#django.forms.Widget.attrs) 参数中设置 `pattern`、`minlength` 或 `maxlength` 来添加一些验证。

此外，你还可以使用 [`RegexValidator`](../../validators/index.md#django.core.validators.RegexValidator) 这类验证器，或通过第三方包（例如 [django-phonenumber-field](https://pypi.org/project/django-phonenumber-field/)）为表单字段添加服务端验证。

#### `PasswordInput`

**class PasswordInput[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L468)**

- `input_type`: `'password'`
- `template_name`: `'django/forms/widgets/password.html'`
- 渲染为：`<input type="password" ...>`

接受一个可选参数：

**render_value**

决定当验证出错后重新显示表单时，该部件是否会填入值（默认是 `False`）。

#### `HiddenInput`

**class HiddenInput[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L482)**

- `input_type`: `'hidden'`
- `template_name`: `'django/forms/widgets/hidden.html'`
- 渲染为：`<input type="hidden" ...>`

注意还有一个 [`MultipleHiddenInput`](#django.forms.MultipleHiddenInput) 部件，它封装了一组隐藏的 input 元素。

#### `DateInput`

**class DateInput[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L672)**

- `input_type`: `'text'`
- `template_name`: `'django/forms/widgets/date.html'`
- 渲染为：`<input type="text" ...>`

接受与 [`TextInput`](#django.forms.TextInput) 相同的参数，外加一个可选参数：

**format**

该字段初始值的显示格式。

如果没有提供 `format` 参数，默认格式是 [`DATE_INPUT_FORMATS`](../../settings/index.md#std-setting-DATE_INPUT_FORMATS) 中找到的第一个格式，并遵循[格式本地化](../../../topics/i18n/formatting/index.md)。此部件不支持 `%U`、`%W` 和 `%j` 格式。

> **使用 HTML5 的“date”输入类型**
>
> 如果你的目标浏览器支持 [HTML5 “date”输入类型](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/input/date)，可以覆盖 `input_type` 属性来启用浏览器的原生日期选择器：
>
> ```python
> class MyDateInput(forms.DateInput):
>     input_type = "date"
>     format = "%Y-%m-%d"
> ```
>
> 或者：
>
> ```python
> DateInput(attrs={"type": "date"}, format="%Y-%m-%d")
> ```
>
> HTML5 日期输入要求值采用 ISO 格式 `YYYY-MM-DD`。如果提供了其他格式，即使值存在，字段也可能显示为空。设置 `format` 属性控制的是 Django 如何提供该值，而浏览器控制的是如何显示它。因此，`format` 属性和 [`DATE_INPUT_FORMATS`](../../settings/index.md#std-setting-DATE_INPUT_FORMATS) 配置不会影响显示的值。

#### `DateTimeInput`

**class DateTimeInput[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L677)**

- `input_type`: `'text'`
- `template_name`: `'django/forms/widgets/datetime.html'`
- 渲染为：`<input type="text" ...>`

接受与 [`TextInput`](#django.forms.TextInput) 相同的参数，外加一个可选参数：

**format**

该字段初始值的显示格式。

如果没有提供 `format` 参数，默认格式是 [`DATETIME_INPUT_FORMATS`](../../settings/index.md#std-setting-DATETIME_INPUT_FORMATS) 中找到的第一个格式，并遵循[格式本地化](../../../topics/i18n/formatting/index.md)。此部件不支持 `%U`、`%W` 和 `%j` 格式。

默认情况下，时间值的微秒部分总是被设为 `0`。如果需要微秒，请使用把 [`supports_microseconds`](#django.forms.Widget.supports_microseconds) 属性设为 `True` 的子类。

#### `TimeInput`

**class TimeInput[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L682)**

- `input_type`: `'text'`
- `template_name`: `'django/forms/widgets/time.html'`
- 渲染为：`<input type="text" ...>`

接受与 [`TextInput`](#django.forms.TextInput) 相同的参数，外加一个可选参数：

**format**

该字段初始值的显示格式。

如果没有提供 `format` 参数，默认格式是 [`TIME_INPUT_FORMATS`](../../settings/index.md#std-setting-TIME_INPUT_FORMATS) 中找到的第一个格式，并遵循[格式本地化](../../../topics/i18n/formatting/index.md)。

关于微秒的处理，参见 [`DateTimeInput`](#django.forms.DateTimeInput)。

#### `Textarea`

**class Textarea[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L647)**

- `template_name`: `'django/forms/widgets/textarea.html'`
- 渲染为：`<textarea>...</textarea>`

### 选择器和复选框部件

这些部件使用 HTML 元素 `<select>`、`<input type="checkbox">` 和 `<input type="radio">`。

渲染多个选项的部件有一个 `option_template_name` 属性，用于指定渲染每个选项时使用的模板。例如，对于 [`Select`](#django.forms.Select) 部件，`select_option.html` 渲染 `<select>` 的 `<option>`。

#### `CheckboxInput`

**class CheckboxInput[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L692)**

- `input_type`: `'checkbox'`
- `template_name`: `'django/forms/widgets/checkbox.html'`
- 渲染为：`<input type="checkbox" ...>`

接受一个可选参数：

**check_test**

一个可调用对象，接收 `CheckboxInput` 的值，并在该值对应的复选框应被勾选时返回 `True`。

#### `Select`

**class Select[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L869)**

- `template_name`: `'django/forms/widgets/select.html'`
- `option_template_name`: `'django/forms/widgets/select_option.html'`
- 渲染为：`<select><option ...>...</select>`

**choices**

当表单字段没有 `choices` 属性时，此属性是可选的。如果字段有 `choices` 属性，那么在 [`Field`](../fields/index.md#django.forms.Field) 上更新该属性时，它会覆盖你在此处设置的任何内容。

#### `NullBooleanSelect`

**class NullBooleanSelect[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L907)**

- `template_name`: `'django/forms/widgets/select.html'`
- `option_template_name`: `'django/forms/widgets/select_option.html'`

带有 “Unknown”、“Yes” 和 “No” 选项的选择部件

#### `SelectMultiple`

**class SelectMultiple[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L949)**

- `template_name`: `'django/forms/widgets/select.html'`
- `option_template_name`: `'django/forms/widgets/select_option.html'`

与 [`Select`](#django.forms.Select) 类似，但允许多选：`<select multiple>...</select>`

#### `RadioSelect`

**class RadioSelect[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L965)**

- `template_name`: `'django/forms/widgets/radio.html'`
- `option_template_name`: `'django/forms/widgets/radio_option.html'`

与 [`Select`](#django.forms.Select) 类似，但渲染为 `<div>` 标签内的一组单选按钮：

```html
<div>
  <div><input type="radio" name="..."></div>
  ...
</div>
```

要对生成的标记进行更细粒度的控制，你可以在模板中循环遍历单选按钮。假设有一个表单 `myform`，其字段 `beatles` 使用 `RadioSelect` 作为部件：

```html+django
<fieldset>
    <legend>{{ myform.beatles.label }}</legend>
    {% for radio in myform.beatles %}
    <div class="myradio">
        {{ radio }}
    </div>
    {% endfor %}
</fieldset>
```

这会生成以下 HTML：

```html
<fieldset>
    <legend>Radio buttons</legend>
    <div class="myradio">
        <label for="id_beatles_0"><input id="id_beatles_0" name="beatles" type="radio" value="john" required> John</label>
    </div>
    <div class="myradio">
        <label for="id_beatles_1"><input id="id_beatles_1" name="beatles" type="radio" value="paul" required> Paul</label>
    </div>
    <div class="myradio">
        <label for="id_beatles_2"><input id="id_beatles_2" name="beatles" type="radio" value="george" required> George</label>
    </div>
    <div class="myradio">
        <label for="id_beatles_3"><input id="id_beatles_3" name="beatles" type="radio" value="ringo" required> Ringo</label>
    </div>
</fieldset>
```

其中包含 `<label>` 标签。要获得更细的控制，你可以使用每个单选按钮的 `tag`、`choice_label` 和 `id_for_label` 属性。例如，这个模板……

```html+django
<fieldset>
    <legend>{{ myform.beatles.label }}</legend>
    {% for radio in myform.beatles %}
    <label for="{{ radio.id_for_label }}">
        {{ radio.choice_label }}
        <span class="radio">{{ radio.tag }}</span>
    </label>
    {% endfor %}
</fieldset>
```

……会生成以下 HTML：

```html
<fieldset>
    <legend>Radio buttons</legend>
    <label for="id_beatles_0">
        John
        <span class="radio"><input id="id_beatles_0" name="beatles" type="radio" value="john" required></span>
    </label>
    <label for="id_beatles_1">
        Paul
        <span class="radio"><input id="id_beatles_1" name="beatles" type="radio" value="paul" required></span>
    </label>
    <label for="id_beatles_2">
        George
        <span class="radio"><input id="id_beatles_2" name="beatles" type="radio" value="george" required></span>
    </label>
    <label for="id_beatles_3">
        Ringo
        <span class="radio"><input id="id_beatles_3" name="beatles" type="radio" value="ringo" required></span>
    </label>
</fieldset>
```

如果你决定不循环遍历单选按钮——例如，如果你的模板包含 `{{ myform.beatles }}`——它们会像上面那样被输出到带 `<div>` 标签的 `<div>` 中。

外层 `<div>` 容器会获得部件的 `id` 属性（如果定义了），否则获得 [`BoundField.auto_id`](../api/index.md#django.forms.BoundField.auto_id)。

在循环遍历单选按钮时，`label` 和 `input` 标签分别包含 `for` 和 `id` 属性。每个单选按钮都有一个 `id_for_label` 属性，用于输出该元素的 ID。

#### `CheckboxSelectMultiple`

**class CheckboxSelectMultiple[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L982)**

- `template_name`: `'django/forms/widgets/checkbox_select.html'`
- `option_template_name`: `'django/forms/widgets/checkbox_option.html'`

与 [`SelectMultiple`](#django.forms.SelectMultiple) 类似，但渲染为一组复选框：

```html
<div>
  <div><input type="checkbox" name="..." ></div>
  ...
</div>
```

外层 `<div>` 容器会获得部件的 `id` 属性（如果定义了），否则获得 [`BoundField.auto_id`](../api/index.md#django.forms.BoundField.auto_id)。

与 [`RadioSelect`](#django.forms.RadioSelect) 一样，你可以循环遍历该部件各选项对应的各个复选框。与 [`RadioSelect`](#django.forms.RadioSelect) 不同的是，如果字段是必填的，这些复选框不会包含 `required` HTML 属性，因为浏览器验证会要求所有复选框都被勾选，而不是至少勾选一个。

在循环遍历复选框时，`label` 和 `input` 标签分别包含 `for` 和 `id` 属性。每个复选框都有一个 `id_for_label` 属性，用于输出该元素的 ID。

### 文件上传部件

#### `FileInput`

**class FileInput[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L525)**

- `template_name`: `'django/forms/widgets/file.html'`
- 渲染为：`<input type="file" ...>`

#### `ClearableFileInput`

**class ClearableFileInput[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L572)**

- `template_name`: `'django/forms/widgets/clearable_file_input.html'`
- 渲染为：`<input type="file" ...>`，并在字段不是必填且已有初始数据时，附带一个额外的复选框输入，用于清除该字段的值。

### 组合部件

#### `MultipleHiddenInput`

**class MultipleHiddenInput[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L487)**

- `template_name`: `'django/forms/widgets/multiple_hidden.html'`
- 渲染为：多个 `<input type="hidden" ...>` 标签

一个为具有值列表的字段处理多个隐藏部件的部件。

#### `SplitDateTimeWidget`

**class SplitDateTimeWidget[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L1106)**

- `template_name`: `'django/forms/widgets/splitdatetime.html'`

（使用 [`MultiWidget`](#django.forms.MultiWidget)）对两个部件的封装：日期用 [`DateInput`](#django.forms.DateInput)，时间用 [`TimeInput`](#django.forms.TimeInput)。必须与 [`SplitDateTimeField`](../fields/index.md#django.forms.SplitDateTimeField) 一起使用，而不是 [`DateTimeField`](../fields/index.md#django.forms.DateTimeField)。

`SplitDateTimeWidget` 有几个可选参数：

**date_format**

类似于 [`DateInput.format`](#django.forms.DateInput.format)

**time_format**

类似于 [`TimeInput.format`](#django.forms.TimeInput.format)

**date_attrs**

**time_attrs**

类似于 [`Widget.attrs`](#django.forms.Widget.attrs)。一个字典，包含分别要设置在渲染后的 [`DateInput`](#django.forms.DateInput) 和 [`TimeInput`](#django.forms.TimeInput) 部件上的 HTML 属性。如果没有设置这些属性，则改用 [`Widget.attrs`](#django.forms.Widget.attrs)。

#### `SplitHiddenDateTimeWidget`

**class SplitHiddenDateTimeWidget[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L1141)**

- `template_name`: `'django/forms/widgets/splithiddendatetime.html'`

类似于 [`SplitDateTimeWidget`](#django.forms.SplitDateTimeWidget)，但日期和时间都使用 [`HiddenInput`](#django.forms.HiddenInput)。

#### `SelectDateWidget`

**class SelectDateWidget[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/widgets.py#L1161)**

- `template_name`: `'django/forms/widgets/select_date.html'`

对三个 [`Select`](#django.forms.Select) 部件的封装：分别用于月、日和年。

接受几个可选参数：

**years**

一个可选的年份列表/元组，用于“年”选择框。默认是一个包含当前年份和接下来 9 年的列表。

**months**

一个可选的月份字典，用于“月”选择框。

该字典的键对应月份编号（从 1 开始索引），值是显示的月份：

```python
MONTHS = {
    1: _("jan"),
    2: _("feb"),
    3: _("mar"),
    4: _("apr"),
    5: _("may"),
    6: _("jun"),
    7: _("jul"),
    8: _("aug"),
    9: _("sep"),
    10: _("oct"),
    11: _("nov"),
    12: _("dec"),
}
```

**empty_label**

如果 [`DateField`](../fields/index.md#django.forms.DateField) 不是必填的，[`SelectDateWidget`](#django.forms.SelectDateWidget) 会在列表顶部有一个空选项（默认是 `---`）。你可以用 `empty_label` 属性更改此标签的文本。`empty_label` 可以是 `string`、`list` 或 `tuple`。当使用字符串时，所有选择框都会各自有一个带此标签的空选项。如果 `empty_label` 是由 3 个字符串元素组成的 `list` 或 `tuple`，各选择框会有各自的定制标签。标签应按此顺序：`('year_label', 'month_label', 'day_label')`。

```python
# A custom empty label with string
field1 = forms.DateField(widget=SelectDateWidget(empty_label="Nothing"))

# A custom empty label with tuple
field1 = forms.DateField(
    widget=SelectDateWidget(
        empty_label=("Choose Year", "Choose Month", "Choose Day"),
    ),
)
```
