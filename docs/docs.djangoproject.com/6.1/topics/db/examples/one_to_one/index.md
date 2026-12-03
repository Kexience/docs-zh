---
source_url: https://docs.djangoproject.com/en/6.1/topics/db/examples/one_to_one/
source_hash: sha256:cc9f8d08c1fe324c4be05f517e9801aed7c68a9b11614d787a1fc40c40798882
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 一对一关系

要定义一对一关系，使用 [`OneToOneField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.OneToOneField)。

在这个例子中，一个 `Place` 可以选择性地是一个 `Restaurant`：

```python
from django.db import models

class Place(models.Model):
    name = models.CharField(max_length=50)
    address = models.CharField(max_length=80)

    def __str__(self):
        return f"{self.name} the place"

class Restaurant(models.Model):
    place = models.OneToOneField(
        Place,
        on_delete=models.CASCADE,
        primary_key=True,
    )
    serves_hot_dogs = models.BooleanField(default=False)
    serves_pizza = models.BooleanField(default=False)

    def __str__(self):
        return "%s the restaurant" % self.place.name

class Waiter(models.Model):
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE)
    name = models.CharField(max_length=50)

    def __str__(self):
        return "%s the waiter at %s" % (self.name, self.restaurant)
```

下面是可以使用 Python API 设施执行的操作示例。

创建几个 Place：

```pycon
>>> p1 = Place(name="Demon Dogs", address="944 W. Fullerton")
>>> p1.save()
>>> p2 = Place(name="Ace Hardware", address="1013 N. Ashland")
>>> p2.save()
```

创建一个 Restaurant。把“父”对象作为该对象的主键传入：

```pycon
>>> r = Restaurant(place=p1, serves_hot_dogs=True, serves_pizza=False)
>>> r.save()
```

Restaurant 可以访问其 place：

```pycon
>>> r.place
<Place: Demon Dogs the place>
```

Place 可以访问其 restaurant，如果存在的话：

```pycon
>>> p1.restaurant
<Restaurant: Demon Dogs the restaurant>
```

p2 没有关联的 restaurant：

```pycon
>>> from django.core.exceptions import ObjectDoesNotExist
>>> try:
...     p2.restaurant
... except ObjectDoesNotExist:
...     print("There is no restaurant here.")
...
There is no restaurant here.
```

你也可以使用 `hasattr` 来避免捕获异常：

```pycon
>>> hasattr(p2, "restaurant")
False
```

使用赋值记法设置 place。因为 place 是 Restaurant 上的主键，保存会创建一个新的 restaurant：

```pycon
>>> r.place = p2
>>> r.save()
>>> p2.restaurant
<Restaurant: Ace Hardware the restaurant>
>>> r.place
<Place: Ace Hardware the place>
```

再次设置回该 place，这次在反方向上使用赋值：

```pycon
>>> p1.restaurant = r
>>> p1.restaurant
<Restaurant: Demon Dogs the restaurant>
```

请注意，必须先保存对象才能把它赋给一对一关系。例如，用未保存的 `Place` 创建 `Restaurant` 会引发 `ValueError`：

```pycon
>>> p3 = Place(name="Demon Dogs", address="944 W. Fullerton")
>>> Restaurant.objects.create(place=p3, serves_hot_dogs=True, serves_pizza=False)
Traceback (most recent call last):
...
ValueError: save() prohibited to prevent data loss due to unsaved related object 'place'.
```

Restaurant.objects.all() 返回的是 Restaurant，而不是 Place。注意这里有两个 restaurant——Ace Hardware the Restaurant 是在 `r.place = p2` 调用中创建的：

```pycon
>>> Restaurant.objects.all()
<QuerySet [<Restaurant: Demon Dogs the restaurant>, <Restaurant: Ace Hardware the restaurant>]>
```

Place.objects.all() 返回所有 Place，无论它们是否有 Restaurant：

```pycon
>>> Place.objects.order_by("name")
<QuerySet [<Place: Ace Hardware the place>, <Place: Demon Dogs the place>]>
```

你可以使用[跨关系查找](../../queries/index.md#lookups-that-span-relationships)来查询这些模型：

```pycon
>>> Restaurant.objects.get(place=p1)
<Restaurant: Demon Dogs the restaurant>
>>> Restaurant.objects.get(place__pk=1)
<Restaurant: Demon Dogs the restaurant>
>>> Restaurant.objects.filter(place__name__startswith="Demon")
<QuerySet [<Restaurant: Demon Dogs the restaurant>]>
>>> Restaurant.objects.exclude(place__address__contains="Ashland")
<QuerySet [<Restaurant: Demon Dogs the restaurant>]>
```

反向同样可行：

```pycon
>>> Place.objects.get(pk=1)
<Place: Demon Dogs the place>
>>> Place.objects.get(restaurant__place=p1)
<Place: Demon Dogs the place>
>>> Place.objects.get(restaurant=r)
<Place: Demon Dogs the place>
>>> Place.objects.get(restaurant__place__name__startswith="Demon")
<Place: Demon Dogs the place>
```

如果你删除一个 place，其 restaurant 也会被删除（假定该 `OneToOneField` 定义时将 [`on_delete`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ForeignKey.on_delete) 设为 `CASCADE`，这也是默认值）：

```pycon
>>> p2.delete()
(2, {'one_to_one.Restaurant': 1, 'one_to_one.Place': 1})
>>> Restaurant.objects.all()
<QuerySet [<Restaurant: Demon Dogs the restaurant>]>
```

向 Restaurant 添加一个 Waiter：

```pycon
>>> w = r.waiter_set.create(name="Joe")
>>> w
<Waiter: Joe the waiter at Demon Dogs the restaurant>
```

查询这些 waiter：

```pycon
>>> Waiter.objects.filter(restaurant__place=p1)
<QuerySet [<Waiter: Joe the waiter at Demon Dogs the restaurant>]>
>>> Waiter.objects.filter(restaurant__place__name__startswith="Demon")
<QuerySet [<Waiter: Joe the waiter at Demon Dogs the restaurant>]>
```
