---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/contenttypes/
source_hash: sha256:cdbb78f0b354eda1a23098c9d99e10fe32764f9473fad8c3cb7d31aca6d279bc
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# contenttypes 框架

Django 包含一个 [`contenttypes`](#module-django.contrib.contenttypes) 应用，它可以跟踪安装在你由 Django 驱动的项目中所有模型，为处理这些模型提供高层、通用的接口。

## 概述

contenttypes 应用的核心是 [`ContentType`](#django.contrib.contenttypes.models.ContentType) 模型，它位于 `django.contrib.contenttypes.models.ContentType`。[`ContentType`](#django.contrib.contenttypes.models.ContentType) 的实例表示并存储有关项目中已安装模型的信息，每当有新模型安装时，就会自动创建 [`ContentType`](#django.contrib.contenttypes.models.ContentType) 的新实例。

[`ContentType`](#django.contrib.contenttypes.models.ContentType) 的实例具有一些方法，可用于返回它们所表示的模型类，以及从这些模型中查询对象。[`ContentType`](#django.contrib.contenttypes.models.ContentType) 还有一个[自定义管理器](../../../topics/db/managers/index.md#custom-managers)，它添加了一些方法，用于处理 [`ContentType`](#django.contrib.contenttypes.models.ContentType) 以及获取特定模型的 [`ContentType`](#django.contrib.contenttypes.models.ContentType) 实例。

你的模型与 [`ContentType`](#django.contrib.contenttypes.models.ContentType) 之间的关系还可用于在你的某个模型的实例与你已安装的任何模型的实例之间建立“通用”关系。

## 安装 contenttypes 框架

contenttypes 框架包含在 `django-admin startproject` 创建的默认 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 列表中，但如果你已经删除了它，或者如果你手动设置了 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 列表，可以通过把 `'django.contrib.contenttypes'` 添加到 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 配置来启用它。

通常最好安装 contenttypes 框架；Django 自带的另外几个应用都需要它：

- 管理应用用它来记录通过管理界面添加或更改的每个对象的历史。
- Django 的[认证框架](../../../topics/auth/index.md#module-django.contrib.auth)用它把用户权限绑定到特定模型。

## `ContentType` 模型

**class ContentType[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/contenttypes/models.py#L134)**

[`ContentType`](#django.contrib.contenttypes.models.ContentType) 的每个实例都有两个字段，它们合在一起唯一地描述一个已安装的模型：

**app_label**

模型所属应用的名称。它取自模型的 [`app_label`](#django.contrib.contenttypes.models.ContentType.app_label) 属性，只包含应用 Python 导入路径的*最后*一部分；例如 `django.contrib.contenttypes` 会变成值为 `contenttypes` 的 [`app_label`](#django.contrib.contenttypes.models.ContentType.app_label)。

**model**

模型类的名称。

此外，还可以使用以下属性：

**name[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/contenttypes/models.py#L149)**

内容类型的人类可读名称。它取自模型的 [`verbose_name`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.verbose_name) 属性。

我们看一个示例来了解它是如何工作的。如果你已经安装了 [`contenttypes`](#module-django.contrib.contenttypes) 应用，然后又把 [sites 应用](https://docs.djangoproject.com/en/6.1/ref/contrib/sites/#module-django.contrib.sites)添加到 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 配置中并运行 `manage.py migrate` 来安装它，那么 [`django.contrib.sites.models.Site`](https://docs.djangoproject.com/en/6.1/ref/contrib/sites/#django.contrib.sites.models.Site) 模型就会被安装到你的数据库中。与此同时，会创建一个具有以下值的 [`ContentType`](#django.contrib.contenttypes.models.ContentType) 新实例：

- [`app_label`](#django.contrib.contenttypes.models.ContentType.app_label) 将被设置为 `'sites'`（Python 路径 `django.contrib.sites` 的最后一部分）。
- [`model`](#django.contrib.contenttypes.models.ContentType.model) 将被设置为 `'site'`。

## `ContentType` 实例上的方法

每个 [`ContentType`](#django.contrib.contenttypes.models.ContentType) 实例都有一些方法，让你可以从 [`ContentType`](#django.contrib.contenttypes.models.ContentType) 实例得到它所表示的模型，或者从该模型中检索对象：

**ContentType.get_object_for_this_type(*using=None*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/contenttypes/models.py#L172)**

接收一组对该 [`ContentType`](#django.contrib.contenttypes.models.ContentType) 所表示模型有效的[查找参数](../../../topics/db/queries/index.md#field-lookups-intro)，并在该模型上执行 [`get()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.get) 查找，返回相应的对象。`using` 参数可用于指定默认数据库之外的其他数据库。

**ContentType.model_class()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/contenttypes/models.py#L165)**

返回此 [`ContentType`](#django.contrib.contenttypes.models.ContentType) 实例所表示的模型类，如果内容类型指向的模型已被删除而过期，则返回 `None`。

例如，我们可以查找 [`User`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User) 模型的 [`ContentType`](#django.contrib.contenttypes.models.ContentType)：

```pycon
>>> from django.contrib.contenttypes.models import ContentType
>>> user_type = ContentType.objects.get(app_label="auth", model="user")
>>> user_type
<ContentType: user>
```

然后用它查询某个特定的 [`User`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User)，或者获得对 `User` 模型类的访问：

```pycon
>>> user_type.model_class()
<class 'django.contrib.auth.models.User'>
>>> user_type.get_object_for_this_type(username="Guido")
<User: Guido>
```

[`get_object_for_this_type()`](#django.contrib.contenttypes.models.ContentType.get_object_for_this_type) 和 [`model_class()`](#django.contrib.contenttypes.models.ContentType.model_class) 一起实现了两个极其重要的用例：

1. 使用这些方法，你可以编写高层通用代码来对任何已安装的模型执行查询——你无需导入并使用单个特定的模型类，而是可以在运行时把 `app_label` 和 `model` 传入 [`ContentType`](#django.contrib.contenttypes.models.ContentType) 查找，然后使用该模型类或从其中检索对象。
2. 你可以把另一个模型与 [`ContentType`](#django.contrib.contenttypes.models.ContentType) 关联，借此把它的实例绑定到特定的模型类，然后使用这些方法访问那些模型类。

Django 自带的多个应用都使用了后一种技术。例如，Django 认证框架中的[权限系统](../../../topics/auth/default/index.md#topic-authorization)使用带有指向 [`ContentType`](#django.contrib.contenttypes.models.ContentType) 的外键的 [`Permission`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.Permission) 模型；这使得 [`Permission`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.Permission) 能够表示诸如“可以添加博客文章”或“可以删除新闻故事”这样的概念。

### `ContentTypeManager`

**class ContentTypeManager[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/contenttypes/models.py#L9)**

[`ContentType`](#django.contrib.contenttypes.models.ContentType) 还有一个自定义管理器 [`ContentTypeManager`](#django.contrib.contenttypes.models.ContentTypeManager)，它添加了以下方法：

**clear_cache()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/contenttypes/models.py#L118)**

清除 [`ContentType`](#django.contrib.contenttypes.models.ContentType) 用于跟踪已为其创建 [`ContentType`](#django.contrib.contenttypes.models.ContentType) 实例的模型的内部缓存。你很可能不需要在应用代码中自己调用此方法；Django 会在需要时自动调用它。

在测试时、在测试之间重置时，或者准备好测试状态之后，你可能需要清除缓存。例如：

```python
class ContentTypesTests(TestCase):
    def setUp(self):
        ContentType.objects.clear_cache()
        self.addCleanup(ContentType.objects.clear_cache)
```

**get_for_id(*id*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/contenttypes/models.py#L104)**

按 ID 查找 [`ContentType`](#django.contrib.contenttypes.models.ContentType)。由于此方法与 [`get_for_model()`](#django.contrib.contenttypes.models.ContentTypeManager.get_for_model) 使用相同的共享缓存，因此优先使用它而不是通常的 `ContentType.objects.get(pk=id)`

**get_for_model(*model*, *for_concrete_model=True*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/contenttypes/models.py#L35)**

接受一个模型类或模型实例，返回表示该模型的 [`ContentType`](#django.contrib.contenttypes.models.ContentType) 实例。`for_concrete_model=False` 允许获取代理模型的 [`ContentType`](#django.contrib.contenttypes.models.ContentType)。

**get_for_models(**models*, *for_concrete_models=True*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/contenttypes/models.py#L63)**

接受数量可变的模型类，返回一个字典，把模型类映射到表示它们的 [`ContentType`](#django.contrib.contenttypes.models.ContentType) 实例。`for_concrete_models=False` 允许获取代理模型的 [`ContentType`](#django.contrib.contenttypes.models.ContentType)。

**get_by_natural_key(*app_label*, *model*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/contenttypes/models.py#L18)**

返回由给定应用标签和模型名称唯一标识的 [`ContentType`](#django.contrib.contenttypes.models.ContentType) 实例。此方法的主要用途是允许在反序列化期间通过[自然键](../../../topics/serialization/index.md#topics-serialization-natural-keys)引用 [`ContentType`](#django.contrib.contenttypes.models.ContentType) 对象。

当你确定需要处理 [`ContentType`](#django.contrib.contenttypes.models.ContentType)，但又不想为了手动查找而费力获取模型元数据时，[`get_for_model()`](#django.contrib.contenttypes.models.ContentTypeManager.get_for_model) 方法特别有用：

```pycon
>>> from django.contrib.auth.models import User
>>> ContentType.objects.get_for_model(User)
<ContentType: user>
```

## 通用关系

从你自己的某个模型向 [`ContentType`](#django.contrib.contenttypes.models.ContentType) 添加外键，可以让你的模型有效地把自身绑定到另一个模型类，就像上面 [`Permission`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.Permission) 模型的示例那样。但你还可以更进一步，使用 [`ContentType`](#django.contrib.contenttypes.models.ContentType) 在模型之间启用真正通用的（有时称为“多态”）关系。

例如，它可以像下面这样用于标签系统：

```python
from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType
from django.db import models

class TaggedItem(models.Model):
    tag = models.SlugField()
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveBigIntegerField()
    content_object = GenericForeignKey("content_type", "object_id")

    def __str__(self):
        return self.tag

    class Meta:
        indexes = [
            models.Index(fields=["content_type", "object_id"]),
        ]
```

普通的 [`ForeignKey`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ForeignKey) 只能“指向”另一个模型，这意味着如果 `TaggedItem` 模型使用 [`ForeignKey`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ForeignKey)，它就必须选择一个且只能一个模型来存储标签。contenttypes 应用提供了一种特殊的字段类型（`GenericForeignKey`），它绕过了这一限制，允许与任何模型建立关系：

**class GenericForeignKey[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/contenttypes/fields.py#L28)**

设置 [`GenericForeignKey`](#django.contrib.contenttypes.fields.GenericForeignKey) 分为三部分：

1. 给你的模型一个指向 [`ContentType`](#django.contrib.contenttypes.models.ContentType) 的 [`ForeignKey`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ForeignKey)。此字段通常命名为“content_type”。
2. 给你的模型一个可以存储你要关联的模型的主键值的字段。对于大多数模型，这意味着使用 [`PositiveBigIntegerField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.PositiveBigIntegerField)。此字段通常命名为“object_id”。
3. 给你的模型一个 [`GenericForeignKey`](#django.contrib.contenttypes.fields.GenericForeignKey)，并把上述两个字段的名称传给它。如果这些字段名为“content_type”和“object_id”，你可以省略这一步——那些是 [`GenericForeignKey`](#django.contrib.contenttypes.fields.GenericForeignKey) 将要查找的默认字段名。

与 [`ForeignKey`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ForeignKey) 不同，[`GenericForeignKey`](#django.contrib.contenttypes.fields.GenericForeignKey) 上*不会*自动创建数据库索引，因此建议你使用 [`Meta.indexes`](https://docs.djangoproject.com/en/6.1/ref/models/options/#django.db.models.Options.indexes) 添加自己的多列索引。此行为在将来[可能会改变](https://code.djangoproject.com/ticket/23435)。

**for_concrete_model**

如果为 `False`，该字段将能够引用代理模型。默认为 `True`。这与 [`get_for_model()`](#django.contrib.contenttypes.models.ContentTypeManager.get_for_model) 的 `for_concrete_model` 参数一致。

> **主键类型兼容性**
>
> “object_id”字段不必与所关联模型上的主键字段类型相同，但它们的主键值必须能够通过该字段的 [`get_db_prep_value()`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.get_db_prep_value) 方法强制转换为与“object_id”字段相同的类型。
>
> 例如，如果你希望允许与主键字段为 [`IntegerField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.IntegerField) 或 [`CharField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.CharField) 的模型建立通用关系，可以对模型上的“object_id”字段使用 [`CharField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.CharField)，因为整数可以通过 [`get_db_prep_value()`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.get_db_prep_value) 强制转换为字符串。
>
> 为了获得最大的灵活性，你可以使用未定义最大长度的 [`TextField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.TextField)，但这可能会根据你的数据库后端带来显著的性能损失。
>
> 至于哪种字段类型最好，并没有放之四海而皆准的方案。你应该评估预期要指向的模型，并确定哪种方案对你的用例最有效。

> **序列化对 `ContentType` 对象的引用**
>
> 如果你正在从实现了通用关系的模型序列化数据（例如生成 [`fixtures`](../../../topics/testing/tools/index.md#django.test.TransactionTestCase.fixtures) 时），那么你很可能应该使用自然键来唯一标识相关的 [`ContentType`](#django.contrib.contenttypes.models.ContentType) 对象。更多信息请参见[自然键](../../../topics/serialization/index.md#topics-serialization-natural-keys)和 [`dumpdata --natural-foreign`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#cmdoption-dumpdata-natural-foreign)。

这将启用一个与普通 [`ForeignKey`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ForeignKey) 所用的 API 类似的 API；每个 `TaggedItem` 都会有一个 `content_object` 字段，返回它所关联的对象，你也可以给该字段赋值，或者在创建 `TaggedItem` 时使用它：

```pycon
>>> from django.contrib.auth.models import User
>>> guido = User.objects.get(username="Guido")
>>> t = TaggedItem(content_object=guido, tag="bdfl")
>>> t.save()
>>> t.content_object
<User: Guido>
```

如果关联的对象被删除，`content_type` 和 `object_id` 字段仍保持其原始值，而 `GenericForeignKey` 返回 `None`：

```pycon
>>> guido.delete()
>>> t.content_object  # returns None
```

由于 [`GenericForeignKey`](#django.contrib.contenttypes.fields.GenericForeignKey) 的实现方式，你无法通过数据库 API 直接对这类字段使用过滤器（例如 `filter()` 和 `exclude()`）。因为 [`GenericForeignKey`](#django.contrib.contenttypes.fields.GenericForeignKey) 不是普通的字段对象，所以下面这些示例*不会*工作：

```pycon
# This will fail
>>> TaggedItem.objects.filter(content_object=guido)
# This will also fail
>>> TaggedItem.objects.get(content_object=guido)
```

同样，[`GenericForeignKey`](#django.contrib.contenttypes.fields.GenericForeignKey) 也不会出现在 [`ModelForm`](../../../topics/forms/modelforms/index.md#django.forms.ModelForm) 中。

### 反向通用关系

**class GenericRelation[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/contenttypes/fields.py#L331)**

**related_query_name**

默认情况下，并不存在从所关联对象回到此对象的关系。设置 `related_query_name` 会创建从所关联对象回到此对象的关系。这允许从所关联的对象进行查询和过滤。

如果你知道自己最常使用哪些模型，还可以添加一个“反向”通用关系以启用额外的 API。例如：

```python
from django.contrib.contenttypes.fields import GenericRelation
from django.db import models

class Bookmark(models.Model):
    url = models.URLField()
    tags = GenericRelation(TaggedItem)
```

每个 `Bookmark` 实例都会有一个 `tags` 属性，可用于检索与其关联的 `TaggedItems`：

```pycon
>>> b = Bookmark(url="https://www.djangoproject.com/")
>>> b.save()
>>> t1 = TaggedItem(content_object=b, tag="django")
>>> t1.save()
>>> t2 = TaggedItem(content_object=b, tag="python")
>>> t2.save()
>>> b.tags.all()
<QuerySet [<TaggedItem: django>, <TaggedItem: python>]>
```

你还可以使用 `add()`、`create()` 或 `set()` 创建关系：

```pycon
>>> t3 = TaggedItem(tag="Web development")
>>> b.tags.add(t3, bulk=False)
>>> b.tags.create(tag="Web framework")
<TaggedItem: Web framework>
>>> b.tags.all()
<QuerySet [<TaggedItem: django>, <TaggedItem: python>, <TaggedItem: Web development>, <TaggedItem: Web framework>]>
>>> b.tags.set([t1, t3])
>>> b.tags.all()
<QuerySet [<TaggedItem: django>, <TaggedItem: Web development>]>
```

调用 `remove()` 会批量删除指定的模型对象：

```pycon
>>> b.tags.remove(t3)
>>> b.tags.all()
<QuerySet [<TaggedItem: django>]>
>>> TaggedItem.objects.all()
<QuerySet [<TaggedItem: django>]>
```

`clear()` 方法可用于批量删除某个实例的所有关联对象：

```pycon
>>> b.tags.clear()
>>> b.tags.all()
<QuerySet []>
>>> TaggedItem.objects.all()
<QuerySet []>
```

在设置了 `related_query_name` 的情况下定义 [`GenericRelation`](#django.contrib.contenttypes.fields.GenericRelation)，就允许从所关联的对象进行查询：

```python
tags = GenericRelation(TaggedItem, related_query_name="bookmark")
```

这使得可以从 `TaggedItem` 对 `Bookmark` 进行过滤、排序以及其他查询操作：

```pycon
>>> # Get all tags belonging to bookmarks containing `django` in the url
>>> TaggedItem.objects.filter(bookmark__url__contains="django")
<QuerySet [<TaggedItem: django>, <TaggedItem: python>]>
```

如果你不添加 `related_query_name`，也可以手动进行同样类型的查找：

```pycon
>>> bookmarks = Bookmark.objects.filter(url__contains="django")
>>> bookmark_type = ContentType.objects.get_for_model(Bookmark)
>>> TaggedItem.objects.filter(content_type__pk=bookmark_type.id, object_id__in=bookmarks)
<QuerySet [<TaggedItem: django>, <TaggedItem: python>]>
```

正如 [`GenericForeignKey`](#django.contrib.contenttypes.fields.GenericForeignKey) 接受内容类型字段和对象 ID 字段的名称作为参数一样，[`GenericRelation`](#django.contrib.contenttypes.fields.GenericRelation) 也是如此；如果拥有通用外键的模型对这些字段使用了非默认名称，你在为其设置 [`GenericRelation`](#django.contrib.contenttypes.fields.GenericRelation) 时必须传入这些字段的名称。例如，如果上面提到的 `TaggedItem` 模型使用名为 `content_type_fk` 和 `object_primary_key` 的字段来创建其通用外键，那么指回它的 [`GenericRelation`](#django.contrib.contenttypes.fields.GenericRelation) 需要这样定义：

```python
tags = GenericRelation(
    TaggedItem,
    content_type_field="content_type_fk",
    object_id_field="object_primary_key",
)
```

另请注意，如果你删除一个拥有 [`GenericRelation`](#django.contrib.contenttypes.fields.GenericRelation) 的对象，任何拥有指向它的 [`GenericForeignKey`](#django.contrib.contenttypes.fields.GenericForeignKey) 的对象也会被一并删除。在上面的示例中，这意味着如果删除了某个 `Bookmark` 对象，任何指向它的 `TaggedItem` 对象都会同时被删除。

与 [`ForeignKey`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ForeignKey) 不同，[`GenericForeignKey`](#django.contrib.contenttypes.fields.GenericForeignKey) 不接受 [`on_delete`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ForeignKey.on_delete) 参数来自定义此行为；如有需要，你可以通过不使用 [`GenericRelation`](#django.contrib.contenttypes.fields.GenericRelation) 来避免级联删除，也可以通过 [`pre_delete`](https://docs.djangoproject.com/en/6.1/ref/signals/#django.db.models.signals.pre_delete) 信号提供替代行为。

### 通用关系与聚合

[Django 的数据库聚合 API](../../../topics/db/aggregation/index.md) 可用于 [`GenericRelation`](#django.contrib.contenttypes.fields.GenericRelation)。例如，你可以查明所有书签共有多少个标签：

```pycon
>>> Bookmark.objects.aggregate(Count("tags"))
{'tags__count': 3}
```

### 表单中的通用关系

[`django.contrib.contenttypes.forms`](#module-django.contrib.contenttypes.forms) 模块提供：

- [`BaseGenericInlineFormSet`](#django.contrib.contenttypes.forms.BaseGenericInlineFormSet)
- 一个用于 [`GenericForeignKey`](#django.contrib.contenttypes.fields.GenericForeignKey) 的表单集工厂 [`generic_inlineformset_factory()`](#django.contrib.contenttypes.forms.generic_inlineformset_factory)。

**class BaseGenericInlineFormSet[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/contenttypes/forms.py#L7)**

**generic_inlineformset_factory(*model*, *form=ModelForm*, *formset=BaseGenericInlineFormSet*, *ct_field='content_type'*, *fk_field='object_id'*, *fields=None*, *exclude=None*, *extra=3*, *can_order=False*, *can_delete=True*, *max_num=None*, *formfield_callback=None*, *validate_max=False*, *for_concrete_model=True*, *min_num=None*, *validate_min=False*, *absolute_max=None*, *can_delete_extra=True*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/contenttypes/forms.py#L77)**

使用 [`modelformset_factory()`](https://docs.djangoproject.com/en/6.1/ref/forms/models/#django.forms.models.modelformset_factory) 返回一个 `GenericInlineFormSet`。

如果 `ct_field` 和 `fk_field` 与默认值 `content_type` 和 `object_id` 不同，你必须提供它们。其他参数与 [`modelformset_factory()`](https://docs.djangoproject.com/en/6.1/ref/forms/models/#django.forms.models.modelformset_factory) 和 [`inlineformset_factory()`](https://docs.djangoproject.com/en/6.1/ref/forms/models/#django.forms.models.inlineformset_factory) 中记录的参数类似。

`for_concrete_model` 参数对应于 `GenericForeignKey` 上的 [`for_concrete_model`](#django.contrib.contenttypes.fields.GenericForeignKey.for_concrete_model) 参数。

### 管理后台中的通用关系

[`django.contrib.contenttypes.admin`](#module-django.contrib.contenttypes.admin) 模块提供 [`GenericTabularInline`](#django.contrib.contenttypes.admin.GenericTabularInline) 和 [`GenericStackedInline`](#django.contrib.contenttypes.admin.GenericStackedInline)（[`GenericInlineModelAdmin`](#django.contrib.contenttypes.admin.GenericInlineModelAdmin) 的子类）

这些类和函数使通用关系可以在表单和管理后台中使用。更多信息请参见[模型表单集](../../../topics/forms/modelforms/index.md)和[管理后台](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#using-generic-relations-as-an-inline)文档。

**class GenericInlineModelAdmin[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/contenttypes/admin.py#L91)**

[`GenericInlineModelAdmin`](#django.contrib.contenttypes.admin.GenericInlineModelAdmin) 类继承 [`InlineModelAdmin`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.InlineModelAdmin) 类的所有属性。不过，它增加了几个自己的属性，用于处理通用关系：

**ct_field**

模型上 [`ContentType`](#django.contrib.contenttypes.models.ContentType) 外键字段的名称。默认为 `content_type`。

**ct_fk_field**

表示所关联对象 ID 的整数字段的名称。默认为 `object_id`。

**class GenericTabularInline[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/contenttypes/admin.py#L157)**

**class GenericStackedInline[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/contenttypes/admin.py#L153)**

[`GenericInlineModelAdmin`](#django.contrib.contenttypes.admin.GenericInlineModelAdmin) 的子类，分别采用堆叠式和表格式布局。

### `GenericPrefetch()`

**class GenericPrefetch(*lookup*, *querysets*, *to_attr=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/contenttypes/prefetch.py#L5)**

此查找与 `Prefetch()` 类似，只应应用于 `GenericForeignKey`。`querysets` 参数接受一个查询集列表，每个查询集对应不同的 [`ContentType`](#django.contrib.contenttypes.models.ContentType)。这对于结果集非同质的 `GenericForeignKey` 很有用。

```pycon
>>> from django.contrib.contenttypes.prefetch import GenericPrefetch
>>> bookmark = Bookmark.objects.create(url="https://www.djangoproject.com/")
>>> animal = Animal.objects.create(name="lion", weight=100)
>>> TaggedItem.objects.create(tag="great", content_object=bookmark)
>>> TaggedItem.objects.create(tag="awesome", content_object=animal)
>>> prefetch = GenericPrefetch(
...     "content_object", [Bookmark.objects.all(), Animal.objects.only("name")]
... )
>>> TaggedItem.objects.prefetch_related(prefetch).all()
<QuerySet [<TaggedItem: Great>, <TaggedItem: Awesome>]>
```
