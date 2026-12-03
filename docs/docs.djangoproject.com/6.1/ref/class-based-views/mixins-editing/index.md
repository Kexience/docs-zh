---
source_url: https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-editing/
source_hash: sha256:86db953c9dded2617c5fd647b32a16f5ef5159e764001f36ae72f01e044983d7
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 编辑 mixin

以下 mixin 用于构造 Django 的编辑视图：

- [`django.views.generic.edit.FormMixin`](#django.views.generic.edit.FormMixin)
- [`django.views.generic.edit.ModelFormMixin`](#django.views.generic.edit.ModelFormMixin)
- [`django.views.generic.edit.ProcessFormView`](#django.views.generic.edit.ProcessFormView)
- [`django.views.generic.edit.DeletionMixin`](#django.views.generic.edit.DeletionMixin)

> **说明**
>
> 关于这些 mixin 如何组合成编辑视图的示例，请见[通用编辑视图](../generic-editing/index.md)的文档。

## `FormMixin`

**class django.views.generic.edit.FormMixin**

一个提供创建和显示表单功能的 mixin 类。

**混入**

- [`django.views.generic.base.ContextMixin`](../mixins-simple/index.md#django.views.generic.base.ContextMixin)

**方法与属性**

**initial**

一个包含表单初始数据的字典。

**form_class**

要实例化的表单类。

**success_url**

表单成功处理后要重定向到的 URL。

**prefix**

生成的表单的 [`prefix`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.Form.prefix)。

**get_initial()**

获取表单的初始数据。默认返回 [`initial`](#django.views.generic.edit.FormMixin.initial) 的副本。

**get_form_class()**

获取要实例化的表单类。默认是 [`form_class`](#django.views.generic.edit.FormMixin.form_class)。

**get_form(*form_class=None*)**

使用 [`get_form_kwargs()`](#django.views.generic.edit.FormMixin.get_form_kwargs) 实例化 `form_class` 的一个实例。如果没有提供 `form_class`，将使用 [`get_form_class()`](#django.views.generic.edit.FormMixin.get_form_class)。

**get_form_kwargs()**

构造实例化表单所需的关键字参数。

`initial` 参数被设为 [`get_initial()`](#django.views.generic.edit.FormMixin.get_initial)。如果请求是 `POST` 或 `PUT`，还会提供请求数据（`request.POST` 和 `request.FILES`）。

**get_prefix()**

确定生成的表单的 [`prefix`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.Form.prefix)。默认返回 [`prefix`](#django.views.generic.edit.FormMixin.prefix)。

**get_success_url()**

确定表单成功验证后要重定向到的 URL。默认返回 [`success_url`](#django.views.generic.edit.FormMixin.success_url)。

**form_valid(*form*)**

重定向到 [`get_success_url()`](#django.views.generic.edit.FormMixin.get_success_url)。

**form_invalid(*form*)**

渲染一个响应，把无效的表单作为上下文提供。

**get_context_data(***kwargs*)**

调用 [`get_form()`](#django.views.generic.edit.FormMixin.get_form)，并把结果以名称 ‘form’ 添加到上下文数据中。

## `ModelFormMixin`

**class django.views.generic.edit.ModelFormMixin**

一个表单 mixin，提供与 `ModelForm`（而不是独立表单）配合使用的功能。

由于它是 [`SingleObjectMixin`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin) 的子类，该 mixin 的实例可以访问 [`model`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.model) 和 [`queryset`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.queryset) 属性，它们描述了 `ModelForm` 所操作的对象类型。

如果你同时指定 [`fields`](#django.views.generic.edit.ModelFormMixin.fields) 和 [`form_class`](#django.views.generic.edit.FormMixin.form_class) 属性，会引发 [`ImproperlyConfigured`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.core.exceptions.ImproperlyConfigured) 异常。

**混入**

- [`django.views.generic.edit.FormMixin`](#django.views.generic.edit.FormMixin)
- [`django.views.generic.detail.SingleObjectMixin`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin)

**方法与属性**

**model**

一个模型类。可以显式提供，否则将通过检查 `self.object` 或 [`queryset`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.queryset) 来确定。

**fields**

一个字段名称列表。它的解释方式与 [`ModelForm`](../../../topics/forms/modelforms/index.md#django.forms.ModelForm) 的 `Meta.fields` 属性相同。

如果你要自动生成表单类（例如使用 `model`），这是必填属性。省略该属性会导致 [`ImproperlyConfigured`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.core.exceptions.ImproperlyConfigured) 异常。

**success_url**

表单成功处理后要重定向到的 URL。

`success_url` 可以包含字典式的字符串格式化，它会用对象的字段属性进行插值。例如，你可以使用 `success_url="/polls/{slug}/"`，把用户重定向到由模型上 `slug` 字段组成的 URL。

**get_form_class()**

获取要实例化的表单类。如果提供了 [`form_class`](#django.views.generic.edit.FormMixin.form_class)，将使用该类。否则，将使用与 [`queryset`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.queryset) 或 [`model`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.model)（取决于提供的是哪个属性）关联的模型来实例化一个 `ModelForm`。

**get_form_kwargs()**

把当前实例（`self.object`）添加到标准的 [`get_form_kwargs()`](#django.views.generic.edit.FormMixin.get_form_kwargs) 中。

**get_success_url()**

确定表单成功验证后要重定向到的 URL。如果提供了 [`django.views.generic.edit.ModelFormMixin.success_url`](#django.views.generic.edit.ModelFormMixin.success_url)，则返回它；否则尝试使用对象的 `get_absolute_url()`。

**form_valid(*form*)**

保存表单实例，为视图设置当前对象，并重定向到 [`get_success_url()`](#django.views.generic.edit.FormMixin.get_success_url)。

**form_invalid(*form*)**

渲染一个响应，把无效的表单作为上下文提供。

## `ProcessFormView`

**class django.views.generic.edit.ProcessFormView**

一个提供基本 HTTP GET 和 POST 工作流的 mixin。

> **说明**
>
> 它的名字是 ‘ProcessFormView’ 并直接继承自 [`django.views.generic.base.View`](../base/index.md#django.views.generic.base.View)，但独立使用时无法正常工作，所以它更像是一个 mixin。

**继承自**

- [`django.views.generic.base.View`](../base/index.md#django.views.generic.base.View)

**方法与属性**

**get(*request*, **args*, ***kwargs*)**

使用由 [`get_context_data()`](#django.views.generic.edit.FormMixin.get_context_data) 创建的上下文渲染一个响应。

**post(*request*, **args*, ***kwargs*)**

构造一个表单，检查表单是否有效，并据此处理。

**put(**args*, ***kwargs*)**

`PUT` 动作也会被处理，并且把所有参数都传给 [`post()`](#django.views.generic.edit.ProcessFormView.post)。

## `DeletionMixin`

**class django.views.generic.edit.DeletionMixin**

启用对 `DELETE` HTTP 动作的处理。

**方法与属性**

**success_url**

指定的对象成功删除后要重定向到的 URL。

`success_url` 可以包含字典式的字符串格式化，它会用对象的字段属性进行插值。例如，你可以使用 `success_url="/parent/{parent_id}/"`，把用户重定向到由模型上 `parent_id` 字段组成的 URL。

**delete(*request*, **args*, ***kwargs*)**

取出目标对象并调用它的 `delete()` 方法，然后重定向到成功 URL。

**get_success_url()**

返回指定的对象成功删除后要重定向到的 URL。默认返回 [`success_url`](#django.views.generic.edit.DeletionMixin.success_url)。
