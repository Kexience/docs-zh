---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/postgres/search/
source_hash: sha256:8bf15bf541e29ed0e4c9167f398c61a62dde3585cc9d60b231691a89ad1c8eb4
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 全文搜索

`django.contrib.postgres.search` 模块中的数据库函数可以简化 PostgreSQL [全文搜索引擎](https://www.postgresql.org/docs/current/textsearch.html)的使用。

对于本文档中的示例，我们将使用[执行查询](../../../../topics/db/queries/index.md)中定义的模型。

> **另请参阅**
>
> 关于搜索的高层概览，请参阅[主题文档](../../../../topics/db/search/index.md)。

## `search` 查找

使用全文搜索的一种常见方式，是针对数据库中的单个列搜索单个词。例如：

```pycon
>>> Entry.objects.filter(body_text__search="Cheese")
<QuerySet [<Entry: Cheese on Toast recipes>, <Entry: Pizza Recipes>]>
```

这会在数据库中基于 `body_text` 字段创建一个 `to_tsvector`，并基于搜索词 `'Cheese'` 创建一个 `plainto_tsquery`，两者都使用默认的数据库搜索配置。结果通过匹配查询和向量得到。

要使用 `search` 查找，[`INSTALLED_APPS`](../../../settings/index.md#std-setting-INSTALLED_APPS) 中必须有 `'django.contrib.postgres'`。

## `SearchVector`

**class SearchVector(**expressions*, *config=None*, *weight=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/search.py#L129)**

只针对单个字段搜索很好，但相当受限。我们要搜索的 `Entry` 实例属于某个 `Blog`，后者有一个 `tagline` 字段。要同时针对这两个字段查询，请使用 `SearchVector`：

```pycon
>>> from django.contrib.postgres.search import SearchVector
>>> Entry.objects.annotate(
...     search=SearchVector("body_text", "blog__tagline"),
... ).filter(search="Cheese")
<QuerySet [<Entry: Cheese on Toast recipes>, <Entry: Pizza Recipes>]>
```

`SearchVector` 的参数可以是任何 [`Expression`](../../../models/expressions/index.md#django.db.models.Expression) 或字段名。多个参数会用空格拼接在一起，使搜索文档包含全部这些内容。

`SearchVector` 对象可以相互组合，从而让你复用它们。例如：

```pycon
>>> Entry.objects.annotate(
...     search=SearchVector("body_text") + SearchVector("blog__tagline"),
... ).filter(search="Cheese")
<QuerySet [<Entry: Cheese on Toast recipes>, <Entry: Pizza Recipes>]>
```

关于 `config` 和 `weight` 参数的说明，见[改变搜索配置](#postgresql-fts-search-configuration)和[为查询加权](#postgresql-fts-weighting-queries)。

## `SearchQuery`

**class SearchQuery(*value*, *config=None*, *search_type='plain'*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/search.py#L227)**

`SearchQuery` 把用户提供的词转换为一个搜索查询对象，数据库会把该对象与搜索向量进行比较。默认情况下，用户提供的所有词都会经过词干提取算法处理，然后它查找所有结果词项的匹配。

如果 `search_type` 为 `'plain'`（即默认值），这些词被视为彼此独立的关键字。如果 `search_type` 为 `'phrase'`，这些词被视为单个短语。如果 `search_type` 为 `'raw'`，那么你可以提供带有词项和运算符的格式化搜索查询。如果 `search_type` 为 `'websearch'`，那么你可以提供格式化的搜索查询，类似 Web 搜索引擎所使用的那种。`'websearch'` 要求 PostgreSQL ≥ 11。阅读 PostgreSQL 的[全文搜索文档](https://www.postgresql.org/docs/current/textsearch-controls.html#TEXTSEARCH-PARSING-QUERIES)以了解差异和语法。示例：

```pycon
>>> from django.contrib.postgres.search import SearchQuery, Lexeme
>>> SearchQuery("red tomato")  # two keywords
>>> SearchQuery("tomato red")  # same results as above
>>> SearchQuery("red tomato", search_type="phrase")  # a phrase
>>> SearchQuery("tomato red", search_type="phrase")  # a different phrase
>>> SearchQuery("'tomato' & ('red' | 'green')", search_type="raw")  # boolean operators
>>> SearchQuery(
...     "'tomato' ('red' OR 'green')", search_type="websearch"
... )  # websearch operators
>>> SearchQuery(Lexeme("tomato") & (Lexeme("red") | Lexeme("green")))  # Lexeme objects
```

`SearchQuery` 的词项可以在逻辑上组合，以提供更大的灵活性：

```pycon
>>> from django.contrib.postgres.search import SearchQuery
>>> SearchQuery("meat") & SearchQuery("cheese")  # AND
>>> SearchQuery("meat") | SearchQuery("cheese")  # OR
>>> ~SearchQuery("meat")  # NOT
```

关于 `config` 参数的说明，见[改变搜索配置](#postgresql-fts-search-configuration)。

Django 6.0 中的变更：

添加了 [`Lexeme`](#django.contrib.postgres.search.Lexeme) 对象。

## `SearchRank`

**class SearchRank(*vector*, *query*, *weights=None*, *normalization=None*, *cover_density=False*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/search.py#L285)**

到目前为止，我们返回的是向量与查询之间可能存在任何匹配的结果。你很可能希望按某种相关性对结果排序。PostgreSQL 提供了一个排序函数，它会考虑查询词项在文档中出现的频率、词项在文档中的接近程度，以及它们出现的那部分文档有多重要。匹配越好，排序值越高。要按相关性排序：

```pycon
>>> from django.contrib.postgres.search import SearchQuery, SearchRank, SearchVector
>>> vector = SearchVector("body_text")
>>> query = SearchQuery("cheese")
>>> Entry.objects.annotate(rank=SearchRank(vector, query)).order_by("-rank")
<QuerySet [<Entry: Cheese on Toast recipes>, <Entry: Pizza recipes>]>
```

关于 `weights` 参数的说明，见[为查询加权](#postgresql-fts-weighting-queries)。

把 `cover_density` 参数设为 `True` 可启用覆盖密度排序，这意味着会考虑匹配查询词项的接近程度。

向 `normalization` 参数提供一个整数以控制排序归一化。这个整数是一个位掩码，因此可以组合多种行为：

```pycon
>>> from django.db.models import Value
>>> Entry.objects.annotate(
...     rank=SearchRank(
...         vector,
...         query,
...         normalization=Value(2).bitor(Value(4)),
...     )
... )
```

PostgreSQL 文档有关于[不同排序归一化选项](https://www.postgresql.org/docs/current/textsearch-controls.html#TEXTSEARCH-RANKING)的更多细节。

## `SearchHeadline`

**class SearchHeadline(*expression*, *query*, *config=None*, *start_sel=None*, *stop_sel=None*, *max_words=None*, *min_words=None*, *short_word=None*, *highlight_all=None*, *max_fragments=None*, *fragment_delimiter=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/search.py#L318)**

接受单个文本字段或表达式、一个查询、一个配置以及一组选项。返回高亮显示的搜索结果。

把 `start_sel` 和 `stop_sel` 参数设为用于包裹文档中高亮查询词项的字符串值。PostgreSQL 的默认值是 `<b>` 和 `</b>`。

向 `max_words` 和 `min_words` 参数提供整数值，以确定最长和最短的标题摘要。PostgreSQL 的默认值分别是 35 和 15。

向 `short_word` 参数提供一个整数值，以丢弃每个标题摘要中长度小于或等于该值的词。PostgreSQL 的默认值是 3。

把 `highlight_all` 参数设为 `True` 可用整个文档代替片段，并忽略 `max_words`、`min_words` 和 `short_word` 参数。这在 PostgreSQL 中默认是禁用的。

向 `max_fragments` 提供一个非零整数值，以设置要显示的最大片段数。这在 PostgreSQL 中默认是禁用的。

设置字符串参数 `fragment_delimiter` 可配置片段之间的分隔符。PostgreSQL 的默认值是 `" ... "`。

PostgreSQL 文档有关于[高亮显示搜索结果](https://www.postgresql.org/docs/current/textsearch-controls.html#TEXTSEARCH-HEADLINE)的更多细节。

用法示例：

```pycon
>>> from django.contrib.postgres.search import SearchHeadline, SearchQuery
>>> query = SearchQuery("red tomato")
>>> entry = Entry.objects.annotate(
...     headline=SearchHeadline(
...         "body_text",
...         query,
...         start_sel="<span>",
...         stop_sel="</span>",
...     ),
... ).get()
>>> print(entry.headline)
Sandwich with <span>tomato</span> and <span>red</span> cheese.
```

关于 `config` 参数的说明，见[改变搜索配置](#postgresql-fts-search-configuration)。

## 改变搜索配置

你可以为 [`SearchVector`](#django.contrib.postgres.search.SearchVector) 和 [`SearchQuery`](#django.contrib.postgres.search.SearchQuery) 指定 `config` 属性，以使用不同的搜索配置。这允许使用由数据库定义的不同语言解析器和词典：

```pycon
>>> from django.contrib.postgres.search import SearchQuery, SearchVector
>>> Entry.objects.annotate(
...     search=SearchVector("body_text", config="french"),
... ).filter(search=SearchQuery("œuf", config="french"))
<QuerySet [<Entry: Pain perdu>]>
```

`config` 的值也可以存储在另一个列中：

```pycon
>>> from django.db.models import F
>>> Entry.objects.annotate(
...     search=SearchVector("body_text", config=F("blog__language")),
... ).filter(search=SearchQuery("œuf", config=F("blog__language")))
<QuerySet [<Entry: Pain perdu>]>
```

## 为查询加权

并非每个字段在查询中都具有相同的重要性，因此你可以在组合各个向量之前为其设置权重：

```pycon
>>> from django.contrib.postgres.search import SearchQuery, SearchRank, SearchVector
>>> vector = SearchVector("body_text", weight="A") + SearchVector(
...     "blog__tagline", weight="B"
... )
>>> query = SearchQuery("cheese")
>>> Entry.objects.annotate(rank=SearchRank(vector, query)).filter(rank__gte=0.3).order_by(
...     "rank"
... )
```

权重应为下列字母之一：D、C、B、A。默认情况下，这些权重分别对应数字 `0.1`、`0.2`、`0.4` 和 `1.0`。如果你希望用不同的权重，请按上述同样的顺序向 [`SearchRank`](#django.contrib.postgres.search.SearchRank) 传入一个包含四个浮点数的列表作为 `weights`：

```pycon
>>> rank = SearchRank(vector, query, weights=[0.2, 0.4, 0.6, 0.8])
>>> Entry.objects.annotate(rank=rank).filter(rank__gte=0.3).order_by("-rank")
```

## `Lexeme`

Django 6.0 中的新功能。

**class Lexeme(*value*, *output_field=None*, ***, *invert=False*, *prefix=False*, *weight=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/search.py#L458)**

`Lexeme` 对象让搜索运算符可以安全地用于来自不可信来源的字符串。每个词位的内容都会被转义，因此字符串本身可能包含的任何运算符都不会被解释。

你可以使用 `&` 和 `|` 运算符把词位与其他词位组合，也可以用 `~` 运算符对其取反。例如：

```pycon
>>> from django.contrib.postgres.search import SearchQuery, SearchVector, Lexeme
>>> vector = SearchVector("body_text", "blog__tagline")
>>> Entry.objects.annotate(search=vector).filter(
...     search=SearchQuery(Lexeme("fruit") & Lexeme("dessert"))
... )
<QuerySet [<Entry: Apple Crumble Recipes>, <Entry: Banana Split Recipes>]>
```

```pycon
>>> Entry.objects.annotate(search=vector).filter(
...     search=SearchQuery(Lexeme("fruit") & Lexeme("dessert") & ~Lexeme("banana"))
... )
<QuerySet [<Entry: Apple Crumble Recipes>]>
```

词位对象还支持词项加权和前缀：

```pycon
>>> Entry.objects.annotate(search=vector).filter(
...     search=SearchQuery(Lexeme("Pizza") | Lexeme("Cheese"))
... )
<QuerySet [<Entry: Cheese on Toast recipes>, <Entry: Pizza recipes>]>
>>> Entry.objects.annotate(search=vector).filter(
...     search=SearchQuery(Lexeme("Pizza") | Lexeme("Cheese", weight="A"))
... )
<QuerySet [<Entry: Pizza recipes>]>
>>> Entry.objects.annotate(search=vector).filter(
...     search=SearchQuery(Lexeme("za", prefix=True))
... )
<QuerySet []>
```

## 性能

使用这些函数并不需要特殊的数据库配置，不过，如果你要搜索的记录超过几百条，你很可能会遇到性能问题。例如，全文搜索比比较整数大小这类操作要密集得多。

如果你查询的所有字段都包含在某个特定模型中，你可以创建一个与你想使用的搜索向量相匹配的函数式 [`GinIndex`](../indexes/index.md#django.contrib.postgres.indexes.GinIndex) 或 [`GistIndex`](../indexes/index.md#django.contrib.postgres.indexes.GistIndex)。例如：

```python
GinIndex(
    SearchVector("body_text", "headline", config="english"),
    name="search_vector_idx",
)
```

PostgreSQL 文档有关于[为全文搜索创建索引](https://www.postgresql.org/docs/current/textsearch-tables.html#TEXTSEARCH-TABLES-INDEX)的细节。

### `SearchVectorField`

**class SearchVectorField[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/search.py#L71)**

如果这种做法变得太慢，你可以给模型添加一个 `SearchVectorField`。你需要用触发器保持它被填充，例如 [PostgreSQL 文档](https://www.postgresql.org/docs/current/textsearch-features.html#TEXTSEARCH-UPDATE-TRIGGERS)中描述的做法。然后你就可以像查询被注解的 `SearchVector` 一样查询该字段：

```pycon
>>> Entry.objects.update(search_vector=SearchVector("body_text"))
>>> Entry.objects.filter(search_vector="cheese")
<QuerySet [<Entry: Cheese on Toast recipes>, <Entry: Pizza recipes>]>
```

### 使用 `GeneratedField`

另一种方法是使用 [`GeneratedField`](../../../models/fields/index.md#django.db.models.GeneratedField)，由 PostgreSQL 而不是触发器来维护该列：

```python
from django.contrib.postgres.indexes import GinIndex
from django.contrib.postgres.search import SearchVector, SearchVectorField
from django.db import models

class Entry(models.Model):
    headline = models.CharField(max_length=255)
    body_text = models.TextField()

    search_vector = models.GeneratedField(
        expression=SearchVector("headline", weight="A", config="english")
        + SearchVector("body_text", weight="B", config="english"),
        output_field=SearchVectorField(),
        db_persist=True,
    )

    class Meta:
        indexes = [GinIndex(fields=["search_vector"])]
```

## 三元组相似度

另一种搜索方法是三元组相似度。三元组是三个连续字符组成的一组。除了 [`trigram_similar`](../lookups/index.md#std-fieldlookup-trigram_similar)、[`trigram_word_similar`](../lookups/index.md#std-fieldlookup-trigram_word_similar) 和 [`trigram_strict_word_similar`](../lookups/index.md#std-fieldlookup-trigram_strict_word_similar) 查找之外，你还可以使用另外几个表达式。

要使用它们，你需要在 PostgreSQL 上激活 [pg_trgm 扩展](https://www.postgresql.org/docs/current/pgtrgm.html)。可以使用 [`TrigramExtension`](../operations/index.md#django.contrib.postgres.operations.TrigramExtension) 迁移操作安装它。

### `TrigramSimilarity`

**class TrigramSimilarity(*expression*, *string*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/search.py#L401)**

接受一个字段名或表达式，以及一个字符串或表达式。返回两个参数之间的三元组相似度。

用法示例：

```pycon
>>> from django.contrib.postgres.search import TrigramSimilarity
>>> Author.objects.create(name="Katy Stevens")
>>> Author.objects.create(name="Stephen Keats")
>>> test = "Katie Stephens"
>>> Author.objects.annotate(
...     similarity=TrigramSimilarity("name", test),
... ).filter(
...     similarity__gt=0.3
... ).order_by("-similarity")
<QuerySet [<Author: Katy Stevens>, <Author: Stephen Keats>]>
```

### `TrigramWordSimilarity`

**class TrigramWordSimilarity(*string*, *expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/search.py#L420)**

接受一个字符串或表达式，以及一个字段名或表达式。返回两个参数之间的三元组词相似度。

用法示例：

```pycon
>>> from django.contrib.postgres.search import TrigramWordSimilarity
>>> Author.objects.create(name="Katy Stevens")
>>> Author.objects.create(name="Stephen Keats")
>>> test = "Kat"
>>> Author.objects.annotate(
...     similarity=TrigramWordSimilarity(test, "name"),
... ).filter(
...     similarity__gt=0.3
... ).order_by("-similarity")
<QuerySet [<Author: Katy Stevens>]>
```

### `TrigramStrictWordSimilarity`

**class TrigramStrictWordSimilarity(*string*, *expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/search.py#L424)**

接受一个字符串或表达式，以及一个字段名或表达式。返回两个参数之间的三元组严格词相似度。与 [`TrigramWordSimilarity()`](#django.contrib.postgres.search.TrigramWordSimilarity) 类似，不同之处在于它强制扩展边界与单词边界匹配。

### `TrigramDistance`

**class TrigramDistance(*expression*, *string*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/search.py#L405)**

接受一个字段名或表达式，以及一个字符串或表达式。返回两个参数之间的三元组距离。

用法示例：

```pycon
>>> from django.contrib.postgres.search import TrigramDistance
>>> Author.objects.create(name="Katy Stevens")
>>> Author.objects.create(name="Stephen Keats")
>>> test = "Katie Stephens"
>>> Author.objects.annotate(
...     distance=TrigramDistance("name", test),
... ).filter(
...     distance__lte=0.7
... ).order_by("distance")
<QuerySet [<Author: Katy Stevens>, <Author: Stephen Keats>]>
```

### `TrigramWordDistance`

**class TrigramWordDistance(*string*, *expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/search.py#L410)**

接受一个字符串或表达式，以及一个字段名或表达式。返回两个参数之间的三元组词距离。

用法示例：

```pycon
>>> from django.contrib.postgres.search import TrigramWordDistance
>>> Author.objects.create(name="Katy Stevens")
>>> Author.objects.create(name="Stephen Keats")
>>> test = "Kat"
>>> Author.objects.annotate(
...     distance=TrigramWordDistance(test, "name"),
... ).filter(
...     distance__lte=0.7
... ).order_by("distance")
<QuerySet [<Author: Katy Stevens>]>
```

### `TrigramStrictWordDistance`

**class TrigramStrictWordDistance(*string*, *expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/search.py#L415)**

接受一个字符串或表达式，以及一个字段名或表达式。返回两个参数之间的三元组严格词距离。
