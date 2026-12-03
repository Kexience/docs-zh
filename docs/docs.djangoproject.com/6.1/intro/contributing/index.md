---
source_url: https://docs.djangoproject.com/en/6.1/intro/contributing/
source_hash: sha256:cf4574b8fd97a0de9b519a78982e842483bc857646b4df11def508da9f14b400
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 为 Django 写你的第一次贡献

## 引言

有兴趣回馈社区一点什么吗？也许你在 Django 中发现了一个希望被修复的缺陷，也许你想添加一个小特性（但请记住，新特性的提案应遵循[建议新特性的流程](../../internals/contributing/bugs-and-features/index.md#requesting-features)）。

回馈 Django 本身是让自己的关切得到解决的最好方式。这起初看来可能令人生畏，但它是一条很多人走过的路，有文档、工具和社区支持你。我们会带你走完整个流程，让你能通过示例来学习。

### 本教程面向谁？

> **另请参阅**
>
> 如果你在寻找关于做代码贡献细节的参考，请参阅[贡献代码](../../internals/contributing/writing-code/index.md)文档。

对于本教程，我们期望你至少对 Django 如何工作有基本的了解。这意味着你应该能自如地读完现有的[编写你的第一个 Django 应用](../tutorial01/index.md)教程。此外，你应当对 Python 本身有较好的理解。如果你还不了解，[Dive Into Python](https://diveintopython3.net/) 是一本面向 Python 初学者的极好（且免费）的在线书。

那些不熟悉版本控制系统和 Trac 的人会发现，本教程及其链接中包含的信息刚好够你上手。不过，如果你打算经常为 Django 做贡献，大概会想多读一些关于这些不同工具的内容。

不过在大多数情况下，本教程尽量解释得足够多，以便对尽可能广泛的读者有用。

> **从哪里获取帮助：**
>
> 如果你在学习本教程时遇到困难，请在 [Django 论坛](https://forum.djangoproject.com/)上发帖，或者到 [Django Discord 服务器](https://chat.djangoproject.com)与其他可能帮得上忙的 Django 用户聊聊。

### 本教程涵盖什么？

我们会带你完成第一次为 Django 做贡献的过程。学完本教程后，你应当对其中涉及的工具和流程都有基本的了解。具体来说，我们会涵盖以下内容：

- 安装 Git。
- 下载一份 Django 的开发版。
- 运行 Django 的测试套件。
- 为你的改动编写测试。
- 为你的改动编写代码。
- 测试你的改动。
- 提交拉取请求。
- 去哪里查找更多信息。

完成本教程后，你可以浏览 [Django 关于贡献的文档](../../internals/contributing/index.md)的其余部分。它包含大量出色的信息，对任何想成为 Django 常规贡献者的人来说都是必读的。如果你有问题，它很可能有答案。

> **面向 Windows 用户**
>
> 更多指引请参阅 Windows 文档中的[安装 Python](../../howto/windows/index.md#install-python-windows)。

## 行为准则

作为贡献者，你可以帮助我们保持 Django 社区的开放与包容。请阅读并遵守我们的[行为准则](https://www.djangoproject.com/conduct/)。

## 安装 Git

本教程需要你安装 Git，以便下载 Django 当前的开发版，并为你的改动生成一个分支。

要检查你是否安装了 Git，请在命令行中输入 `git`。如果你看到提示说找不到该命令，就需要下载并安装它，参见 [Git 的下载页面](https://git-scm.com/download)。

如果你对 Git 不太熟悉，安装之后总可以在命令行中输入 `git help` 来了解更多关于其命令的信息。

## 获取一份 Django 的开发版

为 Django 做贡献的第一步是获取一份源代码。首先，[在 GitHub 上 fork Django](https://github.com/django/django/fork)。然后，在命令行中使用 `cd` 命令切换到你想放置本地 Django 副本的目录。

使用以下命令下载 Django 源代码仓库：

**Linux/macOS**

```console
$ git clone https://github.com/YourGitHubName/django.git
```

**Windows**

```text
...\> git clone https://github.com/YourGitHubName/django.git
```

> **带宽很低？**
>
> 你可以给 `git clone` 加上 `--depth 1` 参数，跳过下载 Django 的全部提交历史，这能把数据传输量从约 250 MB 降到约 70 MB。

现在你已经有了 Django 的本地副本，可以像用 `pip` 安装任何包一样安装它。最方便的方式是使用*虚拟环境*，这是 Python 内置的一项功能，允许你为每个项目保留一个独立的已安装包目录，使它们互不干扰。

最好把你所有的虚拟环境都放在一个地方，例如主目录下的 `.virtualenvs/`。

通过运行以下命令创建一个新的虚拟环境：

**Linux/macOS**

```console
$ python3 -m venv ~/.virtualenvs/djangodev
```

**Windows**

```text
...\> py -m venv %HOMEPATH%\.virtualenvs\djangodev
```

该路径是新环境将保存在你计算机上的位置。

设置虚拟环境的最后一步是激活它：

```console
$ source ~/.virtualenvs/djangodev/bin/activate
```

如果 `source` 命令不可用，你可以试着用一个点号代替：

```console
$ . ~/.virtualenvs/djangodev/bin/activate
```

每次打开新的终端窗口时，你都必须激活虚拟环境。

> **面向 Windows 用户**
>
> 要在 Windows 上激活虚拟环境，请运行：
>
> ```doscon
> ...\> %HOMEPATH%\.virtualenvs\djangodev\Scripts\activate
> ```

当前已激活的虚拟环境的名称会显示在命令行上，帮助你记住正在使用的是哪一个。当该名称显示时，你通过 `pip` 安装的任何东西都会被装进那个虚拟环境，与其他环境和系统范围的包相互隔离。

现在继续，安装先前克隆的 Django 副本：

**Linux/macOS**

```console
$ python -m pip install -e /path/to/your/local/clone/django/
```

**Windows**

```text
...\> py -m pip install -e \path\to\your\local\clone\django\
```

通过以可编辑模式安装，已安装的 Django 版本现在指向你的本地副本。你会立即看到对它所做的任何改动，这在测试你的第一次贡献时非常有帮助。

## 第一次运行 Django 的测试套件

为 Django 做贡献时，非常重要的是你的代码改动不会给 Django 的其他部分引入缺陷。检查改动之后 Django 是否仍能正常工作的方法之一，就是运行 Django 的测试套件。如果所有测试仍然通过，你就有理由确信你的改动有效，并且没有破坏 Django 的其他部分。如果你以前从未运行过 Django 的测试套件，最好先提前跑一次，熟悉一下它的输出。

在运行测试套件之前，使用 `cd tests` 命令进入 Django 的 `tests/` 目录，并通过运行以下命令安装测试依赖项：

**Linux/macOS**

```console
$ python -m pip install -r requirements/py3.txt
```

**Windows**

```text
...\> py -m pip install -r requirements\py3.txt
```

如果你在安装过程中遇到错误，你的系统可能缺少一个或多个 Python 包所需的依赖项。请查阅出错包的文档，或使用你遇到的错误信息在网上搜索。

现在我们准备好运行测试套件了：

**Linux/macOS**

```console
$ ./runtests.py
```

**Windows**

```text
...\> runtests.py 
```

现在坐下来放松吧。Django 的整个测试套件有数千个测试，根据你计算机的速度，至少需要几分钟才能跑完。

Django 的测试套件运行期间，你会看到一串字符，代表每个测试完成时的状态。`E` 表示测试期间抛出了错误，`F` 表示测试的断言失败。这两者都算作测试失败。同时，`x` 和 `s` 分别表示预期失败和被跳过的测试。点号表示通过的测试。

测试被跳过通常是因为缺少运行该测试所需的外部库；有关依赖项列表，请参阅[运行全部测试](../../internals/contributing/writing-code/unit-tests/index.md#running-unit-tests-dependencies)，并确保安装与你所做改动相关的测试所需的依赖项（本教程不需要任何依赖项）。有些测试是特定于某个数据库后端的，如果不使用该后端进行测试就会被跳过。SQLite 是默认配置使用的数据库后端。要使用不同的后端运行测试，请参阅[使用另一个配置模块](../../internals/contributing/writing-code/unit-tests/index.md#running-unit-tests-settings)。

测试完成后，你应当会看到一条消息，告知你测试套件是通过还是失败。由于你还没有对 Django 的代码做任何改动，整个测试套件**应该**通过。如果你遇到失败或错误，请确保你已经正确执行了前面所有步骤。更多信息请参阅[运行单元测试](../../internals/contributing/writing-code/unit-tests/index.md#running-unit-tests)。

请注意，最新的 Django “main” 分支并不总是稳定的。在针对 “main” 进行开发时，你可以查看 [Django 的持续集成构建](https://djangoci.com)来判断这些失败是仅与你的机器有关，还是也出现在 Django 的官方构建中。如果你点击查看某个具体的构建，就能看到“配置矩阵”，其中按 Python 版本和数据库后端细分显示了失败情况。

> **注意**
>
> 对于本教程以及我们正在处理的工单，针对 SQLite 进行测试就足够了，不过[使用其他数据库运行测试](../../internals/contributing/writing-code/unit-tests/index.md#running-unit-tests-settings)也是可能的（有时还是必要的）。在修改用户界面时，你需要[运行 Selenium 测试](../../internals/contributing/writing-code/unit-tests/index.md#running-selenium-tests)。

## 处理一个已批准的新特性

在本教程中，我们将以一个“虚构的已接受工单”作为案例来研究。以下是想象中的细节：

> **工单 #99999 – 允许制作吐司**
>
> Django 应提供一个函数 `django.shortcuts.make_toast()`，它返回 `'toast'`。

现在我们来实现这个特性以及相关的测试。

## 创建分支

在做任何改动之前，先为该工单创建一个新分支：

**Linux/macOS**

```console
$ git checkout -b ticket_99999
```

**Windows**

```text
...\> git checkout -b ticket_99999
```

分支名可以任你选择，“ticket_99999” 只是一个示例。在这个分支中所做的所有改动都专属于该工单，不会影响我们先前克隆的主代码副本。

## 为你的工单编写一些测试

在大多数情况下，一个贡献要被 Django 接受，就必须包含测试。对于缺陷修复类的贡献，这意味着要编写一个回归测试，以确保该缺陷日后永远不会被重新引入 Django。回归测试的写法应当使它在缺陷仍然存在时失败，在缺陷被修复后通过。对于包含新特性的贡献，你需要包含确保新特性正常工作的测试。它们同样应当在新特性不存在时失败，在实现之后通过。

做这件事的一个好方法是先编写新测试，然后再对代码做任何改动。这种开发风格称为[测试驱动开发](https://en.wikipedia.org/wiki/Test-driven_development)，既适用于整个项目，也适用于单个改动。写完测试后，你运行它们以确认它们确实失败（因为你还未修复那个缺陷或添加那个特性）。如果你的新测试没有失败，你就需要修正它们使它们失败。毕竟，一个无论缺陷是否存在都能通过的回归测试，对于防止该缺陷日后重现并没有多大帮助。

现在来看我们的动手示例。

### 为工单 #99999 编写一个测试

为了解决这个工单，我们会给 `django.shortcuts` 模块添加一个 `make_toast()` 函数。首先我们要写一个测试，尝试使用该函数并检查其输出看起来是否正确。

切换到 Django 的 `tests/shortcuts/` 文件夹，创建一个新文件 `test_make_toast.py`。添加以下代码：

```python
from django.shortcuts import make_toast
from django.test import SimpleTestCase

class MakeToastTests(SimpleTestCase):
    def test_make_toast(self):
        self.assertEqual(make_toast(), "toast")
```

这个测试检查 `make_toast()` 返回 `'toast'`。

> **但这测试看起来有点难……**
>
> 如果你以前从未接触过测试，乍看之下它们写起来可能有点难。幸运的是，测试是计算机编程中一个*非常*大的主题，所以外面有大量信息：
>
> - 关于为 Django 编写测试的良好入门，可以在[编写并运行测试](../../topics/testing/overview/index.md)文档中找到。
> - Dive Into Python（一本面向 Python 初学者的免费在线书）包含一个很棒的[单元测试入门](https://diveintopython3.net/unit-testing.html)。
> - 读完那些之后，如果你想要更有分量的内容好好啃一啃，还有 Python 的 [`unittest`](https://docs.python.org/3/library/unittest.html#module-unittest) 文档。

### 运行你的新测试

由于我们还没有对 `django.shortcuts` 做任何修改，我们的测试应该失败。让我们运行 `shortcuts` 文件夹中的所有测试，确认情况确实如此。`cd` 进入 Django 的 `tests/` 目录并运行：

**Linux/macOS**

```console
$ ./runtests.py shortcuts
```

**Windows**

```text
...\> runtests.py shortcuts
```

如果测试运行正确，你应当会看到一个与我们所添加的测试方法相对应的失败，错误如下：

```pytb
ImportError: cannot import name 'make_toast' from 'django.shortcuts'
```

如果所有测试都通过了，那么你就要确认自己是否把上面展示的新测试添加到了合适的文件夹和文件名下。

## 为你的工单编写代码

接下来我们将添加 `make_toast()` 函数。

切换到 `django/` 文件夹，打开 `shortcuts.py` 文件。在文件末尾添加：

```python
def make_toast():
    return "toast"
```

现在我们需要确认先前编写的测试能通过，这样才能看出我们添加的代码是否正常工作。再次切换到 Django 的 `tests/` 目录并运行：

**Linux/macOS**

```console
$ ./runtests.py shortcuts
```

**Windows**

```text
...\> runtests.py shortcuts
```

一切都应该通过。如果没有，请确认你把函数正确地添加到了正确的文件中。

## 第二次运行 Django 的测试套件

一旦你确认自己的改动和测试能正常工作，最好运行整个 Django 测试套件，以验证你的改动没有给 Django 的其他部分引入任何缺陷。虽然通过整个测试套件并不能保证你的代码没有缺陷，但它确实有助于发现许多否则可能被忽视的缺陷和回归问题。

要运行整个 Django 测试套件，`cd` 进入 Django 的 `tests/` 目录并运行：

**Linux/macOS**

```console
$ ./runtests.py
```

**Windows**

```text
...\> runtests.py 
```

## 编写文档

这是一个新特性，因此应当为它编写文档。打开 `docs/topics/http/shortcuts.txt` 文件，在文件末尾添加以下内容：

```rst
``make_toast()``
================

.. function:: make_toast()

.. versionadded:: 6.2

Returns ``'toast'``.
```

由于这个新特性将出现在即将发布的版本中，它也会被加入 Django 下一版本的发行说明。打开 `docs/releases/` 中最新版本的发行说明，撰写本文时是 `6.2.txt`。在 “Minor Features”（次要特性）标题下添加一条说明：

```rst
:mod:`django.shortcuts`
~~~~~~~~~~~~~~~~~~~~~~~

* The new :func:`django.shortcuts.make_toast` function returns ``'toast'``.
```

关于编写文档的更多信息，包括对 `versionadded` 那部分究竟是怎么回事的说明，请参阅[编写文档](../../internals/contributing/writing-documentation/index.md)。那个页面还说明了如何在本地构建一份文档副本，以便你预览将要生成的 HTML。

## 预览你的改动

现在是时候查看这个分支中所做的改动了。要暂存所有改动以便提交，请运行：

**Linux/macOS**

```console
$ git add --all
```

**Windows**

```text
...\> git add --all
```

然后显示你当前的 Django 副本（含你的改动）与本教程前面最初检出的那个修订版本之间的差异：

**Linux/macOS**

```console
$ git diff --cached
```

**Windows**

```text
...\> git diff --cached
```

使用方向键上下移动。

```diff
diff --git a/django/shortcuts.py b/django/shortcuts.py
index 7ab1df0e9d..8dde9e28d9 100644
--- a/django/shortcuts.py
+++ b/django/shortcuts.py
@@ -156,3 +156,7 @@ def resolve_url(to, *args, **kwargs):

     # Finally, fall back and assume it's a URL
     return to
+
+
+def make_toast():
+    return 'toast'
diff --git a/docs/releases/6.2.txt b/docs/releases/6.2.txt
index 7d85d30c4a..81518187b3 100644
--- a/docs/releases/6.2.txt
+++ b/docs/releases/6.2.txt
@@ -34,6 +34,11 @@
 Minor features
 --------------

+:mod:`django.shortcuts`
+~~~~~~~~~~~~~~~~~~~~~~~
+
+* The new :func:`django.shortcuts.make_toast` function returns ``'toast'``.
+
 :mod:`django.contrib.admin`
 ~~~~~~~~~~~~~~~~~~~~~~~~~~~

diff --git a/docs/topics/http/shortcuts.txt b/docs/topics/http/shortcuts.txt
index 7b3a3a2c00..711bf6bb6d 100644
--- a/docs/topics/http/shortcuts.txt
+++ b/docs/topics/http/shortcuts.txt
@@ -271,3 +271,12 @@ This example is equivalent to::
         my_objects = list(MyModel.objects.filter(published=True))
         if not my_objects:
             raise Http404("No MyModel matches the given query.")
+
+``make_toast()``
+================
+
+.. function:: make_toast()
+
+.. versionadded:: 6.2
+
+Returns ``'toast'``.
diff --git a/tests/shortcuts/test_make_toast.py b/tests/shortcuts/test_make_toast.py
new file mode 100644
index 0000000000..6f4c627b6e
--- /dev/null
+++ b/tests/shortcuts/test_make_toast.py
@@ -0,0 +1,7 @@
+from django.shortcuts import make_toast
+from django.test import SimpleTestCase
+
+
+class MakeToastTests(SimpleTestCase):
+    def test_make_toast(self):
+        self.assertEqual(make_toast(), 'toast')
```

预览完改动后，按 `q` 键返回命令行。如果差异看起来没问题，就该提交改动了。

## 提交改动

要提交改动：

**Linux/macOS**

```console
$ git commit
```

**Windows**

```text
...\> git commit
```

这会打开一个文本编辑器，供你输入提交信息。请遵循[提交信息指南](../../internals/contributing/committing-code/index.md#committing-guidelines)，并写下类似这样的信息：

```text
Fixed #99999 -- Added a shortcut function to make toast.
```

## 推送提交并创建拉取请求

提交改动之后，把它推送到你在 GitHub 上的分支副本（如果你的分支名不是 “ticket_99999”，请替换成你的分支名）：

**Linux/macOS**

```console
$ git push origin ticket_99999
```

**Windows**

```text
...\> git push origin ticket_99999
```

你可以访问 [Django GitHub 页面](https://github.com/django/django/)来创建拉取请求。你会在 “Your recently pushed branches”（你最近推送的分支）下看到你的分支。点击它旁边的 “Compare & pull request”。

请不要在本教程中这么做，但在接下来显示改动预览的那个页面上，你会点击 “Create pull request”。

## 后续步骤

恭喜，你已经学会了如何向 Django 提交拉取请求！你可能需要的更多高级技巧的细节在[使用 Git 和 GitHub](../../internals/contributing/writing-code/working-with-git/index.md)中。

现在你可以把这些技能好好用起来，帮助改进 Django 的代码库。

### 面向新贡献者的更多信息

在深入参与 Django 贡献之前，还有一些关于贡献的信息你大概应该看一看：

- 你应该务必阅读 Django 关于[认领工单和提交拉取请求](../../internals/contributing/writing-code/submitting-patches/index.md)的文档。它涵盖了 Trac 礼仪、如何为自己认领工单、期望的代码风格（代码和文档都包括）以及许多其他重要细节。
- 首次贡献者还应阅读 Django 的[首次贡献者文档](../../internals/contributing/new-contributors/index.md)。它对我们这些刚开始帮助 Django 的人有很多好建议。
- 读完这些之后，如果你还渴望了解更多关于贡献的信息，可以随时浏览 [Django 贡献文档](../../internals/contributing/index.md)的其余部分。它包含了大量有用的信息，应当是你回答各种疑问的首要出处。

### 找到你的第一个真实工单

看过其中一些信息之后，你就准备好出去寻找一个属于自己的工单来做贡献了。请特别留意带有 “easy pickings”（易上手）标记的工单。这些工单通常性质上简单得多，非常适合首次贡献者。一旦你熟悉了为 Django 做贡献，就可以开始处理更困难、更复杂的工单。

如果你只是想马上开始（没有人会怪你！），可以试着看看[没有分支的简单工单](https://code.djangoproject.com/query?status=new&status=reopened&has_patch=0&easy=1&col=id&col=summary&col=status&col=owner&col=type&col=milestone&order=priority)列表，以及[有分支但需要改进的简单工单](https://code.djangoproject.com/query?status=new&status=reopened&needs_better_patch=1&easy=1&col=id&col=summary&col=status&col=owner&col=type&col=milestone&order=priority)。如果你熟悉编写测试，也可以看看[需要测试的简单工单](https://code.djangoproject.com/query?status=new&status=reopened&needs_tests=1&easy=1&col=id&col=summary&col=status&col=owner&col=type&col=milestone&order=priority)列表。记得遵循 Django 关于[认领工单和提交分支](../../internals/contributing/writing-code/submitting-patches/index.md)的文档链接中提到的认领工单准则。

### 创建拉取请求之后呢？

一个工单有了分支之后，就需要由第二双眼睛来审查。提交拉取请求后，请更新工单元数据，把工单上的标记设置为 “has patch”（有补丁）、“doesn't need tests”（不需要测试）等，这样其他人就能找到它来审查。做贡献并不一定总意味着从零开始写代码。审查开放的拉取请求也是一种非常有帮助的贡献。详见[工单分类](../../internals/contributing/triaging-tickets/index.md)。
