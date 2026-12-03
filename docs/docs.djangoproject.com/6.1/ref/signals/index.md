---
source_url: https://docs.djangoproject.com/en/6.1/ref/signals/
source_hash: sha256:1c07480c39d2fe9c2fdca811781d6eba1d046083b0583dad42d4f0e279f8799e
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 信号

Django 发送的所有信号的列表。所有内置信号都使用 [`send()`](../../topics/signals/index.md#django.dispatch.Signal.send) 方法发送。

> **另见**
>
> 关于如何注册和接收信号的信息，请参阅[信号分发器](../../topics/signals/index.md)文档。
>
> [认证框架](../../topics/auth/index.md)会[在用户登录/注销时发送信号](../contrib/auth/index.md#topics-auth-signals)。

## 模型信号

[`django.db.models.signals`](#module-django.db.models.signals) 模块定义了一组由模型系统发送的信号。

> **警告**
>
> 信号可能会让你的代码更难维护。考虑在[自定义管理器](../../topics/db/managers/index.md#custom-managers)上实现一个辅助方法，既能更新模型又能执行额外逻辑，或者在[覆盖模型方法](../../topics/db/models/index.md#overriding-model-methods)之后，再考虑使用模型信号。

> **警告**
>
> 这些信号中有许多是由各种模型方法发送的，例如 `__init__()` 或 [`save()`](../models/instances/index.md#django.db.models.Model.save)，你可以在自己的代码中覆盖它们。
>
> 如果你覆盖了模型上的这些方法，你必须调用父类的方法，这些信号才会被发送。
>
> 另请注意，Django 默认把信号处理器存储为弱引用，因此如果你的处理器是局部函数，它可能会被垃圾回收。为防止这种情况，请在调用信号的 [`connect()`](../../topics/signals/index.md#django.dispatch.Signal.connect) 时传入 `weak=False`。

> **注意**
>
> 连接接收器时，模型信号的 `sender` 模型可以通过指定其完整应用标签来延迟引用。例如，在 `polls` 应用中定义的 `Question` 模型可以引用为 `'polls.Question'`。在处理循环导入依赖和可替换模型时，这种引用方式相当方便。

### `pre_init`

**django.db.models.signals.pre_init**

每当你实例化一个 Django 模型时，此信号会在模型 `__init__()` 方法的开始处发送。

随此信号发送的参数：

**`sender`**

刚刚创建了实例的模型类。

**`args`**

传给 `__init__()` 的位置参数列表。

**`kwargs`**

传给 `__init__()` 的关键字参数字典。

例如，[教程](../../intro/tutorial02/index.md)中有这样一行：

```python
q = Question(question_text="What's new?", pub_date=timezone.now())
```

发送给 [`pre_init`](#django.db.models.signals.pre_init) 处理器的参数将是：

| 参数 | 值 |
|---|---|
| `sender` | `Question`（类本身） |
| `args` | `[]`（空列表，因为没有向 `__init__()` 传递位置参数） |
| `kwargs` | `{'question_text': "What's new?",` `'pub_date': datetime.datetime(2012, 2, 26, 13, 0, 0, 775217, tzinfo=datetime.UTC)}` |

### `post_init`

**django.db.models.signals.post_init**

与 pre_init 类似，但这个信号是在 `__init__()` 方法结束时发送的。

随此信号发送的参数：

**`sender`**

同上：刚刚创建了实例的模型类。

**`instance`**

刚刚创建的模型的实际实例。

> **注意**
>
> 在发送 `post_init` 信号之前，[`instance._state`](../models/instances/index.md#django.db.models.Model._state) 尚未设置，因此 `_state` 属性总是具有其默认值。例如，`_state.db` 为 `None`。

> **警告**
>
> 出于性能考虑，你不应在 `pre_init` 或 `post_init` 信号的接收器中执行查询，因为在对查询集进行迭代时，每返回一个实例都会执行这些查询。

### `pre_save`

**django.db.models.signals.pre_save**

此信号在模型的 [`save()`](../models/instances/index.md#django.db.models.Model.save) 方法开始时发送。

随此信号发送的参数：

**`sender`**

模型类。

**`instance`**

正在保存的实际实例。

**`raw`**

一个布尔值；如果模型完全按所呈现的内容保存（即在加载[夹具](../../topics/db/fixtures/index.md#fixtures-explanation)时），则为 `True`。此时不应对数据库中的其他记录进行查询/修改，因为数据库可能尚未处于一致状态。

**`using`**

正在使用的数据库别名。

**`update_fields`**

传给 [`Model.save()`](../models/instances/index.md#django.db.models.Model.save) 的待更新字段集合；如果没有向 `save()` 传递 `update_fields`，则为 `None`。

### `post_save`

**django.db.models.signals.post_save**

与 [`pre_save`](#django.db.models.signals.pre_save) 类似，但此信号在 [`save()`](../models/instances/index.md#django.db.models.Model.save) 方法结束时发送。

随此信号发送的参数：

**`sender`**

模型类。

**`instance`**

正在保存的实际实例。

**`created`**

一个布尔值；如果创建了新记录，则为 `True`。

**`raw`**

一个布尔值；如果模型完全按所呈现的内容保存（即在加载[夹具](../../topics/db/fixtures/index.md#fixtures-explanation)时），则为 `True`。此时不应对数据库中的其他记录进行查询/修改，因为数据库可能尚未处于一致状态。

**`using`**

正在使用的数据库别名。

**`update_fields`**

传给 [`Model.save()`](../models/instances/index.md#django.db.models.Model.save) 的待更新字段集合；如果没有向 `save()` 传递 `update_fields`，则为 `None`。

### `pre_delete`

**django.db.models.signals.pre_delete**

在模型的 [`delete()`](../models/instances/index.md#django.db.models.Model.delete) 方法和查询集的 [`delete()`](../models/querysets/index.md#django.db.models.query.QuerySet.delete) 方法开始时发送。

随此信号发送的参数：

**`sender`**

模型类。

**`instance`**

正在删除的实际实例。

**`using`**

正在使用的数据库别名。

**`origin`**

删除操作源自的 `Model` 或 `QuerySet` 实例，即其 `delete()` 方法被调用的那个实例。

### `post_delete`

**django.db.models.signals.post_delete**

与 [`pre_delete`](#django.db.models.signals.pre_delete) 类似，但此信号在模型的 [`delete()`](../models/instances/index.md#django.db.models.Model.delete) 方法和查询集的 [`delete()`](../models/querysets/index.md#django.db.models.query.QuerySet.delete) 方法结束时发送。

随此信号发送的参数：

**`sender`**

模型类。

**`instance`**

正在删除的实际实例。

注意，该对象将不再存在于数据库中，因此对此实例做任何操作都要非常小心。

**`using`**

正在使用的数据库别名。

**`origin`**

删除操作源自的 `Model` 或 `QuerySet` 实例，即其 `delete()` 方法被调用的那个实例。

### `m2m_changed`

**django.db.models.signals.m2m_changed**

当模型实例上的 [`ManyToManyField`](../models/fields/index.md#django.db.models.ManyToManyField) 发生变化时发送。严格来说，这不是模型信号，因为它是由 [`ManyToManyField`](../models/fields/index.md#django.db.models.ManyToManyField) 发送的，但由于在跟踪模型变化方面它与 [`pre_save`](#django.db.models.signals.pre_save)/[`post_save`](#django.db.models.signals.post_save) 以及 [`pre_delete`](#django.db.models.signals.pre_delete)/[`post_delete`](#django.db.models.signals.post_delete) 相辅相成，所以也列在这里。

随此信号发送的参数：

**`sender`**

描述 [`ManyToManyField`](../models/fields/index.md#django.db.models.ManyToManyField) 的中间模型类。此类的定义多对多字段时会自动创建；你可以使用多对多字段上的 `through` 属性访问它。

**`instance`**

其多对多关系被更新的实例。这可以是 `sender` 的实例，也可以是 [`ManyToManyField`](../models/fields/index.md#django.db.models.ManyToManyField) 所关联的类的实例。

**`action`**

一个字符串，表示对该关系执行了何种更新。它可以是下列之一：

**`"pre_add"`**

在一个或多个对象被添加到关系*之前*发送。

**`"post_add"`**

在一个或多个对象被添加到关系*之后*发送。

**`"pre_remove"`**

在一个或多个对象被从关系中移除*之前*发送。

**`"post_remove"`**

在一个或多个对象被从关系中移除*之后*发送。

**`"pre_clear"`**

在关系被清空*之前*发送。

**`"post_clear"`**

在关系被清空*之后*发送。

**`reverse`**

指明更新的是关系的哪一侧（即被修改的是正向关系还是反向关系）。

**`model`**

被添加到关系、从关系中移除或被从关系中清空的对象的类。

**`pk_set`**

对于 `pre_add` 和 `post_add` 动作，这是一个主键值集合，这些主键将被添加或已经被添加到关系中。它可能是提交添加的值的一个子集，因为插入时必须过滤已存在的值，以避免数据库 `IntegrityError`。

对于 `pre_remove` 和 `post_remove` 动作，这是一个提交要从关系中移除的主键值集合。它并不取决于这些值实际上是否会被移除或已经被移除。特别是，可能提交了不存在的值，它们会出现在 `pk_set` 中，尽管对数据库没有任何影响。

对于 `pre_clear` 和 `post_clear` 动作，这是 `None`。

**`using`**

正在使用的数据库别名。

`raw`

> Django 6.1 新增。
>
> 一个布尔值；如果模型完全按所呈现的内容保存（即在加载[夹具](../../topics/db/fixtures/index.md#fixtures-explanation)时），则为 `True`。此时不应对数据库中的其他记录进行查询/修改，因为数据库可能尚未处于一致状态。

例如，如果一个 `Pizza` 可以有多个 `Topping` 对象，建模如下：

```python
class Topping(models.Model):
    # ...
    pass

class Pizza(models.Model):
    # ...
    toppings = models.ManyToManyField(Topping)
```

如果我们这样连接了一个处理器：

```python
from django.db.models.signals import m2m_changed

def toppings_changed(sender, **kwargs):
    # Do something
    pass

m2m_changed.connect(toppings_changed, sender=Pizza.toppings.through)
```

然后做了类似这样的事情：

```pycon
>>> p = Pizza.objects.create(...)
>>> t = Topping.objects.create(...)
>>> p.toppings.add(t)
```

发送给 [`m2m_changed`](#django.db.models.signals.m2m_changed) 处理器（上例中的 `toppings_changed`）的参数将是：

| 参数 | 值 |
|---|---|
| `sender` | `Pizza.toppings.through`（中间 m2m 类） |
| `instance` | `p`（被修改的 `Pizza` 实例） |
| `action` | `"pre_add"`（随后会有一个带 `"post_add"` 的单独信号） |
| `reverse` | `False`（`Pizza` 包含 [`ManyToManyField`](../models/fields/index.md#django.db.models.ManyToManyField)，因此此次调用修改的是正向关系） |
| `model` | `Topping`（被添加到 `Pizza` 的对象的类） |
| `pk_set` | `{t.id}`（因为只有 `Topping` `t` 被添加到关系中） |
| `using` | `"default"`（因为默认路由器在此处发送写入） |
| `raw` | `False`（因为它不是从夹具加载的） |

而如果我们接着做类似这样的事情：

```pycon
>>> t.pizza_set.remove(p)
```

发送给 [`m2m_changed`](#django.db.models.signals.m2m_changed) 处理器的参数将是：

| 参数 | 值 |
|---|---|
| `sender` | `Pizza.toppings.through`（中间 m2m 类） |
| `instance` | `t`（被修改的 `Topping` 实例） |
| `action` | `"pre_remove"`（随后会有一个带 `"post_remove"` 的单独信号） |
| `reverse` | `True`（`Pizza` 包含 [`ManyToManyField`](../models/fields/index.md#django.db.models.ManyToManyField)，因此此次调用修改的是反向关系） |
| `model` | `Pizza`（被从 `Topping` 中移除的对象的类） |
| `pk_set` | `{p.id}`（因为只有 `Pizza` `p` 被从关系中移除） |
| `using` | `"default"`（因为默认路由器在此处发送写入） |
| `raw` | `False`（因为它不是从夹具加载的） |

### `class_prepared`

**django.db.models.signals.class_prepared**

每当模型类被“准备”好时发送——也就是说，一旦某个模型已定义并注册到 Django 的模型系统中就会发送。Django 内部使用此信号；第三方应用一般不会用到它。

由于此信号是在应用注册表填充过程中发送的，而 [`AppConfig.ready()`](../applications/index.md#django.apps.AppConfig.ready) 在应用注册表完全填充之后才运行，因此无法在该方法中连接接收器。一种可能是在 `AppConfig.__init__()` 中连接它们，同时注意不要导入模型或触发对应用注册表的调用。

随此信号发送的参数：

**`sender`**

刚刚准备好的模型类。

## 管理命令信号

由 [django-admin](../django-admin/index.md) 发送的信号。

### `pre_migrate`

**django.db.models.signals.pre_migrate**

由 [`migrate`](../django-admin/index.md#django-admin-migrate) 命令在开始安装应用之前发送。对于缺少 `models` 模块的应用不会发出该信号。

随此信号发送的参数：

**`sender`**

即将被迁移/同步的应用的 [`AppConfig`](../applications/index.md#django.apps.AppConfig) 实例。

**`app_config`**

与 `sender` 相同。

**`verbosity`**

表示 `manage.py` 在屏幕上打印多少信息。细节请参阅 [`--verbosity`](../django-admin/index.md#cmdoption-verbosity) 标志。

监听 [`pre_migrate`](#django.db.models.signals.pre_migrate) 的函数应根据此参数的值调整其输出到屏幕的内容。

**`interactive`**

如果 `interactive` 为 `True`，提示用户在命令行输入内容是安全的。如果 `interactive` 为 `False`，监听此信号的函数不应尝试提示任何内容。

例如，[`django.contrib.auth`](../../topics/auth/index.md#module-django.contrib.auth) 应用仅在 `interactive` 为 `True` 时才提示创建超级用户。

**`stdout`**

一个类流对象，详细输出应重定向到其中。

**`using`**

命令将操作的数据库别名。

**`plan`**

将要用于迁移运行的迁移计划。虽然计划不是公开 API，但这为少数需要了解计划的情况提供了可能。计划是一个由 2 元组组成的列表，第一项是迁移类的实例，第二项表示该迁移是被回滚（`True`）还是被应用（`False`）。

**`apps`**

一个 [`Apps`](../applications/index.md#module-django.apps) 实例，包含迁移运行之前的项目状态。应使用它而不是全局的 [`apps`](../applications/index.md#django.apps.apps) 注册表来获取你要对其执行操作的模型。

### `post_migrate`

**django.db.models.signals.post_migrate**

在 [`migrate`](../django-admin/index.md#django-admin-migrate)（即使没有运行任何迁移）和 [`flush`](../django-admin/index.md#django-admin-flush) 命令结束时发送。对于缺少 `models` 模块的应用不会发出该信号。

此信号的处理器不得执行数据库架构的更改，因为如果 [`flush`](../django-admin/index.md#django-admin-flush) 命令在 [`migrate`](../django-admin/index.md#django-admin-migrate) 命令期间运行，这样做可能导致它失败。

随此信号发送的参数：

**`sender`**

刚刚安装的应用的 [`AppConfig`](../applications/index.md#django.apps.AppConfig) 实例。

**`app_config`**

与 `sender` 相同。

**`verbosity`**

表示 `manage.py` 在屏幕上打印多少信息。细节请参阅 [`--verbosity`](../django-admin/index.md#cmdoption-verbosity) 标志。

监听 [`post_migrate`](#django.db.models.signals.post_migrate) 的函数应根据此参数的值调整其输出到屏幕的内容。

**`interactive`**

如果 `interactive` 为 `True`，提示用户在命令行输入内容是安全的。如果 `interactive` 为 `False`，监听此信号的函数不应尝试提示任何内容。

例如，[`django.contrib.auth`](../../topics/auth/index.md#module-django.contrib.auth) 应用仅在 `interactive` 为 `True` 时才提示创建超级用户。

**`stdout`**

一个类流对象，详细输出应重定向到其中。

**`using`**

用于同步的数据库别名。默认为 `default` 数据库。

**`plan`**

用于迁移运行的迁移计划。虽然计划不是公开 API，但这为少数需要了解计划的情况提供了可能。计划是一个由 2 元组组成的列表，第一项是迁移类的实例，第二项表示该迁移是被回滚（`True`）还是被应用（`False`）。

**`apps`**

一个 [`Apps`](../applications/index.md#django.apps.apps) 实例，包含迁移运行之后的项目状态。应使用它而不是全局的 [`apps`](../applications/index.md#django.apps.apps) 注册表来获取你要对其执行操作的模型。

例如，你可以像这样在 [`AppConfig`](../applications/index.md#django.apps.AppConfig) 中注册一个回调：

```python
from django.apps import AppConfig
from django.db.models.signals import post_migrate

def my_callback(sender, **kwargs):
    # Your specific logic here
    pass

class MyAppConfig(AppConfig):
    ...

    def ready(self):
        post_migrate.connect(my_callback, sender=self)
```

> **注意**
>
> 如果你提供 [`AppConfig`](../applications/index.md#django.apps.AppConfig) 实例作为 sender 参数，请确保该信号是在 [`ready()`](../applications/index.md#django.apps.AppConfig.ready) 中注册的。对于以修改过的 [`INSTALLED_APPS`](../settings/index.md#std-setting-INSTALLED_APPS) 集合运行测试时（例如覆盖配置时），`AppConfig` 会被重新创建，而这类信号应为每个新的 `AppConfig` 实例连接。

## 请求/响应信号

核心框架在处理请求时发送的信号。

> **警告**
>
> 信号可能会让你的代码更难维护。在考虑使用请求/响应信号之前，请先考虑[使用中间件](../../topics/http/middleware/index.md)。

### `request_started`

**django.core.signals.request_started**

当 Django 开始处理一个 HTTP 请求时发送。

随此信号发送的参数：

**`sender`**

处理该请求的处理器类——例如 `django.core.handlers.wsgi.WsgiHandler`。

**`environ`**

提供给该请求的 `environ` 字典。

### `request_finished`

**django.core.signals.request_finished**

当 Django 完成向客户端交付一个 HTTP 响应时发送。

随此信号发送的参数：

**`sender`**

处理器类，同上。

### `got_request_exception`

**django.core.signals.got_request_exception**

每当 Django 在处理传入的 HTTP 请求时遇到异常，就会发送此信号。

随此信号发送的参数：

**`sender`**

未使用（总是 `None`）。

**`request`**

[`HttpRequest`](../request-response/index.md#django.http.HttpRequest) 对象。

## 测试信号

仅在[运行测试](../../topics/testing/overview/index.md#running-tests)时发送的信号。

### `setting_changed`

**django.test.signals.setting_changed**

当通过 `django.test.TestCase.settings()` 上下文管理器或 [`django.test.override_settings()`](../../topics/testing/tools/index.md#django.test.override_settings) 装饰器/上下文管理器更改某个配置的值时，会发送此信号。

它实际上会发送两次：应用新值时（“setup”）和恢复原始值时（“teardown”）。使用 `enter` 参数来区分这两种情况。

你也可以从 `django.core.signals` 导入此信号，以避免在非测试场景中从 `django.test` 导入。

随此信号发送的参数：

**`sender`**

配置处理器。

**`setting`**

配置的名称。

**`value`**

更改之后该配置的值。对于最初不存在的配置，在“teardown”阶段 `value` 为 `None`。

**`enter`**

一个布尔值；如果配置被应用则为 `True`，如果被恢复则为 `False`。

### `template_rendered`

**django.test.signals.template_rendered**

当测试系统渲染模板时发送。此信号在 Django 服务器的正常运行期间不会发出——它只在测试期间可用。

随此信号发送的参数：

**`sender`**

被渲染的 [`Template`](../templates/api/index.md#django.template.Template) 对象。

**`template`**

与 sender 相同

**`context`**

渲染模板所用的 [`Context`](../templates/api/index.md#django.template.Context)。

## 数据库包装器

当发起数据库连接时由数据库包装器发送的信号。

### `connection_created`

**django.db.backends.signals.connection_created**

当数据库包装器与数据库建立初始连接时发送。如果你想向 SQL 后端发送任何连接后的命令，这会特别有用。

随此信号发送的参数：

**`sender`**

数据库包装器类——即 `django.db.backends.postgresql.DatabaseWrapper` 或 `django.db.backends.mysql.DatabaseWrapper` 等。

**`connection`**

已打开的数据库连接。在多数据库配置中，可用于区分来自不同数据库的连接信号。

## 任务信号

Django 6.0 新增。

由[任务](../tasks/index.md)框架发送的信号。

### `task_enqueued`

**django.tasks.signals.task_enqueued**

在任务被加入队列后发送一次。

随此信号发送的参数：

**`sender`**

任务被加入其队列的后端类。

**`task_result`**

被加入队列的 [`TaskResult`](../tasks/index.md#django.tasks.TaskResult)。

### `task_started`

**django.tasks.signals.task_started**

当任务开始执行时发送。

随此信号发送的参数：

**`sender`**

任务被加入其队列的后端类。

**`task_result`**

已开始的 [`TaskResult`](../tasks/index.md#django.tasks.TaskResult)。

### `task_finished`

**django.tasks.signals.task_finished**

在任务执行结束后（无论成功与否）发送一次。

随此信号发送的参数：

**`sender`**

任务被加入其队列的后端类。

**`task_result`**

已完成的 [`TaskResult`](../tasks/index.md#django.tasks.TaskResult)。
