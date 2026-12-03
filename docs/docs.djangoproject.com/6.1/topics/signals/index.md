---
source_url: https://docs.djangoproject.com/en/6.1/topics/signals/
source_hash: sha256:566d94bce9b92527bf0e4d84d6632763d51459bf4f27116db1ed0636a05eb393
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 信号

Django 包含一个“信号调度器”（signal dispatcher），它帮助解耦的应用在框架的其他地方发生动作时得到通知。简而言之，信号允许某些*发送者*通知一组*接收器*某个动作已经发生。当许多段代码都可能对同一事件感兴趣时，它们尤其有用。

例如，第三方应用可以注册以接收配置变更的通知：

```python
from django.apps import AppConfig
from django.core.signals import setting_changed

def my_receiver(sender, **kwargs):
    print("Setting changed!")

class MyAppConfig(AppConfig):
    ...

    def ready(self):
        setting_changed.connect(my_receiver)
```

Django 的 [内置信号](https://docs.djangoproject.com/en/6.1/ref/signals/) 让用户代码能够接收某些动作的通知。

你也可以定义并发送自己的自定义信号。参见下面的 [定义并发送信号](#defining-and-sending-signals)。

> **警告**
>
> 信号给人一种松耦合的表象，但它们很快就会导致代码难以理解、调整和调试。
>
> 只要可能，你应该选择直接调用处理代码，而不是通过信号来分发。

## 监听信号

要接收信号，可以使用 [`Signal.connect()`](#django.dispatch.Signal.connect) 方法注册一个*接收器*函数。信号被发送时，接收器函数就会被调用。信号的所有接收器函数会按照注册顺序逐个调用。

**Signal.connect(*receiver*, *sender=None*, *weak=True*, *dispatch_uid=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/dispatch/dispatcher.py#L102)**

**参数：**

- **receiver** – 将连接到该信号的回调函数。参见 [接收器函数](#receiver-functions) 了解更多信息。
- **sender** – 指定某个特定的发送者，只接收它发出的信号。参见 [连接到特定发送者发送的信号](#connecting-to-specific-signals) 了解更多信息。
- **weak** – Django 默认以弱引用保存信号接收器。因此，如果你的接收器是一个局部函数，它可能会被垃圾回收。要防止这种情况，请在调用信号的 `connect()` 方法时传入 `weak=False`。
- **dispatch_uid** – 在可能重复发送信号的情况下，用于标识信号接收器的唯一标识符。参见 [防止重复信号](#preventing-duplicate-signals) 了解更多信息。

让我们通过注册一个在每个 HTTP 请求结束后被调用的信号来看看它是如何工作的。我们将连接到 [`request_finished`](https://docs.djangoproject.com/en/6.1/ref/signals/#django.core.signals.request_finished) 信号。

### 接收器函数

首先，我们需要定义一个接收器函数。接收器可以是任意的 Python 函数或方法：

```python
def my_receiver(sender, **kwargs):
    print("Request finished!")
```

注意该函数接收一个 `sender` 参数，以及通配的关键字参数（`**kwargs`）；所有信号接收器都必须接收这些参数。

我们会在 [稍后](#connecting-to-specific-signals) 讨论发送者，现在先来看 `**kwargs` 参数。所有信号都会发送关键字参数，并且可能随时改变这些关键字参数。对于 [`request_finished`](https://docs.djangoproject.com/en/6.1/ref/signals/#django.core.signals.request_finished) 来说，文档说明它不发送任何参数，这意味着我们可能会想把信号处理写成 `my_receiver(sender)`。

这样做是错误的 —— 事实上，如果这样做，Django 会抛出错误。这是因为任何时候都可能向信号添加参数，而你的接收器必须能够处理这些新参数。

接收器也可以是异步函数，签名相同，但使用 `async def` 声明：

```python
async def my_receiver(sender, **kwargs):
    await asyncio.sleep(5)
    print("Request finished!")
```

信号既可以同步发送，也可以异步发送，接收器会自动适配正确的调用方式。参见 [发送信号](#sending-signals) 了解更多信息。

### 连接接收器函数

有两种方法可以把接收器连接到信号。你可以采用手动连接的方式：

```python
from django.core.signals import request_finished

request_finished.connect(my_receiver)
```

或者，你可以使用 [`receiver()`](#django.dispatch.receiver) 装饰器：

**receiver(*signal*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/dispatch/dispatcher.py#L536)**

**参数：**

- **signal** – 一个信号，或一个信号列表，用于把函数连接到它们。
- **kwargs** – 传给 [函数](#receiver-functions) 的通配关键字参数。

下面是用装饰器连接的方式：

```python
from django.core.signals import request_finished
from django.dispatch import receiver

@receiver(request_finished)
def my_receiver(sender, **kwargs):
    print("Request finished!")
```

现在，每次请求结束时，我们的 `my_receiver` 函数都会被调用。

> **这段代码应该放在哪里？**
>
> 严格来说，信号处理和注册代码可以放在任何你喜欢的地方，不过建议避开应用的根模块和它的 `models` 模块，以减少导入代码带来的副作用。
>
> 在实践中，信号接收器通常定义在与之相关的应用的 `signals` 子模块中。信号接收器在应用 [配置类](https://docs.djangoproject.com/en/6.1/ref/applications/#configuring-applications-ref) 的 [`ready()`](https://docs.djangoproject.com/en/6.1/ref/applications/#django.apps.AppConfig.ready) 方法中连接。如果你使用 [`receiver()`](#django.dispatch.receiver) 装饰器，请在 [`ready()`](https://docs.djangoproject.com/en/6.1/ref/applications/#django.apps.AppConfig.ready) 内部导入 `signals` 子模块，这会隐式地连接信号接收器：
>
> ```python
> from django.apps import AppConfig
> from django.core.signals import request_finished
>
>
> class MyAppConfig(AppConfig):
>     ...
>
>     def ready(self):
>         # Implicitly connect signal receivers decorated with @receiver.
>         from . import signals
>
>         # Explicitly connect a signal handler.
>         request_finished.connect(signals.my_receiver)
> ```

> **注意**
>
> 在测试过程中，[`ready()`](https://docs.djangoproject.com/en/6.1/ref/applications/#django.apps.AppConfig.ready) 方法可能被执行多次，因此如果你的接收器是某个可能被重建的实例上的绑定方法，你可能需要 [防止信号重复](#preventing-duplicate-signals)。

### 连接到特定发送者发送的信号

有些信号会被发送很多次，但你只关心其中的某个子集。例如，考虑模型被保存之前发送的 [`django.db.models.signals.pre_save`](https://docs.djangoproject.com/en/6.1/ref/signals/#django.db.models.signals.pre_save) 信号。大多数情况下，你不需要知道*任何*模型被保存，只需要知道某个*特定*模型被保存。

在这些情况下，你可以注册只接收特定发送者发出的信号。对于 [`django.db.models.signals.pre_save`](https://docs.djangoproject.com/en/6.1/ref/signals/#django.db.models.signals.pre_save)，发送者就是被保存的模型类，因此你可以指明只想接收某个模型发出的信号：

```python
from django.db.models.signals import pre_save
from django.dispatch import receiver
from myapp.models import MyModel

@receiver(pre_save, sender=MyModel)
def my_handler(sender, **kwargs): ...
```

只有当 `MyModel` 的实例被保存时，`my_handler` 函数才会被调用。

不同的信号使用不同的对象作为发送者；你需要查阅 [内置信号文档](https://docs.djangoproject.com/en/6.1/ref/signals/) 了解每个具体信号的细节。

### 防止重复信号

当没有提供 `dispatch_uid` 时，Django 使用 Python 对象标识来识别每个接收器，并且只注册一次。对于模块级函数、静态方法和类方法，其标识是稳定的，因此多次连接同一个接收器不会产生任何效果：

```python
def my_handler(sender, **kwargs): ...

my_signal.connect(my_handler)  # Running this code again is a no-op.
```

接收 `self` 参数的绑定方法则不同。它们的标识与特定实例绑定，因此从新实例连接同一个方法会把它注册为额外的接收器：

```python
def connect_signals():
    backend = Backend()
    my_signal.connect(backend.my_handler)  # A distinct receiver.

connect_signals()  # Running this code again registers another receiver.
```

当使用绑定方法作为接收器时，可以通过提供一个唯一的 `dispatch_uid` 来避免多次注册。这个标识符通常是字符串，不过任何可哈希对象都可以。对于每个唯一的 `dispatch_uid` 值，接收器只会被绑定到信号一次：

```python
from django.core.signals import request_finished

request_finished.connect(my_receiver, dispatch_uid="my_unique_identifier")
```

## 定义并发送信号

你的应用可以利用信号基础设施并提供自己的信号。

> **何时使用自定义信号**
>
> 信号是隐式的函数调用，会使调试更困难。如果你自定义信号的发送者和接收者都在你的项目内，那么更好的做法是使用显式的函数调用。

### 定义信号

**class Signal[[source]](https://github.com/django/django/blob/stable/6.1.x/django/dispatch/dispatcher.py#L68)**

所有信号都是 [`django.dispatch.Signal`](#django.dispatch.Signal) 的实例。

例如：

```python
import django.dispatch

pizza_done = django.dispatch.Signal()
```

这声明了一个 `pizza_done` 信号。

### 发送信号

在 Django 中有两种同步发送信号的方式。

**Signal.send(*sender*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/dispatch/dispatcher.py#L219)**

**Signal.send_robust(*sender*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/dispatch/dispatcher.py#L330)**

信号也可以异步发送。

**Signal.asend(*sender*, ***kwargs*)**

**Signal.asend_robust(*sender*, ***kwargs*)**

要发送信号，可以调用 [`Signal.send()`](#django.dispatch.Signal.send)、[`Signal.send_robust()`](#django.dispatch.Signal.send_robust)、[`await Signal.asend()`](#django.dispatch.Signal.asend) 或 [`await Signal.asend_robust()`](#django.dispatch.Signal.asend_robust)。你必须提供 `sender` 参数（大多数时候是一个类），并且可以提供任意多个其他关键字参数。

例如，发送我们的 `pizza_done` 信号可能像这样：

```python
class PizzaStore:
    ...

    def send_pizza(self, toppings, size):
        pizza_done.send(sender=self.__class__, toppings=toppings, size=size)
        ...
```

四个方法都返回一个由元组对组成的列表 `[(receiver, response), ...]`，表示被调用的接收器函数列表及其响应值。

`send()` 与 `send_robust()` 的区别在于如何处理接收器函数抛出的异常。`send()` *不*捕获接收器抛出的任何异常；它只是让错误继续传播。因此在出现错误时，并非所有接收器都能收到信号通知。

`send_robust()` 捕获所有派生自 Python 的 `Exception` 类的错误，并确保所有接收器都收到信号通知。如果发生错误，错误实例会出现在抛出该错误的接收器对应的元组对中。

调用 `send_robust()` 时返回的错误，其回溯信息位于该错误的 `__traceback__` 属性上。

`asend()` 与 `send()` 类似，但它是必须被 await 的协程：

```python
async def asend_pizza(self, toppings, size):
    await pizza_done.asend(sender=self.__class__, toppings=toppings, size=size)
    ...
```

无论同步还是异步，接收器都会被正确地适配到使用 `send()` 还是 `asend()`。通过 `asend()` 调用时，同步接收器会使用 [`sync_to_async()`](../async/index.md#asgiref.sync.sync_to_async) 调用。通过 `send()` 调用时，异步接收器会使用 [`async_to_sync()`](../async/index.md#asgiref.sync.async_to_sync) 调用。与 [中间件的情况](../async/index.md#async-performance) 类似，以这种方式适配接收器会带来少许性能开销。请注意，为了减少 `send()` 或 `asend()` 调用内部的同步/异步调用方式切换次数，接收器在被调用之前会按其是否为异步进行分组。这意味着在同步接收器之前注册的异步接收器可能会在同步接收器之后执行。此外，异步接收器会使用 [`asyncio.TaskGroup`](https://docs.python.org/3/library/asyncio-task.html#asyncio.TaskGroup) 并发执行。

除异步请求-响应循环中的信号之外，所有内置信号都使用 [`Signal.send()`](#django.dispatch.Signal.send) 分发。

Django 6.1 中的变化：

在更早的版本中，异步接收器通过 `asyncio.gather()` 执行。

## 断开信号

**Signal.disconnect(*receiver=None*, *sender=None*, *dispatch_uid=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/dispatch/dispatcher.py#L179)**

要把接收器从信号上断开，请调用 [`Signal.disconnect()`](#django.dispatch.Signal.disconnect)。参数与 [`Signal.connect()`](#django.dispatch.Signal.connect) 中所述相同。如果接收器被断开，该方法返回 `True`，否则返回 `False`。当 `sender` 以 `<app label>.<model>` 的惰性引用形式传入时，该方法始终返回 `None`。

`receiver` 参数指明要断开的已注册接收器。如果使用 `dispatch_uid` 来标识接收器，它可以是 `None`。
