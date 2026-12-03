---
source_url: https://docs.djangoproject.com/en/6.1/internals/contributing/writing-documentation/
source_hash: sha256:5fe9cd094bf9f04ef041f87376a63c298c2f1c7f9b123ce2e02182891b10791c
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 编写文档

我们非常重视文档的一致性和可读性。毕竟，Django 诞生于新闻业的环境中！因此我们像对待代码一样对待文档：尽可能经常地改进它。

文档改动通常有两种形式：

- 一般性改进：拼写纠正、错误修正，以及通过更清晰的表述和更多示例提供更好的解释。
- 新功能：为自上次发行以来添加到框架中的功能编写文档。

本节说明作者如何以最有用、最少出错的方式组织他们的文档改动。

## Django 文档流程

虽然 Django 的文档旨在以 HTML 形式在 [https://docs.djangoproject.com/](https://docs.djangoproject.com/) 上阅读，但我们把它作为一组用 reStructuredText 标记语言编写的纯文本文件来编辑，以获得最大的灵活性。

我们在仓库的开发版本上工作，因为它拥有最新最好的文档，正如它拥有最新最好的代码一样。

在合并者自行决定的情况下，我们也会把文档修正与改进回移植到最后一个发行分支。这是因为让上一个发行版的文档保持最新和正确是有好处的（参见[版本之间的差异](../../../intro/whatsnext/index.md#differences-between-doc-versions)）。

Django 的文档使用 [Sphinx](https://www.sphinx-doc.org/) 文档系统，而后者基于 [docutils](https://docutils.sourceforge.io/)。基本思路是，把格式简单的纯文本文档转换为 HTML、PDF 以及任何其他输出格式。

Sphinx 包含一个 `sphinx-build` 命令，用于把 reStructuredText 转换为其他格式，例如 HTML 和 PDF。该命令是可配置的，不过 Django 文档包含一个 `Makefile`，提供了更短的 `make html` 命令。

## 文档的组织方式

文档分为几个类别：

- [教程](../../../intro/index.md)手把手带领读者通过一系列步骤创建某个东西。

  教程中最重要的是帮助读者做出有用的东西，最好尽早做到，以便给他们信心。

  解释我们正在解决的问题的性质，这样读者就能理解我们试图达成什么。不要觉得必须先解释事物如何运作——重要的是读者做什么，而不是你解释什么。回头引用你做过的事并在之后加以解释可能会有帮助。
- [主题指南](../../../topics/index.md)旨在以相当高的层次解释某个概念或主题。

  链接到参考资料，而不是重复它。使用示例，不要不愿解释那些对你来说非常基础的东西——它可能正是别人需要的解释。

  提供背景上下文有助于新来者把主题与他们已经知道的东西联系起来。
- [参考指南](../../../ref/index.md)包含 API 的技术参考。它们描述 Django 内部机制如何运作，并指导如何使用它。

  让参考材料紧密围绕主题。假定读者已经理解涉及的基本概念，但需要知道或回忆起 Django 是如何做的。

  参考指南不是做一般性解释的地方。如果你发现自己正在解释基本概念，也许应该把那些材料移到主题指南中。
- [操作指南](../../../howto/index.md)是带领读者完成关键主题中各个步骤的配方。

  在操作指南中最重要的是用户想要达成什么。操作指南应始终以结果为导向，而不是聚焦于 Django 如何实现所讨论内容的内部细节。

  这些指南比教程更进阶，并假定读者对 Django 的工作方式有一定了解。假定读者已经读过教程，并且不要犹豫把读者引回相应的教程，而不是重复相同的材料。

## 如何开始贡献文档

### 把 Django 仓库克隆到本地

如果你想开始为我们的文档做贡献，请从源码仓库获取 Django 的开发版本（参见[安装开发版本](../../../topics/install/index.md#installing-development-version)）：

**Linux/macOS**

```console
$ git clone https://github.com/django/django.git
```

**Windows**

```text
...\> git clone https://github.com/django/django.git
```

如果你打算提交这些改动，你可能会发现创建一个 Django 仓库的 fork 并改为克隆这个 fork 会很有用。

### 建立虚拟环境并安装依赖

创建并激活虚拟环境，然后安装依赖：

```bash
$ python -m venv .venv
$ source .venv/bin/activate
$ python -m pip install -r docs/requirements.txt
```

### 在本地构建文档

我们可以从 `docs` 目录构建 HTML 输出：

**Linux/macOS**

```console
$ cd docs
$ make html
```

**Windows**

```text
...\> cd docs
...\> make.bat html
```

你本地构建的文档可在 `_build/html/index.html` 访问，并且可以在任何网页浏览器中查看，不过它的主题会与 [docs.djangoproject.com](https://docs.djangoproject.com/) 上的文档不同。这没关系！如果你的改动在你本地机器上看起来不错，它们在网站上也会看起来不错。

#### 自动重新构建文档

[sphinx-autobuild](https://pypi.org/project/sphinx-autobuild/) 可用于在文件发生变化时自动重新构建文档并在浏览器中重新加载文档页面。要启用自动重新加载：

1. 安装该包：

   **Linux/macOS**

   ```console
   $ python -m pip install sphinx-autobuild
   ```

   **Windows**

   ```text
   ...\> py -m pip install sphinx-autobuild
   ```
2. 在 `docs` 目录中，运行以下命令之一：

   - 在 Linux 和 macOS 上：

     ```bash
     $ SPHINXBUILD=sphinx-autobuild SPHINXOPTS="--open-browser --delay 0" make html
     ```
   - 在 Windows 上（命令提示符）：

     ```doscon
     ...\> set SPHINXBUILD=sphinx-autobuild
     ...\> set SPHINXOPTS=--open-browser --delay 0
     ...\> make html
     ```
   - 在 Windows 上（PowerShell）：

     ```powershell
     PS> $env:SPHINXBUILD="sphinx-autobuild"
     PS> $env:SPHINXOPTS="--open-browser --delay 0"
     PS> make html
     ```

   或者，也可以直接调用 `sphinx-autobuild`：

   **Linux/macOS**

   ```console
   $ sphinx-autobuild . _build/html --open-browser --delay 0
   ```

   **Windows**

   ```text
   ...\> sphinx-autobuild . _build\html --open-browser --delay 0
   ```

可以用 `Ctrl+C` 停止自动重新加载。

### 修改文档

源文件是位于 `docs/` 目录中的 `.txt` 文件。

这些文件用 reStructuredText 标记语言编写。要学习该标记语言，参见 [reStructuredText 参考](https://www.sphinx-doc.org/en/master/usage/restructuredtext/index.html#rst-index)。

例如，要编辑本页，我们会编辑文件 [docs/internals/contributing/writing-documentation.txt](https://github.com/django/django/blob/main/docs/internals/contributing/writing-documentation.txt)，并用 `make html` 重新构建 HTML。

### 文档质量检查

有几项检查帮助维护 Django 的文档质量，包括[拼写](#documentation-spelling-check)、[代码块格式](#documentation-code-block-format-check)和[文档风格](#documentation-lint-check)。

这些检查在 CI 中自动运行，并且必须在文档改动可以合并之前通过。它们也可以用一条命令在本地运行：

**Linux/macOS**

```console
$ make check
```

**Windows**

```text
...\> make.bat check
```

这个命令会运行当前所有检查，并且会包含未来新增的任何检查。

#### 拼写检查

在提交文档之前，运行拼写检查器是个好主意。你需要先安装 [sphinxcontrib-spelling](https://pypi.org/project/sphinxcontrib-spelling/)。拼写检查器还需要一个系统级的拼写检查后端，例如 [Aspell](http://aspell.net/)。然后在 `docs` 目录中运行：

**Linux/macOS**

```console
$ make spelling
```

**Windows**

```text
...\> make.bat spelling
```

错误的词（如果有）以及它们出现的文件和行号会被保存到 `_build/spelling/output.txt`。

如果你遇到误报（实际正确的错误输出），请做以下之一：

- 用双反引号（``）包裹行内代码或品牌/技术名称
- 找一个拼写检查器能识别的同义词。
- 只有当你确信所使用的词是正确的，才把它加入 `docs/spelling_wordlist`（请保持列表按字母顺序排列）。

#### 代码块格式检查

所有 Python 代码块都应使用 [blacken-docs](https://pypi.org/project/blacken-docs/) 自动格式化工具来格式化。如果已配置，这由 [pre-commit 钩子](../writing-code/coding-style/index.md#coding-style-pre-commit)自动运行。

该检查也可以手动运行：在已安装 `blacken-docs` 的前提下，从 `docs` 目录运行以下命令：

**Linux/macOS**

```console
$ make black
```

**Windows**

```text
...\> make.bat black
```

格式化工具会通过把任何问题打印到终端来报告它们，并在可能的情况下重新格式化代码块。

#### 文档 lint 检查

Django 的文档使用 [sphinx-lint](https://pypi.org/project/sphinx-lint/) 检查 reStructuredText 风格和格式问题。这有助于发现诸如多余制表符、行尾空白、行过长以及类似格式问题。

安装 `sphinx-lint` 之后，可以从 `docs` 目录用以下命令运行该检查：

**Linux/macOS**

```console
$ make lint
```

**Windows**

```text
...\> make.bat lint
```

该命令会以 `path:line: message` 的形式把任何违规打印到终端。如果遇到问题：

- 阅读信息并修复所指出的问题（例如删除行尾空白、调整反引号，或用空格替换制表符）。
- 对于过长的行，考虑把文本折行，或把长的行内链接拆分为具名引用。自定义的行长检查应已跳过常见的误报，例如标题、表格和长链接。

### 链接检查

文档中的链接可能失效，或者发生变化而不再是规范链接。Sphinx 提供一个构建器，可以检查文档中的链接是否有效。在 `docs` 目录中运行：

**Linux/macOS**

```console
$ make linkcheck
```

**Windows**

```text
...\> make.bat linkcheck
```

输出会打印到终端，但也可以在 `_build/linkcheck/output.txt` 和 `_build/linkcheck/output.json` 中找到。

> **警告**
>
> 执行该命令需要联网，并且需要几分钟才能完成，因为该命令会测试文档中找到的所有链接。

状态为“working”的条目没有问题；状态为“unchecked”或“ignored”的条目被跳过，因为它们要么无法检查，要么匹配了配置中的忽略规则。

状态为“broken”的条目需要修复。状态为“redirected”的条目可能需要更新为指向规范位置，例如协议从 `http://` 变为 `https://`。在某些情况下，我们不想更新“redirected”链接，例如重写为始终指向文档的最新或稳定版本的情况，如 `/en/stable/` → `/en/3.2/`。

## 写作风格

当使用代词指代一个假设的人时，例如“一个持有会话 cookie 的用户”，应使用性别中立的代词（they/their/them）。不要写：

- he or she……用 they。
- him or her……用 them。
- his or her……用 their。
- his or hers……用 theirs。
- himself or herself……用 themselves。

尽量避免使用弱化任务或操作难度的词语，例如“easily”“simply”“just”“merely”“straightforward”等等。人们的经验可能与你的期望不符，当他们发现某一步并不像暗示的那样“straightforward”或“simple”时，可能会感到沮丧。

## 常用术语

以下是关于文档中常用术语的一些风格准则：

- **Django** —— 指这个框架时，Django 首字母大写。只有在 Python 代码中和 djangoproject.com 的标志中才小写。
- **email** —— 不加连字符。
- **HTTP** —— 预期读音是“Aitch Tee Tee Pee”，因此前面应加“an”而不是“a”。
- **MySQL**、**PostgreSQL**、**SQLite**
- **SQL** —— 指 SQL 时，预期读音应为“Ess Queue Ell”而不是“sequel”。因此在“Returns an SQL expression”这样的短语中，“SQL”前面应加“an”而不是“a”。
- **Python** —— 指这门语言时，Python 首字母大写。
- **realize**、**customize**、**initialize** 等 —— 使用美式“ize”后缀，而不是“ise”。
- **subclass** —— 它是一个不带连字符的单词，作动词（“subclass that model”）和作名词（“create a subclass”）时都是如此。
- **the web**、**web framework** —— 不大写。
- **website** —— 用一个单词，不大写。

## Django 专有术语

- **model** —— 不大写。
- **template** —— 不大写。
- **URLconf** —— 使用三个大写字母，“conf”前没有空格。
- **view** —— 不大写。

## reStructuredText 文件的准则

这些准则规范我们 reST（reStructuredText）文档的格式：

- 在章节标题中，只把首词和专有名词大写。
- 文档按 80 个字符宽折行，除非某个代码示例拆成两行后明显不易读，或有其他充分理由。
- 编写和编辑文档时要记住的主要一点是：你添加的语义标记越多越好。所以：

  ```rst
  Add ``django.contrib.auth`` to your ``INSTALLED_APPS``...
  ```

  远不如这样有帮助：

  ```rst
  Add :mod:`django.contrib.auth` to your :setting:`INSTALLED_APPS`...
  ```

  这是因为 Sphinx 会为后者生成正确的链接，这对读者帮助很大。

  你可以在目标前加一个 `~`（波浪号）以只获取该路径的“最后一段”。因此 `:mod:`~django.contrib.auth`` 会显示为标题为“auth”的链接。
- 使用 [`intersphinx`](https://www.sphinx-doc.org/en/master/usage/extensions/intersphinx.html#module-sphinx.ext.intersphinx) 引用 Python 和 Sphinx 的文档。
- 给字面块添加 `.. code-block:: <lang>` 以便它们被高亮。更推荐依赖 `::`（两个冒号）的自动高亮。这样做的好处是，如果代码包含某些无效语法，它不会被高亮。而例如添加 `.. code-block:: python` 会在语法无效的情况下强制高亮。
- 为提高可读性，使用 `.. admonition:: Descriptive title` 而不是 `.. note::`。请节约使用这些提示框。
- 使用这些标题样式：

  ```rst
  ===
  One
  ===

  Two
  ===

  Three
  -----

  Four
  ~~~~

  Five
  ^^^^
  ```
- 使用 [`:rfc:`](https://www.sphinx-doc.org/en/master/usage/restructuredtext/roles.html#role-rfc) 引用请求意见文档（RFC），并尽可能链接到相关章节。例如，使用 `:rfc:`2324#section-2.3.2`` 或 `:rfc:`Custom link text <2324#section-2.3.2>``。
- 使用 [`:pep:`](https://www.sphinx-doc.org/en/master/usage/restructuredtext/roles.html#role-pep) 引用 Python 增强提案（PEP），并尽可能链接到相关章节。例如，使用 `:pep:`20#easter-egg`` 或 `:pep:`Easter Egg <20#easter-egg>``。
- 使用 [`:mimetype:`](https://www.sphinx-doc.org/en/master/usage/restructuredtext/roles.html#role-mimetype) 指代 MIME 类型，除非该值在代码示例中被引号包裹。
- 使用 [`:envvar:`](https://www.sphinx-doc.org/en/master/usage/referencing.html#role-envvar) 指代环境变量。你可能还需要用 [`.. envvar::`](https://www.sphinx-doc.org/en/master/usage/domains/standard.html#directive-envvar) 为该环境变量的文档定义一个引用。
- 使用 [`:cve:`](https://www.sphinx-doc.org/en/master/usage/restructuredtext/roles.html#role-cve) 引用公共漏洞和暴露（CVE）标识符。例如，使用 `:cve:`2019-14232``。
- 使用 [Sphinx 指令](https://www.sphinx-doc.org/en/master/usage/restructuredtext/basics.html)（例如 `.. class::`、`.. method::` 和 `.. attribute::`）为 Python 对象（类、方法、属性等）编写文档时，所有内容都必须正确缩进，以确保正确渲染，并支持自动生成目录等功能。

  遵循这些规则：

  - 指令本身保持左对齐（不缩进）。
  - 指令下的所有说明文字必须缩进 4 个空格。
  - 多行描述必须保持相同的缩进级别。
  - 嵌套指令（例如类中的方法）需要额外缩进 4 个空格以维持层级关系。
  - 字段列表（例如 `:param:`、`:returns:` 等）必须与指令内容的层级对齐。

  示例：

  ```rst
  .. class:: MyClass

      A brief description of the class.

      .. method:: my_method(arg1, arg2)

          Method description.

          :param arg1: Description of the first parameter
          :param arg2: Description of the second parameter

      .. attribute:: my_attribute

          Attribute description.
  ```

## Django 专有的标记

除了 [Sphinx 内置的标记](https://www.sphinx-doc.org/en/master/usage/restructuredtext/index.html#rst-index)，Django 的文档还定义了一些额外的描述单元：

- 配置项：

  ```rst
  .. setting:: INSTALLED_APPS
  ```

  要链接到某个配置项，使用 `:setting:`INSTALLED_APPS``。
- 模板标签：

  ```rst
  .. templatetag:: regroup
  ```

  要链接，使用 `:ttag:`regroup``。
- 模板过滤器：

  ```rst
  .. templatefilter:: linebreaksbr
  ```

  要链接，使用 `:tfilter:`linebreaksbr``。
- 字段查找（即 `Foo.objects.filter(bar__exact=whatever)`）：

  ```rst
  .. fieldlookup:: exact
  ```

  要链接，使用 `:lookup:`exact``。
- `django-admin` 命令：

  ```rst
  .. django-admin:: migrate
  ```

  要链接，使用 `:djadmin:`migrate``。
- `django-admin` 命令行选项：

  ```rst
  .. django-admin-option:: --traceback
  ```

  要链接，使用 `:option:`command_name --traceback``（对于所有命令共用的选项，例如 `--verbosity`，可以省略 `command_name`）。
- 指向 Trac 工单的链接（通常保留给补丁发行说明）：

  ```rst
  :ticket:`12345`
  ```

Django 的文档使用一个自定义的 `console` 指令来编写涉及 `django-admin`、`manage.py`、`python` 等的命令行示例。在 HTML 文档中，它会渲染出一个带两个标签页的界面，一个标签页显示 Unix 风格的命令提示符，第二个标签页显示 Windows 提示符。

例如，你可以把这个片段：

```rst
use this command:

.. code-block:: console

    $ python manage.py shell
```

替换成这个：

```rst
use this command:

.. console::

    $ python manage.py shell
```

注意两件事：

- 你通常会把 `.. code-block:: console` 指令的 occurrences 替换掉。
- 你不需要改动代码示例的实际内容。你仍然假定是 Unix 风格的环境来编写（即 `'$'` 提示符符号、以 `'/'` 作为文件系统路径组件的分隔符等）。

上面的示例会渲染出一个带有两个标签页的代码示例块。第一个标签页会显示：

```console
$ python manage.py shell
```

（与 `.. code-block:: console` 会渲染出的内容没有变化）。

第二个标签页会显示：

```doscon
...\> py manage.py shell
```

## 为新功能编写文档

我们对新功能的政策是：

> 所有新功能的文档都应以清楚标明这些功能仅在 Django 开发版本中可用的方式编写。假定文档读者使用的是最新发行版，而不是开发版本。

我们标记新功能的首选方式是，在功能文档前加上：“`.. versionadded:: X.Y`”，后面紧跟一个必需的空白行和一段可选的描述（缩进）。

对 API 的一般性改进或其他应强调的改动，应使用“`.. versionchanged:: X.Y`”指令（格式与上述 `versionadded` 相同）。

这些 `versionadded` 和 `versionchanged` 块应当是“自包含的”。换句话说，由于我们只在两个发行版期间保留这些标注，能够删除标注及其内容而无需重新排版、重新缩进或编辑周围的文本，是很好的。例如，不要把一个新增或改动功能的完整描述放进一个块中，而是这样做：

```rst
.. class:: Author(first_name, last_name, middle_name=None)

    A person who writes books.

    ``first_name`` is ...

    ...

    ``middle_name`` is ...

    .. versionchanged:: A.B

        The ``middle_name`` argument was added.
```

把改动的标注说明放在章节的底部，而不是顶部。

另外，避免在 `versionadded` 或 `versionchanged` 块之外提及 Django 的特定版本。即使在块内，这样做通常也是多余的，因为这些标注分别渲染为“New in Django A.B:”和“Changed in Django A.B”。

如果添加了函数、属性等，像这样使用 `versionadded` 标注也可以：

```rst
.. attribute:: Author.middle_name

    .. versionadded:: A.B

    An author's middle name.
```

到时候我们可以删除 `.. versionadded:: A.B` 标注，而不需要做任何缩进上的改动。

## 尽量减小图片体积

尽可能优化图片压缩。对于 PNG 文件，使用 OptiPNG 和 AdvanceCOMP 的 `advpng`：

**Linux/macOS**

```console
$ cd docs
$ optipng -o7 -zm1-9 -i0 -strip all `find . -type f -not -path "./_build/*" -name "*.png"`
$ advpng -z4 `find . -type f -not -path "./_build/*" -name "*.png"`
```

**Windows**

```text
...\> cd docs
...\> optipng -o7 -zm1-9 -i0 -strip all `find . -type f -not -path ".\_build\*" -name "*.png"`
...\> advpng -z4 `find . -type f -not -path ".\_build\*" -name "*.png"`
```

这基于 OptiPNG 0.7.5 版本。更早的版本可能会抱怨 `-strip all` 选项是有损的。

## 一个示例

要快速了解各部分如何配合，请考虑这个假设的示例：

- 首先，`ref/settings.txt` 文档的整体布局可以是这样：

  ```rst
  ========
  Settings
  ========

  ...

  .. _available-settings:

  Available settings
  ==================

  ...

  .. _deprecated-settings:

  Deprecated settings
  ===================

  ...
  ```
- 接下来，`topics/settings.txt` 文档可以包含类似这样的内容：

  ```rst
  You can access a :ref:`listing of all available settings
  <available-settings>`. For a list of deprecated settings see
  :ref:`deprecated-settings`.

  You can find both in the :doc:`settings reference document
  </ref/settings>`.
  ```

  当我们想整体链接到另一个文档时，使用 Sphinx 的 [`doc`](https://www.sphinx-doc.org/en/master/usage/referencing.html#role-doc) 交叉引用元素；当我们想链接到文档中的任意位置时，使用 [`ref`](https://www.sphinx-doc.org/en/master/usage/referencing.html#role-ref) 元素。
- 接下来，注意这些配置项是如何标注的：

  ```rst
  .. setting:: ADMINS

  ADMINS
  ======

  Default: ``[]`` (Empty list)

  A list of all the people who get code error notifications...
  ```

  这会把接下来的标题标记为配置项 `ADMINS` 的“规范”目标。这意味着每当我在讨论 `ADMINS` 时，都可以用 `:setting:`ADMINS`` 来引用它。

这基本上就是各部分如何配合的方式。

## 翻译文档

如果你愿意帮助把文档翻译成另一种语言，参见[本地化 Django 文档](../localizing/index.md#translating-documentation)。

## `django-admin` 手册页

Sphinx 可以为 [django-admin](../../../ref/django-admin/index.md) 命令生成一个手册页。这在 `docs/conf.py` 中配置。与其他文档输出不同，这个手册页应作为 `docs/man/django-admin.1` 包含在 Django 仓库和发行版中。更新文档时不需要更新该文件，因为它只作为发行流程的一部分更新一次。

要在 `docs` 目录中生成更新后的手册页，请运行：

**Linux/macOS**

```console
$ make man
```

**Windows**

```text
...\> make.bat man
```

新的手册页会写到 `docs/_build/man/django-admin.1`。
