---
source_url: https://docs.djangoproject.com/en/6.1/howto/custom-shell/
source_hash: sha256:ca8db25e7a992ffc4c10993ae93c37d20d3e06025a1c007e87ccbdab09c69689
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 如何自定义 `shell` 命令

Django 的 [`shell`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-shell) 是一个交互式 Python 环境，提供对模型和配置的访问，这对于测试代码、试验查询以及与应用程序数据交互都很有用。

自定义 [`shell`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-shell) 命令可以添加额外功能或预加载特定模块。为此，请创建一个新的管理命令，子类化 `django.core.management.commands.shell.Command` 并覆盖现有的 `shell` 管理命令。更多细节请参阅关于[覆盖命令](../custom-management-commands/index.md#overriding-commands)的指南。

## 自定义自动导入

要自定义 [`shell`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-shell) 管理命令的自动导入行为，请覆盖 `get_auto_imports()` 方法。该方法应返回一个序列，包含应用中可用对象或模块的导入路径。例如：

**polls/management/commands/shell.py**

```python
from django.core.management.commands import shell

class Command(shell.Command):
    def get_auto_imports(self):
        return super().get_auto_imports() + [
            "django.urls.reverse",
            "django.urls.resolve",
        ]
```

上述自定义把 [`resolve()`](https://docs.djangoproject.com/en/6.1/ref/urlresolvers/#django.urls.resolve) 和 [`reverse()`](https://docs.djangoproject.com/en/6.1/ref/urlresolvers/#django.urls.reverse) 添加到默认命名空间中，该命名空间已包含 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 中列出的应用的所有模型，以及默认导入的内容。这些对象在 `shell` 中可用，无需手动导入。

以 `verbosity=2` 运行这个自定义的 `shell` 命令会显示：

```console
13 objects imported automatically:

  from django.db import connection, reset_queries, models
  from django.conf import settings
  from django.contrib.admin.models import LogEntry
  from django.contrib.auth.models import Group, Permission, User
  from django.contrib.contenttypes.models import ContentType
  from django.contrib.sessions.models import Session
  from django.urls import resolve, reverse
  from django.utils import timezone
```

Django 6.0 中的变更：

添加了对常用工具（例如 `django.conf.settings`）的自动导入。

如果被覆盖的 `shell` 命令包含无法导入的路径，当 `verbosity` 设为 `1` 或更高时会显示这些错误。重复的导入会被自动处理。

请注意，可以在特定的 `shell` 会话中使用 [`--no-imports`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#cmdoption-shell-no-imports) 标志来禁用自动导入。要永久禁用自动导入，请覆盖 `get_auto_imports()` 使其返回 `None`：

```python
class Command(shell.Command):
    def get_auto_imports(self):
        return None
```
