---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/postgres/forms/
source_hash: sha256:8f6dd1cc59394b6becb49318f2a83cf2f8acf9fc5f956cfd151c9d7f5514f660
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# PostgreSQL 特有的表单字段和部件

所有这些字段和部件都可从 `django.contrib.postgres.forms` 模块获得。

## 字段

### `SimpleArrayField`

**class SimpleArrayField(*base_field*, *delimiter=','*, *max_length=None*, *min_length=None*)**

一个映射到数组的字段。它表示为 HTML `<input>`。

**base_field**

这是必需参数。

它指定数组底层的表单字段。它不用于渲染任何 HTML，但用于处理提交的数据并验证它们。例如：

```pycon
>>> from django import forms
>>> from django.contrib.postgres.forms import SimpleArrayField

>>> class NumberListForm(forms.Form):
...     numbers = SimpleArrayField(forms.IntegerField())
...

>>> form = NumberListForm({"numbers": "1,2,3"})
>>> form.is_valid()
True
>>> form.cleaned_data
{'numbers': [1, 2, 3]}

>>> form = NumberListForm({"numbers": "1,2,a"})
>>> form.is_valid()
False
```

**delimiter**

这是可选参数，默认为逗号：`,`。这个值用于拆分提交的数据。它允许你为多维数据链式使用 `SimpleArrayField`：

```pycon
>>> from django import forms
>>> from django.contrib.postgres.forms import SimpleArrayField

>>> class GridForm(forms.Form):
...     places = SimpleArrayField(SimpleArrayField(IntegerField()), delimiter="|")
...

>>> form = GridForm({"places": "1,2|2,1|4,3"})
>>> form.is_valid()
True
>>> form.cleaned_data
{'places': [[1, 2], [2, 1], [4, 3]]}
```

> **注意**
>
> 该字段不支持对分隔符进行转义，因此当分隔符是底层字段中的有效字符时要格外小心。分隔符不必只有一个字符。

**max_length**

这是可选参数，用于验证数组不超过指定长度。

**min_length**

这是可选参数，用于验证数组至少达到指定长度。

> **对用户友好的表单**
>
> 在大多数情况下，`SimpleArrayField` 并不特别对用户友好，但它是把客户端部件的数据格式化后提交到服务器的一种有用方式。

### `SplitArrayField`

**class SplitArrayField(*base_field*, *size*, *remove_trailing_nulls=False*)**

该字段通过把底层字段重复固定次数来处理数组。

**base_field**

这是必需参数。它指定要重复的表单字段。

**size**

这是底层字段将被使用的固定次数。

**remove_trailing_nulls**

默认情况下，这被设为 `False`。当为 `False` 时，重复字段的每个值都会被保存。当设为 `True` 时，结果中任何位于末尾的空白值都会被去除。如果底层字段的 `required=True`，而 `remove_trailing_nulls` 为 `True`，那么只允许在末尾出现 null 值，且它们会被去除。

一些示例：

```python
SplitArrayField(IntegerField(required=True), size=3, remove_trailing_nulls=False)

["1", "2", "3"]  # -> [1, 2, 3]
["1", "2", ""]  # -> ValidationError - third entry required.
["1", "", "3"]  # -> ValidationError - second entry required.
["", "2", ""]  # -> ValidationError - first and third entries required.

SplitArrayField(IntegerField(required=False), size=3, remove_trailing_nulls=False)

["1", "2", "3"]  # -> [1, 2, 3]
["1", "2", ""]  # -> [1, 2, None]
["1", "", "3"]  # -> [1, None, 3]
["", "2", ""]  # -> [None, 2, None]

SplitArrayField(IntegerField(required=True), size=3, remove_trailing_nulls=True)

["1", "2", "3"]  # -> [1, 2, 3]
["1", "2", ""]  # -> [1, 2]
["1", "", "3"]  # -> ValidationError - second entry required.
["", "2", ""]  # -> ValidationError - first entry required.

SplitArrayField(IntegerField(required=False), size=3, remove_trailing_nulls=True)

["1", "2", "3"]  # -> [1, 2, 3]
["1", "2", ""]  # -> [1, 2]
["1", "", "3"]  # -> [1, None, 3]
["", "2", ""]  # -> [None, 2]
```

### `HStoreField`

**class HStoreField**

一个接受 [`HStoreField`](../fields/index.md#django.contrib.postgres.fields.HStoreField) 的 JSON 编码数据的字段。它把所有值（null 除外）转换为字符串。它表示为 HTML `<textarea>`。

> **对用户友好的表单**
>
> 在大多数情况下，`HStoreField` 并不特别对用户友好，但它是把客户端部件的数据格式化后提交到服务器的一种有用方式。

> **注意**
>
> 有时，要求或限制某个字段可用的键会很有用。这可以通过 [`KeysValidator`](../validators/index.md#django.contrib.postgres.validators.KeysValidator) 实现。

### 范围字段

这一组字段在接收范围数据方面具有相似的功能。它们基于 [`MultiValueField`](../../../forms/fields/index.md#django.forms.MultiValueField)。它们把省略的一个值视为无界的范围。它们还会验证下界不大于上界。所有这些字段都使用 [`RangeWidget`](#django.contrib.postgres.forms.RangeWidget)。

#### `IntegerRangeField`

**class IntegerRangeField**

基于 [`IntegerField`](../../../forms/fields/index.md#django.forms.IntegerField)，把其输入转换为 `django.db.backends.postgresql.psycopg_any.NumericRange`。是 [`IntegerRangeField`](../fields/index.md#django.contrib.postgres.fields.IntegerRangeField) 和 [`BigIntegerRangeField`](../fields/index.md#django.contrib.postgres.fields.BigIntegerRangeField) 的默认值。

#### `DecimalRangeField`

**class DecimalRangeField**

基于 [`DecimalField`](../../../forms/fields/index.md#django.forms.DecimalField)，把其输入转换为 `django.db.backends.postgresql.psycopg_any.NumericRange`。是 [`DecimalRangeField`](../fields/index.md#django.contrib.postgres.fields.DecimalRangeField) 的默认值。

#### `DateTimeRangeField`

**class DateTimeRangeField**

基于 [`DateTimeField`](../../../forms/fields/index.md#django.forms.DateTimeField)，把其输入转换为 `django.db.backends.postgresql.psycopg_any.DateTimeTZRange`。是 [`DateTimeRangeField`](../fields/index.md#django.contrib.postgres.fields.DateTimeRangeField) 的默认值。

#### `DateRangeField`

**class DateRangeField**

基于 [`DateField`](../../../forms/fields/index.md#django.forms.DateField)，把其输入转换为 `django.db.backends.postgresql.psycopg_any.DateRange`。是 [`DateRangeField`](../fields/index.md#django.contrib.postgres.fields.DateRangeField) 的默认值。

## 部件

### `RangeWidget`

**class RangeWidget(*base_widget*, *attrs=None*)**

所有范围字段使用的部件。基于 [`MultiWidget`](../../../forms/widgets/index.md#django.forms.MultiWidget)。

[`RangeWidget`](#django.contrib.postgres.forms.RangeWidget) 有一个必需参数：

**base_widget**

一个 [`RangeWidget`](#django.contrib.postgres.forms.RangeWidget) 由 `base_widget` 的二元组构成。

**decompress(*value*)**

接收字段的一个“压缩”值，例如 [`DateRangeField`](../fields/index.md#django.contrib.postgres.fields.DateRangeField) 的值，并返回表示下界和上界的元组。
