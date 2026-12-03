---
source_url: https://docs.djangoproject.com/en/6.1/topics/performance/
source_hash: sha256:2dd6ce1c4079439e502ef8f1db5471461ef8bb40088a2311a1454bb73e4c5ee3
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 性能与优化

本文概述了一些技术和工具，可以帮助你的 Django 代码运行得更高效——更快，并且占用更少的系统资源。

## 引言

一般来说，人们首先关心的是写出*能工作*的代码，其逻辑能按要求产生预期的输出。然而有时候，仅仅这样还不足以让代码像人们希望的那样*高效*地工作。

在这种情况下，需要一些东西——在实践中往往是一组东西——来改善代码的性能，同时不改变、或只以最小程度改变其行为。

## 通用方法

### 你是在*为*什么做优化？

清楚地了解你所说的“性能”指什么很重要。它并非只有一个指标。

更快的速度可能是程序最显而易见的目标，但有时人们追求的是其他方面的性能改进，例如更低的内存占用，或对数据库、网络更少的需求。

一个方面的改进往往也会带来另一个方面的性能改善，但并非总是如此；有时甚至可能以另一个方面为代价。例如，程序速度的提升可能会导致它使用更多内存。更糟的是，它可能适得其反——如果速度提升是如此耗费内存，以至于系统开始内存耗尽，那你造成的伤害就大于好处了。

还有其他权衡需要考虑。你自己的时间是一种宝贵的资源，比 CPU 时间更珍贵。有些改进可能太难以致不值得实施，或者可能影响代码的可移植性或可维护性。并非所有性能改进都值得付出努力。

所以，你需要知道你追求的是哪些性能改进，也需要知道你有充分的理由朝这个方向努力——为此你需要：

### 性能基准测试

仅仅猜测或假设你的代码中低效之处在哪里是不够的。

#### Django 工具

