---
source_url: https://docs.djangoproject.com/en/6.1/intro/tutorial03/
source_hash: sha256:dc6cd78393cc4c0234eac1033e03b9536271fcc396dc9db45cb980f2504d10c0
translated_at: 2026-12-03T16:06:17+08:00
translation_version: 1
---

# 编写你的第一个 Django 应用，第 3 部分

本教程从[教程 2](../tutorial02/index.md)结束的地方继续。我们继续开发投票应用，这次聚焦于创建公开界面——“视图”。

> **在哪里寻求帮助：**
>
> 如果你在学习本教程的过程中遇到困难，请前往 FAQ 的[获取帮助](https://docs.djangoproject.com/en/6.1/faq/help/)一节。

## 概览

视图是 Django 应用中一类“网页”，它通常服务于某个特定功能，并有一个特定的模板。例如，在一个博客应用中，你可能有下面这些视图：

- 博客首页——显示最新的几篇日志。
- 日志“详情”页——单篇日志的永久链接页面。
- 按年份归档页——显示给定年份中所有有日志的月份。
- 按月份归档页——显示给定月份中所有有日志的日期。
- 按日期归档页——显示给定日期中的所有日志。
- 评论操作——处理向某篇日志提交评论。

在我们的投票应用里，会有下面四个视图：

- 问题“首页”——显示最新的几个问题。
- 问题“详情”页——显示问题文字，不显示结果，但有一个投票表单。
- 问题“结果”页——显示某个问题的结果。
- 投票操作——处理对某个问题中某个选项的投票。

在 Django 中，网页和其他内容都由视图提供。每个视图由一个 Python 函数（对于基于类的视图则是方法）表示。Django 通过检查所请求的 URL（确切地说，是域名之后的那部分 URL）来选择一个视图。

你在上网时可能见过 `ME2/Sites/dirmod.htm?sid=&type=gen&mod=Core+Pages&gid=A6CD4967199A42D9B65B1B` 这种“美景”。你会很高兴地知道，Django 允许我们使用比这优雅得多的 *URL 模式*。

URL 模式就是 URL 的一般形式——例如：`/newsarchive/<year>/<month>/`。

要从 URL 到视图，Django 使用了所谓的“URLconf”。URLconf 把 URL 模式映射到视图。

本教程提供了使用 URLconf 的基础指导，更多信息可以参考 [URL 分发器](https://docs.djangoproject.com/en/6.1/topics/http/urls/)。

## 编写更多视图

现在我们在 `polls/views.py` 里再加几个视图。这些视图稍有不同，因为它们接收一个参数：

**polls/views.py**

```python
def detail(request, question_id):
    return HttpResponse("You're looking at question %s." % question_id)

def results(request, question_id):
    response = "You're looking at the results of question %s."
    return HttpResponse(response % question_id)

def vote(request, question_id):
    return HttpResponse("You're voting on question %s." % question_id)
```

通过添加下面这些 [`path()`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.urls.path) 调用，把这些新视图接入 `polls.urls` 模块：

**polls/urls.py**

```python
from django.urls import path

from . import views

urlpatterns = [
    # ex: /polls/
    path("", views.index, name="index"),
    # ex: /polls/5/
    path("<int:question_id>/", views.detail, name="detail"),
    # ex: /polls/5/results/
    path("<int:question_id>/results/", views.results, name="results"),
    # ex: /polls/5/vote/
    path("<int:question_id>/vote/", views.vote, name="vote"),
]
```

在浏览器里看看“/polls/34/”。它会运行 `detail()` 函数，并显示你在 URL 中提供的那个 ID。再试试“/polls/34/results/”和“/polls/34/vote/”——它们会显示占位的结果页和投票页。

当有人向你的网站请求一个页面时——比如“/polls/34/”，Django 会加载 `mysite.urls` 这个 Python 模块，因为 [`ROOT_URLCONF`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-ROOT_URLCONF) 配置指向它。它找到名为 `urlpatterns` 的变量，按顺序遍历其中的模式。在 `'polls/'` 处找到匹配后，它把匹配的文本（`"polls/"`）切掉，把剩下的文本——`"34/"`——送到 ‘polls.urls’ URLconf 继续处理。在那里它匹配 `'<int:question_id>/'`，从而像这样调用 `detail()` 视图：

```pycon
detail(request=<HttpRequest object>, question_id=34)
```

`question_id=34` 这部分来自 `<int:question_id>`。尖括号会“捕获”URL 的一部分，并把它作为关键字参数传给视图函数。字符串里 `question_id` 这部分定义了用于标识匹配模式的名称，`int` 部分则是一个转换器，决定 URL 路径的这一段应该匹配什么样的模式。冒号（`:`）把转换器与模式名分开。

## 编写真正能干点事的视图

每个视图负责做两件事之一：返回一个包含所请求页面内容的 [`HttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse) 对象，或者抛出一个诸如 [`Http404`](https://docs.djangoproject.com/en/6.1/topics/http/views/#django.http.Http404) 的异常。剩下的都随你。

你的视图可以从数据库读记录，也可以不读。它可以用 Django 的模板系统，也可以用第三方 Python 模板系统，或者都不用。它可以生成 PDF 文件、输出 XML、即时创建 ZIP 文件，做任何你想做的事，用任何你想用的 Python 库。

Django 只想要那个 [`HttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse)。或者一个异常。

为了方便，我们使用 Django 自带的数据库 API，这在[教程 2](../tutorial02/index.md)中已经讲过。下面是新版 `index()` 视图的一个尝试，它按发布日期显示系统中最近的 5 个投票问题，用逗号分隔：

**polls/views.py**

```python
from django.http import HttpResponse

from .models import Question

def index(request):
    latest_question_list = Question.objects.order_by("-pub_date")[:5]
    output = ", ".join([q.question_text for q in latest_question_list])
    return HttpResponse(output)

# Leave the rest of the views (detail, results, vote) unchanged
```

不过这里有个问题：页面的设计硬编码在视图里了。如果你想改变页面的外观，就得修改这段 Python 代码。所以我们改用 Django 的模板系统，通过创建一个视图可以使用的模板，把设计与 Python 代码分开。

首先，在 `polls` 目录下创建一个名为 `templates` 的目录。Django 会在里面查找模板。

项目的 [`TEMPLATES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES) 配置描述了 Django 将如何加载和渲染模板。默认配置文件配置了一个 `DjangoTemplates` 后端，其 [`APP_DIRS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES-APP_DIRS) 选项被设为 `True`。按约定，`DjangoTemplates` 会在 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 中的每一个应用里查找名为“templates”的子目录。

在你刚创建的 `templates` 目录里，再创建一个名为 `polls` 的目录，并在其中创建一个名为 `index.html` 的文件。也就是说，你的模板应该位于 `polls/templates/polls/index.html`。由于上面描述的 `app_directories` 模板加载器的工作方式，你可以在 Django 中用 `polls/index.html` 引用这个模板。

> **模板命名空间**
>
> 我们*或许*可以直接把模板放在 `polls/templates` 里（而不另建一个 `polls` 子目录），但那其实是个坏主意。Django 会选择它找到的第一个名字匹配的模板，如果你在*另一个*应用里有一个同名模板，Django 就无法区分它们。我们需要能够把 Django 指向正确的那个，而确保这一点最好的办法就是给它们加上*命名空间*：也就是把这些模板放到以应用自身命名的*另一个*目录里。

把下面的代码放进那个模板：

**polls/templates/polls/index.html**

```html+django
{% if latest_question_list %}
    <ul>
    {% for question in latest_question_list %}
        <li><a href="/polls/{{ question.id }}/">{{ question.question_text }}</a></li>
    {% endfor %}
    </ul>
{% else %}
    <p>No polls are available.</p>
{% endif %}
```

> **注意**
>
> 为了让教程更简短，所有模板示例都使用不完整的 HTML。在你自己的项目中，应该使用[完整的 HTML 文档](https://developer.mozilla.org/en-US/docs/Learn/HTML/Introduction_to_HTML/Getting_started#anatomy_of_an_html_document)。

现在我们更新 `polls/views.py` 里的 `index` 视图，让它使用这个模板：

**polls/views.py**

```python
from django.http import HttpResponse
from django.template import loader

from .models import Question

def index(request):
    latest_question_list = Question.objects.order_by("-pub_date")[:5]
    template = loader.get_template("polls/index.html")
    context = {"latest_question_list": latest_question_list}
    return HttpResponse(template.render(context, request))
```

这段代码加载名为 `polls/index.html` 的模板，并传给它一个 context。context 是一个字典，把模板变量名映射到 Python 对象。

在浏览器里访问“/polls/”加载这个页面，你应该会看到一个项目列表，其中包含[教程 2](../tutorial02/index.md)里那个“What’s up”问题。链接指向该问题的详情页。

### 一个捷径：[`render()`](https://docs.djangoproject.com/en/6.1/topics/http/shortcuts/#django.shortcuts.render)

“加载模板、填充 context 并返回一个包含渲染结果的 [`HttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse) 对象”是一种非常常见的惯用法。Django 为此提供了一个捷径。下面是重写后的完整 `index()` 视图：

**polls/views.py**

```python
from django.shortcuts import render

from .models import Question

def index(request):
    latest_question_list = Question.objects.order_by("-pub_date")[:5]
    context = {"latest_question_list": latest_question_list}
    return render(request, "polls/index.html", context)
```

注意，一旦我们在所有这些视图里都这么做了，就不再需要导入 [`loader`](https://docs.djangoproject.com/en/6.1/topics/templates/#module-django.template.loader) 和 [`HttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse)（如果你还保留着 `detail`、`results` 和 `vote` 的占位方法，那就还需要 `HttpResponse`）。

[`render()`](https://docs.djangoproject.com/en/6.1/topics/http/shortcuts/#django.shortcuts.render) 函数把 request 对象作为第一个参数，把模板名作为第二个参数，把一个字典作为可选的第三个参数。它返回用给定 context 渲染给定模板得到的 [`HttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse) 对象。

## 抛出 404 错误

现在我们来处理问题详情视图——即显示某个投票问题文字的那个页面。视图如下：

**polls/views.py**

```python
from django.http import Http404
from django.shortcuts import render

from .models import Question

# ...
def detail(request, question_id):
    try:
        question = Question.objects.get(pk=question_id)
    except Question.DoesNotExist:
        raise Http404("Question does not exist")
    return render(request, "polls/detail.html", {"question": question})
```

这里的新概念是：如果请求的 ID 对应的问题不存在，视图就抛出 [`Http404`](https://docs.djangoproject.com/en/6.1/topics/http/views/#django.http.Http404) 异常。

关于可以在那个 `polls/detail.html` 模板里放什么，我们稍后再讨论；但如果你想尽快让上面的例子跑起来，一个只包含下面内容的文件：

**polls/templates/polls/detail.html**

```html+django
{{ question }}
```

就可以先让你开始。

### 一个捷径：[`get_object_or_404()`](https://docs.djangoproject.com/en/6.1/topics/http/shortcuts/#django.shortcuts.get_object_or_404)

“使用 [`get()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.get)，并在对象不存在时抛出 [`Http404`](https://docs.djangoproject.com/en/6.1/topics/http/views/#django.http.Http404)”是一种非常常见的惯用法。Django 为此提供了一个捷径。下面是重写后的 `detail()` 视图：

**polls/views.py**

```python
from django.shortcuts import get_object_or_404, render

from .models import Question

# ...
def detail(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    return render(request, "polls/detail.html", {"question": question})
```

[`get_object_or_404()`](https://docs.djangoproject.com/en/6.1/topics/http/shortcuts/#django.shortcuts.get_object_or_404) 函数把 Django 模型作为第一个参数，后面跟着任意数量的关键字参数，这些参数会传给模型管理器的 [`get()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.get) 函数。如果对象不存在，它就抛出 [`Http404`](https://docs.djangoproject.com/en/6.1/topics/http/views/#django.http.Http404)。

> **设计哲学**
>
> 为什么我们要用 [`get_object_or_404()`](https://docs.djangoproject.com/en/6.1/topics/http/shortcuts/#django.shortcuts.get_object_or_404) 这个辅助函数，而不是在更高层自动捕获 [`ObjectDoesNotExist`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.core.exceptions.ObjectDoesNotExist) 异常，或者让模型 API 抛出 [`Http404`](https://docs.djangoproject.com/en/6.1/topics/http/views/#django.http.Http404) 而不是 [`ObjectDoesNotExist`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.core.exceptions.ObjectDoesNotExist)？
>
> 因为那样会把模型层耦合到视图层。Django 最重要的设计目标之一就是保持松散耦合。一些受控的耦合被引入到了 [`django.shortcuts`](https://docs.djangoproject.com/en/6.1/topics/http/shortcuts/#module-django.shortcuts) 模块中。

还有一个 [`get_list_or_404()`](https://docs.djangoproject.com/en/6.1/topics/http/shortcuts/#django.shortcuts.get_list_or_404) 函数，它的工作方式与 [`get_object_or_404()`](https://docs.djangoproject.com/en/6.1/topics/http/shortcuts/#django.shortcuts.get_object_or_404) 一样——只是用 [`filter()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.filter) 而不是 [`get()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.get)。如果列表为空，它就抛出 [`Http404`](https://docs.djangoproject.com/en/6.1/topics/http/views/#django.http.Http404)。

## 使用模板系统

回到我们投票应用的 `detail()` 视图。给定 context 变量 `question`，`polls/detail.html` 模板可能长这样：

**polls/templates/polls/detail.html**

```html+django
<h1>{{ question.question_text }}</h1>
<ul>
{% for choice in question.choice_set.all %}
    <li>{{ choice.choice_text }}</li>
{% endfor %}
</ul>
```

模板系统使用点查找语法来访问变量属性。在 `{{ question.question_text }}` 这个例子里，Django 先对对象 `question` 做字典查找。如果失败，就尝试属性查找——在本例中，属性查找成功。如果属性查找也失败了，它还会尝试列表索引查找。

方法调用发生在 [`{% for %}`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-for) 循环里：`question.choice_set.all` 被解释为 Python 代码 `question.choice_set.all()`，它返回一个 `Choice` 对象的可迭代对象，正好可以在 [`{% for %}`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-for) 标签中使用。

关于模板的更多内容，请参阅[模板指南](https://docs.djangoproject.com/en/6.1/topics/templates/)。

## 去掉模板中硬编码的 URL

还记得吗，我们在 `polls/index.html` 模板中编写指向某个问题的链接时，链接是这样部分硬编码的：

```html+django
<li><a href="/polls/{{ question.id }}/">{{ question.question_text }}</a></li>
```

这种硬编码、紧耦合的做法的问题在于：在有大量模板的项目里，修改 URL 会变得很棘手。不过，由于你在 `polls.urls` 模块的 [`path()`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.urls.path) 函数里定义了 `name` 参数，你可以用 `{% url %}` 模板标签来摆脱对 URL 配置中具体路径的依赖：

```html+django
<li><a href="{% url 'detail' question.id %}">{{ question.question_text }}</a></li>
```

它的工作方式是查找 `polls.urls` 模块中指定的 URL 定义。你可以在下面看到 URL 名称 ‘detail’ 究竟是在哪里定义的：

```python
...
# the 'name' value as called by the {% url %} template tag
path("<int:question_id>/", views.detail, name="detail"),
...
```

如果你想把投票详情视图的 URL 改成别的，比如改成 `polls/specifics/12/` 而不是现在的样子，那么你不用去改模板（或一堆模板），而要去改 `polls/urls.py`：

```python
...
# added the word 'specifics'
path("specifics/<int:question_id>/", views.detail, name="detail"),
...
```

## 给 URL 名称加命名空间

这个教程项目只有一个应用，`polls`。在真实的 Django 项目中，可能有五个、十个、二十个甚至更多应用。Django 如何在它们之间区分 URL 名称？例如，`polls` 应用有一个 `detail` 视图，同一个项目里一个博客应用也可能有一个。使用 `{% url %}` 模板标签时，怎样才能让 Django 知道该为某个 URL 创建哪个应用的视图？

答案是给你的 URLconf 添加命名空间。在 `polls/urls.py` 文件中，加上一个 `app_name` 来设置应用命名空间：

**polls/urls.py**

```python
from django.urls import path

from . import views

app_name = "polls"
urlpatterns = [
    path("", views.index, name="index"),
    path("<int:question_id>/", views.detail, name="detail"),
    path("<int:question_id>/results/", views.results, name="results"),
    path("<int:question_id>/vote/", views.vote, name="vote"),
]
```

现在把你的 `polls/index.html` 模板从：

**polls/templates/polls/index.html**

```html+django
<li><a href="{% url 'detail' question.id %}">{{ question.question_text }}</a></li>
```

改为指向带命名空间的详情视图：

**polls/templates/polls/index.html**

```html+django
<li><a href="{% url 'polls:detail' question.id %}">{{ question.question_text }}</a></li>
```

当你熟悉了编写视图之后，请阅读[本教程的第 4 部分](../tutorial04/index.md)，了解表单处理和通用视图的基础知识。
