---
source_url: https://docs.djangoproject.com/en/6.1/ref/forms/validation/
source_hash: sha256:8dc69ec26e7fb8489273f20c621685283d4150d7cd268ff2c9403991d101dea2
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 表单与字段验证

表单验证在数据被清洗时发生。如果你想自定义这个过程，有多个可以修改的地方，每一处服务于不同的目的。表单处理过程中会运行三类清洗方法。它们通常在你对表单调用 `is_valid()` 方法时执行。还有其他情况也会触发清洗和验证（访问 `errors` 属性或直接调用 `full_clean()`），但通常不需要这样做。

一般来说，任何清洗方法在它所处理的数据有问题时都可以抛出 `ValidationError`，并把相关信息传给 `ValidationError` 构造函数。抛出 `ValidationError` 的最佳实践 [见下文](#raising-validation-error)。如果没有抛出 `ValidationError`，该方法应当返回清洗（规范化）后的数据，类型为 Python 对象。

大多数验证都可以使用 [验证器](#validators) 完成——验证器是可以复用的辅助工具。验证器是接受单个参数、在输入无效时抛出 `ValidationError` 的函数（或可调用对象）。验证器会在字段的 `to_python` 和 `validate` 方法被调用之后运行。

表单的验证分为几个步骤，这些步骤都可以自定义或覆盖：

- `Field` 上的 `to_python()` 方法是每个验证过程的第一步。它把值强制转换为正确的数据类型，如果无法做到就抛出 `ValidationError`。该方法接受来自组件的原始值，并返回转换后的值。例如，`FloatField` 会把数据变成 Python 的 `float`，或抛出 `ValidationError`。
- `Field` 上的 `validate()` 方法处理不适合由验证器处理的、特定于字段的验证。它接受一个已被强制转换为正确数据类型的值，并在出现任何错误时抛出 `ValidationError`。该方法不返回任何内容，也不应修改该值。你应当覆盖它来处理那些你无法或不想放进验证器的验证逻辑。
- `Field` 上的 `run_validators()` 方法运行该字段的所有验证器，并把所有错误汇总为单个 `ValidationError`。你不需要覆盖此方法。
- `Field` 子类上的 `clean()` 方法负责按正确顺序运行 `to_python()`、`validate()` 和 `run_validators()`，并传播它们的错误。如果在任何时候其中任一方法抛出了 `ValidationError`，验证就会停止并抛出该错误。此方法返回清洗后的数据，随后这些数据会被插入表单的 `cleaned_data` 字典。
- `clean_<fieldname>()` 方法在表单子类上调用——其中 `<fieldname>` 会替换为表单字段属性的名称。此方法执行特定于该属性的清洗，与字段的类型无关。此方法不接收任何参数。你需要从 `self.cleaned_data` 中查找该字段的值，并记住此时它是一个 Python 对象，而不是表单中提交的原始字符串（它会出现在 `cleaned_data` 中，是因为上面提到的通用字段 `clean()` 方法已经清洗过一次数据）。

  例如，如果你想验证一个名为 `serialnumber` 的 `CharField` 的内容是唯一的，`clean_serialnumber()` 就是做这件事的合适位置。你不需要一个专门的字段（它就是个 `CharField`），但你想要一段特定于表单字段的验证，并且可能还需要清洗/规范化数据。

  此方法的返回值会替换 `cleaned_data` 中已有的值，因此它必须是来自 `cleaned_data` 的该字段的值（即使此方法没有修改它），或者是一个新的清洗后的值。
- 表单子类的 `clean()` 方法可以执行需要访问多个表单字段的验证。你可能会在这里加入诸如“如果提供了字段 `A`，那么字段 `B` 必须包含有效的邮箱地址”之类的检查。如果你愿意，此方法可以返回一个完全不同的字典，它将作为 `cleaned_data` 使用。

  由于在调用 `clean()` 时字段验证方法已经运行完毕，你还可以访问表单的 `errors` 属性，其中包含由各个字段的清洗所引发的所有错误。

  注意，你的 [`Form.clean()`](../api/index.md#django.forms.Form.clean) 覆盖所引发的任何错误都不会关联到任何特定字段。它们会进入一个特殊的“字段”（名为 `__all__`），如果需要，你可以通过 [`non_field_errors()`](../api/index.md#django.forms.Form.non_field_errors) 方法访问它。如果你想把错误附加到表单中的某个特定字段，需要调用 [`add_error()`](../api/index.md#django.forms.Form.add_error)。

  另请注意，覆盖 `ModelForm` 子类的 `clean()` 方法时有一些特殊考虑。（更多信息见 [ModelForm 文档](../../../topics/forms/modelforms/index.md#overriding-modelform-clean-method)）

这些方法按上述顺序运行，一次处理一个字段。也就是说，对表单中的每个字段（按它们在表单定义中声明的顺序），先运行 `Field.clean()` 方法（或其覆盖版本），然后运行 `clean_<fieldname>()`。最后，当所有字段的这两个方法都运行完毕后，无论前面的方法是否引发错误，都会执行 [`Form.clean()`](../api/index.md#django.forms.Form.clean) 方法或其覆盖版本。

下面提供了上述每个方法的示例。

如前所述，这些方法中的任何一个都可以抛出 `ValidationError`。对于任何字段，如果 `Field.clean()` 方法抛出了 `ValidationError`，则不会调用任何特定于该字段的清洗方法。不过，其余所有字段的清洗方法仍会执行。

## 抛出 `ValidationError`

为了让错误消息灵活且易于覆盖，请考虑以下准则：

- 向构造函数提供一个描述性的错误 `code`，以支持不随翻译变化的程序化使用（例如在测试中）：

  ```python
  # Good
  ValidationError(_("Invalid value"), code="invalid")

  # Bad
  ValidationError(_("Invalid value"))
  ```
- 不要把变量强制拼接进消息；而应使用占位符和构造函数的 `params` 参数：

  ```python
  # Good
  ValidationError(
      _("Invalid value: %(value)s"),
      params={"value": "42"},
  )

  # Bad
  ValidationError(_("Invalid value: %s") % value)
  ```
- 使用映射键而不是位置格式化。这样在重写消息时可以按任意顺序放置变量，或者完全省略它们：

  ```python
  # Good
  ValidationError(
      _("Invalid value: %(value)s"),
      params={"value": "42"},
  )

  # Bad
  ValidationError(
      _("Invalid value: %s"),
      params=("42",),
  )
  ```
- 用 `gettext` 包装消息以支持翻译：

  ```python
  # Good
  ValidationError(_("Invalid value"))

  # Bad
  ValidationError("Invalid value")
  ```

综合起来：

```python
raise ValidationError(
    _("Invalid value: %(value)s"),
    code="invalid",
    params={"value": "42"},
)
```

如果你编写可复用的表单、表单字段和模型字段，遵循这些准则尤其必要。

虽然不推荐，但如果你处于验证链的末端（即你的表单 `clean()` 方法），并且你知道自己*绝不会*需要覆盖错误消息，你仍然可以选择更简洁的写法：

```python
ValidationError(_("Invalid value: %s") % value)
```

[`Form.errors.as_data()`](../api/index.md#django.forms.Form.errors.as_data) 和 [`Form.errors.as_json()`](../api/index.md#django.forms.Form.errors.as_json) 方法能从功能完整的 `ValidationError`（带有 `code` 名称和 `params` 字典）中大大受益。

### 抛出多个错误

如果在某个清洗方法中检测到多个错误，并希望把所有这些错误都告知表单提交者，可以把错误列表传给 `ValidationError` 构造函数。

如上所述，推荐传入带有 `code` 和 `params` 的 `ValidationError` 实例列表，不过传入字符串列表也可以：

```python
# Good
raise ValidationError(
    [
        ValidationError(_("Error 1"), code="error1"),
        ValidationError(_("Error 2"), code="error2"),
    ]
)

# Bad
raise ValidationError(
    [
        _("Error 1"),
        _("Error 2"),
    ]
)
```

## 在实践中使用验证

前面几节解释了表单验证的总体工作方式。由于有时通过实际的用法示例来了解各个特性会更容易理解，这里给出了一系列使用前面各个特性的小示例。

### 使用验证器

Django 的表单（和模型）字段支持使用称为验证器的实用函数和类。验证器是一个可调用对象或函数，它接受一个值，在值有效时不返回任何内容，否则抛出 [`ValidationError`](../../exceptions/index.md#django.core.exceptions.ValidationError)。这些可以通过字段的 `validators` 参数传给字段的构造函数，或者通过 `default_validators` 属性定义在 [`Field`](../fields/index.md#django.forms.Field) 类自身上。

验证器可用于验证字段内部的值，让我们看看 Django 的 `SlugField`：

```python
from django.core import validators
from django.forms import CharField

class SlugField(CharField):
    default_validators = [validators.validate_slug]
```

如你所见，`SlugField` 是一个 `CharField`，带有一个自定义的验证器，用于验证提交的文本遵守某些字符规则。这也可以在字段定义时完成，因此：

```python
slug = forms.SlugField()
```

等价于：

```python
slug = forms.CharField(validators=[validators.validate_slug])
```

诸如针对邮箱或正则表达式的验证之类的常见情况，可以用 Django 中已有的验证器类来处理。例如，`validators.validate_slug` 是一个 [`RegexValidator`](../../validators/index.md#django.core.validators.RegexValidator) 的实例，构造时第一个参数是模式：`^[-a-zA-Z0-9_]+\Z`。参见 [编写验证器](../../validators/index.md) 一节，了解已有验证器的列表以及如何编写验证器的示例。

### 表单字段的默认清洗

我们先创建一个自定义表单字段，验证其输入是包含逗号分隔邮箱地址的字符串。完整的类如下所示：

```python
from django import forms
from django.core.validators import validate_email

class MultiEmailField(forms.Field):
    def to_python(self, value):
        """Normalize data to a list of strings."""
        # Return an empty list if no input was given.
        if not value:
            return []
        return value.split(",")

    def validate(self, value):
        """Check if value consists only of valid emails."""
        # Use the parent's handling of required fields, etc.
        super().validate(value)
        for email in value:
            validate_email(email)
```

每个使用此字段的表单，在能用该字段的数据做任何事之前都会先运行这些方法。这是特定于这类字段的清洗，与它随后如何被使用无关。

我们来创建一个 `ContactForm` 来演示你会如何使用这个字段：

```python
class ContactForm(forms.Form):
    subject = forms.CharField(max_length=100)
    message = forms.CharField()
    contact_email = forms.EmailField()
    recipients = MultiEmailField()
    urgent = forms.BooleanField(required=False)
```

像使用任何其他表单字段一样使用 `MultiEmailField`。当对表单调用 `is_valid()` 方法时，`MultiEmailField.clean()` 方法会作为清洗过程的一部分被运行，而它又会调用自定义的 `to_python()` 和 `validate()` 方法。

### 清洗特定的字段属性

接着上一个示例，假设在我们的 `ContactForm` 中，我们想确保 `recipients` 字段只包含 `@example.com` 的地址。这是特定于我们表单的验证，所以我们不想把它放进通用的 `MultiEmailField` 类中。而是编写一个作用于 `recipients` 字段的清洗方法，如下所示：

```python
from django import forms
from django.core.exceptions import ValidationError

class ContactForm(forms.Form):
    # Everything as before.
    ...

    def clean_recipients(self):
        data = self.cleaned_data["recipients"]
        if not all(email.endswith("@example.com") for email in data):
            raise ValidationError("All recipients must be @example.com.")

        # Always return a value to use as the new cleaned data, even if
        # this method didn't change it.
        return data
```

### 清洗和验证相互依赖的字段

假设我们给联系表单再加一个要求：如果 `urgent` 字段为 `True`，那么 `subject` 必须包含 `"help"`。我们同时验证多个字段，所以表单的 [`clean()`](../api/index.md#django.forms.Form.clean) 方法是做这件事的好地方。注意这里说的是表单上的 `clean()` 方法，而之前我们写的是字段上的 `clean()` 方法。在确定去哪里验证时，把字段和表单的区别弄清楚很重要。字段是单个数据点，表单是字段的集合。

当表单的 `clean()` 方法被调用时，所有单独的字段清洗方法都已经运行完毕（即前面两节的内容），所以 `self.cleaned_data` 中已经填入了到目前为止仍然存活的数据。因此你还需要记得考虑到这一点：你想验证的字段可能没有通过最初的单字段检查。

从这一步报告错误有两种方式。可能最常见的做法是在表单顶部显示错误。要创建这样的错误，你可以从 `clean()` 方法中抛出 `ValidationError`。例如：

```python
from django import forms
from django.core.exceptions import ValidationError

class ContactForm(forms.Form):
    # Everything as before.
    ...

    def clean(self):
        cleaned_data = super().clean()
        urgent = cleaned_data.get("urgent")
        subject = cleaned_data.get("subject")

        if urgent and subject:
            # Only do something if both fields are valid so far.
            if "help" not in subject:
                raise ValidationError(
                    "Must put 'help' in the subject for urgent requests."
                )
```

在这段代码中，如果抛出了验证错误，表单会在顶部（通常如此）显示一条描述问题的错误消息。这类错误是非字段错误，在模板中用 `{{ form.non_field_errors }}` 显示。

示例代码中对 `super().clean()` 的调用确保了父类中的任何验证逻辑得以保留。如果你的表单继承的另一个表单在其 `clean()` 方法中不返回 `cleaned_data` 字典（这样做是可选的），那就不要把 `cleaned_data` 赋值为 `super()` 调用的结果，而应使用 `self.cleaned_data`：

```python
def clean(self):
    super().clean()
    urgent = self.cleaned_data.get("urgent")
    ...
```

报告验证错误的第二种做法可能是把错误消息赋给某个字段。在这种情况下，我们把错误消息同时赋给表单显示中的“subject”行和“urgent”行。在实践中这样做时要小心，因为它可能导致令人困惑的表单输出。我们在这里展示的是可能的做法，具体怎样在你的情形中有效，就留给你和你的设计师去确定。我们的新代码（替换之前的示例）如下所示：

```python
from django import forms

class ContactForm(forms.Form):
    # Everything as before.
    ...

    def clean(self):
        cleaned_data = super().clean()
        urgent = cleaned_data.get("urgent")
        subject = cleaned_data.get("subject")

        if urgent and subject and "help" not in subject:
            self.add_error(
                "subject", "Must put 'help' in the subject for urgent requests."
            )
            self.add_error(
                "urgent", "Must not mark urgent unless 'help' is in the subject."
            )
```

`add_error()` 的第二个参数可以是字符串，最好是一个 `ValidationError` 实例。更多细节见 [抛出 ValidationError](#raising-validation-error)。注意 `add_error()` 会自动从 `cleaned_data` 中移除该字段。
