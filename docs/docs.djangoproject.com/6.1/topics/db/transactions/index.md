---
source_url: https://docs.djangoproject.com/en/6.1/topics/db/transactions/
source_hash: sha256:3533d0f24829232112901cc9ddd941968fe0ee87f526aa24ad10152ac6df86db
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 数据库事务

Django 提供了几种控制数据库事务管理方式的方法。

## 管理数据库事务

### Django 的默认事务行为

Django 的默认行为是在自动提交（autocommit）模式下运行。除非有事务处于活动状态，否则每条查询都会立即提交到数据库。[详情见下文](#autocommit-details)。

Django 会自动使用事务或保存点（savepoint）来保证需要多条查询的 ORM 操作的完整性，尤其是 [delete()](../queries/index.md#topics-db-queries-delete) 和 [update()](../queries/index.md#topics-db-queries-update) 查询。

出于性能考虑，Django 的 [`TestCase`](../../testing/tools/index.md#django.test.TestCase) 类也会把每个测试包裹在一个事务中。

### 把事务与 HTTP 请求绑定

在 Web 中处理事务的一种常见方式是，把每个请求都包裹在一个事务中。在你想要启用此行为的每个数据库配置中，把 [`ATOMIC_REQUESTS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASE-ATOMIC_REQUESTS) 设为 `True`。

它的工作方式是这样的。在调用视图函数之前，Django 会启动一个事务。如果响应顺利产生，Django 就提交这个事务。如果视图抛出异常，Django 就回滚这个事务。

你可以在视图代码中使用由保存点实现的子事务，通常使用 [`atomic()`](#django.db.transaction.atomic) 上下文管理器。不过，在视图结束时，要么所有改动都被提交，要么一个都不提交。

> **警告**
>
> 这种事务模型的简洁性很吸引人，但在流量增加时，它也会导致效率低下。为每个视图都开启一个事务会带来一些开销。对性能的影响取决于你应用的查询模式，以及你的数据库处理锁的能力。

> **按请求的事务与流式响应**
>
> 当视图返回 [`StreamingHttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.StreamingHttpResponse) 时，读取响应内容往往会执行生成内容的代码。由于视图已经返回，这类代码会在事务之外运行。
>
> 一般而言，不建议在生成流式响应时写数据库，因为在开始发送响应之后没有合理的方式来处理错误。

在实践中，这个功能就是把每个视图函数包裹在下面描述的 [`atomic()`](#django.db.transaction.atomic) 装饰器中。

注意，只有你的视图的执行被包含在事务中。中间件在事务之外运行，模板响应的渲染也是如此。

启用 [`ATOMIC_REQUESTS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASE-ATOMIC_REQUESTS) 后，仍然可以阻止视图在事务中运行。

**non_atomic_requests(*using=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/transaction.py#L345)**

这个装饰器会为指定的视图取消 [`ATOMIC_REQUESTS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASE-ATOMIC_REQUESTS) 的效果：

```python
from django.db import transaction

@transaction.non_atomic_requests
def my_view(request):
    do_stuff()

@transaction.non_atomic_requests(using="other")
def my_other_view(request):
    do_stuff_on_the_other_database()
```

只有当它应用于视图本身时才有效。

### 显式控制事务

Django 提供了单一的 API 来控制数据库事务。

**atomic(*using=None*, *savepoint=True*, *durable=False*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/transaction.py#L327)**

原子性是数据库事务的定义性属性。`atomic` 让我们能够创建一个代码块，在其中数据库的原子性得到保证。如果代码块成功完成，改动会被提交到数据库。如果发生异常，改动会被回滚。

`atomic` 块可以嵌套。在这种情况下，当内层代码块成功完成时，如果之后在外层代码块中抛出异常，内层的效果仍然可能被回滚。

有时确保一个 `atomic` 块始终是最外层的 `atomic` 块是很有用的，这样可以保证在没有错误的情况下退出该块时，任何数据库改动都会被提交。这被称为持久性（durability），可以通过设置 `durable=True` 来实现。如果 `atomic` 块嵌套在另一个块中，它会抛出 `RuntimeError`。

`atomic` 既可以用作[装饰器](https://docs.python.org/3/glossary.html#term-decorator)：

```python
from django.db import transaction

@transaction.atomic
def viewfunc(request):
    # This code executes inside a transaction.
    do_stuff()
```

也可以用作[上下文管理器](https://docs.python.org/3/glossary.html#term-context-manager)：

```python
from django.db import transaction

def viewfunc(request):
    # This code executes in autocommit mode (Django's default).
    do_stuff()

    with transaction.atomic():
        # This code executes inside a transaction.
        do_more_stuff()
```

把 `atomic` 包裹在 try/except 块中，可以自然地处理完整性错误：

```python
from django.db import IntegrityError, transaction

@transaction.atomic
def viewfunc(request):
    create_parent()

    try:
        with transaction.atomic():
            generate_relationships()
    except IntegrityError:
        handle_exception()

    add_children()
```

在这个例子中，即使 `generate_relationships()` 因破坏完整性约束而导致数据库错误，你也仍然可以在 `add_children()` 中执行查询，而 `create_parent()` 所做的改动仍然存在，并绑定在同一个事务上。注意，当调用 `handle_exception()` 时，`generate_relationships()` 中尝试的任何操作都已经被安全回滚，因此如果需要，异常处理器也可以对数据库进行操作。

> **避免在 `atomic` 内部捕获异常！**
>
> 退出 `atomic` 块时，Django 会查看它是正常退出还是因异常退出，以决定是提交还是回滚。如果你在 `atomic` 块内部捕获并处理异常，你可能向 Django 隐瞒了问题已经发生这一事实。这可能导致意外的行为。
>
> 这主要关系到 [`DatabaseError`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.db.DatabaseError) 及其子类，例如 [`IntegrityError`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.db.IntegrityError)。发生这类错误后，事务已被破坏，Django 会在 `atomic` 块结束时执行回滚。如果你试图在回滚发生之前运行数据库查询，Django 会抛出 [`TransactionManagementError`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.db.transaction.TransactionManagementError)。当与 ORM 相关的信号处理器抛出异常时，你也可能遇到这种行为。
>
> 捕获数据库错误的正确方式是在 `atomic` 块外围，如上所示。如有必要，为此额外添加一个 `atomic` 块。这种模式还有另一个优点：它明确界定了发生异常时哪些操作会被回滚。
>
> 如果你捕获原生 SQL 查询抛出的异常，Django 的行为是未指定的，并且取决于数据库。

> **回滚事务时，你可能需要手动恢复应用状态。**
>
> 事务回滚时，模型字段的值不会被恢复。除非你手动恢复原始字段值，否则这可能导致模型状态不一致。
>
> 例如，给定带有 `active` 字段的 `MyModel`，下面这段代码确保：如果在事务中把 `active` 更新为 `True` 失败，末尾的 `if obj.active` 判断使用的是正确的值：
>
> ```python
> from django.db import DatabaseError, transaction
>
> obj = MyModel(active=False)
> obj.active = True
> try:
>     with transaction.atomic():
>         obj.save()
> except DatabaseError:
>     obj.active = False
>
> if obj.active:
>     ...
> ```
>
> 这同样适用于任何其他可能保存应用状态的机制，例如缓存或全局变量。例如，如果代码在保存对象后主动更新缓存中的数据，建议改用 [transaction.on_commit()](#performing-actions-after-commit)，把缓存的改动推迟到事务真正提交之后。

为了保证原子性，`atomic` 会禁用一些 API。在 `atomic` 块内试图提交、回滚或改变数据库连接的自动提交状态，都会抛出异常。

`atomic` 接受一个 `using` 参数，它应该是数据库的名称。如果没有提供这个参数，Django 使用 `"default"` 数据库。

在底层，Django 的事务管理代码会：

- 在进入最外层 `atomic` 块时开启一个事务；
- 在进入内层 `atomic` 块时创建一个保存点；
- 在退出内层块时释放保存点或回滚到该保存点；
- 在退出最外层块时提交或回滚事务。

你可以把 `savepoint` 参数设为 `False` 来禁止为内层块创建保存点。如果发生异常，Django 会在退出第一个带保存点的父块时执行回滚（如果存在这样的块），否则在最外层块退出时回滚。原子性仍然由外层事务保证。只有当你明显感受到保存点的开销时才应该使用这个选项。它的缺点是会破坏上面描述的异常处理。

你可以在关闭自动提交的情况下使用 `atomic`。这时它只会使用保存点，即使对最外层块也是如此。

> **性能考量**
>
> 打开的事务会给数据库服务器带来性能开销。为尽量减小这一开销，请让事务尽可能短。如果你在 Django 请求/响应周期之外的长运行进程中使用 [`atomic()`](#django.db.transaction.atomic)，这一点尤为重要。

## 自动提交

### Django 为什么使用自动提交

在 SQL 标准中，每条 SQL 查询都会开启一个事务，除非已经有一个活动事务。此类事务随后必须被显式提交或回滚。

这对应用开发者来说并不总是方便。为缓解这个问题，大多数数据库提供了自动提交模式。当自动提交开启且没有活动事务时，每条 SQL 查询都会被包裹在它自己的事务中。换句话说，每条这样的查询不仅会开启一个事务，而且该事务还会根据查询是否成功被自动提交或回滚。

[**PEP 249**](https://peps.python.org/pep-0249/)，即 Python 数据库 API 规范 v2.0，要求自动提交最初必须处于关闭状态。Django 覆盖了这个默认值，把自动提交打开。

为避免这一点，你可以[停用事务管理](#deactivate-transaction-management)，但并不推荐这样做。

### 停用事务管理

你可以通过把配置中的 [`AUTOCOMMIT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASE-AUTOCOMMIT) 设为 `False`，完全禁用 Django 对某个数据库的事务管理。如果你这样做，Django 不会启用自动提交，也不会执行任何提交。你会得到底层数据库库的常规行为。

这要求你显式提交每一个事务，即使是 Django 或第三方库开启的事务。因此，这最适合用在你想要运行自己的事务控制中间件或做一些非常奇怪的事情的场合。

## 在提交后执行操作

有时你需要执行与当前数据库事务相关的操作，但仅当事务成功提交时才执行。例子可能包括后台任务、邮件通知或缓存失效。

[`on_commit()`](#django.db.transaction.on_commit) 允许你注册回调函数，在打开的事务成功提交后执行：

**on_commit(*func*, *using=None*, *robust=False*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/transaction.py#L140)**

把一个函数或任何可调用对象传给 [`on_commit()`](#django.db.transaction.on_commit)：

```python
from django.db import transaction

def send_welcome_email(): ...

transaction.on_commit(send_welcome_email)
```

回调不会收到任何参数，但你可以用 [`functools.partial()`](https://docs.python.org/3/library/functools.html#functools.partial) 绑定参数：

```python
from functools import partial

for user in users:
    transaction.on_commit(partial(send_invite_email, user=user))
```

回调会在打开的事务成功提交后被调用。如果事务改为回滚（通常是在 [`atomic()`](#django.db.transaction.atomic) 块中抛出未处理的异常时），回调会被丢弃，永远不会被调用。

如果你在没有打开事务的情况下调用 `on_commit()`，回调会立即执行。

有时注册可能失败的回调很有用。传入 `robust=True` 可以让后续回调即使当前回调抛出异常也仍会执行。所有派生自 Python `Exception` 类的错误都会被捕获并记录到 `django.db.backends.base` 日志记录器。

你可以使用 [`TestCase.captureOnCommitCallbacks()`](../../testing/tools/index.md#django.test.TestCase.captureOnCommitCallbacks) 来测试用 [`on_commit()`](#django.db.transaction.on_commit) 注册的回调。

### 保存点

保存点（即嵌套的 [`atomic()`](#django.db.transaction.atomic) 块）会被正确处理。也就是说，在保存点之后（在嵌套的 [`atomic()`](#django.db.transaction.atomic) 块中）注册的 [`on_commit()`](#django.db.transaction.on_commit) 可调用对象会在外层事务提交后被调用，但如果事务期间回滚到该保存点或任何更早的保存点，它就不会被调用：

```python
with transaction.atomic():  # Outer atomic, start a new transaction
    transaction.on_commit(foo)

    with transaction.atomic():  # Inner atomic block, create a savepoint
        transaction.on_commit(bar)

# foo() and then bar() will be called when leaving the outermost block
```

另一方面，当保存点被回滚（由于抛出了异常）时，内层的可调用对象不会被调用：

```python
with transaction.atomic():  # Outer atomic, start a new transaction
    transaction.on_commit(foo)

    try:
        with transaction.atomic():  # Inner atomic block, create a savepoint
            transaction.on_commit(bar)
            raise SomeError()  # Raising an exception - abort the savepoint
    except SomeError:
        pass

# foo() will be called, but not bar()
```

### 执行顺序

给定事务的提交后函数按它们注册的顺序执行。

### 异常处理

如果某个事务中用 `robust=False` 注册的一个提交后函数抛出了未捕获的异常，那么该事务中后续注册的函数将不会运行。这与你自己顺序执行这些函数而不用 [`on_commit()`](#django.db.transaction.on_commit) 时的行为相同。

### 执行时机

你的回调是在成功提交*之后*执行的，因此回调中的失败不会导致事务回滚。它们以事务成功为前提执行，但它们并不*属于*事务的一部分。对于预期的用例（邮件通知、后台任务等），这应该没问题。如果不是这样（如果你的后续操作极其关键，其失败应当意味着事务本身的失败），那你就不应该使用 [`on_commit()`](#django.db.transaction.on_commit) 钩子，而可能需要[两阶段提交](https://en.wikipedia.org/wiki/Two-phase_commit_protocol)，例如 [psycopg 的两阶段提交协议支持](https://www.psycopg.org/psycopg3/docs/basic/transactions.html#two-phase-commit)以及 [**Python DB-API 规范中的可选两阶段提交扩展**](https://peps.python.org/pep-0249/#optional-two-phase-commit-extensions)。

回调要等到提交后连接上恢复自动提交时才会运行（因为否则回调中执行的任何查询都会开启一个隐式事务，使连接无法回到自动提交模式）。

在自动提交模式且处于 [`atomic()`](#django.db.transaction.atomic) 块之外时，函数会立即运行，而不是在提交时运行。

提交后函数只适用于[自动提交模式](#managing-autocommit)以及 [`atomic()`](#django.db.transaction.atomic)（或 [`ATOMIC_REQUESTS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASE-ATOMIC_REQUESTS)）事务 API。在禁用自动提交且你不在 atomic 块中时调用 [`on_commit()`](#django.db.transaction.on_commit) 会导致错误。

### 在测试中使用

Django 的 [`TestCase`](../../testing/tools/index.md#django.test.TestCase) 类把每个测试包裹在一个事务中，并在每个测试后回滚该事务，以提供测试隔离。这意味着实际上不会有任何事务被提交，因此你的 [`on_commit()`](#django.db.transaction.on_commit) 回调永远不会被运行。

你可以通过使用 [`TestCase.captureOnCommitCallbacks()`](../../testing/tools/index.md#django.test.TestCase.captureOnCommitCallbacks) 来克服这一限制。它把你的 [`on_commit()`](#django.db.transaction.on_commit) 回调捕获到一个列表中，让你可以对它们做断言，或者通过调用它们来模拟事务提交。

克服这一限制的另一种方法是使用 [`TransactionTestCase`](../../testing/tools/index.md#django.test.TransactionTestCase) 而不是 [`TestCase`](../../testing/tools/index.md#django.test.TestCase)。这意味着你的事务会被提交，回调也会运行。不过 [`TransactionTestCase`](../../testing/tools/index.md#django.test.TransactionTestCase) 会在测试之间清空数据库，这比 [`TestCase`](../../testing/tools/index.md#django.test.TestCase) 的隔离要慢得多。

### 为什么没有回滚钩子？

回滚钩子比提交钩子更难稳健地实现，因为各种情况都可能导致隐式回滚。

例如，如果你的进程在还没来得及优雅关闭时被杀掉，导致数据库连接被断开，那么你的回滚钩子将永远不会运行。

但有一个解决方案：与其在 atomic 块（事务）期间做某件事、然后在事务失败时撤销它，不如用 [`on_commit()`](#django.db.transaction.on_commit) 把这件事从一开始就推迟到事务成功之后再做。撤销一件你从未做过的事要容易得多！

## 底层 API

> **警告**
>
> 只要有可能，就始终优先使用 [`atomic()`](#django.db.transaction.atomic)。它考虑了每种数据库的特性，并能防止无效操作。
>
> 底层 API 只在你实现自己的事务管理时才有用。

### 自动提交

Django 在 [`django.db.transaction`](#module-django.db.transaction) 模块中提供了管理每个数据库连接自动提交状态的 API。

**get_autocommit(*using=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/transaction.py#L30)**

**set_autocommit(*autocommit*, *using=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/transaction.py#L35)**

这些函数接受一个 `using` 参数，它应该是数据库的名称。如果没有提供，Django 使用 `"default"` 数据库。

自动提交最初是打开的。如果你把它关闭，恢复它就是你自己的责任。

一旦你关闭自动提交，你就会得到数据库适配器的默认行为，Django 不会帮你。虽然该行为在 [**PEP 249**](https://peps.python.org/pep-0249/) 中有所规定，但各适配器的实现之间并不总是一致。请仔细阅读你所使用适配器的文档。

在重新打开自动提交之前，你必须确保没有活动事务，通常通过发出 [`commit()`](#django.db.transaction.commit) 或 [`rollback()`](#django.db.transaction.rollback) 来做到。

当 [`atomic()`](#django.db.transaction.atomic) 块处于活动状态时，Django 会拒绝关闭自动提交，因为那会破坏原子性。

### 事务

事务是一组原子的数据库查询。即使你的程序崩溃，数据库也保证要么应用所有改动，要么一个都不应用。

Django 不提供开启事务的 API。开启事务的预期方式是使用 [`set_autocommit()`](#django.db.transaction.set_autocommit) 关闭自动提交。

一旦进入事务，你可以选择用 [`commit()`](#django.db.transaction.commit) 应用到目前为止所做的改动，或者用 [`rollback()`](#django.db.transaction.rollback) 取消它们。这些函数定义在 [`django.db.transaction`](#module-django.db.transaction) 中。

**commit(*using=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/transaction.py#L40)**

**rollback(*using=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/transaction.py#L45)**

这些函数接受一个 `using` 参数，它应该是数据库的名称。如果没有提供，Django 使用 `"default"` 数据库。

当 [`atomic()`](#django.db.transaction.atomic) 块处于活动状态时，Django 会拒绝提交或回滚，因为那会破坏原子性。

### 保存点

保存点是事务内部的一个标记，使你能够回滚事务的一部分，而不是整个事务。SQLite、PostgreSQL、Oracle 和 MySQL（使用 InnoDB 存储引擎时）后端支持保存点。其他后端提供保存点函数，但它们是空操作——实际上什么也不做。

如果你使用自动提交（Django 的默认行为），保存点并不特别有用。不过，一旦你用 [`atomic()`](#django.db.transaction.atomic) 开启了一个事务，你就会积累一系列等待提交或回滚的数据库操作。如果你发出回滚，整个事务都会被回滚。保存点提供了执行细粒度回滚的能力，而不是 `transaction.rollback()` 会执行的完全回滚。

当 [`atomic()`](#django.db.transaction.atomic) 装饰器嵌套时，它会创建一个保存点以允许部分提交或回滚。我们强烈建议你使用 [`atomic()`](#django.db.transaction.atomic) 而不是下面描述的函数，但它们仍然是公共 API 的一部分，也没有弃用计划。

这些函数每一个都接受一个 `using` 参数，它应该是行为所适用的数据库的名称。如果没有提供 `using` 参数，则使用 `"default"` 数据库。

保存点由 [`django.db.transaction`](#module-django.db.transaction) 中的三个函数控制：

**savepoint(*using=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/transaction.py#L50)**

自 6.1 版起弃用：`savepoint` 已重命名为 `savepoint_create`。

创建一个新的保存点。这会在事务中标记一个已知处于“良好”状态的点。返回保存点 ID（`sid`）。

**savepoint_create(*using=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/transaction.py#L59)**

Django 6.1 中的新增功能。

创建一个新的保存点。这会在事务中标记一个已知处于“良好”状态的点。返回保存点 ID（`sid`）。

**savepoint_commit(*sid*, *using=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/transaction.py#L76)**

释放保存点 `sid`。自创建该保存点以来所做的改动成为事务的一部分。

**savepoint_rollback(*sid*, *using=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/transaction.py#L68)**

把事务回滚到保存点 `sid`。

如果数据库不支持保存点，或数据库处于自动提交模式，这些函数不做任何事。

此外，还有一个实用函数：

**clean_savepoints(*using=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/transaction.py#L84)**

重置用于生成唯一保存点 ID 的计数器。

下面的例子演示了保存点的用法：

```python
from django.db import transaction

# open a transaction
@transaction.atomic
def viewfunc(request):
    a.save()
    # transaction now contains a.save()

    sid = transaction.savepoint_create()

    b.save()
    # transaction now contains a.save() and b.save()

    if want_to_keep_b:
        transaction.savepoint_commit(sid)
        # open transaction still contains a.save() and b.save()
    else:
        transaction.savepoint_rollback(sid)
        # open transaction now contains only a.save()
```

保存点可用于通过执行部分回滚来从数据库错误中恢复。如果你在 [`atomic()`](#django.db.transaction.atomic) 块内部这样做，整个块仍然会被回滚，因为它并不知道你已在更底层处理了这一情况！为防止这种情况，你可以用下面的函数控制回滚行为。

**get_rollback(*using=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/transaction.py#L91)**

**set_rollback(*rollback*, *using=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/transaction.py#L96)**

把回滚标志设为 `True` 会强制在退出最内层 atomic 块时回滚。这对于在不抛出异常的情况下触发回滚可能很有用。

把它设为 `False` 则可以阻止这种回滚。在这样做之前，请确保你已经把事务回滚到当前 atomic 块内某个已知良好的保存点！否则你就是在破坏原子性，可能导致数据损坏。

## 数据库特定说明

### SQLite 中的保存点

虽然 SQLite 支持保存点，但 [`sqlite3`](https://docs.python.org/3/library/sqlite3.html#module-sqlite3) 模块设计上的一个缺陷使它们几乎无法使用。

当启用自动提交时，保存点没有意义。当它被禁用时，[`sqlite3`](https://docs.python.org/3/library/sqlite3.html#module-sqlite3) 会在保存点语句之前隐式提交。（事实上，它会在除 `SELECT`、`INSERT`、`UPDATE`、`DELETE` 和 `REPLACE` 之外的任何语句之前提交。）这个缺陷有两个后果：

- 保存点的底层 API 只能在事务内部使用，即在 [`atomic()`](#django.db.transaction.atomic) 块内部。
- 关闭自动提交时无法使用 [`atomic()`](#django.db.transaction.atomic)。

### MySQL 中的事务

如果你使用 MySQL，你的表可能支持也可能不支持事务；这取决于你的 MySQL 版本以及你使用的表类型。（所谓“表类型”，我们指的是类似 “InnoDB” 或 “MyISAM” 的东西。）MySQL 事务的特殊之处不在本文讨论范围之内，但 MySQL 站点上有 [MySQL 事务的信息](https://dev.mysql.com/doc/refman/en/sql-transactional-statements.html)。

如果你的 MySQL 配置*不*支持事务，那么 Django 将始终以自动提交模式工作：语句会在被调用时立即执行并提交。如果你的 MySQL 配置*确实*支持事务，Django 会按本文档所述处理事务。

### 处理 PostgreSQL 事务中的异常

> **注意**
>
> 只有在你实现自己的事务管理时，本节才有意义。这个问题在 Django 的默认模式下不会发生，[`atomic()`](#django.db.transaction.atomic) 会自动处理它。

在事务内部，当对 PostgreSQL 游标的一次调用抛出异常（通常是 `IntegrityError`）时，同一事务中后续所有 SQL 都会失败，并报错 “current transaction is aborted, queries ignored until end of transaction block”。虽然在 PostgreSQL 中 `save()` 的基本用法不太可能抛出异常，但还有一些更高级的用法模式可能会，例如保存带唯一字段的对象、使用 `force_insert`/`force_update` 标志保存，或调用自定义 SQL。

有几种方法可以从这类错误中恢复。

#### 事务回滚

第一个选择是回滚整个事务。例如：

```python
a.save()  # Succeeds, but may be undone by transaction rollback
try:
    b.save()  # Could throw exception
except IntegrityError:
    transaction.rollback()
c.save()  # Succeeds, but a.save() may have been undone
```

调用 `transaction.rollback()` 会回滚整个事务。任何未提交的数据库操作都会丢失。在这个例子中，`a.save()` 所做的改动会丢失，即使该操作本身没有抛出错误。

#### 保存点回滚

你可以使用[保存点](#topics-db-transactions-savepoints)来控制回滚的范围。在执行可能失败的数据库操作之前，你可以设置或更新保存点；这样，如果操作失败，你可以只回滚出错的那一个操作，而不是整个事务。例如：

```python
a.save()  # Succeeds, and never undone by savepoint rollback
sid = transaction.savepoint_create()
try:
    b.save()  # Could throw exception
    transaction.savepoint_commit(sid)
except IntegrityError:
    transaction.savepoint_rollback(sid)
c.save()  # Succeeds, and a.save() is never undone
```

在这个例子中，当 `b.save()` 抛出异常时，`a.save()` 不会被撤销。
