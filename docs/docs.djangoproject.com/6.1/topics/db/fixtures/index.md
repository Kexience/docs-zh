---
source_url: https://docs.djangoproject.com/en/6.1/topics/db/fixtures/
source_hash: sha256:bf7fd3631ab70d7244087f22fb89bb4a1bae894c571af85b27b0243b92297c91
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 夹具

*夹具*（fixture）是一组文件的集合，其中包含数据库的序列化内容。每个夹具都有唯一的名称，而构成该夹具的文件可以分布在多个应用中的多个目录里。

> **另请参见**
>
> - [如何为模型提供初始数据](https://docs.djangoproject.com/en/6.1/howto/initial-data/)

## 如何生成夹具

夹具可以由 [`manage.py dumpdata`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-dumpdata) 生成。也可以直接使用[序列化工具](../../serialization/index.md)生成自定义夹具，甚至手写。

## 如何使用夹具

夹具可用于为[测试](../../testing/tools/index.md#topics-testing-fixtures)预填数据库数据：

```python
class MyTestCase(TestCase):
    fixtures = ["fixture-label"]
```

或者使用 [`loaddata`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-loaddata) 命令提供一些[初始数据](https://docs.djangoproject.com/en/6.1/howto/initial-data/#initial-data-via-fixtures)：

```bash
django-admin loaddata <fixture label>
```

## 夹具是如何被发现的

Django 会在以下位置搜索夹具：

1. 每个已安装应用的 `fixtures` 目录中
2. [`FIXTURE_DIRS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-FIXTURE_DIRS) 配置列出的任何目录中
3. 夹具所指定的字面路径中

Django 会加载它在这些位置找到的、与给定夹具名匹配的所有夹具。如果指定的夹具带有文件扩展名，则只会加载该类型的夹具。例如：

```bash
django-admin loaddata mydata.json
```

只会加载名为 `mydata` 的 JSON 夹具。夹具扩展名必须与[序列化器](../../serialization/index.md#serialization-formats)的注册名相对应（例如 `json` 或 `xml`）。

如果省略扩展名，Django 会在所有可用的夹具类型中搜索匹配的夹具。例如：

```bash
django-admin loaddata mydata
```

会查找名为 `mydata` 的任何类型的夹具。如果某个夹具目录中包含 `mydata.json`，该夹具将作为 JSON 夹具加载。

指定的夹具名可以包含目录部分。这些目录会被纳入搜索路径。例如：

```bash
django-admin loaddata foo/bar/mydata.json
```

会为每个已安装应用搜索 `<app_label>/fixtures/foo/bar/mydata.json`，为 [`FIXTURE_DIRS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-FIXTURE_DIRS) 中的每个目录搜索 `<dirname>/foo/bar/mydata.json`，以及字面路径 `foo/bar/mydata.json`。

### 夹具加载顺序

在同一次调用中可以指定多个夹具。例如：

```bash
django-admin loaddata mammals birds insects
```

或者在测试用例类中：

```python
class AnimalTestCase(TestCase):
    fixtures = ["mammals", "birds", "insects"]
```

夹具的加载顺序遵循它们被列出的顺序，无论是使用管理命令时，还是像上面那样在测试用例类中列出时都是如此。

在这些例子中，首先会加载所有应用中名为 `mammals` 的所有夹具（按照应用在 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 中定义的顺序）。随后加载所有 `birds` 夹具，接着加载所有 `insects` 夹具。

请注意，如果数据库后端支持行级约束，这些约束将在事务结束时才被检查。如果数据库配置不支持延迟约束检查，跨夹具的任何关系都可能导致加载错误（示例参见 [MySQL](https://dev.mysql.com/doc/refman/en/constraint-foreign-key.html) 文档）。

## 夹具是如何保存到数据库的

处理夹具文件时，数据按原样保存到数据库。模型定义的 [`save()`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model.save) 方法不会被调用，并且任何 [`pre_save`](https://docs.djangoproject.com/en/6.1/ref/signals/#django.db.models.signals.pre_save)、[`post_save`](https://docs.djangoproject.com/en/6.1/ref/signals/#django.db.models.signals.post_save) 或 [`m2m_changed`](https://docs.djangoproject.com/en/6.1/ref/signals/#django.db.models.signals.m2m_changed) 信号都会以 `raw=True` 被调用，因为这些实例只包含模型本地的属性。例如，你可能想禁用某些处理器，它们会访问在夹具加载期间并不存在的关联字段，否则就会引发异常：

```python
from django.db.models.signals import post_save
from .models import MyModel

def my_handler(**kwargs):
    # disable the handler during fixture loading
    if kwargs["raw"]:
        return
    ...

post_save.connect(my_handler, sender=MyModel)
```

你也可以编写一个装饰器来封装这一逻辑：

```python
from functools import wraps

def disable_for_loaddata(signal_handler):
    """
    Decorator that turns off signal handlers when loading fixture data.
    """

    @wraps(signal_handler)
    def wrapper(*args, **kwargs):
        if kwargs["raw"]:
            return
        signal_handler(*args, **kwargs)

    return wrapper

@disable_for_loaddata
def my_handler(**kwargs): ...
```

只需注意，这一逻辑会在夹具被反序列化时禁用信号，而不只是在 [`loaddata`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-loaddata) 期间。

在 Django 6.1 中变更：

为 `m2m_changed` 信号新增了 `raw` 参数。

## 压缩的夹具

夹具可以采用 `zip`、`gz`、`bz2`、`lzma` 或 `xz` 格式压缩。例如：

```bash
django-admin loaddata mydata.json
```

会查找 `mydata.json`、`mydata.json.zip`、`mydata.json.gz`、`mydata.json.bz2`、`mydata.json.lzma` 或 `mydata.json.xz` 中的任意一个。使用压缩档案中包含的第一个文件。

请注意，如果发现了两个名称相同但类型不同的夹具（例如在同一夹具目录中找到 `mydata.json` 和 `mydata.xml.gz`），夹具安装将被中止，并且在调用 [`loaddata`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-loaddata) 时已安装的所有数据都会从数据库中移除。

> **使用 MyISAM 的 MySQL 与夹具**
>
> MySQL 的 MyISAM 存储引擎不支持事务或约束，因此如果你使用 MyISAM，就不会对夹具数据进行校验，并且在发现多个事务文件时也不会回滚。

## 特定于数据库的夹具

如果你处于多数据库环境中，可能有些夹具数据只想加载到某个数据库，而不加载到另一个。在这种情况下，你可以把数据库标识符加进夹具名中。

例如，如果你的 [`DATABASES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASES) 配置定义了一个 `users` 数据库，就把夹具命名为 `mydata.users.json` 或 `mydata.users.json.gz`，这样只有当你指定要把数据加载到 `users` 数据库时，该夹具才会被加载。
