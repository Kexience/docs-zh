---
source_url: https://docs.djangoproject.com/en/6.1/ref/validators/
source_hash: sha256:346b35ebe1a2207f9466ecf34c8b00c727d31f895573d4e071afc83ec308df94
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 验证器

## 编写验证器

验证器是一个可调用对象，它接收一个值，并在该值不满足某些条件时抛出 [`ValidationError`](../exceptions/index.md#django.core.exceptions.ValidationError)。验证器可用于在不同类型的字段之间复用验证逻辑。

例如，下面是一个只允许偶数的验证器：

```python
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _

def validate_even(value):
    if value % 2 != 0:
        raise ValidationError(
            _("%(value)s is not an even number"),
            params={"value": value},
        )
```

你可以通过字段的 [`validators`](../models/fields/index.md#django.db.models.Field.validators) 参数把它添加到模型字段上：

```python
from django.db import models

class MyModel(models.Model):
    even_field = models.IntegerField(validators=[validate_even])
```

由于值在验证器运行之前会被转换成 Python 对象，你甚至可以在表单中使用同一个验证器：

```python
from django import forms

class MyForm(forms.Form):
    even_field = forms.IntegerField(validators=[validate_even])
```

对于更复杂或可配置的验证器，你也可以使用带 `__call__()` 方法的类。例如，[`RegexValidator`](#django.core.validators.RegexValidator) 就使用了这种技巧。如果基于类的验证器用在 [`validators`](../models/fields/index.md#django.db.models.Field.validators) 模型字段选项中，你应该通过添加 [deconstruct()](../../topics/migrations/index.md#custom-deconstruct-method) 和 `__eq__()` 方法，确保它可以[被迁移框架序列化](../../topics/migrations/index.md#migration-serializing)。

## 验证器如何运行

关于验证器在表单中如何运行，请参阅[表单验证](../forms/validation/index.md)以获取更多信息；关于验证器在模型中如何运行，请参阅[验证对象](../models/instances/index.md#validating-objects)。注意，保存模型时验证器不会自动运行，但如果你使用的是 [`ModelForm`](../../topics/forms/modelforms/index.md#django.forms.ModelForm)，它会在表单所包含的任何字段上运行你的验证器。关于模型验证如何与表单交互，请参阅 [ModelForm 文档](../../topics/forms/modelforms/index.md)。

## 内置验证器

[`django.core.validators`](#module-django.core.validators) 模块包含一组可用于模型字段和表单字段的可调用验证器。它们在内部使用，但也可以用于你自己的字段。它们可以与自定义的 `field.clean()` 方法配合使用，也可以替代该方法。

### `RegexValidator`

**class RegexValidator(*regex=None*, *message=None*, *code=None*, *inverse_match=None*, *flags=0*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/core/validators.py#L20)**

**参数：**

- **regex** – 如果不是 `None`，则覆盖 [`regex`](#django.core.validators.RegexValidator.regex)。可以是正则表达式字符串或预编译的正则表达式。
- **message** – 如果不是 `None`，则覆盖 [`message`](#django.core.validators.RegexValidator.message)。
- **code** – 如果不是 `None`，则覆盖 [`code`](#django.core.validators.RegexValidator.code)。
- **inverse_match** – 如果不是 `None`，则覆盖 [`inverse_match`](#django.core.validators.RegexValidator.inverse_match)。
- **flags** – 如果不是 `None`，则覆盖 [`flags`](#django.core.validators.RegexValidator.flags)。在这种情况下，[`regex`](#django.core.validators.RegexValidator.regex) 必须是正则表达式字符串，否则会抛出 [`TypeError`](https://docs.python.org/3/builtins/exceptions.html#TypeError)。

[`RegexValidator`](#django.core.validators.RegexValidator) 使用 [`re.search()`](https://docs.python.org/3/library/re.html#re.search) 在提供的 `value` 中搜索给定的正则表达式。默认情况下，如果 **没有** 找到匹配，则抛出带有 [`message`](#django.core.validators.RegexValidator.message) 和 [`code`](#django.core.validators.RegexValidator.code) 的 [`ValidationError`](../exceptions/index.md#django.core.exceptions.ValidationError)。把 [`inverse_match`](#django.core.validators.RegexValidator.inverse_match) 设为 `True` 可以反转其行为，此时当 **找到** 匹配时才抛出 [`ValidationError`](../exceptions/index.md#django.core.exceptions.ValidationError)。

**regex**

要在提供的 `value` 中使用 [`re.search()`](https://docs.python.org/3/library/re.html#re.search) 搜索的正则表达式模式。它可以是字符串，也可以是用 [`re.compile()`](https://docs.python.org/3/library/re.html#re.compile) 创建的预编译正则表达式。默认为空字符串，它会在任何可能的 `value` 中被找到。

**message**

验证失败时 [`ValidationError`](../exceptions/index.md#django.core.exceptions.ValidationError) 所使用的错误消息。默认为 `"Enter a valid value"`。

**code**

验证失败时 [`ValidationError`](../exceptions/index.md#django.core.exceptions.ValidationError) 所使用的错误代码。默认为 `"invalid"`。

**inverse_match**

[`regex`](#django.core.validators.RegexValidator.regex) 的匹配模式。默认为 `False`。

**flags**

编译正则表达式字符串 [`regex`](#django.core.validators.RegexValidator.regex) 时使用的[正则标志](https://docs.python.org/3/library/re.html#contents-of-module-re)。如果 [`regex`](#django.core.validators.RegexValidator.regex) 是预编译的正则表达式，而 [`flags`](#django.core.validators.RegexValidator.flags) 被覆盖，则抛出 [`TypeError`](https://docs.python.org/3/builtins/exceptions.html#TypeError)。默认为 `0`。

### `EmailValidator`

**class EmailValidator(*message=None*, *code=None*, *allowlist=None*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/core/validators.py#L210)**

**参数：**

- **message** – 如果不是 `None`，则覆盖 [`message`](#django.core.validators.EmailValidator.message)。
- **code** – 如果不是 `None`，则覆盖 [`code`](#django.core.validators.EmailValidator.code)。
- **allowlist** – 如果不是 `None`，则覆盖 [`allowlist`](#django.core.validators.EmailValidator.allowlist)。

[`EmailValidator`](#django.core.validators.EmailValidator) 确保某个值看起来像电子邮件地址，如果不像，则抛出带有 [`message`](#django.core.validators.EmailValidator.message) 和 [`code`](#django.core.validators.EmailValidator.code) 的 [`ValidationError`](../exceptions/index.md#django.core.exceptions.ValidationError)。长度超过 320 个字符的值始终被视为无效。

**message**

验证失败时 [`ValidationError`](../exceptions/index.md#django.core.exceptions.ValidationError) 所使用的错误消息。默认为 `"Enter a valid email address"`。

**code**

验证失败时 [`ValidationError`](../exceptions/index.md#django.core.exceptions.ValidationError) 所使用的错误代码。默认为 `"invalid"`。

**allowlist**

电子邮件域名的允许列表。默认情况下，使用一个正则表达式（`domain_regex` 属性）来验证 `@` 符号之后出现的任何内容。然而，如果该字符串出现在 `allowlist` 中，则跳过这项验证。如果未提供，默认的 `allowlist` 是 `['localhost']`。其他不含点的域名无法通过验证，因此你需要按需把它们加入 `allowlist`。

### `DomainNameValidator`

**class DomainNameValidator(*accept_idna=True*, *message=None*, *code=None*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/core/validators.py#L69)**

[`RegexValidator`](#django.core.validators.RegexValidator) 的子类，确保某个值看起来像域名。长度超过 255 个字符的值始终被视为无效。IP 地址不被接受为有效域名。

除了父类 [`RegexValidator`](#django.core.validators.RegexValidator) 的可选参数之外，`DomainNameValidator` 还接受一个额外的可选属性：

**accept_idna**

决定是否接受国际化域名，即包含非 ASCII 字符的域名。默认为 `True`。

### `URLValidator`

**class URLValidator(*schemes=None*, *regex=None*, *message=None*, *code=None*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/core/validators.py#L130)**

[`RegexValidator`](#django.core.validators.RegexValidator) 的子类，确保某个值看起来像 URL，如果不像则抛出代码为 `'invalid'` 的错误。长度超过 [`max_length`](#django.core.validators.URLValidator.max_length) 个字符的值始终被视为无效。

回环地址和保留的 IP 空间被视为有效。字面 IPv6 地址（[**RFC 3986 第 3.2.2 节**](https://datatracker.ietf.org/doc/html/rfc3986.html#section-3.2.2)）和 Unicode 域名都受支持。

除了父类 [`RegexValidator`](#django.core.validators.RegexValidator) 的可选参数之外，`URLValidator` 还接受一个额外的可选属性：

**schemes**

用于验证的 URL/URI 方案列表。如果未提供，默认列表是 `['http', 'https', 'ftp', 'ftps']`。作为参考，IANA 网站提供了[有效 URI 方案](https://www.iana.org/assignments/uri-schemes/uri-schemes.xhtml)的完整列表。

> **警告**
>
> 以 `file:///` 开头的值即使提供了 `file` 方案也无法通过验证。有效的值必须包含主机。

**max_length**

可被视为有效的值的最大长度。默认为 2048 个字符。

### `validate_email`

**validate_email**

一个未做任何定制的 [`EmailValidator`](#django.core.validators.EmailValidator) 实例。

### `validate_domain_name`

**validate_domain_name**

一个未做任何定制的 [`DomainNameValidator`](#django.core.validators.DomainNameValidator) 实例。

### `validate_slug`

**validate_slug**

一个 [`RegexValidator`](#django.core.validators.RegexValidator) 实例，确保某个值仅由字母、数字、下划线或连字符组成。

### `validate_unicode_slug`

**validate_unicode_slug**

一个 [`RegexValidator`](#django.core.validators.RegexValidator) 实例，确保某个值仅由 Unicode 字母、数字、下划线或连字符组成。

### `validate_ipv4_address`

**validate_ipv4_address[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/core/validators.py#L304)**

一个 [`RegexValidator`](#django.core.validators.RegexValidator) 实例，确保某个值看起来像 IPv4 地址。

### `validate_ipv6_address`

**validate_ipv6_address[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/core/validators.py#L315)**

使用 `django.utils.ipv6` 检查 IPv6 地址的有效性。

### `validate_ipv46_address`

**validate_ipv46_address[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/core/validators.py#L324)**

同时使用 `validate_ipv4_address` 和 `validate_ipv6_address`，确保某个值是有效的 IPv4 或 IPv6 地址。

### `validate_comma_separated_integer_list`

**validate_comma_separated_integer_list**

一个 [`RegexValidator`](#django.core.validators.RegexValidator) 实例，确保某个值是以逗号分隔的整数列表。

### `int_list_validator`

**int_list_validator(*sep=','*, *message=None*, *code='invalid'*, *allow_negative=False*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/core/validators.py#L363)**

返回一个 [`RegexValidator`](#django.core.validators.RegexValidator) 实例，确保字符串由以 `sep` 分隔的整数组成。当 `allow_negative` 为 `True` 时允许负整数。

### `MaxValueValidator`

**class MaxValueValidator(*limit_value*, *message=None*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/core/validators.py#L415)**

如果 `value` 大于 `limit_value`（它可以是可调用对象），则抛出代码为 `'max_value'` 的 [`ValidationError`](../exceptions/index.md#django.core.exceptions.ValidationError)。

### `MinValueValidator`

**class MinValueValidator(*limit_value*, *message=None*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/core/validators.py#L424)**

如果 `value` 小于 `limit_value`（它可以是可调用对象），则抛出代码为 `'min_value'` 的 [`ValidationError`](../exceptions/index.md#django.core.exceptions.ValidationError)。

### `MaxLengthValidator`

**class MaxLengthValidator(*limit_value*, *message=None*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/core/validators.py#L489)**

如果 `value` 的长度大于 `limit_value`（它可以是可调用对象），则抛出代码为 `'max_length'` 的 [`ValidationError`](../exceptions/index.md#django.core.exceptions.ValidationError)。

### `MinLengthValidator`

**class MinLengthValidator(*limit_value*, *message=None*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/core/validators.py#L471)**

如果 `value` 的长度小于 `limit_value`（它可以是可调用对象），则抛出代码为 `'min_length'` 的 [`ValidationError`](../exceptions/index.md#django.core.exceptions.ValidationError)。

### `DecimalValidator`

**class DecimalValidator(*max_digits*, *decimal_places*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/core/validators.py#L507)**

抛出带有以下代码的 [`ValidationError`](../exceptions/index.md#django.core.exceptions.ValidationError)：

- 如果数字位数大于 `max_digits`，则为 `'max_digits'`。
- 如果小数位数大于 `decimal_places`，则为 `'max_decimal_places'`。
- 如果整数位数大于 `max_digits` 与 `decimal_places` 之差，则为 `'max_whole_digits'`。

### `FileExtensionValidator`

**class FileExtensionValidator(*allowed_extensions*, *message*, *code*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/core/validators.py#L595)**

如果 `value.name`（`value` 是一个 [`File`](../files/file/index.md#django.core.files.File)）的扩展名未在 `allowed_extensions` 中找到，则抛出代码为 `'invalid_extension'` 的 [`ValidationError`](../exceptions/index.md#django.core.exceptions.ValidationError)。扩展名会与 `allowed_extensions` 做不区分大小写的比较。

> **警告**
>
> 不要依赖文件扩展名的验证来判断文件类型。无论文件包含什么数据，文件都可以被重命名为任意扩展名。

### `validate_image_file_extension`

**validate_image_file_extension[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/core/validators.py#L649)**

使用 Pillow 确保 `value.name`（`value` 是一个 [`File`](../files/file/index.md#django.core.files.File)）具有[有效的图片扩展名](https://pillow.readthedocs.io/en/latest/handbook/image-file-formats.html)。

### `ProhibitNullCharactersValidator`

**class ProhibitNullCharactersValidator(*message=None*, *code=None*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/core/validators.py#L656)**

如果 `str(value)` 包含一个或多个空字符（`'\x00'`），则抛出 [`ValidationError`](../exceptions/index.md#django.core.exceptions.ValidationError)。

**参数：**

- **message** – 如果不是 `None`，则覆盖 [`message`](#django.core.validators.ProhibitNullCharactersValidator.message)。
- **code** – 如果不是 `None`，则覆盖 [`code`](#django.core.validators.ProhibitNullCharactersValidator.code)。

**message**

验证失败时 [`ValidationError`](../exceptions/index.md#django.core.exceptions.ValidationError) 所使用的错误消息。默认为 `"Null characters are not allowed."`。

**code**

验证失败时 [`ValidationError`](../exceptions/index.md#django.core.exceptions.ValidationError) 所使用的错误代码。默认为 `"null_characters_not_allowed"`。

### `StepValueValidator`

**class StepValueValidator(*limit_value*, *message=None*, *offset=None*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/core/validators.py#L433)**

如果 `value` 不是 `limit_value` 的整数倍，则抛出代码为 `'step_size'` 的 [`ValidationError`](../exceptions/index.md#django.core.exceptions.ValidationError)；`limit_value` 可以是浮点数、整数或十进制值，也可以是可调用对象。设置了 `offset` 时，验证是对 `limit_value` 加上 `offset` 进行的。例如，对于 `StepValueValidator(3, offset=1.4)`，有效值包括 `1.4`、`4.4`、`7.4`、`10.4` 等。
