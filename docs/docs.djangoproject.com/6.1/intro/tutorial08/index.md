---
source_url: https://docs.djangoproject.com/en/6.1/intro/tutorial08/
source_hash: sha256:296d71c173203be6808571c5dbf6d16e7e1a75fda8c273ce11808645dd5b3aa9
translated_at: 2026-12-03T16:06:17+08:00
translation_version: 1
---

# 编写你的第一个 Django 应用，第 8 部分

本教程从[教程 7](../tutorial07/index.md)结束的地方继续。我们已经构建好了投票应用，现在来看看第三方包。Django 的优势之一就是丰富的第三方包生态。这些由社区开发的包，可以用来快速增强应用的功能。

本教程将演示如何添加 [Django Debug Toolbar](https://pypi.org/project/django-debug-toolbar/)，一个常用的第三方包。近年来，Django Debug Toolbar 在 Django 开发者调查中一直位列最常用的第三方包前三名。

> **在哪里寻求帮助：**
>
> 如果你在学习本教程的过程中遇到困难，请前往 FAQ 的[获取帮助](https://docs.djangoproject.com/en/6.1/faq/help/)一节。

## 安装 Django Debug Toolbar

Django Debug Toolbar 是一个用于调试 Django Web 应用的有用工具。它是一个由社区组织 [Django Commons](https://github.com/django-commons) 维护的第三方包。这个工具栏通过提供展示当前请求与响应调试信息的面板，帮你理解应用是如何运作的，并找出问题所在。

要安装工具栏这样的第三方应用，你需要在已激活的虚拟环境中运行下面的命令来安装这个包。这与我们之前[安装 Django](https://docs.djangoproject.com/en/6.1/topics/install/#installing-official-release)的步骤类似。

**Linux/macOS**

```console
$ python -m pip install django-debug-toolbar
```

**Windows**

```text
...\> py -m pip install django-debug-toolbar
```

与 Django 集成的第三方包通常需要一些安装后的设置，才能与你的项目集成。通常你需要把这个包的 Django 应用加到 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 配置中。有些包还需要别的改动，例如修改你的 URLconf（`urls.py`）。

Django Debug Toolbar 需要几个设置步骤。请按照[它的安装指南](https://django-debug-toolbar.readthedocs.io/en/latest/installation.html)操作。本教程不再重复这些步骤，因为作为一个第三方包，它的更新节奏可能与 Django 不同。

安装完成后，当你浏览 `http://localhost:8000/admin/` 时，应该能在浏览器窗口右侧看到 DjDT 的“把手”。点击它即可打开调试工具栏，使用各个面板中的工具。关于各面板展示的内容，更多信息见[面板文档页](https://django-debug-toolbar.readthedocs.io/en/latest/panels.html)。

## 向他人求助

某个时刻你总会遇上问题，比如工具栏没有渲染出来。当这种情况发生、而你自己又解决不了时，你有几个选择。

1. 如果问题出在某个特定的包上，看看该包的文档里有没有排障指南或 FAQ。例如 Django Debug Toolbar 就有一个[技巧（Tips）章节](https://django-debug-toolbar.readthedocs.io/en/latest/tips.html)，列出了各种排障选项。
2. 在该包的问题跟踪器上搜索类似问题。Django Debug Toolbar 的在 [GitHub 上](https://github.com/django-commons/django-debug-toolbar/issues)。
3. 到 [Django 论坛](https://forum.djangoproject.com/)请教。
4. 加入 [Django Discord 服务器](https://chat.djangoproject.com)。

## 安装其他第三方包

还有多得多的第三方包，你可以在 Django 的绝佳资源 [Django Packages](https://djangopackages.org/) 上找到它们。

要判断该用哪些第三方包可能并不容易，这取决于你的需求和目标。有时用一个处于 alpha 阶段的包也无妨；另一些时候，你需要确认它已经可用于生产。[Adam Johnson 有一篇博客文章](https://adamj.eu/tech/2021/11/04/the-well-maintained-test/)，列出了一组可以判定某个包“维护良好”的特征。Django Packages 会展示其中一些特征的数据，比如该包最近一次更新的时间。

正如 Adam 在文章中所指出的，当你对其中某个问题的回答是“否”时，那正是一个可以做出贡献的机会。

## 接下来是什么？

入门教程到此结束。同时，你也许想看看关于[接下来该往哪走](../whatsnext/index.md)的一些指引。

如果你熟悉 Python 打包，并且有兴趣了解如何把 polls 变成一个“可复用的应用”，请查看[进阶教程：如何编写可复用的应用](../reusable-apps/index.md)。
