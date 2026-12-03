---
source_url: https://docs.djangoproject.com/en/6.1/internals/contributing/writing-code/unit-tests/
source_hash: sha256:470124e0031c7a11e372d8eceec8d1bd0d6ce7e825785aaaa611e4ec38dacb7d
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 单元测试

Django 自带一套测试套件，位于代码库的 `tests` 目录中。我们的政策是确保所有测试在任何时候都能通过。

我们感谢对测试套件的任何贡献！

Django 测试全部使用 Django 随附的、用于测试应用的测试基础设施。关于如何编写新测试的说明，参见[编写并运行测试](../../../../topics/testing/overview/index.md)。

## 运行单元测试

### 快速开始

首先，[在 GitHub 上 fork Django](https://github.com/django/django/fork)。

其次，创建一个虚拟环境并激活它。如果你不熟悉如何操作，请阅读我们的[贡献教程](../../../../intro/contributing/index.md)。

接下来，克隆你的 fork，安装一些依赖，然后运行测试：

**Linux/macOS**

```console
$ git clone https://github.com/YourGitHubName/django.git django-repo
$ cd django-repo/tests
$ python -m pip install -e ..
$ python -m pip install -r requirements/py3.txt
$ ./runtests.py
```

**Windows**

```text
...\> git clone https://github.com/YourGitHubName/django.git django-repo
...\> cd django-repo\tests
...\> py -m pip install -e ..
...\> py -m pip install -r requirements\py3.txt
...\> runtests.py 
```

安装这些依赖可能需要一些你电脑上尚未安装的操作系统软件包。通常你可以通过搜索错误信息最后一行左右的内容来判断需要安装哪个包。如有必要，可以在搜索查询中加入你的操作系统。

如果在安装某个可选的测试依赖时遇到问题，你可以在本地跳过该依赖。例如，如果安装 `pylibmc` 失败，就注释掉 `requirements/py3.txt` 中它的那一行，然后继续用 `./runtests.py` 运行。需要 `pylibmc` 的测试会被自动跳过。关于安装可选测试依赖的细节，参见[运行全部测试](#running-unit-tests-dependencies)。

运行测试需要一个 Django 配置模块来定义要使用的数据库。为帮助你入门，Django 提供并使用一个使用 SQLite 数据库的示例配置模块。要了解如何使用不同的配置模块以不同的数据库运行测试，参见[使用另一个配置模块](#running-unit-tests-settings)。

遇到问题？常见问题参见[故障排查](#troubleshooting-unit-tests)。

### 使用 `tox` 运行测试

[Tox](https://tox.wiki/) 是一个在不同虚拟环境中运行测试的工具。Django 包含一个基本的 `tox.ini`，它会自动执行构建服务器在拉取请求上所做的一些检查。要运行单元测试以及其他检查（如[导入排序](../coding-style/index.md#coding-style-imports)、[文档拼写检查](../../writing-documentation/index.md#documentation-spelling-check)和[代码格式化](../coding-style/index.md#coding-style-python)），请在 Django 源码树的任意位置安装并运行 `tox` 命令：

**Linux/macOS**

```console
$ python -m pip install tox
$ tox
```

**Windows**

```text
...\> py -m pip install tox
...\> tox
```

默认情况下，`tox` 会使用捆绑的 SQLite 测试配置文件和 `black`、`blacken-docs`、`flake8`、`isort`、`lint-docs`、`zizmor` 以及文档拼写检查器来运行测试套件。除了本文档其他位置提到的系统依赖外，`python3` 命令必须在你的路径中，并链接到适当版本的 Python。默认环境列表可以通过以下方式查看：

**Linux/macOS**

```console
$ tox -l
py3
black
blacken-docs
flake8>=3.7.0
docs
isort>=7.0.0
lint-docs
zizmor>=1.19.0
```

**Windows**

```text
...\> tox -l
py3
black
blacken-docs
flake8>=3.7.0
docs
isort>=7.0.0
lint-docs
zizmor>=1.19.0
```

#### 测试其他 Python 版本和数据库后端

除了默认环境，`tox` 还支持为其他 Python 版本和其他数据库后端运行单元测试。不过，由于 Django 的测试套件并未为 SQLite 之外的数据库后端捆绑配置文件，你必须[创建并提供你自己的测试配置](#running-unit-tests-settings)。例如，要在 Python 3.12 上使用 PostgreSQL 运行测试：

**Linux/macOS**

```console
$ tox -e py312-postgres -- --settings=my_postgres_settings
```

**Windows**

```text
...\> tox -e py312-postgres -- --settings=my_postgres_settings
```

这个命令会建立 Python 3.12 虚拟环境，安装 Django 测试套件的依赖（包括 PostgreSQL 相关依赖），并用提供的参数调用 `runtests.py`（本例中为 `--settings=my_postgres_settings`）。

本文档其余部分展示的是不使用 `tox` 运行测试的命令，不过，传给 `runtests.py` 的任何选项也可以通过用 `--` 作为参数列表前缀的方式传给 `tox`，如上所示。

如果设置了 [`DJANGO_SETTINGS_MODULE`](../../../../topics/settings/index.md#envvar-DJANGO_SETTINGS_MODULE) 环境变量，`Tox` 也会遵循它。例如，下面这条命令与上面的命令等价：

```console
$ DJANGO_SETTINGS_MODULE=my_postgres_settings tox -e py312-postgres
```

Windows 用户应使用：

```doscon
...\> set DJANGO_SETTINGS_MODULE=my_postgres_settings
...\> tox -e py312-postgres
```

#### 运行 JavaScript 测试

Django 为某些 contrib 应用中的函数包含一套 [JavaScript 单元测试](../javascript/index.md#javascript-tests)。JavaScript 测试默认不由 `tox` 运行，因为它们需要安装 `Node.js`，而且对大多数补丁来说并不必要。要用 `tox` 运行 JavaScript 测试：

**Linux/macOS**

```console
$ tox -e javascript
```

**Windows**

```text
...\> tox -e javascript
```

这个命令会运行 `npm install` 以确保测试依赖是最新的，然后运行 `npm test`。

### 使用 `django-docker-box` 运行测试

[django-docker-box](https://github.com/django/django-docker-box/) 让你可以在所有受支持的数据库和 Python 版本上运行 Django 的测试套件。安装和使用说明参见 [django-docker-box](https://github.com/django/django-docker-box/) 项目页面。

### 使用另一个 `settings` 模块

随附的配置模块（`tests/test_sqlite.py`）让你可以使用 SQLite 运行测试套件。如果你想用不同的数据库运行测试，就需要定义自己的配置文件。某些测试（例如针对 `contrib.postgres` 的测试）特定于某个数据库后端，如果用其他后端运行就会被跳过。某些测试在特定的数据库后端上会被跳过或预期失败（参见各后端上的 `DatabaseFeatures.django_test_skips` 和 `DatabaseFeatures.django_test_expected_failures`）。

要用不同的配置运行测试，请确保该模块在你的 [`PYTHONPATH`](https://docs.python.org/3/using/cmdline.html#envvar-PYTHONPATH) 中，并通过 `--settings` 传入该模块。

任何测试配置模块中的 [`DATABASES`](../../../../ref/settings/index.md#std-setting-DATABASES) 配置都需要定义两个数据库：

- 一个 `default` 数据库。该数据库应使用你希望用于主要测试的后端。
- 一个别名为 `other` 的数据库。`other` 数据库用于测试查询可以被导向不同的数据库。该数据库应使用与 `default` 相同的后端，并且必须使用不同的名称。

如果你使用的不是 SQLite 后端，还需要为每个数据库提供其他细节：

- [`USER`](../../../../ref/settings/index.md#std-setting-USER) 选项需要指定一个已存在的数据库用户账户。该用户需要有执行 `CREATE DATABASE` 的权限，以便创建测试数据库。
- [`PASSWORD`](../../../../ref/settings/index.md#std-setting-PASSWORD) 选项需要提供已指定的 [`USER`](../../../../ref/settings/index.md#std-setting-USER) 的 password。

测试数据库的名字是在 [`DATABASES`](../../../../ref/settings/index.md#std-setting-DATABASES) 中定义的数据库的 [`NAME`](../../../../ref/settings/index.md#std-setting-NAME) 配置值前面加上 `test_` 得到的。测试结束时会删除这些测试数据库。

你还需要确保你的数据库使用 UTF-8 作为默认字符集。如果你的数据库服务器不使用 UTF-8 作为默认字符集，你需要在相应数据库的测试配置字典中包含 [`CHARSET`](../../../../ref/settings/index.md#std-setting-TEST_CHARSET) 的值。

### 只运行部分测试

Django 的整个测试套件运行起来需要一段时间，而运行每一个测试可能是多余的，比如说，你刚给 Django 添加了一个测试，只想快速运行它而不运行其他所有东西。通过在命令行中把测试模块名附加到 `runtests.py` 后面，你可以运行单元测试的一个子集。

例如，如果你只想运行通用关系和国际化的测试，请键入：

**Linux/macOS**

```console
$ ./runtests.py --settings=path.to.settings generic_relations i18n
```

**Windows**

```text
...\> runtests.py --settings=path.to.settings generic_relations i18n
```

如何找出各个测试的名称？查看 `tests/` 目录——其中的每个目录名都是一个测试的名称。

如果你只想运行某一特定类别的测试，可以指定各个测试类的路径列表。例如，要运行 `i18n` 模块的 `TranslationTests`，请键入：

**Linux/macOS**

```console
$ ./runtests.py --settings=path.to.settings i18n.tests.TranslationTests
```

**Windows**

```text
...\> runtests.py --settings=path.to.settings i18n.tests.TranslationTests
```

再进一步，你可以像这样指定单个测试方法：

**Linux/macOS**

```console
$ ./runtests.py --settings=path.to.settings i18n.tests.TranslationTests.test_lazy_objects
```

**Windows**

```text
...\> runtests.py --settings=path.to.settings i18n.tests.TranslationTests.test_lazy_objects
```

使用 `--start-at` 选项，你可以从指定的顶层模块开始运行测试。例如：

**Linux/macOS**

```console
$ ./runtests.py --start-at=wsgi
```

**Windows**

```text
...\> runtests.py --start-at=wsgi
```

你也可以使用 `--start-after` 选项，从指定顶层模块之后开始运行测试。例如：

**Linux/macOS**

```console
$ ./runtests.py --start-after=wsgi
```

**Windows**

```text
...\> runtests.py --start-after=wsgi
```

注意，`--reverse` 选项不会影响 `--start-at` 或 `--start-after` 选项。此外，这些选项不能与测试标签一起使用。

### 运行 Selenium 测试

有些测试需要 Selenium 和网页浏览器。要运行这些测试，你必须安装 [selenium](https://pypi.org/project/selenium/) 包，并使用 `--selenium=<BROWSERS>` 选项运行测试。例如，如果你安装了 Firefox 和 Google Chrome：

**Linux/macOS**

```console
$ ./runtests.py --selenium=firefox,chrome
```

**Windows**

```text
...\> runtests.py --selenium=firefox,chrome
```

可用的浏览器列表参见 [selenium.webdriver](https://github.com/SeleniumHQ/selenium/tree/trunk/py/selenium/webdriver) 包。

指定 `--selenium` 会自动设置 `--tags=selenium`，只运行需要 selenium 的测试。

有些浏览器（例如 Chrome 或 Firefox）支持无头测试，这可能更快也更稳定。加上 `--headless` 选项即可启用该模式。

#### 截图测试

为了测试对管理界面 UI 的改动，可以在启用 `--screenshots` 选项的情况下运行 selenium 测试。截图会保存到 `tests/screenshots/` 目录中。

要定义在 selenium 测试过程中何时截图，测试类必须使用 `@django.test.selenium.screenshot_cases` 装饰器，并带上一个受支持截图类型的列表（`"desktop_size"`、`"mobile_size"`、`"small_screen_size"`、`"rtl"`、`"dark"` 和 `"high_contrast"`）。然后它可以在所需位置调用 `self.take_screenshot("unique-screenshot-name")` 来生成截图。例如：

```python
from django.test.selenium import SeleniumTestCase, screenshot_cases
from django.urls import reverse

class SeleniumTests(SeleniumTestCase):
    @screenshot_cases(["desktop_size", "mobile_size", "rtl", "dark", "high_contrast"])
    def test_login_button_centered(self):
        self.selenium.get(self.live_server_url + reverse("admin:login"))
        self.take_screenshot("login")
        ...
```

这会生成登录页的多张截图——一张桌面屏幕、一张移动屏幕、一张桌面上从右到左语言的、一张桌面上深色模式的，以及一张在 Chrome 中桌面上高对比度模式的。

### 运行全部测试

如果你想运行完整的测试套件，就需要安装许多依赖：

- [aiosmtpd](https://pypi.org/project/aiosmtpd/) 1.4.5+
- [argon2-cffi](https://pypi.org/project/argon2-cffi/) 23.1.0+
- [asgiref](https://pypi.org/project/asgiref/) 3.9.1+（必需）
- [bcrypt](https://pypi.org/project/bcrypt/) 4.1.1+
- [colorama](https://pypi.org/project/colorama/) 0.4.6+
- [docutils](https://pypi.org/project/docutils/) 0.22+
- [geoip2](https://pypi.org/project/geoip2/) 4.8.0+
- [Jinja2](https://pypi.org/project/Jinja2/) 2.11+
- [numpy](https://pypi.org/project/numpy/) 1.26.0+
- [Pillow](https://pypi.org/project/Pillow/) 10.1.0+
- [PyYAML](https://pypi.org/project/PyYAML/) 6.0.2+
- [pywatchman](https://pypi.org/project/pywatchman/)
- [redis](https://pypi.org/project/redis/) 5.1.0+
- [pymemcache](https://pypi.org/project/pymemcache/)，外加一个[受支持的 Python 绑定](https://memcached.org/)
- [gettext](https://www.gnu.org/software/gettext/manual/gettext.html)（[Windows 上的 gettext](../../../../topics/i18n/translation/index.md#gettext-on-windows)）
- [selenium](https://pypi.org/project/selenium/) 4.23.0+
- [sqlparse](https://pypi.org/project/sqlparse/) 0.5.0+（必需）
- [tblib](https://pypi.org/project/tblib/) 3.0.0+

你可以在 Django 源码树 `tests/requirements` 目录内的 [pip 依赖文件](https://pip.pypa.io/en/latest/user_guide/#requirements-files)中找到这些依赖，并像这样安装它们：

**Linux/macOS**

```console
$ python -m pip install -r tests/requirements/py3.txt
```

**Windows**

```text
...\> py -m pip install -r tests\requirements\py3.txt
```

如果在安装过程中遇到错误，你的系统可能缺少某个或多个 Python 包所需的依赖。请查阅失败包的文档，或用你遇到的错误信息在网上搜索。

你也可以使用 `oracle.txt`、`mysql.txt` 或 `postgres.txt` 安装你选择的数据库适配器。

如果你想测试 memcached 或 Redis 缓存后端，还需要分别定义一个指向你的 memcached 或 Redis 实例的 [`CACHES`](../../../../ref/settings/index.md#std-setting-CACHES) 配置。

要运行 GeoDjango 测试，你需要[设置空间数据库并安装地理空间库](../../../../ref/contrib/gis/install/index.md)。

这些依赖都是可选的。如果缺少其中任何一个，相关的测试会被跳过。

要运行部分自动重载测试，你需要安装 [Watchman](https://facebook.github.io/watchman/) 服务。

### 代码覆盖率

我们鼓励贡献者对测试套件运行覆盖率分析，以找出需要补充测试的区域。覆盖率工具的安装和使用在[测试代码覆盖率](../../../../topics/testing/advanced/index.md#topics-testing-code-coverage)中描述。

要使用标准测试配置对 Django 测试套件运行覆盖率分析：

**Linux/macOS**

```console
$ coverage run ./runtests.py --settings=test_sqlite
```

**Windows**

```text
...\> coverage run runtests.py --settings=test_sqlite
```

运行覆盖率分析后，通过运行以下命令合并所有覆盖率统计：

**Linux/macOS**

```console
$ coverage combine
```

**Windows**

```text
...\> coverage combine
```

之后通过运行以下命令生成 HTML 报告：

**Linux/macOS**

```console
$ coverage html
```

**Windows**

```text
...\> coverage html
```

为 Django 测试运行覆盖率分析时，随附的 `.coveragerc` 配置文件把 `coverage_html` 定义为报告的输出目录，同时还排除了若干与结果无关的目录（Django 中包含的测试代码或外部代码）。

### 拉取请求上的代码覆盖率

Django 的持续集成（CI）系统会自动在拉取请求上运行代码覆盖率分析，并发布一条带有差异覆盖率报告的评论。这有助于审查者看出改动代码中哪些行被测试覆盖。

**覆盖率报告显示的内容：**

发布在拉取请求上的覆盖率报告使用 [diff-cover](https://github.com/Bachmann1234/diff_cover) 只分析 PR 中被改动或新增的行。它显示：

- 被测试覆盖的行（✓）
- 未被测试覆盖的行（✗）
- 无法覆盖的行（例如注释、空行）

**重要限制：**

在审阅拉取请求上的覆盖率报告时，请记住这些限制：

- **数据库特定代码：** CI 覆盖率任务在 Ubuntu 上使用 PostgreSQL 运行测试。其他数据库（SQLite、MySQL、Oracle）特定的代码路径会显示为“未覆盖”，即使存在针对数据库的特定测试。这是预期之内且可接受的。
- **平台特定代码：** 类似地，只在某些操作系统（Windows、macOS）上运行的代码在 Ubuntu 上运行时也会显示为未覆盖。
- **覆盖率不等于质量：** 某行被“覆盖”只意味着它在测试期间被执行过。它并不保证该行得到了充分的测试，也不保证所有边界情况都已处理。在审查时，请评估覆盖率数字之外的测试质量。

缺少覆盖应被视为警告而非阻塞项，并且应结合上下文来评估。

## Contrib 应用

contrib 应用的测试可以在 [tests/](https://github.com/django/django/blob/main/tests/) 目录中找到，通常位于 `<app_name>_tests` 下。例如，`contrib.auth` 的测试位于 [tests/auth_tests](https://github.com/django/django/blob/main/tests/auth_tests)。

## 故障排查

### 测试套件在 `main` 分支上挂起或显示失败

确保你使用的是[受支持的 Python 版本](../../../../faq/install/index.md#faq-python-version-support)的最新补丁版本，因为较早版本常常有 bug，可能导致测试套件失败或挂起。

在 **macOS**（High Sierra 及更新版本）上，你可能会看到记录这条信息，之后测试就挂起了：

```pytb
objc[42074]: +[__NSPlaceholderDate initialize] may have been in progress in
another thread when fork() was called.
```

为避免这种情况，请设置 `OBJC_DISABLE_INITIALIZE_FORK_SAFETY` 环境变量，例如：

```bash
$ OBJC_DISABLE_INITIALIZE_FORK_SAFETY=YES ./runtests.py
```

或者把 `export OBJC_DISABLE_INITIALIZE_FORK_SAFETY=YES` 加入你的 shell 启动文件（例如 `~/.profile`）。

### 大量测试因 `UnicodeEncodeError` 失败

如果没有安装 `locales` 包，某些测试会因 `UnicodeEncodeError` 失败。

例如，在基于 Debian 的系统上，你可以通过运行以下命令解决：

```console
$ apt-get install locales
$ dpkg-reconfigure locales
```

在 macOS 系统上，你可以通过配置 shell 的 locale 来解决：

```console
$ export LANG="en_US.UTF-8"
$ export LC_ALL="en_US.UTF-8"
```

运行 `locale` 命令以确认改动。可选地，把这些 export 命令加入你的 shell 启动文件（例如 Bash 的 `~/.bashrc`），以免每次都要重新输入。

### 只在组合运行时才失败的测试

如果一个测试单独运行时通过，但在整个测试套件中运行时失败，我们有一些工具可以帮助分析问题。

`runtests.py` 的 `--bisect` 选项会在运行失败测试的同时，在每次迭代中把与它一起运行的测试集合减半，这通常能找出可能与失败相关的一小部分测试。

例如，假设单独运行能通过的那个失败测试是 `ModelTest.test_eq`，那么使用：

**Linux/macOS**

```console
$ ./runtests.py --bisect basic.tests.ModelTest.test_eq
```

**Windows**

```text
...\> runtests.py --bisect basic.tests.ModelTest.test_eq
```

会尝试找出干扰该测试的那个测试。首先，用测试套件的前一半来运行该测试。如果发生失败，就把测试套件的前一半分成两组，然后让每组分别与指定的测试一起运行。如果测试套件的前一半没有失败，就用测试套件的后一半与指定的测试一起运行，并按前面所述的方式适当拆分。该过程不断重复，直到失败的测试集合被最小化。

`--pair` 选项会把给定的测试与套件中的每一个其他测试配对运行，让你检查是否有另一个测试产生了副作用从而导致失败。所以：

**Linux/macOS**

```console
$ ./runtests.py --pair basic.tests.ModelTest.test_eq
```

**Windows**

```text
...\> runtests.py --pair basic.tests.ModelTest.test_eq
```

会把 `test_eq` 与每一个测试标签配对。

使用 `--bisect` 和 `--pair` 时，如果你已经怀疑哪些用例可能导致失败，可以在第一个标签之后[指定更多测试标签](#runtests-specifying-labels)，以限制参与交叉分析的测试：

**Linux/macOS**

```console
$ ./runtests.py --pair basic.tests.ModelTest.test_eq queries transactions
```

**Windows**

```text
...\> runtests.py --pair basic.tests.ModelTest.test_eq queries transactions
```

你也可以试用 `--shuffle` 和 `--reverse` 选项以随机顺序或逆序运行任意一组测试。这有助于验证以不同顺序执行测试不会引起任何问题：

**Linux/macOS**

```console
$ ./runtests.py basic --shuffle
$ ./runtests.py basic --reverse
```

**Windows**

```text
...\> runtests.py basic --shuffle
...\> runtests.py basic --reverse
```

### 查看测试期间运行的 SQL 查询

如果你希望检查失败测试中运行的 SQL，可以使用 `--debug-sql` 选项打开 [SQL 日志](../../../../ref/logging/index.md#django-db-logger)。如果把它与 `--verbosity=2` 结合使用，所有 SQL 查询都会被输出：

**Linux/macOS**

```console
$ ./runtests.py basic --debug-sql
```

**Windows**

```text
...\> runtests.py basic --debug-sql
```

### 查看测试失败的完整回溯

默认情况下，测试会并行运行，每个核心一个进程。然而，并行运行测试时，任何测试失败你只会看到截断的回溯。你可以用 `--parallel` 选项调整这一行为：

**Linux/macOS**

```console
$ ./runtests.py basic --parallel=1
```

**Windows**

```text
...\> runtests.py basic --parallel=1
```

你也可以为此使用 [`DJANGO_TEST_PROCESSES`](../../../../ref/django-admin/index.md#envvar-DJANGO_TEST_PROCESSES) 环境变量。

## 编写测试的提示

### 隔离模型注册

为避免污染全局 [`apps`](../../../../ref/applications/index.md#django.apps.apps) 注册表并防止不必要的建表，在测试方法中定义的模型应绑定到一个临时的 `Apps` 实例。为此，使用 [`isolate_apps()`](../../../../topics/testing/tools/index.md#django.test.utils.isolate_apps) 装饰器：

```python
from django.db import models
from django.test import SimpleTestCase
from django.test.utils import isolate_apps

class TestModelDefinition(SimpleTestCase):
    @isolate_apps("app_label")
    def test_model_definition(self):
        class TestModel(models.Model):
            pass

        ...
```

> **设置 `app_label`**
>
> 在测试方法中定义、且没有显式指定 [`app_label`](../../../../ref/models/options/index.md#django.db.models.Options.app_label) 的模型，会自动获得其测试类所在应用的标签。
>
> 为了确保在 [`isolate_apps()`](../../../../topics/testing/tools/index.md#django.test.utils.isolate_apps) 实例的上下文中定义的模型能被正确安装，你应该把目标 `app_label` 集合作为参数传入：
>
> **tests/app_label/tests.py**
>
> ```python
> from django.db import models
> from django.test import SimpleTestCase
> from django.test.utils import isolate_apps
>
>
> class TestModelDefinition(SimpleTestCase):
>     @isolate_apps("app_label", "other_app_label")
>     def test_model_definition(self):
>         # This model automatically receives app_label='app_label'
>         class TestModel(models.Model):
>             pass
>
>         class OtherAppModel(models.Model):
>             class Meta:
>                 app_label = "other_app_label"
>
>         ...
> ```
