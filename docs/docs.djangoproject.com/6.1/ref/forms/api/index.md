---
source_url: https://docs.djangoproject.com/en/6.1/ref/forms/api/
source_hash: sha256:fd292c32ef797769289fd802cb1a12e4f984a2506ce18aaf50c225e05d9a8de4
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 表单 API

> **关于本文档**
>
> 本文档深入介绍 Django 表单 API 的繁琐细节。你应当先阅读 [使用表单简介](../../../topics/forms/index.md)。

## 绑定与未绑定表单

一个 [`Form`](#django.forms.Form) 实例要么**绑定**到一组数据，要么是**未绑定**的。

- 如果它**绑定**到一组数据，它就能验证这些数据，并把表单渲染为 HTML，同时在 HTML 中显示这些数据。
- 如果它是**未绑定**的，它无法进行验证（因为没有任何数据可验证！），但它仍然可以把空表单渲染为 HTML。

**class Form[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/forms.py#L432)**

要创建一个未绑定的 [`Form`](#django.forms.Form) 实例，只需实例化该类：

```pycon
>>> f = ContactForm()
```

要把数据绑定到表单，请将数据作为字典传入 [`Form`](#django.forms.Form) 类构造函数的第一个参数：

```pycon
>>> data = {
...     "subject": "hello",
...     "message": "Hi there",
...     "contact_email": "foo@example.com",
...     "urgent": True,
... }
>>> f = ContactForm(data)
```

在这个字典中，键是字段名，对应 [`Form`](#django.forms.Form) 类中的属性。值是你试图验证的数据。这些值通常是字符串，但并不要求必须是字符串；你传入的数据类型取决于对应的 [`Field`](../fields/index.md#django.forms.Field)，我们马上就会看到。

**Form.is_bound**

如果你需要在运行时区分绑定和未绑定的表单实例，请检查表单 [`is_bound`](#django.forms.Form.is_bound) 属性的值：

```pycon
>>> f = ContactForm()
>>> f.is_bound
False
>>> f = ContactForm({"subject": "hello"})
>>> f.is_bound
True
```

注意，传入一个空字典会创建一个数据为空的*绑定*表单：

```pycon
>>> f = ContactForm({})
>>> f.is_bound
True
```

如果你有一个绑定的 [`Form`](#django.forms.Form) 实例，想以某种方式修改数据，或者想给一个未绑定的 [`Form`](#django.forms.Form) 实例绑定数据，请创建另一个 [`Form`](#django.forms.Form) 实例。没有办法修改 [`Form`](#django.forms.Form) 实例中的数据。一旦创建了 [`Form`](#django.forms.Form) 实例，无论它是否有数据，你都应当把它的数据视为不可变的。

## 使用表单验证数据

**Form.clean()**

当你必须为相互依赖的字段添加自定义验证时，请在你的 `Form` 上实现 `clean()` 方法。用法示例见 [清洗和验证相互依赖的字段](../validation/index.md#validating-fields-with-clean)。

**Form.is_valid()**

[`Form`](#django.forms.Form) 对象的主要任务是验证数据。对于绑定的 [`Form`](#django.forms.Form) 实例，调用 [`is_valid()`](#django.forms.Form.is_valid) 方法来运行验证，并返回一个表示数据是否有效的布尔值：

```pycon
>>> data = {
...     "subject": "hello",
...     "message": "Hi there",
...     "contact_email": "foo@example.com",
...     "urgent": True,
... }
>>> f = ContactForm(data)
>>> f.is_valid()
True
```

我们用一些无效数据来试试。在这个例子中，`subject` 是空白的（这是个错误，因为默认所有字段都是必填的），而 `contact_email` 不是有效的邮箱地址：

```pycon
>>> data = {
...     "subject": "",
...     "message": "Hi there",
...     "contact_email": "invalid email address",
...     "urgent": True,
... }
>>> f = ContactForm(data)
>>> f.is_valid()
False
```

**Form.errors**

访问 [`errors`](#django.forms.Form.errors) 属性可以获取错误消息的字典：

```pycon
>>> f.errors
{'subject': ['This field is required.'],
 'contact_email': ['Enter a valid email address.']}
```

在这个字典中，键是字段名，值是表示错误消息的字符串列表。错误消息之所以存在列表中，是因为一个字段可以有多条错误消息。

你可以在不先调用 [`is_valid()`](#django.forms.Form.is_valid) 的情况下访问 [`errors`](#django.forms.Form.errors)。表单的数据会在你第一次调用 [`is_valid()`](#django.forms.Form.is_valid) 或访问 [`errors`](#django.forms.Form.errors) 时被验证。

无论你访问 [`errors`](#django.forms.Form.errors) 或调用 [`is_valid()`](#django.forms.Form.is_valid) 多少次，验证例程都只会被调用一次。这意味着如果验证有副作用，这些副作用只会被触发一次。

**Form.errors.as_data()**

返回一个 `dict`，把字段映射到它们最初的 `ValidationError` 实例。

```pycon
>>> f.errors.as_data()
{'subject': [ValidationError(['This field is required.'])],
 'contact_email': [ValidationError(['Enter a valid email address.'])]}
```

任何时候你需要通过 `code` 来识别错误，都可以使用此方法。这可以实现诸如重写错误消息，或在视图中针对某个特定错误编写自定义逻辑之类的功能。它也可以用来以自定义格式（例如 XML）序列化错误；例如，[`as_json()`](#django.forms.Form.errors.as_json) 就依赖 `as_data()`。

之所以需要 `as_data()` 方法，是出于向后兼容的考虑。以前，一旦**渲染后**的错误消息被加入 `Form.errors` 字典，`ValidationError` 实例就丢失了。理想情况下，`Form.errors` 应当存储 `ValidationError` 实例，而带 `as_` 前缀的方法负责渲染它们，但为了不破坏那些期望在 `Form.errors` 中得到渲染后错误消息的代码，只能反过来做。

**Form.errors.as_json(*escape_html=False*)**

返回一个把错误序列化为 JSON 的字符串。

```pycon
>>> f.errors.as_json()
'{"subject": [{"message": "This field is required.", "code": "required"}],
 "contact_email": [{"message": "Enter a valid email address.", "code": "invalid"}]}'
```

默认情况下，`as_json()` 不会转义其输出。如果你把它用于诸如向表单视图发送 AJAX 请求、由客户端解释响应并把错误插入页面的场景，你要确保在客户端对结果进行转义，以避免跨站脚本攻击的可能性。你可以在 JavaScript 中用 `element.textContent = errorText` 来做到，或用 jQuery 的 `$(el).text(errorText)`（而不是它的 `.html()` 函数）。

如果出于某种原因你不想使用客户端转义，也可以设置 `escape_html=True`，错误消息会被转义，这样你就可以直接在 HTML 中使用它们。

**Form.errors.get_json_data(*escape_html=False*)**

把错误作为适合序列化为 JSON 的字典返回。[`Form.errors.as_json()`](#django.forms.Form.errors.as_json) 返回序列化后的 JSON，而此方法返回序列化之前的错误数据。

`escape_html` 参数的行为如 [`Form.errors.as_json()`](#django.forms.Form.errors.as_json) 中所述。

**Form.add_error(*field*, *error*)**

此方法允许在 `Form.clean()` 方法内部，或者完全从表单外部（例如从视图中）向特定字段添加错误。

`field` 参数是应当添加错误的字段名。如果它的值为 `None`，该错误将被视为非字段错误，就像 [`Form.non_field_errors()`](#django.forms.Form.non_field_errors) 返回的那样。

`error` 参数可以是字符串，最好是一个 `ValidationError` 实例。定义表单错误时的最佳实践见 [抛出 ValidationError](../validation/index.md#raising-validation-error)。

注意 `Form.add_error()` 会自动从 `cleaned_data` 中移除相关字段。

**Form.has_error(*field*, *code=None*)**

此方法返回一个布尔值，表示某个字段是否存在具有特定错误 `code` 的错误。如果 `code` 为 `None`，则只要该字段含有任何错误就返回 `True`。

要检查非字段错误，请把 [`NON_FIELD_ERRORS`](../../exceptions/index.md#django.core.exceptions.NON_FIELD_ERRORS) 作为 `field` 参数传入。

**Form.non_field_errors()**

此方法返回 [`Form.errors`](#django.forms.Form.errors) 中与特定字段无关的错误列表。这包括在 [`Form.clean()`](#django.forms.Form.clean) 中抛出的 `ValidationError`，以及使用 [`Form.add_error(None,
"...")`](#django.forms.Form.add_error) 添加的错误。

### 未绑定表单的行为

验证一个没有数据的表单是没有意义的，不过为了记录在案，下面是未绑定表单会发生的情况：

```pycon
>>> f = ContactForm()
>>> f.is_valid()
False
>>> f.errors
{}
```

## 表单的初始值

**Form.initial**

使用 [`initial`](#django.forms.Form.initial) 在运行时声明表单字段的初始值。例如，你可能想用当前会话的用户名填充 `username` 字段。

要做到这一点，请使用 [`Form`](#django.forms.Form) 的 [`initial`](#django.forms.Form.initial) 参数。如果给出该参数，它应当是一个把字段名映射到初始值的字典。只包含你要指定初始值的那些字段；没有必要把表单中的每个字段都列出来。例如：

```pycon
>>> f = ContactForm(initial={"subject": "Hi there!"})
```

这些值只对未绑定表单显示，如果某个值没有被提供，它们也不会被用作回退值。

如果某个 [`Field`](../fields/index.md#django.forms.Field) 定义了 [`initial`](../fields/index.md#django.forms.Field.initial)，*并且*你在实例化 `Form` 时又提供了 [`initial`](#django.forms.Form.initial)，那么后者的 `initial` 优先。在这个例子中，`initial` 既在字段层面提供，也在表单实例层面提供，后者优先：

```pycon
>>> from django import forms
>>> class CommentForm(forms.Form):
...     name = forms.CharField(initial="class")
...     url = forms.URLField()
...     comment = forms.CharField()
...
>>> f = CommentForm(initial={"name": "instance"}, auto_id=False)
>>> print(f)
<div>Name:<input type="text" name="name" value="instance" required></div>
<div>Url:<input type="url" name="url" required></div>
<div>Comment:<input type="text" name="comment" required></div>
```

**Form.get_initial_for_field(*field*, *field_name*)**

返回表单字段的初始数据。它从 [`Form.initial`](#django.forms.Form.initial) 中取数据（如果存在），否则尝试 [`Field.initial`](../fields/index.md#django.forms.Field.initial)。可调用的值会被求值。

建议使用 [`BoundField.initial`](#django.forms.BoundField.initial) 而不是 [`get_initial_for_field()`](#django.forms.Form.get_initial_for_field)，因为 `BoundField.initial` 的接口更简单。另外，与 [`get_initial_for_field()`](#django.forms.Form.get_initial_for_field) 不同，[`BoundField.initial`](#django.forms.BoundField.initial) 会缓存其值。这在处理返回值可能变化的可调用对象（例如 `datetime.now` 或 `uuid.uuid4`）时尤其有用：

```pycon
>>> import uuid
>>> class UUIDCommentForm(CommentForm):
...     identifier = forms.UUIDField(initial=uuid.uuid4)
...
>>> f = UUIDCommentForm()
>>> f.get_initial_for_field(f.fields["identifier"], "identifier")
UUID('972ca9e4-7bfe-4f5b-af7d-07b3aa306334')
>>> f.get_initial_for_field(f.fields["identifier"], "identifier")
UUID('1b411fab-844e-4dec-bd4f-e9b0495f04d0')
>>> # Using BoundField.initial, for comparison
>>> f["identifier"].initial
UUID('28a09c59-5f00-4ed9-9179-a3b074fa9c30')
>>> f["identifier"].initial
UUID('28a09c59-5f00-4ed9-9179-a3b074fa9c30')
```

## 检查表单的哪些数据发生了变化

**Form.has_changed()**

当你需要检查表单数据是否相对初始数据发生了变化时，请使用 `Form` 上的 `has_changed()` 方法。

```pycon
>>> data = {
...     "subject": "hello",
...     "message": "Hi there",
...     "contact_email": "foo@example.com",
...     "urgent": True,
... }
>>> f = ContactForm(data, initial=data)
>>> f.has_changed()
False
```

当表单被提交时，我们重建它并提供原始数据，以便进行比较：

```pycon
>>> f = ContactForm(request.POST, initial=data)
>>> f.has_changed()
True
```

如果来自 `request.POST` 的数据与 [`initial`](#django.forms.Form.initial) 中提供的不同，`has_changed()` 将为 `True`，否则为 `False`。该结果是通过对表单中的每个字段调用 [`Field.has_changed()`](../fields/index.md#django.forms.Field.has_changed) 计算出来的。

**Form.changed_data**

`changed_data` 属性返回一个字段名列表，这些字段在表单绑定数据（通常是 `request.POST`）中的值与 [`initial`](#django.forms.Form.initial) 中提供的不同。如果没有数据不同，则返回空列表。

```pycon
>>> f = ContactForm(request.POST, initial=data)
>>> f.changed_data
['subject', 'message']
```

## 从表单访问字段

**Form.fields**

你可以通过 `fields` 属性访问 [`Form`](#django.forms.Form) 实例的字段：

```pycon
>>> for row in f.fields.values():
...     print(row)
...
<django.forms.fields.CharField object at 0x7ffaac632510>
<django.forms.fields.URLField object at 0x7ffaac632f90>
<django.forms.fields.CharField object at 0x7ffaac3aa050>
>>> f.fields["name"]
<django.forms.fields.CharField object at 0x7ffaac6324d0>
```

你可以修改 [`Form`](#django.forms.Form) 实例的字段和 [`BoundField`](#django.forms.BoundField)，以改变它在表单中的呈现方式：

```pycon
>>> f.as_div().split("</div>")[0]
'<div><label for="id_subject">Subject:</label><input type="text" name="subject" maxlength="100" required id="id_subject">'
>>> f["subject"].label = "Topic"
>>> f.as_div().split("</div>")[0]
'<div><label for="id_subject">Topic:</label><input type="text" name="subject" maxlength="100" required id="id_subject">'
```

注意不要修改 `base_fields` 属性，因为这一修改会影响同一 Python 进程中后续所有 `ContactForm` 实例：

```pycon
>>> f.base_fields["subject"].label_suffix = "?"
>>> another_f = ContactForm(auto_id=False)
>>> another_f.as_div().split("</div>")[0]
'<div><label for="id_subject">Subject?</label><input type="text" name="subject" maxlength="100" required id="id_subject">'
```

## 访问“干净”数据

**Form.cleaned_data**

[`Form`](#django.forms.Form) 类中的每个字段不仅负责验证数据，还负责“清洗”数据——把它规范化为一致的格式。这是个很好的特性，因为它允许以多种方式输入某个字段的数据，而输出始终一致。

例如，[`DateField`](../fields/index.md#django.forms.DateField) 会把输入规范化为 Python 的 `datetime.date` 对象。无论你传入的是格式为 `'1994-07-15'` 的字符串、一个 `datetime.date` 对象，还是其他多种格式之一，只要有效，`DateField` 都会把它规范化为 `datetime.date` 对象。

一旦你创建了一个带有数据的 [`Form`](#django.forms.Form) 实例并对其进行了验证，就可以通过它的 `cleaned_data` 属性访问干净的数据：

```pycon
>>> data = {
...     "subject": "hello",
...     "message": "Hi there",
...     "contact_email": "foo@example.com",
...     "urgent": True,
... }
>>> f = ContactForm(data)
>>> f.is_valid()
True
>>> f.cleaned_data
{'subject': 'hello', 'message': 'Hi there', 'contact_email': 'foo@example.com', 'urgent': True}
```

注意，任何基于文本的字段——例如 `CharField` 或 `EmailField`——总是把输入清洗成字符串。我们将在本文档后面讨论其编码方面的影响。

如果你的数据*未*通过验证，`cleaned_data` 字典只包含有效的字段：

```pycon
>>> data = {
...     "subject": "",
...     "message": "Hi there",
...     "contact_email": "invalid email address",
...     "urgent": True,
... }
>>> f = ContactForm(data)
>>> f.is_valid()
False
>>> f.cleaned_data
{'message': 'Hi there', 'urgent': True}
```

`cleaned_data` 将始终*只*包含在 `Form` 中定义的字段的键，即使你在定义 `Form` 时传入了额外的数据。在这个例子中，我们向 `ContactForm` 构造函数传入了一堆额外字段，但 `cleaned_data` 只包含该表单的字段：

```pycon
>>> data = {
...     "subject": "hello",
...     "message": "Hi there",
...     "contact_email": "foo@example.com",
...     "urgent": True,
...     "extra_field_1": "foo",
...     "extra_field_2": "bar",
...     "extra_field_3": "baz",
... }
>>> f = ContactForm(data)
>>> f.is_valid()
True
>>> f.cleaned_data  # Doesn't contain extra_field_1, etc.
{'subject': 'hello', 'message': 'Hi there', 'contact_email': 'foo@example.com', 'urgent': True}
```

当 `Form` 有效时，`cleaned_data` 会包含它*所有*字段的键和值，即使数据中并未为某些可选字段提供值。在这个例子中，数据字典没有为 `nickname` 字段提供值，但 `cleaned_data` 中包含它，其值为空：

```pycon
>>> from django import forms
>>> class OptionalPersonForm(forms.Form):
...     first_name = forms.CharField()
...     last_name = forms.CharField()
...     nickname = forms.CharField(required=False)
...
>>> data = {"first_name": "John", "last_name": "Lennon"}
>>> f = OptionalPersonForm(data)
>>> f.is_valid()
True
>>> f.cleaned_data
{'first_name': 'John', 'last_name': 'Lennon', 'nickname': ''}
```

在上面的例子中，`nickname` 的 `cleaned_data` 值被设为空字符串，因为 `nickname` 是 `CharField`，而 `CharField` 把空值当作空字符串。每种字段类型都知道自己的“空值”是什么——例如对 `DateField` 来说，它是 `None` 而不是空字符串。关于各字段在此情形下行为的完整细节，请参阅下文 [内置字段类](../fields/index.md#built-in-fields) 一节中每个字段的“空值”说明。

你可以编写代码来为特定表单字段（基于它们的名称）或整个表单（考虑各种字段的组合）执行验证。关于这方面的更多信息见 [表单与字段验证](../validation/index.md)。

## 以 HTML 输出表单

`Form` 对象的第二个任务是把自己渲染为 HTML。要做到这一点，对它执行 `print`：

```pycon
>>> f = ContactForm()
>>> print(f)
<div><label for="id_subject">Subject:</label><input type="text" name="subject" maxlength="100" required id="id_subject"></div>
<div><label for="id_message">Message:</label><textarea name="message" cols="40" rows="10" required id="id_message"></textarea></div>
<div><label for="id_contact_email">Contact email:</label><input type="email" name="contact_email" maxlength="320" required id="id_contact_email"></div>
<div><label for="id_urgent">Urgent:</label><input type="checkbox" name="urgent" id="id_urgent"></div>
```

如果表单绑定了数据，HTML 输出会以适当的方式包含这些数据。例如，如果某个字段用 `<input type="text">` 表示，数据就会出现在 `value` 属性中。如果某个字段用 `<input type="checkbox">` 表示，那么该 HTML 会在适当时包含 `checked`：

```pycon
>>> data = {
...     "subject": "hello",
...     "message": "Hi there",
...     "contact_email": "foo@example.com",
...     "urgent": True,
... }
>>> f = ContactForm(data)
>>> print(f)
<div><label for="id_subject">Subject:</label><input type="text" name="subject" value="hello" maxlength="100" required id="id_subject"></div>
<div><label for="id_message">Message:</label><textarea name="message" cols="40" rows="10" required id="id_message">Hi there</textarea></div>
<div><label for="id_contact_email">Contact email:</label><input type="email" name="contact_email" value="foo@example.com" maxlength="320" required id="id_contact_email"></div>
<div><label for="id_urgent">Urgent:</label><input type="checkbox" name="urgent" id="id_urgent" checked></div>
```

这个默认输出会用 `<div>` 包裹每个字段。注意以下几点：

- 为了灵活性，输出*不*包含 `<form>` 和 `</form>` 标签，也不包含 `<input type="submit">` 标签。这需要你来做。
- 每种字段类型都有默认的 HTML 表示形式。`CharField` 用 `<input type="text">` 表示，`EmailField` 用 `<input type="email">` 表示。`BooleanField(null=False)` 用 `<input type="checkbox">` 表示。注意这些只是合理的默认值；你可以通过组件为给定字段指定使用哪种 HTML，我们很快会解释。
- 每个标签的 HTML `name` 直接取自它在 `ContactForm` 类中的属性名。
- 每个字段的文本标签——例如 `'Subject:'`、`'Message:'` 和 `'Contact email:'`——是由字段名生成的，生成方式是把所有下划线转换为空格并把首字母大写。再次注意，这些只是合理的默认值；你也可以手动指定标签。
- 每个文本标签都被 HTML `<label>` 标签包围，该标签通过 `id` 指向相应的表单字段。而 `id` 则是通过在字段名前加上 `'id_'` 生成的。按照最佳实践，`id` 属性和 `<label>` 标签默认包含在输出中，但你可以改变这一行为。
- 输出使用 HTML5 语法，面向 `<!DOCTYPE html>`。例如，它使用 `checked` 这样的布尔属性，而不是 XHTML 风格的 `checked='checked'`。

尽管 `print` 表单时 `<div>` 输出是默认的输出风格，你仍可以通过使用自己的表单模板来自定义输出，该模板可以在整个站点、按表单或按实例设置。见 [可复用的表单模板](../../../topics/forms/index.md#reusable-form-templates)。

### 默认渲染

`print` 表单时的默认渲染使用下列方法和属性。

#### `template_name`

**Form.template_name**

表单被转换为字符串时（例如通过 `print(form)` 或在模板中通过 `{{ form }}`）所渲染的模板名称。

默认情况下，这是一个返回渲染器 [`form_template_name`](../renderers/index.md#django.forms.renderers.BaseRenderer.form_template_name) 值的属性。你可以把它设为字符串形式的模板名，以便为某个特定的表单类覆盖该值。

#### `render()`

**Form.render(*template_name=None*, *context=None*, *renderer=None*)**

渲染方法由 `__str__` 以及 [`Form.as_div()`](#django.forms.Form.as_div)、[`Form.as_table()`](#django.forms.Form.as_table)、[`Form.as_p()`](#django.forms.Form.as_p) 和 [`Form.as_ul()`](#django.forms.Form.as_ul) 方法调用。所有参数都是可选的，默认值为：

- `template_name`：[`Form.template_name`](#django.forms.Form.template_name)
- `context`：[`Form.get_context()`](#django.forms.Form.get_context) 返回的值
- `renderer`：[`Form.default_renderer`](#django.forms.Form.default_renderer) 返回的值

通过传入 `template_name`，你可以只为单次调用自定义所使用的模板。

#### `get_context()`

**Form.get_context()**

返回用于渲染表单的模板上下文。

可用的上下文有：

- `form`：绑定的表单。
- `fields`：所有绑定的字段，但不包括隐藏字段。
- `hidden_fields`：所有绑定的隐藏字段。
- `errors`：所有与字段无关或与隐藏字段相关的表单错误。

#### `template_name_label`

**Form.template_name_label**

用于渲染字段 `<label>` 的模板，在调用 [`BoundField.label_tag()`](#django.forms.BoundField.label_tag)/[`legend_tag()`](#django.forms.BoundField.legend_tag) 时使用。可以通过覆盖此属性按表单更改，或者更一般地通过覆盖默认模板来更改，另见 [覆盖内置的表单模板](../renderers/index.md#overriding-built-in-form-templates)。

### 输出风格

改变表单输出风格的推荐做法是设置自定义表单模板，可以在整个站点、按表单或按实例设置。示例见 [可复用的表单模板](../../../topics/forms/index.md#reusable-form-templates)。

下列辅助函数是为向后兼容而提供的，它们是 [`Form.render()`](#django.forms.Form.render) 的代理，会传入特定的 `template_name` 值。

> **注意**
>
> 在框架提供的模板和输出风格中，默认的 `as_div()` 比 `as_p()`、`as_table()` 和 `as_ul()` 版本更值得推荐，因为该模板实现了 `<fieldset>` 和 `<legend>` 来对相关输入进行分组，对屏幕阅读器用户来说更容易导航。

每个辅助函数都把一个表单方法与一个给出相应模板名的属性配对。

#### `as_div()`

**Form.template_name_div**

`as_div()` 使用的模板。默认：`'django/forms/div.html'`。

**Form.as_div()**

`as_div()` 把表单渲染为一系列 `<div>` 元素，每个 `<div>` 包含一个字段，例如：

```pycon
>>> f = ContactForm()
>>> f.as_div()
```

…… 生成的 HTML 如下：

```html
<div>
<label for="id_subject">Subject:</label>
<input type="text" name="subject" maxlength="100" required id="id_subject">
</div>
<div>
<label for="id_message">Message:</label>
<textarea name="message" cols="40" rows="10" required id="id_message"></textarea>
</div>
<div>
<label for="id_contact_email">Contact email:</label>
<input type="email" name="contact_email" required id="id_contact_email">
</div>
<div>
<label for="id_urgent">Urgent:</label>
<input type="checkbox" name="urgent" id="id_urgent">
</div>
```

#### `as_p()`

**Form.template_name_p**

`as_p()` 使用的模板。默认：`'django/forms/p.html'`。

**Form.as_p()**

`as_p()` 把表单渲染为一系列 `<p>` 标签，每个 `<p>` 包含一个字段：

```pycon
>>> f = ContactForm()
>>> f.as_p()
```

…… 生成的 HTML 如下：

```html
<p><label for="id_subject">Subject:</label> <input type="text" name="subject" maxlength="100" required id="id_subject"></p>
<p><label for="id_message">Message:</label> <textarea name="message" cols="40" rows="10" required id="id_message"></textarea></p>
<p><label for="id_contact_email">Contact email:</label> <input type="email" name="contact_email" maxlength="320" required id="id_contact_email"></p>
<p><label for="id_urgent">Urgent:</label> <input type="checkbox" name="urgent" id="id_urgent"></p>
```

#### `as_ul()`

**Form.template_name_ul**

`as_ul()` 使用的模板。默认：`'django/forms/ul.html'`。

**Form.as_ul()**

`as_ul()` 把表单渲染为一系列 `<li>` 标签，每个 `<li>` 包含一个字段。它*不*包含 `<ul>` 或 `</ul>`，这样你就能为灵活性在 `<ul>` 上指定任意 HTML 属性：

```pycon
>>> f = ContactForm()
>>> f.as_ul()
```

…… 生成的 HTML 如下：

```html
<li><label for="id_subject">Subject:</label> <input type="text" name="subject" maxlength="100" required id="id_subject"></li>
<li><label for="id_message">Message:</label> <textarea name="message" cols="40" rows="10" required id="id_message"></textarea></li>
<li><label for="id_contact_email">Contact email:</label> <input type="email" name="contact_email" maxlength="320" required id="id_contact_email"></li>
<li><label for="id_urgent">Urgent:</label> <input type="checkbox" name="urgent" id="id_urgent"></li>
```

#### `as_table()`

**Form.template_name_table**

`as_table()` 使用的模板。默认：`'django/forms/table.html'`。

**Form.as_table()**

`as_table()` 把表单渲染为 HTML `<table>`：

```pycon
>>> f = ContactForm()
>>> f.as_table()
```

…… 生成的 HTML 如下：

```html
<tr><th><label for="id_subject">Subject:</label></th><td><input type="text" name="subject" maxlength="100" required id="id_subject"></td></tr>
<tr><th><label for="id_message">Message:</label></th><td><textarea name="message" cols="40" rows="10" required id="id_message"></textarea></td></tr>
<tr><th><label for="id_contact_email">Contact email:</label></th><td><input type="email" name="contact_email" maxlength="320" required id="id_contact_email"></td></tr>
<tr><th><label for="id_urgent">Urgent:</label></th><td><input type="checkbox" name="urgent" id="id_urgent"></td></tr>
```

### 为必填或出错的表单行设置样式

**Form.error_css_class**

**Form.required_css_class**

为必填或出错的表单行和字段设置样式是很常见的做法。例如，你可能想用粗体显示必填的表单行，并用红色突出显示错误。

[`Form`](#django.forms.Form) 类有几个钩子可用于给必填行或出错行添加 `class` 属性：设置 [`Form.error_css_class`](#django.forms.Form.error_css_class) 和/或 [`Form.required_css_class`](#django.forms.Form.required_css_class) 属性：

```python
from django import forms

class ContactForm(forms.Form):
    error_css_class = "error"
    required_css_class = "required"

    # ... and the rest of your fields here
```

完成之后，各行会按需获得 `"error"` 和/或 `"required"` 类。HTML 看起来大致如下：

```pycon
>>> f = ContactForm(data)
>>> print(f)
<div class="required"><label for="id_subject" class="required">Subject:</label> ...
<div class="required"><label for="id_message" class="required">Message:</label> ...
<div class="required"><label for="id_contact_email" class="required">Contact email:</label> ...
<div><label for="id_urgent">Urgent:</label> ...
>>> f["subject"].label_tag()
<label class="required" for="id_subject">Subject:</label>
>>> f["subject"].legend_tag()
<legend class="required" for="id_subject">Subject:</legend>
>>> f["subject"].label_tag(attrs={"class": "foo"})
<label for="id_subject" class="foo required">Subject:</label>
>>> f["subject"].legend_tag(attrs={"class": "foo"})
<legend for="id_subject" class="foo required">Subject:</legend>
```

你还可以通过使用 [自定义 BoundField](#custom-boundfield) 进一步修改表单行的渲染。

### 配置表单元素的 HTML `id` 属性和 `<label>` 标签

**Form.auto_id**

默认情况下，表单渲染方法会包含：

- 表单元素上的 HTML `id` 属性。
- 标签周围对应的 `<label>` 标签。HTML `<label>` 标签指明哪段标签文本与哪个表单元素关联。这一小小的增强使表单更易于使用，也更便于辅助设备访问。使用 `<label>` 标签始终是个好主意。

`id` 属性值是通过在表单字段名前加上 `id_` 生成的。不过，如果你想改变 `id` 的约定，或者完全移除 HTML `id` 属性和 `<label>` 标签，这一行为是可以配置的。

使用 `Form` 构造函数的 `auto_id` 参数来控制 `id` 和标签的行为。该参数必须是 `True`、`False` 或一个字符串。

如果 `auto_id` 为 `False`，则表单输出既不包含 `<label>` 标签，也不包含 `id` 属性：

```pycon
>>> f = ContactForm(auto_id=False)
>>> print(f)
<div>Subject:<input type="text" name="subject" maxlength="100" required></div>
<div>Message:<textarea name="message" cols="40" rows="10" required></textarea></div>
<div>Contact email:<input type="email" name="contact_email" required></div>
<div>Urgent:<input type="checkbox" name="urgent"></div>
```

如果 `auto_id` 设为 `True`，则表单输出*会*包含 `<label>` 标签，并把字段名用作每个表单字段的 `id`：

```pycon
>>> f = ContactForm(auto_id=True)
>>> print(f)
<div><label for="subject">Subject:</label><input type="text" name="subject" maxlength="100" required id="subject"></div>
<div><label for="message">Message:</label><textarea name="message" cols="40" rows="10" required id="message"></textarea></div>
<div><label for="contact_email">Contact email:</label><input type="email" name="contact_email" required id="contact_email"></div>
<div><label for="urgent">Urgent:</label><input type="checkbox" name="urgent" id="urgent"></div>
```

如果 `auto_id` 设为一个包含格式字符 `'%s'` 的字符串，则表单输出会包含 `<label>` 标签，并基于该格式字符串生成 `id` 属性。例如，对于格式字符串 `'field_%s'`，名为 `subject` 的字段会得到 `id` 值 `'field_subject'`。继续我们的示例：

```pycon
>>> f = ContactForm(auto_id="id_for_%s")
>>> print(f)
<div><label for="id_for_subject">Subject:</label><input type="text" name="subject" maxlength="100" required id="id_for_subject"></div>
<div><label for="id_for_message">Message:</label><textarea name="message" cols="40" rows="10" required id="id_for_message"></textarea></div>
<div><label for="id_for_contact_email">Contact email:</label><input type="email" name="contact_email" required id="id_for_contact_email"></div>
<div><label for="id_for_urgent">Urgent:</label><input type="checkbox" name="urgent" id="id_for_urgent"></div>
```

如果 `auto_id` 设为任何其他真值——例如一个不包含 `%s` 的字符串——那么库会视 `auto_id` 为 `True`。

默认情况下，`auto_id` 设为字符串 `'id_%s'`。

**Form.label_suffix**

一个可翻译的字符串（在英文中默认是冒号（`:`）），在渲染表单时会被追加到任何标签名之后。

可以用 `label_suffix` 参数来自定义该字符，或完全省略它：

```pycon
>>> f = ContactForm(auto_id="id_for_%s", label_suffix="")
>>> print(f)
<div><label for="id_for_subject">Subject</label><input type="text" name="subject" maxlength="100" required id="id_for_subject"></div>
<div><label for="id_for_message">Message</label><textarea name="message" cols="40" rows="10" required id="id_for_message"></textarea></div>
<div><label for="id_for_contact_email">Contact email</label><input type="email" name="contact_email" required id="id_for_contact_email"></div>
<div><label for="id_for_urgent">Urgent</label><input type="checkbox" name="urgent" id="id_for_urgent"></div>
>>> f = ContactForm(auto_id="id_for_%s", label_suffix=" ->")
>>> print(f)
<div><label for="id_for_subject">Subject -&gt;</label><input type="text" name="subject" maxlength="100" required id="id_for_subject"></div>
<div><label for="id_for_message">Message -&gt;</label><textarea name="message" cols="40" rows="10" required id="id_for_message"></textarea></div>
<div><label for="id_for_contact_email">Contact email -&gt;</label><input type="email" name="contact_email" required id="id_for_contact_email"></div>
<div><label for="id_for_urgent">Urgent -&gt;</label><input type="checkbox" name="urgent" id="id_for_urgent"></div>
```

注意，只有当标签的最后一个字符不是标点字符（在英文中即 `.`、`!`、`?` 或 `:`）时，才会添加标签后缀。

字段也可以定义自己的 [`label_suffix`](../fields/index.md#django.forms.Field.label_suffix)。它会优先于 [`Form.label_suffix`](#django.forms.Form.label_suffix)。后缀也可以在运行时通过 [`label_tag()`](#django.forms.BoundField.label_tag)/ [`legend_tag()`](#django.forms.BoundField.legend_tag) 的 `label_suffix` 参数覆盖。

**Form.use_required_attribute**

当设为 `True`（默认值）时，必填的表单字段会带有 `required` HTML 属性。

[表单集](../../../topics/forms/formsets/index.md) 会用 `use_required_attribute=False` 实例化表单，以避免在表单集中添加和删除表单时出现不正确的浏览器验证。

### 配置表单组件的渲染

**Form.default_renderer**

指定用于该表单的 [渲染器](../renderers/index.md)。默认值为 `None`，表示使用由 [`FORM_RENDERER`](../../settings/index.md#std-setting-FORM_RENDERER) 配置指定的默认渲染器。

你可以在声明表单时把它设为类属性，或者使用 `Form.__init__()` 的 `renderer` 参数。例如：

```python
from django import forms

class MyForm(forms.Form):
    default_renderer = MyRenderer()
```

或者：

```python
form = MyForm(renderer=MyRenderer())
```

### 关于字段顺序的说明

在 `as_p()`、`as_ul()` 和 `as_table()` 快捷方式中，字段按你在表单类中定义它们的顺序显示。例如，在 `ContactForm` 示例中，字段的定义顺序是 `subject`、`message`、`contact_email`、`urgent`。要重排 HTML 输出，请改变这些字段在类中列出的顺序。

还有其他几种方式来自定义顺序：

**Form.field_order**

默认情况下 `Form.field_order=None`，这会保留你在表单类中定义字段的顺序。如果 `field_order` 是字段名列表，字段会按该列表指定的顺序排列，其余字段按默认顺序追加在后面。列表中未知的字段名会被忽略。这样一来，就可以通过在子类中把某个字段设为 `None` 来禁用它，而无需重新定义顺序。

你也可以使用 [`Form`](#django.forms.Form) 的 `Form.field_order` 参数来覆盖字段顺序。如果某个 [`Form`](#django.forms.Form) 定义了 [`field_order`](#django.forms.Form.field_order)，*并且*你在实例化该 `Form` 时又包含了 `field_order`，那么后者的 `field_order` 优先。

**Form.order_fields(*field_order*)**

你可以随时使用 `order_fields()` 并传入字段名列表（如同 [`field_order`](#django.forms.Form.field_order)）来重新排列字段。

### 错误的显示方式

如果渲染一个绑定的 `Form` 对象，渲染这一动作会在表单尚未验证时自动运行其验证，并且 HTML 输出会把验证错误以 `<ul class="errorlist">` 的形式包含进去。

下面的代码：

```pycon
>>> data = {
...     "subject": "",
...     "message": "Hi there",
...     "contact_email": "invalid email address",
...     "urgent": True,
... }
>>> ContactForm(data).as_div()
```

…… 生成的 HTML 如下：

```html
<div>
  <label for="id_subject">Subject:</label>
  <ul class="errorlist" id="id_subject_error"><li>This field is required.</li></ul>
  <input type="text" name="subject" maxlength="100" required aria-invalid="true" aria-describedby="id_subject_error" id="id_subject">
</div>
<div>
  <label for="id_message">Message:</label>
  <textarea name="message" cols="40" rows="10" required id="id_message">Hi there</textarea>
</div>
<div>
  <label for="id_contact_email">Contact email:</label>
  <ul class="errorlist" id="id_contact_email_error"><li>Enter a valid email address.</li></ul>
  <input type="email" name="contact_email" value="invalid email address" maxlength="320" required aria-invalid="true" aria-describedby="id_contact_email_error" id="id_contact_email">
</div>
<div>
    <label for="id_urgent">Urgent:</label>
    <input type="checkbox" name="urgent" id="id_urgent" checked>
</div>
```

当字段有 `auto_id` 且未提供自定义的 `aria-describedby` 时，Django 的默认表单模板会使用 `aria-describedby` HTML 属性把验证错误与对应的输入关联起来。如果在定义组件时设置了自定义的 `aria-describedby`，它将覆盖默认值。

如果组件渲染在 `<fieldset>` 中，则 `aria-describedby` 会被添加到该元素上，否则会被添加到组件的 HTML 元素（例如 `<input>`）上。

### 自定义错误列表格式

**class ErrorList(*initlist=None*, *error_class=None*, *renderer=None*, *field_id=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/utils.py#L141)**

默认情况下，表单使用 `django.forms.utils.ErrorList` 来格式化验证错误。`ErrorList` 是一个类似列表的对象，其中 `initlist` 是错误列表。此外，此类还有下列属性和方法。

**error_class**

渲染错误列表时使用的 CSS 类。提供的任何类都会被添加到默认的 `errorlist` 类上。

**renderer**

指定用于 `ErrorList` 的 [渲染器](../renderers/index.md)。默认值为 `None`，表示使用由 [`FORM_RENDERER`](../../settings/index.md#std-setting-FORM_RENDERER) 配置指定的默认渲染器。

**field_id**

与这些错误相关的字段的 `id`。这允许在错误模板中添加 HTML `id` 属性，有助于把错误与字段关联起来。默认模板使用格式 `id="{{ field_id }}_error"`，其值由 [`Form.add_error()`](#django.forms.Form.add_error) 使用字段的 [`auto_id`](#django.forms.BoundField.auto_id) 提供。

**template_name**

调用 `__str__` 或 [`render()`](#django.forms.ErrorList.render) 时使用的模板名称。默认是 `'django/forms/errors/list/default.html'`，它是 `'ul.html'` 模板的代理。

**template_name_text**

调用 [`as_text()`](#django.forms.ErrorList.as_text) 时使用的模板名称。默认是 `'django/forms/errors/list/text.html'`。此模板把错误渲染为一组项目符号列表。

**template_name_ul**

调用 [`as_ul()`](#django.forms.ErrorList.as_ul) 时使用的模板名称。默认是 `'django/forms/errors/list/ul.html'`。此模板把错误渲染在 `<li>` 标签中，外层用 `<ul>` 包裹，CSS 类由 [`error_class`](#django.forms.ErrorList.error_class) 定义。

**get_context()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/utils.py#L181)**

返回在模板中渲染错误所用的上下文。

可用的上下文有：

- `errors` ：错误列表。
- `error_class` ：CSS 类字符串。

**render(*template_name=None*, *context=None*, *renderer=None*)**

渲染方法由 `__str__` 以及 [`as_ul()`](#django.forms.ErrorList.as_ul) 方法调用。

所有参数都是可选的，默认值为：

- `template_name`：[`template_name`](#django.forms.ErrorList.template_name) 返回的值
- `context`：[`get_context()`](#django.forms.ErrorList.get_context) 返回的值
- `renderer`：[`renderer`](#django.forms.ErrorList.renderer) 返回的值

**as_text()**

使用 [`template_name_text`](#django.forms.ErrorList.template_name_text) 定义的模板渲染错误列表。

**as_ul()**

使用 [`template_name_ul`](#django.forms.ErrorList.template_name_ul) 定义的模板渲染错误列表。

如果你想自定义错误的渲染方式，可以通过覆盖 [`template_name`](#django.forms.ErrorList.template_name) 属性来实现，或者更一般地通过覆盖默认模板来实现，另见 [覆盖内置的表单模板](../renderers/index.md#overriding-built-in-form-templates)。

## 更细粒度的输出

`as_p()`、`as_ul()` 和 `as_table()` 方法只是快捷方式——它们并不是显示表单对象的唯一方式。

**class BoundField[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/boundfield.py#L13)**

用于显示 [`Form`](#django.forms.Form) 实例中单个字段的 HTML 或访问其属性。

此对象的 `__str__()` 方法会显示该字段的 HTML。

你可以使用 [`Form.bound_field_class`](#django.forms.Form.bound_field_class) 和 [`Field.bound_field_class`](../fields/index.md#django.forms.Field.bound_field_class) 分别按表单或按字段指定不同的 `BoundField` 类。

覆盖 `BoundField` 的示例见 [自定义 BoundField](#custom-boundfield)。

要获取单个 `BoundField`，请在表单上使用字典查找语法，以字段名作为键：

```pycon
>>> form = ContactForm()
>>> print(form["subject"])
<input type="text" name="subject" maxlength="100" required id="id_subject">
```

要获取所有 `BoundField` 对象，请迭代表单：

```pycon
>>> form = ContactForm()
>>> for boundfield in form:
...     print(boundfield)
...
<input type="text" name="subject" maxlength="100" required id="id_subject">
<textarea name="message" cols="40" rows="10" required id="id_message"></textarea>
<input type="email" name="contact_email" maxlength="320" required id="id_contact_email">
<input type="checkbox" name="urgent" id="id_urgent">
```

特定字段的输出会遵循表单对象的 `auto_id` 设置：

```pycon
>>> f = ContactForm(auto_id=False)
>>> print(f["message"])
<textarea name="message" cols="40" rows="10" required></textarea>
>>> f = ContactForm(auto_id="id_%s")
>>> print(f["message"])
<textarea name="message" cols="40" rows="10" required id="id_message"></textarea>
```

### `BoundField` 的属性

**BoundField.aria_describedby[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/boundfield.py#L305)**

返回一个 `aria-describedby` 引用，用于把字段与其帮助文本和错误关联起来。如果在 [`Widget.attrs`](../widgets/index.md#django.forms.Widget.attrs) 中设置了 `aria-describedby`，则返回 `None`，以便在渲染表单时保留用户定义的属性。

**BoundField.auto_id[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/boundfield.py#L243)**

此 `BoundField` 的 HTML ID 属性。如果 [`Form.auto_id`](#django.forms.Form.auto_id) 为 `False`，则返回空字符串。

**BoundField.data[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/boundfield.py#L134)**

此属性返回由组件的 [`value_from_datadict()`](../widgets/index.md#django.forms.Widget.value_from_datadict) 方法为此 [`BoundField`](#django.forms.BoundField) 提取的数据，如果没有给出则返回 `None`：

```pycon
>>> unbound_form = ContactForm()
>>> print(unbound_form["subject"].data)
None
>>> bound_form = ContactForm(data={"subject": "My Subject"})
>>> print(bound_form["subject"].data)
My Subject
```

**BoundField.errors[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/boundfield.py#L70)**

一个[类似列表的对象](#ref-forms-error-list-format)，在打印时显示为 HTML `<ul class="errorlist">`：

```pycon
>>> data = {"subject": "hi", "message": "", "contact_email": "", "urgent": ""}
>>> f = ContactForm(data, auto_id=False)
>>> print(f["message"])
<input type="text" name="message" required aria-invalid="true">
>>> f["message"].errors
['This field is required.']
>>> print(f["message"].errors)
<ul class="errorlist"><li>This field is required.</li></ul>
>>> f["subject"].errors
[]
>>> print(f["subject"].errors)

>>> str(f["subject"].errors)
''
```

渲染带错误的字段时，该字段的组件上会被设置 `aria-invalid="true"`，以向屏幕阅读器用户表明存在错误。

**BoundField.field**

此 [`BoundField`](#django.forms.BoundField) 所包装的、来自表单类的表单 [`Field`](../fields/index.md#django.forms.Field) 实例。

**BoundField.form**

此 [`BoundField`](#django.forms.BoundField) 所绑定的 [`Form`](#django.forms.Form) 实例。

**BoundField.help_text**

该字段的 [`help_text`](../fields/index.md#django.forms.Field.help_text)。

**BoundField.html_name**

将在组件的 HTML `name` 属性中使用的名称。它会考虑表单的 [`prefix`](#django.forms.Form.prefix)。

**BoundField.id_for_label[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/boundfield.py#L257)**

使用此属性来渲染该字段的 ID。例如，如果你在模板中手动构建 `<label>`（尽管 [`label_tag()`](#django.forms.BoundField.label_tag)/[`legend_tag()`](#django.forms.BoundField.legend_tag) 会为你做这件事）：

```html+django
<label for="{{ form.my_field.id_for_label }}">...</label>{{ my_field }}
```

默认情况下，这会是字段名加上 `id_` 前缀（上面的例子中即为 ”`id_my_field`”）。你可以通过在字段的组件上设置 [`attrs`](../widgets/index.md#django.forms.Widget.attrs) 来修改 ID。例如，像下面这样声明一个字段：

```python
my_field = forms.CharField(widget=forms.TextInput(attrs={"id": "myFIELD"}))
```

并使用上面的模板，会渲染出类似这样的结果：

```html
<label for="myFIELD">...</label><input id="myFIELD" type="text" name="my_field" required>
```

**BoundField.initial[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/boundfield.py#L268)**

使用 [`BoundField.initial`](#django.forms.BoundField.initial) 获取表单字段的初始数据。它从 [`Form.initial`](#django.forms.Form.initial) 中取数据（如果存在），否则尝试 [`Field.initial`](../fields/index.md#django.forms.Field.initial)。可调用的值会被求值。更多示例见 [表单的初始值](#ref-forms-initial-form-values)。

[`BoundField.initial`](#django.forms.BoundField.initial) 会缓存其返回值，这在处理返回值可能变化的可调用对象（例如 `datetime.now` 或 `uuid.uuid4`）时尤其有用：

```pycon
>>> from datetime import datetime
>>> class DatedCommentForm(CommentForm):
...     created = forms.DateTimeField(initial=datetime.now)
...
>>> f = DatedCommentForm()
>>> f["created"].initial
datetime.datetime(2021, 7, 27, 9, 5, 54)
>>> f["created"].initial
datetime.datetime(2021, 7, 27, 9, 5, 54)
```

推荐使用 [`BoundField.initial`](#django.forms.BoundField.initial) 而不是 [`get_initial_for_field()`](#django.forms.Form.get_initial_for_field)。

**BoundField.is_hidden[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/boundfield.py#L238)**

如果此 [`BoundField`](#django.forms.BoundField) 的组件是隐藏的，则返回 `True`。

**BoundField.label**

该字段的 [`label`](../fields/index.md#django.forms.Field.label)。它用于 [`label_tag()`](#django.forms.BoundField.label_tag)/[`legend_tag()`](#django.forms.BoundField.legend_tag)。

**BoundField.name**

此字段在表单中的名称：

```pycon
>>> f = ContactForm()
>>> print(f["subject"].name)
subject
>>> print(f["message"].name)
message
```

**BoundField.template_name[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/boundfield.py#L79)**

用 [`BoundField.as_field_group()`](#django.forms.BoundField.as_field_group) 渲染的模板名称。

一个属性，如果设置了 [`template_name`](../fields/index.md#django.forms.Field.template_name) 则返回其值，否则返回 [`field_template_name`](../renderers/index.md#django.forms.renderers.BaseRenderer.field_template_name)。

**BoundField.use_fieldset[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/boundfield.py#L324)**

返回此 BoundField 组件的 `use_fieldset` 属性的值。

**BoundField.widget_type[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/boundfield.py#L318)**

返回所包装字段的组件类名的小写形式，并去掉末尾的 `input` 或 `widget`。这在构建布局取决于组件类型的表单时可能有用。例如：

```html+django
{% for field in form %}
    {% if field.widget_type == 'checkbox' %}
        # render one way
    {% else %}
        # render another way
    {% endif %}
{% endfor %}
```

### `BoundField` 的方法

**BoundField.as_field_group()**

使用 [`BoundField.render()`](#django.forms.BoundField.render) 以默认值渲染该字段，这会渲染 `BoundField`，包括其标签、帮助文本和错误，使用模板的 [`template_name`](../fields/index.md#django.forms.Field.template_name)（如果设置了），否则使用 [`field_template_name`](../renderers/index.md#django.forms.renderers.BaseRenderer.field_template_name)

**BoundField.as_hidden(*attrs=None*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/boundfield.py#L126)**

返回一段 HTML 字符串，把它表示为 `<input type="hidden">`。

`**kwargs` 会被传给 [`as_widget()`](#django.forms.BoundField.as_widget)。

此方法主要供内部使用。你应当改用组件。

**BoundField.as_widget(*widget=None*, *attrs=None*, *only_initial=False*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/boundfield.py#L85)**

通过渲染传入的组件来渲染该字段，并添加作为 `attrs` 传入的任何 HTML 属性。如果没有指定组件，则使用该字段的默认组件。

`only_initial` 供 Django 内部使用，不应显式设置。

**BoundField.css_classes(*extra_classes=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/boundfield.py#L224)**

当你使用 Django 的渲染快捷方式时，会使用 CSS 类来表示必填的表单字段或含有错误的字段。如果你手动渲染表单，可以使用 `css_classes` 方法访问这些 CSS 类：

```pycon
>>> f = ContactForm(data={"message": ""})
>>> f["message"].css_classes()
'required'
```

如果你想在可能需要的 error 和 required 类之外再提供一些额外的类，可以把这些类作为参数传入：

```pycon
>>> f = ContactForm(data={"message": ""})
>>> f["message"].css_classes("foo bar")
'foo bar required'
```

**BoundField.get_context()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/boundfield.py#L82)**

返回用于渲染该字段的模板上下文。可用的上下文是 `field`，即绑定字段的实例。

**BoundField.label_tag(*contents=None*, *attrs=None*, *label_suffix=None*, *tag=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/boundfield.py#L167)**

使用 [`Form.template_name_label`](#django.forms.Form.template_name_label) 指定的模板为表单字段渲染一个标签标签。

可用的上下文有：

- `field`：此 [`BoundField`](#django.forms.BoundField) 实例。
- `contents`：默认是 [`BoundField.label`](#django.forms.BoundField.label) 与 [`Form.label_suffix`](#django.forms.Form.label_suffix)（或 [`Field.label_suffix`](../fields/index.md#django.forms.Field.label_suffix)，如果设置了）拼接成的字符串。这可以通过 `contents` 和 `label_suffix` 参数覆盖。
- `attrs`：一个包含 `for`、[`Form.required_css_class`](#django.forms.Form.required_css_class) 和 `id` 的 `dict`。`id` 由字段的组件 `attrs` 或 [`BoundField.auto_id`](#django.forms.BoundField.auto_id) 生成。可以通过 `attrs` 参数提供额外属性。
- `use_tag`：一个布尔值，如果标签有 `id` 则为 `True`。如果为 `False`，默认模板会省略 `tag`。
- `tag`：可选字符串，用于自定义标签，默认为 `label`。

> **提示**
>
> 在你的模板中，`field` 是 `BoundField` 的实例。因此 `field.field` 访问的是 [`BoundField.field`](#django.forms.BoundField.field)，也就是你声明的字段，例如 `forms.CharField`。

要单独渲染表单字段的标签标签，可以调用它的 `label_tag()` 方法：

```pycon
>>> f = ContactForm(data={"message": ""})
>>> print(f["message"].label_tag())
<label for="id_message">Message:</label>
```

如果你想自定义渲染，可以通过覆盖 [`Form.template_name_label`](#django.forms.Form.template_name_label) 属性来实现，或者更一般地通过覆盖默认模板来实现，另见 [覆盖内置的表单模板](../renderers/index.md#overriding-built-in-form-templates)。

**BoundField.legend_tag(*contents=None*, *attrs=None*, *label_suffix=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/boundfield.py#L212)**

以 `tag='legend'` 调用 [`label_tag()`](#django.forms.BoundField.label_tag)，用 `<legend>` 标签渲染标签。在渲染单选按钮组和复选框组件时，`<legend>` 可能比 `<label>` 更合适，此时这会很有用。

**BoundField.render(*template_name=None*, *context=None*, *renderer=None*)**

渲染方法由 `as_field_group` 调用。所有参数都是可选的，默认值为：

- `template_name`：[`BoundField.template_name`](#django.forms.BoundField.template_name)
- `context`：[`BoundField.get_context()`](#django.forms.BoundField.get_context) 返回的值
- `renderer`：[`Form.default_renderer`](#django.forms.Form.default_renderer) 返回的值

通过传入 `template_name`，你可以只为单次调用自定义所使用的模板。

**BoundField.value()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/boundfield.py#L140)**

使用此方法渲染该字段的原始值，就像 `Widget` 渲染它那样：

```pycon
>>> initial = {"subject": "welcome"}
>>> unbound_form = ContactForm(initial=initial)
>>> bound_form = ContactForm(data={"subject": "hi"}, initial=initial)
>>> print(unbound_form["subject"].value())
welcome
>>> print(bound_form["subject"].value())
hi
```

## 自定义 `BoundField`

**Form.bound_field_class**

定义一个自定义的 [`BoundField`](#django.forms.BoundField) 类，在渲染表单时使用。它的优先级高于项目级的 [`BaseRenderer.bound_field_class`](../renderers/index.md#django.forms.renderers.BaseRenderer.bound_field_class)（连同自定义的 [`FORM_RENDERER`](../../settings/index.md#std-setting-FORM_RENDERER)），但可以被字段级的 [`Field.bound_field_class`](../fields/index.md#django.forms.Field.bound_field_class) 覆盖。

如果没有定义为类变量，则可以通过 [`Form`](#django.forms.Form) 或 [`Field`](../fields/index.md#django.forms.Field) 构造函数中的 `bound_field_class` 参数来设置 `bound_field_class`。

出于兼容性考虑，自定义表单字段仍然可以覆盖 [`Field.get_bound_field()`](../fields/index.md#django.forms.Field.get_bound_field) 来使用自定义类，不过前面的任何选项都更可取。

如果你需要在模板中访问表单字段的某些额外信息，而使用 [`Field`](../fields/index.md#django.forms.Field) 的子类又不够，你可能会想使用自定义的 [`BoundField`](#django.forms.BoundField)。

例如，如果你有一个 `GPSCoordinatesField`，并且希望在模板中访问关于坐标的额外信息，可以这样实现：

```python
class GPSCoordinatesBoundField(BoundField):
    @property
    def country(self):
        """
        Return the country the coordinates lie in or None if it can't be
        determined.
        """
        value = self.value()
        if value:
            return get_country_from_coordinates(value)
        else:
            return None

class GPSCoordinatesField(Field):
    bound_field_class = GPSCoordinatesBoundField
```

现在你可以在模板中用 `{{ form.coordinates.country }}` 访问国家。

你可能还想自定义默认表单字段模板的渲染。例如，你可以覆盖 [`BoundField.label_tag()`](#django.forms.BoundField.label_tag) 来添加一个自定义类：

```python
class StyledLabelBoundField(BoundField):
    def label_tag(self, contents=None, attrs=None, label_suffix=None, tag=None):
        attrs = attrs or {}
        attrs["class"] = "wide"
        return super().label_tag(contents, attrs, label_suffix, tag)

class UserForm(forms.Form):
    bound_field_class = StyledLabelBoundField
    name = CharField()
```

这会更新默认的表单渲染：

```pycon
>>> f = UserForm()
>>> print(f["name"].label_tag)
<label for="id_name" class="wide">Name:</label>
```

要为所有字段的外层 HTML 元素添加 CSS 类，可以覆盖 `BoundField` 以返回不同的 CSS 类集合：

```python
class WrappedBoundField(BoundField):
    def css_classes(self, extra_classes=None):
        parent_css_classes = super().css_classes(extra_classes)
        return f"field-class {parent_css_classes}".strip()

class UserForm(forms.Form):
    bound_field_class = WrappedBoundField
    name = CharField()
```

这会按如下方式更新表单渲染：

```pycon
>>> f = UserForm()
>>> print(f)
<div class="field-class"><label for="id_name">Name:</label><input type="text" name="name" required id="id_name"></div>
```

或者，要在项目级覆盖 `BoundField` 类，可以在自定义的 [`FORM_RENDERER`](../../settings/index.md#std-setting-FORM_RENDERER) 上定义 [`BaseRenderer.bound_field_class`](../renderers/index.md#django.forms.renderers.BaseRenderer.bound_field_class)：

**mysite/renderers.py**

```python
from django.forms.renderers import DjangoTemplates

from .forms import CustomBoundField

class CustomRenderer(DjangoTemplates):
    bound_field_class = CustomBoundField
```

**settings.py**

```python
FORM_RENDERER = "mysite.renderers.CustomRenderer"
```

## 将上传的文件绑定到表单

处理带有 `FileField` 和 `ImageField` 字段的表单比普通表单要稍复杂一些。

首先，为了上传文件，你需要确保 `<form>` 元素正确地把 `enctype` 定义为 `"multipart/form-data"`：

```html
<form enctype="multipart/form-data" method="post" action="/foo/">
```

其次，当你使用表单时，需要绑定文件数据。文件数据与普通表单数据是分开处理的，所以当你的表单包含 `FileField` 和 `ImageField` 时，绑定表单时需要指定第二个参数。因此，如果我们扩展 `ContactForm`，加入一个名为 `mugshot` 的 `ImageField`，就需要把包含头像图片的文件数据绑定上去：

```pycon
# Bound form with an image field
>>> from django.core.files.uploadedfile import SimpleUploadedFile
>>> data = {
...     "subject": "hello",
...     "message": "Hi there",
...     "contact_email": "foo@example.com",
...     "urgent": True,
... }
>>> file_data = {"mugshot": SimpleUploadedFile("face.jpg", b"file data")}
>>> f = ContactFormWithMugshot(data, file_data)
```

在实践中，你通常会把 `request.FILES` 指定为文件数据的来源（就像你用 `request.POST` 作为表单数据的来源一样）：

```pycon
# Bound form with an image field, data from the request
>>> f = ContactFormWithMugshot(request.POST, request.FILES)
```

构造未绑定表单与以往一样——同时省略表单数据*和*文件数据：

```pycon
# Unbound form with an image field
>>> f = ContactFormWithMugshot()
```

### 测试 multipart 表单

**Form.is_multipart()**

如果你编写可复用的视图或模板，你可能事先并不知道表单是否是 multipart 表单。`is_multipart()` 方法告诉你表单提交时是否需要 multipart 编码：

```pycon
>>> f = ContactFormWithMugshot()
>>> f.is_multipart()
True
```

下面是一个在模板中如何使用它的示例：

```html+django
{% if form.is_multipart %}
    <form enctype="multipart/form-data" method="post" action="/foo/">
{% else %}
    <form method="post" action="/foo/">
{% endif %}
{{ form }}
</form>
```

## 子类化表单

如果你有多个共享字段的 `Form` 类，可以使用子类化来消除冗余。

当你子类化一个自定义 `Form` 类时，生成的子类会包含父类的所有字段，随后是你在子类中定义的字段。

在这个例子中，`ContactFormWithDepartment` 包含 `ContactForm` 的所有字段，外加一个额外字段 `department`。`ContactForm` 的字段排在前面：

```pycon
>>> class ContactFormWithDepartment(ContactForm):
...     department = forms.CharField()
...
>>> f = ContactFormWithDepartment(auto_id=False)
>>> print(f)
<div>Subject:<input type="text" name="subject" maxlength="100" required></div>
<div>Message:<textarea name="message" cols="40" rows="10" required></textarea></div>
<div>Contact email:<input type="email" name="contact_email" required></div>
<div>Urgent:<input type="checkbox" name="urgent"></div>
<div>Department:<input type="text" name="department" required></div>
```

可以子类化多个表单，把表单当作混入（mixin）来使用。在这个例子中，`BeatleForm` 同时继承 `PersonForm` 和 `InstrumentForm`（按此顺序），其字段列表包含来自父类的字段：

```pycon
>>> from django import forms
>>> class PersonForm(forms.Form):
...     first_name = forms.CharField()
...     last_name = forms.CharField()
...
>>> class InstrumentForm(forms.Form):
...     instrument = forms.CharField()
...
>>> class BeatleForm(InstrumentForm, PersonForm):
...     haircut_type = forms.CharField()
...
>>> b = BeatleForm(auto_id=False)
>>> print(b)
<div>First name:<input type="text" name="first_name" required></div>
<div>Last name:<input type="text" name="last_name" required></div>
<div>Instrument:<input type="text" name="instrument" required></div>
<div>Haircut type:<input type="text" name="haircut_type" required></div>
```

可以通过在子类中把字段名设为 `None`，以声明方式移除从父类继承的 `Field`。例如：

```pycon
>>> from django import forms

>>> class ParentForm(forms.Form):
...     name = forms.CharField()
...     age = forms.IntegerField()
...

>>> class ChildForm(ParentForm):
...     name = None
...

>>> list(ChildForm().fields)
['age']
```

## 表单的前缀

**Form.prefix**

你可以把多个 Django 表单放进一个 `<form>` 标签中。要给每个 `Form` 各自的命名空间，请使用 `prefix` 关键字参数：

```pycon
>>> mother = PersonForm(prefix="mother")
>>> father = PersonForm(prefix="father")
>>> print(mother)
<div><label for="id_mother-first_name">First name:</label><input type="text" name="mother-first_name" required id="id_mother-first_name"></div>
<div><label for="id_mother-last_name">Last name:</label><input type="text" name="mother-last_name" required id="id_mother-last_name"></div>
>>> print(father)
<div><label for="id_father-first_name">First name:</label><input type="text" name="father-first_name" required id="id_father-first_name"></div>
<div><label for="id_father-last_name">Last name:</label><input type="text" name="father-last_name" required id="id_father-last_name"></div>
```

前缀也可以在表单类上指定：

```pycon
>>> class PersonForm(forms.Form):
...     ...
...     prefix = "person"
...
```
