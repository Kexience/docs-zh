---
source_url: https://docs.djangoproject.com/en/6.1/intro/tutorial04/
source_hash: sha256:7a36a08062a46542264349562c979f5af3dbbd095713681909f7417649ed9a8f
translated_at: 2026-12-03T16:06:17+08:00
translation_version: 1
---

# 编写你的第一个 Django 应用，第 4 部分

本教程从[教程 3](../tutorial03/index.md)结束的地方继续。我们继续开发投票应用，这次聚焦于表单处理，以及精简我们的代码。

> **在哪里寻求帮助：**
>
> 如果你在学习本教程的过程中遇到困难，请前往 FAQ 的[获取帮助](https://docs.djangoproject.com/en/6.1/faq/help/)一节。

## 编写一个最小化的表单

我们更新上一节教程中的投票详情模板（“polls/detail.html”），让它包含一个 HTML `<form>` 元素：

**polls/templates/polls/detail.html**

```html+django
<form action="{% url 'polls:vote' question.id %}" method="post">
{% csrf_token %}
<fieldset>
    <legend><h1>{{ question.question_text }}</h1></legend>
    {% if error_message %}<p><strong>{{ error_message }}</strong></p>{% endif %}
    {% for choice in question.choice_set.all %}
        <input type="radio" name="choice" id="choice{{ forloop.counter }}" value="{{ choice.id }}">
        <label for="choice{{ forloop.counter }}">{{ choice.choice_text }}</label><br>
    {% endfor %}
</fieldset>
<input type="submit" value="Vote">
</form>
```

简单说明一下：

- 上面的模板为每个问题选项显示一个单选按钮。每个单选按钮的 `value` 是与之对应的选项 ID。每个单选按钮的 `name` 是 `"choice"`。也就是说，当有人选中某个单选按钮并提交表单时，它会发送 POST 数据 `choice=#`，其中 # 是被选中选项的 ID。这就是 HTML 表单的基本概念。
- 我们把表单的 `action` 设为 `{% url 'polls:vote' question.id %}`，并把 `method` 设为 `"post"`。使用 `method="post"`（而不是 `method="get"`）非常重要，因为提交这个表单会在服务器端改动数据。每当你创建一个会在服务器端改动数据的表单时，都要用 `method="post"`。这个提示并非 Django 特有，而是一般的 Web 开发良好实践。
- `forloop.counter` 表示 [`for`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-for) 标签已经循环了多少次。
- 由于我们创建的是一个 POST 表单（它可能修改数据），就需要考虑跨站请求伪造。好消息是，你不必太操心，因为 Django 自带了一套有用的防护系统。简而言之，所有指向站内 URL 的 POST 表单都应该使用 [`{% csrf_token %}`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-csrf_token) 模板标签。

现在，我们来创建一个 Django 视图，处理提交上来的数据并做点事情。回想一下，在[教程 3](../tutorial03/index.md)中，我们为投票应用创建了一个 URLconf，其中包含这一行：

**polls/urls.py**

```python
path("<int:question_id>/vote/", views.vote, name="vote"),
```

我们还创建了 `vote()` 函数的一个占位实现。现在我们来写一个真正的版本。把下面的内容加到 `polls/views.py` 中：

**polls/views.py**

```python
from django.db.models import F
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import get_object_or_404, render
from django.urls import reverse

from .models import Choice, Question

# ...
def vote(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    try:
        selected_choice = question.choice_set.get(pk=request.POST["choice"])
    except (KeyError, Choice.DoesNotExist):
        # Redisplay the question voting form.
        return render(
            request,
            "polls/detail.html",
            {
                "question": question,
                "error_message": "You didn't select a choice.",
            },
        )
    else:
        selected_choice.votes = F("votes") + 1
        selected_choice.save()
        # Always return an HttpResponseRedirect after successfully dealing
        # with POST data. This prevents data from being posted twice if a
        # user hits the Back button.
        return HttpResponseRedirect(reverse("polls:results", args=(question.id,)))
```

这段代码里有几样本教程尚未涉及的东西：

- [`request.POST`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest.POST) 是一个类字典对象，让你按关键字名称访问提交的数据。在这里，`request.POST['choice']` 以字符串形式返回被选中选项的 ID。[`request.POST`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest.POST) 的值永远是字符串。

  注意，Django 也提供了 [`request.GET`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest.GET)，用同样的方式访问 GET 数据——但我们在代码里明确使用 [`request.POST`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest.POST)，以确保数据只在通过 POST 调用时才会被改动。
- 如果 POST 数据里没有 `choice`，`request.POST['choice']` 会抛出 [`KeyError`](https://docs.python.org/3/builtins/exceptions.html#KeyError)。上面的代码会捕获 [`KeyError`](https://docs.python.org/3/builtins/exceptions.html#KeyError)，并在没有提供 `choice` 时带着错误信息重新显示问题表单。
- `F("votes") + 1` [指示数据库](https://docs.djangoproject.com/en/6.1/ref/models/expressions/#avoiding-race-conditions-using-f)把票数加 1。
- 增加选项计数之后，代码返回的是 [`HttpResponseRedirect`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponseRedirect)，而不是普通的 [`HttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse)。[`HttpResponseRedirect`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponseRedirect) 只接受一个参数：用户将被重定向到的 URL（本处这个 URL 是如何构造的，见下一点）。

  正如上面 Python 注释所指出的，成功处理完 POST 数据后，始终应该返回 [`HttpResponseRedirect`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponseRedirect)。这个提示并非 Django 特有，而是一般的 Web 开发良好实践。
- 在这个例子中，我们在 [`HttpResponseRedirect`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponseRedirect) 的构造函数里调用了 [`reverse()`](https://docs.djangoproject.com/en/6.1/ref/urlresolvers/#django.urls.reverse) 函数。这个函数可以帮你避免在视图函数里硬编码 URL。它接收我们想把控制权交给的那个视图的名称，以及指向该视图的 URL 模式中的变量部分。在这里，使用我们在[教程 3](../tutorial03/index.md)中配置的 URLconf，这个 [`reverse()`](https://docs.djangoproject.com/en/6.1/ref/urlresolvers/#django.urls.reverse) 调用会返回类似这样的字符串

  ```python
  "/polls/3/results/"
  ```

  其中 `3` 是 `question.id` 的值。这个重定向后的 URL 随后会调用 `'results'` 视图来显示最终页面。

正如[教程 3](../tutorial03/index.md)中提到的，`request` 是一个 [`HttpRequest`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest) 对象。关于 [`HttpRequest`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest) 对象的更多内容，请参阅[请求与响应文档](https://docs.djangoproject.com/en/6.1/ref/request-response/)。

当有人在某个问题下投票后，`vote()` 视图会重定向到这个问题对应的结果页。我们来写这个视图：

**polls/views.py**

```python
from django.shortcuts import get_object_or_404, render

def results(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    return render(request, "polls/results.html", {"question": question})
```

这与[教程 3](../tutorial03/index.md)中的 `detail()` 视图几乎一模一样，唯一的区别是模板名。我们稍后会消除这种重复。

现在，创建 `polls/results.html` 模板：

**polls/templates/polls/results.html**

```html+django
<h1>{{ question.question_text }}</h1>

<ul>
{% for choice in question.choice_set.all %}
    <li>{{ choice.choice_text }} -- {{ choice.votes }} vote{{ choice.votes|pluralize }}</li>
{% endfor %}
</ul>

<a href="{% url 'polls:detail' question.id %}">Vote again?</a>
```

现在，在浏览器里访问 `/polls/1/` 并为这个问题投票。你应该会看到一个每次投票后都会更新的结果页。如果你没选任何选项就提交表单，应该会看到错误信息。

## 使用通用视图：代码越少越好

`detail()`（来自[教程 3](../tutorial03/index.md)）和 `results()` 视图都非常短——而且如上所述，是重复的。显示投票列表的 `index()` 视图也类似。

这些视图代表了基础 Web 开发中一种常见的场景：根据 URL 中传入的参数从数据库取数据、加载模板并返回渲染后的模板。因为这种情况太常见了，Django 提供了一个捷径，叫作“通用视图”系统。

通用视图把常见模式抽象到了这样的程度：你甚至不需要写 Python 代码就能写出一个应用。例如，[`ListView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-display/#django.views.generic.list.ListView) 和 [`DetailView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-display/#django.views.generic.detail.DetailView) 这两个通用视图，分别抽象了“显示对象列表”和“显示某类特定对象的详情页”这两个概念。

我们把投票应用改造成使用通用视图系统，这样就可以删掉一大堆自己写的代码。为此需要分几步来做：

1. 改造 URLconf。
2. 删掉一些旧的、不再需要的视图。
3. 引入基于 Django 通用视图的新视图。

细节请继续往下读。

> **为什么要折腾代码？**
>
> 通常，在编写 Django 应用时，你会先评估通用视图是否适合你的问题，并从一开始就用它们，而不是写到一半再重构。但本教程有意一直聚焦于“用笨办法”写视图，以便把重点放在核心概念上。
>
> 在开始使用计算器之前，你应该先懂基本的数学。

### 修改 URLconf

首先，打开 `polls/urls.py` URLconf，按下面的方式修改：

**polls/urls.py**

```python
from django.urls import path

from . import views

app_name = "polls"
urlpatterns = [
    path("", views.IndexView.as_view(), name="index"),
    path("<int:pk>/", views.DetailView.as_view(), name="detail"),
    path("<int:pk>/results/", views.ResultsView.as_view(), name="results"),
    path("<int:question_id>/vote/", views.vote, name="vote"),
]
```

注意，第二个和第三个模式的路径字符串中，匹配模式的名称从 `<question_id>` 变成了 `<pk>`。这是必要的，因为我们将用 [`DetailView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-display/#django.views.generic.detail.DetailView) 通用视图替换 `detail()` 和 `results()` 视图，而它期望从 URL 中捕获的主键值名称是 `"pk"`。

### 修改视图

接下来，我们要删掉旧的 `index`、`detail` 和 `results` 视图，改用 Django 的通用视图。为此，打开 `polls/views.py` 文件，按下面的方式修改：

**polls/views.py**

```python
from django.db.models import F
from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404, render
from django.urls import reverse
from django.views import generic

from .models import Choice, Question

class IndexView(generic.ListView):
    template_name = "polls/index.html"
    context_object_name = "latest_question_list"

    def get_queryset(self):
        """Return the last five published questions."""
        return Question.objects.order_by("-pub_date")[:5]

class DetailView(generic.DetailView):
    model = Question
    template_name = "polls/detail.html"

class ResultsView(generic.DetailView):
    model = Question
    template_name = "polls/results.html"

def vote(request, question_id):
    # same as above, no changes needed.
    ...
```

每个通用视图都需要知道它将作用于哪个模型。这可以通过 `model` 属性（在本例中，`DetailView` 和 `ResultsView` 用 `model =
Question`）或通过定义 [`get_queryset()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-multiple-object/#django.views.generic.list.MultipleObjectMixin.get_queryset) 方法（如 `IndexView` 所示）来提供。

默认情况下，[`DetailView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-display/#django.views.generic.detail.DetailView) 通用视图使用名为 `<app name>/<model name>_detail.html` 的模板。在我们的例子里，它会使用模板 `"polls/question_detail.html"`。`template_name` 属性用来告诉 Django 使用指定的模板名，而不是自动生成的默认模板名。我们同样为 `results` 列表视图指定了 `template_name`——这样可以确保结果视图和详情视图在渲染时外观不同，尽管它们在背后都是 [`DetailView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-display/#django.views.generic.detail.DetailView)。

同样地，[`ListView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-display/#django.views.generic.list.ListView) 通用视图使用名为 `<app name>/<model
name>_list.html` 的默认模板；我们用 `template_name` 告诉 [`ListView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-display/#django.views.generic.list.ListView) 改用已有的 `"polls/index.html"` 模板。

在本教程前面的部分，模板被传入的 context 中包含 `question` 和 `latest_question_list` 这两个 context 变量。对于 `DetailView`，`question` 变量是自动提供的——因为我们使用的是 Django 模型（`Question`），Django 能够为 context 变量确定一个合适的名字。不过对于 ListView，自动生成的 context 变量是 `question_list`。要覆盖它，我们提供了 `context_object_name` 属性，指定我们想用 `latest_question_list`。另一种做法是修改模板去匹配新的默认 context 变量——但让 Django 使用你想要的变量要容易得多。

运行服务器，用你基于通用视图的新投票应用试试。

关于通用视图的完整细节，请参阅[通用视图文档](https://docs.djangoproject.com/en/6.1/topics/class-based-views/)。

当你对表单和通用视图都比较熟悉之后，请阅读[本教程的第 5 部分](../tutorial05/index.md)，了解如何测试我们的投票应用。
