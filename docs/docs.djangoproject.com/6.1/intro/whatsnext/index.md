---
source_url: https://docs.djangoproject.com/en/6.1/intro/whatsnext/
source_hash: sha256:ae69fd55c7b3a46ee3d39befbaf31fc0ead246e3b5b0dc95b0b61f1b9afc9774
translated_at: 2026-12-03T16:06:17+08:00
translation_version: 1
---

# 接下来读什么

看来你已经读完了所有[入门材料](../index.md)，并决定继续使用 Django。这份入门材料只是触及了皮毛（事实上，如果你把每个字都读了，也只读了全部文档的约 5%）。

那么接下来呢？

嗯，我们一向是“做中学”的坚定拥护者。到这一步，你掌握的知识应该足够开始自己的项目、随便折腾了。等你需要学新东西时，再回到文档来。外面的[ Django 生态](https://www.djangoproject.com/community/ecosystem/)也很大，社区创造了许多东西等着你去探索。

我们在让 Django 文档更有用、更清晰、尽可能完整上投入了大量精力。本文余下的部分会进一步说明文档是如何组织的，以便你能充分利用它。

（对，这是关于文档的文档。放心，我们没打算再写一份“如何阅读这份关于文档的文档”的文档。）

## 查找文档

Django 的文档*非常*多——将近 450,000 词，而且还在增加——所以有时找东西挺费劲。一个好的起点是[索引](https://docs.djangoproject.com/en/6.1/genindex/)。我们也推荐使用内置的搜索功能。

或者，你就四处逛逛吧！

## 文档是如何组织的

Django 的主要文档被分成若干“块”，用来满足不同的需求：

- [入门材料](../index.md)面向 Django 新手——或者 Web 开发新手。它不深入讲任何东西，而是从较高层面展示“用 Django 开发是什么感觉”。
- 另一方面，[专题指南](https://docs.djangoproject.com/en/6.1/topics/)深入 Django 的各个部分。其中有关于 Django [模型系统](https://docs.djangoproject.com/en/6.1/topics/db/)、[模板引擎](https://docs.djangoproject.com/en/6.1/topics/templates/)、[表单框架](https://docs.djangoproject.com/en/6.1/topics/forms/)等等的完整指南。

  这大概是你想花大部分时间的地方；如果你把这些指南过一遍，出来时应该就掌握了关于 Django 的几乎所有知识。
- Web 开发往往广而不深——问题横跨许多领域。我们写了一套[操作指南](https://docs.djangoproject.com/en/6.1/howto/)，回答常见的“我该怎么做……？”问题。在这里你能找到[用 Django 生成 PDF](https://docs.djangoproject.com/en/6.1/howto/outputting-pdf/)、[编写自定义模板标签](https://docs.djangoproject.com/en/6.1/howto/custom-template-tags/)等内容。

  非常常见的问题的答案也能在 [FAQ](https://docs.djangoproject.com/en/6.1/faq/) 里找到。
- 指南和操作指南并不覆盖 Django 中的每一个类、函数和方法——在你学习的时候，那会让人不堪重负。关于各个类、函数、方法和模块的细节放在[参考](https://docs.djangoproject.com/en/6.1/ref/)里。想查某个函数的细节或者你需要的任何东西，就去那里找。
- 如果你有兴趣把项目部署到公开使用，我们的文档里有针对各种部署方案的[若干指南](https://docs.djangoproject.com/en/6.1/howto/deployment/)，还有一份[部署检查清单](https://docs.djangoproject.com/en/6.1/howto/deployment/checklist/)，列出一些你需要考虑的事情。
- 最后，还有一些通常与大多数开发者无关的“专门”文档，包括面向想给 Django 本身添加代码的人的[发布说明](https://docs.djangoproject.com/en/6.1/releases/)和[内部文档](https://docs.djangoproject.com/en/6.1/internals/)，以及[一些别处放不下的东西](https://docs.djangoproject.com/en/6.1/misc/)。

## 文档是如何更新的

正如 Django 代码库每天都在开发和改进，我们的文档也在持续改进。我们改进文档有几个原因：

- 做内容修正，比如语法/拼写错误的更正。
- 给需要扩充的既有章节添加信息和/或示例。
- 为尚未记录的 Django 特性补上文档。（这类特性的清单在缩短，但仍然存在。）
- 随着新特性的加入，或者 Django API 或行为的改变，为新特性添加文档。

Django 的文档与代码保存在同一个版本控制系统中。它位于我们 Git 仓库的 [docs](https://github.com/django/django/blob/main/docs) 目录里。网上的每一份文档都是仓库里的一个独立文本文件。

## 从哪里获取文档

你可以通过几种方式阅读 Django 文档。按推荐程度排列如下：

### 在网站上

最新版本的 Django 文档位于 [https://docs.djangoproject.com/en/dev/](https://docs.djangoproject.com/en/dev/)。这些 HTML 页面是根据版本控制中的文本文件自动生成的。这意味着它们反映的是 Django 的“最新最全”——包含最新的更正和补充，并讨论最新的 Django 特性，而这些特性可能只有 Django 开发版的用户才能用上。（见下面的[版本之间的差异](#differences-between-doc-versions)。）

我们鼓励你通过[工单系统](https://code.djangoproject.com/)提交修改、更正和建议，帮助改进文档。Django 开发者会积极关注工单系统，并利用你的反馈为所有人改进文档。

不过要注意，工单应当明确与文档相关，而不是提出宽泛的技术支持问题。如果你需要针对自己这套 Django 配置的帮助，请改用 [Django 论坛](https://forum.djangoproject.com/)或 [Django Discord 服务器](https://chat.djangoproject.com)。

### 纯文本形式

为了离线阅读，或者只是为了方便，你可以以纯文本形式阅读 Django 文档。

如果你使用的是 Django 官方发行版，代码的压缩包（tarball）里包含一个 `docs/` 目录，里面有该发行版的全部文档。

如果你使用的是 Django 开发版（也就是 main 分支），`docs/` 目录里包含全部文档。你可以更新 Git 检出以获取最新的改动。

利用文本文档的一种低技术手段，是用 Unix 的 `grep` 工具在全部文档中搜索某个短语。例如，下面这条命令会显示 “max_length” 这个短语在 Django 任何文档中的每一次出现：

**Linux/macOS**

```console
$ grep -r max_length /path/to/django/docs/
```

**Windows**

```text
...\> grep -r max_length \path\to\django\docs\
```

### 本地 HTML 形式

按照下面几步，你可以得到一份本地的 HTML 文档副本：

- Django 的文档使用一个名为 [Sphinx](https://www.sphinx-doc.org/) 的系统从纯文本转换为 HTML。你需要安装 Sphinx，可以从 Sphinx 网站下载安装包安装，也可以用 `pip`：

  **Linux/macOS**

  ```console
  $ python -m pip install Sphinx
  ```

  **Windows**

  ```text
  ...\> py -m pip install Sphinx
  ```

- 然后，用自带的 `Makefile` 把文档转换成 HTML：

  ```console
  $ cd path/to/django/docs
  $ make html
  ```

  为此你需要安装 [GNU Make](https://www.gnu.org/software/make/)。

  如果你在 Windows 上，也可以改用自带的批处理文件：

  ```bat
  cd path\to\django\docs
  make.bat html
  ```

- HTML 文档会被放到 `docs/_build/html` 中。

## 版本之间的差异

Git 仓库 main 分支上的文本文档包含“最新最全”的改动和补充。这些改动包括为 Django 下一个[功能版本](https://docs.djangoproject.com/en/6.1/internals/release-process/#term-Feature-release)准备的新特性的文档。正因如此，有必要说明我们突出 Django 近期改动和补充的政策。

我们遵循这样的政策：

- [https://docs.djangoproject.com/en/dev/](https://docs.djangoproject.com/en/dev/) 上的开发文档来自 main 分支。这些文档对应最新的功能版本，外加此后框架中新增/变更的所有特性。
- 当我们给 Django 开发版添加特性时，会在同一个 Git 提交中更新文档。
- 为了区分文档中的特性改动/新增，对于尚未发布的 Django 版本，我们使用“New in Django Development version”这一说法；对于已发布的版本，则使用“New in version X.Y”。
- 文档的修正和改进可能会由合并者酌情回溯到最后几个发布分支；不过，一旦某个 Django 版本[不再受支持](https://docs.djangoproject.com/en/6.1/internals/release-process/#supported-versions-policy)，该版本文档就不会再有任何更新。
- [文档主页](https://docs.djangoproject.com/en/dev/)包含指向以往版本文档的链接。请务必使用与你在用的 Django 版本相对应的文档！
