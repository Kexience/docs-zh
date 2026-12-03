---
source_url: https://docs.djangoproject.com/en/6.1/topics/db/search/
source_hash: sha256:4bb3fa3fcf08b08a088710ef528579bf70982ebda13cd87c382beb402f314eda
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 搜索

Web 应用的一项常见任务是使用用户输入在数据库中搜索某些数据。在简单的场景中，这可能就是按某个分类过滤一组对象。更复杂的用例则可能需要进行带权重的搜索、分类、高亮、多语言等等。本文档解释了一些可能的用例以及你可以使用的工具。

我们将引用与[执行查询](../queries/index.md)中相同的模型。

## 用例

### 标准文本查询

基于文本的字段有一系列匹配操作。例如，你可能希望允许用户这样查找一位作者：

```pycon
>>> Author.objects.filter(name__contains="Terry")
[<Author: Terry Gilliam>, <Author: Terry Jones>]
```

这是一个非常脆弱的方案，因为它要求用户知道作者名字中一个确切的子串。更好的做法可能是大小写不敏感的匹配（[`icontains`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#std-fieldlookup-icontains)），但这只是稍微好一点。

### 数据库更高级的比较函数

如果你使用 PostgreSQL，Django 提供了[一系列数据库专用的工具](https://docs.djangoproject.com/en/6.1/ref/contrib/postgres/search/)，让你能够利用更复杂的查询选项。其他数据库也有各自不同的工具选择，可能通过插件或用户自定义函数提供。Django 目前尚未包含对它们的支持。我们将使用一些 PostgreSQL 的例子来演示数据库可能具备的功能。

> **在其他数据库中搜索**
>
> [`django.contrib.postgres`](https://docs.djangoproject.com/en/6.1/ref/contrib/postgres/#module-django.contrib.postgres) 提供的所有搜索工具都完全建立在公开 API 之上，例如[自定义查找](https://docs.djangoproject.com/en/6.1/ref/models/lookups/)和[数据库函数](https://docs.djangoproject.com/en/6.1/ref/models/database-functions/)。根据你所使用的数据库，你应该能够构造出允许类似 API 的查询。如果有特定功能无法用这种方式实现，请提交工单。

在上面的例子中，我们确定大小写不敏感的查找会更有用。在处理非英文姓名时，进一步的改进是使用[去重音比较](https://docs.djangoproject.com/en/6.1/ref/contrib/postgres/lookups/#std-fieldlookup-unaccent)：

```pycon
>>> Author.objects.filter(name__unaccent__icontains="Helen")
[<Author: Helen Mirren>, <Author: Helena Bonham Carter>, <Author: Hélène Joy>]
```

这又暴露了另一个问题，即我们是在与名字的另一种拼写进行匹配。不过在这种情况下存在不对称性——搜索 `Helen` 会匹配到 `Helena` 或 `Hélène`，但反过来不行。另一种选择是使用 [`trigram_similar`](https://docs.djangoproject.com/en/6.1/ref/contrib/postgres/lookups/#std-fieldlookup-trigram_similar) 比较，它比较的是字母序列。

例如：

```pycon
>>> Author.objects.filter(name__unaccent__lower__trigram_similar="Hélène")
[<Author: Helen Mirren>, <Author: Hélène Joy>]
```

现在我们有了另一个问题——“Helena Bonham Carter”这个更长的名字不会出现，因为它长得多。三元组搜索会考虑三个字母的所有组合，并比较有多少组合同时出现在搜索字符串和源字符串中。对于较长的名字，有更多组合不出现在源字符串中，因此它不再被视为接近的匹配。

这里选择哪种比较函数才正确，取决于你的具体数据集，例如所使用的语言以及被搜索文本的类型。我们看到的全部例子都针对短字符串，用户很可能输入与源数据接近（按不同的定义）的内容。

### 基于文档的搜索

当你开始考虑大块文本时，标准的数据库操作就不再是有效的方法了。上面的例子可以看作是对字符串中字符的操作，而全文搜索关注的是实际的单词。取决于所使用的系统，它可能会用到下面这些思路中的一些：

- 忽略“停用词”（stop words），例如 “a”、“the”、“and”。
- 对单词做词干化处理，使 “pony” 和 “ponies” 被视为相近。
- 依据不同标准给单词加权，例如它们在文本中出现的频率，或它们所在字段（如标题或关键字）的重要性。

在搜索软件方面有许多选择，其中最著名的有 [Elastic](https://www.elastic.co/) 和 [Solr](https://solr.apache.org/)。这些是基于文档的完整搜索解决方案。要用它们处理来自 Django 模型的数据，你需要一个层，把数据转换为文本文档，并包含指回数据库 id 的反向引用。当一次使用该引擎的搜索返回某个文档时，你就可以在数据库中查找它。有各种第三方库专门为此过程提供帮助。

#### PostgreSQL 支持

PostgreSQL 内置了自己的全文搜索实现。虽然它不如某些其他搜索引擎强大，但优点是位于你的数据库内部，因此可以很容易地与其他关系型查询（例如分类）结合使用。

[`django.contrib.postgres`](https://docs.djangoproject.com/en/6.1/ref/contrib/postgres/#module-django.contrib.postgres) 模块提供了一些辅助工具来构造这类查询。例如，一个查询可以选出所有提到 “cheese” 的博客条目：

```pycon
>>> Entry.objects.filter(body_text__search="cheese")
[<Entry: Cheese on Toast recipes>, <Entry: Pizza recipes>]
```

你还可以基于字段的组合以及相关模型进行过滤：

```pycon
>>> Entry.objects.annotate(
...     search=SearchVector("blog__tagline", "body_text"),
... ).filter(search="cheese")
[
    <Entry: Cheese on Toast recipes>,
    <Entry: Pizza Recipes>,
    <Entry: Dairy farming in Argentina>,
]
```

完整的细节请参阅 `contrib.postgres` 的[全文搜索](https://docs.djangoproject.com/en/6.1/ref/contrib/postgres/search/)文档。
