---
source_url: https://docs.djangoproject.com/en/6.1/topics/class-based-views/generic-display/
source_hash: sha256:7230a54ede38aa0785e667edd8b1ff1d427776aca69e36f7466aa4285b318185
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 内置的基于类的通用视图

编写 Web 应用可能很单调，因为我们会一遍又一遍地重复某些模式。Django 试图在模型层和模板层消除一部分单调，但 Web 开发者在视图层也会经历这种乏味。

Django 的*通用视图*就是为了减轻这种痛苦而开发的。它们把视图开发中常见的某些惯用法和模式抽象出来，这样你就能快速编写常见的数据视图，而不必写太多代码。

我们可以识别出某些常见任务，比如显示对象列表，然后编写显示*任意*对象列表的代码。之后，相关的模型可以作为额外参数传给 URLconf。

Django 自带以下通用视图：

- 为单个对象显示列表页和详情页。如果我们要创建一个管理会议的应用，那么 `TalkListView` 和 `RegisteredUserListView` 就是列表视图的例子。单个演讲页面就是我们所说的“详情”视图的例子。
- 以年/月/日归档页、相关详情页和“最新”页的形式展示基于日期的对象。
- 允许用户创建、更新和删除对象——无论是否经过授权。

合在一起，这些视图提供了执行开发者最常遇到的任务的接口。

## 扩展通用视图

毫无疑问，使用通用视图可以大幅加快开发速度。但在大多数项目中，总会出现通用视图不再够用的时刻。事实上，新手 Django 开发者最常问的问题就是如何让通用视图处理更广泛的情况。

这也是通用视图在 1.3 版本中被重新设计的原因之一——以前它们是一些带有一大堆令人眼花缭乱选项的视图函数；现在，与其在 URLconf 中传入大量配置，推荐的扩展通用视图方式是继承它们，并覆盖其属性或方法。

话虽如此，通用视图也会有极限。如果你发现自己很难把视图实现成通用视图的子类，那么用自己需要的代码、以你自写的基于类的视图或函数视图来实现可能更有效。

在一些第三方应用中还有更多通用视图的例子，或者你也可以按需自己编写。

## 对象的通用视图

[`TemplateView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/base/#django.views.generic.base.TemplateView) 当然很有用，但 Django 的通用视图在展示数据库内容时才是真正大放异彩的地方。由于这是一项如此常见的任务，Django 自带了一些内置通用视图来帮助生成对象的列表视图和详情视图。

我们先从一些展示对象列表或单个对象的例子开始。

我们将使用这些模型：

```python
# models.py
from django.db import models

class Publisher(models.Model):
    name = models.CharField(max_length=30)
    address = models.CharField(max_length=50)
    city = models.CharField(max_length=60)
    state_province = models.CharField(max_length=30)
    country = models.CharField(max_length=50)
    website = models.URLField()

    class Meta:
        ordering = ["-name"]

    def __str__(self):
        return self.name

class Author(models.Model):
    salutation = models.CharField(max_length=10)
    name = models.CharField(max_length=200)
    email = models.EmailField()
    headshot = models.ImageField(upload_to="author_headshots")

    def __str__(self):
        return self.name

class Book(models.Model):
    title = models.CharField(max_length=100)
    authors = models.ManyToManyField("Author")
    publisher = models.ForeignKey(Publisher, on_delete=models.CASCADE)
    publication_date = models.DateField()
```

现在我们需要定义一个视图：

```python
# views.py
from django.views.generic import ListView
from books.models import Publisher

class PublisherListView(ListView):
    model = Publisher
```

最后把这个视图挂到你的 urls 里：

```python
# urls.py
from django.urls import path
from books.views import PublisherListView

urlpatterns = [
    path("publishers/", PublisherListView.as_view()),
]
```

这就是我们需要写的全部 Python 代码。不过我们还需要写一个模板。我们可以通过给视图添加 `template_name` 属性来明确告诉它使用哪个模板，但在没有显式指定模板时，Django 会根据对象的名字推断出一个。在这个例子中，推断出的模板会是 `"books/publisher_list.html"`——其中“books”部分来自定义该模型的应用名称，而“publisher”部分是模型名称的小写版本。

> **注意**
>
> 因此，当（例如）`DjangoTemplates` 后端的 `APP_DIRS` 选项在 [`TEMPLATES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES) 中被设为 True 时，一个模板位置可能是：/path/to/project/books/templates/books/publisher_list.html

这个模板会使用一个包含所有 publisher 对象的、名为 `object_list` 的变量作为上下文来渲染。模板可能长这样：

