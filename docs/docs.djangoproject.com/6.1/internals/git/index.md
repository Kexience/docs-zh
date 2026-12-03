---
source_url: https://docs.djangoproject.com/en/6.1/internals/git/
source_hash: sha256:8d980eeea72167f90db529fb9a13d5554d5c62148b9d4121123095f186ad7721
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# Django 源代码仓库

把 Django 应用部署到真实的生产环境时，你几乎总是应该使用 [Django 的官方打包发行版](https://www.djangoproject.com/download/)。

不过，如果你想试用即将发布的版本中仍在开发中的代码，或者想为 Django 的开发做贡献，你就需要获取 Django 源代码仓库的一份克隆。

本文介绍代码仓库的布局方式，以及如何在其中查找东西并与之打交道。

## 高层概览

Django 源代码仓库使用 [Git](https://git-scm.com/) 来跟踪代码随时间的变更，因此你需要在计算机上装有 Git 客户端（一个名为 `git` 的程序），并且最好熟悉 Git 的基本工作原理。

Git 的网站提供适用于各种操作系统的下载。该站点还包含大量[文档](https://git-scm.com/doc)。

Django 的 Git 仓库位于网上：[github.com/django/django](https://github.com/django/django)。它包含所有 Django 发行版的完整源代码，你可以在线浏览。

Git 仓库包含若干个[分支](https://github.com/django/django/branches)：

- `main` 包含主要的开发中代码，它将成为 Django 的下一个打包发行版。大部分开发活动都集中在这里。
- `stable/A.B.x` 是进行发行准备工作的分支。它们也用于在某个功能版本首次发布之后按需发布的缺陷修复版本和安全版本。

Git 仓库还包含[标签](https://github.com/django/django/tags)。自 1.0 版以来，这些标签就是用于生成打包的 Django 发行版的确切修订版本。

`archive/` 前缀下还存在若干标签，指向[已归档的工作](#archived-feature-development-work)。

[Djangoproject.com](https://www.djangoproject.com/) 网站的源代码可以在 [github.com/django/djangoproject.com](https://github.com/django/djangoproject.com) 找到。

## main 分支

如果你想试用 Django 下一个发行版中仍在开发中的代码，或者想通过修复缺陷、开发新功能来为 Django 做贡献，你就需要从 main 分支获取代码。

> **注意**
>
> 在 2021 年 3 月之前，main 分支被称为 `master`。

请注意，这样会获取*全部* Django 内容：除了包含 Python 代码的顶层 `django` 模块之外，你还会得到一份 Django 文档、测试套件、打包脚本以及其他杂项内容的副本。在你的克隆中，Django 的代码会以一个名为 `django` 的目录形式存在。

要配合你自己的应用试用开发中的代码，请把存放克隆的目录加入你的 Python 导入路径。这样，查找 Django 的 `import` 语句就会在你的克隆中找到 `django` 模块。

如果你打算参与 Django 代码的开发（比如修复缺陷或开发新功能），你大概可以从这里停止阅读，转而去看[为 Django 做贡献的文档](../contributing/index.md)，其中介绍了偏好的代码风格以及如何生成和提交补丁等内容。

## 稳定分支

Django 使用分支来为 Django 的发行做准备。每个大版本系列都有自己的稳定分支。

这些分支在仓库中表现为 `stable/A.B.x` 分支，会在第一个 alpha 版本被打上标签之后立即创建。

例如，在 *Django 1.5 alpha 1* 被打上标签之后，就立即创建了 `stable/1.5.x` 分支，之后为准备 1.5 最终版本所做的所有工作都在那里进行。

这些分支还提供缺陷修复和安全支持，详见[受支持的版本](../release-process/index.md#supported-versions-policy)。

例如，在 Django 1.5 发布之后，`stable/1.5.x` 分支只接收安全问题和严重稳定性缺陷的修复，这些修复最终会以 Django 1.5.1 等版本发布；`stable/1.4.x` 分支只接收安全问题和数据丢失问题的修复；而 `stable/1.3.x` 分支不再接收任何更新。

> **历史信息**
>
> 这套处理 `stable/A.B.x` 分支的策略从 Django 1.5 发行周期开始采用。
>
> 在此之前，这些分支要到发行之后才创建，稳定化工作在主仓库分支上进行。因此，在最终版本发布之前，无法提交任何为 Django 下一个版本开发新功能的工作。
>
> 例如，在 Django 1.3 发布后不久创建了 `stable/1.3.x` 分支。该发行版的官方支持已经到期，因此它不再由 Django 项目直接维护。不过，该分支以及其他所有同名分支仍然存在，有兴趣的社区成员偶尔会用它们为旧的 Django 发行版提供非官方支持。

## 标签

每个 Django 发行版都由发布者打上标签并签名。

这些标签可以在 GitHub 的[标签](https://github.com/django/django/tags)页面找到。

### 已归档的功能开发工作

> **历史信息**
>
> 自 Django 于 2012 年迁移到 Git 以来，任何人都可以克隆仓库并创建自己的分支，从而不再需要在源代码仓库中保留官方分支。
>
> 下面这一节主要在你探索仓库历史时有用，例如你想了解某些功能是如何设计的。

功能开发分支本质上往往是临时的。有些产出了成功的功能，被合并回 Django 的 main 分支并成为官方发行版的一部分，而有些则没有；无论哪种情况，到了某个时候该分支就不再有任何开发者积极工作了。此时该分支就被视为已关闭。

Django 过去使用 Subversion 版本控制系统维护，该系统没有表示这种情况的标准做法。作为一种替代方案，Django 中已关闭且不再维护的分支被移入 `attic`。

`archive/` 前缀下存在若干标签，用于保留对这项以及其他具有历史意义工作的引用。

以下 `archive/attic/` 前缀下的标签指向一些分支的末端，这些分支的代码最终成为了 Django 本身的一部分：

- `boulder-oracle-sprint`：为 Django 的对象关系映射器增加了对 Oracle 数据库的支持。自 1.0 版以来，这一直是 Django 的一部分。
- `gis`：为 Django 的对象关系映射器增加了地理/空间查询支持。自 1.0 版以来，它作为捆绑应用 `django.contrib.gis` 成为 Django 的一部分。
- `i18n`：为 Django 增加了[国际化支持](../../topics/i18n/index.md)。自 0.90 版以来，这一直是 Django 的一部分。
- `magic-removal`：对 Django 对象关系映射器的内部实现和公开 API 进行的一次大规模重构。自 0.95 版以来，这一直是 Django 的一部分。
- `multi-auth`：对 [Django 捆绑的认证框架](../../topics/auth/index.md)进行的一次重构，增加了对[认证后端](../../topics/auth/customizing/index.md#authentication-backends)的支持。自 0.95 版以来，这一直是 Django 的一部分。
- `new-admin`：对 [Django 捆绑的管理应用](../../ref/contrib/admin/index.md)进行的一次重构。它从 0.91 版起成为 Django 的一部分，但在 Django 1.0 发布之前被另一次重构（见下一项）所取代。
- `newforms-admin`：对 Django 捆绑的管理应用进行的第二次重构。它从 1.0 版起成为 Django 的一部分，并且是 `django.contrib.admin` 当前形态的基础。
- `queryset-refactor`：对 Django 对象关系映射器内部实现的一次重构。它从 1.0 版起成为 Django 的一部分。
- `unicode`：对 Django 内部实现的一次重构，以使 Django 及 Django 应用内部的大多数地方一致地使用基于 Unicode 的字符串。它从 1.0 版起成为 Django 的一部分。

此外，以下 `archive/attic/` 前缀下的标签指向一些分支的末端，这些分支已被关闭，但其代码从未合并进 Django，它们要实现的功能也从未完成：

- `full-history`
- `generic-auth`
- `multiple-db-support`
- `per-object-permissions`
- `schema-evolution`
- `schema-evolution-ng`
- `search-api`
- `sqlalchemy`

最后，在 `archive/` 前缀下，仓库还包含 `soc20XX/<project>` 标签，指向 2009 年和 2010 年 Google Summer of Code 项目中参与 Django 工作的学生所用分支的末端。
