---
source_url: https://docs.djangoproject.com/en/6.1/ref/models/instances/
source_hash: sha256:12399fd0efdc4b6f46e625c6bc9ead3d753d4d893d862e7fac76238efb0564eb
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 模型实例参考

本文档介绍 `Model` API 的细节。它以[模型](../../../topics/db/models/index.md)和[数据库查询](../../../topics/db/queries/index.md)指南中的材料为基础，因此在阅读本文之前，你大概应当先阅读并理解那两份文档。

在本参考中，我们将一直使用[数据库查询指南](../../../topics/db/queries/index.md)中给出的[示例博客模型](../../../topics/db/aggregation/index.md#queryset-model-example)。

## 创建对象

要创建模型的新实例，只需像实例化其他任何 Python 类一样实例化它：

**class Model(***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/base.py#L501)**

关键字参数是你在模型上定义的字段的名称。注意，实例化模型绝不会触碰数据库；若要写入数据库，你需要使用 [`save()`](#django.db.models.Model.save)。

> **注意**
>
> 你可能会想通过重写 `__init__` 方法来自定义模型。但如果你这样做，务必注意不要改变调用签名，因为任何改动都可能导致模型实例无法被保存。此外，在某些情况下，在 `__init__` 中引用模型字段可能会引发无限递归错误。与其重写 `__init__`，不如尝试下面这些方法之一：
>
> 1. 在模型类上添加一个类方法：
>
>    ```python
>    from django.db import models
>
>
>    class Book(models.Model):
>        title = models.CharField(max_length=100)
>
>        @classmethod
>        def create(cls, title):
>            book = cls(title=title)
>            # do something with the book
>            return book
>
>
>    book = Book.create("Pride and Prejudice")
>    ```
> 2. 在自定义管理器上添加一个方法（通常更推荐）：
>
>    ```python
>    class BookManager(models.Manager):
>        def create_book(self, title):
>            book = self.create(title=title)
>            # do something with the book
>            return book
>
>
>    class Book(models.Model):
>        title = models.CharField(max_length=100)
>
>        objects = BookManager()
>
>
>    book = Book.objects.create_book("Pride and Prejudice")
>    ```

> **设置属性不会转换类型**
>
> 设置模型属性不会把值转换为字段的 Python 类型。这种转换发生在模型被[校验](#validating-objects)时。尽管被赋予不同类型值的字段（例如赋给 [`UUIDField`](../fields/index.md#django.db.models.UUIDField) 一个字符串）在 [`save()`](#django.db.models.Model.save) 执行查询时可能会被转换，但内存中的实例在[重新加载](#refreshing-objects)之前会一直保留原始值。

### 自定义模型加载

**classmethod Model.from_db(*db*, *field_names*, *values*, ***, *fetch_mode=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/base.py#L618)**

`from_db()` 方法可用于在从数据库加载时自定义模型实例的创建过程。

`db` 参数包含加载该模型的数据库的别名，`field_names` 包含所有已加载字段的名称，`values` 包含 `field_names` 中每个字段的已加载值。`field_names` 的顺序与 `values` 的顺序相同。如果模型的所有字段都存在，那么可以保证 `values` 的顺序正是 `__init__()` 所期望的顺序。也就是说，可以通过 `cls(*values)` 来创建实例。如果有任何字段被延迟加载，它们不会出现在 `field_names` 中。这种情况下，给每个缺失的字段赋值为 `django.db.models.DEFERRED`。`fetch_mode` 参数包含加载该实例的查询的[获取模式](../../../topics/db/fetch-modes/index.md)，如果实例不是在查询中加载的，则为 `None`。

除了创建新的模型之外，`from_db()` 方法还必须在新实例的 [`_state`](#django.db.models.Model._state) 属性中设置 `adding` 和 `db` 标志，并且当 `fetch_mode` 不为 `None` 时，还要设置其 `fetch_mode` 属性。

下面是一个示例，展示如何记录从数据库加载的字段的初始值：

```python
from django.db.models import DEFERRED

@classmethod
def from_db(cls, db, field_names, values, *, fetch_mode=None):
    # Default implementation of from_db() (subject to change and could
    # be replaced with super()).
    if len(values) != len(cls._meta.concrete_fields):
        values = list(values)
        values.reverse()
        values = [
            values.pop() if f.attname in field_names else DEFERRED
            for f in cls._meta.concrete_fields
        ]
    instance = cls(*values)
    instance._state.adding = False
    instance._state.db = db
    if fetch_mode is not None:
        instance._state.fetch_mode = fetch_mode
    # customization to store the original field values on the instance
    instance._loaded_values = dict(
        zip(field_names, (value for value in values if value is not DEFERRED))
    )
    return instance

def save(self, **kwargs):
    # Check how the current values differ from ._loaded_values. For example,
    # prevent changing the creator_id of the model. (This example doesn't
    # support cases where 'creator_id' is deferred).
    if not self._state.adding and (
        self.creator_id != self._loaded_values["creator_id"]
    ):
        raise ValueError("Updating the value of creator isn't allowed")
    super().save(**kwargs)
```

上面的示例展示了完整的 `from_db()` 实现，以澄清该做法的具体方式。在这个例子中，本可以在 `from_db()` 方法中使用 `super()` 调用。

Django 6.1 中的变更：

新增了 `fetch_mode` 参数。

自 6.1 版起弃用：对不接受 `fetch_mode` 关键字参数的 `from_db()` 方法的支持已弃用，并将在 Django 2028 中移除。

## 从数据库刷新对象

如果你删除了模型实例的一个字段，再次访问它时会从数据库重新加载该值：

```pycon
>>> obj = MyModel.objects.first()
>>> del obj.field
>>> obj.field  # Loads the field from the database
```

**Model.refresh_from_db(*using=None*, *fields=None*, *from_queryset=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/base.py#L735)**

**Model.arefresh_from_db(*using=None*, *fields=None*, *from_queryset=None*)**

*异步版本*：`arefresh_from_db()`

如果你需要从数据库重新加载模型的值，可以使用 `refresh_from_db()` 方法。当该方法不带参数被调用时，会执行以下操作：

1. 模型的所有非延迟字段都被更新为数据库中当前存在的值。
2. 任何已缓存的关系都会从重新加载的实例中清除。

只有模型的字段会从数据库重新加载。其他依赖数据库的值（例如注解）不会被重新加载。任何 [`@cached_property`](../../utils/index.md#django.utils.functional.cached_property) 属性也不会被清除。

重新加载从实例原先加载自的那个数据库进行；如果该实例不是从数据库加载的，则从默认数据库进行。可以用 `using` 参数强制指定重新加载所用的数据库。

可以通过 `fields` 参数强制指定要加载的字段集合。

例如，要测试一次 `update()` 调用是否产生了预期的更新，你可以编写类似这样的测试：

```python
def test_update_result(self):
    obj = MyModel.objects.create(val=1)
    MyModel.objects.filter(pk=obj.pk).update(val=F("val") + 1)
    # At this point obj.val is still 1, but the value in the database
    # was updated to 2. The object's updated value needs to be reloaded
    # from the database.
    obj.refresh_from_db()
    self.assertEqual(obj.val, 2)
```

当一个延迟字段为单个模型实例按需加载时，加载就是通过这个方法进行的。因此可以自定义这种加载的方式。下面的示例展示了当延迟字段被按需加载时，如何重新加载实例的所有字段：

```python
class ExampleModel(models.Model):
    def refresh_from_db(self, using=None, fields=None, **kwargs):
        # fields contains the name of the deferred field to be
        # loaded.
        if fields is not None:
            fields = set(fields)
            deferred_fields = self.get_deferred_fields()
            # If any deferred field is going to be loaded
            if fields.intersection(deferred_fields):
                # then load all of them
                fields = fields.union(deferred_fields)
        super().refresh_from_db(using, fields, **kwargs)
```

`from_queryset` 参数允许使用与由 [`_base_manager`](../../../topics/db/managers/index.md#django.db.models.Model._base_manager) 创建的查询集不同的查询集。它让你对模型的重新加载方式有更多控制。例如，当你的模型使用软删除时，你可以让 `refresh_from_db()` 考虑到这一点：

```python
obj.refresh_from_db(from_queryset=MyModel.active_objects.all())
```

你可以缓存那些原本会从重新加载的实例中被清除的关联对象：

```python
obj.refresh_from_db(from_queryset=MyModel.objects.select_related("related_field"))
```

你可以在重新加载模型的值之前锁定该行直到事务结束：

```python
obj.refresh_from_db(from_queryset=MyModel.objects.select_for_update())
```

**Model.get_deferred_fields()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/base.py#L725)**

一个辅助方法，返回一个集合，包含该模型当前所有被延迟加载的字段的属性名。

## 校验对象

校验一个模型涉及四个步骤：

1. 校验模型字段 - [`Model.clean_fields()`](#django.db.models.Model.clean_fields)
2. 校验整个模型 - [`Model.clean()`](#django.db.models.Model.clean)
3. 校验字段唯一性 - [`Model.validate_unique()`](#django.db.models.Model.validate_unique)
4. 校验约束 - [`Model.validate_constraints()`](#django.db.models.Model.validate_constraints)

当你调用模型的 [`full_clean()`](#django.db.models.Model.full_clean) 方法时，这四个步骤都会被执行。

当你使用 [`ModelForm`](../../../topics/forms/modelforms/index.md#django.forms.ModelForm) 时，对 [`is_valid()`](../../forms/api/index.md#django.forms.Form.is_valid) 的调用会对表单中包含的所有字段执行这些校验步骤。更多信息请参阅 [ModelForm 文档](../../../topics/forms/modelforms/index.md)。只有当你打算自行处理校验错误，或者你从 [`ModelForm`](../../../topics/forms/modelforms/index.md#django.forms.ModelForm) 中排除了需要校验的字段时，你才需要调用模型的 [`full_clean()`](#django.db.models.Model.full_clean) 方法。

**Model.full_clean(*exclude=None*, *validate_unique=True*, *validate_constraints=True*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/base.py#L1700)**

该方法按顺序调用 [`Model.clean_fields()`](#django.db.models.Model.clean_fields)、[`Model.clean()`](#django.db.models.Model.clean)、[`Model.validate_unique()`](#django.db.models.Model.validate_unique)（如果 `validate_unique` 为 `True`）以及 [`Model.validate_constraints()`](#django.db.models.Model.validate_constraints)（如果 `validate_constraints` 为 `True`），并抛出一个 [`ValidationError`](../../exceptions/index.md#django.core.exceptions.ValidationError)，其 `message_dict` 属性包含全部四个阶段的错误。

可选的 `exclude` 参数可用于提供一个 `set`，其中是要从校验和清理中排除的字段名。[`ModelForm`](../../../topics/forms/modelforms/index.md#django.forms.ModelForm) 使用该参数来排除表单中不存在的字段，使其不被校验，因为由此引发的任何错误都无法由用户纠正。

要注意的是，当你调用模型的 [`save()`](#django.db.models.Model.save) 方法时，`full_clean()` *不会*被自动调用。当你希望对自己手动创建的模型执行一步式模型校验时，需要手动调用它。例如：

```python
from django.core.exceptions import ValidationError

try:
    article.full_clean()
except ValidationError as e:
    # Do something based on the errors contained in e.message_dict.
    # Display them to a user, or handle them programmatically.
    pass
```

`full_clean()` 执行的第一步是清理每个单独的字段。

**Model.clean_fields(*exclude=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/base.py#L1747)**

该方法会校验模型上的所有字段。可选的 `exclude` 参数让你可以提供一个 `set`，其中是要从校验中排除的字段名。如果有任何字段未通过校验，它将抛出 [`ValidationError`](../../exceptions/index.md#django.core.exceptions.ValidationError)。

`full_clean()` 执行的第二步是调用 [`Model.clean()`](#django.db.models.Model.clean)。应当重写该方法以对模型执行自定义校验。

**Model.clean()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/base.py#L1450)**

该方法应当用来提供自定义的模型校验，并在需要时修改模型上的属性。例如，你可以用它为某个字段自动提供值，或者执行需要访问多个字段的校验：

```python
import datetime
from django.core.exceptions import ValidationError
from django.db import models
from django.utils.translation import gettext_lazy as _

class Article(models.Model):
    ...

    def clean(self):
        # Don't allow draft entries to have a pub_date.
        if self.status == "draft" and self.pub_date is not None:
            raise ValidationError(_("Draft entries may not have a publication date."))
        # Set the pub_date for published items if it hasn't been set already.
        if self.status == "published" and self.pub_date is None:
            self.pub_date = datetime.date.today()
```

但要注意，与 [`Model.full_clean()`](#django.db.models.Model.full_clean) 一样，当你调用模型的 [`save()`](#django.db.models.Model.save) 方法时，模型的 `clean()` 方法不会被调用。

在上面的示例中，`Model.clean()` 抛出的 [`ValidationError`](../../exceptions/index.md#django.core.exceptions.ValidationError) 是用一个字符串实例化的，因此它会被存储在特殊的错误字典键 [`NON_FIELD_ERRORS`](../../exceptions/index.md#django.core.exceptions.NON_FIELD_ERRORS) 中。该键用于那些与整个模型而非某个具体字段相关联的错误：

```python
from django.core.exceptions import NON_FIELD_ERRORS, ValidationError

try:
    article.full_clean()
except ValidationError as e:
    non_field_errors = e.message_dict[NON_FIELD_ERRORS]
```

要把异常指派给特定字段，请用字典实例化 [`ValidationError`](../../exceptions/index.md#django.core.exceptions.ValidationError)，字典的键是字段名。我们可以更新前面的示例，把错误指派给 `pub_date` 字段：

```python
class Article(models.Model):
    ...

    def clean(self):
        # Don't allow draft entries to have a pub_date.
        if self.status == "draft" and self.pub_date is not None:
            raise ValidationError(
                {"pub_date": _("Draft entries may not have a publication date.")}
            )
        ...
```

如果你在 `Model.clean()` 中检测到多个字段的错误，也可以传入一个把字段名映射到错误的字典：

```python
raise ValidationError(
    {
        "title": ValidationError(_("Missing title."), code="required"),
        "pub_date": ValidationError(_("Invalid date."), code="invalid"),
    }
)
```

接下来，`full_clean()` 会检查模型上的唯一性约束。

> **当某些字段未出现在 `ModelForm` 中时，如何抛出字段专属的校验错误**
>
> 你不能在 `Model.clean()` 中为未出现在模型表单中的字段抛出校验错误（表单可能用 `Meta.fields` 或 `Meta.exclude` 限制其字段）。这样做会引发 `ValueError`，因为该校验错误无法与被排除的字段关联起来。
>
> 要绕开这个两难困境，可以改为重写 [`Model.clean_fields()`](#django.db.models.Model.clean_fields)，因为它会接收到被排除在校验之外的字段列表。例如：
>
> ```python
> class Article(models.Model):
>     ...
>
>     def clean_fields(self, exclude=None):
>         super().clean_fields(exclude=exclude)
>         if self.status == "draft" and self.pub_date is not None:
>             if exclude and "status" in exclude:
>                 raise ValidationError(
>                     _("Draft entries may not have a publication date.")
>                 )
>             else:
>                 raise ValidationError(
>                     {
>                         "status": _(
>                             "Set status to draft if there is not a publication date."
>                         ),
>                     }
>                 )
> ```

**Model.validate_unique(*exclude=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/base.py#L1460)**

该方法与 [`clean_fields()`](#django.db.models.Model.clean_fields) 类似，但它校验的是通过模型上的 [`Field.unique`](../fields/index.md#django.db.models.Field.unique)、[`Field.unique_for_date`](../fields/index.md#django.db.models.Field.unique_for_date)、[`Field.unique_for_month`](../fields/index.md#django.db.models.Field.unique_for_month)、[`Field.unique_for_year`](../fields/index.md#django.db.models.Field.unique_for_year) 或 [`Meta.unique_together`](../options/index.md#django.db.models.Options.unique_together) 定义的唯一性约束，而不是单个字段的值。可选的 `exclude` 参数允许你提供一个 `set`，其中是要从校验中排除的字段名。如果有任何字段未通过校验，它将抛出 [`ValidationError`](../../exceptions/index.md#django.core.exceptions.ValidationError)。

在 [`Meta.constraints`](../options/index.md#django.db.models.Options.constraints) 中定义的 [`UniqueConstraint`](../constraints/index.md#django.db.models.UniqueConstraint) 由 [`Model.validate_constraints()`](#django.db.models.Model.validate_constraints) 校验。

要注意的是，如果你给 `validate_unique()` 提供了 `exclude` 参数，那么任何涉及你所提供字段之一的 [`unique_together`](../options/index.md#django.db.models.Options.unique_together) 约束都不会被检查。

最后，`full_clean()` 会检查模型上的任何其他约束。

**Model.validate_constraints(*exclude=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/base.py#L1680)**

该方法校验 [`Meta.constraints`](../options/index.md#django.db.models.Options.constraints) 中定义的所有约束。可选的 `exclude` 参数允许你提供一个 `set`，其中是要从校验中排除的字段名。如果有任何约束未通过校验，它将抛出 [`ValidationError`](../../exceptions/index.md#django.core.exceptions.ValidationError)。

## 保存对象

要把对象保存回数据库，请调用 `save()`：

**Model.save(***, *force_insert=False*, *force_update=False*, *using=DEFAULT_DB_ALIAS*, *update_fields=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/base.py#L841)**

**Model.asave(***, *force_insert=False*, *force_update=False*, *using=DEFAULT_DB_ALIAS*, *update_fields=None*)**

*异步版本*：`asave()`

关于使用 `force_insert` 和 `force_update` 参数的细节，请参阅[强制 INSERT 或 UPDATE](#ref-models-force-insert)。关于 `update_fields` 参数的细节可在[指定要保存哪些字段](#ref-models-update-fields)一节中找到。

如果你想要自定义的保存行为，可以重写这个 `save()` 方法。更多细节请参阅[重写预定义的模型方法](../../../topics/db/models/index.md#overriding-model-methods)。

模型保存过程还有一些微妙之处；请参阅下面的各节。

### 主键自增

如果模型有一个 [`AutoField`](../fields/index.md#django.db.models.AutoField)——一个自增主键——那么在你第一次调用 `save()` 时，那个自增的值会被计算出来，并作为属性保存在你的对象上：

```pycon
>>> b2 = Blog(name="Cheddar Talk", tagline="Thoughts on cheese.")
>>> b2.id  # Returns None, because b2 doesn't have an ID yet.
>>> b2.save()
>>> b2.id  # Returns the ID of your new object.
```

在你调用 `save()` 之前，无法得知 ID 的值会是多少，因为该值是由你的数据库而不是由 Django 计算的。

为方便起见，除非你在模型的某个字段上显式指定了 `primary_key=True`，否则每个模型默认都有一个名为 `id` 的 [`AutoField`](../fields/index.md#django.db.models.AutoField)。更多细节请参阅 [`AutoField`](../fields/index.md#django.db.models.AutoField) 的文档。

#### `pk` 属性

**Model.pk**

无论你是自己定义主键字段，还是让 Django 为你提供一个，每个模型都会有一个名为 `pk` 的属性。它的行为就像模型上的普通属性，但实际上它是构成该模型主键的那个（或那些）字段的别名。你可以像对待其他任何属性一样读取和设置这个值，而它会更新模型中正确的字段。

#### 显式指定自增主键的值

如果模型有 [`AutoField`](../fields/index.md#django.db.models.AutoField)，但你希望在保存时显式定义新对象的 ID，请在保存前显式定义它，而不要依赖 ID 的自动分配：

```pycon
>>> b3 = Blog(id=3, name="Cheddar Talk", tagline="Thoughts on cheese.")
>>> b3.id  # Returns 3.
>>> b3.save()
>>> b3.id  # Returns 3.
```

如果你手动指定自增主键的值，务必不要使用已经存在的主键值！如果你创建新对象时显式指定的主键值在数据库中已存在，Django 会认为你是在修改已有的记录，而不是创建新记录。

以上面的 `'Cheddar Talk'` 博客示例为例，这个示例会覆盖数据库中先前的记录：

```python
b4 = Blog(id=3, name="Not Cheddar", tagline="Anything but cheese.")
b4.save()  # Overrides the previous blog with ID=3!
```

发生这种情况的原因，请参阅下面的 [Django 如何知道该 UPDATE 还是 INSERT](#how-django-knows-to-update-vs-insert)。

显式指定自增主键的值主要在批量保存对象时有用，此时你确信不会出现主键冲突。

如果你使用的是 PostgreSQL，与主键关联的序列可能需要更新；请参阅[手动指定自增主键的值](../../databases/index.md#manually-specified-autoincrement-pk)。

### 保存时发生了什么？

当你保存一个对象时，Django 执行以下步骤：

1. **发出 pre-save 信号。** 发送 [`pre_save`](../../signals/index.md#django.db.models.signals.pre_save) 信号，允许任何监听该信号的函数执行操作。
2. **预处理数据。** 调用每个字段的 [`pre_save()`](../fields/index.md#django.db.models.Field.pre_save) 方法，执行所需的任何自动化数据修改。例如，日期/时间字段重写 `pre_save()` 来实现 [`auto_now_add`](../fields/index.md#django.db.models.DateField.auto_now_add) 和 [`auto_now`](../fields/index.md#django.db.models.DateField.auto_now)。
3. **为数据库准备数据。** 要求每个字段的 [`get_db_prep_save()`](../fields/index.md#django.db.models.Field.get_db_prep_save) 方法以可写入数据库的数据类型提供其当前值。

   大多数字段不需要数据准备。简单的数据类型（例如整数和字符串）作为 Python 对象就“可以写入”。然而，较复杂的数据类型通常需要一些修改。

   例如，[`DateField`](../fields/index.md#django.db.models.DateField) 字段使用 Python 的 `datetime` 对象存储数据。数据库不存储 `datetime` 对象，因此必须把字段值转换为符合 ISO 的日期字符串才能插入数据库。
4. **把数据插入数据库。** 把预处理、准备好的数据组合成一条 SQL 语句，以便插入数据库。
5. **发出 post-save 信号。** 发送 [`post_save`](../../signals/index.md#django.db.models.signals.post_save) 信号，允许任何监听该信号的函数执行操作。

### Django 如何知道该 UPDATE 还是 INSERT

你可能已经注意到，Django 数据库对象在创建和修改对象时使用同一个 `save()` 方法。Django 把使用 `INSERT` 还是 `UPDATE` SQL 语句的需求抽象掉了。具体来说，当你调用 `save()` 且对象的主键属性**没有**定义 [`default`](../fields/index.md#django.db.models.Field.default) 或 [`db_default`](../fields/index.md#django.db.models.Field.db_default) 时，Django 遵循以下算法：

- 如果对象的主键属性被设置为除 `None` 之外的任何值，Django 执行一次 `UPDATE`。
- 如果对象的主键属性*未*被设置，或者 `UPDATE` 没有更新任何内容（例如主键被设置为数据库中不存在的值），Django 执行一次 `INSERT`。

如果对象的主键属性定义了 [`default`](../fields/index.md#django.db.models.Field.default) 或 [`db_default`](../fields/index.md#django.db.models.Field.db_default)，那么当它是一个已存在的模型实例且主键被设置为数据库中存在的值时，Django 执行一次 `UPDATE`。否则，Django 执行一次 `INSERT`。

这里唯一需要注意的地方是：在保存新对象时，如果你无法保证主键值未被使用，就应当小心不要显式指定主键值。关于这个细节，请参阅上面的[显式指定自增主键的值](#explicitly-specifying-auto-primary-key-values)和下面的[强制 INSERT 或 UPDATE](#forcing-an-insert-or-update)。

在 Django 1.5 及更早版本中，当主键属性被设置时，Django 会执行一次 `SELECT`。如果该 `SELECT` 找到了行，Django 就执行一次 `UPDATE`，否则执行一次 `INSERT`。旧算法在 `UPDATE` 的情况下会多出一次查询。在极少数情况下，即使数据库中存在该对象主键值对应的行，数据库也不会报告行已被更新。一个例子是会返回 `NULL` 的 PostgreSQL `ON UPDATE` 触发器。在这种情况下，可以通过把 [`select_on_save`](../options/index.md#django.db.models.Options.select_on_save) 选项设置为 `True` 来回退到旧算法。

#### 强制 INSERT 或 UPDATE

在极少数情况下，需要能够强制 [`save()`](#django.db.models.Model.save) 方法执行一次 SQL `INSERT` 而不退回到执行 `UPDATE`。或者反过来：尽可能更新，但不要插入新行。在这些情况下，你可以给 [`save()`](#django.db.models.Model.save) 方法传入 `force_insert=True` 或 `force_update=True` 参数。同时传入这两个参数是错误的：你不能同时既插入*又*更新！

在使用[多表继承](../../../topics/db/models/index.md#multi-table-inheritance)时，也可以给 `force_insert` 提供一个父类的元组，以便为每个基类强制执行 `INSERT` 语句。例如：

```python
Restaurant(pk=1, name="Bob's Cafe").save(force_insert=(Place,))

Restaurant(pk=1, name="Bob's Cafe", rating=4).save(force_insert=(Place, Rating))
```

你可以传入 `force_insert=(models.Model,)` 来为所有父类强制执行 `INSERT` 语句。默认情况下，`force_insert=True` 只强制为当前模型插入新行。

Django 6.0 中的变更：

当强制更新没有影响任何行时，会抛出 [`NotUpdated`](../class/index.md#django.db.models.Model.NotUpdated) 异常。在之前的版本中，会抛出一个通用的 [`django.db.DatabaseError`](../../exceptions/index.md#django.db.DatabaseError)。

你应该极少需要用到这些参数。Django 几乎总是会做正确的事，而试图覆盖它会导致难以追查的错误。此特性仅供高级用法使用。

使用 `update_fields` 会类似 `force_update` 那样强制进行更新。

### 基于现有字段更新属性

有时你需要对字段执行简单的算术任务，例如对当前值做递增或递减。实现这一点的一种方式是在 Python 中做算术，例如：

```pycon
>>> product = Product.objects.get(name="Venezuelan Beaver Cheese")
>>> product.number_sold += 1
>>> product.save()
```

如果从数据库中取出的 `number_sold` 旧值是 10，那么 11 这个值会被写回数据库。

通过把更新表达为相对于原始字段值的操作，而不是显式指定一个新值，可以使这个过程更稳健（[避免竞态条件](../expressions/index.md#avoiding-race-conditions-using-f)），并且稍微更快一些。Django 提供了 [F() 表达式](../expressions/index.md#f-expressions)来执行这类相对更新。使用 [F() 表达式](../expressions/index.md#f-expressions)，前面的示例可以表达为：

```pycon
>>> from django.db.models import F
>>> product = Product.objects.get(name="Venezuelan Beaver Cheese")
>>> product.number_sold = F("number_sold") + 1
>>> product.save()
```

更多细节请参阅关于 [F() 表达式](../expressions/index.md#f-expressions)及其[在更新查询中的使用](../../../topics/db/queries/index.md#topics-db-queries-update)的文档。

### 指定要保存哪些字段

如果给 `save()` 的关键字参数 `update_fields` 传入一个字段名列表，那么只有该列表中列出的字段会被更新。当你只想更新对象上的一个或少数几个字段时，这可能是你想要的。阻止模型的所有字段都在数据库中被更新会带来轻微的性能好处。例如：

```python
product.name = "Name changed again"
product.save(update_fields=["name"])
```

`update_fields` 参数可以是任何包含字符串的可迭代对象。空的 `update_fields` 可迭代对象会跳过保存。值为 `None` 时会对所有字段执行更新。

指定 `update_fields` 会强制进行更新。

在保存通过延迟模型加载（[`only()`](../querysets/index.md#django.db.models.query.QuerySet.only) 或 [`defer()`](../querysets/index.md#django.db.models.query.QuerySet.defer)）获取的模型时，只有从数据库加载的字段会被更新。实际上在这种情况下存在一个自动的 `update_fields`。如果你给任何延迟字段赋值或修改其值，该字段会被加入被更新的字段中。

> **`Field.pre_save()` 与 `update_fields`**
>
> 如果传入了 `update_fields`，那么只会调用 `update_fields` 中各字段的 [`pre_save()`](../fields/index.md#django.db.models.Field.pre_save) 方法。举例来说，这意味着带有 `auto_now=True` 的日期/时间字段不会被更新，除非它们被包含在 `update_fields` 中。

## 删除对象

**Model.delete(*using=DEFAULT_DB_ALIAS*, *keep_parents=False*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/base.py#L1324)**

**Model.adelete(*using=DEFAULT_DB_ALIAS*, *keep_parents=False*)**

*异步版本*：`adelete()`

为该对象发出一个 SQL `DELETE`。这只会删除数据库中的对象；Python 实例仍然存在，其字段中仍然有数据，只是主键被设置为 `None`。该方法返回被删除的对象数量，以及一个记录每种对象类型删除数量的字典。如果 Django 是通过 Python 的 [`on_delete`](../fields/index.md#django.db.models.ForeignKey.on_delete) 变体来模拟级联行为的，返回值会包含来自关联模型的实例。否则，对于诸如 [`DB_CASCADE`](../fields/index.md#django.db.models.DB_CASCADE) 的数据库级变体，返回值只会报告 [`QuerySet`](../querysets/index.md#django.db.models.query.QuerySet) 所属模型的实例。

更多细节（包括如何批量删除对象）请参阅[删除对象](../../../topics/db/queries/index.md#topics-db-queries-delete)。

如果你想要自定义的删除行为，可以重写 `delete()` 方法。更多细节请参阅[重写预定义的模型方法](../../../topics/db/models/index.md#overriding-model-methods)。

在使用[多表继承](../../../topics/db/models/index.md#multi-table-inheritance)时，有时你可能只想删除子模型的数据。指定 `keep_parents=True` 会保留父模型的数据。

Django 6.1 中的变更：

新增了对 `on_delete` 属性的 `DB_*` 变体的支持。

## 序列化（pickling）对象

当你对一个模型执行 [`pickle`](https://docs.python.org/3/library/pickle.html#module-pickle) 时，它当前的状态会被序列化。当你反序列化它时，得到的是模型实例在被序列化那一刻的状态，而不是数据库中当前的数据。

> **不能在不同版本之间共享 pickle**
>
> 模型的 pickle 只对生成它的那个 Django 版本有效。如果你用 Django 版本 N 生成一个 pickle，并不能保证该 pickle 在 Django 版本 N+1 下可读。pickle 不应当作为长期归档策略的一部分使用。
>
> 由于 pickle 兼容性错误可能难以诊断（例如对象被静默损坏），当你尝试在与生成该 pickle 时不同的 Django 版本中反序列化模型时，会引发 `RuntimeWarning`。

## 其他模型实例方法

有几个对象方法有特殊用途。

### `__str__()`

**Model.__str__()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/base.py#L635)**

每当你对对象调用 `str()` 时，就会调用 `__str__()` 方法。Django 在很多地方使用 `str(obj)`。最值得注意的是，在 Django 管理站点中显示对象时，以及在模板中显示对象时作为插入模板的值。因此，你应当始终从 `__str__()` 方法返回一个良好的、人类可读的模型表示。

例如：

```python
from django.db import models

class Person(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
```

### `__eq__()`

**Model.__eq__()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/base.py#L638)**

相等方法的定义是：主键值相同且具体类相同的实例被视为相等，但主键值为 `None` 的实例除了与自身之外不与任何东西相等。对于代理模型，具体类被定义为该模型的第一个非代理父类；对于所有其他模型，它就是模型自己的类。

例如：

```python
from django.db import models

class MyModel(models.Model):
    id = models.AutoField(primary_key=True)

class MyProxyModel(MyModel):
    class Meta:
        proxy = True

class MultitableInherited(MyModel):
    pass

# Primary keys compared
MyModel(id=1) == MyModel(id=1)
MyModel(id=1) != MyModel(id=2)
# Primary keys are None
MyModel(id=None) != MyModel(id=None)
# Same instance
instance = MyModel(id=None)
instance == instance
# Proxy model
MyModel(id=1) == MyProxyModel(id=1)
# Multi-table inheritance
MyModel(id=1) != MultitableInherited(id=1)
```

### `__hash__()`

**Model.__hash__()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/base.py#L648)**

`__hash__()` 方法基于实例的主键值。它实际上就是 `hash(obj.pk)`。如果实例没有主键值，则会引发 `TypeError`（否则 `__hash__()` 方法在实例保存前后会返回不同的值），但在 Python 中禁止更改实例的 [`__hash__()`](https://docs.python.org/3/reference/datamodel.html#object.__hash__) 值。

### `get_absolute_url()`

**Model.get_absolute_url()**

定义一个 `get_absolute_url()` 方法，告诉 Django 如何计算对象的规范 URL。对调用方而言，该方法应当看起来返回一个可用于通过 HTTP 引用该对象的字符串。

例如：

```python
def get_absolute_url(self):
    return "/people/%i/" % self.id
```

虽然这段代码正确且简单，但它可能不是编写这类方法最具可移植性的方式。[`reverse()`](../../urlresolvers/index.md#django.urls.reverse) 函数通常是最好的做法。

例如：

```python
def get_absolute_url(self):
    from django.urls import reverse

    return reverse("people-detail", kwargs={"pk": self.pk})
```

Django 使用 `get_absolute_url()` 的一个地方是管理应用。如果对象定义了该方法，对象编辑页面就会有一个“在站点上查看”链接，直接跳转到 `get_absolute_url()` 给出的对象公开视图。

类似地，Django 的其他一些部分（例如[聚合订阅框架](../../contrib/syndication/index.md)）在 `get_absolute_url()` 被定义时也会使用它。如果让你的模型实例各自拥有唯一 URL 是合理的，你就应当定义 `get_absolute_url()`。

> **警告**
>
> 你应当避免用未经验证的用户输入来构建 URL，以减少链接或重定向被投毒的可能性：
>
> ```python
> def get_absolute_url(self):
>     return "/%s/" % self.name
> ```
>
> 如果 `self.name` 是 `'/example.com'`，这会返回 `'//example.com/'`，而它反过来是一个相对于协议有效的 URL，但不是预期的 `'/%2Fexample.com/'`。

在模板中使用 `get_absolute_url()` 而不是硬编码对象的 URL 是一种好做法。例如，这段模板代码很糟糕：

```html+django
<!-- BAD template code. Avoid! -->
<a href="/people/{{ object.id }}/">{{ object.name }}</a>
```

这段模板代码则好得多：

```html+django
<a href="{{ object.get_absolute_url }}">{{ object.name }}</a>
```

这里的逻辑是：如果你改动了对象的 URL 结构，哪怕只是像修正一个拼写错误这样的小改动，你也不希望不得不追查每一个可能生成该 URL 的地方。在一个地方（`get_absolute_url()` 中）指定它，并让你所有其他代码都调用这一个地方。

> **注意**
>
> 你从 `get_absolute_url()` 返回的字符串**必须**只包含 ASCII 字符（这是 URI 规范 [**RFC 3986 第 2 节**](https://datatracker.ietf.org/doc/html/rfc3986.html#section-2)的要求），并在必要时进行 URL 编码。
>
> 调用 `get_absolute_url()` 的代码和模板应当能够直接使用结果，而无需任何进一步处理。如果你使用包含 ASCII 范围之外字符的字符串，你可能会想用 `django.utils.encoding.iri_to_uri()` 函数来帮忙处理这一点。

## 额外的实例方法

除了 [`save()`](#django.db.models.Model.save)、[`delete()`](#django.db.models.Model.delete) 之外，模型对象还可能拥有以下一些方法：

**Model.get_FOO_display()**

对于每个设置了 [`choices`](../fields/index.md#django.db.models.Field.choices) 的字段，对象都会有一个 `get_FOO_display()` 方法，其中 `FOO` 是字段的名称。该方法返回字段的“人类可读”值。

例如：

```python
from django.db import models

class Person(models.Model):
    SHIRT_SIZES = {
        "S": "Small",
        "M": "Medium",
        "L": "Large",
    }
    name = models.CharField(max_length=60)
    shirt_size = models.CharField(max_length=2, choices=SHIRT_SIZES)
```

```pycon
>>> p = Person(name="Fred Flintstone", shirt_size="L")
>>> p.save()
>>> p.shirt_size
'L'
>>> p.get_shirt_size_display()
'Large'
```

**Model.get_next_by_FOO(***kwargs*)**

**Model.get_previous_by_FOO(***kwargs*)**

对于每个没有 [`null=True`](../fields/index.md#django.db.models.Field.null) 的 [`DateField`](../fields/index.md#django.db.models.DateField) 和 [`DateTimeField`](../fields/index.md#django.db.models.DateTimeField)，对象都会拥有 `get_next_by_FOO()` 和 `get_previous_by_FOO()` 方法，其中 `FOO` 是字段的名称。它们返回相对于该日期字段的下一个和上一个对象，并在适当的时候引发 [`DoesNotExist`](../class/index.md#django.db.models.Model.DoesNotExist) 异常。

这两个方法都会使用模型的默认管理器来执行查询。如果你需要模拟自定义管理器所用的过滤，或者想执行一次性的自定义过滤，这两个方法也都接受可选的关键字参数，其格式应当遵循[字段查找](../querysets/index.md#field-lookups)中描述的格式。

要注意的是，在日期值相同的情况下，这些方法会使用主键作为决胜条件。这保证了不会跳过或重复任何记录。这也意味着你不能对尚未保存的对象使用这些方法。

> **重写额外的实例方法**
>
> 在大多数情况下，重写或继承 `get_FOO_display()`、`get_next_by_FOO()` 和 `get_previous_by_FOO()` 应当能如预期那样工作。然而，由于它们是由元类添加的，要考虑到所有可能的继承结构并不现实。在更复杂的情况下，你应当重写 `Field.contribute_to_class()` 来设置你需要的方法。

## 其他属性

### `_state`

**Model._state**

`_state` 属性指向一个 `ModelState` 对象，它跟踪模型实例的生命周期。

`ModelState` 对象有三个属性：`adding`，一个标志，如果模型尚未被保存到数据库则为 `True`；`db`，一个字符串，指向实例加载自或被保存到的数据库别名；以及 `fetch_mode`，后续字段获取时要使用的[获取模式](../../../topics/db/fetch-modes/index.md)。

新实例化的实例具有 `adding=True` 和 `db=None`（因为它们尚未被保存），以及 `fetch_mode=models.FETCH_ONE`。从 `QuerySet` 获取的实例将具有 `adding=False`、`db` 设为关联数据库的别名，并且 `fetch_mode` 从查询集的获取模式复制而来。

Django 6.1 中的变更：

新增了 `fetch_mode` 属性。

### `_is_pk_set()`

**Model._is_pk_set()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/base.py#L710)**

`_is_pk_set()` 方法返回模型实例的 `pk` 是否已设置。它抽象了模型的主键定义，确保无论具体的 `pk` 配置如何都表现一致。未保存实例上的 `DatabaseDefault` 被视为未设置。

Django 6.1 中的变更：

在更早的版本中，对于 `DatabaseDefault` 值会返回 `True`。
