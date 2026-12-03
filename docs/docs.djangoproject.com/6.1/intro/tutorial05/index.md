---
source_url: https://docs.djangoproject.com/en/6.1/intro/tutorial05/
source_hash: sha256:fdb8f3c7cd538f598ec6b4ca06171d373006dabc388c88497a772e8faa4c1fcb
translated_at: 2026-12-03T16:06:17+08:00
translation_version: 1
---

# 编写你的第一个 Django 应用，第 5 部分

本教程从[教程 4](../tutorial04/index.md)结束的地方继续。我们已经构建了一个投票应用，现在要为它编写一些自动化测试。

> **在哪里寻求帮助：**
>
> 如果你在学习本教程的过程中遇到困难，请前往 FAQ 的[获取帮助](https://docs.djangoproject.com/en/6.1/faq/help/)一节。

## 介绍自动化测试

### 什么是自动化测试？

测试是检查你的代码运行情况的例程。

测试可以在不同层次上进行。有些测试针对很小的细节（*某个模型方法是否按预期返回值？*），另一些则考察软件的整体运行（*在站点上的一系列用户输入是否产生预期结果？*）。这与你之前在[教程 2](../tutorial02/index.md)中用 [`shell`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-shell) 检查某个方法的行为，或者运行应用并输入数据来观察其行为，并无不同。

*自动化*测试的区别在于，测试工作由系统替你完成。你只需创建一次测试集，之后当你改动应用时，就可以检查代码是否仍按最初的意图工作，而不必再做那些耗时的手工测试。

### 为什么需要编写测试

那么，为什么要写测试，而且为什么是现在？

你可能觉得自己光是学 Python/Django 就已经够忙了，再多学一样、多做一件事似乎既让人不堪重负，也许还没必要。毕竟我们的投票应用现在运行得好好的；费劲去写自动化测试并不会让它运行得更好。如果创建投票应用就是你这辈子最后一点 Django 编程，那么没错，你不需要知道怎么写自动化测试。但如果不是这样，现在正是学习的好时机。

#### 测试能帮你省时间

在某种程度上，“看看它好像能跑”已经算是一种令人满意的测试了。在更复杂的应用里，组件之间可能有几十个复杂的交互。

其中任何一个组件的改动，都可能对应用的行为产生意想不到的后果。要检查它是否“看起来还能跑”，可能意味着你得用二十种不同的测试数据把代码功能走一遍，以确认自己没有弄坏什么——这可不是利用时间的好方式。

当自动化测试能在几秒钟内替你做这件事时，这一点就更加明显了。如果出了问题，测试还能帮你找出导致意外行为的那段代码。

有时候，从富有成效、充满创造力的编程工作中抽身出来，去面对写测试这件平淡乏味的事情，确实像件苦差事，尤其是在你明知代码运行正常的时候。

不过，写测试这件事，比花几个小时手工测试应用、或者试图找出新引入问题的原因，要令人满足得多。

#### 测试不仅能发现问题，还能预防问题

把测试仅仅看作开发中消极的一面，是一种误解。

没有测试，应用的目的或预期行为可能相当不透明。即便是你自己写的代码，有时你也会在里面东翻西找，想弄清它到底在干什么。

测试改变了这一点：它们从内部照亮你的代码；当出问题时，它们把光打在出问题的那部分上——*哪怕你压根没意识到它出了问题*。

#### 测试让你的代码更有吸引力

你可能写出了一段出色的软件，但你会发现许多其他开发者拒绝对它多看一眼，因为它缺少测试；没有测试，他们就不会信任它。Django 最初的开发者之一 Jacob Kaplan-Moss 说：“没有测试的代码，从设计上就是坏的。”

其他开发者希望在认真对待你的软件之前先看到测试，这也是你应当开始写测试的又一个理由。

#### 测试有助于团队协作

前面几点是从单个开发者维护应用的角度写的。复杂的应用会由团队来维护。测试保证了同事不会无意中弄坏你的代码（也保证你不会在不知情的情况下弄坏他们的）。如果你想以 Django 程序员为生，就必须擅长写测试！

## 基本的测试策略

写测试有很多种方式。

有些程序员遵循一种叫作“[测试驱动开发](https://en.wikipedia.org/wiki/Test-driven_development)”的纪律；他们实际上先写测试，再写代码。这看起来有点反直觉，但其实与大多数人常做的事类似：他们先描述一个问题，然后写代码去解决它。测试驱动开发把这个过程形式化到一个 Python 测试用例里。

更常见的情况是，测试新手会先写一些代码，后来才觉得它应该有些测试。也许早点写测试会更好，但开始永远不晚。

有时候很难想清楚从哪里开始写测试。如果你已经写了数千行 Python，挑点什么来测可能并不容易。这种情况下，一个有效的办法是：下次做改动时——无论是添加新功能还是修 bug——就顺手写下你的第一个测试。

那我们现在就动手吧。

## 编写我们的第一个测试

### 我们发现了一个 bug

幸运的是，`polls` 应用里恰好有个小 bug 等着我们修：`Question.was_published_recently()` 方法在 `Question` 于最近一天内发布时返回 `True`（这是正确的），但当 `Question` 的 `pub_date` 位于未来时也返回 `True`（这显然不对）。

用 [`shell`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-shell) 在一个日期位于未来的问题上验证这个 bug：

**Linux/macOS**

```console
$ python manage.py shell
```

**Windows**

```text
...\> py manage.py shell
```

```pycon
>>> import datetime
>>> from django.utils import timezone
>>> # create a Question instance with pub_date 30 days in the future
>>> future_question = Question(pub_date=timezone.now() + datetime.timedelta(days=30))
>>> # was it published recently?
>>> future_question.was_published_recently()
True
```

既然未来的东西不算“最近”，这显然是错的。

### 创建一个能暴露该 bug 的测试

我们刚才在 [`shell`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-shell) 中为测试这个问题所做的事，正是我们在自动化测试里可以做的事，所以把它变成一个自动化测试吧。

应用测试的常规位置是应用里的 `tests.py` 文件；测试系统会自动在任何以 `test` 开头的文件中查找测试。

把下面的内容放进 `polls` 应用里的 `tests.py` 文件：

**polls/tests.py**

```python
import datetime

from django.test import TestCase
from django.utils import timezone

from .models import Question

class QuestionModelTests(TestCase):
    def test_was_published_recently_with_future_question(self):
        """
        was_published_recently() returns False for questions whose pub_date
        is in the future.
        """
        time = timezone.now() + datetime.timedelta(days=30)
        future_question = Question(pub_date=time)
        self.assertIs(future_question.was_published_recently(), False)
```

这里我们创建了一个 [`django.test.TestCase`](https://docs.djangoproject.com/en/6.1/topics/testing/tools/#django.test.TestCase) 的子类，其中一个方法创建了一个 `pub_date` 位于未来的 `Question` 实例。然后我们检查 `was_published_recently()` 的输出——它*本应*是 False。

### 运行测试

在终端里，我们可以运行这个测试：

**Linux/macOS**

```console
$ python manage.py test polls
```

**Windows**

```text
...\> py manage.py test polls
```

你会看到类似这样的输出：

```bash
Creating test database for alias 'default'...
System check identified no issues (0 silenced).
F
======================================================================
FAIL: test_was_published_recently_with_future_question (polls.tests.QuestionModelTests)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/path/to/djangotutorial/polls/tests.py", line 16, in test_was_published_recently_with_future_question
    self.assertIs(future_question.was_published_recently(), False)
AssertionError: True is not False

----------------------------------------------------------------------
Ran 1 test in 0.001s

FAILED (failures=1)
Destroying test database for alias 'default'...
```

> **报错不一样？**
>
> 如果你看到的是 `NameError`，那你可能漏掉了[第 2 部分](../tutorial02/index.md#tutorial02-import-timezone)里的某一步，那里我们给 `polls/models.py` 添加了 `datetime` 和 `timezone` 的导入。把那一节里的导入复制过来，再运行一次测试。

发生的事情是这样的：

- `manage.py test polls` 在 `polls` 应用里查找测试
- 它找到了 [`django.test.TestCase`](https://docs.djangoproject.com/en/6.1/topics/testing/tools/#django.test.TestCase) 类的一个子类
- 它为测试目的创建了一个专用的数据库
- 它查找测试方法——即名称以 `test` 开头的方法
- 在 `test_was_published_recently_with_future_question` 中，它创建了一个 `pub_date` 位于 30 天后的 `Question` 实例
- ……并且使用 `assertIs()` 方法发现它的 `was_published_recently()` 返回了 `True`，而我们希望它返回 `False`

测试告诉了我们哪个测试失败了，甚至告诉了我们失败发生在哪一行。

### 修复这个 bug

我们已经知道问题出在哪：如果 `pub_date` 位于未来，`Question.was_published_recently()` 应该返回 `False`。修改 `models.py` 中的这个方法，让它在日期同样位于过去时才返回 `True`：

**polls/models.py**

```python
def was_published_recently(self):
    now = timezone.now()
    return now - datetime.timedelta(days=1) <= self.pub_date <= now
```

再运行一次测试：

```pytb
Creating test database for alias 'default'...
System check identified no issues (0 silenced).
.
----------------------------------------------------------------------
Ran 1 test in 0.001s

OK
Destroying test database for alias 'default'...
```

在发现一个 bug 之后，我们写了一个能暴露它的测试，并修正了代码，让测试通过。

未来这个应用还可能出很多别的问题，但我们可以确信不会无意中重新引入这个 bug，因为一运行测试它就会立刻提醒我们。我们可以认为应用的这一小部分被永远安全地固定住了。

### 更全面的测试

既然走到这里，我们可以进一步把 `was_published_recently()` 方法固定下来；说实话，如果修一个 bug 时又引入另一个 bug，那就太难堪了。

在同一个类里再加两个测试方法，更全面地测试这个方法的行为：

**polls/tests.py**

```python
def test_was_published_recently_with_old_question(self):
    """
    was_published_recently() returns False for questions whose pub_date
    is older than 1 day.
    """
    time = timezone.now() - datetime.timedelta(days=1, seconds=1)
    old_question = Question(pub_date=time)
    self.assertIs(old_question.was_published_recently(), False)

def test_was_published_recently_with_recent_question(self):
    """
    was_published_recently() returns True for questions whose pub_date
    is within the last day.
    """
    time = timezone.now() - datetime.timedelta(hours=23, minutes=59, seconds=59)
    recent_question = Question(pub_date=time)
    self.assertIs(recent_question.was_published_recently(), True)
```

现在我们有三个测试，确认 `Question.was_published_recently()` 对过去、最近和未来的问题都返回合理的值。

再说一次，`polls` 是一个很小的应用，但无论它今后变得多复杂、与别的什么代码交互，我们现在都有了一些保证：我们为之编写了测试的这个方法，会以预期的方式表现。

## 测试一个视图

投票应用相当不挑剔：它会发布任何问题，包括 `pub_date` 位于未来的问题。我们应当改进这一点。把 `pub_date` 设在未来，应该意味着该 Question 在那个时刻发布，但在那之前不可见。

### 针对视图的测试

上面修 bug 时，我们是先写测试、再写修复代码。这其实是测试驱动开发的一个例子，但先做哪一步其实无关紧要。

在第一个测试中，我们密切关注代码的内部行为。而在这个测试里，我们想检查用户通过浏览器所体验到的行为。

在尝试修复任何东西之前，先看看手头有哪些工具。

### Django 测试客户端

Django 提供了一个测试用 [`Client`](https://docs.djangoproject.com/en/6.1/topics/testing/tools/#django.test.Client)，用来在视图层面模拟用户与代码的交互。我们可以在 `tests.py` 里使用它，甚至可以在 [`shell`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-shell) 里使用。

我们还是从 [`shell`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-shell) 开始，这里有几件事在 `tests.py` 里是不需要的。第一件是在 [`shell`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-shell) 中搭建测试环境：

**Linux/macOS**

```console
$ python manage.py shell
```

**Windows**

```text
...\> py manage.py shell
```

```pycon
>>> from django.test.utils import setup_test_environment
>>> setup_test_environment()
```

[`setup_test_environment()`](https://docs.djangoproject.com/en/6.1/topics/testing/advanced/#django.test.utils.setup_test_environment) 会安装一个模板渲染器，让我们能够检查响应上一些本来无法访问的额外属性，比如 `response.context`。注意，这个方法*不会*建立测试数据库，所以下面的操作是针对现有数据库运行的，输出可能因你已创建的问题不同而略有差异。如果你的 `settings.py` 中 `TIME_ZONE` 不正确，可能会得到意外的结果。如果你不记得之前设置过它，继续之前先检查一下。

接下来我们需要导入测试客户端类（稍后在 `tests.py` 中我们会用自带客户端的 [`django.test.TestCase`](https://docs.djangoproject.com/en/6.1/topics/testing/tools/#django.test.TestCase) 类，所以这里不需要这一步）：

```pycon
>>> from django.test import Client
>>> # create an instance of the client for our use
>>> client = Client()
```

准备好之后，我们就可以让客户端替我们干点活了：

```pycon
>>> # get a response from '/'
>>> response = client.get("/")
Not Found: /
>>> # we should expect a 404 from that address; if you instead see an
>>> # "Invalid HTTP_HOST header" error and a 400 response, you probably
>>> # omitted the setup_test_environment() call described earlier.
>>> response.status_code
404
>>> # on the other hand we should expect to find something at '/polls/'
>>> # we'll use 'reverse()' rather than a hardcoded URL
>>> from django.urls import reverse
>>> response = client.get(reverse("polls:index"))
>>> response.status_code
200
>>> response.content
b'\n    <ul>\n    \n        <li><a href="/polls/1/">What&#x27;s up?</a></li>\n    \n    </ul>\n\n'
>>> response.context["latest_question_list"]
<QuerySet [<Question: What's up?>]>
```

### 改进我们的视图

投票列表显示了尚未发布的问题（即 `pub_date` 位于未来的那些）。我们来修好这一点。

在[教程 4](../tutorial04/index.md)中，我们引入了一个基于 [`ListView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-display/#django.views.generic.list.ListView) 的基于类的视图：

**polls/views.py**

```python
class IndexView(generic.ListView):
    template_name = "polls/index.html"
    context_object_name = "latest_question_list"

    def get_queryset(self):
        """Return the last five published questions."""
        return Question.objects.order_by("-pub_date")[:5]
```

我们需要修改 `get_queryset()` 方法，让它同时把日期与 `timezone.now()` 比较。首先需要添加一个导入：

**polls/views.py**

```python
from django.utils import timezone
```

然后像这样修改 `get_queryset` 方法：

**polls/views.py**

```python
def get_queryset(self):
    """
    Return the last five published questions (not including those set to be
    published in the future).
    """
    return Question.objects.filter(pub_date__lte=timezone.now()).order_by("-pub_date")[
        :5
    ]
```

`Question.objects.filter(pub_date__lte=timezone.now())` 返回一个查询集，其中包含 `pub_date` 小于或等于——也就是早于或等于——`timezone.now()` 的 `Question`。

### 测试我们的新视图

现在你可以启动 `runserver`、在浏览器中打开站点、创建几个日期在过去和未来的 `Question` 条目，然后确认只有已发布的那些被列出，以此让自己满意。你肯定不想*每次做出可能影响这一点的改动时*都这么做——所以我们还是基于上面的 [`shell`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-shell) 会话创建一个测试。

把下面的内容加到 `polls/tests.py`：

**polls/tests.py**

```python
from django.urls import reverse
```

然后我们创建一个创建问题的快捷函数以及一个新的测试类：

**polls/tests.py**

```python
def create_question(question_text, days):
    """
    Create a question with the given `question_text` and published the
    given number of `days` offset to now (negative for questions published
    in the past, positive for questions that have yet to be published).
    """
    time = timezone.now() + datetime.timedelta(days=days)
    return Question.objects.create(question_text=question_text, pub_date=time)

class QuestionIndexViewTests(TestCase):
    def test_no_questions(self):
        """
        If no questions exist, an appropriate message is displayed.
        """
        response = self.client.get(reverse("polls:index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "No polls are available.")
        self.assertQuerySetEqual(response.context["latest_question_list"], [])

    def test_past_question(self):
        """
        Questions with a pub_date in the past are displayed on the
        index page.
        """
        question = create_question(question_text="Past question.", days=-30)
        response = self.client.get(reverse("polls:index"))
        self.assertQuerySetEqual(
            response.context["latest_question_list"],
            [question],
        )

    def test_future_question(self):
        """
        Questions with a pub_date in the future aren't displayed on
        the index page.
        """
        create_question(question_text="Future question.", days=30)
        response = self.client.get(reverse("polls:index"))
        self.assertContains(response, "No polls are available.")
        self.assertQuerySetEqual(response.context["latest_question_list"], [])

    def test_future_question_and_past_question(self):
        """
        Even if both past and future questions exist, only past questions
        are displayed.
        """
        question = create_question(question_text="Past question.", days=-30)
        create_question(question_text="Future question.", days=30)
        response = self.client.get(reverse("polls:index"))
        self.assertQuerySetEqual(
            response.context["latest_question_list"],
            [question],
        )

    def test_two_past_questions(self):
        """
        The questions index page may display multiple questions.
        """
        question1 = create_question(question_text="Past question 1.", days=-30)
        question2 = create_question(question_text="Past question 2.", days=-5)
        response = self.client.get(reverse("polls:index"))
        self.assertQuerySetEqual(
            response.context["latest_question_list"],
            [question2, question1],
        )
```

我们来细看其中几个。

首先是一个创建问题的快捷函数 `create_question`，用来消除创建问题过程中的一些重复。

`test_no_questions` 不创建任何问题，而是检查提示信息“No polls are available.”，并验证 `latest_question_list` 为空。注意 [`django.test.TestCase`](https://docs.djangoproject.com/en/6.1/topics/testing/tools/#django.test.TestCase) 类提供了一些额外的断言方法。在这些例子里，我们用了 [`assertContains()`](https://docs.djangoproject.com/en/6.1/topics/testing/tools/#django.test.SimpleTestCase.assertContains) 和 [`assertQuerySetEqual()`](https://docs.djangoproject.com/en/6.1/topics/testing/tools/#django.test.TransactionTestCase.assertQuerySetEqual)。

在 `test_past_question` 中，我们创建了一个问题，并验证它出现在列表中。

在 `test_future_question` 中，我们创建了一个 `pub_date` 位于未来的问题。每个测试方法都会重置数据库，所以第一个问题已经不存在了，因此首页里也不应该有任何问题。

以此类推。实际上，我们是在用测试讲述一个关于管理员输入与站点用户体验的故事，并检查在系统的每一个状态、每一次新的状态变化下，预期的结果都会被发布出来。

### 测试 `DetailView`

我们现有的东西运转良好；不过，即使未来的问题不出现在*首页*上，只要用户知道或猜到正确的 URL，仍然可以访问到它们。所以我们需要给 `DetailView` 加上类似的约束：

**polls/views.py**

```python
class DetailView(generic.DetailView):
    ...

    def get_queryset(self):
        """
        Excludes any questions that aren't published yet.
        """
        return Question.objects.filter(pub_date__lte=timezone.now())
```

然后我们应当加一些测试，检查 `pub_date` 在过去的 `Question` 可以显示，而 `pub_date` 在未来的不能被显示：

**polls/tests.py**

```python
class QuestionDetailViewTests(TestCase):
    def test_future_question(self):
        """
        The detail view of a question with a pub_date in the future
        returns a 404 not found.
        """
        future_question = create_question(question_text="Future question.", days=5)
        url = reverse("polls:detail", args=(future_question.id,))
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)

    def test_past_question(self):
        """
        The detail view of a question with a pub_date in the past
        displays the question's text.
        """
        past_question = create_question(question_text="Past Question.", days=-5)
        url = reverse("polls:detail", args=(past_question.id,))
        response = self.client.get(url)
        self.assertContains(response, past_question.question_text)
```

### 更多测试的想法

我们应当给 `ResultsView` 加上类似的 `get_queryset` 方法，并为这个视图新建一个测试类。它会与我们刚创建的东西非常相似；事实上会有大量重复。

我们还可以用别的方式改进应用，并顺手加测试。例如，一个没有任何关联 `Choice` 的 `Question` 被发布到站点上毫无意义。所以我们的视图可以检查这一点，并排除这类 `Question` 对象。测试可以创建一个没有 `Choice` 的 `Question`，然后测试它不会被发布；同时再创建一个*至少带一个* `Choice` 的类似 `Question`，测试它*会*被发布。

也许已登录的管理员用户应当能看到未发布的 `Question` 条目，而普通访客不能。同样：为此需要在软件中添加什么，就应该配套一个测试，无论你是先写测试再让代码通过，还是先在代码中实现逻辑再写测试证明它。

到了某个阶段，你一定会看着自己的测试想：代码是不是被测试拖累得臃肿了？这就引出了：

## 测试越多越好

我们的测试好像正在失控。照这个速度，测试代码很快就会比应用代码还多，而且与其他代码的优雅简洁相比，这种重复实在不美观。

**这没什么关系**。让它们长吧。大多数情况下，你写一次测试，然后就可以把它忘掉。随着你继续开发程序，它仍会继续发挥有用的作用。

有时测试需要更新。假设我们修改视图，让只有带关联 `Choice` 实例的 `Question` 条目才被发布。那么许多现有测试会失败——*并准确地告诉我们哪些测试需要更新*，所以在这一点上，测试也算是在照看自己。

最坏的情况下，随着你继续开发，可能会发现有些测试现在是多余的。这也不是问题；在测试里，冗余是*好*事。

只要你的测试安排得当，它们就不会变得难以管理。一些好的经验法则是：

- 每个模型或视图一个单独的 `TestClass`
- 每组你想测试的条件一个单独的测试方法
- 测试方法的名字要能说明其功能

## 进一步测试

本教程只介绍了测试的一些基础。你还能做很多事，手头也有许多非常有用的工具，可以实现一些非常聪明的做法。

例如，虽然这里的测试覆盖了模型的某些内部逻辑以及视图发布信息的方式，你可以使用 [Selenium](https://www.selenium.dev/) 这样的“浏览器内”框架来测试你的 HTML 在浏览器中实际的渲染效果。这些工具不仅能检查 Django 代码的行为，还能检查例如 JavaScript 的行为。看着测试启动浏览器、开始与你的站点交互，就好像有个人在操作一样，那感觉相当奇妙！Django 包含了 [`LiveServerTestCase`](https://docs.djangoproject.com/en/6.1/topics/testing/tools/#django.test.LiveServerTestCase)，便于与 Selenium 之类的工具集成。

如果你有一个复杂的应用，可能希望每次提交时都自动运行测试，以用于[持续集成](https://en.wikipedia.org/wiki/Continuous_integration)，这样质量控制本身——至少部分地——就是自动化的。

找出应用中未测试部分的一个好办法是检查代码覆盖率。这也有助于发现脆弱甚至死掉的代码。如果你无法为某段代码写测试，通常意味着这段代码应该重构或删除。覆盖率有助于发现死代码。详情见[与 coverage.py 集成](https://docs.djangoproject.com/en/6.1/topics/testing/advanced/#topics-testing-code-coverage)。

[在 Django 中测试](https://docs.djangoproject.com/en/6.1/topics/testing/)提供了关于测试的全面信息。

## 接下来是什么？

关于测试的完整细节，请参阅[在 Django 中测试](https://docs.djangoproject.com/en/6.1/topics/testing/)。

当你对测试 Django 视图比较熟悉之后，请阅读[本教程的第 6 部分](../tutorial06/index.md)，了解静态文件管理。
