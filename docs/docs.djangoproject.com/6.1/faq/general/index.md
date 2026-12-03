---
source_url: https://docs.djangoproject.com/en/6.1/faq/general/
source_hash: sha256:0113c8a29a8aee7b08d083f8874f8b9b623ceb19ce5feb550c2041531f314a20
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 常见问题：概述

## 这个项目为什么存在？

Django 源于一个非常实际的需求：World Online 是一家报纸的网站运营部门，负责在新闻截稿期限的压力下构建高强度的 Web 应用。在节奏飞快的新闻编辑室里，World Online 常常只有几个小时的时间，把一个复杂的 Web 应用从概念做到公开发布。

与此同时，World Online 的 Web 开发者在遵循 Web 开发最佳实践方面一直是彻头彻尾的完美主义者。

2003 年秋天，World Online 的开发者（Adrian Holovaty 和 Simon Willison）抛弃了 PHP，开始用 Python 开发自己的网站。当他们构建 Lawrence.com 这样内容丰富、交互性强的站点时，他们开始提炼出一个通用的 Web 开发框架，让他们能越来越快地构建 Web 应用。他们不断地调整这个框架，在两年间持续添加改进。

2005 年夏天，World Online 决定把最终形成的软件 Django 开源。如果没有一大批开源项目——只举几个例子，[Apache](https://httpd.apache.org/)、[Python](https://www.python.org/) 和 [PostgreSQL](https://www.postgresql.org/)——Django 就不可能存在，我们非常高兴能够回馈开源社区。

## “Django”是什么意思，怎么读？

Django 得名于 [Django Reinhardt](https://en.wikipedia.org/wiki/Django_Reinhardt)，一位活跃于 20 世纪 30 年代到 50 年代初的吉普赛爵士（jazz manouche）吉他手。直到今天，他仍被认为是有史以来最伟大的吉他手之一。

听听他的音乐吧。你会喜欢的。

Django 读作 **JANG**-oh，与 FANG-oh 押韵。“D”不发音。

我们还录制了一段[发音音频片段](https://www.red-bean.com/~adrian/django_pronunciation.mp3)。

## Django 稳定吗？

是的，它相当稳定。Disqus、Instagram、Pinterest 和 Mozilla 这样的公司已经使用 Django 多年。基于 Django 构建的站点经受住了每秒超过 5 万次点击的流量高峰。

## Django 能扩展吗？

可以。与开发时间相比，硬件很便宜，所以 Django 的设计就是要利用你能投入的尽可能多的硬件。

Django 使用“共享一切皆无”（shared-nothing）架构，这意味着你可以在任何层级添加硬件——数据库服务器、缓存服务器或 Web/应用服务器。

该框架清晰地分离了数据库层和应用层等组件。它还自带一个简单而强大的[缓存框架](../../topics/cache/index.md)。

## 谁在背后维护它？

Django 最初是在 World Online 开发的，那是美国堪萨斯州劳伦斯市一家报纸的 Web 部门。Django 现在由一个国际性的[志愿者团队](https://www.djangoproject.com/foundation/teams/)运营。

## Django 的许可是什么？

Django 在[三条款 BSD 许可证](https://github.com/django/django/blob/main/LICENSE)下分发。这是一个开源许可证，授予修改和再分发 Django 的广泛权限。

## Django 为什么包含 Python 的许可证文件？

Django 包含了来自 Python 标准库的代码。Python 在宽松的开源许可证下分发。为符合 Python 的条款，Django 中附带了一份[Python 许可证的副本](https://github.com/django/django/blob/main/LICENSE.python)。

## 哪些站点在用 Django？

[BuiltWithDjango.com](https://builtwithdjango.com/projects/) 提供了一个不断增长的由 Django 驱动的站点列表。

## Django 看起来是一个 MVC 框架，但你们把 Controller 叫作“view”，把 View 叫作“template”。为什么不用标准的名称？

嗯，这些标准名称本身就有争议。

在我们对 MVC 的诠释中，“view”描述的是呈现给用户的数据。它不一定是数据*看起来如何*，而是呈现*哪些*数据。视图描述的是*你看到哪些数据*，而不是*你如何看到它*。这是一个微妙的区别。

所以在我们这里，“view”是某个特定 URL 对应的 Python 回调函数，因为这个回调函数描述了呈现哪些数据。

此外，把内容与呈现分离是明智的——这就轮到模板出场了。在 Django 中，“view”描述呈现哪些数据，但视图通常会委托给模板，由模板描述数据*如何*呈现。

那“controller”又处在什么位置呢？在 Django 这里，它可能就是框架本身：那套根据 Django URL 配置把请求发送到相应视图的机制。

如果你喜欢缩写，你也许会说 Django 是一个“MTV”框架——也就是“model”（模型）、“template”（模板）和“view”（视图）。这样的划分合理得多。

归根结底，重要的是把事情做成。而且，不管这些东西怎么命名，Django 都以对我们来说最合乎逻辑的方式把事情做成。

## <Framework X> 有 <feature Y> 功能——为什么 Django 没有？

我们很清楚外面还有其他出色的 Web 框架，我们也不反对在合适的时候借鉴想法。不过，Django 之所以被开发出来，恰恰是因为我们对现状不满，所以请注意，“因为 <Framework X> 这么做”不足以成为给 Django 添加某个特性的充分理由。

## 你们为什么从零编写整个 Django，而不是使用其他 Python 库？

Django 最初编写时，Adrian 和 Simon 花了不少时间研究当时可用的各种 Python Web 框架。

在我们看来，它们没有一个完全达到标准。

我们很挑剔。你甚至可以称我们为完美主义者。（而且还带着截止期限。）

随着时间的推移，我们偶然发现了一些开源库做了我们已经实现过的事情。看到别人用类似的方式解决类似的问题令人安心，但整合外部代码已经太晚了：我们已经在多个生产环境中编写、测试并实现了自己的框架组件——而我们自己的代码令人愉快地满足了我们的需求。

不过，在大多数情况下，我们发现现有的框架/工具不可避免地存在某种根本性的、致命的缺陷，让我们心里不舒服。没有一个工具百分之百符合我们的理念。

就像我们说的：我们很挑剔。

我们在[设计理念页面](../../misc/design-philosophies/index.md)上记录了我们的理念。

## Django 是内容管理系统（CMS）吗？

不，Django 不是 CMS，也不是任何形式的“开箱即用的产品”。它是一个 Web 框架；是一个让你构建网站的程序设计工具。

例如，把 Django 与 [Drupal](https://www.drupal.org/) 之类的东西相比没有太大意义，因为 Django 是你用来*创建* Drupal 之类东西的工具。

是的，Django 的自动管理站点非常棒，也很省时间——但管理站点只是 Django 框架的一个模块。此外，尽管 Django 为构建“CMS 式”应用提供了特别的便利，这并不意味着它就不适合构建“非 CMS 式”的应用（不管那是什么意思！）。

## 我怎么下载 Django 文档以便离线阅读？

Django 文档在每个 Django tar 包发行版的 `docs` 目录中都有提供。这些文档是 reST（reStructuredText）格式，每个文本文件对应 Django 官方网站上的一个网页。

由于文档[存放在版本控制中](https://github.com/django/django/blob/main/docs)，你可以像浏览代码改动一样浏览文档改动。

严格来说，Django 站点上的文档是由这些 reST 文档的最新开发版本生成的，所以 Django 站点上的文档可能比最新 Django 发行版附带的文档提供更多信息。

## 我怎么引用 Django？

很难给出一个官方的引用格式，原因有两个：引用格式在不同出版物之间差异极大，而且软件的引用标准至今仍有争议。

例如，[APA 风格](https://apastyle.apa.org/)会要求写成这样：

```text
Django (Version 1.5) [Computer Software]. (2013). Retrieved from https://www.djangoproject.com/.
```

不过，唯一真正的指南是你的出版方会接受什么，所以去弄一份那些指南，尽可能把空缺填上。

如果你的参考文献风格指南要求出版方名称，就用“Django Software Foundation”。

如果你需要出版地点，就用“Lawrence, Kansas”。

如果你需要网址，就用 [https://www.djangoproject.com/](https://www.djangoproject.com/)。

如果你需要名称，就只用“Django”，不加任何标语。

如果你需要出版日期，就用你所引用版本的发行年份（例如，v1.5 用 2013）。

## 在哪里能找到更多 Django 资源？

指导委员会（Steering Council）在 [https://www.djangoproject.com/community/ecosystem/](https://www.djangoproject.com/community/ecosystem/) 维护着一批 Django 第三方包、组织和资源。

那个页面将会更新，以包含指向各种 Django 内容的链接，例如播客、视频、会议、博客、书籍和学习资源。它还会收录流行的、健壮的、由社区维护的包。
