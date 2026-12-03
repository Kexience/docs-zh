---
source_url: https://docs.djangoproject.com/en/6.1/topics/tasks/
source_hash: sha256:c6faf6d3d30ae57a3fe55aff9f2ceeee395dacf3a692a2b4a0756c12e105cce8
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# Django 的 Tasks 框架

Django 6.0 新增：

对于更早的 Django 版本，可以使用 [django-tasks](https://pypi.org/project/django-tasks/) 回溯包。

对于 Web 应用来说，要做的事情往往不只是把 HTTP 请求变成 HTTP 响应。对于某些功能，在请求-响应循环之外运行代码可能更有好处。

这正是后台任务（background Task）的用武之地。

后台任务可以把工作卸载到请求-响应循环之外去执行，在别处运行，可能还会在稍后的时间点运行。这样可以让请求保持快速、降低延迟，并改善用户体验。例如，用户不应该在页面加载完成之前一直等待邮件发送完毕。

Django 的 Tasks 框架让定义和入队这类工作变得简单。它不提供运行任务的 Worker 机制。实际的执行必须由 Django 之外的基础设施处理，例如独立的进程或服务。因此，应当评估并配置一个能够在那个服务上执行任务的 [任务后端](#configuring-a-task-backend)。

## 后台任务的基本原理

当需要在后台完成某项工作时，Django 会创建一个 `Task`，它被存放在队列存储（Queue Store）中。这个 `Task` 包含执行它所需的全部元数据，以及一个供 Django 之后获取结果的唯一标识符。

Worker 会在队列存储中查找要运行的新任务。当有新任务加入时，Worker 会认领该任务、执行它，并把状态和结果写回队列存储。这些 Worker 运行在请求-响应生命周期之外。

## 配置任务后端

任务后端决定了任务如何以及在哪里被存储以供执行，以及它们如何被执行。不同的任务后端具有不同的特性和配置选项，这可能会影响应用的性能和可靠性。Django 自带 [内置后端](https://docs.djangoproject.com/en/6.1/ref/tasks/#task-available-backends)，但它们仅用于开发和测试。

Django 负责任务的定义、校验、入队和结果处理，而不负责执行，因此生产环境的部署需要一个实际运行排队工作的后端或 Worker 进程。相关的选项列在 [社区生态](https://www.djangoproject.com/community/ecosystem/) 页面上。

任务后端通过配置文件中的 [`TASKS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TASKS) 配置进行配置。虽然大多数应用只需要一个后端，但也支持多个后端。

### 立即执行

如果你的配置文件中没有指定其他后端，这就是默认后端。[`ImmediateBackend`](https://docs.djangoproject.com/en/6.1/ref/tasks/#django.tasks.backends.immediate.ImmediateBackend) 会立即运行入队的任务，而不是在后台运行。这使得可以在所需基础设施就绪之前，逐步为应用添加后台任务功能。

要使用它，请把 [`BACKEND`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TASKS-BACKEND) 设为 `"django.tasks.backends.immediate.ImmediateBackend"`：

```python
TASKS = {"default": {"BACKEND": "django.tasks.backends.immediate.ImmediateBackend"}}
```

[`ImmediateBackend`](https://docs.djangoproject.com/en/6.1/ref/tasks/#django.tasks.backends.immediate.ImmediateBackend) 在测试中也可能有用，这样可以免去在测试中运行真实后台 Worker 的需要。

### 虚拟后端

[`DummyBackend`](https://docs.djangoproject.com/en/6.1/ref/tasks/#django.tasks.backends.dummy.DummyBackend) 完全不执行入队的任务，而是把结果存起来以供之后使用。任务结果将永远停留在 [`READY`](https://docs.djangoproject.com/en/6.1/ref/tasks/#django.tasks.TaskResultStatus.READY) 状态。

这个后端并不打算用于生产环境 —— 它只是作为便利工具提供，可用于开发和测试。

要使用它，请把 [`BACKEND`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TASKS-BACKEND) 设为 `"django.tasks.backends.dummy.DummyBackend"`：

```python
TASKS = {"default": {"BACKEND": "django.tasks.backends.dummy.DummyBackend"}}
```

入队任务的结果可以从后端的 [`results`](https://docs.djangoproject.com/en/6.1/ref/tasks/#django.tasks.backends.dummy.DummyBackend.results) 属性中获取：

```pycon
>>> from django.tasks import default_task_backend
>>> my_task.enqueue()
>>> len(default_task_backend.results)
1
```

已存储的结果可以使用 [`clear()`](https://docs.djangoproject.com/en/6.1/ref/tasks/#django.tasks.backends.dummy.DummyBackend.clear) 方法清除：

```pycon
>>> default_task_backend.clear()
>>> len(default_task_backend.results)
0
```

### 第三方后端

正如本节开头所提到的，Django 自带的后端仅适用于开发和测试。生产系统应当依赖那些提供 Worker 进程和持久化队列实现的后端。可用的第三方后端列在 [社区生态页面](https://www.djangoproject.com/community/ecosystem/#tasks) 和 [Django Packages 上的 Tasks 框架列表](https://djangopackages.org/grids/g/task-framework/) 中。

要在 Django 中使用外部任务后端，请使用其 Python 导入路径作为 [`TASKS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TASKS) 配置的 [`BACKEND`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TASKS-BACKEND)，如下所示：

```python
TASKS = {
    "default": {
        "BACKEND": "path.to.backend",
    }
}
```

任务后端是继承 [`BaseTaskBackend`](https://docs.djangoproject.com/en/6.1/ref/tasks/#django.tasks.backends.base.BaseTaskBackend) 的类。它至少必须实现 [`BaseTaskBackend.enqueue()`](https://docs.djangoproject.com/en/6.1/ref/tasks/#django.tasks.backends.base.BaseTaskBackend.enqueue)。如果你要构建自己的后端，可以把内置的任务后端作为参考实现。你可以在 Django 源码的 [django/tasks/backends/](https://github.com/django/django/blob/main/django/tasks/backends/) 目录中找到这些代码。

### 异步支持

Django 对异步任务后端的支持仍在发展中。

[`BaseTaskBackend`](https://docs.djangoproject.com/en/6.1/ref/tasks/#django.tasks.backends.base.BaseTaskBackend) 的所有基础方法都有异步变体。按照约定，所有方法的异步版本都以 `a` 为前缀。两种变体的参数相同。

### 获取后端

可以使用 `task_backends` 连接处理器获取后端：

```python
from django.tasks import task_backends

task_backends["default"]  # The default backend
task_backends["reserve"]  # Another backend
```

“default”后端可以通过 `default_task_backend` 获取：

```python
from django.tasks import default_task_backend
```

## 定义任务

任务通过在模块级函数上使用 [`django.tasks.task()`](https://docs.djangoproject.com/en/6.1/ref/tasks/#django.tasks.task) 装饰器来定义：

```python
from django.core.mail import send_mail
from django.tasks import task

@task
def email_users(emails, subject, message):
    return send_mail(
        subject=subject, message=message, from_email=None, recipient_list=emails
    )
```

该装饰器的返回值是一个 [`Task`](https://docs.djangoproject.com/en/6.1/ref/tasks/#django.tasks.Task) 实例。

[`Task`](https://docs.djangoproject.com/en/6.1/ref/tasks/#django.tasks.Task) 的属性可以通过 `@task` 装饰器的参数自定义：

```python
from django.core.mail import send_mail
from django.tasks import task

@task(priority=2, queue_name="emails")
def email_users(emails, subject, message):
    return send_mail(
        subject=subject, message=message, from_email=None, recipient_list=emails
    )
```

按约定，任务定义在 `tasks.py` 文件中，不过这并非强制要求。

### 任务上下文

有时，正在运行的 `Task` 可能需要知道关于它如何被入队、以及它正在如何被执行的上下文信息。这可以通过接收一个 `context` 参数来获得，该参数是 [`TaskContext`](https://docs.djangoproject.com/en/6.1/ref/tasks/#django.tasks.TaskContext) 的实例。

要把任务上下文作为参数接收进任务函数，请在定义它时传入 `takes_context`：

```python
import logging
from django.core.mail import send_mail
from django.tasks import task

logger = logging.getLogger(__name__)

@task(takes_context=True)
def email_users(context, emails, subject, message):
    logger.debug(
        f"Attempt {context.attempt} to send user email. Task result id: {context.task_result.id}."
    )
    return send_mail(
        subject=subject, message=message, from_email=None, recipient_list=emails
    )
```

### 修改任务

在入队任务之前，可能需要修改任务的某些参数。例如，给它比通常更高的优先级。

`Task` 实例不能被直接修改。取而代之，可以用 [`using()`](https://docs.djangoproject.com/en/6.1/ref/tasks/#django.tasks.Task.using) 方法创建一个修改后的实例，而保持原实例不变。例如：

```pycon
>>> email_users.priority
0
>>> email_users.using(priority=10).priority
10
```

## 入队任务

要把任务加入队列存储以便它被执行，请对任务调用 [`enqueue()`](https://docs.djangoproject.com/en/6.1/ref/tasks/#django.tasks.Task.enqueue) 方法。如果任务接收参数，可以原样传入。例如：

```python
result = email_users.enqueue(
    emails=["user@example.com"],
    subject="You have a message",
    message="Hello there!",
)
```

它返回一个 [`TaskResult`](https://docs.djangoproject.com/en/6.1/ref/tasks/#django.tasks.TaskResult)，可用于在任务执行完毕后获取其结果。

要在 `async` 上下文中入队任务，可以使用 [`aenqueue()`](https://docs.djangoproject.com/en/6.1/ref/tasks/#django.tasks.Task.aenqueue)，它是 [`enqueue()`](https://docs.djangoproject.com/en/6.1/ref/tasks/#django.tasks.Task.enqueue) 的 `async` 变体。

由于任务的参数和返回值都会被序列化为 JSON，它们必须是可 JSON 序列化的：

```pycon
>>> process_data.enqueue(datetime.now())
Traceback (most recent call last):
...
TypeError: Object of type datetime is not JSON serializable
```

参数还必须能够在 [`json.dumps()`](https://docs.python.org/3/library/json.html#json.dumps)/[`json.loads()`](https://docs.python.org/3/library/json.html#json.loads) 循环中往返而不改变类型。例如，考虑下面这个任务：

```python
@task()
def double_dictionary(key):
    return {key: key * 2}
```

在把 `ImmediateBackend` 配置为默认后端的情况下：

```pycon
>>> result = double_dictionary.enqueue((1, 2, 3))
>>> result.status
FAILED
>>> result.errors[0].traceback
Traceback (most recent call last):
...
TypeError: unhashable type: 'list'
```

`double_dictionary` 任务会失败，因为在 JSON 往返之后，元组 `(1, 2, 3)` 变成了列表 `[1, 2, 3]`，而列表不能用作字典的键。

一般来说，诸如模型实例这类复杂对象，或 `datetime` 和 `tuple` 这类内置类型，如果不做额外转换，不能在任务中使用。

### 事务

对大多数后端而言，任务在独立的进程中运行，使用不同的数据库连接。在使用事务时，如果不等待事务提交，Worker 可能就会开始处理某个任务，而该任务使用了它此时还无法访问的对象。

例如，考虑这个简化的例子：

```python
@task
def my_task(thing_num):
    Thing.objects.get(num=thing_num)

with transaction.atomic():
    Thing.objects.create(num=1)
    my_task.enqueue(thing_num=1)
```

要避免 `my_task` 在 `Thing` 提交到数据库之前运行这种情形，请使用 [`transaction.on_commit()`](../db/transactions/index.md#django.db.transaction.on_commit)，通过 [`functools.partial()`](https://docs.python.org/3/library/functools.html#functools.partial) 把所有参数绑定到 [`enqueue()`](https://docs.djangoproject.com/en/6.1/ref/tasks/#django.tasks.Task.enqueue)：

```python
from functools import partial

from django.db import transaction

with transaction.atomic():
    Thing.objects.create(num=1)
    transaction.on_commit(partial(my_task.enqueue, thing_num=1))
```

## 任务结果

入队 `Task` 时，你会得到一个 [`TaskResult`](https://docs.djangoproject.com/en/6.1/ref/tasks/#django.tasks.TaskResult)，不过通常从别处（例如另一个请求或另一个任务）获取结果会更有用。

每个 `TaskResult` 都有一个唯一的 [`id`](https://docs.djangoproject.com/en/6.1/ref/tasks/#django.tasks.TaskResult.id)，在入队该任务的代码执行完毕后，可以用它来标识并获取结果。

[`get_result()`](https://docs.djangoproject.com/en/6.1/ref/tasks/#django.tasks.Task.get_result) 方法可以根据 `id` 获取结果：

```python
# Later, somewhere else...
result = email_users.get_result(result_id)
```

要获取 `TaskResult`，无论它来自哪种 `Task`，都可以使用后端上的 [`get_result()`](https://docs.djangoproject.com/en/6.1/ref/tasks/#django.tasks.Task.get_result) 方法：

```python
from django.tasks import default_task_backend

result = default_task_backend.get_result(result_id)
```

要在 `async` 上下文中获取结果，可以使用 [`aget_result()`](https://docs.djangoproject.com/en/6.1/ref/tasks/#django.tasks.Task.aget_result)，它是后端和 `Task` 上 [`get_result()`](https://docs.djangoproject.com/en/6.1/ref/tasks/#django.tasks.Task.get_result) 的 `async` 变体。

有些后端，例如内置的 `ImmediateBackend`，不支持 `get_result()`。在这些后端上调用 `get_result()` 会引发 [`NotImplementedError`](https://docs.python.org/3/builtins/exceptions.html#NotImplementedError)。

### 更新结果

`TaskResult` 包含的是任务在被获取那一刻的执行状态。如果任务在调用 [`get_result()`](https://docs.djangoproject.com/en/6.1/ref/tasks/#django.tasks.Task.get_result) 之后才结束，它不会更新。

要刷新这些值，请调用 [`django.tasks.TaskResult.refresh()`](https://docs.djangoproject.com/en/6.1/ref/tasks/#django.tasks.TaskResult.refresh) 方法：

```pycon
>>> result.status
RUNNING
>>> result.refresh()  # or await result.arefresh()
>>> result.status
SUCCESSFUL
```

### 返回值

如果你的任务函数返回了内容，可以从 [`django.tasks.TaskResult.return_value`](https://docs.djangoproject.com/en/6.1/ref/tasks/#django.tasks.TaskResult.return_value) 属性中获取：

```pycon
>>> result.status
SUCCESSFUL
>>> result.return_value
42
```

如果任务尚未执行完毕，或者已经失败，会引发 [`ValueError`](https://docs.python.org/3/builtins/exceptions.html#ValueError)：

```pycon
>>> result.status
RUNNING
>>> result.return_value
Traceback (most recent call last):
...
ValueError: Task has not finished yet
```

### 错误

如果任务没有成功，而是引发了异常 —— 无论是任务自身的代码还是运行它的过程引发的 —— 该异常和回溯信息都会被保存到 [`django.tasks.TaskResult.errors`](https://docs.djangoproject.com/en/6.1/ref/tasks/#django.tasks.TaskResult.errors) 列表中。

`errors` 中的每一项都是一个 [`TaskError`](https://docs.djangoproject.com/en/6.1/ref/tasks/#django.tasks.TaskError)，包含执行过程中引发的错误的相关信息：

```pycon
>>> result.errors[0].exception_class
<class 'ValueError'>
```

注意这只是异常的类型，不包含其他值。回溯信息会被简化成一个字符串，你可以用它来帮助调试：

```pycon
>>> result.errors[0].traceback
Traceback (most recent call last):
...
TypeError: Object of type datetime is not JSON serializable
```
