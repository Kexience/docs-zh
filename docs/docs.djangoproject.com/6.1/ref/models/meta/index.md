---
source_url: https://docs.djangoproject.com/en/6.1/ref/models/meta/
source_hash: sha256:c8d05bcddda8292b4b929385af4e39219fbab24abad791f5639e3f02854d4982
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 模型 `_meta` API

**class Options[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/options.py#L90)**

模型 `_meta` API 处于 Django ORM 的核心位置。它使系统中的其他部分（例如查找、查询、表单和管理后台）能够了解每个模型的能力。该 API 可通过每个模型类的 `_meta` 属性访问，该属性是一个 `django.db.models.options.Options` 对象的实例。

它提供的方法和属性可用于：

- 检索一个模型的所有字段实例
- 按名称检索一个模型的单个字段实例
- 检索构成模型主键的所有字段

## 字段访问 API

### 按名称检索模型的单个字段实例

**Options.get_field(*field_name*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/options.py#L670)**

给定一个字段的名称，返回对应的字段实例。

`field_name` 可以是模型上的字段名、抽象模型或继承来的模型上的字段名，也可以是定义在另一个指向该模型的模型上的字段名。在后一种情况下，`field_name` 将是（按优先级顺序）用户设置的 [`related_query_name`](../fields/index.md#django.db.models.ForeignKey.related_query_name)、用户设置的 [`related_name`](../fields/index.md#django.db.models.ForeignKey.related_name)，或者由 Django 自动生成的名称。

隐藏字段，即 [`hidden=True`](../fields/index.md#django.db.models.Field.hidden) 的字段，无法按名称检索。

如果找不到具有给定名称的字段，将引发 [`FieldDoesNotExist`](../../exceptions/index.md#django.core.exceptions.FieldDoesNotExist) 异常。

```pycon
>>> from django.contrib.auth.models import User

# A field on the model
>>> User._meta.get_field("username")
<django.db.models.fields.CharField: username>

# A field from another model that has a relation with the current model
>>> User._meta.get_field("logentry")
<ManyToOneRel: admin.logentry>

# A non existent field
>>> User._meta.get_field("does_not_exist")
Traceback (most recent call last):
    ...
FieldDoesNotExist: User has no field named 'does_not_exist'
```

### 检索模型的所有字段实例

**Options.get_fields(*include_parents=True*, *include_hidden=False*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/options.py#L865)**

返回一个与模型关联的字段元组。`get_fields()` 接受两个参数，可用于控制返回哪些字段：

**`include_parents`**

默认为 `True`。递归地包含定义在父类上的字段。如果设为 `False`，`get_fields()` 将只在当前模型上直接声明的字段中搜索。直接继承自抽象模型或代理类的模型，其字段被视为本地字段，而不在父类上。

**`include_hidden`**

默认为 `False`。如果设为 `True`，`get_fields()` 会包含 [`hidden=True`](../fields/index.md#django.db.models.Field.hidden) 的字段。

```pycon
>>> from django.contrib.auth.models import User
>>> User._meta.get_fields()
(<ManyToOneRel: admin.logentry>,
 <django.db.models.fields.AutoField: id>,
 <django.db.models.fields.CharField: password>,
 <django.db.models.fields.DateTimeField: last_login>,
 <django.db.models.fields.BooleanField: is_superuser>,
 <django.db.models.fields.CharField: username>,
 <django.db.models.fields.CharField: first_name>,
 <django.db.models.fields.CharField: last_name>,
 <django.db.models.fields.EmailField: email>,
 <django.db.models.fields.BooleanField: is_staff>,
 <django.db.models.fields.BooleanField: is_active>,
 <django.db.models.fields.DateTimeField: date_joined>,
 <django.db.models.fields.related.ManyToManyField: groups>,
 <django.db.models.fields.related.ManyToManyField: user_permissions>)

# Also include hidden fields.
>>> User._meta.get_fields(include_hidden=True)
(<ManyToOneRel: auth.user_groups>,
 <ManyToOneRel: auth.user_user_permissions>,
 <ManyToOneRel: admin.logentry>,
 <django.db.models.fields.AutoField: id>,
 <django.db.models.fields.CharField: password>,
 <django.db.models.fields.DateTimeField: last_login>,
 <django.db.models.fields.BooleanField: is_superuser>,
 <django.db.models.fields.CharField: username>,
 <django.db.models.fields.CharField: first_name>,
 <django.db.models.fields.CharField: last_name>,
 <django.db.models.fields.EmailField: email>,
 <django.db.models.fields.BooleanField: is_staff>,
 <django.db.models.fields.BooleanField: is_active>,
 <django.db.models.fields.DateTimeField: date_joined>,
 <django.db.models.fields.related.ManyToManyField: groups>,
 <django.db.models.fields.related.ManyToManyField: user_permissions>)
```

### 检索构成模型主键的字段

**Options.pk_fields[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/options.py#L993)**

返回一个列表，包含构成模型主键的字段。

当模型上定义了 [`CompositePrimaryKey`](../fields/index.md#django.db.models.CompositePrimaryKey) 时，列表中将包含它所引用的所有字段。

```python
from django.db import models

class TenantUser(models.Model):
    pk = models.CompositePrimaryKey("tenant_id", "id")
    tenant_id = models.IntegerField()
    id = models.IntegerField()
```

```pycon
>>> TenantUser._meta.pk_fields
[
    <django.db.models.fields.IntegerField: tenant_id>,
    <django.db.models.fields.IntegerField: id>
]
```

否则，列表中将包含被声明为该模型主键的那个单一字段，无论它是通过 [`primary_key=True`](../fields/index.md#django.db.models.Field.primary_key) 显式声明的，还是作为[自动主键](../../../topics/db/models/index.md#automatic-primary-key-fields)隐式声明的。

```pycon
>>> User._meta.pk_fields
[<django.db.models.fields.AutoField: id>]
```
