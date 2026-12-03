---
source_url: https://docs.djangoproject.com/en/6.1/glossary/
source_hash: sha256:199fabe7beb117c924d7a99fc02dc150b8d6ff07aaa180f6095218aaf350e3cb
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 术语表

**具体模型**

一个非抽象的[`abstract=False`](../ref/models/options/index.md#django.db.models.Options.abstract)模型。

**字段**

[模型](#term-model)上的一个属性；一个给定的字段通常直接映射到单个数据库列。

参见[模型](../topics/db/models/index.md)。

**通用视图**

一种高阶的[视图](#term-view)函数，它为视图开发中常见的惯用法或模式提供抽象/通用的实现。

参见[基于类的视图](../topics/class-based-views/index.md)。

**模型**

模型存储应用程序的数据。

参见[模型](../topics/db/models/index.md)。

**MTV**

“模型-模板-视图”；一种软件模式，风格与 MVC 类似，但能更好地描述 Django 的工作方式。

参见[常见问题条目](../faq/general/index.md#faq-mtv)。

**MVC**

[模型-视图-控制器](https://en.wikipedia.org/wiki/Model-view-controller)；一种软件模式。Django [在某种程度上遵循 MVC](../faq/general/index.md#faq-mtv)。

**项目**

一个 Python 包——即一个代码目录——包含 Django 实例的全部配置。其中包括数据库配置、Django 特有的选项以及应用特有的配置。

**属性**

也称为“托管属性”，是 Python 自 2.2 版起提供的一项特性。这是一种实现属性的巧妙方式：其用法类似属性访问，而实现使用的是方法调用。

参见[`property`](https://docs.python.org/3/builtins/functions.html#property)。

**查询集**

一个对象，表示要从数据库中获取的若干行数据。

参见[执行查询](../topics/db/queries/index.md)。

**slug**

某个东西的简短标签，只包含字母、数字、下划线或连字符。它们通常用于 URL。例如，在一个典型的博客条目 URL 中：

```text
https://www.djangoproject.com/weblog/2008/apr/12/spring/
```

最后那一段（`spring`）就是 slug。

**模板**

一段文本，充当表示数据时的格式化载体。模板有助于把数据的呈现与数据本身抽象开来。

参见[模板](../topics/templates/index.md)。

**视图**

负责渲染页面的函数。
