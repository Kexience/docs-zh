---
source_url: https://docs.djangoproject.com/en/6.1/topics/testing/advanced/
source_hash: sha256:d73e1e3d0da0400f2bac687bb605e6b08dc55fa4f2b0015789e5ef48e9f3a14e
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 高级测试主题

## 请求工厂

**class RequestFactory[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/client.py#L370)**

[`RequestFactory`](#django.test.RequestFactory) 与测试客户端共享相同的 API。然而，它不像浏览器那样行事，而是提供一种生成请求实例的方式，该实例可用作任何视图的第一个参数。这意味着你可以像测试其他任何函数一样测试视图函数 —— 把它当作黑盒，输入完全已知，测试特定的输出。

[`RequestFactory`](#django.test.RequestFactory) 的 API 是测试客户端 API 的一个略微受限的子集：

- 它只能访问 HTTP 方法 [`get()`](../tools/index.md#django.test.Client.get)、[`post()`](../tools/index.md#django.test.Client.post)、[`put()`](../tools/index.md#django.test.Client.put)、[`delete()`](../tools/index.md#django.test.Client.delete)、[`head()`](../tools/index.md#django.test.Client.head)、[`options()`](../tools/index.md#django.test.Client.options) 和 [`trace()`](../tools/index.md#django.test.Client.trace)。
- 这些方法接受所有相同的参数，*除了* `follow`。由于这只是一个生成请求的工厂，处理响应就由你负责。
- 它不支持中间件。如果视图要正常工作需要会话和认证属性，必须由测试本身提供。

### 示例

下面是一个使用请求工厂的单元测试：

```python
from django.contrib.auth.models import AnonymousUser, User
from django.test import RequestFactory, TestCase

from .views import MyView, my_view

class SimpleTest(TestCase):
    def setUp(self):
        # Every test needs access to the request factory.
        self.factory = RequestFactory()
        self.user = User.objects.create_user(
            username="jacob", email="jacob@…", password="top_secret"
        )

    def test_details(self):
        # Create an instance of a GET request.
        request = self.factory.get("/customer/details")

        # Recall that middleware are not supported. You can simulate a
        # logged-in user by setting request.user manually.
        request.user = self.user

        # Or you can simulate an anonymous user by setting request.user to
        # an AnonymousUser instance.
        request.user = AnonymousUser()

        # Test my_view() as if it were deployed at /customer/details
        response = my_view(request)
        # Use this syntax for class-based views.
        response = MyView.as_view()(request)
        self.assertEqual(response.status_code, 200)
```

### AsyncRequestFactory

**class AsyncRequestFactory[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/client.py#L674)**

`RequestFactory` 创建类 WSGI 请求。如果你想创建类 ASGI 请求，包括拥有正确的 ASGI `scope`，可以改用 `django.test.AsyncRequestFactory`。

这个类与 `RequestFactory` 的 API 直接兼容，唯一的区别是它返回 `ASGIRequest` 实例而不是 `WSGIRequest` 实例。它的所有方法仍然是同步可调用对象。

`defaults` 中的任意关键字参数会被直接加入 ASGI scope。

## 测试基于类的视图

要在请求/响应循环之外测试基于类的视图，你必须确保它们被正确配置，即在实例化后调用 [`setup()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/base/#django.views.generic.base.View.setup)。

例如，假设有如下基于类的视图：

**views.py**

```python
from django.views.generic import TemplateView

class HomeView(TemplateView):
    template_name = "myapp/home.html"

    def get_context_data(self, **kwargs):
        kwargs["environment"] = "Production"
        return super().get_context_data(**kwargs)
```

你可以直接测试 `get_context_data()` 方法：先实例化视图，然后给 `setup()` 传入一个 `request`，之后再继续编写测试代码：

**tests.py**

```python
from django.test import RequestFactory, TestCase
from .views import HomeView

class HomePageTest(TestCase):
    def test_environment_set_in_context(self):
        request = RequestFactory().get("/")
        view = HomeView()
        view.setup(request)

        context = view.get_context_data()
        self.assertIn("environment", context)
```

## 测试与多个主机名

运行测试时会校验 [`ALLOWED_HOSTS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-ALLOWED_HOSTS) 配置。这使得测试客户端能够区分内部和外部 URL。

如果项目支持多租户，或以其他方式根据请求的主机改变业务逻辑，并在测试中使用自定义主机名，那么必须把这些主机加入 [`ALLOWED_HOSTS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-ALLOWED_HOSTS)。

第一种做法是把这些主机添加到配置文件中。例如，docs.djangoproject.com 的测试套件包含以下内容：

```python
from django.test import TestCase

class SearchFormTestCase(TestCase):
    def test_empty_get(self):
        response = self.client.get(
            "/en/dev/search/",
            headers={"host": "docs.djangoproject.dev:8000"},
        )
        self.assertEqual(response.status_code, 200)
```

而配置文件包含项目支持的域名列表：

```python
ALLOWED_HOSTS = ["www.djangoproject.dev", "docs.djangoproject.dev", ...]
```

另一种做法是使用 [`override_settings()`](../tools/index.md#django.test.override_settings) 或 [`modify_settings`](../tools/index.md#django.test.SimpleTestCase.modify_settings) 把所需主机加入 [`ALLOWED_HOSTS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-ALLOWED_HOSTS)。对于无法自带配置文件的独立应用，或者域名列表并非静态的项目（例如多租户的子域名），这种做法可能更可取。例如，你可以为域 `http://otherserver/` 编写如下测试：

```python
from django.test import TestCase, override_settings

class MultiDomainTestCase(TestCase):
    @override_settings(ALLOWED_HOSTS=["otherserver"])
    def test_other_domain(self):
        response = self.client.get("http://otherserver/foo/bar/")
```

在运行测试时禁用 [`ALLOWED_HOSTS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-ALLOWED_HOSTS) 检查（`ALLOWED_HOSTS = ['*']`）会使得当你跟随重定向到外部 URL 时，测试客户端无法给出有用的错误信息。

## 测试与多个数据库

### 测试主/副本配置

如果你正在测试带有主/副本（某些数据库称为主/从）复制的多数据库配置，那么创建测试数据库的这种策略会带来问题。创建测试数据库时不会进行任何复制，因此，在主库上创建的数据在副本上看不到。

为了弥补这一点，Django 允许你把某个数据库定义为*测试镜像*。考虑下面这个（简化的）示例数据库配置：

```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.mysql",
        "NAME": "myproject",
        "HOST": "dbprimary",
        # ... plus some other settings
    },
    "replica": {
        "ENGINE": "django.db.backends.mysql",
        "NAME": "myproject",
        "HOST": "dbreplica",
        "TEST": {
            "MIRROR": "default",
        },
        # ... plus some other settings
    },
}
```

在这个配置中，我们有两个数据库服务器：由数据库别名 `default` 描述的 `dbprimary`，以及由别名 `replica` 描述的 `dbreplica`。如你所料，数据库管理员已把 `dbreplica` 配置为 `dbprimary` 的只读副本，因此在正常活动中，任何对 `default` 的写入都会出现在 `replica` 上。

如果 Django 创建两个独立的测试数据库，这就会破坏任何期望复制发生的测试。然而，`replica` 数据库已被配置为测试镜像（使用 [`MIRROR`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEST_MIRROR) 测试配置），表明在测试环境下 `replica` 应被视为 `default` 的镜像。

配置测试环境时，*不会*创建 `replica` 的测试版本。取而代之，到 `replica` 的连接会被重定向到指向 `default`。因此，对 `default` 的写入会出现在 `replica` 上 —— 但这并不表示两者之间发生了数据复制，因为它们实际上是同一个数据库。由于这依赖于事务，测试必须使用 [`TransactionTestCase`](../tools/index.md#django.test.TransactionTestCase) 而不是 [`TestCase`](../tools/index.md#django.test.TestCase)。

### 控制测试数据库的创建顺序

默认情况下，Django 假定所有数据库都依赖于 `default` 数据库，因此总是先创建 `default` 数据库。然而，对于测试配置中的其他数据库，其创建顺序没有任何保证。

如果你的数据库配置要求特定的创建顺序，可以使用 [`DEPENDENCIES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEST_DEPENDENCIES) 测试配置来指定存在的依赖关系。考虑下面这个（简化的）示例数据库配置：

```python
DATABASES = {
    "default": {
        # ... db settings
        "TEST": {
            "DEPENDENCIES": ["diamonds"],
        },
    },
    "diamonds": {
        # ... db settings
        "TEST": {
            "DEPENDENCIES": [],
        },
    },
    "clubs": {
        # ... db settings
        "TEST": {
            "DEPENDENCIES": ["diamonds"],
        },
    },
    "spades": {
        # ... db settings
        "TEST": {
            "DEPENDENCIES": ["diamonds", "hearts"],
        },
    },
    "hearts": {
        # ... db settings
        "TEST": {
            "DEPENDENCIES": ["diamonds", "clubs"],
        },
    },
}
```

在这个配置下，`diamonds` 数据库会最先被创建，因为它是唯一没有依赖的数据库别名。接下来会创建 `default` 和 `clubs` 别名（不过这一对的创建顺序没有保证），然后是 `hearts`，最后是 `spades`。

如果 [`DEPENDENCIES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEST_DEPENDENCIES) 定义中存在任何循环依赖，会引发 [`ImproperlyConfigured`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.core.exceptions.ImproperlyConfigured) 异常。

## `TransactionTestCase` 的高级特性

**TransactionTestCase.available_apps**

> **警告**
>
> 这个属性是私有 API。将来它可能会在没有弃用期的情况下被修改或移除，例如为了适应应用加载方式的变化。
>
> 它被用来优化 Django 自有的测试套件，该套件包含数百个模型，但不同应用中的模型之间没有关系。

默认情况下，`available_apps` 被设为 `None`。在每个测试之后，Django 会调用 [`flush`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-flush) 来重置数据库状态。这会清空所有表，并发出 [`post_migrate`](https://docs.djangoproject.com/en/6.1/ref/signals/#django.db.models.signals.post_migrate) 信号，该信号会为每个模型重新创建一个内容类型和四个权限。这个操作的开销与模型数量成正比地增长。

把 `available_apps` 设为一个应用列表，会指示 Django 表现得好像只有这些应用中的模型可用。`TransactionTestCase` 的行为变化如下：

- 在每个测试之前触发 [`post_migrate`](https://docs.djangoproject.com/en/6.1/ref/signals/#django.db.models.signals.post_migrate)，为可用应用中的每个模型创建内容类型和权限，以防它们缺失。
- 在每个测试之后，Django 只清空可用应用中模型对应的表。然而在数据库层面，截断可能会级联到不可用应用中的相关模型。此外 [`post_migrate`](https://docs.djangoproject.com/en/6.1/ref/signals/#django.db.models.signals.post_migrate) 不会被触发；它将在下一个 `TransactionTestCase` 中、选定正确的应用集合之后被触发。

由于数据库没有被完全清空，如果某个测试创建了未包含在 `available_apps` 中的模型实例，它们会残留下来，并可能导致不相关的测试失败。使用会话的测试要小心；默认的会话引擎把会话存储在数据库中。

由于清空数据库之后不会发出 [`post_migrate`](https://docs.djangoproject.com/en/6.1/ref/signals/#django.db.models.signals.post_migrate)，`TransactionTestCase` 之后的状态与 `TestCase` 之后的状态并不相同：缺少由 [`post_migrate`](https://docs.djangoproject.com/en/6.1/ref/signals/#django.db.models.signals.post_migrate) 的监听器创建的那些行。考虑到 [测试的执行顺序](../overview/index.md#order-of-tests)，只要给定测试套件中的所有 `TransactionTestCase` 都声明了 `available_apps`，或者都没有声明，这就不是问题。

在 Django 自有的测试套件中，`available_apps` 是必需的。

**TransactionTestCase.reset_sequences**

在 `TransactionTestCase` 上设置 `reset_sequences = True` 可以确保序列在测试运行之前总是被重置：

```python
class TestsThatDependsOnPrimaryKeySequences(TransactionTestCase):
    reset_sequences = True

    def test_animal_pk(self):
        lion = Animal.objects.create(name="lion", sound="roar")
        # lion.pk is guaranteed to always be 1
        self.assertEqual(lion.pk, 1)
```

除非你在明确测试主键序列号，否则建议不要在测试中硬编码主键值。

使用 `reset_sequences = True` 会拖慢测试，因为重置主键是相对昂贵的数据库操作。

## 强制测试类串行运行

如果你有无法并行运行的测试类（例如因为它们共享某个公共资源），可以使用 `django.test.testcases.SerializeMixin` 让它们串行运行。这个 mixin 使用文件系统上的 `lockfile`。

例如，你可以用 `__file__` 来确保同一文件中所有继承 `SerializeMixin` 的测试类都会串行运行：

```python
import os

from django.test import TestCase
from django.test.testcases import SerializeMixin

class ImageTestCaseMixin(SerializeMixin):
    lockfile = __file__

    def setUp(self):
        self.filename = os.path.join(temp_storage_dir, "my_file.png")
        self.file = create_file(self.filename)

class RemoveImageTests(ImageTestCaseMixin, TestCase):
    def test_remove_image(self):
        os.remove(self.filename)
        self.assertFalse(os.path.exists(self.filename))

class ResizeImageTests(ImageTestCaseMixin, TestCase):
    def test_resize_image(self):
        resize_image(self.file, (48, 48))
        self.assertEqual(get_image_size(self.file), (48, 48))
```

## 使用 Django 测试运行器测试可复用应用

如果你正在编写 [可复用应用](../../../intro/reusable-apps/index.md)，你可能想用 Django 测试运行器来运行自己的测试套件，从而受益于 Django 的测试基础设施。

一种常见做法是在应用代码旁边建立一个 *tests* 目录，其结构如下：

```text
runtests.py
polls/
    __init__.py
    models.py
    ...
tests/
    __init__.py
    models.py
    test_settings.py
    tests.py
```

让我们看看其中几个文件的内部：

**runtests.py**

```python
#!/usr/bin/env python
import os
import sys

import django
from django.conf import settings
from django.test.utils import get_runner

if __name__ == "__main__":
    os.environ["DJANGO_SETTINGS_MODULE"] = "tests.test_settings"
    django.setup()
    TestRunner = get_runner(settings)
    test_runner = TestRunner()
    failures = test_runner.run_tests(["tests"])
    sys.exit(bool(failures))
```

这是你调用以运行测试套件的脚本。它设置 Django 环境、创建测试数据库并运行测试。

为清晰起见，这个示例只包含使用 Django 测试运行器所需的最低限度内容。你可能想添加命令行选项来控制详细程度、传入要运行的特定测试标签等。

**tests/test_settings.py**

```python
SECRET_KEY = "fake-key"
INSTALLED_APPS = [
    "tests",
]
```

这个文件包含运行应用测试所需的 [Django 配置](../../settings/index.md)。

同样，这是一个最小示例；你的测试可能需要额外的配置才能运行。

由于运行测试时 *tests* 包被包含在 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 中，你可以在它的 `models.py` 文件中定义仅用于测试的模型。

## 使用不同的测试框架

显然，[`unittest`](https://docs.python.org/3/library/unittest.html#module-unittest) 并不是唯一的 Python 测试框架。虽然 Django 不为替代框架提供明确的支持，但它确实提供了一种方式，可以把为替代框架编写的测试当作普通的 Django 测试来调用。

当你运行 `./manage.py test` 时，Django 会查看 [`TEST_RUNNER`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEST_RUNNER) 配置来决定做什么。默认情况下，[`TEST_RUNNER`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEST_RUNNER) 指向 `'django.test.runner.DiscoverRunner'`。这个类定义了 Django 默认的测试行为。该行为包括：

1. 执行全局的测试前准备工作。
2. 在当前目录之下名称匹配 `test*.py` 模式的任何文件中查找测试。
3. 创建测试数据库。
4. 运行 `migrate`，把模型和初始数据安装到测试数据库中。
5. 运行 [系统检查](../../checks/index.md)。
6. 运行找到的测试。
7. 销毁测试数据库。
8. 执行全局的测试后清理工作。

如果你定义自己的测试运行器类，并把 [`TEST_RUNNER`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEST_RUNNER) 指向该类，那么每次运行 `./manage.py test` 时 Django 都会执行你的测试运行器。通过这种方式，你可以使用任何能从 Python 代码执行的测试框架，也可以修改 Django 的测试执行过程以满足你可能有的一切测试需求。

### 定义测试运行器

测试运行器是一个定义了 `run_tests()` 方法的类。Django 自带一个 `DiscoverRunner` 类，它定义了 Django 默认的测试行为。这个类定义了 `run_tests()` 入口点，以及若干被 `run_tests()` 用来准备、执行和清理测试套件的其他方法。

**class DiscoverRunner(*pattern='test*.py'*, *top_level=None*, *verbosity=1*, *interactive=True*, *failfast=False*, *keepdb=False*, *reverse=False*, *debug_mode=False*, *debug_sql=False*, *parallel=0*, *tags=None*, *exclude_tags=None*, *test_name_patterns=None*, *pdb=False*, *buffer=False*, *enable_faulthandler=True*, *timing=True*, *shuffle=False*, *logger=None*, *durations=None*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/runner.py#L699)**

`DiscoverRunner` 会在任何匹配 `pattern` 的文件中查找测试。

`top_level` 可用于指定包含顶层 Python 模块的目录。通常 Django 可以自动判断出这一点，因此不必指定这个选项。如果指定，它一般应该是包含 `manage.py` 文件的目录。

`verbosity` 决定打印到控制台的通知和调试信息的数量；`0` 表示无输出，`1` 表示常规输出，`2` 表示详细输出。

如果 `interactive` 为 `True`，测试套件在执行时有权向用户询问指示。这种行为的一个例子是询问是否允许删除已有的测试数据库。如果 `interactive` 为 `False`，测试套件必须能够在没有任何人工干预的情况下运行。

如果 `failfast` 为 `True`，测试套件会在检测到第一个测试失败后停止运行。

如果 `keepdb` 为 `True`，测试套件将使用已有的数据库，必要时创建一个。如果为 `False`，将创建一个新数据库，如果存在已有的数据库则提示用户删除它。

如果 `reverse` 为 `True`，测试用例将以相反的顺序执行。这对调试那些没有正确隔离、带有副作用的测试可能有用。使用此选项时，[按测试类分组](../overview/index.md#order-of-tests) 的做法会被保留。这个选项可以与 `--shuffle` 结合使用，以便针对某个特定的随机种子反转顺序。

`debug_mode` 指定在运行测试之前 [`DEBUG`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEBUG) 配置应设为什么值。

`parallel` 指定进程数。如果 `parallel` 大于 `1`，测试套件将在 `parallel` 个进程中运行。如果测试用例类的数量少于配置的进程数，Django 会相应地减少进程数。每个进程都有自己的数据库。这个选项需要第三方 `tblib` 包才能正确显示回溯信息。

`tags` 可用于指定一组 [用于筛选测试的标签](../tools/index.md#topics-tagging-tests)。可与 `exclude_tags` 组合使用。

`exclude_tags` 可用于指定一组 [用于排除测试的标签](../tools/index.md#topics-tagging-tests)。可与 `tags` 组合使用。

如果 `debug_sql` 为 `True`，失败的测试用例除了输出回溯信息之外，还会输出记录到 [django.db.backends 日志器](https://docs.djangoproject.com/en/6.1/ref/logging/#django-db-logger) 的 SQL 查询。如果 `verbosity` 为 `2`，则会输出所有测试中的查询。

`test_name_patterns` 可用于指定一组模式，用于按名称筛选测试方法和测试类。

如果 `pdb` 为 `True`，每个测试错误或失败处都会启动一个调试器（`pdb` 或 `ipdb`）。

如果 `buffer` 为 `True`，通过的测试的输出将被丢弃。

如果 `enable_faulthandler` 为 `True`，将启用 [`faulthandler`](https://docs.python.org/3/library/faulthandler.html#module-faulthandler)。

如果 `timing` 为 `True`，将显示测试耗时，包括数据库准备和总运行时间。

如果 `shuffle` 是整数，测试用例将在执行前按随机顺序打乱，使用该整数作为随机种子。如果 `shuffle` 为 `None`，种子将随机生成。在两种情况下，种子都会被记录，并在运行测试之前赋给 `self.shuffle_seed`。这个选项可用于帮助发现未被正确隔离的测试。使用此选项时，[按测试类分组](../overview/index.md#order-of-tests) 的做法会被保留。

`logger` 可用于传入一个 Python [Logger 对象](https://docs.python.org/3/library/logging.html#logger)。如果提供，日志器将被用于记录消息，而不是打印到控制台。日志器对象会遵循自身的日志级别，而不是 `verbosity`。

`durations` 将显示最慢的 N 个测试用例列表。把此选项设为 `0` 将显示所有测试的耗时。

Django 可能会不时通过添加新参数来扩展测试运行器的能力。`**kwargs` 声明就是为这种扩展准备的。如果你继承 `DiscoverRunner` 或编写自己的测试运行器，请确保它接受 `**kwargs`。

你的测试运行器还可以定义额外的命令行选项。创建或重写 `add_arguments(cls, parser)` 类方法，并在该方法内部调用 `parser.add_argument()` 添加自定义参数，这样 [`test`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-test) 命令就能使用这些参数。

#### 属性

**DiscoverRunner.test_suite**

用于构建测试套件的类。默认设为 `unittest.TestSuite`。如果你想实现不同的测试收集逻辑，可以重写它。

**DiscoverRunner.test_runner**

这是底层测试运行器的类，用于执行各个测试并格式化结果。默认设为 `unittest.TextTestRunner`。尽管命名约定不幸地相似，但它与 `DiscoverRunner` 不是同一类事物，后者涵盖更广泛的职责。你可以重写这个属性来改变测试的运行和报告方式。

**DiscoverRunner.test_loader**

这是加载测试的类，无论测试来自 TestCase、模块还是其他来源，它都会把测试打包成测试套件供运行器执行。默认设为 `unittest.defaultTestLoader`。如果你的测试将以不寻常的方式加载，可以重写这个属性。

#### 方法

**DiscoverRunner.run_tests(*test_labels*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/runner.py#L1109)**

运行测试套件。

`test_labels` 允许你指定要运行哪些测试，支持多种格式（支持的格式列表见 [`DiscoverRunner.build_suite()`](#django.test.runner.DiscoverRunner.build_suite)）。

这个方法应返回失败的测试数量。

**classmethod DiscoverRunner.add_arguments(*parser*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/runner.py#L770)**

重写这个类方法，可以添加 [`test`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-test) 管理命令接受的自定义参数。关于向解析器添加参数的细节，参见 [`argparse.ArgumentParser.add_argument()`](https://docs.python.org/3/library/argparse.html#argparse.ArgumentParser.add_argument)。

**DiscoverRunner.setup_test_environment(***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/runner.py#L905)**

通过调用 [`setup_test_environment()`](#django.test.utils.setup_test_environment) 并把 [`DEBUG`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEBUG) 设为 `self.debug_mode`（默认为 `False`）来准备测试环境。

**DiscoverRunner.build_suite(*test_labels=None*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/runner.py#L963)**

构造一个与所提供的测试标签相匹配的测试套件。

`test_labels` 是一个描述要运行的测试的字符串列表。测试标签可以采用以下四种形式之一：

- `path.to.test_module.TestCase.test_method` —— 运行测试用例类中的单个测试方法。
- `path.to.test_module.TestCase` —— 运行测试用例中的所有测试方法。
- `path.to.module` —— 在指定的 Python 包或模块中查找并运行所有测试。
- `path/to/directory` —— 在指定目录之下查找并运行所有测试。

如果 `test_labels` 的值为 `None`，测试运行器将在当前目录之下名称匹配其 `pattern`（见上文）的所有文件中查找测试。

返回一个准备就绪、可以运行的 `TestSuite` 实例。

**DiscoverRunner.setup_databases(***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/runner.py#L1024)**

通过调用 [`setup_databases()`](#django.test.utils.setup_databases) 创建测试数据库。

**DiscoverRunner.run_checks(*databases*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/runner.py#L1051)**

对测试 `databases` 运行 [系统检查](../../checks/index.md)。

**DiscoverRunner.run_suite(*suite*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/runner.py#L1056)**

运行测试套件。

返回运行测试套件所产生的结果。

**DiscoverRunner.get_test_runner_kwargs()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/runner.py#L1041)**

返回用于实例化 `DiscoverRunner.test_runner` 的关键字参数。

**DiscoverRunner.teardown_databases(*old_config*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/runner.py#L1066)**

销毁测试数据库，通过调用 [`teardown_databases()`](#django.test.utils.teardown_databases) 恢复测试前的状态。

**DiscoverRunner.teardown_test_environment(***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/runner.py#L1075)**

恢复测试前的环境。

**DiscoverRunner.suite_result(*suite*, *result*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/runner.py#L1079)**

基于测试套件以及该测试套件的结果，计算并返回一个返回码。

**DiscoverRunner.log(*msg*, *level=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/runner.py#L887)**

如果设置了 `logger`，则以给定的整数 [日志级别](https://docs.python.org/3/library/logging.html#levels)（例如 `logging.DEBUG`、`logging.INFO` 或 `logging.WARNING`）记录消息。否则，消息会被打印到控制台，并遵循当前的 `verbosity`。例如，如果 `verbosity` 为 0 则不打印任何消息，如果 `verbosity` 至少为 1 则打印 `INFO` 及以上级别，如果至少为 2 则打印 `DEBUG`。`level` 默认为 `logging.INFO`。

### 测试工具

#### `django.test.utils`

为了协助你创建自己的测试运行器，Django 在 `django.test.utils` 模块中提供了若干实用方法。

**setup_test_environment(*debug=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/utils.py#L120)**

执行全局的测试前准备工作，例如为模板渲染系统安装插桩，以及设置虚拟的发件箱。

如果 `debug` 不是 `None`，[`DEBUG`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEBUG) 配置会被更新为其值。

**teardown_test_environment()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/utils.py#L167)**

执行全局的测试后清理工作，例如从模板系统中移除插桩，并恢复正常的邮件服务。

**setup_databases(*verbosity*, *interactive*, ***, *time_keeper=None*, *keepdb=False*, *debug_sql=False*, *parallel=0*, *aliases=None*, *serialized_aliases=None*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/utils.py#L189)**

创建测试数据库。

返回一个数据结构，其中记录了足够的信息以撤销已经做出的改动。这些数据将在测试结束时提供给 [`teardown_databases()`](#django.test.utils.teardown_databases) 函数。

`aliases` 参数决定应为哪些 [`DATABASES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASES) 别名建立测试数据库。如果未提供，则默认为所有 [`DATABASES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASES) 别名。

`serialized_aliases` 参数决定 `aliases` 中的哪个子集的测试数据库应序列化其状态，以支持 [serialized_rollback](../overview/index.md#test-case-serialized-rollback) 特性。如果未提供，则默认为 `aliases`。

**teardown_databases(*old_config*, *parallel=0*, *keepdb=False*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/utils.py#L383)**

销毁测试数据库，恢复测试前的状态。

`old_config` 是一个数据结构，定义了需要撤销的数据库配置改动。它是 [`setup_databases()`](#django.test.utils.setup_databases) 方法的返回值。

#### `django.db.connection.creation`

数据库后端的 creation 模块也提供了一些在测试期间可能有用的工具。

**create_test_db(*verbosity=1*, *autoclobber=False*, *keepdb=False*)**

创建一个新的测试数据库，并针对它运行 `migrate`。

`verbosity` 的行为与 `run_tests()` 中相同。

`autoclobber` 描述在发现与测试数据库同名的数据库时将采取的行为：

- 如果 `autoclobber` 为 `False`，将询问用户是否批准销毁已有的数据库。如果用户不批准，则调用 `sys.exit`。
- 如果 `autoclobber` 为 `True`，将在不询问用户的情况下销毁该数据库。

`keepdb` 决定测试运行应使用已有的数据库，还是创建一个新的数据库。如果为 `True`，将使用已有的数据库，如果不存在则创建它。如果为 `False`，将创建一个新数据库，如果存在已有的数据库则提示用户删除它。

返回它创建的测试数据库的名称。

`create_test_db()` 有一个副作用：它会修改 [`DATABASES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASES) 中 [`NAME`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-NAME) 的值，使其与测试数据库的名称一致。

自 6.0 版起弃用：`serialize` 关键字参数已弃用。传入 `serialize=True` 会自动调用 [`serialize_db_to_string()`](#django.db.connection.creation.serialize_db_to_string)，但它已被弃用，因为序列化期间可能会对非测试数据库产生查询。

**destroy_test_db(*old_database_name*, *verbosity=1*, *keepdb=False*)**

销毁名称为 [`DATABASES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASES) 中 [`NAME`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-NAME) 的值所对应的数据库，并把 [`NAME`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-NAME) 设为 `old_database_name` 的值。

`verbosity` 参数的行为与 [`DiscoverRunner`](#django.test.runner.DiscoverRunner) 中相同。

如果 `keepdb` 参数为 `True`，那么到数据库的连接会被关闭，但数据库不会被销毁。

**serialize_db_to_string()**

把数据库序列化为内存中的 JSON 字符串，如果后端不支持事务，或者你的测试套件中存在启用了 [serialized_rollback=True](../overview/index.md#test-case-serialized-rollback) 的测试类，该字符串可用于在测试之间恢复数据库状态。

这个函数只应在所有测试数据库都已创建之后调用，因为根据你的 [路由配置](../../db/multi-db/index.md#topics-db-multi-db-routing)，序列化过程可能会对非测试数据库产生查询。

## 与 `coverage.py` 集成

代码覆盖率描述源码中有多少已被测试。它显示代码的哪些部分被测试执行到、哪些部分没有。它是测试应用的重要组成部分，因此强烈建议检查测试的覆盖率。

Django 可以很容易地与 [coverage.py](https://coverage.readthedocs.io/) 集成，后者是一个测量 Python 程序代码覆盖率的工具。首先，安装 [coverage](https://pypi.org/project/coverage/)。接着，在包含 `manage.py` 的项目文件夹中运行以下命令：

```bash
coverage run --source='.' manage.py test myapp
```

这会运行你的测试，并收集项目中被执行文件的覆盖率数据。你可以通过输入以下命令查看这些数据的报告：

```bash
coverage report
```

注意，运行测试时也执行了一些 Django 代码，但由于上一条命令传入了 `source` 标志，这些代码不会列在这里。

关于更多选项（例如详细标注未覆盖行的带注释 HTML 列表），请参阅 [coverage.py](https://coverage.readthedocs.io/) 文档。
