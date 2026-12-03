---
source_url: https://docs.djangoproject.com/en/6.1/internals/contributing/writing-code/coding-style/
source_hash: sha256:c5729ecee27d21b0d9e8541915526291bc826a807d3adcc3e15e79222a4ceef4
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 编码风格

在为 Django 贡献代码时，请遵循以下编码规范。

## pre-commit 检查

[pre-commit](https://pre-commit.com) 是一个管理 pre-commit 钩子的框架。这些钩子有助于在提交代码供审查之前发现简单的问题。在代码审查前检查这些问题，可以让审查者专注于改动本身，同时也有助于减少 CI 的运行次数。

要使用该工具，请先安装 `pre-commit`，然后安装 git 钩子：

**Linux/macOS**

```console
$ python -m pip install pre-commit
$ pre-commit install
```

**Windows**

```text
...\> py -m pip install pre-commit
...\> pre-commit install
```

首次提交时 `pre-commit` 会安装钩子，这些钩子安装在各自独立的环境中，首次运行时安装需要一点时间。后续检查会快得多。如果发现错误，会显示相应的错误信息。如果错误来自 `black` 或 `isort`，该工具会直接帮你修复。请检查这些改动，如果满意就重新暂存以供提交。

## Python 风格

- 所有文件都应使用 [black](https://pypi.org/project/black/) 自动格式化工具进行格式化。如果配置了 `pre-commit`，它会运行该工具。
- 项目仓库包含一个 `.editorconfig` 文件。我们建议使用支持 [EditorConfig](https://editorconfig.org/) 的文本编辑器，以避免缩进和空白方面的问题。Python 文件使用 4 个空格缩进，HTML 文件使用 2 个空格。
- 除非另有说明，遵循 [**PEP 8**](https://peps.python.org/pep-0008/)。

  使用 [flake8](https://pypi.org/project/flake8/) 检查这方面的问题。请注意，我们的 `.flake8` 文件排除了一些我们并不视为严重违规的错误。记住 [**PEP 8**](https://peps.python.org/pep-0008/) 只是指南，因此把尊重周围代码的风格作为首要目标。

  对 [**PEP 8**](https://peps.python.org/pep-0008/) 的一处例外是我们关于行长度的规则。我们允许代码最长 88 个字符，因为这是 `black` 使用的行长。文档、注释和 docstring 应在 79 个字符处折行。运行 `flake8` 时会检查这些限制。
- 字符串变量插值可以酌情使用 [%-格式化](https://docs.python.org/3/builtins/stdtypes.html#old-string-formatting)、[f-string](https://docs.python.org/3/reference/lexical_analysis.html#f-strings) 或 [`str.format()`](https://docs.python.org/3/builtins/stdtypes.html#str.format)，目标是尽可能提高代码可读性。

  可读性的最终判断由合并者（Merger）自行决定。作为指导，f-string 应只使用简单的变量和属性访问，更复杂的情况先赋值给局部变量：

  ```python
  # Allowed
  f"hello {user}"
  f"hello {user.name}"
  f"hello {self.user.name}"

  # Disallowed
  f"hello {get_user()}"
  f"you are {user.age * 365.25} days old"

  # Allowed with local variable assignment
  user = get_user()
  f"hello {user}"
  user_days_old = user.age * 365.25
  f"you are {user_days_old} days old"
  ```

  f-string 不应用于任何可能需要翻译的字符串，包括错误信息和日志信息。一般来说 `format()` 更冗长，因此更推荐其他格式化方法。

  不要浪费时间对现有代码做无关的重构来调整格式化方法。
- 避免在注释中使用“我们”，例如写“遍历”而不是“我们遍历”。
- 变量、函数和方法名使用下划线，而不是驼峰式命名（即 `poll.get_unique_voters()`，而不是 `poll.getUniqueVoters()`）。
- 类名（或返回类的工厂函数）使用 `InitialCaps`。
- 在 docstring 中，遵循现有 docstring 的风格以及 [**PEP 257**](https://peps.python.org/pep-0257/)。
- 在测试中，使用 [`assertRaisesMessage()`](../../../../topics/testing/tools/index.md#django.test.SimpleTestCase.assertRaisesMessage) 和 [`assertWarnsMessage()`](../../../../topics/testing/tools/index.md#django.test.SimpleTestCase.assertWarnsMessage)，而不是 [`assertRaises()`](https://docs.python.org/3/library/unittest.html#unittest.TestCase.assertRaises) 和 [`assertWarns()`](https://docs.python.org/3/library/unittest.html#unittest.TestCase.assertWarns)，这样你可以检查异常或警告信息。只有在需要正则表达式匹配时才使用 [`assertRaisesRegex()`](https://docs.python.org/3/library/unittest.html#unittest.TestCase.assertRaisesRegex) 和 [`assertWarnsRegex()`](https://docs.python.org/3/library/unittest.html#unittest.TestCase.assertWarnsRegex)。

  测试布尔值时应使用 [`assertIs(…, True/False)`](https://docs.python.org/3/library/unittest.html#unittest.TestCase.assertIs)，而不是 [`assertTrue()`](https://docs.python.org/3/library/unittest.html#unittest.TestCase.assertTrue) 和 [`assertFalse()`](https://docs.python.org/3/library/unittest.html#unittest.TestCase.assertFalse)，这样你可以检查实际的布尔值，而不是表达式的真假性。
- 在测试的 docstring 中，说明每个测试所展示的预期行为。不要加入“测试了”“确保”之类的开场白。

  把工单引用留给那些晦涩的问题，即工单中有额外细节、无法在 docstring 或注释中轻易描述的情况。像下面这样在句子末尾包含工单编号：

  ```python
  def test_foo():
      """
      A test docstring looks like this (#123456).
      """
      ...
  ```
- 在适用的情况下，使用符合 [**PEP 448**](https://peps.python.org/pep-0448/) 的解包泛化写法，例如合并映射（`{**x, **y}`）或序列（`[*a, *b]`）。这能提高性能、可读性和可维护性，同时减少错误。

## 导入

- 使用 [isort](https://pypi.org/project/isort/) 按照下面的准则自动排序导入。

  快速开始：

  **Linux/macOS**

  ```console
  $ python -m pip install "isort >= 7.0.0"
  $ isort .
  ```

  **Windows**

  ```text
  ...\> py -m pip install "isort >= 7.0.0"
  ...\> isort .
  ```

  这会从你当前所在的目录递归运行 `isort`，修改任何不符合准则的文件。如果你需要让导入顺序异常（例如为了避免循环导入），可以使用这样的注释：

  ```python
  import module  # isort:skip
  ```
- 把导入分为以下几组：future、标准库、第三方库、其他 Django 组件、本地 Django 组件、try/except 块。每组内按完整模块名的字母顺序排序。在每一节中，把所有 `import module` 语句放在 `from module import objects` 之前。其他 Django 组件使用绝对导入，本地组件使用单点相对导入（`from .foo import Bar`）。避免多点相对导入。
- 在每一行中，按字母顺序排列各项，大写项排在前面，小写项排在后面。
- 使用圆括号折行，续行缩进 4 个空格。在最后一个导入后加上尾随逗号，并把右括号单独放在一行。

  在最后一个导入与任何模块级代码之间使用一个空行，在第一个函数或类上方使用两个空行。

  例如（注释仅用于说明）：

  **django/contrib/admin/example.py**

  ```python
  # future
  from __future__ import annotations

  # standard library
  import json
  from itertools import chain

  # third-party
  import bcrypt

  # Django
  from django.http import Http404
  from django.http.response import (
      Http404,
      HttpResponse,
      HttpResponseNotAllowed,
      StreamingHttpResponse,
      cookie,
  )

  # local Django
  from .models import LogEntry

  # try/except
  try:
      import yaml
  except ImportError:
      yaml = None

  CONSTANT = "foo"

  class Example: ...
  ```
- 尽可能使用便捷导入。例如，这样写

  ```python
  from django.views import View
  ```

  而不是：

  ```python
  from django.views.generic.base import View
  ```

## 模板风格

在 Django 模板代码中遵循以下规则。

- `{% extends %}` 应是第一个非注释行。

  这样做：

  ```html+django
  {% extends "base.html" %}

  {% block content %}
    <h1 class="font-semibold text-xl">
      {{ pages.title }}
    </h1>
  {% endblock content %}
  ```

  或者这样：

  ```html+django
  {# This is a comment #}
  {% extends "base.html" %}

  {% block content %}
    <h1 class="font-semibold text-xl">
      {{ pages.title }}
    </h1>
  {% endblock content %}
  ```

  不要这样做：

  ```html+django
  {% load i18n %}
  {% extends "base.html" %}

  {% block content %}
    <h1 class="font-semibold text-xl">
      {{ pages.title }}
    </h1>
  {% endblock content %}
  ```
- 在 `{{`、变量内容和 `}}` 之间各放一个空格。

  这样做：

  ```html+django
  {{ user }}
  ```

  不要这样做：

  ```html+django
  {{user}}
  ```
- 在 `{% load ... %}` 中，按字母顺序列出库。

  这样做：

  ```html+django
  {% load i18n l10 tz %}
  ```

  不要这样做：

  ```html+django
  {% load l10 i18n tz %}
  ```
- 在 `{%`、标签内容和 `%}` 之间各放一个空格。

  这样做：

  ```html+django
  {% load humanize %}
  ```

  不要这样做：

  ```html+django
  {%load humanize%}
  ```
- 如果 `{% endblock %}` 标签不在同一行，就要在其中写上对应的 `{% block %}` 标签名。

  这样做：

  ```html+django
  {% block header %}

    Code goes here

  {% endblock header %}
  ```

  不要这样做：

  ```html+django
  {% block header %}

    Code goes here

  {% endblock %}
  ```
- 在花括号内，除属性访问的 `.` 和过滤器的 `|` 两侧外，各标记之间用单个空格分隔。

  这样做：

  ```html+django
  {% if user.name|lower == "admin" %}
  ```

  不要这样做：

  ```html+django
  {% if user . name | lower  ==  "admin" %}

  {{ user.name | upper }}
  ```
- 在使用 `{% extends %}` 的模板中，避免缩进顶层的 `{% block %}` 标签。

  这样做：

  ```html+django
  {% extends "base.html" %}

  {% block content %}
  ```

  不要这样做：

  ```html+django
  {% extends "base.html" %}

    {% block content %}
    ...
  ```

## 视图风格

- 在 Django 视图中，视图函数的第一个参数应命名为 `request`。

  这样做：

  ```python
  def my_view(request, foo): ...
  ```

  不要这样做：

  ```python
  def my_view(req, foo): ...
  ```

## 模型风格

- 字段名应全部小写，使用下划线而不是驼峰式命名。

  这样做：

  ```python
  class Person(models.Model):
      first_name = models.CharField(max_length=20)
      last_name = models.CharField(max_length=40)
  ```

  不要这样做：

  ```python
  class Person(models.Model):
      FirstName = models.CharField(max_length=20)
      Last_Name = models.CharField(max_length=40)
  ```
- `class Meta` 应出现在字段定义*之后*，字段与类定义之间用一个空行分隔。

  这样做：

  ```python
  class Person(models.Model):
      first_name = models.CharField(max_length=20)
      last_name = models.CharField(max_length=40)

      class Meta:
          verbose_name_plural = "people"
  ```

  不要这样做：

  ```python
  class Person(models.Model):
      class Meta:
          verbose_name_plural = "people"

      first_name = models.CharField(max_length=20)
      last_name = models.CharField(max_length=40)
  ```
- 模型内部类和标准方法的顺序应如下（注意这些并非全部必需）：

  - 所有数据库字段
  - 自定义管理器属性
  - `class Meta`
  - `def __str__()` 及其他 Python 魔术方法
  - `def save()`
  - `def get_absolute_url()`
  - 任何自定义方法
- 如果为某个模型字段定义了 `choices`，就把每个选项定义为映射，并以全大写名称作为模型的类属性。例如：

  ```python
  class MyModel(models.Model):
      DIRECTION_UP = "U"
      DIRECTION_DOWN = "D"
      DIRECTION_CHOICES = {
          DIRECTION_UP: "Up",
          DIRECTION_DOWN: "Down",
      }
  ```

  或者，考虑使用[枚举类型](../../../../ref/models/fields/index.md#field-choices-enum-types)：

  ```python
  class MyModel(models.Model):
      class Direction(models.TextChoices):
          UP = "U", "Up"
          DOWN = "D", "Down"
  ```

## `django.conf.settings` 的使用

模块通常不应在顶层使用存储在 `django.conf.settings` 中的配置（即在模块被导入时求值）。原因如下：

手动配置配置项（即不依赖 [`DJANGO_SETTINGS_MODULE`](../../../../topics/settings/index.md#envvar-DJANGO_SETTINGS_MODULE) 环境变量）是允许且可行的，如下所示：

```python
from django.conf import settings

settings.configure({}, SOME_SETTING="foo")
```

然而，如果在 `settings.configure` 那一行之前访问了任何配置项，这就行不通。（在内部，`settings` 是一个 `LazyObject`，如果尚未配置，它会在访问配置项时自动完成配置。）

所以，如果有一个模块包含如下代码：

```python
from django.conf import settings
from django.urls import get_callable

default_foo_view = get_callable(settings.FOO_VIEW)
```

……那么导入该模块会导致 settings 对象被配置。这意味着，第三方在顶层导入该模块的能力与手动配置 settings 对象的能力不兼容，或者在某些情况下会使其变得非常困难。

不要使用上面的代码，而必须使用某种延迟或间接的写法，例如 `django.utils.functional.LazyObject`、`django.utils.functional.lazy()` 或 `lambda`。

## 杂项

- 将所有字符串标记为需要国际化；详情参见 [i18n 文档](../../../../topics/i18n/index.md)。
- 修改代码时删除不再使用的 `import` 语句。[flake8](https://pypi.org/project/flake8/) 会为你识别这些导入。如果某个未使用的导入需要保留以维持向后兼容，就在末尾标上 `# NOQA` 以消除 flake8 警告。
- 系统地删除代码中所有行尾空白，因为它们会增加不必要的字节、让补丁在视觉上杂乱，偶尔还会导致不必要的合并冲突。有些 IDE 可以配置为自动删除它们，大多数版本控制工具也可以设置为在差异输出中高亮显示它们。
- 请不要在你贡献的代码中写上自己的名字。我们的政策是把贡献者的名字保留在随 Django 分发的 `AUTHORS` 文件中，而不是分散在代码库各处。如果你做了不止一处微不足道的改动，可以随意在补丁中包含对 `AUTHORS` 文件的修改。

## JavaScript 风格

关于 Django 使用的 JavaScript 代码风格的详情，参见 [JavaScript 代码](../javascript/index.md)。
