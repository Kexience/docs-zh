---
source_url: https://docs.djangoproject.com/en/6.1/ref/tasks/
source_hash: sha256:21621572992460ecc52656a4ffe72f55f0c44231c0ac3650e9e3d3d94831556c
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 任务

Django 6.0 中的新增功能。

任务框架提供了后台工作的契约与基础设施，而不是运行它的引擎。Tasks API 定义了工作如何被描述、排队和跟踪，但把实际执行留给外部基础设施。

## 任务定义

### `task` 装饰器

**task(***, *priority=0*, *queue_name='default'*, *backend='default'*, *takes_context=False*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/tasks/base.py#L151)**

`@task` 装饰器定义一个 [`Task`](#django.tasks.Task) 实例。所有关键字参数都会直接传给后端的 `task_class`（默认为 [`Task`](#django.tasks.Task)）。

支持以下标准参数：

- `priority`：设置 `Task` 的 [`priority`](#django.tasks.Task.priority)。默认为 0。
- `queue_name`：设置 `Task` 的 [`queue_name`](#django.tasks.Task.queue_name)。默认为 `"default"`。
- `backend`：设置 `Task` 的 [`backend`](#django.tasks.Task.backend)。默认为 `"default"`。
- `takes_context`：控制 `Task` 函数是否接受 [`TaskContext`](#django.tasks.TaskContext)。默认为 `False`。详情请参阅[任务上下文](../../topics/tasks/index.md#task-context)。

自定义任务后端可以定义接受额外参数的自定义 `task_class`。这些参数可以通过 `@task` 装饰器传入：

```python
@task(foo=5, bar=600)
def my_task():
    pass
```

Django 6.1 中的变更：

添加了对向 `@task` 装饰器传递任意 `**kwargs` 的支持。

如果定义的任务根据后端判断无效，则会引发 [`InvalidTask`](#django.tasks.exceptions.InvalidTask)。

用法示例请参阅[定义任务](../../topics/tasks/index.md#defining-tasks)。

### `Task`

**class Task[[source]](https://github.com/django/django/blob/stable/6.1.x/django/tasks/base.py#L45)**

表示一个要在后台运行的任务。任务应使用 [`task()`](#django.tasks.task) 装饰器定义。

`Task` 的属性不可修改。详情请参阅[修改任务](../../topics/tasks/index.md#modifying-tasks)。

**priority**

`Task` 的优先级。优先级必须介于 -100 和 100 之间，数值越大优先级越高，会被更早运行。

后端必须将 [`supports_priority`](#django.tasks.backends.base.BaseTaskBackend.supports_priority) 设为 `True` 才能使用此功能。

**backend**

`Task` 应入队到的后端别名。它必须与 [`BACKEND`](../settings/index.md#std-setting-TASKS-BACKEND) 中定义的后端匹配。

**queue_name**

`Task` 将被入队到的队列名称。默认为 `"default"`。它必须与 [`QUEUES`](../settings/index.md#std-setting-TASKS-QUEUES) 中定义的队列匹配，除非 [`QUEUES`](../settings/index.md#std-setting-TASKS-QUEUES) 被设为 `[]`。

**run_after**

`Task` 将被执行的最早时间。它可以是一个相对于当前时间的 [`timedelta`](https://docs.python.org/3/library/datetime.html#datetime.timedelta)，一个带时区的 [`datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime)，或者在不受约束时为 `None`。默认为 `None`。

该属性可以使用 [`using()`](#django.tasks.Task.using) 设置。

后端必须将 [`supports_defer`](#django.tasks.backends.base.BaseTaskBackend.supports_defer) 设为 `True` 才能使用此功能。否则会引发 [`InvalidTask`](#django.tasks.exceptions.InvalidTask)。

**name[[source]](https://github.com/django/django/blob/stable/6.1.x/django/tasks/base.py#L76)**

被 [`task()`](#django.tasks.task) 装饰的函数的名称。该名称不一定唯一。

**using(***, *priority=None*, *backend=None*, *queue_name=None*, *run_after=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/tasks/base.py#L79)**

创建一个带有修改后默认值的新 `Task`。原有的 `Task` 保持不变。

`using` 允许修改以下属性：

- [`priority`](#django.tasks.Task.priority)
- [`backend`](#django.tasks.Task.backend)
- [`queue_name`](#django.tasks.Task.queue_name)
- [`run_after`](#django.tasks.Task.run_after)

用法示例请参阅[修改任务](../../topics/tasks/index.md#modifying-tasks)。

**enqueue(**args*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/tasks/base.py#L100)**

把 `Task` 入队到 Task 后端以便稍后执行。

参数会经过一次 [`json.dumps()`](https://docs.python.org/3/library/json.html#json.dumps)/[`json.loads()`](https://docs.python.org/3/library/json.html#json.loads) 往返循环后再传给 `Task` 的函数。因此，所有参数都必须是 JSON 可序列化的，并且在往返之后保持其类型。

如果任务根据后端判断无效，则会引发 [`InvalidTask`](#django.tasks.exceptions.InvalidTask)。

用法示例请参阅[入队任务](../../topics/tasks/index.md#enqueueing-tasks)。

**aenqueue(**args*, ***kwargs*)**

[`enqueue`](#django.tasks.Task.enqueue) 的 `async` 变体。

**get_result(*result_id*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/tasks/base.py#L108)**

按 id 获取结果。

如果结果不存在，则会引发 [`TaskResultDoesNotExist`](#django.tasks.exceptions.TaskResultDoesNotExist)。如果结果的类型与当前 Task 不同，则会引发 [`TaskResultMismatch`](#django.tasks.exceptions.TaskResultMismatch)。如果后端不支持 `get_result()`，则会引发 [`NotImplementedError`](https://docs.python.org/3/builtins/exceptions.html#NotImplementedError)。

**aget_result(**args*, ***kwargs*)**

[`get_result`](#django.tasks.Task.get_result) 的 `async` 变体。

## 任务上下文

**class TaskContext[[source]](https://github.com/django/django/blob/stable/6.1.x/django/tasks/base.py#L267)**

包含正在运行的 [`Task`](#django.tasks.Task) 的上下文。只有在 Task 定义时设置了 `takes_context=True`，上下文才会传递给该 Task。

`TaskContext` 的属性不可修改。

**task_result**

当前正在运行的 [`TaskResult`](#django.tasks.TaskResult)。

**attempt[[source]](https://github.com/django/django/blob/stable/6.1.x/django/tasks/base.py#L271)**

此 Task 当前执行尝试的次数，从 1 开始。

## 任务结果

**class TaskResultStatus[[source]](https://github.com/django/django/blob/stable/6.1.x/django/tasks/base.py#L33)**

表示 [`TaskResult`](#django.tasks.TaskResult) 状态的 Enum。

**READY**

[`Task`](#django.tasks.Task) 刚刚入队，或者已准备好再次执行。

**RUNNING**

[`Task`](#django.tasks.Task) 当前正在执行。

**FAILED**

[`Task`](#django.tasks.Task) 在执行期间引发了异常，或者无法启动。

**SUCCESSFUL**

[`Task`](#django.tasks.Task) 已成功执行完毕。

**class TaskResult[[source]](https://github.com/django/django/blob/stable/6.1.x/django/tasks/base.py#L203)**

`TaskResult` 存储关于 [`Task`](#django.tasks.Task) 某次具体执行的信息。

`TaskResult` 的属性不可修改。

**task**

该结果是为哪个 [`Task`](#django.tasks.Task) 入队的。

**id**

该结果的唯一标识符，可以传给 [`Task.get_result()`](#django.tasks.Task.get_result)。

id 的格式取决于所使用的后端。任务结果 id 始终是少于 64 个字符的字符串。

更多细节请参阅[任务结果](../../topics/tasks/index.md#task-results)。

**status**

结果的 [`status`](#django.tasks.TaskResultStatus)。

**enqueued_at**

`Task` 入队的时间。

**started_at**

`Task` 在首次尝试时开始执行的时间。

**last_attempted_at**

最近一次 `Task` 运行开始执行的时间。

**finished_at**

`Task` 完成执行的时间，无论它是失败还是成功。

**backend**

结果来自哪个后端。

**errors**

一个 [`TaskError`](#django.tasks.TaskError) 实例列表，对应 Task 每次执行过程中引发的错误。

**return_value[[source]](https://github.com/django/django/blob/stable/6.1.x/django/tasks/base.py#L228)**

`Task` 函数的返回值。

如果 `Task` 没有成功完成，则会引发 [`ValueError`](https://docs.python.org/3/builtins/exceptions.html#ValueError)。

用法示例请参阅[返回值](../../topics/tasks/index.md#task-return-values)。

**refresh()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/tasks/base.py#L250)**

从队列存储中刷新该结果的属性。

**arefresh()**

[`TaskResult.refresh()`](#django.tasks.TaskResult.refresh) 的 `async` 变体。

**is_finished[[source]](https://github.com/django/django/blob/stable/6.1.x/django/tasks/base.py#L243)**

`Task` 是否已结束（成功与否不限）。

**attempts[[source]](https://github.com/django/django/blob/stable/6.1.x/django/tasks/base.py#L247)**

Task 已运行的次数。

如果任务当前正在运行，它不计为一次尝试。

**worker_ids**

已执行该 Task 的 worker 的 id。

### 任务错误

**class TaskError**

包含关于 `Task` 执行期间引发的错误的信息。

**traceback**

`Task` 失败时所引发异常的 traceback（以字符串形式）。

**exception_class**

执行 `Task` 时引发的异常类。

## 后端

后端负责处理任务如何存储和执行。所有后端共享由 `BaseTaskBackend` 定义的公共接口，它规定了入队任务和获取结果的核心方法。

### 基础后端

**class BaseTaskBackend[[source]](https://github.com/django/django/blob/stable/6.1.x/django/tasks/backends/base.py#L19)**

`BaseTaskBackend` 是所有任务后端的父类。

**task_class**

使用 [`task()`](#django.tasks.task) 装饰器创建任务时使用的 [`Task`](#django.tasks.Task) 子类。默认为 [`Task`](#django.tasks.Task)。自定义后端可以覆盖它，以使用带有额外属性的自定义 `Task` 子类。

**options**

任务后端的额外参数字典。这些参数通过 [`OPTIONS`](../settings/index.md#std-setting-TASKS-OPTIONS) 配置项提供。

**enqueue(*task*, *args*, *kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/tasks/backends/base.py#L86)**

继承 `BaseTaskBackend` 的任务后端至少应实现此方法。

实现后，`enqueue()` 会把 `task`（一个 [`Task`](#django.tasks.Task) 实例）入队以便稍后执行。`args` 是位置参数，`kwargs` 是要传给 `task` 的关键字参数。返回一个 [`TaskResult`](#django.tasks.TaskResult)。

**aenqueue(*task*, *args*, *kwargs*)**

[`BaseTaskBackend.enqueue()`](#django.tasks.backends.base.BaseTaskBackend.enqueue) 的 `async` 变体。

**get_result(*result_id*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/tasks/backends/base.py#L95)**

按 id 获取结果。如果结果不存在，则会引发 [`TaskResultDoesNotExist`](#django.tasks.exceptions.TaskResultDoesNotExist)。

如果后端不支持 `get_result()`，则会引发 [`NotImplementedError`](https://docs.python.org/3/builtins/exceptions.html#NotImplementedError)。

**aget_result(*result_id*)**

[`BaseTaskBackend.get_result()`](#django.tasks.backends.base.BaseTaskBackend.get_result) 的 `async` 变体。

**validate_task(*task*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/tasks/backends/base.py#L42)**

验证所提供的 `Task` 是否能使用该后端入队。如果任务无效，则会引发 [`InvalidTask`](#django.tasks.exceptions.InvalidTask)。

#### 功能标志

某些后端可能不支持 Django 提供的全部功能。可以识别后端支持的功能，并据此调整行为。

**BaseTaskBackend.supports_defer**

后端是否支持使用 [`run_after`](#django.tasks.Task.run_after) 属性把任务入队到指定时间之后执行。

**BaseTaskBackend.supports_async_task**

后端是否支持入队异步函数（协程）。

**BaseTaskBackend.supports_get_result**

后端是否支持在其他线程中于任务入队后获取 `Task` 结果。

**BaseTaskBackend.supports_priority**

后端是否支持按任务的 [`priority`](#django.tasks.Task.priority) 排序执行。

下表列出了[内置后端](#task-available-backends)各自支持哪些功能：

| 功能 | [`DummyBackend`](#django.tasks.backends.dummy.DummyBackend) | [`ImmediateBackend`](#django.tasks.backends.immediate.ImmediateBackend) |
|---|---|---|
| [`supports_defer`](#django.tasks.backends.base.BaseTaskBackend.supports_defer) | 是 | 否 |
| [`supports_async_task`](#django.tasks.backends.base.BaseTaskBackend.supports_async_task) | 是 | 是 |
| [`supports_get_result`](#django.tasks.backends.base.BaseTaskBackend.supports_get_result) | 否 | 否 [[1]](#fnimmediateresult) |
| [`supports_priority`](#django.tasks.backends.base.BaseTaskBackend.supports_priority) | 是 [[2]](#fndummypriority) | 是 [[3]](#fnimmediatepriority) |

### 可用后端

Django 只包含用于开发和测试的后端。它们支持本地执行与检查，生产就绪的后端请参阅[配置任务后端](../../topics/tasks/index.md#configuring-a-task-backend)。

#### 立即后端

**class ImmediateBackend[[source]](https://github.com/django/django/blob/stable/6.1.x/django/tasks/backends/immediate.py#L15)**

[立即后端](../../topics/tasks/index.md#immediate-task-backend)会立即执行任务，而不是在后台执行。

#### 虚拟后端

**class DummyBackend[[source]](https://github.com/django/django/blob/stable/6.1.x/django/tasks/backends/dummy.py#L12)**

[虚拟后端](../../topics/tasks/index.md#dummy-task-backend)不会执行入队的任务。它只存储任务结果以便稍后检查。

**results**

入队任务的结果列表，按入队顺序排列。

**clear()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/tasks/backends/dummy.py#L63)**

清空已存储的结果列表。

## 异常

**exception InvalidTask[[source]](https://github.com/django/django/blob/stable/6.1.x/django/tasks/exceptions.py#L8)**

当尝试入队的 [`Task`](#django.tasks.Task) 无效时引发。

**exception InvalidTaskBackend[[source]](https://github.com/django/django/blob/stable/6.1.x/django/tasks/exceptions.py#L12)**

当请求的 [`BaseTaskBackend`](#django.tasks.backends.base.BaseTaskBackend) 无效时引发。

**exception TaskResultDoesNotExist[[source]](https://github.com/django/django/blob/stable/6.1.x/django/tasks/exceptions.py#L16)**

当提供的 `result_id` 不存在时，由 [`get_result()`](#django.tasks.backends.base.BaseTaskBackend.get_result) 引发。

**exception TaskResultMismatch[[source]](https://github.com/django/django/blob/stable/6.1.x/django/tasks/exceptions.py#L20)**

当提供的 `result_id` 对应当前 Task 之外的其他 Task 时，由 [`get_result()`](#django.tasks.Task.get_result) 引发。

脚注

[[1](#id1)] 尽管 [`ImmediateBackend`](#django.tasks.backends.immediate.ImmediateBackend) 实现了 `get_result()` API，但它并不正式支持该方法，因为无法从其他线程获取结果。 [[2](#id2)] [`DummyBackend`](#django.tasks.backends.dummy.DummyBackend) 的 `supports_priority=True`，以便在测试中作为可直接替换的后端使用。由于该后端从不执行任务，`priority` 值没有效果。 [[3](#id3)] [`ImmediateBackend`](#django.tasks.backends.immediate.ImmediateBackend) 的 `supports_priority=True`，以便在测试中作为可直接替换的后端使用。由于任务一调度就运行，`priority` 值没有效果。
