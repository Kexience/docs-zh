---
source_url: https://docs.djangoproject.com/en/6.1/ref/forms/models/
source_hash: sha256:a8d7b4d75a0012f80d79ca616903d9f2123c5395f0484b70133acca845f31762
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 模型表单

`ModelForm` API 参考。关于使用 `ModelForm` 的入门材料，请参阅 [从模型创建表单](../../../topics/forms/modelforms/index.md) 主题指南。

## 模型表单的 `Meta` API

**class ModelFormOptions[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/models.py#L260)**

`_meta` API 用于构建反映某个 Django 模型的表单。它可以通过每个模型表单的 `_meta` 属性访问，是一个 `django.forms.models.ModelFormOptions` 实例。

生成表单的结构可以通过在内层 `Meta` 类上以属性形式定义元数据选项来自定义。例如：

```python
from django.forms import ModelForm
from myapp.models import Book

class BookForm(ModelForm):
    class Meta:
        model = Book
        fields = ["title", "author"]
        help_texts = {
            "title": "The title of the book",
            "author": "The author of the book",
        }
        # ... other attributes
```

必需的属性是 [`model`](#django.forms.ModelFormOptions.model)，以及 [`fields`](#django.forms.ModelFormOptions.fields) 或 [`exclude`](#django.forms.ModelFormOptions.exclude) 之一。其他所有 `Meta` 属性都是可选的。

除了 [`localized_fields`](#django.forms.ModelFormOptions.localized_fields) 和 [`formfield_callback`](#django.forms.ModelFormOptions.formfield_callback) 之外，可选属性都期望一个把模型字段名映射到值的字典。任何未在字典中定义的字段都会回退到该字段的默认值。

> **无效的字段名**
>
> 可选字典属性中的无效或已排除的字段名不会产生任何效果，因为未包含的字段不会被访问。

> **无效的 Meta 类属性**
>
> 你可以在 `Meta` 类上定义任何属性。拼写错误或不正确的属性名不会引发错误。

### `error_messages`

**ModelFormOptions.error_messages**

一个字典，把模型字段名映射到一个字典，后者把错误消息键（`null`、`blank`、`invalid`、`unique` 等）映射到自定义错误消息。

当未指定某个字段时，Django 会回退到该模型字段的 [`django.db.models.Field.error_messages`](../../models/fields/index.md#django.db.models.Field.error_messages)，最后回退到该字段类型的默认错误消息。

### `exclude`

**ModelFormOptions.exclude**

要从表单中排除的 [`model`](#django.forms.ModelFormOptions.model) 字段名的元组或列表。

必须设置 [`fields`](#django.forms.ModelFormOptions.fields) 或 [`exclude`](#django.forms.ModelFormOptions.exclude) 之一。如果两者都未设置，将抛出 [`ImproperlyConfigured`](../../exceptions/index.md#django.core.exceptions.ImproperlyConfigured) 异常。如果设置了 [`exclude`](#django.forms.ModelFormOptions.exclude) 而未设置 [`fields`](#django.forms.ModelFormOptions.fields)，则除 [`exclude`](#django.forms.ModelFormOptions.exclude) 中指定的字段之外，所有模型字段都会包含在表单中。

### `field_classes`

**ModelFormOptions.field_classes**

一个字典，把模型字段名映射到一个 [`Field`](../fields/index.md#django.forms.Field) 类，该类会覆盖模型字段的 [`Field.formfield()`](../../models/fields/index.md#django.db.models.Field.formfield) 方法中使用的 `form_class`。

当未指定某个字段时，Django 会回退到该模型字段的 [默认字段类](../../../topics/forms/modelforms/index.md#model-form-field-types)。

### `fields`

**ModelFormOptions.fields**

要包含在表单中的 [`model`](#django.forms.ModelFormOptions.model) 字段名的元组或列表。值 `'__all__'` 可用于指定应包含所有字段。

如果有任何字段在 [`exclude`](#django.forms.ModelFormOptions.exclude) 中指定，那么即使它在 [`fields`](#django.forms.ModelFormOptions.fields) 中指定，也不会包含在表单中。

必须设置 [`fields`](#django.forms.ModelFormOptions.fields) 或 [`exclude`](#django.forms.ModelFormOptions.exclude) 之一。如果两者都未设置，将抛出 [`ImproperlyConfigured`](../../exceptions/index.md#django.core.exceptions.ImproperlyConfigured) 异常。

### `formfield_callback`

**ModelFormOptions.formfield_callback**

一个函数或可调用对象，接受一个模型字段并返回一个 [`django.forms.Field`](../fields/index.md#django.forms.Field) 对象。

### `help_texts`

**ModelFormOptions.help_texts**

一个字典，把模型字段名映射到帮助文本字符串。

当未指定某个字段时，Django 会回退到该模型字段的 [`help_text`](../../models/fields/index.md#django.db.models.Field.help_text)。

### `labels`

**ModelFormOptions.labels**

一个字典，把模型字段名映射到标签字符串。

当未指定某个字段时，Django 会回退到该模型字段的 [`verbose_name`](../../models/fields/index.md#django.db.models.Field.verbose_name)，然后再回退到该字段的属性名。

### `localized_fields`

**ModelFormOptions.localized_fields**

要本地化的 [`model`](#django.forms.ModelFormOptions.model) 字段名的元组或列表。值 `'__all__'` 可用于指定应本地化所有字段。

默认情况下，表单字段不会本地化，详见 [启用字段本地化](../../../topics/forms/modelforms/index.md#modelforms-enabling-localization-of-fields)。

### `model`

**ModelFormOptions.model**

必需。[`ModelForm`](../../../topics/forms/modelforms/index.md#django.forms.ModelForm) 所使用的 [`django.db.models.Model`](../../models/instances/index.md#django.db.models.Model)。

### `widgets`

**ModelFormOptions.widgets**

一个字典，把模型字段名映射到一个 [`django.forms.Widget`](../widgets/index.md#django.forms.Widget)。

当未指定某个字段时，Django 会回退到该类 [`django.db.models.Field`](../../models/fields/index.md#django.db.models.Field) 的默认组件。

## 模型表单工厂函数

### `modelform_factory`

**modelform_factory(*model*, *form=ModelForm*, *fields=None*, *exclude=None*, *formfield_callback=None*, *widgets=None*, *localized_fields=None*, *labels=None*, *help_texts=None*, *error_messages=None*, *field_classes=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/models.py#L589)**

为给定的 `model` 返回一个 [`ModelForm`](../../../topics/forms/modelforms/index.md#django.forms.ModelForm) 类。你可以选择传入一个 `form` 参数，作为构建 `ModelForm` 的起点。

`fields` 是可选的字段名列表。如果提供，则返回的字段中只包含这些命名的字段。

`exclude` 是可选的字段名列表。如果提供，则这些命名的字段会被排除在返回的字段之外，即使它们也列在 `fields` 参数中。

`formfield_callback` 是一个可调用对象，接受一个模型字段并返回一个表单字段。

`widgets` 是一个把模型字段名映射到组件的字典。

`localized_fields` 是应当本地化的字段名列表。

`labels` 是一个把模型字段名映射到标签的字典。

`help_texts` 是一个把模型字段名映射到帮助文本的字典。

`error_messages` 是一个把模型字段名映射到错误消息字典的字典。

`field_classes` 是一个把模型字段名映射到表单字段类的字典。

用法示例请参阅 [ModelForm 工厂函数](../../../topics/forms/modelforms/index.md#modelforms-factory)。

你必须明确提供字段列表，方式是通过关键字参数 `fields` 或 `exclude`，或者通过表单内层 `Meta` 类上对应的属性。更多信息请参阅 [选择要使用的字段](../../../topics/forms/modelforms/index.md#modelforms-selecting-fields)。完全省略要使用的字段的定义将导致 [`ImproperlyConfigured`](../../exceptions/index.md#django.core.exceptions.ImproperlyConfigured) 异常。

### `modelformset_factory`

**modelformset_factory(*model*, *form=ModelForm*, *formfield_callback=None*, *formset=BaseModelFormSet*, *extra=1*, *can_delete=False*, *can_order=False*, *max_num=None*, *fields=None*, *exclude=None*, *widgets=None*, *validate_max=False*, *localized_fields=None*, *labels=None*, *help_texts=None*, *error_messages=None*, *min_num=None*, *validate_min=False*, *field_classes=None*, *absolute_max=None*, *can_delete_extra=True*, *renderer=None*, *edit_only=False*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/models.py#L1041)**

为给定的 `model` 类返回一个 `FormSet` 类。

参数 `model`、`form`、`fields`、`exclude`、`formfield_callback`、`widgets`、`localized_fields`、`labels`、`help_texts`、`error_messages` 和 `field_classes` 都会传给 [`modelform_factory()`](#django.forms.models.modelform_factory)。

参数 `formset`、`extra`、`can_delete`、`can_order`、`max_num`、`validate_max`、`min_num`、`validate_min`、`absolute_max`、`can_delete_extra` 和 `renderer` 都会传给 [`formset_factory()`](../formsets/index.md#django.forms.formsets.formset_factory)。详情见 [表单集](../../../topics/forms/formsets/index.md)。

`edit_only` 参数允许 [阻止创建新对象](../../../topics/forms/modelforms/index.md#model-formsets-edit-only)。

用法示例请参阅 [模型表单集](../../../topics/forms/modelforms/index.md#model-formsets)。

### `inlineformset_factory`

**inlineformset_factory(*parent_model*, *model*, *form=ModelForm*, *formset=BaseInlineFormSet*, *fk_name=None*, *fields=None*, *exclude=None*, *extra=3*, *can_order=False*, *can_delete=True*, *max_num=None*, *formfield_callback=None*, *widgets=None*, *validate_max=False*, *localized_fields=None*, *labels=None*, *help_texts=None*, *error_messages=None*, *min_num=None*, *validate_min=False*, *field_classes=None*, *absolute_max=None*, *can_delete_extra=True*, *renderer=None*, *edit_only=False*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/models.py#L1308)**

使用 [`modelformset_factory()`](#django.forms.models.modelformset_factory) 返回一个 `InlineFormSet`，其默认值为 `formset=`[`BaseInlineFormSet`](../../../topics/forms/modelforms/index.md#django.forms.models.BaseInlineFormSet)、`can_delete=True` 和 `extra=3`。

如果你的模型对 `parent_model` 有多个 [`ForeignKey`](../../models/fields/index.md#django.db.models.ForeignKey)，你必须指定一个 `fk_name`。

用法示例请参阅 [内联表单集](../../../topics/forms/modelforms/index.md#inline-formsets)。
