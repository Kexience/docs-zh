---
source_url: https://docs.djangoproject.com/en/6.1/intro/overview/
source_hash: sha256:b1353c0846b0f99f13d05ffa903e0f86efa417abb59e0ac46893e48f0c5dc5c1
translated_at: 2026-12-03T16:06:17+08:00
translation_version: 1
---

# Django 一瞥

Django 诞生于节奏极快的新闻编辑室环境，因此它的设计目标就是让常见的 Web 开发任务变得又快又简单。下面是一份非正式的概览，介绍如何用 Django 编写一个数据库驱动的 Web 应用。

本文的目的是给你足够的技术细节，让你理解 Django 是怎样工作的，但它既不是教程也不是参考——不过教程和参考我们都有！当你准备好开始一个项目时，可以从[教程开始](../tutorial01/index.md)，也可以[直接深入更详细的文档](https://docs.djangoproject.com/en/6.1/topics/)。

## 设计你的模型

虽然不用数据库也能使用 Django，但它自带一个[对象关系映射器](https://en.wikipedia.org/wiki/Object-relational_mapping)，让你用 Python 代码描述数据库布局。

[数据模型语法](https://docs.djangoproject.com/en/6.1/topics/db/models/)提供了许多丰富的方式来表达你的模型——到目前为止，它已经解决了多年来积累的各种数据库模式问题。下面是一个简单的例子：

**news/models.py**

```python
from django.db import models

class Reporter(models.Model):
    full_name = models.CharField(max_length=70)

    def __str__(self):
        return self.full_name

class Article(models.Model):
    pub_date = models.DateField()
    headline = models.CharField(max_length=200)
    content = models.TextField()
    reporter = models.ForeignKey(Reporter, on_delete=models.CASCADE)

    def __str__(self):
        return self.headline
```

## 安装它

接下来，运行 Django 的命令行工具来自动创建数据库表：

**Linux/macOS**

```console
$ python manage.py makemigrations
$ python manage.py migrate
```

**Windows**

```text
...\> py manage.py makemigrations
...\> py manage.py migrate
```

[`makemigrations`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-makemigrations) 命令会检查你所有可用的模型，并为尚不存在的表创建迁移。[`migrate`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-migrate) 会执行这些迁移并在数据库中创建表，另外还可以提供[丰富得多的模式控制](https://docs.djangoproject.com/en/6.1/topics/migrations/)。

## 享用免费的 API

做完上面这些，你就有了一个免费而丰富的 [Python API](https://docs.djangoproject.com/en/6.1/topics/db/queries/) 来访问数据。这个 API 是即时生成的，不需要任何代码生成：

```pycon
# Import the models we created from our "news" app
>>> from news.models import Article, Reporter

# No reporters are in the system yet.
>>> Reporter.objects.all()
<QuerySet []>

# Create a new Reporter.
>>> r = Reporter(full_name="John Smith")

# Save the object into the database. You have to call save() explicitly.
>>> r.save()

# Now it has an ID.
>>> r.id
1

# Now the new reporter is in the database.
>>> Reporter.objects.all()
<QuerySet [<Reporter: John Smith>]>

# Fields are represented as attributes on the Python object.
>>> r.full_name
'John Smith'

# Django provides a rich database lookup API.
>>> Reporter.objects.get(id=1)
<Reporter: John Smith>
>>> Reporter.objects.get(full_name__startswith="John")
<Reporter: John Smith>
>>> Reporter.objects.get(full_name__contains="mith")
<Reporter: John Smith>
>>> Reporter.objects.get(id=2)
Traceback (most recent call last):
    ...
DoesNotExist: Reporter matching query does not exist.

# Create an article.
>>> from datetime import date
>>> a = Article(
...     pub_date=date.today(), headline="Django is cool", content="Yeah.", reporter=r
... )
>>> a.save()

# Now the article is in the database.
>>> Article.objects.all()
<QuerySet [<Article: Django is cool>]>

# Article objects get API access to related Reporter objects.
>>> r = a.reporter
>>> r.full_name
'John Smith'

# And vice versa: Reporter objects get API access to Article objects.
>>> r.article_set.all()
<QuerySet [<Article: Django is cool>]>

# The API follows relationships as far as you need, performing efficient
# JOINs for you behind the scenes.
# This finds all articles by a reporter whose name starts with "John".
>>> Article.objects.filter(reporter__full_name__startswith="John")
<QuerySet [<Article: Django is cool>]>

# Change an object by altering its attributes and calling save().
>>> r.full_name = "Billy Goat"
>>> r.save()

# Delete an object with delete().
>>> r.delete()
```

## 动态管理界面：不只是脚手架，而是整座房子

模型定义好之后，Django 可以自动创建一个专业的、可直接用于生产的[管理界面](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/)——一个让已认证用户添加、修改和删除对象的网站。你唯一需要做的，就是在管理站点中注册你的模型：

**news/models.py**

```python
from django.db import models

class Article(models.Model):
    pub_date = models.DateField()
    headline = models.CharField(max_length=200)
    content = models.TextField()
    reporter = models.ForeignKey(Reporter, on_delete=models.CASCADE)
```

**news/admin.py**

```python
from django.contrib import admin

from . import models

admin.site.register(models.Article)
```

这里的设计哲学是：你的站点由员工、客户，或者干脆就是你自己来编辑——而你不想仅仅为了管理内容就去折腾后端界面。

创建 Django 应用时一个典型的工作流是：先建好模型，并尽快把管理站点跑起来，这样你的员工（或客户）就能开始录入数据；然后再去开发把数据呈现给公众的方式。

## 设计你的 URL

干净、优雅的 URL 方案是高质量 Web 应用的一个重要细节。Django 鼓励漂亮的 URL 设计，不会在 URL 里塞进 `.php` 或 `.asp` 这类多余的东西。

要为应用设计 URL，你需要创建一个名为 [URLconf](https://docs.djangoproject.com/en/6.1/topics/http/urls/) 的 Python 模块。它是应用的路由表，包含 URL 模式与 Python 回调函数之间的映射。URLconf 还起到把 URL 与 Python 代码解耦的作用。

上面 `Reporter`/`Article` 例子的 URLconf 大概长这样：

**news/urls.py**

```python
from django.urls import path

from . import views

urlpatterns = [
    path("articles/<int:year>/", views.year_archive),
    path("articles/<int:year>/<int:month>/", views.month_archive),
    path("articles/<int:year>/<int:month>/<int:pk>/", views.article_detail),
]
```

上面的代码把 URL 路径映射到 Python 回调函数（“视图”）。路径字符串使用参数标记来“捕获”URL 中的值。当用户请求某个页面时，Django 会按顺序逐条检查各路径，并在第一个匹配请求 URL 的模式处停下。（如果一条都不匹配，Django 会调用一个特殊的 404 视图。）这个过程快得惊人，因为路径在加载时就被编译成正则表达式了。

一旦某个 URL 模式匹配成功，Django 就会调用对应的视图，也就是一个 Python 函数。每个视图都会收到一个包含请求元数据的 request 对象，以及模式中捕获到的值。

例如，如果用户请求 URL “/articles/2005/05/39323/”，Django 就会调用函数 `news.views.article_detail(request,
year=2005, month=5, pk=39323)`。

## 编写你的视图

每个视图负责做两件事之一：返回一个包含所请求页面内容的 [`HttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse) 对象，或者抛出一个诸如 [`Http404`](https://docs.djangoproject.com/en/6.1/topics/http/views/#django.http.Http404) 的异常。剩下的都随你。

一般来说，视图会根据参数取出数据，加载模板，再用取到的数据渲染模板。下面是上面那个 `year_archive` 的示例视图：

**news/views.py**

```python
from django.shortcuts import render

from .models import Article

def year_archive(request, year):
    a_list = Article.objects.filter(pub_date__year=year)
    context = {"year": year, "article_list": a_list}
    return render(request, "news/year_archive.html", context)
```

这个例子用到了 Django 的[模板系统](https://docs.djangoproject.com/en/6.1/topics/templates/)。它有几个强大的特性，同时力求保持简单，让非程序员也能用。

## 设计你的模板

上面的代码加载了 `news/year_archive.html` 模板。

Django 提供了模板搜索路径，可以帮你最大限度减少模板之间的重复。在 Django 配置中，你可以用 [`DIRS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES-DIRS) 指定一个要查找模板的目录列表。如果第一个目录里没有这个模板，就检查第二个，依此类推。

假定 `news/year_archive.html` 被找到了。它可能长这样：

**news/templates/news/year_archive.html**

```text
{% extends "base.html" %}

{% block title %}Articles for {{ year }}{% endblock %}

{% block content %}
<h1>Articles for {{ year }}</h1>

{% for article in article_list %}
    <p>{{ article.headline }}</p>
    <p>By {{ article.reporter.full_name }}</p>
    <p>Published {{ article.pub_date|date:"F j, Y" }}</p>
{% endfor %}
{% endblock %}
```

变量用双花括号包起来。`{{ article.headline }}` 的意思是“输出 article 的 headline 属性的值”。不过点号不只用于属性查找，它还能做字典键查找、索引查找和函数调用。

注意 `{{ article.pub_date|date:"F j, Y" }}` 用了 Unix 风格的“管道”（“|”字符）。这叫作模板过滤器，是过滤变量值的一种方式。在这里，date 过滤器按照给定格式（与 PHP 的 date 函数格式相同）格式化一个 Python datetime 对象。

过滤器可以任意串联。你也可以编写[自定义模板过滤器](https://docs.djangoproject.com/en/6.1/howto/custom-template-tags/#howto-writing-custom-template-filters)，以及[自定义模板标签](https://docs.djangoproject.com/en/6.1/howto/custom-template-tags/)，后者在背后运行自定义的 Python 代码。

最后，Django 使用了“模板继承”的概念。`{% extends "base.html" %}` 做的就是这件事：它的意思是“先加载名为 ‘base’ 的模板，它定义了一堆块，然后用下面的块填充这些块”。简而言之，这样可以大幅削减模板中的重复内容：每个模板只需要定义它自己独有的部分。

下面是一个“base.html”模板的样子，其中还使用了[静态文件](https://docs.djangoproject.com/en/6.1/howto/static-files/)：

**templates/base.html**

```text
{% load static %}
<html lang="en">
<head>
    <title>{% block title %}{% endblock %}</title>
</head>
<body>
    <img src="{% static 'images/sitelogo.png' %}" alt="Logo">
    {% block content %}{% endblock %}
</body>
</html>
```

简单来说，它定义了站点的外观（带站点 logo），并为子模板留出了“空位”。这意味着重新设计站点只需要改一个文件——基础模板。

它还让你能够用不同的基础模板创建站点的多个版本，同时复用子模板。Django 的创建者们就用这个技巧，只新建一个基础模板，就做出了风格截然不同的移动版站点。

注意，如果你更喜欢别的模板系统，并不一定要用 Django 的。虽然 Django 的模板系统与 Django 的模型层结合得特别好，但没有任何东西强迫你用它。同理，你也不一定要用 Django 的数据库 API：你可以用另一个数据库抽象层，可以读取 XML 文件，可以从磁盘读文件，或者做任何你想做的事。Django 的每一部分——模型、视图、模板——都与下一部分解耦。

## 这只是冰山一角

以上只是对 Django 功能的一个快速概览。还有一些更有用的特性：

- 一个可与 memcached 或其他后端集成的[缓存框架](https://docs.djangoproject.com/en/6.1/topics/cache/)。
- 一个[聚合供稿框架](https://docs.djangoproject.com/en/6.1/ref/contrib/syndication/)，让你只需编写一个小小的 Python 类就能生成 RSS 和 Atom 供稿。
- 更多吸引人的自动生成管理功能——这份概览只是刚刚触及皮毛。

接下来的事情就是：去[下载 Django](https://www.djangoproject.com/download/)、阅读[教程](../tutorial01/index.md)，并加入[社区](https://www.djangoproject.com/community/)。感谢你的关注！
