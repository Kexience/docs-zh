---
source_url: https://docs.djangoproject.com/en/6.1/ref/class-based-views/flattened-index/
source_hash: sha256:4be0bd57fe25aae4c5b5bc4a65038fbad746b42a1ca73c0f2ee60a179d10472a
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 基于类的通用视图 - 扁平索引

该索引为基于类的视图的参考文档提供了另一种组织方式。对于每个视图，类树中生效的属性和方法都列在该视图之下。按定义行为的类组织的参考文档，请参见[基于类的视图](../index.md)。

> **另请参见**
>
> [Classy Class-Based Views](https://ccbv.co.uk/) 提供了一个友好的界面，可用于浏览内置类视图的类层级。

## 简单通用视图

### `View`

**class View**

**属性**（括号内为可选的访问器）：

- [`http_method_names`](../base/index.md#django.views.generic.base.View.http_method_names)

**方法**

- [`as_view()`](../base/index.md#django.views.generic.base.View.as_view)
- [`dispatch()`](../base/index.md#django.views.generic.base.View.dispatch)
- `head()`
- [`http_method_not_allowed()`](../base/index.md#django.views.generic.base.View.http_method_not_allowed)
- [`setup()`](../base/index.md#django.views.generic.base.View.setup)

### `TemplateView`

**class TemplateView**

**属性**（括号内为可选的访问器）：

- [`content_type`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.content_type)
- [`extra_context`](../mixins-simple/index.md#django.views.generic.base.ContextMixin.extra_context)
- [`http_method_names`](../base/index.md#django.views.generic.base.View.http_method_names)
- [`response_class`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.response_class) [[`render_to_response()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.render_to_response)]
- [`template_engine`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.template_engine)
- [`template_name`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.template_name) [[`get_template_names()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.get_template_names)]

**方法**

- [`as_view()`](../base/index.md#django.views.generic.base.View.as_view)
- [`dispatch()`](../base/index.md#django.views.generic.base.View.dispatch)
- `get()`
- [`get_context_data()`](../mixins-simple/index.md#django.views.generic.base.ContextMixin.get_context_data)
- `head()`
- [`http_method_not_allowed()`](../base/index.md#django.views.generic.base.View.http_method_not_allowed)
- [`render_to_response()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.render_to_response)
- [`setup()`](../base/index.md#django.views.generic.base.View.setup)

### `RedirectView`

**class RedirectView**

**属性**（括号内为可选的访问器）：

- [`http_method_names`](../base/index.md#django.views.generic.base.View.http_method_names)
- [`pattern_name`](../base/index.md#django.views.generic.base.RedirectView.pattern_name)
- [`permanent`](../base/index.md#django.views.generic.base.RedirectView.permanent)
- [`query_string`](../base/index.md#django.views.generic.base.RedirectView.query_string)
- [`url`](../base/index.md#django.views.generic.base.RedirectView.url) [[`get_redirect_url()`](../base/index.md#django.views.generic.base.RedirectView.get_redirect_url)]

**方法**

- [`as_view()`](../base/index.md#django.views.generic.base.View.as_view)
- `delete()`
- [`dispatch()`](../base/index.md#django.views.generic.base.View.dispatch)
- `get()`
- `head()`
- [`http_method_not_allowed()`](../base/index.md#django.views.generic.base.View.http_method_not_allowed)
- `options()`
- `post()`
- `put()`
- [`setup()`](../base/index.md#django.views.generic.base.View.setup)

## 详情视图

### `DetailView`

**class DetailView**

**属性**（括号内为可选的访问器）：

- [`content_type`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.content_type)
- [`context_object_name`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.context_object_name) [[`get_context_object_name()`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.get_context_object_name)]
- [`extra_context`](../mixins-simple/index.md#django.views.generic.base.ContextMixin.extra_context)
- [`http_method_names`](../base/index.md#django.views.generic.base.View.http_method_names)
- [`model`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.model)
- [`pk_url_kwarg`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.pk_url_kwarg)
- [`query_pk_and_slug`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.query_pk_and_slug)
- [`queryset`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.queryset) [[`get_queryset()`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.get_queryset)]
- [`response_class`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.response_class) [[`render_to_response()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.render_to_response)]
- [`slug_field`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.slug_field) [[`get_slug_field()`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.get_slug_field)]
- [`slug_url_kwarg`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.slug_url_kwarg)
- [`template_engine`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.template_engine)
- [`template_name`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.template_name) [[`get_template_names()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.get_template_names)]
- [`template_name_field`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectTemplateResponseMixin.template_name_field)
- [`template_name_suffix`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectTemplateResponseMixin.template_name_suffix)

**方法**

- [`as_view()`](../base/index.md#django.views.generic.base.View.as_view)
- [`dispatch()`](../base/index.md#django.views.generic.base.View.dispatch)
- [`get()`](../generic-display/index.md#django.views.generic.detail.BaseDetailView.get)
- [`get_context_data()`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.get_context_data)
- [`get_object()`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.get_object)
- `head()`
- [`http_method_not_allowed()`](../base/index.md#django.views.generic.base.View.http_method_not_allowed)
- [`render_to_response()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.render_to_response)
- [`setup()`](../base/index.md#django.views.generic.base.View.setup)

## 列表视图

### `ListView`

**class ListView**

**属性**（括号内为可选的访问器）：

- [`allow_empty`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.allow_empty) [[`get_allow_empty()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_allow_empty)]
- [`content_type`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.content_type)
- [`context_object_name`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.context_object_name) [[`get_context_object_name()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_context_object_name)]
- [`extra_context`](../mixins-simple/index.md#django.views.generic.base.ContextMixin.extra_context)
- [`http_method_names`](../base/index.md#django.views.generic.base.View.http_method_names)
- [`model`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.model)
- [`ordering`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.ordering) [[`get_ordering()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_ordering)]
- [`paginate_by`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.paginate_by) [[`get_paginate_by()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_paginate_by)]
- [`paginate_orphans`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.paginate_orphans) [[`get_paginate_orphans()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_paginate_orphans)]
- [`paginator_class`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.paginator_class)
- [`queryset`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.queryset) [[`get_queryset()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_queryset)]
- [`response_class`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.response_class) [[`render_to_response()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.render_to_response)]
- [`template_engine`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.template_engine)
- [`template_name`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.template_name) [[`get_template_names()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.get_template_names)]
- [`template_name_suffix`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectTemplateResponseMixin.template_name_suffix)

**方法**

- [`as_view()`](../base/index.md#django.views.generic.base.View.as_view)
- [`dispatch()`](../base/index.md#django.views.generic.base.View.dispatch)
- [`get()`](../generic-display/index.md#django.views.generic.list.BaseListView.get)
- [`get_context_data()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_context_data)
- [`get_paginator()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_paginator)
- `head()`
- [`http_method_not_allowed()`](../base/index.md#django.views.generic.base.View.http_method_not_allowed)
- [`paginate_queryset()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.paginate_queryset)
- [`render_to_response()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.render_to_response)
- [`setup()`](../base/index.md#django.views.generic.base.View.setup)

## 编辑视图

### `FormView`

**class FormView**

**属性**（括号内为可选的访问器）：

- [`content_type`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.content_type)
- [`extra_context`](../mixins-simple/index.md#django.views.generic.base.ContextMixin.extra_context)
- [`form_class`](../mixins-editing/index.md#django.views.generic.edit.FormMixin.form_class) [[`get_form_class()`](../mixins-editing/index.md#django.views.generic.edit.FormMixin.get_form_class)]
- [`http_method_names`](../base/index.md#django.views.generic.base.View.http_method_names)
- [`initial`](../mixins-editing/index.md#django.views.generic.edit.FormMixin.initial) [[`get_initial()`](../mixins-editing/index.md#django.views.generic.edit.FormMixin.get_initial)]
- [`prefix`](../mixins-editing/index.md#django.views.generic.edit.FormMixin.prefix) [[`get_prefix()`](../mixins-editing/index.md#django.views.generic.edit.FormMixin.get_prefix)]
- [`response_class`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.response_class) [[`render_to_response()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.render_to_response)]
- [`success_url`](../mixins-editing/index.md#django.views.generic.edit.FormMixin.success_url) [[`get_success_url()`](../mixins-editing/index.md#django.views.generic.edit.FormMixin.get_success_url)]
- [`template_engine`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.template_engine)
- [`template_name`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.template_name) [[`get_template_names()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.get_template_names)]

**方法**

- [`as_view()`](../base/index.md#django.views.generic.base.View.as_view)
- [`dispatch()`](../base/index.md#django.views.generic.base.View.dispatch)
- [`form_invalid()`](../mixins-editing/index.md#django.views.generic.edit.FormMixin.form_invalid)
- [`form_valid()`](../mixins-editing/index.md#django.views.generic.edit.FormMixin.form_valid)
- [`get()`](../mixins-editing/index.md#django.views.generic.edit.ProcessFormView.get)
- [`get_context_data()`](../mixins-editing/index.md#django.views.generic.edit.FormMixin.get_context_data)
- [`get_form()`](../mixins-editing/index.md#django.views.generic.edit.FormMixin.get_form)
- [`get_form_kwargs()`](../mixins-editing/index.md#django.views.generic.edit.FormMixin.get_form_kwargs)
- [`http_method_not_allowed()`](../base/index.md#django.views.generic.base.View.http_method_not_allowed)
- [`post()`](../mixins-editing/index.md#django.views.generic.edit.ProcessFormView.post)
- [`put()`](../mixins-editing/index.md#django.views.generic.edit.ProcessFormView.put)
- [`setup()`](../base/index.md#django.views.generic.base.View.setup)

### `CreateView`

**class CreateView**

**属性**（括号内为可选的访问器）：

- [`content_type`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.content_type)
- [`context_object_name`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.context_object_name) [[`get_context_object_name()`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.get_context_object_name)]
- [`extra_context`](../mixins-simple/index.md#django.views.generic.base.ContextMixin.extra_context)
- [`fields`](../mixins-editing/index.md#django.views.generic.edit.ModelFormMixin.fields)
- [`form_class`](../mixins-editing/index.md#django.views.generic.edit.FormMixin.form_class) [[`get_form_class()`](../mixins-editing/index.md#django.views.generic.edit.ModelFormMixin.get_form_class)]
- [`http_method_names`](../base/index.md#django.views.generic.base.View.http_method_names)
- [`initial`](../mixins-editing/index.md#django.views.generic.edit.FormMixin.initial) [[`get_initial()`](../mixins-editing/index.md#django.views.generic.edit.FormMixin.get_initial)]
- [`model`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.model)
- [`pk_url_kwarg`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.pk_url_kwarg)
- [`prefix`](../mixins-editing/index.md#django.views.generic.edit.FormMixin.prefix) [[`get_prefix()`](../mixins-editing/index.md#django.views.generic.edit.FormMixin.get_prefix)]
- [`query_pk_and_slug`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.query_pk_and_slug)
- [`queryset`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.queryset) [[`get_queryset()`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.get_queryset)]
- [`response_class`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.response_class) [[`render_to_response()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.render_to_response)]
- [`slug_field`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.slug_field) [[`get_slug_field()`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.get_slug_field)]
- [`slug_url_kwarg`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.slug_url_kwarg)
- [`success_url`](../mixins-editing/index.md#django.views.generic.edit.FormMixin.success_url) [[`get_success_url()`](../mixins-editing/index.md#django.views.generic.edit.ModelFormMixin.get_success_url)]
- [`template_engine`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.template_engine)
- [`template_name`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.template_name) [[`get_template_names()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.get_template_names)]
- [`template_name_field`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectTemplateResponseMixin.template_name_field)
- [`template_name_suffix`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectTemplateResponseMixin.template_name_suffix)

**方法**

- [`as_view()`](../base/index.md#django.views.generic.base.View.as_view)
- [`dispatch()`](../base/index.md#django.views.generic.base.View.dispatch)
- [`form_invalid()`](../mixins-editing/index.md#django.views.generic.edit.FormMixin.form_invalid)
- [`form_valid()`](../mixins-editing/index.md#django.views.generic.edit.ModelFormMixin.form_valid)
- [`get()`](../mixins-editing/index.md#django.views.generic.edit.ProcessFormView.get)
- [`get_context_data()`](../mixins-editing/index.md#django.views.generic.edit.FormMixin.get_context_data)
- [`get_form()`](../mixins-editing/index.md#django.views.generic.edit.FormMixin.get_form)
- [`get_form_kwargs()`](../mixins-editing/index.md#django.views.generic.edit.ModelFormMixin.get_form_kwargs)
- [`get_object()`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.get_object)
- `head()`
- [`http_method_not_allowed()`](../base/index.md#django.views.generic.base.View.http_method_not_allowed)
- [`post()`](../mixins-editing/index.md#django.views.generic.edit.ProcessFormView.post)
- `put()`
- [`render_to_response()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.render_to_response)
- [`setup()`](../base/index.md#django.views.generic.base.View.setup)

### `UpdateView`

**class UpdateView**

**属性**（括号内为可选的访问器）：

- [`content_type`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.content_type)
- [`context_object_name`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.context_object_name) [[`get_context_object_name()`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.get_context_object_name)]
- [`extra_context`](../mixins-simple/index.md#django.views.generic.base.ContextMixin.extra_context)
- [`fields`](../mixins-editing/index.md#django.views.generic.edit.ModelFormMixin.fields)
- [`form_class`](../mixins-editing/index.md#django.views.generic.edit.FormMixin.form_class) [[`get_form_class()`](../mixins-editing/index.md#django.views.generic.edit.ModelFormMixin.get_form_class)]
- [`http_method_names`](../base/index.md#django.views.generic.base.View.http_method_names)
- [`initial`](../mixins-editing/index.md#django.views.generic.edit.FormMixin.initial) [[`get_initial()`](../mixins-editing/index.md#django.views.generic.edit.FormMixin.get_initial)]
- [`model`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.model)
- [`pk_url_kwarg`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.pk_url_kwarg)
- [`prefix`](../mixins-editing/index.md#django.views.generic.edit.FormMixin.prefix) [[`get_prefix()`](../mixins-editing/index.md#django.views.generic.edit.FormMixin.get_prefix)]
- [`query_pk_and_slug`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.query_pk_and_slug)
- [`queryset`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.queryset) [[`get_queryset()`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.get_queryset)]
- [`response_class`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.response_class) [[`render_to_response()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.render_to_response)]
- [`slug_field`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.slug_field) [[`get_slug_field()`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.get_slug_field)]
- [`slug_url_kwarg`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.slug_url_kwarg)
- [`success_url`](../mixins-editing/index.md#django.views.generic.edit.FormMixin.success_url) [[`get_success_url()`](../mixins-editing/index.md#django.views.generic.edit.ModelFormMixin.get_success_url)]
- [`template_engine`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.template_engine)
- [`template_name`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.template_name) [[`get_template_names()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.get_template_names)]
- [`template_name_field`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectTemplateResponseMixin.template_name_field)
- [`template_name_suffix`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectTemplateResponseMixin.template_name_suffix)

**方法**

- [`as_view()`](../base/index.md#django.views.generic.base.View.as_view)
- [`dispatch()`](../base/index.md#django.views.generic.base.View.dispatch)
- [`form_invalid()`](../mixins-editing/index.md#django.views.generic.edit.FormMixin.form_invalid)
- [`form_valid()`](../mixins-editing/index.md#django.views.generic.edit.ModelFormMixin.form_valid)
- [`get()`](../mixins-editing/index.md#django.views.generic.edit.ProcessFormView.get)
- [`get_context_data()`](../mixins-editing/index.md#django.views.generic.edit.FormMixin.get_context_data)
- [`get_form()`](../mixins-editing/index.md#django.views.generic.edit.FormMixin.get_form)
- [`get_form_kwargs()`](../mixins-editing/index.md#django.views.generic.edit.ModelFormMixin.get_form_kwargs)
- [`get_object()`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.get_object)
- `head()`
- [`http_method_not_allowed()`](../base/index.md#django.views.generic.base.View.http_method_not_allowed)
- [`post()`](../mixins-editing/index.md#django.views.generic.edit.ProcessFormView.post)
- `put()`
- [`render_to_response()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.render_to_response)
- [`setup()`](../base/index.md#django.views.generic.base.View.setup)

### `DeleteView`

**class DeleteView**

**属性**（括号内为可选的访问器）：

- [`content_type`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.content_type)
- [`context_object_name`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.context_object_name) [[`get_context_object_name()`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.get_context_object_name)]
- [`extra_context`](../mixins-simple/index.md#django.views.generic.base.ContextMixin.extra_context)
- [`http_method_names`](../base/index.md#django.views.generic.base.View.http_method_names)
- [`model`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.model)
- [`pk_url_kwarg`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.pk_url_kwarg)
- [`query_pk_and_slug`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.query_pk_and_slug)
- [`queryset`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.queryset) [[`get_queryset()`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.get_queryset)]
- [`response_class`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.response_class) [[`render_to_response()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.render_to_response)]
- [`slug_field`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.slug_field) [[`get_slug_field()`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.get_slug_field)]
- [`slug_url_kwarg`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.slug_url_kwarg)
- [`success_url`](../mixins-editing/index.md#django.views.generic.edit.DeletionMixin.success_url) [[`get_success_url()`](../mixins-editing/index.md#django.views.generic.edit.DeletionMixin.get_success_url)]
- [`template_engine`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.template_engine)
- [`template_name`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.template_name) [[`get_template_names()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.get_template_names)]
- [`template_name_field`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectTemplateResponseMixin.template_name_field)
- [`template_name_suffix`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectTemplateResponseMixin.template_name_suffix)

**方法**

- [`as_view()`](../base/index.md#django.views.generic.base.View.as_view)
- `delete()`
- [`dispatch()`](../base/index.md#django.views.generic.base.View.dispatch)
- `get()`
- [`get_context_data()`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.get_context_data)
- [`get_object()`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.get_object)
- `head()`
- [`http_method_not_allowed()`](../base/index.md#django.views.generic.base.View.http_method_not_allowed)
- `post()`
- [`render_to_response()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.render_to_response)
- [`setup()`](../base/index.md#django.views.generic.base.View.setup)

## 基于日期的视图

### `ArchiveIndexView`

**class ArchiveIndexView**

**属性**（含可选的访问方法）：

- [`allow_empty`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.allow_empty) [[`get_allow_empty()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_allow_empty)]
- [`allow_future`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.allow_future) [[`get_allow_future()`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.get_allow_future)]
- [`content_type`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.content_type)
- [`context_object_name`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.context_object_name) [[`get_context_object_name()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_context_object_name)]
- [`date_field`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.date_field) [[`get_date_field()`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.get_date_field)]
- [`extra_context`](../mixins-simple/index.md#django.views.generic.base.ContextMixin.extra_context)
- [`http_method_names`](../base/index.md#django.views.generic.base.View.http_method_names)
- [`model`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.model)
- [`ordering`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.ordering) [[`get_ordering()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_ordering)]
- [`paginate_by`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.paginate_by) [[`get_paginate_by()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_paginate_by)]
- [`paginate_orphans`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.paginate_orphans) [[`get_paginate_orphans()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_paginate_orphans)]
- [`paginator_class`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.paginator_class)
- [`queryset`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.queryset) [[`get_queryset()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_queryset)]
- [`response_class`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.response_class) [[`render_to_response()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.render_to_response)]
- [`template_engine`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.template_engine)
- [`template_name`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.template_name) [[`get_template_names()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.get_template_names)]
- [`template_name_suffix`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectTemplateResponseMixin.template_name_suffix)

**方法**

- [`as_view()`](../base/index.md#django.views.generic.base.View.as_view)
- [`dispatch()`](../base/index.md#django.views.generic.base.View.dispatch)
- `get()`
- [`get_context_data()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_context_data)
- [`get_date_list()`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView.get_date_list)
- [`get_dated_items()`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView.get_dated_items)
- [`get_dated_queryset()`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView.get_dated_queryset)
- [`get_paginator()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_paginator)
- `head()`
- [`http_method_not_allowed()`](../base/index.md#django.views.generic.base.View.http_method_not_allowed)
- [`paginate_queryset()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.paginate_queryset)
- [`render_to_response()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.render_to_response)
- [`setup()`](../base/index.md#django.views.generic.base.View.setup)

### `YearArchiveView`

**class YearArchiveView**

**属性**（含可选的访问方法）：

- [`allow_empty`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.allow_empty) [[`get_allow_empty()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_allow_empty)]
- [`allow_future`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.allow_future) [[`get_allow_future()`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.get_allow_future)]
- [`content_type`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.content_type)
- [`context_object_name`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.context_object_name) [[`get_context_object_name()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_context_object_name)]
- [`date_field`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.date_field) [[`get_date_field()`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.get_date_field)]
- [`extra_context`](../mixins-simple/index.md#django.views.generic.base.ContextMixin.extra_context)
- [`http_method_names`](../base/index.md#django.views.generic.base.View.http_method_names)
- [`make_object_list`](../generic-date-based/index.md#django.views.generic.dates.YearArchiveView.make_object_list) [[`get_make_object_list()`](../generic-date-based/index.md#django.views.generic.dates.YearArchiveView.get_make_object_list)]
- [`model`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.model)
- [`ordering`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.ordering) [[`get_ordering()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_ordering)]
- [`paginate_by`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.paginate_by) [[`get_paginate_by()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_paginate_by)]
- [`paginate_orphans`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.paginate_orphans) [[`get_paginate_orphans()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_paginate_orphans)]
- [`paginator_class`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.paginator_class)
- [`queryset`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.queryset) [[`get_queryset()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_queryset)]
- [`response_class`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.response_class) [[`render_to_response()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.render_to_response)]
- [`template_engine`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.template_engine)
- [`template_name`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.template_name) [[`get_template_names()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.get_template_names)]
- [`template_name_suffix`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectTemplateResponseMixin.template_name_suffix)
- [`year`](../mixins-date-based/index.md#django.views.generic.dates.YearMixin.year) [[`get_year()`](../mixins-date-based/index.md#django.views.generic.dates.YearMixin.get_year)]
- [`year_format`](../mixins-date-based/index.md#django.views.generic.dates.YearMixin.year_format) [[`get_year_format()`](../mixins-date-based/index.md#django.views.generic.dates.YearMixin.get_year_format)]

**方法**

- [`as_view()`](../base/index.md#django.views.generic.base.View.as_view)
- [`dispatch()`](../base/index.md#django.views.generic.base.View.dispatch)
- `get()`
- [`get_context_data()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_context_data)
- [`get_date_list()`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView.get_date_list)
- [`get_dated_items()`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView.get_dated_items)
- [`get_dated_queryset()`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView.get_dated_queryset)
- [`get_paginator()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_paginator)
- `head()`
- [`http_method_not_allowed()`](../base/index.md#django.views.generic.base.View.http_method_not_allowed)
- [`paginate_queryset()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.paginate_queryset)
- [`render_to_response()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.render_to_response)
- [`setup()`](../base/index.md#django.views.generic.base.View.setup)

### `MonthArchiveView`

**class MonthArchiveView**

**属性**（含可选的访问方法）：

- [`allow_empty`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.allow_empty) [[`get_allow_empty()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_allow_empty)]
- [`allow_future`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.allow_future) [[`get_allow_future()`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.get_allow_future)]
- [`content_type`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.content_type)
- [`context_object_name`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.context_object_name) [[`get_context_object_name()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_context_object_name)]
- [`date_field`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.date_field) [[`get_date_field()`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.get_date_field)]
- [`extra_context`](../mixins-simple/index.md#django.views.generic.base.ContextMixin.extra_context)
- [`http_method_names`](../base/index.md#django.views.generic.base.View.http_method_names)
- [`model`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.model)
- [`month`](../mixins-date-based/index.md#django.views.generic.dates.MonthMixin.month) [[`get_month()`](../mixins-date-based/index.md#django.views.generic.dates.MonthMixin.get_month)]
- [`month_format`](../mixins-date-based/index.md#django.views.generic.dates.MonthMixin.month_format) [[`get_month_format()`](../mixins-date-based/index.md#django.views.generic.dates.MonthMixin.get_month_format)]
- [`ordering`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.ordering) [[`get_ordering()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_ordering)]
- [`paginate_by`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.paginate_by) [[`get_paginate_by()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_paginate_by)]
- [`paginate_orphans`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.paginate_orphans) [[`get_paginate_orphans()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_paginate_orphans)]
- [`paginator_class`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.paginator_class)
- [`queryset`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.queryset) [[`get_queryset()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_queryset)]
- [`response_class`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.response_class) [[`render_to_response()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.render_to_response)]
- [`template_engine`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.template_engine)
- [`template_name`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.template_name) [[`get_template_names()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.get_template_names)]
- [`template_name_suffix`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectTemplateResponseMixin.template_name_suffix)
- [`year`](../mixins-date-based/index.md#django.views.generic.dates.YearMixin.year) [[`get_year()`](../mixins-date-based/index.md#django.views.generic.dates.YearMixin.get_year)]
- [`year_format`](../mixins-date-based/index.md#django.views.generic.dates.YearMixin.year_format) [[`get_year_format()`](../mixins-date-based/index.md#django.views.generic.dates.YearMixin.get_year_format)]

**方法**

- [`as_view()`](../base/index.md#django.views.generic.base.View.as_view)
- [`dispatch()`](../base/index.md#django.views.generic.base.View.dispatch)
- `get()`
- [`get_context_data()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_context_data)
- [`get_date_list()`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView.get_date_list)
- [`get_dated_items()`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView.get_dated_items)
- [`get_dated_queryset()`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView.get_dated_queryset)
- [`get_next_month()`](../mixins-date-based/index.md#django.views.generic.dates.MonthMixin.get_next_month)
- [`get_paginator()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_paginator)
- [`get_previous_month()`](../mixins-date-based/index.md#django.views.generic.dates.MonthMixin.get_previous_month)
- `head()`
- [`http_method_not_allowed()`](../base/index.md#django.views.generic.base.View.http_method_not_allowed)
- [`paginate_queryset()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.paginate_queryset)
- [`render_to_response()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.render_to_response)
- [`setup()`](../base/index.md#django.views.generic.base.View.setup)

### `WeekArchiveView`

**class WeekArchiveView**

**属性**（含可选的访问方法）：

- [`allow_empty`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.allow_empty) [[`get_allow_empty()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_allow_empty)]
- [`allow_future`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.allow_future) [[`get_allow_future()`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.get_allow_future)]
- [`content_type`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.content_type)
- [`context_object_name`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.context_object_name) [[`get_context_object_name()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_context_object_name)]
- [`date_field`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.date_field) [[`get_date_field()`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.get_date_field)]
- [`extra_context`](../mixins-simple/index.md#django.views.generic.base.ContextMixin.extra_context)
- [`http_method_names`](../base/index.md#django.views.generic.base.View.http_method_names)
- [`model`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.model)
- [`ordering`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.ordering) [[`get_ordering()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_ordering)]
- [`paginate_by`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.paginate_by) [[`get_paginate_by()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_paginate_by)]
- [`paginate_orphans`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.paginate_orphans) [[`get_paginate_orphans()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_paginate_orphans)]
- [`paginator_class`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.paginator_class)
- [`queryset`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.queryset) [[`get_queryset()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_queryset)]
- [`response_class`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.response_class) [[`render_to_response()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.render_to_response)]
- [`template_engine`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.template_engine)
- [`template_name`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.template_name) [[`get_template_names()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.get_template_names)]
- [`template_name_suffix`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectTemplateResponseMixin.template_name_suffix)
- [`week`](../mixins-date-based/index.md#django.views.generic.dates.WeekMixin.week) [[`get_week()`](../mixins-date-based/index.md#django.views.generic.dates.WeekMixin.get_week)]
- [`week_format`](../mixins-date-based/index.md#django.views.generic.dates.WeekMixin.week_format) [[`get_week_format()`](../mixins-date-based/index.md#django.views.generic.dates.WeekMixin.get_week_format)]
- [`year`](../mixins-date-based/index.md#django.views.generic.dates.YearMixin.year) [[`get_year()`](../mixins-date-based/index.md#django.views.generic.dates.YearMixin.get_year)]
- [`year_format`](../mixins-date-based/index.md#django.views.generic.dates.YearMixin.year_format) [[`get_year_format()`](../mixins-date-based/index.md#django.views.generic.dates.YearMixin.get_year_format)]

**方法**

- [`as_view()`](../base/index.md#django.views.generic.base.View.as_view)
- [`dispatch()`](../base/index.md#django.views.generic.base.View.dispatch)
- `get()`
- [`get_context_data()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_context_data)
- [`get_date_list()`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView.get_date_list)
- [`get_dated_items()`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView.get_dated_items)
- [`get_dated_queryset()`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView.get_dated_queryset)
- [`get_paginator()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_paginator)
- `head()`
- [`http_method_not_allowed()`](../base/index.md#django.views.generic.base.View.http_method_not_allowed)
- [`paginate_queryset()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.paginate_queryset)
- [`render_to_response()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.render_to_response)
- [`setup()`](../base/index.md#django.views.generic.base.View.setup)

### `DayArchiveView`

**class DayArchiveView**

**属性**（含可选的访问方法）：

- [`allow_empty`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.allow_empty) [[`get_allow_empty()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_allow_empty)]
- [`allow_future`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.allow_future) [[`get_allow_future()`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.get_allow_future)]
- [`content_type`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.content_type)
- [`context_object_name`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.context_object_name) [[`get_context_object_name()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_context_object_name)]
- [`date_field`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.date_field) [[`get_date_field()`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.get_date_field)]
- [`day`](../mixins-date-based/index.md#django.views.generic.dates.DayMixin.day) [[`get_day()`](../mixins-date-based/index.md#django.views.generic.dates.DayMixin.get_day)]
- [`day_format`](../mixins-date-based/index.md#django.views.generic.dates.DayMixin.day_format) [[`get_day_format()`](../mixins-date-based/index.md#django.views.generic.dates.DayMixin.get_day_format)]
- [`extra_context`](../mixins-simple/index.md#django.views.generic.base.ContextMixin.extra_context)
- [`http_method_names`](../base/index.md#django.views.generic.base.View.http_method_names)
- [`model`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.model)
- [`month`](../mixins-date-based/index.md#django.views.generic.dates.MonthMixin.month) [[`get_month()`](../mixins-date-based/index.md#django.views.generic.dates.MonthMixin.get_month)]
- [`month_format`](../mixins-date-based/index.md#django.views.generic.dates.MonthMixin.month_format) [[`get_month_format()`](../mixins-date-based/index.md#django.views.generic.dates.MonthMixin.get_month_format)]
- [`ordering`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.ordering) [[`get_ordering()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_ordering)]
- [`paginate_by`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.paginate_by) [[`get_paginate_by()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_paginate_by)]
- [`paginate_orphans`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.paginate_orphans) [[`get_paginate_orphans()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_paginate_orphans)]
- [`paginator_class`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.paginator_class)
- [`queryset`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.queryset) [[`get_queryset()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_queryset)]
- [`response_class`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.response_class) [[`render_to_response()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.render_to_response)]
- [`template_engine`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.template_engine)
- [`template_name`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.template_name) [[`get_template_names()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.get_template_names)]
- [`template_name_suffix`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectTemplateResponseMixin.template_name_suffix)
- [`year`](../mixins-date-based/index.md#django.views.generic.dates.YearMixin.year) [[`get_year()`](../mixins-date-based/index.md#django.views.generic.dates.YearMixin.get_year)]
- [`year_format`](../mixins-date-based/index.md#django.views.generic.dates.YearMixin.year_format) [[`get_year_format()`](../mixins-date-based/index.md#django.views.generic.dates.YearMixin.get_year_format)]

**方法**

- [`as_view()`](../base/index.md#django.views.generic.base.View.as_view)
- [`dispatch()`](../base/index.md#django.views.generic.base.View.dispatch)
- `get()`
- [`get_context_data()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_context_data)
- [`get_date_list()`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView.get_date_list)
- [`get_dated_items()`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView.get_dated_items)
- [`get_dated_queryset()`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView.get_dated_queryset)
- [`get_next_day()`](../mixins-date-based/index.md#django.views.generic.dates.DayMixin.get_next_day)
- [`get_next_month()`](../mixins-date-based/index.md#django.views.generic.dates.MonthMixin.get_next_month)
- [`get_paginator()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_paginator)
- [`get_previous_day()`](../mixins-date-based/index.md#django.views.generic.dates.DayMixin.get_previous_day)
- [`get_previous_month()`](../mixins-date-based/index.md#django.views.generic.dates.MonthMixin.get_previous_month)
- `head()`
- [`http_method_not_allowed()`](../base/index.md#django.views.generic.base.View.http_method_not_allowed)
- [`paginate_queryset()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.paginate_queryset)
- [`render_to_response()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.render_to_response)
- [`setup()`](../base/index.md#django.views.generic.base.View.setup)

### `TodayArchiveView`

**class TodayArchiveView**

**属性**（含可选的访问方法）：

- [`allow_empty`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.allow_empty) [[`get_allow_empty()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_allow_empty)]
- [`allow_future`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.allow_future) [[`get_allow_future()`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.get_allow_future)]
- [`content_type`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.content_type)
- [`context_object_name`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.context_object_name) [[`get_context_object_name()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_context_object_name)]
- [`date_field`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.date_field) [[`get_date_field()`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.get_date_field)]
- [`day`](../mixins-date-based/index.md#django.views.generic.dates.DayMixin.day) [[`get_day()`](../mixins-date-based/index.md#django.views.generic.dates.DayMixin.get_day)]
- [`day_format`](../mixins-date-based/index.md#django.views.generic.dates.DayMixin.day_format) [[`get_day_format()`](../mixins-date-based/index.md#django.views.generic.dates.DayMixin.get_day_format)]
- [`extra_context`](../mixins-simple/index.md#django.views.generic.base.ContextMixin.extra_context)
- [`http_method_names`](../base/index.md#django.views.generic.base.View.http_method_names)
- [`model`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.model)
- [`month`](../mixins-date-based/index.md#django.views.generic.dates.MonthMixin.month) [[`get_month()`](../mixins-date-based/index.md#django.views.generic.dates.MonthMixin.get_month)]
- [`month_format`](../mixins-date-based/index.md#django.views.generic.dates.MonthMixin.month_format) [[`get_month_format()`](../mixins-date-based/index.md#django.views.generic.dates.MonthMixin.get_month_format)]
- [`ordering`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.ordering) [[`get_ordering()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_ordering)]
- [`paginate_by`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.paginate_by) [[`get_paginate_by()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_paginate_by)]
- [`paginate_orphans`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.paginate_orphans) [[`get_paginate_orphans()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_paginate_orphans)]
- [`paginator_class`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.paginator_class)
- [`queryset`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.queryset) [[`get_queryset()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_queryset)]
- [`response_class`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.response_class) [[`render_to_response()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.render_to_response)]
- [`template_engine`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.template_engine)
- [`template_name`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.template_name) [[`get_template_names()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.get_template_names)]
- [`template_name_suffix`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectTemplateResponseMixin.template_name_suffix)
- [`year`](../mixins-date-based/index.md#django.views.generic.dates.YearMixin.year) [[`get_year()`](../mixins-date-based/index.md#django.views.generic.dates.YearMixin.get_year)]
- [`year_format`](../mixins-date-based/index.md#django.views.generic.dates.YearMixin.year_format) [[`get_year_format()`](../mixins-date-based/index.md#django.views.generic.dates.YearMixin.get_year_format)]

**方法**

- [`as_view()`](../base/index.md#django.views.generic.base.View.as_view)
- [`dispatch()`](../base/index.md#django.views.generic.base.View.dispatch)
- `get()`
- [`get_context_data()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_context_data)
- [`get_date_list()`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView.get_date_list)
- [`get_dated_items()`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView.get_dated_items)
- [`get_dated_queryset()`](../mixins-date-based/index.md#django.views.generic.dates.BaseDateListView.get_dated_queryset)
- [`get_next_day()`](../mixins-date-based/index.md#django.views.generic.dates.DayMixin.get_next_day)
- [`get_next_month()`](../mixins-date-based/index.md#django.views.generic.dates.MonthMixin.get_next_month)
- [`get_paginator()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_paginator)
- [`get_previous_day()`](../mixins-date-based/index.md#django.views.generic.dates.DayMixin.get_previous_day)
- [`get_previous_month()`](../mixins-date-based/index.md#django.views.generic.dates.MonthMixin.get_previous_month)
- `head()`
- [`http_method_not_allowed()`](../base/index.md#django.views.generic.base.View.http_method_not_allowed)
- [`paginate_queryset()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.paginate_queryset)
- [`render_to_response()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.render_to_response)
- [`setup()`](../base/index.md#django.views.generic.base.View.setup)

### `DateDetailView`

**class DateDetailView**

**属性**（含可选的访问方法）：

- [`allow_future`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.allow_future) [[`get_allow_future()`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.get_allow_future)]
- [`content_type`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.content_type)
- [`context_object_name`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.context_object_name) [[`get_context_object_name()`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.get_context_object_name)]
- [`date_field`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.date_field) [[`get_date_field()`](../mixins-date-based/index.md#django.views.generic.dates.DateMixin.get_date_field)]
- [`day`](../mixins-date-based/index.md#django.views.generic.dates.DayMixin.day) [[`get_day()`](../mixins-date-based/index.md#django.views.generic.dates.DayMixin.get_day)]
- [`day_format`](../mixins-date-based/index.md#django.views.generic.dates.DayMixin.day_format) [[`get_day_format()`](../mixins-date-based/index.md#django.views.generic.dates.DayMixin.get_day_format)]
- [`extra_context`](../mixins-simple/index.md#django.views.generic.base.ContextMixin.extra_context)
- [`http_method_names`](../base/index.md#django.views.generic.base.View.http_method_names)
- [`model`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.model)
- [`month`](../mixins-date-based/index.md#django.views.generic.dates.MonthMixin.month) [[`get_month()`](../mixins-date-based/index.md#django.views.generic.dates.MonthMixin.get_month)]
- [`month_format`](../mixins-date-based/index.md#django.views.generic.dates.MonthMixin.month_format) [[`get_month_format()`](../mixins-date-based/index.md#django.views.generic.dates.MonthMixin.get_month_format)]
- [`pk_url_kwarg`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.pk_url_kwarg)
- [`query_pk_and_slug`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.query_pk_and_slug)
- [`queryset`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.queryset) [[`get_queryset()`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.get_queryset)]
- [`response_class`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.response_class) [[`render_to_response()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.render_to_response)]
- [`slug_field`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.slug_field) [[`get_slug_field()`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.get_slug_field)]
- [`slug_url_kwarg`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.slug_url_kwarg)
- [`template_engine`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.template_engine)
- [`template_name`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.template_name) [[`get_template_names()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.get_template_names)]
- [`template_name_field`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectTemplateResponseMixin.template_name_field)
- [`template_name_suffix`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectTemplateResponseMixin.template_name_suffix)
- [`year`](../mixins-date-based/index.md#django.views.generic.dates.YearMixin.year) [[`get_year()`](../mixins-date-based/index.md#django.views.generic.dates.YearMixin.get_year)]
- [`year_format`](../mixins-date-based/index.md#django.views.generic.dates.YearMixin.year_format) [[`get_year_format()`](../mixins-date-based/index.md#django.views.generic.dates.YearMixin.get_year_format)]

**方法**

- [`as_view()`](../base/index.md#django.views.generic.base.View.as_view)
- [`dispatch()`](../base/index.md#django.views.generic.base.View.dispatch)
- `get()`
- [`get_context_data()`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.get_context_data)
- [`get_next_day()`](../mixins-date-based/index.md#django.views.generic.dates.DayMixin.get_next_day)
- [`get_next_month()`](../mixins-date-based/index.md#django.views.generic.dates.MonthMixin.get_next_month)
- [`get_object()`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.get_object)
- [`get_previous_day()`](../mixins-date-based/index.md#django.views.generic.dates.DayMixin.get_previous_day)
- [`get_previous_month()`](../mixins-date-based/index.md#django.views.generic.dates.MonthMixin.get_previous_month)
- `head()`
- [`http_method_not_allowed()`](../base/index.md#django.views.generic.base.View.http_method_not_allowed)
- [`render_to_response()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.render_to_response)
- [`setup()`](../base/index.md#django.views.generic.base.View.setup)
