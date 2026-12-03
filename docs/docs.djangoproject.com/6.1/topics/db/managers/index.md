---
source_url: https://docs.djangoproject.com/en/6.1/topics/db/managers/
source_hash: sha256:a4fe50fbc5be2f6957a0be3fffa8cda081c215521e2499cfe0160395e5237281
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 管理器

**class Manager[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/manager.py#L176)**

`Manager` 是向 Django 模型提供数据库查询操作的接口。Django 应用中的每个模型都至少存在一个 `Manager`。

`Manager` 类的工作方式在[执行查询](../queries/index.md)中已有说明；本文专门讨论用于自定义 `Manager` 行为的模型选项。

## 管理器名称

默认情况下，Django 会为每个 Django 模型类添加一个名为 `objects` 的 `Manager`。然而，如果你想用 `objects` 作为字段名，或者想为 `Manager` 使用 `objects` 之外的名字，可以按模型逐一重命名。要为某个类重命名 `Manager`，就在该模型上定义一个 `models.Manager()` 类型的类属性。例如：

```python
from django.db import models

class Person(models.Model):
    # ...
    people = models.Manager()
```

使用这个示例模型，`Person.objects` 会引发 `AttributeError` 异常，而 `Person.people.all()` 会提供所有 `Person` 对象的列表。

## 自定义管理器

你可以在某个特定模型中使用自定义 `Manager`：继承基类 `Manager` 并在模型中实例化你的自定义 `Manager`。

你可能想自定义 `Manager` 的原因有两个：添加额外的 `Manager` 方法，和/或修改 `Manager` 返回的初始 `QuerySet`。

### 添加额外管理器方法

添加额外的 `Manager` 方法是向模型添加"表级"功能的首选方式。（对于"行级"功能——即作用于模型对象的单个实例的函数——请使用[模型方法](../models/index.md#model-methods)，而不是自定义 `Manager` 方法。）

例如，这个自定义 `Manager` 添加了一个方法 `with_counts()`：

```python
from django.db import models
from django.db.models.functions import Coalesce

class PollManager(models.Manager):
    def with_counts(self):
        return self.annotate(num_responses=Coalesce(models.Count("response"), 0))

class OpinionPoll(models.Model):
    question = models.CharField(max_length=200)
    objects = PollManager()

class Response(models.Model):
    poll = models.ForeignKey(OpinionPoll, on_delete=models.CASCADE)
    # ...
```

使用这个例子，你会用 `OpinionPoll.objects.with_counts()` 得到一个 `OpinionPoll` 对象的 `QuerySet`，其中附带了额外的 `num_responses` 属性。

自定义 `Manager` 方法可以返回任何你想要的东西，不必返回 `QuerySet`。

另一点需要注意的是，`Manager` 方法可以访问 `self.model`，以获取它们所依附的模型类。

### 修改管理器的初始 `QuerySet`

`Manager` 的基础 `QuerySet` 返回系统中的所有对象。例如，使用这个模型：

```python
from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=50)
```

……语句 `Book.objects.all()` 将返回数据库中的所有图书。

你可以通过重写 `Manager.get_queryset()` 方法来覆盖 `Manager` 的基础 `QuerySet`。`get_queryset()` 应返回一个具备你所需属性的 `QuerySet`。

例如，下面的模型有*两个* `Manager`——一个返回所有对象，另一个只返回 Roald Dahl 的图书：

```python
# First, define the Manager subclass.
class DahlBookManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(author="Roald Dahl")

# Then hook it into the Book model explicitly.
class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=50)

    objects = models.Manager()  # The default manager.
    dahl_objects = DahlBookManager()  # The Dahl-specific manager.
```

使用这个示例模型，`Book.objects.all()` 会返回数据库中的所有图书，但 `Book.dahl_objects.all()` 只会返回 Roald Dahl 所写的那些。

由于 `get_queryset()` 返回的是 `QuerySet` 对象，你可以在其上使用 `filter()`、`exclude()` 以及所有其他 `QuerySet` 方法。所以下面这些语句都是合法的：

```python
Book.dahl_objects.all()
Book.dahl_objects.filter(title="Matilda")
Book.dahl_objects.count()
```

这个例子还指出了另一个有趣技巧：在同一个模型上使用多个管理器。你可以给模型附加任意多个 `Manager()` 实例。这是一种不重复地为你模型定义常用"过滤器"的方式。

例如：

```python
class AuthorManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(role="A")

class EditorManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(role="E")

class Person(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    role = models.CharField(max_length=1, choices={"A": _("Author"), "E": _("Editor")})
    people = models.Manager()
    authors = AuthorManager()
    editors = EditorManager()
```

这个例子让你可以请求 `Person.authors.all()`、`Person.editors.all()` 和 `Person.people.all()`，并得到可预测的结果。

### 默认管理器

**Model._default_manager**

如果你使用自定义 `Manager` 对象，请注意 Django 遇到的第一个 `Manager`（按它们在模型中定义的顺序）具有特殊地位。Django 把类中定义的第一个 `Manager` 解释为"默认" `Manager`，Django 的多个部分（包括 [`dumpdata`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-dumpdata)）会专门为该模型使用那个 `Manager`。因此，在选择默认管理器时最好谨慎一些，以免出现重写 `get_queryset()` 后反而无法获取你想使用的对象的情况。

你可以使用 [`Meta.default_manager_name`](https://docs.djangoproject.com/en/6.1/ref/models/options/#django.db.models.Options.default_manager_name) 指定自定义的默认管理器。

如果你在编写必须处理未知模型的代码，例如在实现通用视图的第三方应用中，请使用这个管理器（或 [`_base_manager`](#django.db.models.Model._base_manager)），而不要假定模型有一个 `objects` 管理器。

### 基础管理器

**Model._base_manager**

#### 使用管理器访问关联对象

默认情况下，Django 在访问关联对象（例如 `choice.question`）时使用的是 `Model._base_manager` 管理器类的实例，而不是关联对象上的 `_default_manager`。这是因为 Django 需要能够获取该关联对象，即使它原本会被默认管理器过滤掉（从而无法访问）。

如果常规的基础管理器类（[`django.db.models.Manager`](#django.db.models.Manager)）不适合你的情况，你可以通过设置 [`Meta.base_manager_name`](https://docs.djangoproject.com/en/6.1/ref/models/options/#django.db.models.Options.base_manager_name) 告诉 Django 使用哪个类。

在查询关联模型时，或在[访问一对多或多对多关系](../queries/index.md#backwards-related-objects)时，不会使用基础管理器。例如，如果[教程中的](../../../intro/tutorial02/index.md#creating-models) `Question` 模型有一个 `deleted` 字段以及一个过滤掉 `deleted=True` 实例的基础管理器，那么像 `Choice.objects.filter(question__name__startswith='What')` 这样的查询集仍会包含与已删除问题关联的选项。

#### 不要在这类管理器子类中过滤掉任何结果

这个管理器用于访问从其他模型关联过来的对象。在这些情况下，Django 必须能够看到它正在获取的模型的所有对象，以便凡是*被引用到的*任何东西都能被取回。

因此，你不应该重写 `get_queryset()` 来过滤掉任何行。如果这样做，Django 将返回不完整的结果。

### 从管理器调用自定义 `QuerySet` 方法

虽然标准 `QuerySet` 的大多数方法可以直接从 `Manager` 访问，但自定义 `QuerySet` 上定义的额外方法只有在你也于 `Manager` 上实现它们时才能直接访问：

```python
class PersonQuerySet(models.QuerySet):
    def authors(self):
        return self.filter(role="A")

    def editors(self):
        return self.filter(role="E")

class PersonManager(models.Manager):
    def get_queryset(self):
        return PersonQuerySet(self.model, using=self._db)

    def authors(self):
        return self.get_queryset().authors()

    def editors(self):
        return self.get_queryset().editors()

class Person(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    role = models.CharField(max_length=1, choices={"A": _("Author"), "E": _("Editor")})
    people = PersonManager()
```

这个例子让你可以直接从管理器 `Person.people` 调用 `authors()` 和 `editors()`。

### 用 `QuerySet` 方法创建管理器

上述做法需要在 `QuerySet` 和 `Manager` 上重复定义方法，作为替代，可以用 [`QuerySet.as_manager()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.as_manager) 创建一个携带自定义 `QuerySet` 方法副本的 `Manager` 实例：

```python
class Person(models.Model):
    ...
    people = PersonQuerySet.as_manager()
```

由 [`QuerySet.as_manager()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.as_manager) 创建的 `Manager` 实例与上一个例子中的 `PersonManager` 几乎完全相同。

并非每个 `QuerySet` 方法在 `Manager` 层面都有意义；例如，我们有意识地阻止 [`QuerySet.delete()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.delete) 方法被复制到 `Manager` 类上。

方法的复制遵循以下规则：

- 公共方法默认会被复制。
- 私有方法（以下划线开头）默认不会被复制。
- `queryset_only` 属性设为 `False` 的方法总是会被复制。
- `queryset_only` 属性设为 `True` 的方法永远不会被复制。

例如：

```python
class CustomQuerySet(models.QuerySet):
    # Available on both Manager and QuerySet.
    def public_method(self):
        return

    # Available only on QuerySet.
    def _private_method(self):
        return

    # Available only on QuerySet.
    def opted_out_public_method(self):
        return

    opted_out_public_method.queryset_only = True

    # Available on both Manager and QuerySet.
    def _opted_in_private_method(self):
        return

    _opted_in_private_method.queryset_only = False
```

#### `from_queryset()`

**classmethod from_queryset(*queryset_class*)**

对于高级用法，你可能同时需要自定义 `Manager` 和自定义 `QuerySet`。你可以调用 `Manager.from_queryset()`，它会返回一个基础 `Manager` 的*子类*，其中带有一份自定义 `QuerySet` 方法的副本：

```python
class CustomManager(models.Manager):
    def manager_only_method(self):
        return

class CustomQuerySet(models.QuerySet):
    def manager_and_queryset_method(self):
        return

class MyModel(models.Model):
    objects = CustomManager.from_queryset(CustomQuerySet)()
```

你也可以把生成的类保存到变量中：

```python
MyManager = CustomManager.from_queryset(CustomQuerySet)

class MyModel(models.Model):
    objects = MyManager()
```

### 自定义管理器与模型继承

Django 处理自定义管理器和[模型继承](../models/index.md#model-inheritance)的方式如下：

1. 基类中的管理器总是被子类继承，遵循 Python 正常的名称解析顺序（子类上的名称覆盖其他所有名称；然后是第一个父类上的名称，依此类推）。
2. 如果模型和/或其父类没有声明任何管理器，Django 会自动创建 `objects` 管理器。
3. 类上的默认管理器要么是用 [`Meta.default_manager_name`](https://docs.djangoproject.com/en/6.1/ref/models/options/#django.db.models.Options.default_manager_name) 选定的那个，要么是模型上声明的第一个管理器，要么是第一个父模型的默认管理器。

如果你想通过抽象基类为一组模型安装一批自定义管理器，同时又能自定义默认管理器，这些规则提供了必要的灵活性。例如，假设你有这个基类：

```python
class AbstractBase(models.Model):
    # ...
    objects = CustomManager()

    class Meta:
        abstract = True
```

如果你在子类中直接使用它，并且在子类中不声明任何管理器，那么 `objects` 将是默认管理器：

```python
class ChildA(AbstractBase):
    # ...
    # This class has CustomManager as the default manager.
    pass
```

如果你想继承 `AbstractBase`，但提供不同的默认管理器，可以在子类上提供默认管理器：

```python
class ChildB(AbstractBase):
    # ...
    # An explicit default manager.
    default_manager = OtherManager()
```

这里 `default_manager` 是默认的。`objects` 管理器仍然可用，因为它被继承了，但不再用作默认。

最后，对这个例子，假设你想给子类添加额外的管理器，但仍使用 `AbstractBase` 中的默认管理器。你不能直接在子类中添加新管理器，因为那样会覆盖默认管理器，而且你还必须显式包含抽象基类中的所有管理器。解决方案是把额外管理器放到另一个基类中，并在默认项*之后*把它引入继承层次：

```python
class ExtraManager(models.Model):
    extra_manager = OtherManager()

    class Meta:
        abstract = True

class ChildC(AbstractBase, ExtraManager):
    # ...
    # Default manager is CustomManager, but OtherManager is
    # also available via the "extra_manager" attribute.
    pass
```

请注意，虽然你可以在抽象模型上*定义*自定义管理器，但你无法通过抽象模型*调用*任何方法。也就是说：

```python
ClassA.objects.do_something()
```

是合法的，但：

```python
AbstractBase.objects.do_something()
```

会引发异常。这是因为管理器的意图是封装管理对象集合的逻辑。既然你不可能拥有抽象对象的集合，管理它们就没有意义。如果你有适用于抽象模型的功能，应把该功能放在抽象模型的 `staticmethod` 或 `classmethod` 中。

### 实现方面的注意事项

无论你给自定义 `Manager` 添加什么特性，都必须能够对 `Manager` 实例进行浅拷贝；也就是说，下面的代码必须能工作：

```pycon
>>> import copy
>>> manager = MyManager()
>>> my_copy = copy.copy(manager)
```

Django 在某些查询期间会浅拷贝管理器对象；如果你的 Manager 无法被拷贝，那些查询就会失败。

对大多数自定义管理器来说这不成问题。如果你只是给 `Manager` 添加简单方法，不太可能无意中让 `Manager` 实例变得不可拷贝。然而，如果你重写了 `__getattr__` 或 `Manager` 对象上其他控制对象状态的私有方法，就应确保不会影响 `Manager` 被拷贝的能力。
