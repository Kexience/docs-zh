---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/postgres/functions/
source_hash: sha256:b9ab97b525cc8780707006f75f08c9bffbababedead88c48b9c1dd6b79291803
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# PostgreSQL 特有的数据库函数

所有这些函数都可从 `django.contrib.postgres.functions` 模块获得。

## `RandomUUID`

**class RandomUUID[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/functions.py#L4)**

返回一个版本 4 的 UUID。

用法示例：

```pycon
>>> from django.contrib.postgres.functions import RandomUUID
>>> Article.objects.update(uuid=RandomUUID())
```

> **请改用 [`django.db.models.functions.UUID4`](../../../models/database-functions/index.md#django.db.models.functions.UUID4)。**
>
> [`django.db.models.functions.UUID4`](../../../models/database-functions/index.md#django.db.models.functions.UUID4) 是这个函数的跨数据库版本。`RandomUUID` 将来可能会被弃用。

## `TransactionNow`

**class TransactionNow[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/functions.py#L9)**

返回当前事务在数据库服务器上开始的日期和时间。如果你不在事务中，它将返回当前语句的日期和时间。这是对 [`django.db.models.functions.Now`](../../../models/database-functions/index.md#django.db.models.functions.Now) 的补充，后者返回当前语句的日期和时间。

注意，只有最外层的 [`atomic()`](../../../../topics/db/transactions/index.md#django.db.transaction.atomic) 调用会开启事务，从而设定 `TransactionNow()` 返回的时间；嵌套调用创建的是保存点，不影响事务时间。

用法示例：

```pycon
>>> from django.contrib.postgres.functions import TransactionNow
>>> Article.objects.filter(published__lte=TransactionNow())
<QuerySet [<Article: How to Django>]>
```
