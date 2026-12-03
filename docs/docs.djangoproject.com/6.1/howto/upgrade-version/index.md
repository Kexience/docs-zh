---
source_url: https://docs.djangoproject.com/en/6.1/howto/upgrade-version/
source_hash: sha256:916b67ffc52b27886fd62350801466f963507e322a57a9d6f9b8c093c87da2f8
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 如何把 Django 升级到更新的版本

把 Django 升级到最新版本有若干好处：

- 可以使用新功能和改进。
- 缺陷得到修复。
- 较老的 Django 版本最终会停止接收安全更新（参见[受支持的版本](https://docs.djangoproject.com/en/6.1/internals/release-process/#supported-versions-policy)）。
- 每发布一个新版本就跟着升级，有助于让你的代码库保持最新，也让未来的升级更顺利。

> **有助于版本升级的工具**
>
> Django 拥有活跃的生态。在[社区生态](https://www.djangoproject.com/community/ecosystem/#upgrade-utilities) 页面上重点列出了一些自动化的升级辅助工具。

以下是一些值得考虑的事项，有助于让你的升级过程尽可能顺利。

## 必读内容

如果你这是第一次做升级，阅读[关于各类发布流程的指南](https://docs.djangoproject.com/en/6.1/internals/release-process/)会很有帮助。

之后，你应当熟悉新 Django 版本中所做的改动：

- 从你当前 Django 版本之后的第一个“final”版本开始，一直读到（并包含）你打算升级到的版本，逐个阅读每个版本的[发布说明](https://docs.djangoproject.com/en/6.1/releases/)。
- 查看相关版本的[弃用时间表](https://docs.djangoproject.com/en/6.1/internals/deprecation/)。

要特别留意向后不兼容的改动，以便清楚地了解成功升级需要做哪些事情。

如果跨多个功能版本升级（例如从 2.0 升到 2.2），通常逐个功能版本增量升级（2.0 → 2.1 → 2.2）比一次性做完每个功能版本的所有改动要容易。对每个功能版本，请使用最新的补丁版本（例如对 2.1，使用 2.1.15）。

从一个 LTS 升级到下一个 LTS 时，同样推荐这种增量升级的方式。

## 依赖

多数情况下，还需要把与 Django 相关的依赖也升级到最新版本。如果 Django 版本刚发布不久，或者你的某些依赖维护得不够好，那么你的一些依赖可能还不支持新的 Django 版本。在这些情况下，你可能得等到依赖发布新版本。

## 处理弃用警告

在升级之前，最好先解决项目在当前 Django 版本下产生的所有弃用警告。在升级前修掉这些警告，可以确保你了解代码中哪些地方需要改动。

在 Python 中，弃用警告默认是被静默的。你必须用 `-Wa` 命令行选项或 [`PYTHONWARNINGS`](https://docs.python.org/3/using/cmdline.html#envvar-PYTHONWARNINGS) 环境变量把它们打开。例如，要在运行测试时显示警告：

**Linux/macOS**

```console
$ python -Wa manage.py test
```

**Windows**

```text
...\> py -Wa manage.py test
```

如果你没有使用 Django 的测试运行器，可能还需要确保不会捕获控制台输出，否则会把弃用警告隐藏起来。例如，如果你使用 [pytest](https://docs.pytest.org/)：

```console
$ PYTHONWARNINGS=always pytest tests --capture=no
```

在继续升级流程之前，先把当前 Django 版本下的所有弃用警告解决掉。

第三方应用为了支持多个 Django 版本，可能会使用已弃用的 API，因此你所安装的包中出现弃用警告并不一定意味着有问题。如果某个包不支持最新的 Django 版本，可以考虑给它提一个 issue 或发一个 pull request。

## 安装

准备好之后，就该[安装新的 Django 版本](../../topics/install/index.md)了。如果你使用的是[`虚拟环境`](https://docs.python.org/3/library/venv.html#module-venv)，而且这是一次大版本升级，你可能想先搭建一个装好所有依赖的新环境。

如果你是用 [pip](https://pip.pypa.io/) 安装的 Django，可以使用 `--upgrade` 或 `-U` 标志：

**Linux/macOS**

```console
$ python -m pip install -U Django
```

**Windows**

```text
...\> py -m pip install -U Django
```

## 测试

新环境搭好之后，[运行完整的测试套件](../../topics/testing/overview/index.md) 来检验你的应用。同样，打开弃用警告会很有用，这样它们就会显示在测试输出中（如果你用 `manage.py runserver` 手动测试应用，也可以使用该标志）：

**Linux/macOS**

```console
$ python -Wa manage.py test
```

**Windows**

```text
...\> py -Wa manage.py test
```

运行完测试之后，修掉所有失败。趁你对发布说明还记忆犹新，这也可能是重构代码、消除所有弃用警告从而利用 Django 新功能的好时机。

如果你要升级到 alpha、beta 或候选发布版本，请参阅我们关于[如何测试 Django 预发布版本](https://docs.djangoproject.com/en/6.1/internals/contributing/bugs-and-features/#testing-pre-releases) 的指南，其中有更多关于发现回归和报告缺陷的具体提示。

## 部署

当你充分确信应用能在新的 Django 版本下正常工作后，就可以继续[部署](../deployment/index.md)升级后的 Django 项目了。

如果你使用了 Django 提供的缓存，升级后应考虑清空缓存。否则你可能会遇到问题，例如，如果你缓存的是经过 pickle 序列化的对象，因为这些对象并不保证在不同 Django 版本之间保持 pickle 兼容。过去就出现过一次不兼容的例子：缓存经过 pickle 序列化的 [`HttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse) 对象，无论是直接缓存还是通过 [`cache_page()`](../../topics/cache/index.md#django.views.decorators.cache.cache_page) 装饰器间接缓存。