[django-debug-toolbar](https://pypi.org/project/django-debug-toolbar/) 是一个非常方便的工具，可以让你深入了解代码在做什么，以及它花了多少时间在做这些事情。特别是，它可以向你展示你的页面生成的所有 SQL 查询，以及每个查询花了多长时间。

工具栏也提供第三方面板，可以（例如）报告缓存性能和模板渲染时间。

#### 第三方服务

有许多免费服务可以从远程 HTTP 客户端的角度分析并报告你网站页面的性能，实际上是在模拟真实用户的体验。

这些服务无法报告你代码的内部情况，但可以提供关于网站整体性能的有用洞察，包括那些在 Django 环境内部无法充分度量的方面。

还有几种付费服务执行类似的分析，其中一些了解 Django，并能与你的代码库集成，从而更全面地剖析其性能。

### 从一开始就做对

有些优化工作涉及解决性能缺陷，但有些工作可以内置于你本来就会做的事情之中，作为你在开始考虑改进性能之前就应该采纳的良好实践的一部分。

在这方面，Python 是一门非常适合使用的语言，因为看起来优雅、感觉正确的解决方案通常就是性能最好的方案。与大多数技能一样，学会什么“看起来正确”需要练习，但最有用的准则之一是：

#### 在合适的层次上工作

Django 提供了许多不同的处理方式，但仅仅因为可以用某种方式做某事，并不意味着它是最合适的方式。例如，你可能发现可以在 `QuerySet` 中、在 Python 中，或在模板中计算同样的东西——比如一个集合中的项数。

然而，在较低的层次而不是较高的层次上做这项工作几乎总是更快。在较高的层次上，系统必须通过多层抽象和层层机制来处理对象。

也就是说，数据库通常能比 Python 更快地做事情，而 Python 能比模板语言更快地做事情：

```python
# QuerySet operation on the database
# fast, because that's what databases are good at
my_bicycles.count()

# counting Python objects
# slower, because it requires a database query anyway, and processing
# of the Python objects
len(my_bicycles)
```

```html+django
<!--
Django template filter
slower still, because it will have to count them in Python anyway,
and because of template language overheads
-->
{{ my_bicycles|length }}
```

一般来说，最适合这项工作的层次是你写起代码来最自在的最低层次。

> **注意**
>
> 上面的示例仅仅是示意性的。
>
> 首先，在真实情况下你需要考虑计数前后发生了什么，才能算出*在那个特定上下文中*的最优做法。数据库优化文档描述了 [一个在模板中计数反而更好的案例](../db/optimization/index.md#overuse-of-count-and-exists)。
>
> 其次，还有其他选项需要考虑：在真实情况下，`{{
> my_bicycles.count }}` 直接从模板调用 `QuerySet` 的 `count()` 方法，可能是最合适的选择。

## 缓存

计算一个值往往是昂贵的（也就是说，耗资源且慢），因此把这个值保存到可快速访问的缓存中、以备下次需要时使用，可能会有巨大的好处。

这是一项足够重要且强大的技术，因此 Django 包含了一个全面的缓存框架，以及其他较小的缓存功能。

### [缓存框架](../cache/index.md)

Django 的 [缓存框架](../cache/index.md) 通过保存动态内容，使其无需为每个请求重新计算，从而提供了非常显著的性能提升机会。

为方便起见，Django 提供了不同的缓存粒度级别：你可以缓存特定视图的输出，或只缓存那些难以生成的部分，甚至整个站点。

不应把实现缓存视为改善写得糟糕、性能低下的代码的替代方案。它是产出高性能代码的最后几步之一，而不是一条捷径。

### [`cached_property`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.functional.cached_property)

经常需要多次调用某个类实例的方法。如果那个函数很昂贵，那么这样做就是浪费。

使用 [`cached_property`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.functional.cached_property) 装饰器可以保存属性返回的值；下次在该实例上调用该函数时，它会返回保存的值而不是重新计算。注意这只对仅以 `self` 作为唯一参数的方法有效，并且它会把该方法变成一个属性。

某些 Django 组件也有自己的缓存功能；这些将在下面与那些组件相关的章节中讨论。

## 理解惰性

*惰性*是一种与缓存互补的策略。缓存通过保存结果来避免重复计算；惰性则把计算推迟到真正需要时才进行。

惰性让我们能够在事物被实例化之前、甚至在能够实例化它们之前就引用它们。这有许多用途。

例如，[惰性翻译](../i18n/translation/index.md#lazy-translations) 可以在目标语言尚不清楚时使用，因为它直到真正需要翻译后的字符串时（例如在渲染的模板中）才会发生。

惰性也是一种通过尽量避免工作来节省精力的方式。也就是说，惰性的一个方面就是在必须做之前什么都不做，因为最终它可能并不必要。因此，惰性可以有性能上的影响，而且相关工作越昂贵，通过惰性可以获得的收益就越多。

Python 提供了许多用于惰性求值的工具，特别是通过 [生成器](https://docs.python.org/3/glossary.html#term-generator) 和 [生成器表达式](https://docs.python.org/3/glossary.html#term-generator-expression) 结构。值得读一读关于 Python 中惰性的资料，以便发现代码中使用惰性模式的机会。

### Django 中的惰性

Django 本身相当惰性。一个很好的例子可以在 `QuerySet` 的求值中找到。[查询集是惰性的](../db/queries/index.md#querysets-are-lazy)。因此可以创建一个 `QuerySet`，四处传递并与其他的 `QuerySet` 实例组合，而实际上不会产生任何到数据库中去获取它所描述条目的往返。传递的是 `QuerySet` 对象，而不是那些——最终——会从数据库中被需要的条目集合。

另一方面，[某些操作会强制求值 QuerySet](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#when-querysets-are-evaluated)。避免过早地对 `QuerySet` 求值可以省下一次昂贵且不必要的数据库往返。

Django 还提供了 [`keep_lazy()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.functional.keep_lazy) 装饰器。这允许一个以惰性参数被调用的函数自身也表现为惰性，只在需要时才求值。这样，那个惰性参数——可能很昂贵——直到确实需要时才会被要求求值。

## 数据库

### 数据库优化

Django 的数据库层提供了各种方式帮助开发者从数据库中获取最佳性能。[数据库优化文档](../db/optimization/index.md) 汇集了相关文档的链接，并添加了各种提示，概述在你尝试优化数据库使用时可以采取的步骤。

### 其他与数据库相关的提示

启用 [持久连接](https://docs.djangoproject.com/en/6.1/ref/databases/#persistent-database-connections) 可以加快数据库连接，而连接占用了请求处理时间的相当一部分。

例如，这在网络性能有限的虚拟化主机上帮助很大。

## HTTP 性能

### 中间件

Django 自带一些有助于优化网站性能的 [中间件](https://docs.djangoproject.com/en/6.1/ref/middleware/)。它们包括：

#### [`ConditionalGetMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.middleware.http.ConditionalGetMiddleware)

为现代浏览器添加支持，可根据 `ETag` 和 `Last-Modified` 响应头有条件地 GET 响应。它还会在需要时计算并设置 ETag。

#### [`GZipMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.middleware.gzip.GZipMiddleware)

为所有现代浏览器压缩响应，节省带宽和传输时间。注意 GZipMiddleware 目前被认为存在安全风险，容易受到那些使 TLS/SSL 所提供的保护失效的攻击。更多信息请参见 [`GZipMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.middleware.gzip.GZipMiddleware) 中的警告。

### 会话

#### 使用缓存会话

[使用缓存会话](../http/sessions/index.md#cached-sessions-backend) 可能是一种提升性能的方式，它省去了从数据库之类较慢的存储源加载会话数据的需要，转而把常用的会话数据存储在内存中。

### 静态文件

静态文件按定义就不是动态的，因此是获得优化收益的绝佳目标。

#### [`ManifestStaticFilesStorage`](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/#django.contrib.staticfiles.storage.ManifestStaticFilesStorage)

通过利用 Web 浏览器的缓存能力，你可以为某个文件在首次下载之后完全消除网络请求。

[`ManifestStaticFilesStorage`](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/#django.contrib.staticfiles.storage.ManifestStaticFilesStorage) 会给 [静态文件](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/) 的文件名追加一个依赖内容的标记，使浏览器可以安全地长期缓存它们而不会漏掉将来的更改——当文件变化时，标记也会变化，因此浏览器会自动重新加载该资源。

#### “压缩”（Minification）

若干第三方 Django 工具和包提供了“压缩”HTML、CSS 和 JavaScript 的能力。它们移除不必要的空白、换行和注释，并缩短变量名，从而减小你的站点所发布的文档的大小。

## 模板性能

注意：

- 使用 `{% block %}` 比使用 `{% include %}` 更快
- 由许多小片段拼装而成的、高度碎片化的模板可能影响性能

### 缓存模板加载器

启用 [`缓存模板加载器`](https://docs.djangoproject.com/en/6.1/ref/templates/api/#django.template.loaders.cached.Loader) 往往能大幅提升性能，因为它避免了每次需要渲染时都编译每个模板。

## 使用现有软件的不同版本

有时值得检查一下，你所使用的软件是否有不同且性能更好的版本可用。

这些技术面向更高级的用户，他们希望把已经优化良好的 Django 站点性能推向极限。

然而，它们并非性能问题的魔法解决方案，对于那些还没有把更基础的事情做对的站点，它们不太可能带来超过边际的收益。

> **注意**
>
> 值得再重复一遍：**在已经使用的软件之外寻找替代品，从来都不是性能问题的第一个答案**。当你达到这一层次的优化时，你需要一个正式的基准测试方案。

### 更新的往往——但并不总是——更好

维护良好的软件的新版本出现效率下降的情况相当少见，但维护者无法预见每一种可能的使用场景——所以，在意识到新版本可能性能更好的同时，不要假设它们总是如此。

Django 本身也是如此。接连发布的版本在整个系统中提供了许多改进，但你仍然应该检查你的应用在真实世界中的性能，因为某些情况下你可能会发现这些更改意味着它运行得更差而不是更好。

更新版本的 Python，以及更新版本的 Python 包，往往也性能更好——但要去测量，而不是假设。

> **注意**
>
> 除非你在某个特定版本中遇到了不寻常的性能问题，否则你通常会在新版本中找到更好的特性、可靠性和安全性，而这些好处远比你可能赢得或失去的任何性能更为重要。

### Django 模板语言的替代品

在几乎所有情况下，Django 内置的模板语言都完全够用。不过，如果你的 Django 项目中的瓶颈似乎出在模板系统，而你已经穷尽了其他补救机会，那么第三方替代品可能就是答案。

[Jinja2](https://jinja.palletsprojects.com/) 可以提供性能改进，尤其是在速度方面。

不同的替代模板系统在与 Django 模板语言共享的程度上各有不同。

> **注意**
>
> *如果*你在模板中遇到性能问题，首先要做的是准确理解原因。使用替代模板系统可能会更快，但同样的收益也可能在不必费那番功夫的情况下获得——例如，模板中昂贵的处理和逻辑可以在视图中更高效地完成。

### 替代的软件实现

也许值得检查一下你所使用的 Python 软件是否提供了另一种实现，能够更快地执行同样的代码。

然而：写得好的 Django 站点中的大多数性能问题并不在 Python 执行层面，而是在低效的数据库查询、缓存和模板方面。如果你依赖的是写得糟糕的 Python 代码，你的性能问题不太可能靠让它执行得更快来解决。

使用替代实现可能带来兼容性、部署、可移植性或维护方面的问题。不用说，在采用非标准实现之前，你应确保它能为你的应用提供足够的性能收益，以抵消潜在的风险。

考虑到这些注意事项，你应该了解：

#### [PyPy](https://www.pypy.org/)

[PyPy](https://www.pypy.org/) 是 Python 自身的一个实现（“标准”的 Python 实现是用 C 写的）。PyPy 可以带来可观的性能收益，通常针对重量级应用。

PyPy 项目的一个关键目标是 [兼容性](https://www.pypy.org/compat.html)，即与现有 Python API 和库兼容。Django 与受支持 Python 版本对应的 PyPy 版本兼容，但你需要检查你所依赖的其他库的兼容性。

话虽如此，Web 框架的大量工作是通过连接字符串完成的，而 PyPy 在这方面存在问题（参见 [这篇 PyPy 博客](https://pypy.org/posts/2023/01/string-concatenation-quadratic.html)）。这可能导致性能问题，取决于你的使用方式。

#### Python 库的 C 实现

有些 Python 库也有 C 实现，可以快得多。它们的目标是提供相同的 API。注意兼容性问题和行为差异并非无人知晓（也并不总是显而易见）。
