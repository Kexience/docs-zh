---
source_url: https://docs.djangoproject.com/en/6.1/faq/models/
source_hash: sha256:b5ca1423d00337293da8d33c1621bba012db17634bc85f2fd01ffd44ef091fe9
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 常见问题：数据库与模型

## 我怎么查看 Django 正在运行的原始 SQL 查询？

确保你的 Django [`DEBUG`](../../ref/settings/index.md#std-setting-DEBUG) 配置被设为 `True`。然后这样做：

```pycon
>>> from django.db import connection
>>> connection.queries
[{'sql': 'SELECT polls_polls.id, polls_polls.question, polls_polls.pub_date FROM polls_polls',
'time': '0.002'}]
```

`connection.queries` 只有在 [`DEBUG`](../../ref/settings/index.md#std-setting-DEBUG) 为 `True` 时才可用。它是一个按查询执行顺序排列的字典列表。每个字典包含以下内容：

- `sql` - 原始 SQL 语句
- `time` - 该语句执行所花费的时间，以秒为单位。

`connection.queries` 包含所有 SQL 语句——INSERT、UPDATE、SELECT 等等。你的应用每次访问数据库，该查询都会被记录下来。

如果你使用[多个数据库](../../topics/db/multi-db/index.md)，可以在 `connections` 字典的每个成员上使用同样的接口：

```pycon
>>> from django.db import connections
>>> connections["my_db_alias"].queries
```

如果你需要在函数中的任何时候手动清空查询列表，就调用 `reset_queries()`，像这样：

```python
from django.db import reset_queries

reset_queries()
```

## 我能把 Django 与已有的数据库一起使用吗？

可以。参见[与遗留数据库集成](../../howto/legacy-databases/index.md)。

## 如果我改动了模型，怎么更新数据库？

看看 Django 对[模式迁移](../../topics/migrations/index.md#module-django.db.migrations)的支持。

如果你不介意清除数据，你项目的 `manage.py` 工具提供了一个 [`flush`](../../ref/django-admin/index.md#django-admin-flush) 选项，可把数据库重置到刚执行完 [`migrate`](../../ref/django-admin/index.md#django-admin-migrate) 时的状态。

## Django 模型支持多列主键吗？

部分支持。参见[复合主键](../../topics/composite-primary-key/index.md)。

## Django 支持 NoSQL 数据库吗？

Django 自身并不正式支持 NoSQL 数据库。不过，有一些副项目和分支允许在 Django 中使用 NoSQL 功能。

你可以看看[维基页面](https://code.djangoproject.com/wiki/NoSqlSupport)，其中讨论了一些项目。

## 我怎么给 `CREATE TABLE` 语句添加数据库特有的选项，比如指定 MyISAM 作为表类型？

我们尽量避免在 Django 代码中添加特殊情况来兼容表类型等所有数据库特有的选项。如果你想使用其中任何选项，就创建一个迁移，其中包含一个 [`RunSQL`](../../ref/migration-operations/index.md#django.db.migrations.operations.RunSQL) 操作，里面放着实现你想要效果的 `ALTER TABLE` 语句。

例如，如果你使用 MySQL，并且想让你表的表类型为 MyISAM，就使用下面的 SQL：

```sql
ALTER TABLE myapp_mytable ENGINE=MyISAM;
```
