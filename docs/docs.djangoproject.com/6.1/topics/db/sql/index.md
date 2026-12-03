---
source_url: https://docs.djangoproject.com/en/6.1/topics/db/sql/
source_hash: sha256:6370394767f4355e061b8080a5f3979a9bbd5aae2a587c9b84e88b448f905f9a
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 执行原生 SQL 查询

Django 提供了三种执行原生 SQL 查询的方式：你可以用 [`RawSQL`](https://docs.djangoproject.com/en/6.1/ref/models/expressions/#django.db.models.expressions.RawSQL) 把原生 SQL 片段嵌入 ORM 查询中（参见[原生 SQL 片段](#raw-sql-fragments)），用 [`Manager.raw()`](#django.db.models.Manager.raw)[执行原生查询并返回模型实例](#performing-raw-queries)，或者完全绕过模型层[直接执行自定义 SQL](#executing-custom-sql-directly)。

> **使用原生 SQL 之前先探索 ORM！**
>
> Django ORM 提供了许多工具，让你无需编写原生 SQL 就能表达查询。例如：
>
> - [QuerySet API](https://docs.djangoproject.com/en/6.1/ref/models/querysets/) 非常丰富。
> - 你可以用许多内置的[数据库函数](https://docs.djangoproject.com/en/6.1/ref/models/database-functions/)来 [`annotate`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.annotate) 和[聚合](../aggregation/index.md)。除此之外，你还可以创建[自定义查询表达式](https://docs.djangoproject.com/en/6.1/ref/models/expressions/)。
>
> 在使用原生 SQL 之前，请先探索一下 [ORM](../index.md)。可以在[支持渠道](https://docs.djangoproject.com/en/6.1/faq/help/)之一询问 ORM 是否支持你的用例。

> **警告**
>
> 编写原生 SQL 时你应该非常小心。每次使用它时，都应该通过 `params` 正确转义任何用户可控制的参数，以防止 SQL 注入攻击。关于[SQL 注入防护](../../security/index.md#sql-injection-protection)请阅读更多内容。

## 原生 SQL 片段

在某些情况下，你可能需要把原生 SQL 片段直接嵌入 ORM 查询中——例如在 [`annotate()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.annotate) 或 [`filter()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.filter) 调用中。跨后端调用数据库函数请使用 [Func() 表达式](https://docs.djangoproject.com/en/6.1/ref/models/expressions/#func-expressions)，而要使用任意参数化的 SQL 片段则请使用 [`RawSQL`](https://docs.djangoproject.com/en/6.1/ref/models/expressions/#django.db.models.expressions.RawSQL)。

## 执行原生查询

可以用管理器方法 `raw()` 执行返回模型实例的原生 SQL 查询：

**Manager.raw(*raw_query*, *params=()*, *translations=None*)**

这个方法接受一条原生 SQL 查询，执行它，并返回一个 `django.db.models.query.RawQuerySet` 实例。这个 `RawQuerySet` 实例可以像普通的 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) 那样被遍历，以提供对象实例。

用例子来说明最为清楚。假设你有下面这个模型：

```python
class Person(models.Model):
    first_name = models.CharField(...)
    last_name = models.CharField(...)
    birth_date = models.DateField(...)
```

然后你可以这样执行自定义 SQL：

```pycon
>>> for p in Person.objects.raw("SELECT * FROM myapp_person"):
...     print(p)
...
John Smith
Jane Jones
```

这个例子并不太有意思——它和运行 `Person.objects.all()` 完全一样。不过，`raw()` 还有许多其他选项，使它非常强大。

> **模型表名**
>
> 那个例子中 `Person` 表的名字是从哪里来的呢？
>
> 默认情况下，Django 通过把模型的“应用标签”——你在 `manage.py startapp` 中使用的名字——与模型的类名用下划线连接起来，来确定数据库表名。在例子中我们假设 `Person` 模型位于名为 `myapp` 的应用中，因此它的表就是 `myapp_person`。
>
> 更多细节请查看 [`db_table`](https://docs.djangoproject.com/en/6.1/ref/models/options/#django.db.models.Options.db_table) 选项的文档，它还可以让你手动设置数据库表名。

> **警告**
>
> 传给 `.raw()` 的 SQL 语句不会被检查。Django 期望该语句会从数据库返回一组行，但不会做任何事情来强制这一点。如果查询没有返回行，则会导致一个（可能晦涩的）错误。

> **警告**
>
> 如果你要在 MySQL 上执行查询，请注意 MySQL 的隐式类型转换在混合类型时可能导致意想不到的结果。如果你在一个字符串类型的列上查询，但使用整数值，MySQL 会在进行比较之前把表中所有值的类型转换为整数。例如，如果你的表中有值 `'abc'`、`'def'`，而你查询 `WHERE mycolumn=0`，那么两行都会匹配。要防止这种情况，请在查询中使用该值之前做好正确的类型转换。

### 把查询字段映射到模型字段

`raw()` 会自动把查询中的字段映射到模型上的字段。

查询中字段的顺序无关紧要。换句话说，下面两个查询的工作方式完全相同：

```pycon
>>> Person.objects.raw("SELECT id, first_name, last_name, birth_date FROM myapp_person")
>>> Person.objects.raw("SELECT last_name, birth_date, first_name, id FROM myapp_person")
```

匹配是按名称进行的。这意味着你可以使用 SQL 的 `AS` 子句把查询中的字段映射到模型字段。因此，如果你有另一个包含 `Person` 数据的表，你可以很容易地把它映射成 `Person` 实例：

```pycon
>>> Person.objects.raw("""
...     SELECT first AS first_name,
...            last AS last_name,
...            bd AS birth_date,
...            pk AS id,
...     FROM some_other_table
...     """)
...
```

只要名称匹配，模型实例就会被正确创建。

另外，你可以使用 `raw()` 的 `translations` 参数把查询中的字段映射到模型字段。这是一个把查询中字段名映射到模型上字段名的字典。例如，上面的查询也可以写成：

```pycon
>>> name_map = {"first": "first_name", "last": "last_name", "bd": "birth_date", "pk": "id"}
>>> Person.objects.raw("SELECT * FROM some_other_table", translations=name_map)
```

### 索引访问

`raw()` 支持索引访问，所以如果你只需要第一个结果，可以这样写：

```pycon
>>> first_person = Person.objects.raw("SELECT * FROM myapp_person")[0]
```

然而，索引和切片不是在数据库层面执行的。如果你的数据库中有大量 `Person` 对象，在 SQL 层面限制查询会更高效：

```pycon
>>> first_person = Person.objects.raw("SELECT * FROM myapp_person LIMIT 1")[0]
```

### 延迟加载模型字段

字段也可以省略：

```pycon
>>> people = Person.objects.raw("SELECT id, first_name FROM myapp_person")
```

这个查询返回的 `Person` 对象是延迟加载的模型实例（参见 [`defer()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.defer)）。这意味着查询中省略的字段会按需加载。例如：

```pycon
>>> for p in Person.objects.raw("SELECT id, first_name FROM myapp_person"):
...     print(
...         p.first_name,  # This will be retrieved by the original query
...         p.last_name,  # This will be retrieved on demand
...     )
...
John Smith
Jane Jones
```

从表面上看，这似乎查询已经取回了名字和姓氏。然而，这个例子实际上发出了 3 次查询。`raw()` 查询只取回了名字——两个姓氏都是在打印时才按需取回的。

只有一个字段不能省略——主键字段。Django 使用主键来标识模型实例，因此它必须始终包含在原生查询中。如果你忘记包含主键，会抛出 [`FieldDoesNotExist`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.core.exceptions.FieldDoesNotExist) 异常。

### 向 `raw()` 传递参数

如果你需要执行参数化查询，可以使用 `raw()` 的 `params` 参数：

```pycon
>>> lname = "Doe"
>>> Person.objects.raw("SELECT * FROM myapp_person WHERE last_name = %s", [lname])
```

`params` 是参数列表或字典。无论你使用哪种数据库引擎，列表都要在查询字符串中使用 `%s` 占位符，字典则使用 `%(key)s` 占位符（其中 `key` 会被字典键替换）。这些占位符会被 `params` 参数中的值替换。

> **注意**
>
> SQLite 后端不支持字典形式的 params；使用该后端时，必须以列表形式传递参数。

> **警告**
>
> **不要在原生查询上使用字符串格式化，也不要在 SQL 字符串中给占位符加引号！**
>
> 很容易想把上面的查询写成：
>
> ```pycon
> >>> query = "SELECT * FROM myapp_person WHERE last_name = %s" % lname
> >>> Person.objects.raw(query)
> ```
>
> 你可能还会以为应该把查询写成这样（在 `%s` 周围加引号）：
>
> ```pycon
> >>> query = "SELECT * FROM myapp_person WHERE last_name = '%s'"
> ```
>
> **这两种错误都不要犯。**
>
> 正如[SQL 注入防护](../../security/index.md#sql-injection-protection)中所讨论的，使用 `params` 参数并让占位符不加引号，能保护你免受 [SQL 注入攻击](https://en.wikipedia.org/wiki/SQL_injection)——一种常见的利用方式，攻击者会向你的数据库注入任意 SQL。如果你使用字符串插值或给占位符加引号，你就有 SQL 注入的风险。

## 直接执行自定义 SQL

有时连 [`Manager.raw()`](#django.db.models.Manager.raw) 都不太够用：你可能需要执行无法干净地映射到模型的查询，或直接执行 `UPDATE`、`INSERT` 或 `DELETE` 查询。

在这些情况下，你总可以直接访问数据库，完全绕开模型层。

对象 `django.db.connection` 代表默认的数据库连接。要使用数据库连接，请调用 `connection.cursor()` 获得一个游标对象。然后调用 `cursor.execute(sql, [params])` 执行 SQL，并调用 `cursor.fetchone()` 或 `cursor.fetchall()` 返回结果行。

例如：

```python
from django.db import connection

def my_custom_sql(self):
    with connection.cursor() as cursor:
        cursor.execute("UPDATE bar SET foo = 1 WHERE baz = %s", [self.baz])
        cursor.execute("SELECT foo FROM bar WHERE baz = %s", [self.baz])
        row = cursor.fetchone()

    return row
```

为防止 SQL 注入，你不得在 SQL 字符串中给 `%s` 占位符加引号。

注意，如果你希望在查询中包含字面意义的百分号，在传递参数的情况下必须把它们写成双份：

```python
cursor.execute("SELECT foo FROM bar WHERE baz = '30%'")
cursor.execute("SELECT foo FROM bar WHERE baz = '30%%' AND id = %s", [self.id])
```

如果你使用[多个数据库](../multi-db/index.md)，可以用 `django.db.connections` 获取某个特定数据库的连接（以及游标）。`django.db.connections` 是一个类似字典的对象，让你可以使用别名检索特定的连接：

```python
from django.db import connections

with connections["my_db_alias"].cursor() as cursor:
    # Your code here
    ...
```

默认情况下，Python DB API 返回结果时不带字段名，这意味着你最终得到的是一个值的 `list`，而不是 `dict`。以很小的性能和内存开销为代价，你可以像下面这样用返回 `dict` 的方式取回结果：

```python
def dictfetchall(cursor):
    """
    Return all rows from a cursor as a dict.
    Assume the column names are unique.
    """
    columns = [col[0] for col in cursor.description]
    return [dict(zip(columns, row)) for row in cursor.fetchall()]
```

另一种选择是使用 Python 标准库中的 [`collections.namedtuple()`](https://docs.python.org/3/library/collections.html#collections.namedtuple)。`namedtuple` 是一个类似元组的对象，其字段可以通过属性查找访问；它同样支持索引和迭代。结果不可变，并且可以通过字段名或索引访问，这可能很有用：

```python
from collections import namedtuple

def namedtuplefetchall(cursor):
    """
    Return all rows from a cursor as a namedtuple.
    Assume the column names are unique.
    """
    desc = cursor.description
    nt_result = namedtuple("Result", [col[0] for col in desc])
    return [nt_result(*row) for row in cursor.fetchall()]
```

`dictfetchall()` 和 `namedtuplefetchall()` 示例都假定列名唯一，因为游标无法区分来自不同表的列。

下面是三者之间差异的一个例子：

```pycon
>>> cursor.execute("SELECT id, parent_id FROM test LIMIT 2")
>>> cursor.fetchall()
((54360982, None), (54360880, None))

>>> cursor.execute("SELECT id, parent_id FROM test LIMIT 2")
>>> dictfetchall(cursor)
[{'parent_id': None, 'id': 54360982}, {'parent_id': None, 'id': 54360880}]

>>> cursor.execute("SELECT id, parent_id FROM test LIMIT 2")
>>> results = namedtuplefetchall(cursor)
>>> results
[Result(id=54360982, parent_id=None), Result(id=54360880, parent_id=None)]
>>> results[0].id
54360982
>>> results[0][0]
54360982
```

### 连接与游标

`connection` 和 `cursor` 大部分实现了 [**PEP 249**](https://peps.python.org/pep-0249/) 中描述的标准 Python DB-API——除了在处理[事务](../transactions/index.md)方面。

如果你不熟悉 Python DB-API，请注意 `cursor.execute()` 中的 SQL 语句使用的是占位符 `"%s"`，而不是直接把参数添加到 SQL 中。如果你使用这种技术，底层数据库库会在必要时自动转义你的参数。

另请注意，Django 期望的占位符是 `"%s"`，*而不是* SQLite Python 绑定所使用的 `"?"`。这样做是为了保持一致性与合理性。

把游标用作上下文管理器：

```python
with connection.cursor() as c:
    c.execute(...)
```

等价于：

```python
c = connection.cursor()
try:
    c.execute(...)
finally:
    c.close()
```

#### 调用存储过程

**CursorWrapper.callproc(*procname*, *params=None*, *kparams=None*)**

用给定名称调用数据库存储过程。可以提供输入参数的序列（`params`）或字典（`kparams`）。大多数数据库不支持 `kparams`。在 Django 的内置后端中，只有 Oracle 支持它。

例如，给定 Oracle 数据库中的这个存储过程：

```sql
CREATE PROCEDURE "TEST_PROCEDURE"(v_i INTEGER, v_text NVARCHAR2(10)) AS
    p_i INTEGER;
    p_text NVARCHAR2(10);
BEGIN
    p_i := v_i;
    p_text := v_text;
    ...
END;
```

这样调用它：

```python
with connection.cursor() as cursor:
    cursor.callproc("test_procedure", [1, "test"])
```
