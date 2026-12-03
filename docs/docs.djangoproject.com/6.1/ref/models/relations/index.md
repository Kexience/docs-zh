---
source_url: https://docs.djangoproject.com/en/6.1/ref/models/relations/
source_hash: sha256:eba47e3de38b743726f3211555c700340e74dd81dea0d06f418042b16e39f622
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 关联对象参考

**class RelatedManager**

“关联管理器”（related manager）是在一对多或多对多关联上下文中使用的管理器。它会在两种情况下出现：

- [`ForeignKey`](../fields/index.md#django.db.models.ForeignKey) 关系的“另一侧”。也就是说：

  ```python
  from django.db import models

  class Blog(models.Model):
      # ...
      pass

  class Entry(models.Model):
      blog = models.ForeignKey(Blog, on_delete=models.CASCADE, null=True)
  ```

  在上面的例子中，下面的方法可以在管理器 `blog.entry_set` 上使用。
- [`ManyToManyField`](../fields/index.md#django.db.models.ManyToManyField) 关系的两侧

  ```python
  class Topping(models.Model):
      # ...
      pass

  class Pizza(models.Model):
      toppings = models.ManyToManyField(Topping)
  ```

  在这个例子中，下面的方法既可以在 `topping.pizza_set` 上使用，也可以在 `pizza.toppings` 上使用。

**add(**objs*, *bulk=True*, *through_defaults=None*)**

**aadd(**objs*, *bulk=True*, *through_defaults=None*)**

*异步版本*：`aadd`

把指定的模型对象添加到关联对象集中。

示例：

```pycon
>>> b = Blog.objects.get(id=1)
>>> e = Entry.objects.get(id=234)
>>> b.entry_set.add(e)  # Associates Entry e with Blog b.
```

在上面的例子中，对于 [`ForeignKey`](../fields/index.md#django.db.models.ForeignKey) 关系，会使用 [`QuerySet.update()`](../querysets/index.md#django.db.models.query.QuerySet.update) 来执行更新。这要求这些对象已经被保存。

你可以使用 `bulk=False` 参数，让关联管理器改为调用 `e.save()` 来执行更新。

然而，在多对多关系上使用 `add()` 不会调用任何 `save()` 方法（`bulk` 参数并不存在），而是使用 [`QuerySet.bulk_create()`](../querysets/index.md#django.db.models.query.QuerySet.bulk_create) 来创建关系。如果你需要在创建关系时执行一些自定义逻辑，请监听 [`m2m_changed`](../../signals/index.md#django.db.models.signals.m2m_changed) 信号，它会触发 `pre_add` 和 `post_add` 动作。

在已经存在的关系上使用 `add()` 不会重复创建该关系，但仍然会触发信号。

对于多对多关系，`add()` 的 `*objs` 参数既接受模型实例，也接受字段值（通常是主键）。

如果需要，可以使用 `through_defaults` 参数为新创建的[中间模型](../../../topics/db/models/index.md#intermediary-manytomany)实例指定值。你可以把可调用对象作为 `through_defaults` 字典中的值，它们会在创建任何中间模型实例之前被求值一次。

**create(*through_defaults=None*, ***kwargs*)**

**acreate(*through_defaults=None*, ***kwargs*)**

*异步版本*：`acreate`

创建一个新对象，保存它，并把它放入关联对象集中。返回新创建的对象：

```pycon
>>> b = Blog.objects.get(id=1)
>>> e = b.entry_set.create(
...     headline="Hello", body_text="Hi", pub_date=datetime.date(2005, 1, 1)
... )

# No need to call e.save() at this point -- it's already been saved.
```

这等价于（但比它更简单）：

```pycon
>>> b = Blog.objects.get(id=1)
>>> e = Entry(blog=b, headline="Hello", body_text="Hi", pub_date=datetime.date(2005, 1, 1))
>>> e.save(force_insert=True)
```

注意，不需要指定定义该关系的模型的关​​键字参数。在上面的例子中，我们没有把参数 `blog` 传给 `create()`。Django 会判断出新 `Entry` 对象的 `blog` 字段应当被设置为 `b`。

如果需要，可以使用 `through_defaults` 参数为新创建的[中间模型](../../../topics/db/models/index.md#intermediary-manytomany)实例指定值。你可以把可调用对象作为 `through_defaults` 字典中的值。

**remove(**objs*, *bulk=True*)**

**aremove(**objs*, *bulk=True*)**

*异步版本*：`aremove`

从关联对象集中移除指定的模型对象：

```pycon
>>> b = Blog.objects.get(id=1)
>>> e = Entry.objects.get(id=234)
>>> b.entry_set.remove(e)  # Disassociates Entry e from Blog b.
```

与 [`add()`](#django.db.models.fields.related.RelatedManager.add) 类似，在上面的例子中会调用 `e.save()` 来执行更新。然而，在多对多关系上使用 `remove()` 会通过 [`QuerySet.delete()`](../querysets/index.md#django.db.models.query.QuerySet.delete) 删除关系，这意味着不会调用任何模型的 `save()` 方法；如果你希望在删除关系时执行自定义代码，请监听 [`m2m_changed`](../../signals/index.md#django.db.models.signals.m2m_changed) 信号。

对于多对多关系，`remove()` 的 `*objs` 参数既接受模型实例，也接受字段值（通常是主键）。

对于 [`ForeignKey`](../fields/index.md#django.db.models.ForeignKey) 对象，只有当 `null=True` 时该方法才存在。如果关联字段不能被设为 `None`（`NULL`），那么在不把对象添加到另一个关系的前提下，就无法把它从关系中移除。在上面的例子中，把 `e` 从 `b.entry_set()` 中移除等价于执行 `e.blog = None`，而由于 `blog` 这个 [`ForeignKey`](../fields/index.md#django.db.models.ForeignKey) 没有 `null=True`，所以这样做是无效的。

对于 [`ForeignKey`](../fields/index.md#django.db.models.ForeignKey) 对象，该方法接受一个 `bulk` 参数来控制如何执行操作。如果为 `True`（默认值），则使用 `QuerySet.update()`。如果 `bulk=False`，则改为调用每个模型实例各自的 `save()` 方法。这会触发 [`pre_save`](../../signals/index.md#django.db.models.signals.pre_save) 和 [`post_save`](../../signals/index.md#django.db.models.signals.post_save) 信号，并会带来性能上的开销。

对于多对多关系，`bulk` 关键字参数并不存在。

**clear(*bulk=True*)**

**aclear(*bulk=True*)**

*异步版本*：`aclear`

从关联对象集中移除所有对象：

```pycon
>>> b = Blog.objects.get(id=1)
>>> b.entry_set.clear()
```

注意，这不会删除关联的对象——它只是解除它们之间的关联。

和 `remove()` 一样，`clear()` 只在 `null=True` 的 [`ForeignKey`](../fields/index.md#django.db.models.ForeignKey) 上可用，并且它也接受 `bulk` 关键字参数。

对于多对多关系，`bulk` 关键字参数并不存在。

**set(**objs*, *bulk=True*, *clear=False*, *through_defaults=None*)**

**aset(**objs*, *bulk=True*, *clear=False*, *through_defaults=None*)**

*异步版本*：`aset`

替换关联对象集合：

```pycon
>>> new_list = [obj1, obj2, obj3]
>>> e.related_set.set(new_list)
```

该方法接受一个 `clear` 参数来控制如何执行操作。如果为 `False`（默认值），则使用 `remove()` 移除新集合中缺少的元素，只添加新的元素。如果 `clear=True`，则改为调用 `clear()` 方法，并一次性添加整个集合。

对于 [`ForeignKey`](../fields/index.md#django.db.models.ForeignKey) 对象，`bulk` 参数会传给 [`add()`](#django.db.models.fields.related.RelatedManager.add) 和 [`remove()`](#django.db.models.fields.related.RelatedManager.remove)。

对于多对多关系，`bulk` 关键字参数并不存在。

注意，由于 `set()` 是复合操作，它会受到竞态条件的影响。例如，在调用 `clear()` 和调用 `add()` 之间，可能有新对象被添加到数据库中。

对于多对多关系，`set()` 的 `objs` 参数接受一个列表，其中的元素既可以是模型实例，也可以是字段值（通常是主键）。

如果需要，可以使用 `through_defaults` 参数为新创建的[中间模型](../../../topics/db/models/index.md#intermediary-manytomany)实例指定值。你可以把可调用对象作为 `through_defaults` 字典中的值，它们会在创建任何中间模型实例之前被求值一次。

> **备注**
>
> 注意，对于所有类型的关联字段，`add()`、`aadd()`、`create()`、`acreate()`、`remove()`、`aremove()`、`clear()`、`aclear()`、`set()` 和 `aset()` 都会立即应用数据库更改。换言之，不需要在关系的任何一端调用 `save()`/`asave()`。
>
> 如果你使用了 [`prefetch_related()`](../querysets/index.md#django.db.models.query.QuerySet.prefetch_related)，那么 `add()`、`aadd()`、`remove()`、`aremove()`、`clear()`、`aclear()`、`set()` 和 `aset()` 方法会清除预取的缓存。
