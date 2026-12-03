---
source_url: https://docs.djangoproject.com/en/6.1/howto/custom-management-commands/
source_hash: sha256:1bc597db53b615324ae9d4152367c2df9c3aabed3648cc7ea2622f8667901894
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 如何创建自定义 `django-admin` 命令

应用可以向 `manage.py` 注册自己的操作。例如，你可能想为你分发的一个 Django 应用添加一个 `manage.py` 操作。在本文档中，我们将为[教程](../../intro/tutorial01/index.md)中的 `polls` 应用构建一个自定义的 `closepoll` 命令。

为此，请在应用中添加一个 `management/commands` 目录。Django 会为该目录中名称不以下划线开头的每个 Python 模块注册一个 `manage.py` 命令。例如：

```text
polls/
    __init__.py
    models.py
    management/
        __init__.py
        commands/
            __init__.py
            _private.py
            closepoll.py
    tests.py
    views.py
```

在这个例子中，任何在 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 中包含 `polls` 应用的项目都可以使用 `closepoll` 命令。

`_private.py` 模块不会作为管理命令提供。

`closepoll.py` 模块只有一个要求——它必须定义一个继承 [`BaseCommand`](#django.core.management.BaseCommand) 或其某个[子类](#ref-basecommand-subclasses)的类 `Command`。

> **独立脚本**
>
> 自定义管理命令对于运行独立脚本，或对于从 UNIX crontab 或 Windows 任务计划程序控制面板定期执行的脚本尤其有用。

要实现该命令，请把 `polls/management/commands/closepoll.py` 编辑成如下样子：

```python
from django.core.management.base import BaseCommand, CommandError
from polls.models import Question as Poll

class Command(BaseCommand):
    help = "Closes the specified poll for voting"

    def add_arguments(self, parser):
        parser.add_argument("poll_ids", nargs="+", type=int)

    def handle(self, *args, **options):
        for poll_id in options["poll_ids"]:
            try:
                poll = Poll.objects.get(pk=poll_id)
            except Poll.DoesNotExist:
                raise CommandError('Poll "%s" does not exist' % poll_id)

            poll.opened = False
            poll.save()

            self.stdout.write(
                self.style.SUCCESS('Successfully closed poll "%s"' % poll_id)
            )
```

> **备注**
>
> 当你使用管理命令并希望提供控制台输出时，应该写入 `self.stdout` 和 `self.stderr`，而不是直接打印到 `stdout` 和 `stderr`。通过使用这些代理，测试自定义命令会容易得多。另请注意，你不需要在消息末尾添加换行符，它会自动添加，除非你指定 `ending` 参数：
>
> ```python
> self.stdout.write("Unterminated line", ending="")
> ```

新的自定义命令可以用 `python manage.py closepoll <poll_ids>` 调用。

`handle()` 方法接收一个或多个 `poll_ids`，并为每一个把 `poll.opened` 设置为 `False`。如果用户引用了任何不存在的投票，则抛出 [`CommandError`](#django.core.management.CommandError)。[教程](../../intro/tutorial02/index.md)中并不存在 `poll.opened` 属性，它是为本示例添加到 `polls.models.Question` 的。

## 接受可选参数

同样的 `closepoll` 可以很容易地修改为通过接受额外的命令行选项来删除指定投票，而不是关闭它。这些自定义选项可以在 [`add_arguments()`](#django.core.management.BaseCommand.add_arguments) 方法中添加，如下所示：

```python
class Command(BaseCommand):
    def add_arguments(self, parser):
        # Positional arguments
        parser.add_argument("poll_ids", nargs="+", type=int)

        # Named (optional) arguments
        parser.add_argument(
            "--delete",
            action="store_true",
            help="Delete poll instead of closing it",
        )

    def handle(self, *args, **options):
        # ...
        if options["delete"]:
            poll.delete()
        # ...
```

该选项（在我们的示例中是 `delete`）可在 handle 方法的 options 字典参数中获取。有关 `add_argument` 用法的更多内容，请参阅 [`argparse`](https://docs.python.org/3/library/argparse.html#module-argparse) 的 Python 文档。

除了能够添加自定义命令行选项外，所有[管理命令](https://docs.djangoproject.com/en/6.1/ref/django-admin/)都可以接受一些默认选项，例如 [`--verbosity`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#cmdoption-verbosity) 和 [`--traceback`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#cmdoption-traceback)。

## 管理命令与区域设置

默认情况下，管理命令以当前活动的区域设置执行。

如果出于某种原因，你的自定义管理命令必须在没有活动区域设置的情况下运行（例如，为防止翻译后的内容被插入数据库），请在你的 [`handle()`](#django.core.management.BaseCommand.handle) 方法上使用 `@no_translations` 装饰器来停用翻译：

```python
from django.core.management.base import BaseCommand, no_translations

class Command(BaseCommand):
    ...

    @no_translations
    def handle(self, *args, **options): ...
```

由于停用翻译需要访问已配置的设置，因此该装饰器不能用于在没有配置的情况下工作的命令。

## 测试

关于如何测试自定义管理命令的信息，请参阅[测试文档](../../topics/testing/tools/index.md#topics-testing-management-commands)。

## 覆盖命令

Django 先注册内置命令，然后按相反顺序在 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 中搜索命令。在搜索过程中，如果某个命令名与已注册的命令重复，则新发现的命令会覆盖先前的命令。

换句话说，要覆盖某个命令，新命令必须具有相同的名称，并且其应用在 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 中必须位于被覆盖命令的应用之前。

被无意覆盖的第三方应用管理命令，可以通过在你的某个项目应用中（在 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 中排在第三方应用之前）创建一个新命令，并在其中导入被覆盖命令的 `Command`，从而以新名称提供出来。

## 命令对象

**class BaseCommand[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/management/base.py#L193)**

所有管理命令最终都派生自的基类。

如果你想要访问解析命令行参数并确定应调用哪些代码来响应的所有机制，请使用该类；如果你不需要改变这些行为中的任何一项，可以考虑使用它的某个[子类](#ref-basecommand-subclasses)。

子类化 [`BaseCommand`](#django.core.management.BaseCommand) 类要求你实现 [`handle()`](#django.core.management.BaseCommand.handle) 方法。

### 属性

所有属性都可以在派生的类中设置，并且可以在 [`BaseCommand`](#django.core.management.BaseCommand) 的[子类](#ref-basecommand-subclasses)中使用。

**BaseCommand.help**

命令的简短描述，当用户运行 `python manage.py help <command>` 时会打印在帮助消息中。

**BaseCommand.missing_args_message**

如果你的命令定义了必需的位置参数，你可以自定义参数缺失时返回的错误消息。默认值由 [`argparse`](https://docs.python.org/3/library/argparse.html#module-argparse) 输出（“too few arguments”）。

**BaseCommand.output_transaction**

一个布尔值，表示命令是否输出 SQL 语句；如果为 `True`，输出会自动用 `BEGIN;` 和 `COMMIT;` 包裹。默认值为 `False`。

**BaseCommand.requires_migrations_checks**

一个布尔值；如果为 `True`，当磁盘上的迁移集合与数据库中的迁移不匹配时，命令会打印警告。警告不会阻止命令执行。默认值为 `False`。

**BaseCommand.requires_system_checks**

一个标签的列表或元组，例如 `[Tags.staticfiles, Tags.models]`。在执行命令之前，会检查[在所选定标签中注册的](../../topics/checks/index.md#registering-labeling-checks)系统检查是否有错误。可以使用值 `'__all__'` 来指定应执行所有系统检查。默认值为 `'__all__'`。

**BaseCommand.style**

一个实例属性，帮助在写入 `stdout` 或 `stderr` 时创建彩色输出。例如：

```python
self.stdout.write(self.style.SUCCESS("..."))
```

有关如何修改调色板以及可用的样式，请参阅[语法着色](https://docs.djangoproject.com/en/6.1/ref/django-admin/#syntax-coloring)（使用该节所述“角色”的大写版本）。

如果在运行命令时传入 [`--no-color`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#cmdoption-no-color) 选项，所有 `self.style()` 调用都会返回未着色的原始字符串。

**BaseCommand.suppressed_base_arguments**

在帮助输出中要抑制的默认命令选项。这应该是一组选项名称（例如 `'--verbosity'`）。被抑制选项的默认值仍会被传递。

### 方法

[`BaseCommand`](#django.core.management.BaseCommand) 有几个可以被覆盖的方法，但只有 [`handle()`](#django.core.management.BaseCommand.handle) 方法必须实现。

> **在子类中实现构造函数**
>
> 如果你在 [`BaseCommand`](#django.core.management.BaseCommand) 的子类中实现了 `__init__`，则必须调用 [`BaseCommand`](#django.core.management.BaseCommand) 的 `__init__`：
>
> ```python
> class Command(BaseCommand):
>     def __init__(self, *args, **kwargs):
>         super().__init__(*args, **kwargs)
>         # ...
> ```

**BaseCommand.create_parser(*prog_name*, *subcommand*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/management/base.py#L304)**

返回一个 `CommandParser` 实例，它是 [`ArgumentParser`](https://docs.python.org/3/library/argparse.html#argparse.ArgumentParser) 的子类，并为 Django 做了一些自定义。

你可以通过覆盖此方法并用 [`ArgumentParser`](https://docs.python.org/3/library/argparse.html#argparse.ArgumentParser) 参数的 `kwargs` 调用 `super()` 来自定义该实例。

**BaseCommand.add_arguments(*parser*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/management/base.py#L380)**

添加解析器参数的入口点，用于处理传给命令的命令行参数。自定义命令应覆盖此方法，以添加命令所接受的位置参数和可选参数。直接子类化 `BaseCommand` 时不需要调用 `super()`。

**BaseCommand.get_version()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/management/base.py#L296)**

返回 Django 版本，对所有内置 Django 命令来说这应该是正确的。用户提供的命令可以覆盖此方法以返回自己的版本。

**BaseCommand.execute(**args*, ***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/management/base.py#L441)**

尝试执行该命令，如果需要则执行系统检查（由 [`requires_system_checks`](#django.core.management.BaseCommand.requires_system_checks) 属性控制）。如果命令抛出 [`CommandError`](#django.core.management.CommandError)，它会被拦截并打印到 `stderr`。

> **在代码中调用管理命令**
>
> 不应直接从你的代码中调用 `execute()` 来执行命令。请改用 [`call_command()`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django.core.management.call_command)。

**BaseCommand.handle(**args*, ***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/management/base.py#L618)**

命令的实际逻辑。子类必须实现此方法。

它可以返回一个字符串，该字符串会被打印到 `stdout`（如果 [`output_transaction`](#django.core.management.BaseCommand.output_transaction) 为 `True`，则会被 `BEGIN;` 和 `COMMIT;` 包裹）。

**BaseCommand.check(*app_configs=None*, *tags=None*, *display_num_errors=False*, *include_deployment_checks=False*, *fail_level=checks.ERROR*, *databases=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/management/base.py#L483)**

使用系统检查框架检查整个 Django 项目是否存在潜在问题。严重问题会以 [`CommandError`](#django.core.management.CommandError) 抛出；警告输出到 `stderr`；次要提示输出到 `stdout`。

如果 `app_configs` 和 `tags` 都为 `None`，则执行所有系统检查，但部署和数据库相关的检查除外。`tags` 可以是检查标签的列表，例如 `compatibility` 或 `models`。

你可以传入 `include_deployment_checks=True` 以同时执行部署检查，并在 `databases` 中列出数据库别名以对其运行数据库相关检查。

**BaseCommand.get_check_kwargs(*options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/management/base.py#L478)**

为调用 [`check()`](#django.core.management.BaseCommand.check) 提供 kwargs，包括把 [`requires_system_checks`](#django.core.management.BaseCommand.requires_system_checks) 的值转换为 `tag` 关键字参数。

覆盖此方法可改变提供给 [`check()`](#django.core.management.BaseCommand.check) 的值。例如，要选择启用数据库相关检查，可以像下面这样覆盖 `get_check_kwargs()`：

```python
def get_check_kwargs(self, options):
    kwargs = super().get_check_kwargs(options)
    return {**kwargs, "databases": [options["database"]]}
```

### `BaseCommand` 子类

**class AppCommand**

一种管理命令，它接受一个或多个已安装应用的标签作为参数，并对每个标签执行某些操作。

子类不应实现 [`handle()`](#django.core.management.BaseCommand.handle)，而必须实现 [`handle_app_config()`](#django.core.management.AppCommand.handle_app_config)，它会对每个应用调用一次。

**AppCommand.handle_app_config(*app_config*, ***options*)**

对 `app_config` 执行命令的操作，`app_config` 是一个 [`AppConfig`](../../ref/applications/index.md#django.apps.AppConfig) 实例，对应命令行上给出的某个应用标签。

**class LabelCommand**

一种管理命令，它接受命令行上的一个或多个任意参数（标签），并对每个标签执行某些操作。

子类不应实现 [`handle()`](#django.core.management.BaseCommand.handle)，而必须实现 [`handle_label()`](#django.core.management.LabelCommand.handle_label)，它会对每个标签调用一次。

**LabelCommand.label**

一个描述传给命令的任意参数的字符串。该字符串用于命令的用法文本和错误消息。默认为 `'label'`。

**LabelCommand.handle_label(*label*, ***options*)**

对 `label` 执行命令的操作，`label` 将是命令行上给出的字符串。

### 命令异常

**exception CommandError(*returncode=1*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/management/base.py#L23)**

表示执行管理命令时出现问题的异常类。

如果在从命令行控制台执行管理命令期间抛出此异常，它会被捕获并转换为格式良好的错误消息输出到适当的输出流（即 `stderr`）；因此，抛出此异常（附带对错误的合理描述）是表明命令执行过程中出了问题的最佳方式。它接受可选的 `returncode` 参数，用于自定义管理命令通过 [`sys.exit()`](https://docs.python.org/3/library/sys.html#sys.exit) 退出时的退出状态。

如果管理命令是通过 [`call_command()`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django.core.management.call_command) 从代码中调用的，那么需要时由你负责捕获该异常。
