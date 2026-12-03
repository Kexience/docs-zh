---
source_url: https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-display/
source_hash: sha256:610f28f19acf8043c53b46f2f865f95cf1881a9c267aa0763040f58f3e342e4b
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 通用显示视图

以下两个通用基于类的视图旨在显示数据。在许多项目中，它们通常是最常用的视图。

## `DetailView`

**class django.views.generic.detail.DetailView**

在此视图执行期间，`self.object` 将包含该视图正在操作的对象。

**祖先类（MRO）**

此视图从以下视图继承方法和属性：

- [`django.views.generic.detail.SingleObjectTemplateResponseMixin`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectTemplateResponseMixin)
- [`django.views.generic.base.TemplateResponseMixin`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin)
- [`django.views.generic.detail.BaseDetailView`](#django.views.generic.detail.BaseDetailView)
- [`django.views.generic.detail.SingleObjectMixin`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin)
- [`django.views.generic.base.View`](../base/index.md#django.views.generic.base.View)

**方法流程图**

1. [`setup()`](../base/index.md#django.views.generic.base.View.setup)
2. [`dispatch()`](../base/index.md#django.views.generic.base.View.dispatch)
3. [`http_method_not_allowed()`](../base/index.md#django.views.generic.base.View.http_method_not_allowed)
4. [`get_template_names()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.get_template_names)
5. [`get_slug_field()`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.get_slug_field)
6. [`get_queryset()`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.get_queryset)
7. [`get_object()`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.get_object)
8. [`get_context_object_name()`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.get_context_object_name)
9. [`get_context_data()`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin.get_context_data)
10. [`get()`](#django.views.generic.detail.BaseDetailView.get)
11. [`render_to_response()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.render_to_response)

**示例 myapp/views.py**：

```python
from django.utils import timezone
from django.views.generic.detail import DetailView

from articles.models import Article

class ArticleDetailView(DetailView):
    model = Article

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["now"] = timezone.now()
        return context
```

**示例 myapp/urls.py**：

```python
from django.urls import path

from article.views import ArticleDetailView

urlpatterns = [
    path("<slug:slug>/", ArticleDetailView.as_view(), name="article-detail"),
]
```

**示例 myapp/article_detail.html**：

```html+django
<h1>{{ object.headline }}</h1>
<p>{{ object.content }}</p>
<p>Reporter: {{ object.reporter }}</p>
<p>Published: {{ object.pub_date|date }}</p>
<p>Date: {{ now|date }}</p>
```

**class django.views.generic.detail.BaseDetailView**

用于显示单个对象的基视图。它不打算被直接使用，而是作为 [`django.views.generic.detail.DetailView`](#django.views.generic.detail.DetailView) 或其他表示单个对象详细信息的视图的父类。

**祖先类（MRO）**

此视图从以下视图继承方法和属性：

- [`django.views.generic.detail.SingleObjectMixin`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin)
- [`django.views.generic.base.View`](../base/index.md#django.views.generic.base.View)

**方法**

**get(*request*, **args*, ***kwargs*)**

把 `object` 添加到上下文中。

## `ListView`

**class django.views.generic.list.ListView**

表示对象列表的页面。

在此视图执行期间，`self.object_list` 将包含该视图正在操作的对象列表（通常是查询集，但不一定）。

**祖先类（MRO）**

此视图从以下视图继承方法和属性：

- [`django.views.generic.list.MultipleObjectTemplateResponseMixin`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectTemplateResponseMixin)
- [`django.views.generic.base.TemplateResponseMixin`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin)
- [`django.views.generic.list.BaseListView`](#django.views.generic.list.BaseListView)
- [`django.views.generic.list.MultipleObjectMixin`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin)
- [`django.views.generic.base.View`](../base/index.md#django.views.generic.base.View)

**方法流程图**

1. [`setup()`](../base/index.md#django.views.generic.base.View.setup)
2. [`dispatch()`](../base/index.md#django.views.generic.base.View.dispatch)
3. [`http_method_not_allowed()`](../base/index.md#django.views.generic.base.View.http_method_not_allowed)
4. [`get_template_names()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.get_template_names)
5. [`get_queryset()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_queryset)
6. [`get_context_object_name()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_context_object_name)
7. [`get_context_data()`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.get_context_data)
8. [`get()`](#django.views.generic.list.BaseListView.get)
9. [`render_to_response()`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin.render_to_response)

**示例 views.py**：

```python
from django.utils import timezone
from django.views.generic.list import ListView

from articles.models import Article

class ArticleListView(ListView):
    model = Article
    paginate_by = 100  # if pagination is desired

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["now"] = timezone.now()
        return context
```

**示例 myapp/urls.py**：

```python
from django.urls import path

from article.views import ArticleListView

urlpatterns = [
    path("", ArticleListView.as_view(), name="article-list"),
]
```

**示例 myapp/article_list.html**：

```html+django
<h1>Articles</h1>
<ul>
{% for article in object_list %}
    <li>{{ article.pub_date|date }} - {{ article.headline }}</li>
{% empty %}
    <li>No articles yet.</li>
{% endfor %}
</ul>
```

如果你使用分页，可以改写[分页文档中的示例模板](../../../topics/pagination/index.md#paginating-a-list-view)。

**class django.views.generic.list.BaseListView**

用于显示对象列表的基视图。它不打算被直接使用，而是作为 [`django.views.generic.list.ListView`](#django.views.generic.list.ListView) 或其他表示对象列表的视图的父类。

**祖先类（MRO）**

此视图从以下视图继承方法和属性：

- [`django.views.generic.list.MultipleObjectMixin`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin)
- [`django.views.generic.base.View`](../base/index.md#django.views.generic.base.View)

**方法**

**get(*request*, **args*, ***kwargs*)**

把 `object_list` 添加到上下文中。如果 [`allow_empty`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.allow_empty) 为 True，则显示空列表。如果 [`allow_empty`](../mixins-multiple-object/index.md#django.views.generic.list.MultipleObjectMixin.allow_empty) 为 False，则引发 404 错误。
