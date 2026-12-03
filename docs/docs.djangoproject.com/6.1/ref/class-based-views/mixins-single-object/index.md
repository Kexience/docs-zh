---
source_url: https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-single-object/
source_hash: sha256:7b0eb75b7682ca5d062bdc8031bf475672f354477ecee34fdae9d39c05a32118
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 单对象 mixin

## `SingleObjectMixin`

**class django.views.generic.detail.SingleObjectMixin**

提供一种机制，用于查找与当前 HTTP 请求关联的对象。

**方法与属性**

**model**

该视图要为其显示数据的模型。指定 `model
= Foo` 实际上等同于指定 `queryset =
Foo.objects.all()`，其中 `objects` 代表 `Foo` 的[默认管理器](../../../topics/db/managers/index.md#default-managers)。

**queryset**

表示这些对象的 `QuerySet`。如果提供，`queryset` 的值会取代为 [`model`](#django.views.generic.detail.SingleObjectMixin.model) 提供的值。

> **警告**
>
> `queryset` 是一个值可变（*mutable*）的类属性，因此直接使用它时必须小心。使用之前，请调用它的 [`all()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.all) 方法，或者用 [`get_queryset()`](#django.views.generic.detail.SingleObjectMixin.get_queryset) 获取它，后者会在后台处理克隆。

**slug_field**

模型中存放 slug 的字段的名称。默认情况下，`slug_field` 为 `'slug'`。

**slug_url_kwarg**

URLConf 中包含 slug 的关键字参数的名称。默认情况下，`slug_url_kwarg` 为 `'slug'`。

**pk_url_kwarg**

URLConf 中包含主键的关键字参数的名称。默认情况下，`pk_url_kwarg` 为 `'pk'`。

**context_object_name**

指定上下文中要使用的变量名。

**query_pk_and_slug**

如果为 `True`，会让 [`get_object()`](#django.views.generic.detail.SingleObjectMixin.get_object) 同时使用主键和 slug 进行查找。默认为 `False`。

该属性有助于缓解[不安全的直接对象引用](https://wiki.owasp.org/index.php/Top_10_2013-A4-Insecure_Direct_Object_References)攻击。当应用允许通过顺序主键访问单个对象时，攻击者可以暴力猜出所有 URL，从而获得应用中所有对象的列表。如果应阻止能访问单个对象的用户获取这个列表，把 `query_pk_and_slug` 设为 `True` 有助于防止 URL 被猜出，因为每个 URL 都要求两个正确的、非顺序的参数。使用唯一的 slug 可以达到同样的目的，但该方案允许 slug 不唯一。

**get_object(*queryset=None*)**

返回该视图要显示的单个对象。如果提供了 `queryset`，该查询集将作为对象的来源；否则将使用 [`get_queryset()`](#django.views.generic.detail.SingleObjectMixin.get_queryset)。`get_object()` 会在传给视图的参数中查找 [`pk_url_kwarg`](#django.views.generic.detail.SingleObjectMixin.pk_url_kwarg) 参数；如果找到该参数，此方法使用该值执行基于主键的查找。如果没有找到该参数，它会查找 [`slug_url_kwarg`](#django.views.generic.detail.SingleObjectMixin.slug_url_kwarg) 参数，并使用 [`slug_field`](#django.views.generic.detail.SingleObjectMixin.slug_field) 执行 slug 查找。

当 [`query_pk_and_slug`](#django.views.generic.detail.SingleObjectMixin.query_pk_and_slug) 为 `True` 时，`get_object()` 会同时使用主键和 slug 进行查找。

**get_queryset()**

返回用于取出该视图要显示的对象的查询集。默认情况下，如果设置了 [`queryset`](#django.views.generic.detail.SingleObjectMixin.queryset) 属性，[`get_queryset()`](#django.views.generic.detail.SingleObjectMixin.get_queryset) 返回该属性的值；否则它通过调用 [`model`](#django.views.generic.detail.SingleObjectMixin.model) 属性默认管理器的 `all()` 方法来构造一个 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet)。

**get_context_object_name(*obj*)**

返回用于存放该视图所操作数据的上下文变量名。如果没有设置 [`context_object_name`](#django.views.generic.detail.SingleObjectMixin.context_object_name)，上下文名称将根据查询集所来自的模型的 `model_name` 构造。例如，模型 `Article` 的上下文对象名会是 `'article'`。

**get_context_data(***kwargs*)**

返回用于显示该对象的上下文数据。

此方法的基础实现要求视图设置 `self.object` 属性（即使为 `None` 也要设置）。如果你在不使用内置视图（这些内置视图会做这件事）的情况下使用此 mixin，请务必这样做。

它返回一个包含以下内容的字典：

- `object`：该视图正在显示的对象（`self.object`）。
- `context_object_name`：`self.object` 也会存放在 [`get_context_object_name()`](#django.views.generic.detail.SingleObjectMixin.get_context_object_name) 返回的名称下，该名称默认是模型名的小写形式。

> **上下文变量会覆盖模板上下文处理器提供的值**
>
> 来自 [`get_context_data()`](#django.views.generic.detail.SingleObjectMixin.get_context_data) 的任何变量都优先于来自[上下文处理器](https://docs.djangoproject.com/en/6.1/ref/templates/api/#subclassing-context-requestcontext)的上下文变量。例如，如果你的视图把 [`model`](#django.views.generic.detail.SingleObjectMixin.model) 属性设为 [`User`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User)，默认的上下文对象名 `user` 会覆盖来自 [`django.contrib.auth.context_processors.auth()`](https://docs.djangoproject.com/en/6.1/ref/templates/api/#django.contrib.auth.context_processors.auth) 上下文处理器的 `user` 变量。请使用 [`get_context_object_name()`](#django.views.generic.detail.SingleObjectMixin.get_context_object_name) 避免冲突。

**get_slug_field()**

返回用于按 slug 查找的 slug 字段的名称。默认情况下，这返回 [`slug_field`](#django.views.generic.detail.SingleObjectMixin.slug_field) 的值。

## `SingleObjectTemplateResponseMixin`

**class django.views.generic.detail.SingleObjectTemplateResponseMixin**

一个 mixin 类，为操作单个对象实例的视图执行基于模板的响应渲染。要求与之混合的视图提供 `self.object`，即该视图正在操作的对象实例。`self.object` 通常是 Django 模型的实例，但并不要求如此。如果视图正在构造新实例的过程中，它可能是 `None`。

**继承自**

- [`TemplateResponseMixin`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin)

**方法与属性**

**template_name_field**

当前对象实例上可用于确定候选模板名称的字段。如果 `template_name_field` 本身或当前对象实例上 `template_name_field` 的值为 `None`，则该对象不会用于候选模板名称。

**template_name_suffix**

追加到自动生成的候选模板名称上的后缀。默认后缀为 `_detail`。

**get_template_names()**

返回候选模板名称列表。如果设置了 `template_name`，返回包含它的列表。否则，返回一个包含以下内容的列表：

- 视图所操作的对象实例上 `template_name_field` 字段的内容（如果可用）
- `<app_label>/<model_name><template_name_suffix>.html`
