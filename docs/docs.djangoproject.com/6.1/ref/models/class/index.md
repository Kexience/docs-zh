---
source_url: https://docs.djangoproject.com/en/6.1/ref/models/class/
source_hash: sha256:ff21bbd37db5e3992e3422ce90e3b9f3f6111a294f66e342bb705999a191dc4e
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 模型类参考

本文档介绍 [`Model`](../instances/index.md#django.db.models.Model) 类的各项功能。关于模型的更多信息，参见[模型参考指南完整列表](../index.md)。

## 属性

### `DoesNotExist`

**exception Model.DoesNotExist**

当找不到预期的对象时，ORM 会抛出此异常。例如，当给定查找条件找不到任何对象时，[`QuerySet.get()`](../querysets/index.md#django.db.models.query.QuerySet.get) 会抛出它。

Django 把 `DoesNotExist` 异常作为每个模型类的一个属性提供，用以标识找不到的对象所属的类，让你可以捕获特定模型类的异常。该异常是 [`django.core.exceptions.ObjectDoesNotExist`](../../exceptions/index.md#django.core.exceptions.ObjectDoesNotExist) 的子类。

### `MultipleObjectsReturned`

**exception Model.MultipleObjectsReturned**

当给定查找条件找到多个对象时，[`QuerySet.get()`](../querysets/index.md#django.db.models.query.QuerySet.get) 会抛出此异常。

Django 把 `MultipleObjectsReturned` 异常作为每个模型类的一个属性提供，用以标识找到多个对象的那个类，让你可以捕获特定模型类的异常。该异常是 [`django.core.exceptions.MultipleObjectsReturned`](../../exceptions/index.md#django.core.exceptions.MultipleObjectsReturned) 的子类。

### `NotUpdated`

Django 6.0 中的新功能。

**exception Model.NotUpdated**

当对一个 [`Model`](../instances/index.md#django.db.models.Model) 实例的[强制更新](../instances/index.md#ref-models-force-insert)没有影响任何行时，会抛出此异常。

Django 把 `NotUpdated` 异常作为每个模型类的一个属性提供，用以标识无法更新的那个类，让你可以捕获特定模型类的异常。该异常是 [`django.core.exceptions.ObjectNotUpdated`](../../exceptions/index.md#django.core.exceptions.ObjectNotUpdated) 的子类，并出于向后兼容的原因继承自 [`django.db.DatabaseError`](../../exceptions/index.md#django.db.DatabaseError)。

### `objects`

**Model.objects**

每个非抽象的 [`Model`](../instances/index.md#django.db.models.Model) 类都必须有一个 [`Manager`](../../../topics/db/managers/index.md#django.db.models.Manager) 实例添加到它上面。Django 确保你的模型类中至少指定了一个默认的 `Manager`。如果你不添加自己的 `Manager`，Django 会添加一个包含默认 [`Manager`](../../../topics/db/managers/index.md#django.db.models.Manager) 实例的属性 `objects`。如果你添加了自己的 [`Manager`](../../../topics/db/managers/index.md#django.db.models.Manager) 实例属性，默认的那个就不会出现。看看下面的示例：

```python
from django.db import models

class Person(models.Model):
    # Add manager with another name
    people = models.Manager()
```

关于模型管理器的更多细节，参见[管理器](../../../topics/db/managers/index.md)和[获取对象](../../../topics/db/queries/index.md#retrieving-objects)。
