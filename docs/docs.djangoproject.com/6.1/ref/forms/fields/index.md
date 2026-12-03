---
source_url: https://docs.djangoproject.com/en/6.1/ref/forms/fields/
source_hash: sha256:14b0a9bacc957ca90ba7a0fd70987224e7f187e5505013aff029a839ffbf47b8
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 表单字段

**class Field[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/fields.py#L84)**

当你创建 `Form` 类时，最重要的部分是定义表单的字段。每个字段都有自己的验证逻辑，还有一些其他钩子。

**Field.clean(*value*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/fields.py#L203)**

尽管你使用 `Field` 类的主要方式是在 `Form` 类中，你也可以直接实例化它们并直接使用，以便更好地理解它们的工作方式。每个 `Field` 实例都有一个 `clean()` 方法，它接受单个参数，要么抛出 `django.core.exceptions.ValidationError` 异常，要么返回清洗后的值：

```pycon
>>> from django import forms
>>> f = forms.EmailField()
>>> f.clean("foo@example.com")
'foo@example.com'
>>> f.clean("invalid email address")
Traceback (most recent call last):
...
ValidationError: ['Enter a valid email address.']
```

## 核心字段参数

每个 `Field` 类的构造函数至少接受下列参数。有些 `Field` 类还接受额外的、特定于字段的参数，但下列参数应当*始终*被接受：

### `required`

**Field.required**

默认情况下，每个 `Field` 类都假定值是必填的，所以如果你传入空值——`None` 或空字符串（`""`）——那么 `clean()` 会抛出 `ValidationError` 异常：

```pycon
>>> from django import forms
>>> f = forms.CharField()
>>> f.clean("foo")
'foo'
>>> f.clean("")
Traceback (most recent call last):
...
ValidationError: ['This field is required.']
>>> f.clean(None)
Traceback (most recent call last):
...
ValidationError: ['This field is required.']
>>> f.clean(0)
'0'
>>> f.clean(True)
'True'
>>> f.clean(False)
'False'
```

要指定某个字段*不是*必填的，请向 `Field` 构造函数传入 `required=False`：

```pycon
>>> f = forms.CharField(required=False)
>>> f.clean("foo")
'foo'
>>> f.clean("")
''
>>> f.clean(None)
''
>>> f.clean(0)
'0'
>>> f.clean(True)
'True'
>>> f.clean(False)
'False'
```

如果某个 `Field` 的 `required=False`，而你向 `clean()` 传入了空值，那么 `clean()` 会返回一个*规范化*的空值，而不是抛出 `ValidationError`。对于 `CharField`，这会返回 [`empty_value`](#django.forms.CharField.empty_value)，其默认值为空字符串。对于其他 `Field` 类，它可能是 `None`。（这因字段而异。）

必填表单字段的组件带有 `required` HTML 属性。把 [`Form.use_required_attribute`](../api/index.md#django.forms.Form.use_required_attribute) 属性设为 `False` 可以禁用它。表单集的表单中不包含 `required` 属性，因为在添加和删除表单集时浏览器验证可能不正确。

### `label`

**Field.label**

`label` 参数让你为该字段指定“对人类友好”的标签。当 `Field` 在 `Form` 中显示时会用到它。

如 [以 HTML 输出表单](../api/index.md#ref-forms-api-outputting-html) 中所述，`Field` 的默认标签是由字段名生成的，生成方式是把所有下划线转换为空格并把首字母大写。如果这种默认行为无法得到合适的标签，请为 `label` 指定一个字符串。使用空字符串（`""`）可以隐藏标签。

下面是一个完整的 `Form` 示例，为其中两个字段实现了 `label`。为了简化输出，我们指定了 `auto_id=False`：

```pycon
>>> from django import forms
>>> class CommentForm(forms.Form):
...     name = forms.CharField(label="Your name")
...     url = forms.URLField(label="Your website", required=False)
...     comment = forms.CharField()
...
>>> f = CommentForm(auto_id=False)
>>> print(f)
<div>Your name:<input type="text" name="name" required></div>
<div>Your website:<input type="url" name="url"></div>
<div>Comment:<input type="text" name="comment" required></div>
```

### `label_suffix`

**Field.label_suffix**

`label_suffix` 参数让你按字段覆盖表单的 [`label_suffix`](../api/index.md#django.forms.Form.label_suffix)：

```pycon
>>> class ContactForm(forms.Form):
...     age = forms.IntegerField()
...     nationality = forms.CharField()
...     captcha_answer = forms.IntegerField(label="2 + 2", label_suffix=" =")
...
>>> f = ContactForm(label_suffix="?")
>>> print(f)
<div><label for="id_age">Age?</label><input type="number" name="age" required id="id_age"></div>
<div><label for="id_nationality">Nationality?</label><input type="text" name="nationality" required id="id_nationality"></div>
<div><label for="id_captcha_answer">2 + 2 =</label><input type="number" name="captcha_answer" required id="id_captcha_answer"></div>
```

### `initial`

**Field.initial**

`initial` 参数让你指定在未绑定的 `Form` 中渲染此 `Field` 时使用的初始值。

要指定动态的初始数据，请参见 [`Form.initial`](../api/index.md#django.forms.Form.initial) 参数。

它的用例是：你想显示一个“空”表单，但其中某个字段被初始化为某个特定值。例如：

```pycon
>>> from django import forms
>>> class CommentForm(forms.Form):
...     name = forms.CharField(initial="Your name")
...     url = forms.URLField(initial="https://")
...     comment = forms.CharField()
...
>>> f = CommentForm(auto_id=False)
>>> print(f)
<div>Name:<input type="text" name="name" value="Your name" required></div>
<div>Url:<input type="url" name="url" value="https://" required></div>
<div>Comment:<input type="text" name="comment" required></div>
```

你可能会想，为什么不在显示表单时直接传一个初始值的字典作为数据呢？好吧，如果那样做，就会触发验证，HTML 输出也会包含任何验证错误：

```pycon
>>> class CommentForm(forms.Form):
...     name = forms.CharField()
...     url = forms.URLField()
...     comment = forms.CharField()
...
>>> default_data = {"name": "Your name", "url": "https://"}
>>> f = CommentForm(default_data, auto_id=False)
>>> print(f)
<div>Name:
  <input type="text" name="name" value="Your name" required>
</div>
<div>Url:
  <ul class="errorlist"><li>Enter a valid URL.</li></ul>
  <input type="url" name="url" value="https://" required aria-invalid="true">
</div>
<div>Comment:
  <ul class="errorlist"><li>This field is required.</li></ul>
  <input type="text" name="comment" required aria-invalid="true">
</div>
```

这就是为什么 `initial` 值只对未绑定表单显示。对于绑定的表单，HTML 输出会使用绑定的数据。

另请注意，如果未提供某个字段的值，`initial` 值*不会*被用作验证时的“回退”数据。`initial` 值*只*用于表单的初始显示：

```pycon
>>> class CommentForm(forms.Form):
...     name = forms.CharField(initial="Your name")
...     url = forms.URLField(initial="https://")
...     comment = forms.CharField()
...
>>> data = {"name": "", "url": "", "comment": "Foo"}
>>> f = CommentForm(data)
>>> f.is_valid()
False
# The form does *not* fallback to using the initial values.
>>> f.errors
{'url': ['This field is required.'], 'name': ['This field is required.']}
```

除了常量，你也可以传入任何可调用对象：

```pycon
>>> import datetime
>>> class DateForm(forms.Form):
...     day = forms.DateField(initial=datetime.date.today)
...
>>> print(DateForm())
<div><label for="id_day">Day:</label><input type="text" name="day" value="2023-02-11" required id="id_day"></div>
```

该可调用对象只会在显示未绑定表单时被求值，而不是在定义表单时。

### `widget`

**Field.widget**

`widget` 参数让你指定渲染此 `Field` 时使用的 `Widget` 类。更多信息见 [组件](../widgets/index.md)。

### `help_text`

**Field.help_text**

`help_text` 参数让你为此 `Field` 指定描述性文本。如果你提供了 `help_text`，当 `Field` 由某个便捷 `Form` 方法（例如 `as_ul()`）渲染时，它会显示在 `Field` 旁边。

与模型字段的 [`help_text`](../../models/fields/index.md#django.db.models.Field.help_text) 一样，在自动生成的表单中该值不会被 HTML 转义。

下面是一个完整的 `Form` 示例，为其中两个字段实现了 `help_text`。为了简化输出，我们指定了 `auto_id=False`：

```pycon
>>> from django import forms
>>> class HelpTextContactForm(forms.Form):
...     subject = forms.CharField(max_length=100, help_text="100 characters max.")
...     message = forms.CharField()
...     contact_email = forms.EmailField(help_text="Your email (so we can reply).")
...
>>> f = HelpTextContactForm(auto_id=False)
>>> print(f)
<div>Subject:<div class="helptext">100 characters max.</div><input type="text" name="subject" maxlength="100" required></div>
<div>Message:<input type="text" name="message" required></div>
<div>Contact email:<div class="helptext">Your email (so we can reply).</div><input type="email" name="contact_email" maxlength="320" required></div>
```

当字段有帮助文本时，它会通过 `aria-describedby` HTML 属性与对应的输入关联。如果组件渲染在 `<fieldset>` 中，则 `aria-describedby` 会被添加到该元素上，否则会被添加到组件的 `<input>` 上：

```pycon
>>> from django import forms
>>> class UserForm(forms.Form):
...     username = forms.CharField(max_length=255, help_text="e.g., user@example.com")
...
>>> f = UserForm()
>>> print(f)
<div>
<label for="id_username">Username:</label>
<div class="helptext" id="id_username_helptext">e.g., user@example.com</div>
<input type="text" name="username" maxlength="255" required aria-describedby="id_username_helptext" id="id_username">
</div>
```

在添加自定义的 `aria-describedby` 属性时，务必按期望的顺序同时包含 `help_text` 元素（如果使用了）的 `id`。对于屏幕阅读器用户，描述会按它们在 `aria-describedby` 中出现的顺序被朗读：

```pycon
>>> class UserForm(forms.Form):
...     username = forms.CharField(
...         max_length=255,
...         help_text="e.g., user@example.com",
...         widget=forms.TextInput(
...             attrs={"aria-describedby": "custom-description id_username_helptext"},
...         ),
...     )
...
>>> f = UserForm()
>>> print(f["username"])
<input type="text" name="username" aria-describedby="custom-description id_username_helptext" maxlength="255" id="id_username" required>
```

### `error_messages`

**Field.error_messages**

`error_messages` 参数让你覆盖字段将抛出的默认消息。传入一个字典，其键与你想要覆盖的错误消息相匹配。例如，下面是默认的错误消息：

```pycon
>>> from django import forms
>>> generic = forms.CharField()
>>> generic.clean("")
Traceback (most recent call last):
  ...
ValidationError: ['This field is required.']
```

下面是自定义的错误消息：

```pycon
>>> name = forms.CharField(error_messages={"required": "Please enter your name"})
>>> name.clean("")
Traceback (most recent call last):
  ...
ValidationError: ['Please enter your name']
```

在下面的 [内置字段类](#built-in-field-classes) 一节中，每个 `Field` 都定义了它使用的错误消息键。

### `validators`

**Field.validators**

`validators` 参数让你为该字段提供一组验证函数。

更多信息见 [验证器文档](../../validators/index.md)。

### `localize`

**Field.localize**

`localize` 参数启用表单数据输入的本地化，以及渲染输出的本地化。

更多信息见 [格式本地化文档](../../../topics/i18n/formatting/index.md)。

### `disabled`

**Field.disabled**

`disabled` 布尔参数设为 `True` 时，会使用 `disabled` HTML 属性禁用表单字段，使其无法被用户编辑。即使用户篡改了提交到服务器的该字段值，也会被忽略，而采用表单初始数据中的值。

### `template_name`

**Field.template_name**

`template_name` 参数允许在用 [`as_field_group()`](../api/index.md#django.forms.BoundField.as_field_group) 渲染字段时使用自定义模板。默认情况下该值设为 `"django/forms/field.html"`。可以通过覆盖此属性按字段更改，或者更一般地通过覆盖默认模板来更改，另见 [覆盖内置的字段模板](../renderers/index.md#overriding-built-in-field-templates)。

### `bound_field_class`

**Field.bound_field_class**

`bound_field_class` 属性允许按字段覆盖 [`Form.bound_field_class`](../api/index.md#django.forms.Form.bound_field_class)。

## 检查字段数据是否已改变

### `has_changed()`

**Field.has_changed()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/fields.py#L234)**

`has_changed()` 方法用于判断字段值相对初始值是否发生了变化。返回 `True` 或 `False`。

更多信息见 [`Form.has_changed`](../api/index.md#django.forms.Form.has_changed) 文档。

## 内置 `Field` 类

`forms` 库自然附带了一组满足常见验证需求的 `Field` 类。本节逐一记录每个内置字段。

对每个字段，我们描述在你没有指定 `widget` 时使用的默认组件。我们还会说明当你提供空值时返回的值（其含义见上文关于 `required` 的部分）。

### `BooleanField`

**class BooleanField(***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/fields.py#L805)**

- 默认组件：[`CheckboxInput`](../widgets/index.md#django.forms.CheckboxInput)
- 空值：`False`
- 规范化为：Python 的 `True` 或 `False` 值。
- 如果字段为 `required=True`，则验证该值为 `True`（例如复选框被勾选）。
- 错误消息键：`required`

> **注意**
>
> 由于所有 `Field` 子类默认都是 `required=True`，这里的验证条件很重要。如果你想在表单中包含一个可以为 `True` 或 `False` 的布尔值（例如已勾选或未勾选的复选框），你必须记得在创建 `BooleanField` 时传入 `required=False`。

### `CharField`

**class CharField(***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/fields.py#L276)**

- 默认组件：[`TextInput`](../widgets/index.md#django.forms.TextInput)
- 空值：你作为 [`empty_value`](#django.forms.CharField.empty_value) 给出的值。
- 规范化为：字符串。
- 如果提供了 `max_length` 和 `min_length`，则使用 [`MaxLengthValidator`](../../validators/index.md#django.core.validators.MaxLengthValidator) 和 [`MinLengthValidator`](../../validators/index.md#django.core.validators.MinLengthValidator)。否则所有输入都有效。
- 错误消息键：`required`、`max_length`、`min_length`

有下列用于验证的可选参数：

**max_length**

**min_length**

如果提供，这些参数确保字符串至多或至少为给定长度。

**strip**

如果为 `True`（默认），该值会被去除首尾空白。

**empty_value**

用于表示“空”的值。默认为空字符串。

### `ChoiceField`

**class ChoiceField(***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/fields.py#L860)**

- 默认组件：[`Select`](../widgets/index.md#django.forms.Select)
- 空值：`''`（空字符串）
- 规范化为：字符串。
- 验证给定的值存在于选项列表中。
- 错误消息键：`required`、`invalid_choice`

`invalid_choice` 错误消息可能包含 `%(value)s`，它会被替换为所选的选项。

接受一个额外参数：

**choices[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/fields.py#L882)**

要么是一个可用作此字段选项的 2 元组 [可迭代对象](https://docs.python.org/3/glossary.html#term-iterable)，要么是一个[枚举类型](../../models/fields/index.md#field-choices-enum-types)，要么是一个返回此类可迭代对象的可调用对象。此参数接受的格式与模型字段的 `choices` 参数相同。更多细节请参阅 [模型字段参考中关于 choices 的文档](../../models/fields/index.md#field-choices)。如果参数是可调用对象，它会在字段所属表单初始化时以及渲染期间被求值。默认为空列表。

> **选项类型**
>
> 此字段会把选项规范化为字符串，因此如果选项需要是其他数据类型（例如整数或布尔值），请考虑改用 [`TypedChoiceField`](#django.forms.TypedChoiceField)。

### `DateField`

**class DateField(***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/fields.py#L482)**

- 默认组件：[`DateInput`](../widgets/index.md#django.forms.DateInput)
- 空值：`None`
- 规范化为：Python 的 `datetime.date` 对象。
- 验证给定的值是 `datetime.date`、`datetime.datetime` 或以特定日期格式格式化的字符串。
- 错误消息键：`required`、`invalid`

接受一个可选参数：

**input_formats**

一组格式的可迭代对象，用于尝试把字符串转换为有效的 `datetime.date` 对象。

如果没有提供 `input_formats` 参数，默认输入格式取自当前 locale 的格式 `DATE_INPUT_FORMATS` 键，或者在禁用本地化时取自 [`DATE_INPUT_FORMATS`](../../settings/index.md#std-setting-DATE_INPUT_FORMATS)。另见 [格式本地化](../../../topics/i18n/formatting/index.md)。

### `DateTimeField`

**class DateTimeField(***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/fields.py#L532)**

- 默认组件：[`DateTimeInput`](../widgets/index.md#django.forms.DateTimeInput)
- 空值：`None`
- 规范化为：Python 的 `datetime.datetime` 对象。
- 验证给定的值是 `datetime.datetime`、`datetime.date` 或以特定日期时间格式格式化的字符串。
- 错误消息键：`required`、`invalid`

接受一个可选参数：

**input_formats**

一组格式的可迭代对象，除了 ISO 8601 格式之外，还用于尝试把字符串转换为有效的 `datetime.datetime` 对象。

该字段始终接受 ISO 8601 格式的日期字符串或 [`parse_datetime()`](../../utils/index.md#django.utils.dateparse.parse_datetime) 可识别的类似字符串。一些示例：

- `'2006-10-25 14:30:59'`
- `'2006-10-25T14:30:59'`
- `'2006-10-25 14:30'`
- `'2006-10-25T14:30'`
- `'2006-10-25T14:30Z'`
- `'2006-10-25T14:30+02:00'`
- `'2006-10-25'`

如果没有提供 `input_formats` 参数，默认输入格式取自当前 locale 的格式 `DATETIME_INPUT_FORMATS` 和 `DATE_INPUT_FORMATS` 键，或者在禁用本地化时取自 [`DATETIME_INPUT_FORMATS`](../../settings/index.md#std-setting-DATETIME_INPUT_FORMATS) 和 [`DATE_INPUT_FORMATS`](../../settings/index.md#std-setting-DATE_INPUT_FORMATS)。另见 [格式本地化](../../../topics/i18n/formatting/index.md)。

### `DecimalField`

**class DecimalField(***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/fields.py#L403)**

- 当 [`Field.localize`](#django.forms.Field.localize) 为 `False` 时，默认组件是 [`NumberInput`](../widgets/index.md#django.forms.NumberInput)，否则是 [`TextInput`](../widgets/index.md#django.forms.TextInput)。
- 空值：`None`
- 规范化为：Python 的 `decimal`。
- 验证给定的值是十进制数。如果提供了 `max_value` 和 `min_value`，则使用 [`MaxValueValidator`](../../validators/index.md#django.core.validators.MaxValueValidator) 和 [`MinValueValidator`](../../validators/index.md#django.core.validators.MinValueValidator)。如果提供了 `step_size`，则使用 [`StepValueValidator`](../../validators/index.md#django.core.validators.StepValueValidator)。首尾空白会被忽略。
- 错误消息键：`required`、`invalid`、`max_value`、`min_value`、`max_digits`、`max_decimal_places`、`max_whole_digits`、`step_size`。

`max_value` 和 `min_value` 错误消息可能包含 `%(limit_value)s`，它会被替换为相应的限制。类似地，`max_digits`、`max_decimal_places` 和 `max_whole_digits` 错误消息可能包含 `%(max)s`。

接受五个可选参数：

**max_value**

**min_value**

这两个参数控制字段允许的值的范围，应当以 `decimal.Decimal` 值给出。

**max_digits**

该值允许的最大位数（小数点前的位数加上小数点后的位数，去掉前导零）。

**decimal_places**

允许的最大小数位数。

**step_size**

把有效输入限制为 `step_size` 的整数倍。如果同时提供了 `min_value`，它会作为偏移量加入，以判断步长是否匹配。

### `DurationField`

**class DurationField(***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/fields.py#L568)**

- 默认组件：[`TextInput`](../widgets/index.md#django.forms.TextInput)
- 空值：`None`
- 规范化为：Python 的 [`timedelta`](https://docs.python.org/3/library/datetime.html#datetime.timedelta)。
- 验证给定的值是可转换为 `timedelta` 的字符串。该值必须介于 [`datetime.timedelta.min`](https://docs.python.org/3/library/datetime.html#datetime.timedelta.min) 和 [`datetime.timedelta.max`](https://docs.python.org/3/library/datetime.html#datetime.timedelta.max) 之间。
- 错误消息键：`required`、`invalid`、`overflow`。

接受 [`parse_duration()`](../../utils/index.md#django.utils.dateparse.parse_duration) 能理解的任何格式。

### `EmailField`

**class EmailField(***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/fields.py#L626)**

- 默认组件：[`EmailInput`](../widgets/index.md#django.forms.EmailInput)
- 空值：你作为 `empty_value` 给出的值。
- 规范化为：字符串。
- 使用 [`EmailValidator`](../../validators/index.md#django.core.validators.EmailValidator) 验证给定的值是有效的邮箱地址，使用一个中等复杂度的正则表达式。
- 错误消息键：`required`、`invalid`

有可选参数 `max_length`、`min_length` 和 `empty_value`，其行为与 [`CharField`](#django.forms.CharField) 中完全相同。`max_length` 参数默认为 320（见 [**RFC 3696 第 3 节**](https://datatracker.ietf.org/doc/html/rfc3696.html#section-3)）。

### `FileField`

**class FileField(***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/fields.py#L637)**

- 默认组件：[`ClearableFileInput`](../widgets/index.md#django.forms.ClearableFileInput)
- 空值：`None`
- 规范化为：一个 `UploadedFile` 对象，把文件内容和文件名包装进单个对象。
- 可以验证已有非空的文件数据绑定到表单。
- 错误消息键：`required`、`invalid`、`missing`、`empty`、`max_length`

有用于验证的可选参数：`max_length` 和 `allow_empty_file`。如果提供，它们确保文件名至多为给定长度，并且即使文件内容为空验证也会成功。

要了解更多关于 `UploadedFile` 对象的信息，见 [文件上传文档](../../../topics/http/file-uploads/index.md)。

当你在表单中使用 `FileField` 时，还必须记得 [把文件数据绑定到表单](../api/index.md#binding-uploaded-files)。

`max_length` 错误指的是文件名的长度。在该键的错误消息中，`%(max)d` 会被替换为最大文件名长度，`%(length)d` 会被替换为当前文件名长度。

### `FilePathField`

**class FilePathField(***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/fields.py#L1186)**

- 默认组件：[`Select`](../widgets/index.md#django.forms.Select)
- 空值：`''`（空字符串）
- 规范化为：字符串。
- 验证所选的选项存在于选项列表中。
- 错误消息键：`required`、`invalid_choice`

此字段允许从某个目录内的文件中选择。它接受五个额外参数；只有 `path` 是必需的：

**path**

要列出其内容的目录的绝对路径。该目录必须存在。

**recursive**

如果为 `False`（默认），只把 `path` 的直接内容作为选项提供。如果为 `True`，会递归进入目录，所有后代都会作为选项列出。

**match**

一个正则表达式模式；只有名称匹配该表达式的文件才允许作为选项。

**allow_files**

可选。`True` 或 `False`。默认是 `True`。指定是否应包含指定位置中的文件。此项和 [`allow_folders`](#django.forms.FilePathField.allow_folders) 中必须有一个为 `True`。

**allow_folders**

可选。`True` 或 `False`。默认是 `False`。指定是否应包含指定位置中的文件夹。此项和 [`allow_files`](#django.forms.FilePathField.allow_files) 中必须有一个为 `True`。

`FilePathField` 有下列方法：

**set_choices()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/fields.py#L1202)**

Django 6.1 中的新增功能。

扫描 [`path`](#django.forms.FilePathField.path) 处的目录并刷新该字段的选项。它会在 `__init__()` 期间自动调用，但也可以显式调用，以获取在字段首次实例化（通常在服务器启动时）之后添加到目录中的文件。例如，在表单的 `__init__()` 中调用它，以便每个请求都获得最新的选项：

```python
class MyForm(forms.Form):
    my_file = forms.FilePathField(path="/path/to/dir")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["my_file"].set_choices()
```

### `FloatField`

**class FloatField(***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/fields.py#L364)**

- 当 [`Field.localize`](#django.forms.Field.localize) 为 `False` 时，默认组件是 [`NumberInput`](../widgets/index.md#django.forms.NumberInput)，否则是 [`TextInput`](../widgets/index.md#django.forms.TextInput)。
- 空值：`None`
- 规范化为：Python 浮点数。
- 验证给定的值是浮点数。如果提供了 `max_value` 和 `min_value`，则使用 [`MaxValueValidator`](../../validators/index.md#django.core.validators.MaxValueValidator) 和 [`MinValueValidator`](../../validators/index.md#django.core.validators.MinValueValidator)。如果提供了 `step_size`，则使用 [`StepValueValidator`](../../validators/index.md#django.core.validators.StepValueValidator)。与 Python 的 `float()` 函数一样，允许首尾空白。
- 错误消息键：`required`、`invalid`、`max_value`、`min_value`、`step_size`。

接受三个可选参数：

**max_value**

**min_value**

这两个参数控制字段允许的值的范围。

**step_size**

把有效输入限制为 `step_size` 的整数倍。如果同时提供了 `min_value`，它会作为偏移量加入，以判断步长是否匹配。

### `GenericIPAddressField`

**class GenericIPAddressField(***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/fields.py#L1286)**

一个包含 IPv4 或 IPv6 地址的字段。

- 默认组件：[`TextInput`](../widgets/index.md#django.forms.TextInput)
- 空值：`''`（空字符串）
- 规范化为：字符串。IPv6 地址按下面描述的方式规范化。
- 验证给定的值是有效的 IP 地址。
- 错误消息键：`required`、`invalid`、`max_length`

IPv6 地址的规范化遵循 [**RFC 4291 第 2.2 节**](https://datatracker.ietf.org/doc/html/rfc4291.html#section-2.2)，包括使用该节第 3 段建议的 IPv4 格式，例如 `::ffff:192.0.2.0`。例如，`2001:0::0:01` 会被规范化为 `2001::1`，`::ffff:0a0a:0a0a` 会被规范化为 `::ffff:10.10.10.10`。所有字符都会被转换为小写。

接受三个可选参数：

**protocol**

把有效输入限制为指定的协议。可接受的值是 `both`（默认）、`IPv4` 或 `IPv6`。匹配不区分大小写。

**unpack_ipv4**

解包诸如 `::ffff:192.0.2.1` 的 IPv4 映射地址。如果启用此选项，该地址会被解包为 `192.0.2.1`。默认禁用。只能在 `protocol` 设为 `'both'` 时使用。

**max_length**

默认为 39，行为与 [`CharField`](#django.forms.CharField) 中相同。

### `ImageField`

**class ImageField(***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/fields.py#L713)**

- 默认组件：[`ClearableFileInput`](../widgets/index.md#django.forms.ClearableFileInput)
- 空值：`None`
- 规范化为：一个 `UploadedFile` 对象，把文件内容和文件名包装进单个对象。
- 验证文件数据已绑定到表单。还使用 [`FileExtensionValidator`](../../validators/index.md#django.core.validators.FileExtensionValidator) 验证文件扩展名受 Pillow 支持。
- 错误消息键：`required`、`invalid`、`missing`、`empty`、`invalid_image`

使用 `ImageField` 需要安装 [pillow](https://pypi.org/project/pillow/) 并支持你使用的图像格式。如果你上传图片时遇到 `corrupt image` 错误，通常意味着 Pillow 无法理解它的格式。要解决这个问题，请安装相应的库并重新安装 Pillow。

当你在表单上使用 `ImageField` 时，还必须记得 [把文件数据绑定到表单](../api/index.md#binding-uploaded-files)。

在字段被清洗和验证之后，`UploadedFile` 对象会有一个额外的 `image` 属性，其中包含用于检查文件是否有效图片的 Pillow [Image](https://pillow.readthedocs.io/en/latest/reference/Image.html) 实例。Pillow 在验证图片后会关闭底层的文件描述符，因此虽然非图像数据属性（例如 `format`、`height` 和 `width`）仍然可用，但访问底层图像数据的方法（例如 `getdata()` 或 `getpixel()`）在不重新打开文件的情况下无法使用。例如：

```pycon
>>> from PIL import Image
>>> from django import forms
>>> from django.core.files.uploadedfile import SimpleUploadedFile
>>> class ImageForm(forms.Form):
...     img = forms.ImageField()
...
>>> file_data = {"img": SimpleUploadedFile("test.png", b"file data")}
>>> form = ImageForm({}, file_data)
# Pillow closes the underlying file descriptor.
>>> form.is_valid()
True
>>> image_field = form.cleaned_data["img"]
>>> image_field.image
<PIL.PngImagePlugin.PngImageFile image mode=RGBA size=191x287 at 0x7F5985045C18>
>>> image_field.image.width
191
>>> image_field.image.height
287
>>> image_field.image.format
'PNG'
>>> image_field.image.getdata()
# Raises AttributeError: 'NoneType' object has no attribute 'seek'.
>>> image = Image.open(image_field)
>>> image.getdata()
<ImagingCore object at 0x7f5984f874b0>
```

此外，如果 Pillow 能判断出图片的内容类型，`UploadedFile.content_type` 会被更新为该内容类型，否则会被设为 `None`。

### `IntegerField`

**class IntegerField(***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/fields.py#L312)**

- 当 [`Field.localize`](#django.forms.Field.localize) 为 `False` 时，默认组件是 [`NumberInput`](../widgets/index.md#django.forms.NumberInput)，否则是 [`TextInput`](../widgets/index.md#django.forms.TextInput)。
- 空值：`None`
- 规范化为：Python 整数。
- 验证给定的值是整数。如果提供了 `max_value` 和 `min_value`，则使用 [`MaxValueValidator`](../../validators/index.md#django.core.validators.MaxValueValidator) 和 [`MinValueValidator`](../../validators/index.md#django.core.validators.MinValueValidator)。如果提供了 `step_size`，则使用 [`StepValueValidator`](../../validators/index.md#django.core.validators.StepValueValidator)。与 Python 的 `int()` 函数一样，允许首尾空白。
- 错误消息键：`required`、`invalid`、`max_value`、`min_value`、`step_size`

`max_value`、`min_value` 和 `step_size` 错误消息可能包含 `%(limit_value)s`，它会被替换为相应的限制。

接受三个用于验证的可选参数：

**max_value**

**min_value**

这两个参数控制字段允许的值的范围。

**step_size**

把有效输入限制为 `step_size` 的整数倍。如果同时提供了 `min_value`，它会作为偏移量加入，以判断步长是否匹配。

### `JSONField`

**class JSONField(*encoder=None*, *decoder=None*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/fields.py#L1346)**

一个为 [`JSONField`](../../models/fields/index.md#django.db.models.JSONField) 接受 JSON 编码数据的字段。

- 默认组件：[`Textarea`](../widgets/index.md#django.forms.Textarea)
- 空值：`None`
- 规范化为：JSON 值的 Python 表示（通常是 `dict`、`list` 或 `None`），取决于 [`JSONField.decoder`](#django.forms.JSONField.decoder)。
- 验证给定的值是有效的 JSON。
- 错误消息键：`required`、`invalid`

接受两个可选参数：

**encoder**

一个 [`json.JSONEncoder`](https://docs.python.org/3/library/json.html#json.JSONEncoder) 子类，用于序列化标准 JSON 序列化器不支持的数据类型（例如 `datetime.datetime` 或 [`UUID`](https://docs.python.org/3/library/uuid.html#uuid.UUID)）。例如，你可以使用 [`DjangoJSONEncoder`](../../../topics/serialization/index.md#django.core.serializers.json.DjangoJSONEncoder) 类。

默认为 `json.JSONEncoder`。

**decoder**

一个 [`json.JSONDecoder`](https://docs.python.org/3/library/json.html#json.JSONDecoder) 子类，用于反序列化输入。你的反序列化可能需要考虑到你无法确定输入类型这一事实。例如，你有可能返回一个 `datetime`，而它实际上只是一个恰好采用了你为 `datetime` 选定的相同格式的字符串。

`decoder` 可用于验证输入。如果在反序列化过程中抛出 [`json.JSONDecodeError`](https://docs.python.org/3/library/json.html#json.JSONDecodeError)，则会抛出 `ValidationError`。

默认为 `json.JSONDecoder`。

> **注意**
>
> 如果你使用 [`ModelForm`](../../../topics/forms/modelforms/index.md#django.forms.ModelForm)，则会使用 [`JSONField`](../../models/fields/index.md#django.db.models.JSONField) 中的 `encoder` 和 `decoder`。

> **用户友好性**
>
> 在大多数情况下，`JSONField` 并不是特别用户友好。不过，它是格式化来自客户端组件的数据以便提交到服务器的一种有用方式。

### `MultipleChoiceField`

**class MultipleChoiceField(***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/fields.py#L946)**

- 默认组件：[`SelectMultiple`](../widgets/index.md#django.forms.SelectMultiple)
- 空值：`[]`（空列表）
- 规范化为：字符串列表。
- 验证给定值列表中的每个值都存在于选项列表中。
- 错误消息键：`required`、`invalid_choice`、`invalid_list`

`invalid_choice` 错误消息可能包含 `%(value)s`，它会被替换为所选的选项。

接受一个额外的必需参数 `choices`，与 [`ChoiceField`](#django.forms.ChoiceField) 相同。

### `NullBooleanField`

**class NullBooleanField(***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/fields.py#L832)**

- 默认组件：[`NullBooleanSelect`](../widgets/index.md#django.forms.NullBooleanSelect)
- 空值：`None`
- 规范化为：Python 的 `True`、`False` 或 `None` 值。
- 不做任何验证（即它从不抛出 `ValidationError`）。

`NullBooleanField` 可以通过为组件提供 `choices`，与 [`Select`](../widgets/index.md#django.forms.Select) 或 [`RadioSelect`](../widgets/index.md#django.forms.RadioSelect) 之类的组件一起使用：

```python
NullBooleanField(
    widget=Select(
        choices=[
            ("", "Unknown"),
            (True, "Yes"),
            (False, "No"),
        ]
    )
)
```

### `RegexField`

**class RegexField(***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/fields.py#L599)**

- 默认组件：[`TextInput`](../widgets/index.md#django.forms.TextInput)
- 空值：你作为 `empty_value` 给出的值。
- 规范化为：字符串。
- 使用 [`RegexValidator`](../../validators/index.md#django.core.validators.RegexValidator) 验证给定的值匹配某个正则表达式。
- 错误消息键：`required`、`invalid`

接受一个必需参数：

**regex**

一个正则表达式，可以指定为字符串或已编译的正则表达式对象。

还接受 `max_length`、`min_length`、`strip` 和 `empty_value`，其行为与 [`CharField`](#django.forms.CharField) 中完全相同。

**strip**

默认为 `False`。如果启用，会在正则验证之前应用去除空白。

### `SlugField`

**class SlugField(***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/fields.py#L1306)**

- 默认组件：[`TextInput`](../widgets/index.md#django.forms.TextInput)
- 空值：你作为 [`empty_value`](#django.forms.SlugField.empty_value) 给出的值。
- 规范化为：字符串。
- 使用 [`validate_slug`](../../validators/index.md#django.core.validators.validate_slug) 或 [`validate_unicode_slug`](../../validators/index.md#django.core.validators.validate_unicode_slug) 验证给定的值只包含字母、数字、下划线和连字符。
- 错误消息：`required`、`invalid`

此字段旨在表单中表示模型的 [`SlugField`](../../models/fields/index.md#django.db.models.SlugField)。

接受两个可选参数：

**allow_unicode**

一个布尔值，指示该字段除 ASCII 字母外还接受 Unicode 字母。默认为 `False`。

**empty_value**

用于表示“空”的值。默认为空字符串。

### `TimeField`

**class TimeField(***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/fields.py#L506)**

- 默认组件：[`TimeInput`](../widgets/index.md#django.forms.TimeInput)
- 空值：`None`
- 规范化为：Python 的 `datetime.time` 对象。
- 验证给定的值是 `datetime.time` 或以特定时间格式格式化的字符串。
- 错误消息键：`required`、`invalid`

接受一个可选参数：

**input_formats**

一组格式的可迭代对象，用于尝试把字符串转换为有效的 `datetime.time` 对象。

如果没有提供 `input_formats` 参数，默认输入格式取自当前 locale 的格式 `TIME_INPUT_FORMATS` 键，或者在禁用本地化时取自 [`TIME_INPUT_FORMATS`](../../settings/index.md#std-setting-TIME_INPUT_FORMATS)。另见 [格式本地化](../../../topics/i18n/formatting/index.md)。

### `TypedChoiceField`

**class TypedChoiceField(***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/fields.py#L918)**

与 [`ChoiceField`](#django.forms.ChoiceField) 一样，区别在于 [`TypedChoiceField`](#django.forms.TypedChoiceField) 接受两个额外参数：[`coerce`](#django.forms.TypedChoiceField.coerce) 和 [`empty_value`](#django.forms.TypedChoiceField.empty_value)。

- 默认组件：[`Select`](../widgets/index.md#django.forms.Select)
- 空值：你作为 [`empty_value`](#django.forms.TypedChoiceField.empty_value) 给出的值。
- 规范化为：由 [`coerce`](#django.forms.TypedChoiceField.coerce) 参数提供的类型的值。
- 验证给定的值存在于选项列表中并且可以被强制转换。
- 错误消息键：`required`、`invalid_choice`

接受额外参数：

**coerce**

一个接受单个参数并返回强制转换后值的函数。示例包括内置的 `int`、`float`、`bool` 和其他类型。默认为恒等函数。注意强制转换发生在输入验证之后，因此有可能强制转换为 `choices` 中不存在的值。

**empty_value**

用于表示“空”的值。默认为空字符串；`None` 在这里也是另一种常见选择。注意该值不会被 `coerce` 参数给出的函数强制转换，因此要相应地选择它。

### `TypedMultipleChoiceField`

**class TypedMultipleChoiceField(***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/fields.py#L993)**

与 [`MultipleChoiceField`](#django.forms.MultipleChoiceField) 一样，区别在于 [`TypedMultipleChoiceField`](#django.forms.TypedMultipleChoiceField) 接受两个额外参数：`coerce` 和 `empty_value`。

- 默认组件：[`SelectMultiple`](../widgets/index.md#django.forms.SelectMultiple)
- 空值：你作为 `empty_value` 给出的值
- 规范化为：由 `coerce` 参数提供的类型的值列表。
- 验证给定的值存在于选项列表中并且可以被强制转换。
- 错误消息键：`required`、`invalid_choice`

`invalid_choice` 错误消息可能包含 `%(value)s`，它会被替换为所选的选项。

接受两个额外参数 `coerce` 和 `empty_value`，与 [`TypedChoiceField`](#django.forms.TypedChoiceField) 相同。

### `URLField`

**class URLField(***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/fields.py#L772)**

- 默认组件：[`URLInput`](../widgets/index.md#django.forms.URLInput)
- 空值：你作为 `empty_value` 给出的值。
- 规范化为：字符串。
- 使用 [`URLValidator`](../../validators/index.md#django.core.validators.URLValidator) 验证给定的值是有效的 URL。
- 错误消息键：`required`、`invalid`

有可选参数 `max_length`、`min_length`、`empty_value`，其行为与 [`CharField`](#django.forms.CharField) 中完全相同，还有一个额外参数：

**assume_scheme**

为未提供协议的 URL 假定的协议。默认为 `"https"`。例如，如果 `assume_scheme` 为 `"https"` 且提供的值为 `"example.com"`，规范化后的值将是 `"https://example.com"`。

### `UUIDField`

**class UUIDField(***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/fields.py#L1316)**

- 默认组件：[`TextInput`](../widgets/index.md#django.forms.TextInput)
- 空值：`None`
- 规范化为：一个 [`UUID`](https://docs.python.org/3/library/uuid.html#uuid.UUID) 对象。
- 错误消息键：`required`、`invalid`

此字段接受 [`UUID`](https://docs.python.org/3/library/uuid.html#uuid.UUID) 构造函数 `hex` 参数所接受的任何字符串格式。

## 稍复杂的内置 `Field` 类

### `ComboField`

**class ComboField(***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/fields.py#L1029)**

- 默认组件：[`TextInput`](../widgets/index.md#django.forms.TextInput)
- 空值：`''`（空字符串）
- 规范化为：字符串。
- 用作为 `ComboField` 参数指定的每个字段来验证给定值。
- 错误消息键：`required`、`invalid`

接受一个额外的必需参数：

**fields**

应当用于验证该字段值的字段列表（按其提供的顺序）。

```pycon
>>> from django.forms import ComboField
>>> f = ComboField(fields=[CharField(max_length=20), EmailField()])
>>> f.clean("test@example.com")
'test@example.com'
>>> f.clean("longemailaddress@example.com")
Traceback (most recent call last):
...
ValidationError: ['Ensure this value has at most 20 characters (it has 28).']
```

### `MultiValueField`

**class MultiValueField(*fields=()*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/fields.py#L1054)**

- 默认组件：[`TextInput`](../widgets/index.md#django.forms.TextInput)
- 空值：`''`（空字符串）
- 规范化为：子类 `compress` 方法返回的类型。
- 用作为 `MultiValueField` 参数指定的每个字段来验证给定值。
- 错误消息键：`required`、`invalid`、`incomplete`

把多个字段的逻辑聚合起来，共同产生单个值。

此字段是抽象的，必须被子类化。与单值字段不同，[`MultiValueField`](#django.forms.MultiValueField) 的子类不得实现 [`clean()`](#django.forms.Field.clean)，而应实现 [`compress()`](#django.forms.MultiValueField.compress)。

接受一个额外的必需参数：

**fields**

一个字段元组，它们的值会被清洗，随后合并为单个值。该字段的每个值由 `fields` 中对应的字段清洗——第一个值由第一个字段清洗，第二个值由第二个字段清洗，依此类推。当所有字段都清洗完毕后，清洗值的列表由 [`compress()`](#django.forms.MultiValueField.compress) 合并为单个值。

还接受一些可选参数：

**require_all_fields**

默认为 `True`，此时如果任何字段都没有提供值，就会抛出 `required` 验证错误。

当设为 `False` 时，可以把单个字段的 [`Field.required`](#django.forms.Field.required) 属性设为 `False`，使它们变为可选。如果没有为某个必填字段提供值，则会抛出 `incomplete` 验证错误。

可以在 [`MultiValueField`](#django.forms.MultiValueField) 子类上定义一个默认的 `incomplete` 错误消息，也可以在各个字段上分别定义不同的消息。例如：

```python
from django.core.validators import RegexValidator

class PhoneField(MultiValueField):
    def __init__(self, **kwargs):
        # Define one message for all fields.
        error_messages = {
            "incomplete": "Enter a country calling code and a phone number.",
        }
        # Or define a different message for each field.
        fields = (
            CharField(
                error_messages={"incomplete": "Enter a country calling code."},
                validators=[
                    RegexValidator(r"^[0-9]+$", "Enter a valid country calling code."),
                ],
            ),
            CharField(
                error_messages={"incomplete": "Enter a phone number."},
                validators=[RegexValidator(r"^[0-9]+$", "Enter a valid phone number.")],
            ),
            CharField(
                validators=[RegexValidator(r"^[0-9]+$", "Enter a valid extension.")],
                required=False,
            ),
        )
        super().__init__(
            error_messages=error_messages,
            fields=fields,
            require_all_fields=False,
            **kwargs,
        )
```

**widget**

必须是 [`django.forms.MultiWidget`](../widgets/index.md#django.forms.MultiWidget) 的子类。默认值是 [`TextInput`](../widgets/index.md#django.forms.TextInput)，在这种情况下它可能不太有用。

**compress(*data_list*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/fields.py#L1157)**

接受一个有效值列表，并返回这些值的“压缩”版本——即单个值。例如，[`SplitDateTimeField`](#django.forms.SplitDateTimeField) 就是一个把时间字段和日期字段合并为 `datetime` 对象的子类。

此方法必须在子类中实现。

### `SplitDateTimeField`

**class SplitDateTimeField(***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/fields.py#L1242)**

- 默认组件：[`SplitDateTimeWidget`](../widgets/index.md#django.forms.SplitDateTimeWidget)
- 空值：`None`
- 规范化为：Python 的 `datetime.datetime` 对象。
- 验证给定的值是 `datetime.datetime` 或以特定日期时间格式格式化的字符串。
- 错误消息键：`required`、`invalid`、`invalid_date`、`invalid_time`

接受两个可选参数：

**input_date_formats**

一组格式的列表，用于尝试把字符串转换为有效的 `datetime.date` 对象。

如果没有提供 `input_date_formats` 参数，则使用 [`DateField`](#django.forms.DateField) 的默认输入格式。

**input_time_formats**

一组格式的列表，用于尝试把字符串转换为有效的 `datetime.time` 对象。

如果没有提供 `input_time_formats` 参数，则使用 [`TimeField`](#django.forms.TimeField) 的默认输入格式。

## 处理关系的字段

有两个字段可用于表示模型之间的关系：[`ModelChoiceField`](#django.forms.ModelChoiceField) 和 [`ModelMultipleChoiceField`](#django.forms.ModelMultipleChoiceField)。这两个字段都需要一个 `queryset` 参数，用于为字段创建选项。在表单验证时，这些字段会把一个模型对象（对于 `ModelChoiceField`）或多个模型对象（对于 `ModelMultipleChoiceField`）放进表单的 `cleaned_data` 字典。

对于更复杂的用法，你可以在声明表单字段时指定 `queryset=None`，然后在表单的 `__init__()` 方法中填充 `queryset`：

```python
class FooMultipleChoiceForm(forms.Form):
    foo_select = forms.ModelMultipleChoiceField(queryset=None)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["foo_select"].queryset = ...
```

`ModelChoiceField` 和 `ModelMultipleChoiceField` 都有一个 `iterator` 属性，用于指定在生成选项时迭代查询集所用的类。详情见 [迭代关系选项](#iterating-relationship-choices)。

### `ModelChoiceField`

**class ModelChoiceField(***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/models.py#L1469)**

- 默认组件：[`Select`](../widgets/index.md#django.forms.Select)
- 空值：`None`
- 规范化为：一个模型实例。
- 验证给定的 id 存在于查询集中。
- 错误消息键：`required`、`invalid_choice`

`invalid_choice` 错误消息可能包含 `%(value)s`，它会被替换为所选的选项。

允许选择单个模型对象，适合表示外键。注意当条目数量增加时，`ModelChoiceField` 的默认组件会变得不实用。超过 100 个条目时你应当避免使用它。

需要一个参数：

**queryset**

一个模型对象的 `QuerySet`，字段的选项由它派生，同时也用它来验证用户的选择。它会在渲染表单时被求值。

`ModelChoiceField` 还接受几个可选参数：

**empty_label**

默认情况下，`ModelChoiceField` 使用的 `<select>` 组件会在列表顶部有一个空选项。你可以用 `empty_label` 属性更改该标签的文本（默认为 `"- Select an option -"`），或者通过把 `empty_label` 设为 `None` 来完全禁用这个空标签：

```python
# A custom empty label
field1 = forms.ModelChoiceField(queryset=..., empty_label="(Nothing)")

# No empty label
field2 = forms.ModelChoiceField(queryset=..., empty_label=None)
```

注意，如果 `ModelChoiceField` 是必填的并且有默认初始值，或者 `widget` 设为 [`RadioSelect`](../widgets/index.md#django.forms.RadioSelect) 且 [`blank`](#django.forms.ModelChoiceField.blank) 参数为 `False`，则不会创建空选项（无论 `empty_label` 的值是什么）。

Django 6.1 中的变更：

默认的空标签从 `"---------"` 改为 `"- Select an option -"`。

**to_field_name**

此可选参数用于指定在字段组件中作为选项值使用的字段。务必确保它是模型上的唯一字段，否则所选的值可能匹配多个对象。默认它设为 `None`，此时会使用每个对象的主键。例如：

```python
# No custom to_field_name
field1 = forms.ModelChoiceField(queryset=...)
```

会得到：

```html
<select id="id_field1" name="field1">
<option value="obj1.pk">Object1</option>
<option value="obj2.pk">Object2</option>
...
</select>
```

而：

```python
# to_field_name provided
field2 = forms.ModelChoiceField(queryset=..., to_field_name="name")
```

会得到：

```html
<select id="id_field2" name="field2">
<option value="obj1.name">Object1</option>
<option value="obj2.name">Object2</option>
...
</select>
```

**blank**

当使用 [`RadioSelect`](../widgets/index.md#django.forms.RadioSelect) 组件时，这个可选布尔参数决定是否创建空选项。默认情况下 `blank` 为 `False`，此时不会创建空选项。

`ModelChoiceField` 还有下列属性：

**iterator**

用于从 `queryset` 生成字段选项的迭代器类。默认为 [`ModelChoiceIterator`](#django.forms.ModelChoiceIterator)。

会调用模型的 `__str__()` 方法生成对象的字符串表示，用于字段的选项。要提供自定义的表示，请子类化 `ModelChoiceField` 并覆盖 `label_from_instance`。此方法会接收一个模型对象，并应返回适合表示它的字符串。例如：

```python
from django.forms import ModelChoiceField

class MyModelChoiceField(ModelChoiceField):
    def label_from_instance(self, obj):
        return "My Object #%i" % obj.id
```

### `ModelMultipleChoiceField`

**class ModelMultipleChoiceField(***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/models.py#L1617)**

- 默认组件：[`SelectMultiple`](../widgets/index.md#django.forms.SelectMultiple)
- 空值：一个空 `QuerySet`（`self.queryset.none()`）
- 规范化为：模型实例的 `QuerySet`。
- 验证给定值列表中的每个 id 都存在于查询集中。
- 错误消息键：`required`、`invalid_list`、`invalid_choice`、`invalid_pk_value`

`invalid_choice` 消息可能包含 `%(value)s`，`invalid_pk_value` 消息可能包含 `%(pk)s`，它们会被替换为相应的值。

允许选择一个或多个模型对象，适合表示多对多关系。与 [`ModelChoiceField`](#django.forms.ModelChoiceField) 一样，你可以使用 `label_from_instance` 来自定义对象的表示。

需要一个参数：

**queryset**

与 [`ModelChoiceField.queryset`](#django.forms.ModelChoiceField.queryset) 相同。

接受一个可选参数：

**to_field_name**

与 [`ModelChoiceField.to_field_name`](#django.forms.ModelChoiceField.to_field_name) 相同。

`ModelMultipleChoiceField` 还有下列属性：

**iterator**

与 [`ModelChoiceField.iterator`](#django.forms.ModelChoiceField.iterator) 相同。

### 迭代关系选项

默认情况下，[`ModelChoiceField`](#django.forms.ModelChoiceField) 和 [`ModelMultipleChoiceField`](#django.forms.ModelMultipleChoiceField) 使用 [`ModelChoiceIterator`](#django.forms.ModelChoiceIterator) 生成其字段 `choices`。

迭代时，`ModelChoiceIterator` 会产生 2 元组选项，其中每个选项的第一个 `value` 元素是 [`ModelChoiceIteratorValue`](#django.forms.ModelChoiceIteratorValue) 实例。`ModelChoiceIteratorValue` 包装了选项值，同时保留对源模型实例的引用，可在自定义组件实现中使用，例如为 `<option>` 元素添加 [data-* 属性](https://developer.mozilla.org/en-US/docs/Web/HTML/Global_attributes/data-*)。

例如，考虑下列模型：

```python
from django.db import models

class Topping(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(decimal_places=2, max_digits=6)

    def __str__(self):
        return self.name

class Pizza(models.Model):
    topping = models.ForeignKey(Topping, on_delete=models.CASCADE)
```

你可以使用一个 [`Select`](../widgets/index.md#django.forms.Select) 组件的子类，把 `Topping.price` 的值作为 HTML 属性 `data-price` 加到每个 `<option>` 元素上：

```python
from django import forms

class ToppingSelect(forms.Select):
    def create_option(
        self, name, value, label, selected, index, subindex=None, attrs=None
    ):
        option = super().create_option(
            name, value, label, selected, index, subindex, attrs
        )
        if value:
            option["attrs"]["data-price"] = value.instance.price
        return option

class PizzaForm(forms.ModelForm):
    class Meta:
        model = Pizza
        fields = ["topping"]
        widgets = {"topping": ToppingSelect}
```

这会把 `Pizza.topping` 选择框渲染为：

```html
<select id="id_topping" name="topping" required>
<option value="" selected>---------</option>
<option value="1" data-price="1.50">mushrooms</option>
<option value="2" data-price="1.25">onions</option>
<option value="3" data-price="1.75">peppers</option>
<option value="4" data-price="2.00">pineapple</option>
</select>
```

对于更高级的用法，你可以子类化 `ModelChoiceIterator`，以自定义产出的 2 元组选项。

#### `ModelChoiceIterator`

**class ModelChoiceIterator(*field*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/models.py#L1438)**

赋给 [`ModelChoiceField`](#django.forms.ModelChoiceField) 和 [`ModelMultipleChoiceField`](#django.forms.ModelMultipleChoiceField) 的 `iterator` 属性的默认类。一个从查询集产出 2 元组选项的可迭代对象。

需要一个参数：

**field**

要迭代并产出选项的 `ModelChoiceField` 或 `ModelMultipleChoiceField` 实例。

`ModelChoiceIterator` 有下列方法：

**__iter__()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/models.py#L1443)**

以 [`ChoiceField.choices`](#django.forms.ChoiceField.choices) 使用的 `(value, label)` 格式产出 2 元组选项。第一个 `value` 元素是 [`ModelChoiceIteratorValue`](#django.forms.ModelChoiceIteratorValue) 实例。

#### `ModelChoiceIteratorValue`

**class ModelChoiceIteratorValue(*value*, *instance*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/models.py#L1421)**

需要两个参数：

**value**

选项的值。此值用于渲染 HTML `<option>` 元素的 `value` 属性。

**instance**

来自查询集的模型实例。该实例可以在自定义的 `ChoiceWidget.create_option()` 实现中访问，以调整渲染的 HTML。

`ModelChoiceIteratorValue` 有下列方法：

**__str__()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/models.py#L1426)**

把 `value` 作为字符串返回，以便在 HTML 中渲染。

## 创建自定义字段

如果内置的 `Field` 类无法满足你的需求，你可以创建自定义的 `Field` 类。要这样做，请创建 `django.forms.Field` 的子类。它唯一的要求是实现 `clean()` 方法，并且其 `__init__()` 方法接受上面提到的核心参数（`required`、`label`、`initial`、`widget`、`help_text`）。

你也可以通过覆盖 [`bound_field_class`](#django.forms.Field.bound_field_class) 来自定义字段被访问的方式，或者如果你在创建 `BoundField` 时需要更大的灵活性，可以覆盖 [`Field.get_bound_field()`](#django.forms.Field.get_bound_field)：

**Field.get_bound_field(*form*, *field_name*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/fields.py#L253)**

接受一个 [`Form`](../api/index.md#django.forms.Form) 实例和字段名。返回的 [`BoundField`](../api/index.md#django.forms.BoundField) 实例会在模板中访问该字段时使用。

覆盖 `BoundField` 的示例见 [自定义 BoundField](../api/index.md#custom-boundfield)。
