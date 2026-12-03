---
source_url: https://docs.djangoproject.com/en/6.1/topics/composite-primary-key/
source_hash: sha256:23c31466ec265e979446d90089b99c34a3cf3387c4512dbd47f1c61d0785e148
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 复合主键

在 Django 中，每个模型都有一个主键。默认情况下，这个主键由单个字段构成。

大多数情况下，单个主键就足够了。但在数据库设计中，有时需要定义一个由多个字段组成的主键。

要使用复合主键，在定义模型时将 `pk` 属性设置为 [`CompositePrimaryKey`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.CompositePrimaryKey)：

```python
class Product(models.Model):
    name = models.CharField(max_length=100)

class Order(models.Model):
    reference = models.CharField(max_length=20, primary_key=True)

class OrderLineItem(models.Model):
    pk = models.CompositePrimaryKey("product_id", "order_id")
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    quantity = models.IntegerField()
```

这会指示 Django 在创建表时创建复合主键（`PRIMARY KEY (product_id, order_id)`）。

复合主键由 `tuple` 表示：

```pycon
>>> product = Product.objects.create(name="apple")
>>> order = Order.objects.create(reference="A755H")
>>> item = OrderLineItem.objects.create(product=product, order=order, quantity=1)
>>> item.pk
(1, "A755H")
```

你可以将 `tuple` 赋值给 [`pk`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model.pk) 属性。这样会设置相关联的字段值：

```pycon
>>> item = OrderLineItem(pk=(2, "B142C"))
>>> item.pk
(2, "B142C")
>>> item.product_id
2
>>> item.order_id
"B142C"
```

也可以用 `tuple` 过滤复合主键：

```pycon
>>> OrderLineItem.objects.filter(pk=(1, "A755H")).count()
1
```

我们仍在为[关系字段](#cpk-and-relations)开发复合主键支持，包括 [`GenericForeignKey`](https://docs.djangoproject.com/en/6.1/ref/contrib/contenttypes/#django.contrib.contenttypes.fields.GenericForeignKey) 字段，以及 Django 管理后台。目前具有复合主键的模型无法在 Django 管理后台中注册。你可以期待在未来的版本中看到这一功能。

## 迁移到复合主键

Django 不支持在表创建之后迁移到复合主键，也不支持从复合主键迁移出去。它同样不支持在复合主键中添加或删除字段。

如果你想将已有表从单主键迁移为复合主键，请按照你所使用数据库后端的说明操作。

复合主键就位之后，将 `CompositePrimaryKey` 字段添加到你的模型中。这样 Django 就能识别并恰当地处理该复合主键。

虽然不支持对主键字段执行迁移操作（例如 `AddField`、`AlterField`），但 `makemigrations` 仍会检测到变化。

为避免出错，建议使用 `--fake` 应用此类迁移。

另一种方式是使用 [`SeparateDatabaseAndState`](https://docs.djangoproject.com/en/6.1/ref/migration-operations/#django.db.migrations.operations.SeparateDatabaseAndState)，在单个操作中同时执行后端专属迁移和 Django 生成的迁移。

## 复合主键与关系

[关系字段](https://docs.djangoproject.com/en/6.1/ref/models/fields/#relationship-fields)，包括[通用关系](https://docs.djangoproject.com/en/6.1/ref/contrib/contenttypes/#generic-relations)，都不支持复合主键。

例如，给定 `OrderLineItem` 模型，以下写法不受支持：

```python
class Foo(models.Model):
    item = models.ForeignKey(OrderLineItem, on_delete=models.CASCADE)
```

因为 `ForeignKey` 目前无法引用具有复合主键的模型。

要绕过这一限制，可以改用 `ForeignObject` 作为替代方案：

```python
class Foo(models.Model):
    item_order_id = models.CharField(max_length=20)
    item_product_id = models.IntegerField()
    item = models.ForeignObject(
        OrderLineItem,
        on_delete=models.CASCADE,
        from_fields=("item_order_id", "item_product_id"),
        to_fields=("order_id", "product_id"),
    )
```

`ForeignObject` 与 `ForeignKey` 非常相似，区别在于它不会在数据库中创建任何列（例如 `item_id`）、外键约束或索引，而且 `on_delete` 参数会被忽略。

## 复合主键与数据库函数

许多数据库函数只接受单个表达式。

```sql
MAX("order_id")  -- OK
MAX("product_id", "order_id")  -- ERROR
```

在这些情况下，传入复合主键引用会引发 `ValueError`，因为它由多个列表达式组成。`Count` 是例外。

```python
Max("order_id")  # OK
Max("pk")  # ValueError
Count("pk")  # OK
```

## 表单中的复合主键

由于复合主键是一个虚拟字段——即不表示单个数据库列的字段——因此该字段会从 ModelForm 中排除。

例如，看下面这个表单：

```python
class OrderLineItemForm(forms.ModelForm):
    class Meta:
        model = OrderLineItem
        fields = "__all__"
```

这个表单没有针对复合主键的表单字段 `pk`：

```pycon
>>> OrderLineItemForm()
<OrderLineItemForm bound=False, valid=Unknown, fields=(product;order;quantity)>
```

将复合主键字段 `pk` 设为表单字段会引发未知字段 [`FieldError`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.core.exceptions.FieldError)。

> **主键字段是只读的**
>
> 如果你更改已有对象上主键的值然后再保存，除了旧对象之外还会创建一个新对象（参见 [`Field.primary_key`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.primary_key)）。
>
> 复合主键同样如此。因此，你可能希望把所有主键字段的 [`Field.editable`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.editable) 设为 `False`，以便将它们从 ModelForm 中排除。

## 模型校验中的复合主键

由于 `pk` 只是一个虚拟字段，在 [`Model.clean_fields()`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model.clean_fields) 的 `exclude` 参数中包含 `pk` 字段名没有任何效果。要将复合主键字段从[模型校验](https://docs.djangoproject.com/en/6.1/ref/models/instances/#validating-objects)中排除，需要逐个指定每个字段。[`Model.validate_unique()`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model.validate_unique) 仍然可以用 `exclude={"pk"}` 调用，以跳过唯一性检查。

## 构建支持复合主键的应用

在引入复合主键之前，可以通过内省模型各字段的 [`primary_key`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.primary_key) 属性，取得构成模型主键的那个字段：

```pycon
>>> pk_field = None
>>> for field in Product._meta.get_fields():
...     if field.primary_key:
...         pk_field = field
...         break
...
>>> pk_field
<django.db.models.fields.AutoField: id>
```

既然主键可以由多个字段组成，[`primary_key`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.primary_key) 属性就不再能用来标识主键成员了，因为为了维持"每个模型至多有一个字段将该属性设为 `True`"这一不变式，它会被设置为 `False`：

```pycon
>>> pk_fields = []
>>> for field in OrderLineItem._meta.get_fields():
...     if field.primary_key:
...         pk_fields.append(field)
...
>>> pk_fields
[]
```

为了编写能正确处理复合主键的应用代码，应改用 [`_meta.pk_fields`](https://docs.djangoproject.com/en/6.1/ref/models/meta/#django.db.models.options.Options.pk_fields) 属性：

```pycon
>>> Product._meta.pk_fields
[<django.db.models.fields.AutoField: id>]
>>> OrderLineItem._meta.pk_fields
[
    <django.db.models.fields.ForeignKey: product>,
    <django.db.models.fields.ForeignKey: order>
]
```
