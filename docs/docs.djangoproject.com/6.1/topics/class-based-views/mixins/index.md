---
source_url: https://docs.djangoproject.com/en/6.1/topics/class-based-views/mixins/
source_hash: sha256:3bacd5472e100fdfbe7a1ab8138b7e89b519fcc4170878fb74392e96d2f69d7c
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 在基于类的视图中使用 mixin

> **小心**
>
> 这是一个高级主题。在探索这些技巧之前，建议你已具备 [Django 基于类的视图](../index.md)的实用知识。

Django 内置的基于类的视图提供了很多功能，但其中有些你可能想单独使用。例如，你可能想写一个渲染模板以生成 HTTP 响应的视图，但又不能用 [`TemplateView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/base/#django.views.generic.base.TemplateView)；也许你只想在 `POST` 时渲染模板，而 `GET` 做完全不同的事。虽然你可以直接使用 [`TemplateResponse`](https://docs.djangoproject.com/en/6.1/ref/template-response/#django.template.response.TemplateResponse)，但这很可能导致重复的代码。

因此，Django 还提供了许多提供更细粒度功能的 mixin。例如，模板渲染被封装在 [`TemplateResponseMixin`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-simple/#django.views.generic.base.TemplateResponseMixin) 里。Django 参考文档中包含[所有 mixin 的完整文档](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins/)。

## 上下文与模板响应

这里提供了两个核心 mixin，它们有助于在基于类的视图中为模板的使用提供一致的接口。

**[`TemplateResponseMixin`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-simple/#django.views.generic.base.TemplateResponseMixin)**

每个返回 [`TemplateResponse`](https://docs.djangoproject.com/en/6.1/ref/template-response/#django.template.response.TemplateResponse) 的内置视图都会调用 `TemplateResponseMixin` 提供的 [`render_to_response()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-simple/#django.views.generic.base.TemplateResponseMixin.render_to_response) 方法。大多数情况下这个方法会替你调用（例如，[`TemplateView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/base/#django.views.generic.base.TemplateView) 和 [`DetailView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-display/#django.views.generic.detail.DetailView) 实现的 `get()` 方法都会调用它）；同样，你也不太需要覆盖它，不过如果你希望响应返回的不是通过 Django 模板渲染的内容，那就会需要。这方面的一个例子参见 [JSONResponseMixin 示例](#jsonresponsemixin-example)。

`render_to_response()` 本身会调用 [`get_template_names()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-simple/#django.views.generic.base.TemplateResponseMixin.get_template_names)，默认情况下它会在基于类的视图上查找 [`template_name`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-simple/#django.views.generic.base.TemplateResponseMixin.template_name)；另外两个 mixin（[`SingleObjectTemplateResponseMixin`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-single-object/#django.views.generic.detail.SingleObjectTemplateResponseMixin) 和 [`MultipleObjectTemplateResponseMixin`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-multiple-object/#django.views.generic.list.MultipleObjectTemplateResponseMixin)）覆盖了它，以便在处理实际对象时提供更灵活的默认值。

**[`ContextMixin`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-simple/#django.views.generic.base.ContextMixin)**

每个需要上下文数据的内置视图（例如为了渲染模板，包括上面的 `TemplateResponseMixin`）都应该调用 [`get_context_data()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-simple/#django.views.generic.base.ContextMixin.get_context_data)，并把它们想确保存在的数据作为关键字参数传入。`get_context_data()` 返回一个字典；在 `ContextMixin` 中它返回自己的关键字参数，但通常会覆盖它来给字典添加更多成员。你也可以使用 [`extra_context`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-simple/#django.views.generic.base.ContextMixin.extra_context) 属性。

## 构建 Django 的通用基于类的视图

我们来看看 Django 的两个通用基于类的视图是如何由提供细粒度功能的 mixin 构建起来的。我们会讨论 [`DetailView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-display/#django.views.generic.detail.DetailView)，它渲染对象的“详情”视图，以及 [`ListView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-display/#django.views.generic.list.ListView)，它会渲染对象列表（通常来自查询集），并可选地对它们分页。这会向我们介绍四个 mixin，它们合起来提供了处理单个 Django 对象或多个对象时有用的功能。

通用编辑视图（[`FormView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-editing/#django.views.generic.edit.FormView)，以及特定于模型的视图 [`CreateView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-editing/#django.views.generic.edit.CreateView)、[`UpdateView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-editing/#django.views.generic.edit.UpdateView) 和 [`DeleteView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-editing/#django.views.generic.edit.DeleteView)）以及基于日期的通用视图中也涉及 mixin。这些内容在 [mixin 参考文档](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins/)中有介绍。

### `DetailView`：处理单个 Django 对象

要展示某个对象的详情，我们基本上需要做两件事：查找该对象，然后用合适的模板和该对象作为上下文生成一个 [`TemplateResponse`](https://docs.djangoproject.com/en/6.1/ref/template-response/#django.template.response.TemplateResponse)。

为了获取对象，[`DetailView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-display/#django.views.generic.detail.DetailView) 依赖 [`SingleObjectMixin`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-single-object/#django.views.generic.detail.SingleObjectMixin)，它提供了一个 [`get_object()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-single-object/#django.views.generic.detail.SingleObjectMixin.get_object) 方法，该方法根据请求的 URL 确定对象（它查找 URLConf 中声明的 `pk` 和 `slug` 关键字参数，然后从视图上的 [`model`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-single-object/#django.views.generic.detail.SingleObjectMixin.model) 属性、或者（如果提供了的话）[`queryset`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-single-object/#django.views.generic.detail.SingleObjectMixin.queryset) 属性中查找该对象）。`SingleObjectMixin` 还覆盖了 [`get_context_data()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-simple/#django.views.generic.base.ContextMixin.get_context_data)，这个方法在 Django 所有内置的基于类的视图中都被用来为模板渲染提供上下文数据。

为了生成 [`TemplateResponse`](https://docs.djangoproject.com/en/6.1/ref/template-response/#django.template.response.TemplateResponse)，[`DetailView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/flattened-index/#DetailView) 使用 [`SingleObjectTemplateResponseMixin`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-single-object/#django.views.generic.detail.SingleObjectTemplateResponseMixin)，它扩展了 [`TemplateResponseMixin`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-simple/#django.views.generic.base.TemplateResponseMixin)，并如上所述覆盖了 [`get_template_names()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-simple/#django.views.generic.base.TemplateResponseMixin.get_template_names)。它实际上提供了一套相当精巧的选项，但大多数人会用的主要是 `<app_label>/<model_name>_detail.html`。`_detail` 部分可以通过在子类上把 [`template_name_suffix`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-single-object/#django.views.generic.detail.SingleObjectTemplateResponseMixin.template_name_suffix) 设为别的值来改变。（例如，[通用编辑视图](../generic-editing/index.md)对创建和更新视图使用 `_form`，对删除视图使用 `_confirm_delete`。）

### `ListView`：处理多个 Django 对象

对象列表大致遵循同样的模式：我们需要一个（可能分页的）对象列表，通常是一个 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet)，然后用该对象列表和合适的模板生成一个 [`TemplateResponse`](https://docs.djangoproject.com/en/6.1/ref/template-response/#django.template.response.TemplateResponse)。

为了获取对象，[`ListView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-display/#django.views.generic.list.ListView) 使用 [`MultipleObjectMixin`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-multiple-object/#django.views.generic.list.MultipleObjectMixin)，它同时提供了 [`get_queryset()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-multiple-object/#django.views.generic.list.MultipleObjectMixin.get_queryset) 和 [`paginate_queryset()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-multiple-object/#django.views.generic.list.MultipleObjectMixin.paginate_queryset)。与 [`SingleObjectMixin`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-single-object/#django.views.generic.detail.SingleObjectMixin) 不同，这里不需要根据 URL 的各个部分来确定要处理哪个查询集，所以默认使用视图类上的 [`queryset`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-multiple-object/#django.views.generic.list.MultipleObjectMixin.queryset) 或 [`model`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-multiple-object/#django.views.generic.list.MultipleObjectMixin.model) 属性。在这里覆盖 [`get_queryset()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-multiple-object/#django.views.generic.list.MultipleObjectMixin.get_queryset) 的一个常见原因，是动态地改变对象，比如根据当前用户，或者为博客排除未来的文章。

[`MultipleObjectMixin`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-multiple-object/#django.views.generic.list.MultipleObjectMixin) 还会覆盖 [`get_context_data()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-simple/#django.views.generic.base.ContextMixin.get_context_data)，以包含适用于分页的上下文变量（如果禁用分页则提供占位值）。它依赖以关键字参数传入的 `object_list`，而 [`ListView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/flattened-index/#ListView) 会安排好传入它。

为了生成 [`TemplateResponse`](https://docs.djangoproject.com/en/6.1/ref/template-response/#django.template.response.TemplateResponse)，[`ListView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/flattened-index/#ListView) 之后使用 [`MultipleObjectTemplateResponseMixin`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-multiple-object/#django.views.generic.list.MultipleObjectTemplateResponseMixin)。和上面的 [`SingleObjectTemplateResponseMixin`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-single-object/#django.views.generic.detail.SingleObjectTemplateResponseMixin) 一样，它覆盖了 [`get_template_names()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-multiple-object/#django.views.generic.list.MultipleObjectTemplateResponseMixin.get_template_names) 来提供一系列选项，其中最常用的是 `<app_label>/<model_name>_list.html`，`_list` 部分同样取自 [`template_name_suffix`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-multiple-object/#django.views.generic.list.MultipleObjectTemplateResponseMixin.template_name_suffix) 属性。（基于日期的通用视图使用 `_archive`、`_archive_year` 之类的后缀，以便为各种专门的基于日期的列表视图使用不同的模板。）

## 使用 Django 基于类视图的 mixin

现在我们已经看到了 Django 的通用基于类的视图如何使用所提供的 mixin，接下来看看组合它们的其他方式。我们仍然会把它们与内置的基于类的视图或其他通用基于类的视图组合起来，但这里会涉及一些 Django 开箱即用之外、更少见的问题。

> **警告**
>
> 并非所有 mixin 都能一起使用，也并非所有通用基于类的视图都能与所有其他 mixin 一起使用。这里我们给出几个确实可行的例子；如果你想组合其他功能，就必须考虑你所使用的不同类之间重叠的属性和方法之间的相互作用，以及[方法解析顺序](https://www.python.org/download/releases/2.3/mro/)会如何影响哪些版本的方法以何种顺序被调用。
>
> Django 的[基于类的视图](https://docs.djangoproject.com/en/6.1/ref/class-based-views/)和[基于类的视图 mixin](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins/)参考文档能帮助你理解哪些属性和方法可能在不同类和 mixin 之间引起冲突。
>
> 如果拿不准，通常更好的做法是退一步，把你的工作建立在 [`View`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/flattened-index/#View) 或 [`TemplateView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/flattened-index/#TemplateView) 之上，或许再加上 [`SingleObjectMixin`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-single-object/#django.views.generic.detail.SingleObjectMixin) 和 [`MultipleObjectMixin`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-multiple-object/#django.views.generic.list.MultipleObjectMixin)。虽然你最终可能会写更多代码，但它更可能被后来接手的人清楚地理解，而且需要担心的相互作用更少，也能省下一些思考的功夫。（当然，你随时可以翻看 Django 通用基于类的视图的实现来获取解决问题的灵感。）

### 将 `SingleObjectMixin` 与 View 一起使用

如果我们想写一个只响应 `POST` 的基于类的视图，我们会继承 [`View`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/base/#django.views.generic.base.View)，并在子类中写一个 `post()` 方法。但如果我们希望处理针对某个特定对象（由 URL 标识）的工作，就会需要 [`SingleObjectMixin`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-single-object/#django.views.generic.detail.SingleObjectMixin) 提供的功能。

我们将用在[通用基于类的视图简介](../generic-display/index.md)中用过的 `Author` 模型来演示。

**views.py**

```python
from django.http import HttpResponseForbidden, HttpResponseRedirect
from django.urls import reverse
from django.views import View
from django.views.generic.detail import SingleObjectMixin
from books.models import Author

class RecordInterestView(SingleObjectMixin, View):
    """Records the current user's interest in an author."""

    model = Author

    def post(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return HttpResponseForbidden()

        # Look up the author we're interested in.
        self.object = self.get_object()
        # Actually record interest somehow here!

        return HttpResponseRedirect(
            reverse("author-detail", kwargs={"pk": self.object.pk})
        )
```

在实践中，你大概会想把这份关注记录到键值存储里，而不是关系数据库中，所以那部分我们就省略了。视图中唯一需要操心使用 [`SingleObjectMixin`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-single-object/#django.views.generic.detail.SingleObjectMixin) 的地方，就是我们要查找所关注的作者那一步，它通过调用 `self.get_object()` 来完成。其余的一切都由这个 mixin 替我们处理。

我们可以很容易地把它挂到 URLs 上：

**urls.py**

```python
from django.urls import path
from books.views import RecordInterestView

urlpatterns = [
    # ...
    path(
        "author/<int:pk>/interest/",
        RecordInterestView.as_view(),
        name="author-interest",
    ),
]
```

注意 `pk` 命名组，[`get_object()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-single-object/#django.views.generic.detail.SingleObjectMixin.get_object) 用它来查找 `Author` 实例。你也可以使用 slug，或者 [`SingleObjectMixin`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-single-object/#django.views.generic.detail.SingleObjectMixin) 的其他任何特性。

### 将 `SingleObjectMixin` 与 `ListView` 一起使用

[`ListView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-display/#django.views.generic.list.ListView) 提供了内置的分页，但你可能想对一组通过外键与另一个对象关联的对象列表分页。在我们的出版例子中，你可能想对某个特定 publisher 的所有图书分页浏览。

一种做法是把 [`ListView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/flattened-index/#ListView) 与 [`SingleObjectMixin`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-single-object/#django.views.generic.detail.SingleObjectMixin) 组合起来，这样分页图书列表所用的查询集就可以挂在作为单个对象找到的 publisher 上。为了做到这一点，我们需要两个不同的查询集：

**供 [`ListView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-display/#django.views.generic.list.ListView) 使用的 `Book` 查询集**

由于我们可以拿到要列出其图书的 `Publisher`，我们覆盖 `get_queryset()` 并使用 `Publisher` 的[反向外键管理器](../../db/queries/index.md#backwards-related-objects)。

**供 [`get_object()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-single-object/#django.views.generic.detail.SingleObjectMixin.get_object) 使用的 `Publisher` 查询集**

我们将依赖 `get_object()` 的默认实现来获取正确的 `Publisher` 对象。不过，我们需要显式传入一个 `queryset` 参数，否则 `get_object()` 的默认实现会调用 `get_queryset()`，而我们已经覆盖了它，让它返回 `Book` 对象而不是 `Publisher` 对象。

> **注意**
>
> 我们必须仔细考虑 `get_context_data()`。由于 [`SingleObjectMixin`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-single-object/#django.views.generic.detail.SingleObjectMixin) 和 [`ListView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/flattened-index/#ListView) 如果设置了 `context_object_name`，都会把内容以它的值放进上下文数据里，所以我们改为显式确保 `Publisher` 在上下文数据中。只要我们记得调用 `super()`，[`ListView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/flattened-index/#ListView) 就会替我们添加合适的 `page_obj` 和 `paginator`。

现在我们可以写一个新的 `PublisherDetailView`：

```python
from django.views.generic import ListView
from django.views.generic.detail import SingleObjectMixin
from books.models import Publisher

class PublisherDetailView(SingleObjectMixin, ListView):
    paginate_by = 2
    template_name = "books/publisher_detail.html"

    def get(self, request, *args, **kwargs):
        self.object = self.get_object(queryset=Publisher.objects.all())
        return super().get(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["publisher"] = self.object
        return context

    def get_queryset(self):
        return self.object.book_set.all()
```

注意我们如何在 `get()` 中设置 `self.object`，这样之后就能在 `get_context_data()` 和 `get_queryset()` 中再次使用它。如果你没有设置 `template_name`，模板会默认使用普通的 [`ListView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/flattened-index/#ListView) 选择，在这个例子中会是 `"books/book_list.html"`，因为它是图书列表；[`ListView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/flattened-index/#ListView) 对 [`SingleObjectMixin`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-single-object/#django.views.generic.detail.SingleObjectMixin) 一无所知，所以它根本不知道这个视图与 `Publisher` 有什么关系。

例子中的 `paginate_by` 故意设得很小，这样你不必创建大量图书就能看到分页效果！下面是你想使用的模板：

```html+django
{% extends "base.html" %}

{% block content %}
    <h2>Publisher {{ publisher.name }}</h2>

    <ol>
      {% for book in page_obj %}
        <li>{{ book.title }}</li>
      {% endfor %}
    </ol>

    <div class="pagination">
        <span class="step-links">
            {% if page_obj.has_previous %}
                <a href="?page={{ page_obj.previous_page_number }}">previous</a>
            {% endif %}

            <span class="current">
                Page {{ page_obj.number }} of {{ paginator.num_pages }}.
            </span>

            {% if page_obj.has_next %}
                <a href="?page={{ page_obj.next_page_number }}">next</a>
            {% endif %}
        </span>
    </div>
{% endblock %}
```

## 避免更复杂的组合

一般来说，当你需要 [`TemplateResponseMixin`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-simple/#django.views.generic.base.TemplateResponseMixin) 和 [`SingleObjectMixin`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-single-object/#django.views.generic.detail.SingleObjectMixin) 的功能时，就可以用它们。如上所示，稍微留心一点，你甚至可以把 `SingleObjectMixin` 与 [`ListView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-display/#django.views.generic.list.ListView) 组合起来。然而，随着你尝试这样做，事情会变得越来越复杂，一条不错的经验法则是：

> **提示**
>
> 你的每个视图应该只使用来自通用基于类的视图某一组中的 mixin 或视图：[详情、列表](../generic-display/index.md)、[编辑](../generic-editing/index.md)和日期。例如，把 [`TemplateView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/flattened-index/#TemplateView)（内置视图）与 [`MultipleObjectMixin`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-multiple-object/#django.views.generic.list.MultipleObjectMixin)（通用列表）组合是没问题的，但把 `SingleObjectMixin`（通用详情）与 `MultipleObjectMixin`（通用列表）组合起来很可能会出问题。

为了展示当你试图变得更精巧时会发生什么，我们给出一个例子，它在有更简单解决方案的情况下牺牲了可读性和可维护性。首先，我们来看一个天真的尝试：把 [`DetailView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-display/#django.views.generic.detail.DetailView) 与 [`FormMixin`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-editing/#django.views.generic.edit.FormMixin) 组合起来，以便能把一个 Django [`Form`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.Form) `POST` 到我们用 [`DetailView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/flattened-index/#DetailView) 展示对象的同一个 URL。

### 将 `FormMixin` 与 `DetailView` 一起使用

回想一下我们早先同时使用 [`View`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/flattened-index/#View) 和 [`SingleObjectMixin`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-single-object/#django.views.generic.detail.SingleObjectMixin) 的例子。当时我们在记录用户对某个特定作者的关注；现在假设我们想让他们留下一条消息，说明他们为什么喜欢这位作者。同样，我们假定不会把它存到关系数据库中，而是存到某种更奇特的东西里，这里就不操心了。

这时候，很自然会想到用一个 [`Form`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.Form) 来封装用户浏览器发送给 Django 的信息。再假设我们大量投入于 [REST](https://en.wikipedia.org/wiki/Representational_state_transfer)，所以我们想用同一个 URL 既展示作者，也捕获用户发来的消息。让我们重写 `AuthorDetailView` 来实现这一点。

我们会保留 [`DetailView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/flattened-index/#DetailView) 对 `GET` 的处理，不过我们得往上下文数据里加一个 [`Form`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.Form)，这样就能在模板里渲染它。我们还想引入 [`FormMixin`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-editing/#django.views.generic.edit.FormMixin) 的表单处理，并写一点代码，让表单在 `POST` 时被恰当地调用。

> **注意**
>
> 我们使用 [`FormMixin`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-editing/#django.views.generic.edit.FormMixin) 并自己实现 `post()`，而不是试图把 [`DetailView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/flattened-index/#DetailView) 与 [`FormView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/flattened-index/#FormView)（后者已经提供了合适的 `post()`）混在一起，因为这两个视图都实现了 `get()`，事情会变得混乱得多。

我们新的 `AuthorDetailView` 长这样：

```python
# CAUTION: you almost certainly do not want to do this.
# It is provided as part of a discussion of problems you can
# run into when combining different generic class-based view
# functionality that is not designed to be used together.

from django import forms
from django.http import HttpResponseForbidden
from django.urls import reverse
from django.views.generic import DetailView
from django.views.generic.edit import FormMixin
from books.models import Author

class AuthorInterestForm(forms.Form):
    message = forms.CharField()

class AuthorDetailView(FormMixin, DetailView):
    model = Author
    form_class = AuthorInterestForm

    def get_success_url(self):
        return reverse("author-detail", kwargs={"pk": self.object.pk})

    def post(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return HttpResponseForbidden()
        self.object = self.get_object()
        form = self.get_form()
        if form.is_valid():
            return self.form_valid(form)
        else:
            return self.form_invalid(form)

    def form_valid(self, form):
        # Here, we would record the user's interest using the message
        # passed in form.cleaned_data['message']
        return super().form_valid(form)
```

`get_success_url()` 提供了重定向的目标，它会被用于 `form_valid()` 的默认实现。如前所述，我们必须提供自己的 `post()`。

### 更好的解决方案

[`FormMixin`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-editing/#django.views.generic.edit.FormMixin) 与 [`DetailView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/flattened-index/#DetailView) 之间微妙的相互作用数量已经在考验我们管理事务的能力了。你不太可能会想自己写这种类。

在这种情况下，你可以自己写 `post()` 方法，只把 [`DetailView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/flattened-index/#DetailView) 作为唯一的通用功能，不过编写 [`Form`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.Form) 处理代码会涉及大量重复。

另外，用一个单独的视图来处理表单，让它使用与 [`DetailView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/flattened-index/#DetailView) 不同的 [`FormView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-editing/#django.views.generic.edit.FormView)，也不必担心这些问题，工作量仍会比上面的做法少。

### 另一个更好的解决方案

我们真正想做的，是在同一个 URL 上使用两个不同的基于类的视图。那为什么不就这么做呢？我们这里有一个非常清晰的分工：`GET` 请求应该得到 [`DetailView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/flattened-index/#DetailView)（并把 [`Form`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.Form) 加到上下文数据中），而 `POST` 请求应该得到 [`FormView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/flattened-index/#FormView)。我们先设置好这些视图。

`AuthorDetailView` 视图与[我们第一次介绍 AuthorDetailView 时](../generic-display/index.md#generic-views-extra-work)几乎一样；我们必须自己写 `get_context_data()`，以便让模板能使用 `AuthorInterestForm`。为了清晰起见，我们省略之前的 `get_object()` 覆盖：

```python
from django import forms
from django.views.generic import DetailView
from books.models import Author

class AuthorInterestForm(forms.Form):
    message = forms.CharField()

class AuthorDetailView(DetailView):
    model = Author

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["form"] = AuthorInterestForm()
        return context
```

然后 `AuthorInterestFormView` 是一个 [`FormView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/flattened-index/#FormView)，但我们得引入 [`SingleObjectMixin`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-single-object/#django.views.generic.detail.SingleObjectMixin)，这样才能找到我们所说的那位作者，并且要记得设置 `template_name`，以确保表单出错时会渲染与 `AuthorDetailView` 在 `GET` 时所用的相同模板：

```python
from django.http import HttpResponseForbidden
from django.urls import reverse
from django.views.generic import FormView
from django.views.generic.detail import SingleObjectMixin

class AuthorInterestFormView(SingleObjectMixin, FormView):
    template_name = "books/author_detail.html"
    form_class = AuthorInterestForm
    model = Author

    def post(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return HttpResponseForbidden()
        self.object = self.get_object()
        return super().post(request, *args, **kwargs)

    def get_success_url(self):
        return reverse("author-detail", kwargs={"pk": self.object.pk})
```

最后我们在一个新的 `AuthorView` 视图里把这一切组合起来。我们已经知道，在基于类的视图上调用 [`as_view()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/base/#django.views.generic.base.View.as_view) 得到的对象行为与基于函数的视图完全一样，所以我们可以在选择两个子视图的地方这样做。

你可以像在 URLconf 中那样，把关键字参数传给 [`as_view()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/base/#django.views.generic.base.View.as_view)，例如，如果你希望 `AuthorInterestFormView` 的行为也出现在另一个 URL 上，但使用不同的模板：

```python
from django.views import View

class AuthorView(View):
    def get(self, request, *args, **kwargs):
        view = AuthorDetailView.as_view()
        return view(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        view = AuthorInterestFormView.as_view()
        return view(request, *args, **kwargs)
```

这种做法也可以用于任何其他通用基于类的视图，或你继承自 [`View`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/flattened-index/#View) 或 [`TemplateView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/flattened-index/#TemplateView) 的自有基于类的视图，因为它让不同的视图尽可能地保持独立。

## 不只是 HTML

基于类的视图大放异彩的地方，是你想把同一件事做很多次的时候。假设你在写一个 API，每个视图都应该返回 JSON 而不是渲染好的 HTML。

我们可以创建一个 mixin 类在所有视图中使用，把到 JSON 的转换只处理一次。

例如，一个 JSON mixin 可能长这样：

```python
from django.http import JsonResponse

class JSONResponseMixin:
    """
    A mixin that can be used to render a JSON response.
    """

    def render_to_json_response(self, context, **response_kwargs):
        """
        Returns a JSON response, transforming 'context' to make the payload.
        """
        return JsonResponse(self.get_data(context), **response_kwargs)

    def get_data(self, context):
        """
        Returns an object that will be serialized as JSON by json.dumps().
        """
        # Note: This is *EXTREMELY* naive; in reality, you'll need
        # to do much more complex handling to ensure that arbitrary
        # objects -- such as Django model instances or querysets
        # -- can be serialized as JSON.
        return context
```

> **注意**
>
> 关于如何正确地把 Django 模型和查询集转换成 JSON 的更多信息，请参阅[序列化 Django 对象](../../serialization/index.md)文档。

这个 mixin 提供了一个 `render_to_json_response()` 方法，其签名与 [`render_to_response()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-simple/#django.views.generic.base.TemplateResponseMixin.render_to_response) 相同。要使用它，我们需要把它混入（例如）`TemplateView`，并覆盖 `render_to_response()` 来改为调用 `render_to_json_response()`：

```python
from django.views.generic import TemplateView

class JSONView(JSONResponseMixin, TemplateView):
    def render_to_response(self, context, **response_kwargs):
        return self.render_to_json_response(context, **response_kwargs)
```

同样地，我们也可以把 mixin 与某个通用视图一起使用。我们可以把 `JSONResponseMixin` 与 [`BaseDetailView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-display/#django.views.generic.detail.BaseDetailView) 混合起来，做出自己的 [`DetailView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-display/#django.views.generic.detail.DetailView) 版本（也就是在混入模板渲染行为之前的 [`DetailView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-display/#django.views.generic.detail.DetailView)）：

```python
from django.views.generic.detail import BaseDetailView

class JSONDetailView(JSONResponseMixin, BaseDetailView):
    def render_to_response(self, context, **response_kwargs):
        return self.render_to_json_response(context, **response_kwargs)
```

然后这个视图就可以像其他任何 [`DetailView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-display/#django.views.generic.detail.DetailView) 一样部署，行为完全相同——只是响应的格式不同。

如果你想真正大胆一些，甚至可以混合出一个 [`DetailView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-display/#django.views.generic.detail.DetailView) 子类，它能根据 HTTP 请求的某个属性（例如查询参数或 HTTP 头）返回*同时*包含 HTML 和 JSON 的内容。把 `JSONResponseMixin` 和 [`SingleObjectTemplateResponseMixin`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-single-object/#django.views.generic.detail.SingleObjectTemplateResponseMixin) 都混入进去，并覆盖 [`render_to_response()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-simple/#django.views.generic.base.TemplateResponseMixin.render_to_response) 的实现，根据用户请求的响应类型交给相应的渲染方法：

```python
from django.views.generic.detail import SingleObjectTemplateResponseMixin

class HybridDetailView(
    JSONResponseMixin, SingleObjectTemplateResponseMixin, BaseDetailView
):
    def render_to_response(self, context):
        # Look for a 'format=json' GET argument
        if self.request.GET.get("format") == "json":
            return self.render_to_json_response(context)
        else:
            return super().render_to_response(context)
```

由于 Python 解析方法重载的方式，对 `super().render_to_response(context)` 的调用最终会调用 [`TemplateResponseMixin`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-simple/#django.views.generic.base.TemplateResponseMixin) 的 [`render_to_response()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-simple/#django.views.generic.base.TemplateResponseMixin.render_to_response) 实现。