```html+django
{% extends "base.html" %}

{% block content %}
    <h2>Publishers</h2>
    <ul>
        {% for publisher in object_list %}
            <li>{{ publisher.name }}</li>
        {% endfor %}
    </ul>
{% endblock %}
```

真的就这么简单。通用视图的所有出色特性都来自修改通用视图上设置的属性。[通用视图参考](https://docs.djangoproject.com/en/6.1/ref/class-based-views/)详细记录了所有通用视图及其选项；本文档的其余部分将讨论一些你可能用来定制和扩展通用视图的常见方式。

### 让模板上下文更“友好”

你可能已经注意到，我们的示例 publisher 列表模板把所有 publisher 都存在名为 `object_list` 的变量里。这样虽然能正常工作，但对模板作者来说并不太“友好”：他们必须“凭空知道”这里处理的是 publisher。

好吧，如果你处理的是模型对象，这件事已经为你做好了。当你处理一个对象或查询集时，Django 能够用模型类名的小写版本来填充上下文。这是在默认的 `object_list` 条目之外额外提供的，但包含完全相同的数据，即 `publisher_list`。

如果这仍然不太合适，你可以手动设置上下文变量的名称。通用视图上的 `context_object_name` 属性指定要使用的上下文变量：

```python
# views.py
from django.views.generic import ListView
from books.models import Publisher

class PublisherListView(ListView):
    model = Publisher
    context_object_name = "my_favorite_publishers"
```

提供一个有用的 `context_object_name` 总归是个好主意。设计模板的同事会感谢你的。

### 添加额外的上下文

你经常需要呈现通用视图所提供信息之外的一些额外信息。例如，设想在每个 publisher 详情页上显示所有图书的列表。[`DetailView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-display/#django.views.generic.detail.DetailView) 通用视图会把 publisher 提供给上下文，但我们如何把额外的信息放进那个模板呢？

答案是继承 [`DetailView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-display/#django.views.generic.detail.DetailView)，并提供你自己的 `get_context_data` 方法实现。默认实现会把正在展示的对象加到模板中，但你可以覆盖它来发送更多内容：

```python
from django.views.generic import DetailView
from books.models import Book, Publisher

class PublisherDetailView(DetailView):
    model = Publisher

    def get_context_data(self, **kwargs):
        # Call the base implementation first to get a context
        context = super().get_context_data(**kwargs)
        # Add in a QuerySet of all the books
        context["book_list"] = Book.objects.all()
        return context
```

> **注意**
>
> 通常，`get_context_data` 会把所有父类的上下文数据与当前类的上下文数据合并。要在你希望改变上下文的自己的类中保持这一行为，务必在超类上调用 `get_context_data`。当没有两个类试图定义同一个键时，这会产生预期结果。然而，如果某个类在父类设置某个键之后（在调用 super 之后）试图覆盖它，那么该类的任何子类若想确保覆盖所有父类，也需要在 super 之后显式设置它。如果你遇到麻烦，请检查视图的方法解析顺序。
>
> 另一个需要考虑的点是，基于类的通用视图提供的上下文数据会覆盖上下文处理器提供的数据；示例参见 [`get_context_data()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-single-object/#django.views.generic.detail.SingleObjectMixin.get_context_data)。

### 查看对象的子集

现在我们来仔细看看一直使用的 `model` 参数。`model` 参数指定视图将操作的数据库模型，它在所有操作单个对象或一组对象的通用视图上都可用。不过，`model` 参数并不是指定视图要操作的对象的唯一方式——你也可以用 `queryset` 参数指定对象列表：

```python
from django.views.generic import DetailView
from books.models import Publisher

class PublisherDetailView(DetailView):
    context_object_name = "publisher"
    queryset = Publisher.objects.all()
```

指定 `model = Publisher` 是 `queryset =
Publisher.objects.all()` 的简写。不过，通过使用 `queryset` 定义一个经过过滤的对象列表，你可以更精确地指定视图中可见的对象（关于 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) 对象的更多信息参见[执行查询](../../db/queries/index.md)，完整细节参见[基于类的视图参考](https://docs.djangoproject.com/en/6.1/ref/class-based-views/)）。

举个例子，我们可能想按出版日期对图书列表排序，最新的排在最前面：

```python
from django.views.generic import ListView
from books.models import Book

class BookListView(ListView):
    queryset = Book.objects.order_by("-publication_date")
    context_object_name = "book_list"
```

这是个相当精简的例子，但它很好地说明了这个思路。通常你想要的会不止是重排对象。如果你想展示某个特定 publisher 的图书列表，可以使用同样的技巧：

```python
from django.views.generic import ListView
from books.models import Book

class AcmeBookListView(ListView):
    context_object_name = "book_list"
    queryset = Book.objects.filter(publisher__name="ACME Publishing")
    template_name = "books/acme_list.html"
```

注意，除了过滤后的 `queryset`，我们还使用了自定义的模板名称。如果不这样做，通用视图会使用与“原版”对象列表相同的模板，而那可能不是我们想要的。

还要注意，这并不是处理特定 publisher 图书的优雅方式。如果我们想再加一个 publisher 页面，就需要在 URLconf 中再加几行，而 publisher 一多就会变得不合理。我们将在下一节处理这个问题。

> **注意**
>
> 如果你请求 `/books/acme/` 时得到 404，请检查确认你确实有一个名为‘ACME Publishing’的 Publisher。对于这种情况，通用视图有一个 `allow_empty` 参数。更多细节参见[基于类的视图参考](https://docs.djangoproject.com/en/6.1/ref/class-based-views/)。

### 动态过滤

另一个常见需求是按 URL 中的某个键来过滤列表页中给出的对象。前面我们把 publisher 的名称硬编码在 URLconf 里，但如果我们要写一个显示某个任意 publisher 的所有图书的视图呢？

方便的是，`ListView` 有一个我们可以覆盖的 [`get_queryset()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-multiple-object/#django.views.generic.list.MultipleObjectMixin.get_queryset) 方法。默认情况下，它返回 `queryset` 属性的值，但我们可以用它来添加更多逻辑。

让这一切奏效的关键在于，当基于类的视图被调用时，各种有用的东西会被存放在 `self` 上；除了请求（`self.request`），还包括按 URLconf 捕获的位置参数（`self.args`）和基于名称的参数（`self.kwargs`）。

这里，我们有一个带单个捕获组的 URLconf：

```python
# urls.py
from django.urls import path
from books.views import PublisherBookListView

urlpatterns = [
    path("books/<publisher>/", PublisherBookListView.as_view()),
]
```

接下来，我们来写 `PublisherBookListView` 视图本身：

```python
# views.py
from django.shortcuts import get_object_or_404
from django.views.generic import ListView
from books.models import Book, Publisher

class PublisherBookListView(ListView):
    template_name = "books/books_by_publisher.html"

    def get_queryset(self):
        self.publisher = get_object_or_404(Publisher, name=self.kwargs["publisher"])
        return Book.objects.filter(publisher=self.publisher)
```

用 `get_queryset` 给查询集选择添加逻辑，既方便又强大。例如，如果需要，我们可以用 `self.request.user` 按当前用户过滤，或者其他更复杂的逻辑。

我们还可以同时把 publisher 加到上下文中，这样就能在模板里使用它：

```python
# ...

def get_context_data(self, **kwargs):
    # Call the base implementation first to get a context
    context = super().get_context_data(**kwargs)
    # Add in the publisher
    context["publisher"] = self.publisher
    return context
```

### 执行额外的工作

我们将要看的最后一个常见模式，是在调用通用视图之前或之后做一些额外工作。

设想我们的 `Author` 模型上有一个 `last_accessed` 字段，我们用它来记录最后一次有人查看该作者的时间：

```python
# models.py
from django.db import models

class Author(models.Model):
    salutation = models.CharField(max_length=10)
    name = models.CharField(max_length=200)
    email = models.EmailField()
    headshot = models.ImageField(upload_to="author_headshots")
    last_accessed = models.DateTimeField()
```

通用的 `DetailView` 类对这个字段一无所知，但我们同样可以写一个自定义视图来保持该字段更新。

首先，我们需要在 URLconf 中添加一个作者详情部分，指向自定义视图：

```python
from django.urls import path
from books.views import AuthorDetailView

urlpatterns = [
    # ...
    path("authors/<int:pk>/", AuthorDetailView.as_view(), name="author-detail"),
]
```

然后我们编写新视图——`get_object` 是获取对象的方法——所以我们覆盖它并包装这次调用：

```python
from django.utils import timezone
from django.views.generic import DetailView
from books.models import Author

class AuthorDetailView(DetailView):
    queryset = Author.objects.all()

    def get_object(self):
        obj = super().get_object()
        # Record the last accessed date
        obj.last_accessed = timezone.now()
        obj.save()
        return obj
```

> **注意**
>
> 这里的 URLconf 使用命名组 `pk`——这个名称是 `DetailView` 用来查找用于过滤查询集的主键值的默认名称。
>
> 如果你想把该组叫别的名字，可以在视图上设置 [`pk_url_kwarg`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-single-object/#django.views.generic.detail.SingleObjectMixin.pk_url_kwarg)。
