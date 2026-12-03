---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/postgres/lookups/
source_hash: sha256:045dafac377a352088f0d4604fa5a743c110381f2696f2bc2e77e4e86117fb81
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# PostgreSQL 特有的查找

## 三元组相似度

### `trigram_similar`

`trigram_similar` 查找允许你使用专门的 PostgreSQL 扩展执行三元组查找，衡量共享的三元组（三个连续字符）数量。三元组查找接受一个表达式，并返回相似度测量值大于当前相似度阈值的结果。

要使用它，请在 [`INSTALLED_APPS`](../../../settings/index.md#std-setting-INSTALLED_APPS) 中添加 `'django.contrib.postgres'`，并在 PostgreSQL 上激活 [pg_trgm 扩展](https://www.postgresql.org/docs/current/pgtrgm.html)。可以使用 [`TrigramExtension`](../operations/index.md#django.contrib.postgres.operations.TrigramExtension) 迁移操作安装该扩展。

`trigram_similar` 查找可用于 [`CharField`](../../../models/fields/index.md#django.db.models.CharField) 和 [`TextField`](../../../models/fields/index.md#django.db.models.TextField)：

```pycon
>>> City.objects.filter(name__trigram_similar="Middlesborough")
<QuerySet [<City: Middlesbrough>]>
```

### `trigram_word_similar`

`trigram_word_similar` 查找允许你使用专门的 PostgreSQL 扩展执行三元组词相似度查找。它大致可以理解为衡量参数与该字段任意子串之间共享三元组的最大数量。三元组词查找接受一个表达式，并返回词相似度测量值大于当前相似度阈值的结果。

要使用它，请在 [`INSTALLED_APPS`](../../../settings/index.md#std-setting-INSTALLED_APPS) 中添加 `'django.contrib.postgres'`，并在 PostgreSQL 上激活 [pg_trgm 扩展](https://www.postgresql.org/docs/current/pgtrgm.html)。可以使用 [`TrigramExtension`](../operations/index.md#django.contrib.postgres.operations.TrigramExtension) 迁移操作安装该扩展。

`trigram_word_similar` 查找可用于 [`CharField`](../../../models/fields/index.md#django.db.models.CharField) 和 [`TextField`](../../../models/fields/index.md#django.db.models.TextField)：

```pycon
>>> Sentence.objects.filter(name__trigram_word_similar="Middlesborough")
<QuerySet [<Sentence: Gumby rides on the path of Middlesbrough>]>
```

### `trigram_strict_word_similar`

与 [`trigram_word_similar`](#std-fieldlookup-trigram_word_similar) 类似，不同之处在于它强制扩展边界与单词边界匹配。

要使用它，请在 [`INSTALLED_APPS`](../../../settings/index.md#std-setting-INSTALLED_APPS) 中添加 `'django.contrib.postgres'`，并在 PostgreSQL 上激活 [pg_trgm 扩展](https://www.postgresql.org/docs/current/pgtrgm.html)。可以使用 [`TrigramExtension`](../operations/index.md#django.contrib.postgres.operations.TrigramExtension) 迁移操作安装该扩展。

`trigram_strict_word_similar` 查找可用于 [`CharField`](../../../models/fields/index.md#django.db.models.CharField) 和 [`TextField`](../../../models/fields/index.md#django.db.models.TextField)。

## `Unaccent`

`unaccent` 查找允许你使用专门的 PostgreSQL 扩展执行不区分重音的查找。

该查找是使用 [`Transform`](../../../models/lookups/index.md#django.db.models.Transform) 实现的，因此可以与其他查找函数链式组合。要使用它，你需要在 [`INSTALLED_APPS`](../../../settings/index.md#std-setting-INSTALLED_APPS) 中添加 `'django.contrib.postgres'`，并在 PostgreSQL 上激活 [unaccent 扩展](https://www.postgresql.org/docs/current/unaccent.html)。如果你想通过迁移来完成这个激活，可以使用 [`UnaccentExtension`](../operations/index.md#django.contrib.postgres.operations.UnaccentExtension) 迁移操作。

`unaccent` 查找可用于 [`CharField`](../../../models/fields/index.md#django.db.models.CharField) 和 [`TextField`](../../../models/fields/index.md#django.db.models.TextField)：

```pycon
>>> City.objects.filter(name__unaccent="México")
<QuerySet [<City: Mexico>]>

>>> User.objects.filter(first_name__unaccent__startswith="Jerem")
<QuerySet [<User: Jeremy>, <User: Jérémy>, <User: Jérémie>, <User: Jeremie>]>
```

> **警告**
>
> 在大多数用例中 `unaccent` 查找应当表现良好。不过，使用这个过滤器的查询通常会对整张表做扫描，在大型表上可能很慢。在这类情况下，使用专门的全文本索引工具可能更合适。
