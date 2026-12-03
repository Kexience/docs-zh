---
source_url: https://docs.djangoproject.com/en/6.1/topics/checks/
source_hash: sha256:c265c8dd7a85fd4a7c7d221c3e291b2a8dda00364e6c3735b236f13a4231b31e
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 系统检查框架

系统检查框架是一组用于校验 Django 项目的静态检查。它能发现常见问题，并为如何修复这些问题提供提示。这个框架是可扩展的，因此你可以轻松添加自己的检查。

检查可以通过 [`check`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-check) 命令显式触发。在大多数命令（包括 [`runserver`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-runserver) 和 [`migrate`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-migrate)）之前，检查会被隐式触发。出于性能考虑，部署时使用的 WSGI 栈不会运行检查。如果你需要在部署服务器上运行系统检查，请用 [`check`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-check) 显式触发它们。

严重错误会完全阻止 Django 命令（例如 [`runserver`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-runserver)）运行。轻微问题会被报告到控制台。如果你已检查过某个警告的原因并且乐意忽略它，可以在项目配置文件中用 [`SILENCED_SYSTEM_CHECKS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SILENCED_SYSTEM_CHECKS) 配置隐藏特定的警告。

Django 能抛出的所有检查的完整列表可以在[系统检查参考](https://docs.djangoproject.com/en/6.1/ref/checks/)中找到。

## 编写你自己的检查

这个框架很灵活，允许你编写执行所需任何类型检查的函数。下面是一个示例检查函数桩：

```python
from django.core.checks import Error, register

@register()
def example_check(app_configs, **kwargs):
    errors = []
    # ... your check logic here
    if check_failed:
        errors.append(
            Error(
                "an error",
                hint="A hint.",
                obj=checked_object,
                id="myapp.E001",
            )
        )
    return errors
```

检查函数*必须*接受一个 `app_configs` 参数；这个参数是需要检查的应用列表。如果为 `None`，检查必须对项目中*所有*已安装的应用运行。

检查会收到一个 `databases` 关键字参数。这是一个数据库别名的列表，其连接可能被用于检查数据库层面的配置。如果 `databases` 为 `None`，检查不得使用任何数据库连接。

`**kwargs` 参数是为了将来扩展而必需的。

### 消息

函数必须返回一个消息列表。如果检查没有发现任何问题，检查函数必须返回空列表。

检查方法抛出的警告和错误必须是 [`CheckMessage`](https://docs.djangoproject.com/en/6.1/ref/checks/#django.core.checks.CheckMessage) 的实例。[`CheckMessage`](https://docs.djangoproject.com/en/6.1/ref/checks/#django.core.checks.CheckMessage) 的实例封装了单个可报告的错误或警告。它还提供适用于该消息的上下文和提示，以及一个用于过滤目的的唯一标识符。

这个概念与[消息框架](https://docs.djangoproject.com/en/6.1/ref/contrib/messages/)或[日志框架](../logging/index.md)中的消息非常相似。消息会带有一个表示其严重程度的 `level` 标记。

还有一些快捷方式，让创建常见级别的消息更容易。使用这些类时你可以省略 `level` 参数，因为它由类名隐含。

- [`Debug`](https://docs.djangoproject.com/en/6.1/ref/checks/#django.core.checks.Debug)
- [`Info`](https://docs.djangoproject.com/en/6.1/ref/checks/#django.core.checks.Info)
- [`Warning`](https://docs.djangoproject.com/en/6.1/ref/checks/#django.core.checks.Warning)
- [`Error`](https://docs.djangoproject.com/en/6.1/ref/checks/#django.core.checks.Error)
- [`Critical`](https://docs.djangoproject.com/en/6.1/ref/checks/#django.core.checks.Critical)

### 注册并标记检查

最后，你的检查函数必须显式注册到系统检查注册表中。检查应该注册在一个在应用加载时会被加载的文件里；例如，在 [`AppConfig.ready()`](https://docs.djangoproject.com/en/6.1/ref/applications/#django.apps.AppConfig.ready) 方法中。

**register(**tags)(function*)**

你可以给 `register` 传任意多个标签，以便为检查打标签。给检查打标签很有用，因为它允许你只运行某一组检查。例如，要注册一个兼容性检查，你可以这样调用：

```python
from django.core.checks import register, Tags

@register(Tags.compatibility)
def my_check(app_configs, **kwargs):
    # ... perform compatibility checks and collect errors
    return errors
```

你可以注册只与生产环境配置文件相关的“部署检查”，像这样：

```python
@register(Tags.security, deploy=True)
def my_check(app_configs, **kwargs): ...
```

只有在使用 [`check --deploy`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#cmdoption-check-deploy) 选项时，这些检查才会运行。

你也可以把 `register` 当作函数而不是装饰器使用，方法是把一个可调用对象（通常是函数）作为第一个参数传给 `register`。

下面的代码与上面的代码等价：

```python
def my_check(app_configs, **kwargs): ...

register(my_check, Tags.security, deploy=True)
```

### 字段、约束、模型、管理器、模板引擎、任务和数据库检查

在某些情况下，你不需要注册检查函数——你可以搭上已有注册的便车。

字段、约束、模型、模型管理器、模板引擎、任务后端和数据库后端都实现了已经注册到检查框架的 `check()` 方法。如果你想添加额外的检查，可以扩展基类上的实现，执行任何需要的额外检查，并把消息追加到基类生成的消息里。建议把每项检查委托给单独的方法。

考虑一个例子：你正在实现一个名为 `RangedIntegerField` 的自定义字段。这个字段给 `IntegerField` 的构造函数添加了 `min` 和 `max` 参数。你可能想添加一项检查，确保用户提供的 min 值小于或等于 max 值。下面的代码片段展示了如何实现这项检查：

```python
from django.core import checks
from django.db import models

class RangedIntegerField(models.IntegerField):
    def __init__(self, min=None, max=None, **kwargs):
        super().__init__(**kwargs)
        self.min = min
        self.max = max

    def check(self, **kwargs):
        # Call the superclass
        errors = super().check(**kwargs)

        # Do some custom checks and add messages to `errors`:
        errors.extend(self._check_min_max_values(**kwargs))

        # Return all errors and warnings
        return errors

    def _check_min_max_values(self, **kwargs):
        if self.min is not None and self.max is not None and self.min > self.max:
            return [
                checks.Error(
                    "min greater than max.",
                    hint="Decrease min or increase max.",
                    obj=self,
                    id="myapp.E001",
                )
            ]
        # When no error, return an empty list
        return []
```

如果你想给模型管理器添加检查，可以在 [`Manager`](../db/managers/index.md#django.db.models.Manager) 的子类上采取同样的做法。

如果你想给模型类添加检查，做法*几乎*相同：唯一的区别是这项检查是类方法，而不是实例方法：

```python
class MyModel(models.Model):
    @classmethod
    def check(cls, **kwargs):
        errors = super().check(**kwargs)
        # ... your own checks ...
        return errors
```

Django 6.0 中的变化：

在旧版本中，约束没有实现 `check()` 方法。

### 编写测试

消息是可比较的。这让你可以轻松编写测试：

```python
from django.core.checks import Error

errors = checked_object.check()
expected_errors = [
    Error(
        "an error",
        hint="A hint.",
        obj=checked_object,
        id="myapp.E001",
    )
]
self.assertEqual(errors, expected_errors)
```

#### 编写集成测试

考虑到需要在应用加载时注册某些检查，检验它们在系统检查框架中的集成情况会很有用。这可以通过使用 [`call_command()`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django.core.management.call_command) 函数来实现。

例如，下面这个测试演示了 [`SITE_ID`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SITE_ID) 配置必须是整数，这是一个来自 sites 框架的内置[检查](https://docs.djangoproject.com/en/6.1/ref/checks/#sites-system-checks)：

```python
from django.core.management import call_command
from django.core.management.base import SystemCheckError
from django.test import SimpleTestCase, modify_settings, override_settings

class SystemCheckIntegrationTest(SimpleTestCase):
    @override_settings(SITE_ID="non_integer")
    @modify_settings(INSTALLED_APPS={"prepend": "django.contrib.sites"})
    def test_non_integer_site_id(self):
        message = "(sites.E101) The SITE_ID setting must be an integer."
        with self.assertRaisesMessage(SystemCheckError, message):
            call_command("check")
```

考虑下面这项检查：如果名为 `ENABLE_ANALYTICS` 的自定义配置没有被设为 `True`，它在部署时会发出警告：

```python
from django.conf import settings
from django.core.checks import Warning, register

@register("myapp", deploy=True)
def check_enable_analytics_is_true_on_deploy(app_configs, **kwargs):
    errors = []
    if getattr(settings, "ENABLE_ANALYTICS", None) is not True:
        errors.append(
            Warning(
                "The ENABLE_ANALYTICS setting should be set to True in deployment.",
                id="myapp.W001",
            )
        )
    return errors
```

鉴于这项检查不会抛出 `SystemCheckError`，可以这样断言 `stderr` 输出中存在该警告消息：

```python
from io import StringIO

from django.core.management import call_command
from django.test import SimpleTestCase, override_settings

class EnableAnalyticsDeploymentCheckTest(SimpleTestCase):
    @override_settings(ENABLE_ANALYTICS=None)
    def test_when_set_to_none(self):
        stderr = StringIO()
        call_command("check", "-t", "myapp", "--deploy", stderr=stderr)
        message = (
            "(myapp.W001) The ENABLE_ANALYTICS setting should be set "
            "to True in deployment."
        )
        self.assertIn(message, stderr.getvalue())
```
