---
source_url: https://docs.djangoproject.com/en/6.1/intro/tutorial02/
source_hash: sha256:cf215446f9f30e1b4b862a57d8b92243cdb5075db6d5e6318279699dece20e48
translated_at: 2026-12-03T16:06:17+08:00
translation_version: 1
---

# 编写你的第一个 Django 应用，第 2 部分

本教程从[教程 1](../tutorial01/index.md)结束的地方继续。我们将配置数据库、创建第一个模型，并简单介绍一下 Django 自动生成的管理站点。

> **在哪里寻求帮助：**
>
> 如果你在学习本教程的过程中遇到困难，请前往 FAQ 的[获取帮助](https://docs.djangoproject.com/en/6.1/faq/help/)一节。

## 数据库配置

现在打开 `mysite/settings.py`。这是一个普通的 Python 模块，用模块级变量表示 Django 的配置。

默认情况下，[`DATABASES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASES) 配置使用 SQLite。如果你是数据库新手，或者只是想试试 Django，这是最简单的选择。SQLite 已包含在 Python 中，所以你不需要再安装别的东西来支持数据库。不过，在开始第一个真正的项目时，你可能想用 PostgreSQL 这类更具扩展性的数据库，以免日后为切换数据库而头疼。

如果你想用别的数据库，请参阅[定制并让数据库运行起来的细节](https://docs.djangoproject.com/en/6.1/topics/install/#database-installation)。

在编辑 `mysite/settings.py` 时，把 [`TIME_ZONE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TIME_ZONE) 设成你所在的时区。

另外注意文件顶部的 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 配置。它保存着在这个 Django 实例中被激活的所有 Django 应用的名称。应用可以被多个项目使用，你也可以把它们打包分发给别人，用在别人的项目里。

默认情况下，[`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 包含下列应用，它们都由 Django 自带：

- [`django.contrib.admin`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#module-django.contrib.admin) —— 管理站点。你很快会用到它。
- [`django.contrib.auth`](https://docs.djangoproject.com/en/6.1/topics/auth/#module-django.contrib.auth) —— 认证系统。
- [`django.contrib.contenttypes`](https://docs.djangoproject.com/en/6.1/ref/contrib/contenttypes/#module-django.contrib.contenttypes) —— 内容类型框架。
- [`django.contrib.sessions`](https://docs.djangoproject.com/en/6.1/topics/http/sessions/#module-django.contrib.sessions) —— 会话框架。
- [`django.contrib.messages`](https://docs.djangoproject.com/en/6.1/ref/contrib/messages/#module-django.contrib.messages) —— 消息框架。
- [`django.contrib.staticfiles`](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/#module-django.contrib.staticfiles) —— 静态文件管理框架。

这些应用是为了方便常见场景而默认包含的。

不过其中有几个应用至少要用到一张数据库表，所以在使用它们之前，我们需要先在数据库中创建这些表。为此，运行下面的命令：

**Linux/macOS**

```console
$ python manage.py migrate
```

**Windows**

```text
...\> py manage.py migrate
```

[`migrate`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-migrate) 命令会查看 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 配置，并根据 `mysite/settings.py` 中的数据库配置以及应用自带的数据库迁移（我们稍后会讲到）创建所需的数据库表。你会看到它为每个应用的迁移输出的消息。如果你有兴趣，可以运行所用数据库的命令行客户端，输入 `\dt`（PostgreSQL）、`SHOW TABLES;`（MariaDB、MySQL）、`.tables`（SQLite）或者 `SELECT TABLE_NAME FROM USER_TABLES;`（Oracle），查看 Django 创建了哪些表。

> **写给极简主义者**
>
> 正如上面所说，默认应用是为了常见场景而包含的，但并不是每个人都需要它们。如果你一个都不需要，或者不需要其中某几个，可以在运行 [`migrate`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-migrate) 之前，放心地把 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 中对应的行注释掉或删掉。[`migrate`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-migrate) 命令只会为 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 中的应用运行迁移。

## 创建模型

现在我们来定义你的模型——本质上就是你的数据库布局，外加一些元数据。

> **设计哲学**
>
> 模型是有关你的数据的唯一、确定的来源。它包含你所存储数据的基本字段和行为。Django 遵循 [DRY 原则](https://docs.djangoproject.com/en/6.1/misc/design-philosophies/#dry)。目标是在一个地方定义你的数据模型，并自动从中派生其他东西。
>
> 这包括迁移，它们是从你的模型文件派生出来的。它们构成一段历史，Django 用它来更新数据库模式，使其与当前模型保持一致。

在我们的投票应用里，我们会创建两个模型：`Question` 和 `Choice`。一个 `Question` 包含一个问题和一个发布日期。一个 `Choice` 有两个字段：选项的文字和票数。每个 `Choice` 都关联一个 `Question`。

这些概念用 Python 类来表示。把 `polls/models.py` 编辑成下面这样：

**polls/models.py**

```python
from django.db import models

class Question(models.Model):
    question_text = models.CharField(max_length=200)
    pub_date = models.DateTimeField("date published")

class Choice(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    choice_text = models.CharField(max_length=200)
    votes = models.IntegerField(default=0)
```

这里，每个模型都由一个继承 [`django.db.models.Model`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model) 的类来表示。每个模型都有若干类变量，每个类变量代表模型中的一个数据库字段。

每个字段都是 [`Field`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field) 类的一个实例——例如，字符字段用 [`CharField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.CharField)，日期时间字段用 [`DateTimeField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.DateTimeField)。这会告诉 Django 每个字段保存的是什么类型的数据。

每个 [`Field`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field) 实例的名字（例如 `question_text` 或 `pub_date`）就是字段名，采用机器友好的格式。你会在 Python 代码中使用这个值，而数据库会把它用作列名。

你可以给 [`Field`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field) 传一个可选的首个位置参数，用来指定人类可读的名称。它会在 Django 的一些内省场景中使用，同时也起到文档的作用。如果不提供这个参数，Django 就使用机器可读的名称。在这个例子中，我们只为 `Question.pub_date` 定义了人类可读的名称。对于这个模型中的其他字段，机器可读的名称作为人类可读名称已经足够了。

有些 [`Field`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field) 类有必填参数。例如 [`CharField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.CharField) 要求你给出 [`max_length`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.CharField.max_length)。它不仅用在数据库模式中，也用在数据校验中，这一点我们很快会看到。

[`Field`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field) 还可以接受各种可选参数；在本例中，我们把 `votes` 的 [`default`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.default) 值设为 0。

最后，注意我们用 [`ForeignKey`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ForeignKey) 定义了一个关系。它告诉 Django，每个 `Choice` 都与一个 `Question` 关联。Django 支持所有常见的数据库关系：多对一、多对多和一对一。

## 激活模型

这一小段模型代码给了 Django 大量信息。有了它，Django 能够：

- 为这个应用创建数据库模式（`CREATE TABLE` 语句）。
- 创建用于访问 `Question` 和 `Choice` 对象的 Python 数据库访问 API。

但首先，我们需要告诉项目 `polls` 应用已经安装了。

> **设计哲学**
>
> Django 应用是“可插拔的”：你可以在多个项目中使用一个应用，也可以分发应用，因为它们不必绑定到某个特定的 Django 安装。

要把这个应用加入项目，我们需要在 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 配置中加上对它的配置类的引用。`PollsConfig` 类位于 `polls/apps.py` 文件中，所以它的点分路径是 `'polls.apps.PollsConfig'`。编辑 `mysite/settings.py`，把这个点分路径加到 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 配置中。它看起来会是这样：

**mysite/settings.py**

```python
INSTALLED_APPS = [
    "polls.apps.PollsConfig",
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
]
```

现在 Django 就知道要包含 `polls` 应用了。再运行一个命令：

**Linux/macOS**

```console
$ python manage.py makemigrations polls
```

**Windows**

```text
...\> py manage.py makemigrations polls
```

你应该会看到类似下面的输出：

```text
Migrations for 'polls':
  polls/migrations/0001_initial.py
    + Create model Question
    + Create model Choice
```

通过运行 `makemigrations`，你是在告诉 Django：你对模型做了一些改动（在本例中是新增了模型），并且希望把这些改动保存为一个*迁移*。

迁移是 Django 保存模型改动（进而是数据库模式改动）的方式——它们是磁盘上的文件。如果你愿意，可以读一读新模型的迁移文件，即 `polls/migrations/0001_initial.py`。别担心，你不必每次 Django 生成迁移时都去读它，但它们是设计成可以人工编辑的，以防你想手动调整 Django 修改的方式。

如果你有兴趣，也可以运行 [`python manage.py check`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-check)；它会检查项目中是否存在问题，而不会创建迁移或改动数据库。

现在，再次运行 [`migrate`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-migrate)，在数据库中创建这些模型对应的表：

**Linux/macOS**

```console
$ python manage.py migrate
Operations to perform:
  Apply all migrations: admin, auth, contenttypes, polls, sessions
Running migrations:
  Applying polls.0001_initial... OK
```

**Windows**

```text
...\> py manage.py migrate
Operations to perform:
  Apply all migrations: admin, auth, contenttypes, polls, sessions
Running migrations:
  Applying polls.0001_initial... OK
```

[`migrate`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-migrate) 命令会取出所有尚未应用的迁移（Django 通过在数据库中一个名为 `django_migrations` 的特殊表来跟踪哪些迁移已应用），并把它们应用到你的数据库上——本质上就是把你对模型所做的改动与数据库中的模式同步。

迁移非常强大，它让你在开发项目的过程中随时间修改模型，而无需删除数据库或表再重建——它擅长在不停机、不丢数据的情况下升级你的数据库。我们会在教程后面的部分更深入地讲解它们，但现在先记住修改模型的三步流程：

- 修改你的模型（在 `models.py` 中）。
- 运行 [`python manage.py makemigrations`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-makemigrations)，为这些改动创建迁移。
- 运行 [`python manage.py migrate`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-migrate)，把这些改动应用到数据库。

之所以要把创建迁移和应用迁移分成两个命令，是因为你要把迁移提交到版本控制系统并与应用一起发布；它们不仅让你的开发更轻松，其他开发者和生产环境也能用得上。

完整细节见[迁移](https://docs.djangoproject.com/en/6.1/topics/migrations/)，其中包括如何用 [`sqlmigrate`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-sqlmigrate) 查看迁移将要执行的 SQL（见[执行 sqlmigrate](https://docs.djangoproject.com/en/6.1/topics/migrations/#executing-sqlmigrate)）。

关于 `manage.py` 工具能做什么的完整信息，请阅读 [django-admin 文档](https://docs.djangoproject.com/en/6.1/ref/django-admin/)。

## 玩转 API

现在，我们进入交互式 Python shell，玩玩 Django 免费送给你的 API。要启动 Python shell，请使用这个命令：

**Linux/macOS**

```console
$ python manage.py shell
```

**Windows**

```text
...\> py manage.py shell
```

我们用它而不是直接输入“python”，是因为 `manage.py` 会设置 [`DJANGO_SETTINGS_MODULE`](https://docs.djangoproject.com/en/6.1/topics/settings/#envvar-DJANGO_SETTINGS_MODULE) 环境变量，这个变量给 Django 提供了指向你的 `mysite/settings.py` 文件的 Python 导入路径。默认情况下，[`shell`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-shell) 命令会自动导入 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 中的模型。

进入 shell 之后，来探索一下[数据库 API](https://docs.djangoproject.com/en/6.1/topics/db/queries/)：

```pycon
# No questions are in the system yet.
>>> Question.objects.all()
<QuerySet []>

# Create a new Question.
# Support for time zones is enabled in the default settings file, so
# Django expects a datetime with tzinfo for pub_date. Use timezone.now()
# instead of datetime.datetime.now() and it will do the right thing.
>>> from django.utils import timezone
>>> q = Question(question_text="What's new?", pub_date=timezone.now())

# Save the object into the database. You have to call save() explicitly.
>>> q.save()

# Now it has an ID.
>>> q.id
1

# Access model field values via Python attributes.
>>> q.question_text
"What's new?"
>>> q.pub_date
datetime.datetime(2012, 2, 26, 13, 0, 0, 775217, tzinfo=datetime.UTC)

# Change values by changing the attributes, then calling save().
>>> q.question_text = "What's up?"
>>> q.save()

# objects.all() displays all the questions in the database.
>>> Question.objects.all()
<QuerySet [<Question: Question object (1)>]>
```

等等。`<Question: Question object (1)>` 并不是对这个对象有帮助的表示形式。我们来改一下：编辑 `Question` 模型（在 `polls/models.py` 文件中），给 `Question` 和 `Choice` 都加上一个 [`__str__()`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model.__str__) 方法：

**polls/models.py**

```python
from django.db import models

class Question(models.Model):
    # ...
    def __str__(self):
        return self.question_text

class Choice(models.Model):
    # ...
    def __str__(self):
        return self.choice_text
```

给你的模型加上 [`__str__()`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model.__str__) 方法很重要，这不仅是为了你在交互式提示符下操作时方便，也是因为 Django 自动生成的管理后台各处都会用到对象的表示形式。

我们再给这个模型加一个自定义方法：

**polls/models.py**

```python
import datetime

from django.db import models
from django.utils import timezone

class Question(models.Model):
    # ...
    def was_published_recently(self):
        return self.pub_date >= timezone.now() - datetime.timedelta(days=1)
```

注意新增的 `import datetime` 和 `from django.utils import
timezone`，它们分别引用了 Python 标准的 [`datetime`](https://docs.python.org/3/library/datetime.html#module-datetime) 模块和 Django 中与时区相关的工具 [`django.utils.timezone`](https://docs.djangoproject.com/en/6.1/ref/utils/#module-django.utils.timezone)。如果你不熟悉 Python 中的时区处理，可以在[时区支持文档](https://docs.djangoproject.com/en/6.1/topics/i18n/timezones/)中了解更多。

保存这些改动，然后重新启动一个 Python 交互式 shell。（如果提示符是三个尖括号（>>>），说明你还在 shell 里，需要先用 `exit()` 退出。）再次运行 `python manage.py shell` 以重新加载模型。

```pycon
# Make sure our __str__() addition worked.
>>> Question.objects.all()
<QuerySet [<Question: What's up?>]>

# Django provides a rich database lookup API that's entirely driven by
# keyword arguments.
>>> Question.objects.filter(id=1)
<QuerySet [<Question: What's up?>]>
>>> Question.objects.filter(question_text__startswith="What")
<QuerySet [<Question: What's up?>]>

# Get the question that was published this year.
>>> from django.utils import timezone
>>> current_year = timezone.now().year
>>> Question.objects.get(pub_date__year=current_year)
<Question: What's up?>

# Request an ID that doesn't exist, this will raise an exception.
>>> Question.objects.get(id=2)
Traceback (most recent call last):
    ...
DoesNotExist: Question matching query does not exist.

# Lookup by a primary key is the most common case, so Django provides a
# shortcut for primary-key exact lookups.
# The following is identical to Question.objects.get(id=1).
>>> Question.objects.get(pk=1)
<Question: What's up?>

# Make sure our custom method worked.
>>> q = Question.objects.get(pk=1)
>>> q.was_published_recently()
True

# Give the Question a couple of Choices. The create call constructs a new
# Choice object, does the INSERT statement, adds the choice to the set
# of available choices and returns the new Choice object. Django creates
# a set (defined as "choice_set") to hold the "other side" of a ForeignKey
# relation (e.g. a question's choice) which can be accessed via the API.
>>> q = Question.objects.get(pk=1)

# Display any choices from the related object set -- none so far.
>>> q.choice_set.all()
<QuerySet []>

# Create three choices.
>>> q.choice_set.create(choice_text="Not much", votes=0)
<Choice: Not much>
>>> q.choice_set.create(choice_text="The sky", votes=0)
<Choice: The sky>
>>> c = q.choice_set.create(choice_text="Just hacking again", votes=0)

# Choice objects have API access to their related Question objects.
>>> c.question
<Question: What's up?>

# And vice versa: Question objects get access to Choice objects.
>>> q.choice_set.all()
<QuerySet [<Choice: Not much>, <Choice: The sky>, <Choice: Just hacking again>]>
>>> q.choice_set.count()
3

# The API automatically follows relationships as far as you need.
# Use double underscores to separate relationships.
# This works as many levels deep as you want; there's no limit.
# Find all Choices for any question whose pub_date is in this year
# (reusing the 'current_year' variable we created above).
>>> Choice.objects.filter(question__pub_date__year=current_year)
<QuerySet [<Choice: Not much>, <Choice: The sky>, <Choice: Just hacking again>]>

# Let's delete one of the choices. Use delete() for that.
>>> c = q.choice_set.filter(choice_text__startswith="Just hacking")
>>> c.delete()
```

关于模型关系的更多信息，请参阅[访问关联对象](https://docs.djangoproject.com/en/6.1/ref/models/relations/)。关于如何用双下划线通过 API 进行字段查找的更多内容，请参阅[字段查找](https://docs.djangoproject.com/en/6.1/topics/db/queries/#field-lookups-intro)。数据库 API 的完整细节见[数据库 API 参考](https://docs.djangoproject.com/en/6.1/topics/db/queries/)。

## 初识 Django 管理后台

> **设计哲学**
>
> 为你的员工或客户生成管理站点，让他们添加、修改和删除内容，是一项枯燥且不需要太多创造力的工作。正因如此，Django 完全自动化了模型的 admin 界面的创建。
>
> Django 诞生于新闻编辑室环境，那里“内容发布者”与“公众”站点之间有非常清晰的分工。站点管理者用系统添加新闻故事、活动、体育比分等内容，而这些内容显示在公众站点上。Django 解决了为站点管理员创建一个统一的内容编辑界面这一问题。
>
> 管理后台并不是给站点访客用的，它是给站点管理者用的。

### 创建管理员用户

首先，我们需要创建一个能登录管理站点的用户。运行下面的命令：

**Linux/macOS**

```console
$ python manage.py createsuperuser
```

**Windows**

```text
...\> py manage.py createsuperuser
```

输入你想要的用户名，然后按回车。

```text
Username: admin
```

接着会提示你输入想要的电子邮件地址：

```text
Email address: admin@example.com
```

最后一步是输入你的 password。系统会让你输入两次 password，第二次是为了确认第一次的输入。

```text
Password: **********
Password (again): *********
Superuser created successfully.
```

### 启动开发服务器

Django 管理站点默认就是激活的。我们启动开发服务器并看看它。

如果服务器还没运行，这样启动它：

**Linux/macOS**

```console
$ python manage.py runserver
```

**Windows**

```text
...\> py manage.py runserver
```

现在打开浏览器，访问你本地域名下的“/admin/”——例如 [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)。你应该会看到管理后台的登录界面：

![Django 管理后台登录界面](https://docs.djangoproject.com/en/6.1/_images/admin01.png)

由于[翻译](https://docs.djangoproject.com/en/6.1/topics/i18n/translation/)默认是开启的，如果你设置了 [`LANGUAGE_CODE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LANGUAGE_CODE)，登录界面就会以指定的语言显示（前提是 Django 有相应的翻译）。

### 进入管理站点

现在，试着用上一步创建的超级用户账号登录。你应该会看到 Django 管理后台首页：

![Django 管理后台首页](https://docs.djangoproject.com/en/6.1/_images/admin02.png)

你应该会看到几类可编辑的内容：组和用户。它们由 [`django.contrib.auth`](https://docs.djangoproject.com/en/6.1/topics/auth/#module-django.contrib.auth) 提供，也就是 Django 自带的认证框架。

### 让投票应用在管理后台中可编辑

可我们的投票应用在哪？它并没有显示在管理后台首页上。

只需要再做一件事：告诉管理后台 `Question` 对象有 admin 界面。为此，打开 `polls/admin.py` 文件，把它编辑成下面这样：

**polls/admin.py**

```python
from django.contrib import admin

from .models import Question

admin.site.register(Question)
```

### 探索免费的 admin 功能

现在我们已经注册了 `Question`，Django 知道它应当显示在管理后台首页上：

![Django 管理后台首页，现在显示了投票应用](https://docs.djangoproject.com/en/6.1/_images/admin03t.png)

点击“Questions”。现在你来到了问题的“修改列表”页面。这个页面会显示数据库中所有的问题，并让你选一个来修改。这里有我们之前创建的“What’s up?”问题：

![投票应用修改列表页面](https://docs.djangoproject.com/en/6.1/_images/admin04t.png)

点击“What’s up?”这个问题来编辑它：

![问题对象的编辑表单](https://docs.djangoproject.com/en/6.1/_images/admin05t.png)

这里有几点值得注意：

- 这个表单是根据 `Question` 模型自动生成的。
- 不同的模型字段类型（[`DateTimeField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.DateTimeField)、[`CharField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.CharField)）对应于合适的 HTML 输入控件。每种字段都知道如何在 Django 管理后台中显示自己。
- 每个 [`DateTimeField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.DateTimeField) 都免费附带了 JavaScript 快捷方式。日期字段有“Today”快捷方式和日历弹窗，时间字段有“Now”快捷方式以及一个列出常用时间值的便捷弹窗。

页面底部给了你几个选项：

- Save —— 保存改动并返回到这类对象的修改列表页面。
- Save and continue editing —— 保存改动并重新加载这个对象的 admin 页面。
- Save and add another —— 保存改动并加载一个这类对象的新空白表单。
- Delete —— 显示一个删除确认页面。

如果“Date published”的值与你在[教程 1](../tutorial01/index.md)中创建问题的时间不一致，那多半是因为你忘了给 [`TIME_ZONE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TIME_ZONE) 配置项设置正确的值。改过来并重新加载页面，确认显示的是正确的值。

点击“Today”和“Now”快捷方式来修改“Date published”，然后点击“Save and continue editing”，接着点击右上角的“History”。你会看到一个页面，列出所有通过 Django 管理后台对这个对象所做的改动，以及改动的时间戳和操作者的用户名：

![问题对象的历史页面](https://docs.djangoproject.com/en/6.1/_images/admin06t.png)

当你熟悉了模型 API、也对管理站点有所了解之后，请阅读[本教程的第 3 部分](../tutorial03/index.md)，学习如何给投票应用添加更多视图。
