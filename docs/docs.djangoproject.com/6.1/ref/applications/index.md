---
source_url: https://docs.djangoproject.com/en/6.1/ref/applications/
source_hash: sha256:fb4f280acb70b6c7c01fa17df4dfdcdf14f275408e1fad04b528f33b8543ba50
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 应用

Django 包含一个已安装应用的注册表，它存储配置并提供内省功能。它还维护一份可用的[模型](../../topics/db/models/index.md)列表。

这个注册表称为 [`apps`](#django.apps.apps)，可在 [`django.apps`](#module-django.apps) 中使用：

```pycon
>>> from django.apps import apps
>>> apps.get_app_config("admin").verbose_name
'Administration'
```

## 项目与应用

术语 **project**（项目）描述一个 Django Web 应用。项目的 Python 包主要由一个配置模块定义，但通常还包含其他内容。例如，运行 `django-admin startproject mysite` 时，你会得到一个 `mysite` 项目目录，其中包含一个 `mysite` Python 包，里面有 `settings.py`、`urls.py`、`asgi.py` 和 `wsgi.py`。项目包通常还会扩展出 fixture、CSS 和模板等内容，这些并不绑定到某个特定应用。

**项目根目录**（即包含 `manage.py` 的那个目录）通常是项目中所有未单独安装的应用的容器。

术语 **application**（应用）描述一个提供某组功能的 Python 包。应用可以[在各项目间复用](../../intro/reusable-apps/index.md)。

应用包含模型、视图、模板、模板标签、静态文件、URL、中间件等的某种组合。它们通常通过 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 配置接入项目，也可选地通过其他机制接入，例如 URLconf、[`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 配置或模板继承。

有一点很重要：Django 应用是一组与框架各个部分交互的代码。并不存在所谓的 `Application` 对象。不过，有几个地方 Django 需要与已安装的应用交互，主要用于配置以及内省。这就是应用注册表为每个已安装应用在 [`AppConfig`](#django.apps.AppConfig) 实例中维护元数据的原因。

并没有限制说项目包不能被同时视为应用并拥有模型等（这需要把它加入 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS)）。

## 配置应用

要配置一个应用，在应用内创建 `apps.py` 模块，然后在其中定义 [`AppConfig`](#django.apps.AppConfig) 的子类。

当 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 包含指向某个应用模块的点分路径时，默认情况下，如果 Django 在 `apps.py` 子模块中恰好找到一个 [`AppConfig`](#django.apps.AppConfig) 子类，它就会为应用使用该配置。可以通过把 [`AppConfig.default`](#django.apps.AppConfig.default) 设为 `False` 来禁用此行为。

如果 `apps.py` 模块包含多个 [`AppConfig`](#django.apps.AppConfig) 子类，Django 会查找唯一一个 [`AppConfig.default`](#django.apps.AppConfig.default) 为 `True` 的子类。

如果找不到任何 [`AppConfig`](#django.apps.AppConfig) 子类，则使用基类 [`AppConfig`](#django.apps.AppConfig)。

另一种方式是，[`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 可以包含指向配置类的点分路径，以显式指定配置：

```python
INSTALLED_APPS = [
    ...,
    "polls.apps.PollsAppConfig",
    ...,
]
```

### 面向应用作者

如果你正在创建一个名为 “Rock ’n’ roll” 的可插拔应用，下面演示如何为管理后台提供一个合适的名称：

```python
# rock_n_roll/apps.py

from django.apps import AppConfig

class RockNRollConfig(AppConfig):
    name = "rock_n_roll"
    verbose_name = "Rock ’n’ roll"
```

当 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 包含 `'rock_n_roll'` 时，`RockNRollConfig` 会被自动加载。如果需要阻止这种行为，在类定义中把 [`default`](#django.apps.AppConfig.default) 设为 `False`。

你可以提供多个行为不同的 [`AppConfig`](#django.apps.AppConfig) 子类。要告诉 Django 默认使用哪一个，在其定义中把 [`default`](#django.apps.AppConfig.default) 设为 `True`。如果你的用户想选一个非默认配置，他们必须在自己的 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 配置中把 `'rock_n_roll'` 替换为指向那个具体类的点分路径。

[`AppConfig.name`](#django.apps.AppConfig.name) 属性告诉 Django 该配置适用于哪个应用。你可以定义 [`AppConfig`](#django.apps.AppConfig) API 参考中记录的任何其他属性。

[`AppConfig`](#django.apps.AppConfig) 子类可以定义在任何地方。`apps.py` 约定只是让 Django 在 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 包含指向应用模块的路径（而不是指向配置类的路径）时能够自动加载它们。

> **注意**
>
> 如果你的代码在应用的 `__init__.py` 中导入应用注册表，名称 `apps` 会与 `apps` 子模块冲突。最佳实践是把这段代码移到某个子模块中再导入。一个变通办法是以不同的名称导入注册表：
>
> ```python
> from django.apps import apps as django_apps
> ```

### 面向应用使用者

如果你在一个名为 `anthology` 的项目中使用 “Rock ’n’ roll”，但希望它显示为 “Jazz Manouche”，你可以提供自己的配置：

```python
# anthology/apps.py

from rock_n_roll.apps import RockNRollConfig

class JazzManoucheConfig(RockNRollConfig):
    verbose_name = "Jazz Manouche"

# anthology/settings.py

INSTALLED_APPS = [
    "anthology.apps.JazzManoucheConfig",
    # ...
]
```

这个示例展示了位于名为 `apps.py` 的子模块中的项目专属配置类。这是一种约定，不是要求。[`AppConfig`](#django.apps.AppConfig) 子类可以定义在任何地方。

在这种情况下，[`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 必须包含指向配置类的点分路径，因为它位于某个应用之外，因而无法被自动检测到。

## 应用配置

**class AppConfig[[source]](https://github.com/django/django/blob/stable/6.1.x/django/apps/config.py#L13)**

应用配置对象存储某个应用的元数据。有些属性可以在 [`AppConfig`](#django.apps.AppConfig) 子类中配置。另一些由 Django 设置且为只读。

### 可配置属性

**AppConfig.name**

应用的完整 Python 路径，例如 `'django.contrib.admin'`。

该属性定义配置适用于哪个应用。它必须在所有 [`AppConfig`](#django.apps.AppConfig) 子类中设置。

它在整个 Django 项目中必须唯一。

**AppConfig.label**

应用的短名称，例如 `'admin'`

当两个应用的 label 冲突时，该属性允许为应用重新指定 label。它默认为 `name` 的最后一部分。它应当是合法的 Python 标识符。

它在整个 Django 项目中必须唯一。

> **警告**
>
> 在某应用已应用迁移之后再修改该属性，会导致项目出现破坏性变更；对于可复用应用，则会导致该应用的任何既有安装出现破坏性变更。这是因为在依赖列表中引用某个应用时，`AppConfig.label` 会被用于数据库表和迁移文件。

**AppConfig.verbose_name**

应用的人类可读名称，例如 “Administration”。

该属性默认为 `label.title()`。

**AppConfig.path**

应用目录的文件系统路径，例如 `'/usr/lib/pythonX.Y/dist-packages/django/contrib/admin'`。

大多数情况下 Django 能自动检测并设置它，但你也可以在 [`AppConfig`](#django.apps.AppConfig) 子类上以类属性形式显式覆盖。少数情况下这是必需的；例如当应用包是带有多个路径的[命名空间包](#namespace-package)时。

**AppConfig.default**

将该属性设为 `False`，可阻止 Django 自动选择某个配置类。当 `apps.py` 只定义了一个 [`AppConfig`](#django.apps.AppConfig) 子类，但你不希望 Django 默认使用它时，这很有用。

将该属性设为 `True`，可告诉 Django 自动选择某个配置类。当 `apps.py` 定义了多个 [`AppConfig`](#django.apps.AppConfig) 子类，而你希望 Django 默认使用其中之一时，这很有用。

默认情况下，该属性不会被设置。

**AppConfig.default_auto_field[[source]](https://github.com/django/django/blob/stable/6.1.x/django/apps/config.py#L62)**

添加到该应用内模型上的隐式主键类型。

定义了模型的可复用应用**必须**设置该属性，以确保应用中包含的迁移与模型一致。否则，当用户使用不同的 [`DEFAULT_AUTO_FIELD`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEFAULT_AUTO_FIELD) 运行 [`makemigrations`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-makemigrations) 时，会为该应用生成迁移，这可能与该应用日后发布的迁移冲突。

例如，要继续使用 [`AutoField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.AutoField)：

```python
default_auto_field = "django.db.models.AutoField"
```

默认情况下，该值为 [`DEFAULT_AUTO_FIELD`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEFAULT_AUTO_FIELD) 的值。

### 只读属性

**AppConfig.module**

应用的根模块，例如 `<module 'django.contrib.admin' from
'django/contrib/admin/__init__.py'>`。

**AppConfig.models_module**

包含模型的模块，例如 `<module 'django.contrib.admin.models'
from 'django/contrib/admin/models.py'>`。

如果应用不包含 `models` 模块，它可能是 `None`。注意，诸如 [`pre_migrate`](https://docs.djangoproject.com/en/6.1/ref/signals/#django.db.models.signals.pre_migrate) 和 [`post_migrate`](https://docs.djangoproject.com/en/6.1/ref/signals/#django.db.models.signals.post_migrate) 这类数据库相关信号，只会为拥有 `models` 模块的应用发出。

### 方法

**AppConfig.get_models(*include_auto_created=False*, *include_swapped=False*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/apps/config.py#L241)**

返回该应用的 [`Model`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model) 类的可迭代对象。

要求应用注册表已完全填充。

**AppConfig.get_model(*model_name*, *require_ready=True*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/apps/config.py#L224)**

返回具有给定 `model_name` 的 [`Model`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model)。`model_name` 不区分大小写。

如果该应用中不存在这样的模型，则抛出 [`LookupError`](https://docs.python.org/3/builtins/exceptions.html#LookupError)。

除非把 `require_ready` 参数设为 `False`，否则要求应用注册表已完全填充。`require_ready` 的行为与 [`apps.get_model()`](#django.apps.apps.get_model) 中完全一致。

**AppConfig.ready()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/apps/config.py#L271)**

子类可以重写该方法来执行初始化任务，例如注册信号。它会在注册表完全填充后立即被调用。

虽然你无法在定义 [`AppConfig`](#django.apps.AppConfig) 类的模块层级导入模型，但可以在 `ready()` 中导入它们，使用 `import` 语句或 [`get_model()`](#django.apps.AppConfig.get_model) 皆可。

如果你在注册[模型信号](https://docs.djangoproject.com/en/6.1/ref/signals/#module-django.db.models.signals)，可以用发送者的字符串 label 来引用它，而不必使用模型类本身。

示例：

```python
from django.apps import AppConfig
from django.db.models.signals import pre_save

class RockNRollConfig(AppConfig):
    # ...

    def ready(self):
        # importing model classes
        from .models import MyModel  # or...

        MyModel = self.get_model("MyModel")

        # registering signals with the model's string label
        pre_save.connect(receiver, sender="app_label.MyModel")
```

> **警告**
>
> 虽然如上所述可以访问模型类，但请避免在 [`ready()`](#django.apps.AppConfig.ready) 实现中与数据库交互。这包括执行查询的模型方法（[`save()`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model.save)、[`delete()`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model.delete)、管理器方法等），也包括通过 `django.db.connection` 执行的原始 SQL 查询。你的 [`ready()`](#django.apps.AppConfig.ready) 方法会在每次启动管理命令时运行。例如，尽管测试数据库配置与生产配置是分开的，`manage.py test` 仍会对你的**生产**数据库执行一些查询！

> **注意**
>
> 在通常的初始化过程中，`ready` 方法只会被 Django 调用一次。但在某些边缘情况下，特别是那些摆弄已安装应用的测试中，`ready` 可能被调用多次。这种情况下，要么编写幂等方法，要么在你的 `AppConfig` 类上加一个标志，以防止重复运行那些应当只执行一次的代码。

### 作为应用的命名空间包

没有 `__init__.py` 文件的 Python 包被称为“命名空间包”，它们可能分布在 `sys.path` 上不同位置的多个目录中（参见 [**PEP 420**](https://peps.python.org/pep-0420/)）。

Django 应用需要一个单一的基础文件系统路径，Django 会在该路径下（取决于配置）搜索模板、静态资源等。因此，命名空间包只有在满足以下条件之一时才能作为 Django 应用：

1. 该命名空间包实际上只有一个位置（即没有分散在多个目录中）。
2. 用于配置该应用的 [`AppConfig`](#django.apps.AppConfig) 类拥有 [`path`](#django.apps.AppConfig.path) 类属性，它是 Django 将用作该应用单一基础路径的绝对目录路径。

如果这两个条件都不满足，Django 会抛出 [`ImproperlyConfigured`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.core.exceptions.ImproperlyConfigured)。

## 应用注册表

**apps**

应用注册表提供以下公开 API。未在下面列出的方法被视为私有，可能在不通知的情况下变更。

**apps.ready**

布尔属性，在注册表完全填充且所有 [`AppConfig.ready()`](#django.apps.AppConfig.ready) 方法都已被调用后设为 `True`。

**apps.get_app_configs()**

返回 [`AppConfig`](#django.apps.AppConfig) 实例的可迭代对象。

**apps.get_app_config(*app_label*)**

返回具有给定 `app_label` 的应用的 [`AppConfig`](#django.apps.AppConfig)。如果不存在这样的应用，则抛出 [`LookupError`](https://docs.python.org/3/builtins/exceptions.html#LookupError)。

**apps.is_installed(*app_name*)**

检查注册表中是否存在具有给定名称的应用。`app_name` 是应用的完整名称，例如 `'django.contrib.admin'`。

**apps.get_model(*app_label*, *model_name*, *require_ready=True*)**

返回具有给定 `app_label` 和 `model_name` 的 [`Model`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model)。作为快捷方式，该方法也接受形如 `app_label.model_name` 的单个参数。`model_name` 不区分大小写。

如果不存在这样的应用或模型，则抛出 [`LookupError`](https://docs.python.org/3/builtins/exceptions.html#LookupError)。当以单个参数调用且该参数不恰好包含一个点时，抛出 [`ValueError`](https://docs.python.org/3/builtins/exceptions.html#ValueError)。

除非把 `require_ready` 参数设为 `False`，否则要求应用注册表已完全填充。

把 `require_ready` 设为 `False`，可以在[应用注册表正在填充时](#app-loading-process)查找模型，具体来说是在导入模型的第二阶段。此时 `get_model()` 的效果与导入模型相同。主要用例是用配置来配置模型类，例如 [`AUTH_USER_MODEL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-AUTH_USER_MODEL)。

当 `require_ready` 为 `False` 时，`get_model()` 返回的模型类在应用注册表完全填充之前可能无法完全正常工作（例如反向访问器可能缺失）。因此，只要可能，最好让 `require_ready` 保持默认值 `True`。

## 初始化过程

### 应用如何被加载

当 Django 启动时，[`django.setup()`](#django.setup) 负责填充应用注册表。

**setup(*set_prefix=True*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/__init__.py#L8)**

通过以下步骤配置 Django：

- 加载配置。
- 设置日志。
- 如果 `set_prefix` 为 True，则把 URL 解析器的脚本前缀设为 [`FORCE_SCRIPT_NAME`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-FORCE_SCRIPT_NAME)（若已定义），否则设为 `/`。
- 初始化应用注册表。

该函数会在以下情况下被自动调用：

- 通过 Django 的 ASGI 或 WSGI 支持运行 HTTP 服务器时。
- 调用管理命令时。

在其他情况下必须显式调用它，例如在普通的 Python 脚本中。

应用注册表分三个阶段初始化。每个阶段中，Django 都按 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 的顺序处理所有应用。

1. 首先，Django 导入 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 中的每一项。

   如果它是应用配置类，Django 导入该应用的根包，根包由它的 [`name`](#django.apps.AppConfig.name) 属性定义。如果它是 Python 包，Django 会在 `apps.py` 子模块中查找应用配置，如果找不到，则创建一个默认的应用配置。

   *在这一阶段，你的代码不应导入任何模型！*

   换句话说，应用的根包以及定义应用配置类的模块都不应导入任何模型，哪怕是间接导入也不行。

   严格来说，Django 允许在应用配置加载后导入模型。但是，为了避免对 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 的顺序施加不必要的约束，强烈建议在这一阶段不要导入任何模型。

   这一阶段完成后，诸如 [`get_app_config()`](#django.apps.apps.get_app_config) 这类操作应用配置的 API 就可以使用了。
2. 接着，Django 尝试导入每个应用的 `models` 子模块（如果存在的话）。

   你必须在应用的 `models.py` 或 `models/__init__.py` 中定义或导入所有模型。否则，此时应用注册表可能尚未完全填充，这可能导致 ORM 无法正常工作。

   这一阶段完成后，诸如 [`get_model()`](#django.apps.apps.get_model) 这类操作模型的 API 就可以使用了。
3. 最后，Django 运行每个应用配置的 [`ready()`](#django.apps.AppConfig.ready) 方法。

### 疑难排查

以下是初始化期间可能遇到的常见问题：

- [`AppRegistryNotReady`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.core.exceptions.AppRegistryNotReady)：当导入应用配置或模型模块时触发了依赖应用注册表的代码，就会出现该问题。

  例如，[`gettext()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.translation.gettext) 使用应用注册表来查找应用中的翻译目录。要在导入时翻译，你需要改用 [`gettext_lazy()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.translation.gettext_lazy)。（使用 [`gettext()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.translation.gettext) 会是个 bug，因为那样翻译会在导入时发生，而不是在每次请求时根据当前激活的语言发生。）

  在模型模块中于导入时用 ORM 执行数据库查询也会触发该异常。在所有模型都可用之前，ORM 无法正常工作。

  如果你在独立的 Python 脚本中忘记调用 [`django.setup()`](#django.setup)，也会出现该异常。
- `ImportError: cannot import name ...` 当导入顺序最终形成环路时，就会出现该问题。

  为消除这类问题，你应当尽量减少模型模块之间的依赖，并在导入时尽可能少做事。为避免在导入时执行代码，你可以把它移到函数中并缓存结果。代码会在你第一次需要其结果时执行。这个概念称为“延迟求值”。
- `django.contrib.admin` 会自动对已安装应用中的 `admin` 模块执行自动发现。要阻止这一点，把 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 中的 `'django.contrib.admin'` 改为 `'django.contrib.admin.apps.SimpleAdminConfig'`。
- `RuntimeWarning: Accessing the database during app initialization is
  discouraged.` 该警告会在应用就绪之前执行数据库查询时触发，例如在模块导入期间或在 [`AppConfig.ready()`](#django.apps.AppConfig.ready) 方法中。这类过早的数据库查询不受提倡，因为它们会在每次启动管理命令时运行，从而拖慢项目启动、可能缓存过期的数据，甚至在有待执行的迁移时直接失败。

  例如，一个常见错误是通过数据库查询来填充表单字段的选项：

  ```python
  class LocationForm(forms.Form):
      country = forms.ChoiceField(choices=[c.name for c in Country.objects.all()])
  ```

  在上面的示例中，`Country.objects.all()` 的查询在模块导入期间执行，因为对该 `QuerySet` 进行了迭代。要避免该警告，该表单可以改用 [`ModelChoiceField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.ModelChoiceField)：

  ```python
  class LocationForm(forms.Form):
      country = forms.ModelChoiceField(queryset=Country.objects.all())
  ```

  为了更容易找出触发该警告的代码，你可以让 Python [把警告当作错误处理](https://docs.python.org/3/library/warnings.html#warning-filter)以显示堆栈跟踪，例如使用 `python -Werror manage.py shell`。
