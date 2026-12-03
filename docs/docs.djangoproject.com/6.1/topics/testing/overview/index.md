---
source_url: https://docs.djangoproject.com/en/6.1/topics/testing/overview/
source_hash: sha256:888b06bd66ec19caf024ce4d7c8147c4fffcdaff0fc3607d2e0d7c422c31b0e8
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 编写并运行测试

> **另见**
>
> [测试教程](../../../intro/tutorial05/index.md)、[测试工具参考](../tools/index.md)以及[进阶测试主题](../advanced/index.md)。

本文分为两个主要部分。首先说明如何用 Django 编写测试，然后说明如何运行测试。

## 编写测试

Django 的单元测试使用 Python 标准库中的一个模块：[`unittest`](https://docs.python.org/3/library/unittest.html#module-unittest)。该模块采用基于类的写法来定义测试。

下面是一个示例，它继承自 [`django.test.TestCase`](../tools/index.md#django.test.TestCase)，后者又是 [`unittest.TestCase`](https://docs.python.org/3/library/unittest.html#unittest.TestCase) 的子类，区别在于它会在事务中运行每个测试以提供隔离性：

```python
from django.test import TestCase
from myapp.models import Animal

class AnimalTestCase(TestCase):
    def setUp(self):
        Animal.objects.create(name="cat", sound="meow")

    def test_animals_can_speak(self):
        """Animals that can speak are correctly identified"""
        cat = Animal.objects.get(name="cat")
        self.assertEqual(cat.speak(), 'The cat says "meow"')

        cat.sound = "hiss"
        cat.save(update_fields=["sound"])
        self.assertEqual(cat.speak(), 'The cat says "hiss"')
```

当你[运行测试](#running-tests)时，测试工具的默认行为是：在所有文件名以 `test` 开头的文件中找出全部的测试用例类（即 [`unittest.TestCase`](https://docs.python.org/3/library/unittest.html#unittest.TestCase) 的子类），用这些测试用例类自动构建一个测试套件，然后运行该套件。

关于 [`unittest`](https://docs.python.org/3/library/unittest.html#module-unittest) 的更多细节，请参阅 Python 文档。

> **测试应该放在哪里？**
>
> 默认的 [`startapp`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-startapp) 模板会在新应用中创建一个 `tests.py` 文件。如果你只有少量测试，这或许没问题；但随着测试套件不断增长，你很可能希望把它重构成一个 tests 包，从而可以把测试拆到不同的子模块中，例如 `test_models.py`、`test_views.py`、`test_forms.py` 等等。你可以随意选择自己喜欢的组织方式。
>
> 另见[使用 Django 测试运行器测试可复用的应用](../advanced/index.md#testing-reusable-applications)。

> **警告**
>
> 如果你的测试依赖数据库访问（例如创建或查询模型），务必把测试类写成 [`django.test.TestCase`](../tools/index.md#django.test.TestCase) 的子类，而不是 [`unittest.TestCase`](https://docs.python.org/3/library/unittest.html#unittest.TestCase) 的子类。
>
> 使用 [`unittest.TestCase`](https://docs.python.org/3/library/unittest.html#unittest.TestCase) 可以避免在每个测试中运行事务并清空数据库的开销，但如果你的测试会与数据库交互，其行为就会随测试运行器的执行顺序而变化。这可能使单元测试在单独运行时通过，而在作为套件的一部分运行时失败。

## 运行测试

写好测试之后，使用项目 `manage.py` 工具中的 [`test`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-test) 命令来运行它们：

```bash
$ ./manage.py test
```

测试发现基于 unittest 模块的[内建测试发现功能](https://docs.python.org/3/library/unittest.html#unittest-test-discovery)。默认情况下，它会在当前工作目录下所有名为 `test*.py` 的文件中发现测试。

你可以向 `./manage.py test` 提供任意数量的“测试标签”来指定要运行的特定测试。每个测试标签可以是包、模块、`TestCase` 子类或测试方法的完整 Python 点分路径。例如：

```bash
# Run all the tests in the animals.tests module
$ ./manage.py test animals.tests

# Run all the tests found within the 'animals' package
$ ./manage.py test animals

# Run just one test case class
$ ./manage.py test animals.tests.AnimalTestCase

# Run just one test method
$ ./manage.py test animals.tests.AnimalTestCase.test_animals_can_speak
```

你也可以提供一个目录路径，以发现该目录下的测试：

```bash
$ ./manage.py test animals/
```

如果你的测试文件命名不符合 `test*.py` 模式，可以使用 `-p`（或 `--pattern`）选项指定自定义的文件名匹配模式：

```bash
$ ./manage.py test --pattern="tests_*.py"
```

如果在测试运行期间按下 `Ctrl-C`，测试运行器会等待当前正在运行的测试结束，然后正常退出。在正常退出过程中，测试运行器会输出任何测试失败的详细信息、报告运行了多少个测试以及遇到了多少错误和失败，并照常销毁所有测试数据库。因此，如果你忘了传 [`--failfast`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#cmdoption-test-failfast) 选项，发现有些测试意外失败，又想在不等待完整测试跑完的情况下获取失败详情，那么按 `Ctrl-C` 会非常有用。

如果你不想等待当前正在运行的测试结束，可以再按一次 `Ctrl-C`，测试运行会立即停止，但不是正常退出。中断之前已运行的测试的详情不会被报告，此次运行创建的测试数据库也不会被销毁。

> **在启用警告的情况下测试**
>
> 最好在启用 Python 警告的情况下运行测试：`python -Wa manage.py test`。`-Wa` 标志告诉 Python 显示弃用警告。与许多其他 Python 库一样，Django 使用这些警告来标记即将被移除的功能。它也可能标记出你代码中那些并非严格错误、但可以通过更好的实现获益的地方。

### 测试数据库

需要数据库的测试（也就是模型测试）不会使用你的“真实”（生产）数据库。测试会创建独立的空白数据库。

无论测试通过还是失败，所有测试执行完毕后测试数据库都会被销毁。

你可以使用 [`test --keepdb`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#cmdoption-test-keepdb) 选项阻止测试数据库被销毁。这样会在多次运行之间保留测试数据库；如果数据库不存在，会先创建它。同时也会应用所有迁移，以使其保持最新。

如上一节所述，如果测试运行被强制中断，测试数据库可能不会被销毁。在下次运行时，系统会询问你是想复用还是销毁该数据库。使用 [`test
--noinput`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#cmdoption-test-noinput) 选项可以抑制该提示并自动销毁数据库。例如，在持续集成服务器上运行测试、而测试可能因超时被中断时，这会很有用。

默认的测试数据库名称是在 [`DATABASES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASES) 中每个 [`NAME`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-NAME) 的值前面加上 `test_` 得到的。使用 SQLite 时，测试默认会使用内存数据库（也就是说，数据库完全在内存中创建，完全绕过文件系统！）。[`DATABASES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASES) 中的 [`TEST`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASE-TEST) 字典提供了许多配置测试数据库的设置。例如，如果你想使用不同的数据库名，可以在 [`DATABASES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASES) 中给定数据库的 [`TEST`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASE-TEST) 字典里指定 [`NAME`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEST_NAME)。

在 PostgreSQL 上，[`USER`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-USER) 还需要对内置的 `postgres` 数据库具有读访问权限。

除了使用独立的数据库之外，测试运行器在其他方面都会使用你配置文件中相同的数据库设置：[`ENGINE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASE-ENGINE)、[`USER`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-USER)、[`HOST`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-HOST) 等。测试数据库由 [`USER`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-USER) 指定的用户创建，因此你需要确保该用户账户在系统上拥有创建新数据库的足够权限。

如果要对测试数据库的字符编码进行细粒度控制，请使用 [`CHARSET`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEST_CHARSET) TEST 选项。如果你使用 MySQL，还可以使用 [`COLLATION`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEST_COLLATION) 选项来控制测试数据库使用的特定排序规则。这些设置及其他高级设置的细节请参见[设置文档](https://docs.djangoproject.com/en/6.1/ref/settings/)。

如果在 SQLite 上使用 SQLite 内存数据库，[共享缓存](https://www.sqlite.org/sharedcache.html)会被启用，因此你可以编写在线程之间共享数据库的测试。

> **在运行测试时从生产数据库获取数据？**
>
> 如果你的代码在模块被编译时就尝试访问数据库，这会发生在测试数据库建立*之前*，可能带来意想不到的结果。例如，如果你在模块级代码中有数据库查询，而真实数据库确实存在，生产数据就可能污染你的测试。无论如何，*在代码中写这种导入时数据库查询都是个坏主意*——请重写代码，使其不再这样做。
>
> 这也适用于 [`ready()`](https://docs.djangoproject.com/en/6.1/ref/applications/#django.apps.AppConfig.ready) 的自定义实现。

> **另见**
>
> [进阶多数据库测试主题](../advanced/index.md#topics-testing-advanced-multidb)。

### 测试的执行顺序

为了保证所有 `TestCase` 代码都从干净的数据库开始，Django 测试运行器按以下方式重新排序测试：

- 先运行所有 [`TestCase`](../tools/index.md#django.test.TestCase) 子类。
- 然后运行所有其他基于 Django 的测试（基于 [`SimpleTestCase`](../tools/index.md#django.test.SimpleTestCase) 的测试用例类，包括 [`TransactionTestCase`](../tools/index.md#django.test.TransactionTestCase)），它们之间不保证也不强制任何特定顺序。
- 最后运行其他任何 [`unittest.TestCase`](https://docs.python.org/3/library/unittest.html#unittest.TestCase) 测试（包括 doctest），这些测试可能修改数据库而不将其恢复到原始状态。

> **注意**
>
> 新的测试排序可能暴露出对测试用例顺序的意外依赖。对于依赖某个 [`TransactionTestCase`](../tools/index.md#django.test.TransactionTestCase) 测试在数据库中遗留状态的 doctest 就是如此，必须修改它们使其能够独立运行。

> **注意**
>
> 加载测试时检测到的失败会排在上述所有内容之前，以便更快地获得反馈。这包括无法找到的测试模块，或因语法错误而无法加载的测试模块等。

你可以使用 [`test --shuffle`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#cmdoption-test-shuffle) 和 [`--reverse`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#cmdoption-test-reverse) 选项来在组内随机化和/或反转执行顺序。这有助于确保你的测试彼此独立。

### 回滚模拟

迁移中加载的任何初始数据只在 `TestCase` 测试中可用，在 `TransactionTestCase` 测试中不可用，而且只在支持事务的后端上可用（最重要的例外是 MyISAM）。对于依赖 `TransactionTestCase` 的测试，例如 [`LiveServerTestCase`](../tools/index.md#django.test.LiveServerTestCase) 和 [`StaticLiveServerTestCase`](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/#django.contrib.staticfiles.testing.StaticLiveServerTestCase)，情况也是如此。

Django 可以按测试用例为你重新加载这些数据，方法是在 `TestCase` 或 `TransactionTestCase` 的类体中把 `serialized_rollback` 选项设为 `True`，但要注意这会使该测试套件变慢约 3 倍。

第三方应用或针对 MyISAM 开发的代码需要设置此项；不过一般来说，你应该针对事务性数据库开发自己的项目，并在大多数测试中使用 `TestCase`，从而不需要这个设置。

初始序列化通常非常快，但如果你希望把某些应用排除在此过程之外（并略微加快测试运行速度），可以把这些应用加入 [`TEST_NON_SERIALIZED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEST_NON_SERIALIZED_APPS)。

为了防止序列化数据被加载两次，设置 `serialized_rollback=True` 会在清空测试数据库时禁用 [`post_migrate`](https://docs.djangoproject.com/en/6.1/ref/signals/#django.db.models.signals.post_migrate) 信号。

### 其他测试条件

无论配置文件中的 [`DEBUG`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEBUG) 设置取什么值，所有 Django 测试都在 [`DEBUG`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEBUG)=False 下运行。这是为了确保你代码观察到的输出与在生产环境中看到的一致。

缓存不会在每个测试之后被清除，而且由于与数据库不同，不会使用单独的“测试缓存”，如果你在生产环境中运行测试，`manage.py test fooapp` 可能会把测试数据插入到线上系统的缓存中。这一行为[将来可能会改变](https://code.djangoproject.com/ticket/11505)。

### 理解测试输出

运行测试时，随着测试运行器进行准备，你会看到一系列消息。你可以用命令行上的 `verbosity` 选项控制这些消息的详细程度：

```bash
Creating test database...
Creating table myapp_animal
Creating table myapp_mineral
```

这说明测试运行器正在创建一个测试数据库，如上一节所述。

测试数据库创建完成后，Django 将运行你的测试。如果一切顺利，你会看到类似这样的内容：

```bash
----------------------------------------------------------------------
Ran 22 tests in 0.221s

OK
```

然而，如果有测试失败，你会看到哪些测试失败的完整详情：

```bash
======================================================================
FAIL: test_was_published_recently_with_future_poll (polls.tests.PollMethodTests)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/dev/mysite/polls/tests.py", line 16, in test_was_published_recently_with_future_poll
    self.assertIs(future_poll.was_published_recently(), False)
AssertionError: True is not False

----------------------------------------------------------------------
Ran 1 test in 0.003s

FAILED (failures=1)
```

对这一错误输出的完整解释超出了本文的范围，但它相当直观。详情可以查阅 Python [`unittest`](https://docs.python.org/3/library/unittest.html#module-unittest) 库的文档。

请注意，只要有任何数量的测试失败（无论失败是由错误、断言失败还是意外的成功引起），测试运行器脚本的返回码都是 1。如果所有测试都通过，返回码为 0。如果你在 shell 脚本中使用测试运行器脚本、并需要在该层面判断成功或失败，这个特性会很有用。

### 加快测试速度

#### 并行运行测试

只要你的测试被正确隔离，就可以在多核硬件上并行运行它们以提速。参见 [`test --parallel`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#cmdoption-test-parallel)。

#### 密码哈希

默认的 password 哈希器出于设计考虑相当慢。如果你在测试中要对许多用户进行认证，可能需要使用自定义的配置文件，并把 [`PASSWORD_HASHERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-PASSWORD_HASHERS) 设置为更快的哈希算法：

```python
PASSWORD_HASHERS = [
    "django.contrib.auth.hashers.MD5PasswordHasher",
]
```

别忘了，如果 fixtures 中使用了任何哈希算法，也要把它们加入 [`PASSWORD_HASHERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-PASSWORD_HASHERS)。

#### 保留测试数据库

[`test --keepdb`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#cmdoption-test-keepdb) 选项会在多次测试运行之间保留测试数据库。它跳过创建和销毁操作，可以大幅缩短运行测试的时间。

#### 避免媒体文件的磁盘访问

[`InMemoryStorage`](https://docs.djangoproject.com/en/6.1/ref/files/storage/#django.core.files.storage.InMemoryStorage) 是避免媒体文件磁盘访问的一种便捷方式。所有数据都保存在内存中，测试运行后即被丢弃。

#### 使用 `setUpTestData` 创建测试数据

把公共测试数据移到 [`TestCase.setUpTestData()`](../tools/index.md#django.test.TestCase.setUpTestData) 可以减少测试创建数据的次数。使用 [`TestCase.setUpTestData()`](../tools/index.md#django.test.TestCase.setUpTestData) 会为每个类创建一次测试数据，而 [`TestCase.setUp()`](https://docs.python.org/3/library/unittest.html#unittest.TestCase.setUp) 会为每个测试创建一次测试数据。
