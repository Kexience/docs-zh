---
source_url: https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-multiple-object/
source_hash: sha256:99217ab4db82a92269d382872e9026f8b499556e3f88886e0a1c3a7745e3e156
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 多对象 mixin

## `MultipleObjectMixin`

**class django.views.generic.list.MultipleObjectMixin**

一个可用于显示对象列表的 mixin。

如果指定了 `paginate_by`，Django 会对它返回的结果进行分页。你可以用以下两种方式之一在 URL 中指定页码：

- 在 URLconf 中使用 `page` 参数。例如，你的 URLconf 可能看起来像这样：

  ```python
  path("objects/page<int:page>/", PaginatedView.as_view()),
  ```
- 通过 `page` 查询字符串参数传入页码。例如，URL 会看起来像这样：

  ```text
  /objects/?page=3
  ```

这些值和列表都是从 1 开始计数的，而不是从 0 开始，所以第一页会表示为第 `1` 页。

关于分页的更多内容，请阅读[分页文档](../../../topics/pagination/index.md)。

作为一种特殊情况，你也允许把 `last` 作为 `page` 的值：

```text
/objects/?page=last
```

这样你无需先确定总共有多少页，就能访问结果的最后一页。

注意 `page` *必须*是有效的页码或值 `last`；`page` 的其他任何值都会导致 404 错误。

**继承自**

- [`django.views.generic.base.ContextMixin`](../mixins-simple/index.md#django.views.generic.base.ContextMixin)

**方法与属性**

**allow_empty**

一个布尔值，指定在没有可用对象时是否显示该页面。如果为 `False` 且没有可用对象，视图会引发 404，而不是显示空页面。默认值为 `True`。

**model**

该视图要为其显示数据的模型。指定 `model
= Foo` 实际上等同于指定 `queryset =
Foo.objects.all()`，其中 `objects` 代表 `Foo` 的[默认管理器](../../../topics/db/managers/index.md#default-managers)。

**queryset**

表示这些对象的 `QuerySet`。如果提供，`queryset` 的值会取代为 [`model`](#django.views.generic.list.MultipleObjectMixin.model) 提供的值。

> **警告**
>
> `queryset` 是一个值可变（*mutable*）的类属性，因此直接使用它时必须小心。使用之前，请调用它的 [`all()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.all) 方法，或者用 [`get_queryset()`](#django.views.generic.list.MultipleObjectMixin.get_queryset) 获取它，后者会在后台处理克隆。

**ordering**

一个字符串或字符串列表，指定要应用到 `queryset` 的排序。有效值与 [`order_by()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.order_by) 的有效值相同。

**paginate_by**

一个整数，指定每页应显示多少个对象。如果给出，视图会按每页 `paginate_by` 个对象进行分页。视图期望有 `page` 查询字符串参数（通过 `request.GET`），或者在 URLconf 中指定 `page` 变量。

**paginate_orphans**

一个整数，指定最后一页可以包含的“溢出”对象数量。这会把最后一页的 [`paginate_by`](#django.views.generic.list.MultipleObjectMixin.paginate_by) 上限最多放宽 `paginate_orphans` 个，以避免最后一页的对象数量过少。

**page_kwarg**

一个字符串，指定页码参数要使用的名称。视图会期望该参数以查询字符串参数（通过 `request.GET`）的形式提供，或作为 URLconf 中指定的 kwarg 变量提供。默认为 `page`。

**paginator_class**

用于分页的分页器类。默认使用 [`django.core.paginator.Paginator`](https://docs.djangoproject.com/en/6.1/ref/paginator/#django.core.paginator.Paginator)。如果自定义分页器类的构造函数接口与 [`django.core.paginator.Paginator`](https://docs.djangoproject.com/en/6.1/ref/paginator/#django.core.paginator.Paginator) 不同，你还需要为 [`get_paginator()`](#django.views.generic.list.MultipleObjectMixin.get_paginator) 提供实现。

**context_object_name**

指定上下文中要使用的变量名。

**get_queryset()**

获取该视图的条目列表。它必须是可迭代的，也可以是查询集（此时会启用查询集特有的行为）。

**get_ordering()**

返回一个字符串（或字符串的可迭代对象），定义将应用到 `queryset` 的排序。

默认返回 [`ordering`](#django.views.generic.list.MultipleObjectMixin.ordering)。

**paginate_queryset(*queryset*, *page_size*)**

返回一个 4 元组，包含（`paginator`、`page`、`object_list`、`is_paginated`）。

通过把 `queryset` 分页为大小为 `page_size` 的页面来构造。如果请求包含 `page` 参数（无论是作为捕获的 URL 参数还是 GET 参数），`object_list` 将对应那个页面的对象。

**get_paginate_by(*queryset*)**

返回要分页的每页条目数，或 `None` 表示不分页。默认返回 [`paginate_by`](#django.views.generic.list.MultipleObjectMixin.paginate_by) 的值。

**get_paginator(*queryset*, *per_page*, *orphans=0*, *allow_empty_first_page=True*)**

返回供该视图使用的分页器实例。默认实例化 [`paginator_class`](#django.views.generic.list.MultipleObjectMixin.paginator_class) 的一个实例。

**get_paginate_orphans()**

一个整数，指定最后一页可以包含的“溢出”对象数量。默认返回 [`paginate_orphans`](#django.views.generic.list.MultipleObjectMixin.paginate_orphans) 的值。

**get_allow_empty()**

返回一个布尔值，指定在没有可用对象时是否显示该页面。如果此方法返回 `False` 且没有可用对象，视图会引发 404，而不是显示空页面。默认值为 `True`。

**get_context_object_name(*object_list*)**

返回用于存放该视图所操作的数据列表的上下文变量名。如果 `object_list` 是 Django 对象的查询集且没有设置 [`context_object_name`](#django.views.generic.list.MultipleObjectMixin.context_object_name)，上下文名称将是查询集所来自的模型的 `model_name`，并追加后缀 `'_list'`。例如，模型 `Article` 的上下文对象名会是 `article_list`。

**get_context_data(***kwargs*)**

返回用于显示对象列表的上下文数据。

**上下文**

- `object_list`：该视图正在显示的对象列表。如果指定了 `context_object_name`，上下文中也会设置该变量，其值与 `object_list` 相同。
- `is_paginated`：一个布尔值，表示结果是否已分页。具体来说，如果没有指定页面大小，或者可用对象不足多页，它会被设为 `False`。
- `paginator`：一个 [`django.core.paginator.Paginator`](https://docs.djangoproject.com/en/6.1/ref/paginator/#django.core.paginator.Paginator) 实例。如果页面未分页，该上下文变量为 `None`。
- `page_obj`：一个 [`django.core.paginator.Page`](https://docs.djangoproject.com/en/6.1/ref/paginator/#django.core.paginator.Page) 实例。如果页面未分页，该上下文变量为 `None`。

## `MultipleObjectTemplateResponseMixin`

**class django.views.generic.list.MultipleObjectTemplateResponseMixin**

一个 mixin 类，为操作对象实例列表的视图执行基于模板的响应渲染。要求与之混合的视图提供 `self.object_list`，即该视图正在操作的对象实例列表。`self.object_list` 可以是 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet)，但并不要求如此。

**继承自**

- [`TemplateResponseMixin`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin)

**方法与属性**

**template_name_suffix**

追加到自动生成的候选模板名称上的后缀。默认后缀为 `_list`。

**get_template_names()**

返回候选模板名称列表。返回以下列表：

- 视图上 `template_name` 的值（如果提供）
- `<app_label>/<model_name><template_name_suffix>.html`
