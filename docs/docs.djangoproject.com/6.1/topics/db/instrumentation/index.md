---
source_url: https://docs.djangoproject.com/en/6.1/topics/db/instrumentation/
source_hash: sha256:9fdeed0723a7ea859e428c969860460d23009f8310d4c194910cbc5cbcef64d5
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 数据库检测

为了帮助你理解和控制代码发出的查询，Django 提供了一个钩子，用于在数据库查询执行前后安装包装函数。例如，包装器可以统计查询次数、测量查询耗时、记录查询日志，甚至阻止查询执行（例如确保在用预取数据渲染模板时不发出任何查询）。

这些包装器的设计参照了[中间件](../../http/middleware/index.md)——它们是可调用对象，其中某个参数是另一个可调用对象。它们调用那个可调用对象来触发（可能已被包装的）数据库查询，并可以在这次调用前后做任何想做的事。不过，它们由用户代码创建和安装，因此不需要像中间件那样有单独的工厂。

安装包装器在上下文管理器中进行——因此包装器是临时的，只针对你代码中的某个流程。

如上所述，包装器的一个例子是查询执行阻断器。它可以长这样：

```python
def blocker(*args):
    raise Exception("No database access allowed here.")
```

它会在视图中用来阻止模板发出查询，如下所示：

```python
from django.db import connection
from django.shortcuts import render

def my_view(request):
    context = {...}  # Code to generate context with all data.
    template_name = ...
    with connection.execute_wrapper(blocker):
        return render(request, template_name, context)
```

传给包装器的参数是：

- `execute` —— 一个可调用对象，应当连同其余参数一起调用它，以执行查询。
- `sql` —— 一个 `str`，要发送给数据库的 SQL 查询。
- `params` —— SQL 命令的参数值列表/元组，如果被包装的调用是 `executemany()`，则是列表/元组的列表/元组。
- `many` —— 一个 `bool`，指明最终触发的调用是 `execute()` 还是 `executemany()`（以及 `params` 应当是值的序列，还是值序列的序列）。
- `context` —— 一个字典，包含有关调用上下文的更多数据。其中包括连接和游标。

利用这些参数，阻断器的一个稍复杂版本可以在错误消息中包含连接名：

```python
def blocker(execute, sql, params, many, context):
    alias = context["connection"].alias
    raise Exception("Access to database '{}' blocked here".format(alias))
```

举个更完整的例子，查询日志记录器可以长这样：

```python
import time

class QueryLogger:
    def __init__(self):
        self.queries = []

    def __call__(self, execute, sql, params, many, context):
        current_query = {"sql": sql, "params": params, "many": many}
        start = time.monotonic()
        try:
            result = execute(sql, params, many, context)
        except Exception as e:
            current_query["status"] = "error"
            current_query["exception"] = e
            raise
        else:
            current_query["status"] = "ok"
            return result
        finally:
            duration = time.monotonic() - start
            current_query["duration"] = duration
            self.queries.append(current_query)
```

要使用它，你需要创建一个日志记录器对象并将其安装为包装器：

```python
from django.db import connection

ql = QueryLogger()
with connection.execute_wrapper(ql):
    do_queries()
# Now we can print the log.
print(ql.queries)
```

## `connection.execute_wrapper()`

**connection.execute_wrapper(*wrapper*)**

返回一个上下文管理器，进入时围绕数据库查询执行安装一个包装器，退出时移除该包装器。包装器安装在线程本地的连接对象上。

`wrapper` 是一个接受五个参数的可调用对象。在上下文管理器范围内，每次查询执行都会调用它，参数为上文所述的 `execute`、`sql`、`params`、`many` 和 `context`。它应当调用 `execute(sql, params, many, context)` 并返回该调用的返回值。
