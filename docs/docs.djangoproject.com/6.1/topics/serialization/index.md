---
source_url: https://docs.djangoproject.com/en/6.1/topics/serialization/
source_hash: sha256:dd027e62617685b70746e25b2ca54b3ebf84a7aac0fbaa312d9df9a59e490bc3
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 序列化 Django 对象

Django 的序列化框架提供了一种把 Django 模型“翻译”成其他格式的机制。通常这些其他格式是基于文本的，用于通过网络传输 Django 数据，但序列化器也可以处理任何格式（基于文本的或不是）。

> **另请参阅**
>
> 如果你只是想把表中的一些数据变成序列化形式，可以使用 [`dumpdata`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-dumpdata) 管理命令。

## 序列化数据

在最高层，你可以这样序列化数据：

```python
from django.core import serializers

data = serializers.serialize("json", SomeModel.objects.all())
```

`serialize` 函数的参数是要把数据序列化成的格式（见 [序列化格式](#id2)）以及要序列化的 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet)。（实际上，第二个参数可以是任何产出 Django 模型实例的迭代器，但它几乎总是 QuerySet。）

**django.core.serializers.get_serializer(*format*)**

你也可以直接使用序列化器对象：

```python
JSONSerializer = serializers.get_serializer("json")
json_serializer = JSONSerializer()
json_serializer.serialize(queryset)
data = json_serializer.getvalue()
```

如果你想直接把数据序列化到类文件对象（包括 [`HttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse)），这会很有用：

```python
with open("file.json", "w") as out:
    json_serializer.serialize(SomeModel.objects.all(), stream=out)
```

> **注意**
>
> 用未知的 [格式](#serialization-formats) 调用 [`get_serializer()`](#django.core.serializers.get_serializer) 会引发 `django.core.serializers.SerializerDoesNotExist` 异常。

### 字段子集

如果你只希望序列化字段的一个子集，可以给序列化器指定 `fields` 参数：

```python
from django.core import serializers

data = serializers.serialize("json", SomeModel.objects.all(), fields=["name", "size"])
```

在这个例子中，每个模型只有 `name` 和 `size` 属性会被序列化。主键总是作为结果输出中的 `pk` 元素被序列化；它永远不会出现在 `fields` 部分。

> **注意**
>
> 取决于你的模型，你可能会发现无法反序列化一个只序列化了其字段子集的模型。如果某个序列化对象没有指定模型所要求的所有字段，反序列化器就无法保存反序列化后的实例。

### 继承的模型

如果你有一个用 [抽象基类](../db/models/index.md#abstract-base-classes) 定义的模型，你不必为该模型的序列化做任何特殊处理。对你想序列化的对象（或多个对象）调用序列化器，输出将是该序列化对象的完整表示。

不过，如果你有一个使用 [多表继承](../db/models/index.md#multi-table-inheritance) 的模型，你还需要序列化该模型的所有基类。这是因为只有模型上本地定义的字段才会被序列化。例如，考虑以下模型：

```python
class Place(models.Model):
    name = models.CharField(max_length=50)

class Restaurant(Place):
    serves_hot_dogs = models.BooleanField(default=False)
```

如果你只序列化 Restaurant 模型：

```python
data = serializers.serialize("json", Restaurant.objects.all())
```

序列化输出中的字段将只包含 `serves_hot_dogs` 属性。基类的 `name` 属性会被忽略。

为了完整地序列化你的 `Restaurant` 实例，你还需要序列化 `Place` 模型：

```python
all_objects = [*Restaurant.objects.all(), *Place.objects.all()]
data = serializers.serialize("json", all_objects)
```

## 反序列化数据

反序列化数据与序列化非常相似：

```python
for obj in serializers.deserialize("json", data):
    do_something_with(obj)
```

如你所见，`deserialize` 函数接受与 `serialize` 相同的格式参数、一个字符串或数据流，并返回一个迭代器。

不过，这里稍显复杂。`deserialize` 迭代器返回的对象*不是*普通的 Django 对象。相反，它们是特殊的 `DeserializedObject` 实例，包装了一个已创建但未保存的对象及其任何相关的关系数据。

调用 `DeserializedObject.save()` 会把该对象保存到数据库。

> **注意**
>
> 如果序列化数据中的 `pk` 属性不存在或为 null，就会向数据库保存一个新实例。

这确保反序列化是一个非破坏性的操作，即使你序列化表示中的数据与数据库中当前的数据不匹配。通常，处理这些 `DeserializedObject` 实例的过程大致如下：

```python
for deserialized_object in serializers.deserialize("json", data):
    if object_should_be_saved(deserialized_object):
        deserialized_object.save()
```

换句话说，通常的用法是在保存之前检查反序列化后的对象，确认它们对于保存来说是“合适的”。如果你信任你的数据来源，也可以直接保存对象然后继续。

Django 对象本身可以通过 `deserialized_object.object` 查看。如果序列化数据中的字段在模型上不存在，除非把 `ignorenonexistent` 参数传为 `True`，否则会引发 `DeserializationError`：

```python
serializers.deserialize("json", data, ignorenonexistent=True)
```

## 序列化格式

Django 支持多种序列化格式，其中一些需要你安装第三方 Python 模块：

| 标识符 | 信息 |
|---|---|
| `xml` | 序列化为简单的 XML 方言并从其反序列化。 |
| `json` | 序列化为 [JSON](https://json.org/) 并从其反序列化。 |
| `jsonl` | 序列化为 [JSONL](https://jsonlines.org/) 并从其反序列化。 |
| `yaml` | 序列化为 YAML（YAML Ain’t a Markup Language）。该序列化器仅在安装了 [PyYAML](https://pyyaml.org/) 时可用。 |

### XML

基本的 XML 序列化格式看起来像这样：

```xml
<?xml version="1.0" encoding="utf-8"?>
<django-objects version="1.0">
    <object pk="123" model="sessions.session">
        <field type="DateTimeField" name="expire_date">2013-01-16T08:16:59.844560+00:00</field>
        <!-- ... -->
    </object>
</django-objects>
```

被序列化或反序列化的整个对象集合由一个 `<django-objects>` 标签表示，其中包含多个 `<object>` 元素。每个这样的对象有两个属性：“pk” 和 “model”，后者由应用名称（“sessions”）与模型的小写名称（“session”）用点分隔表示。

对象的每个字段均被序列化为一个 `<field>` 元素，带有 “type” 和 “name” 字段。元素的文本内容表示应存储的值。（如果该元素包含子标签，则引发 [`SuspiciousOperation`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.core.exceptions.SuspiciousOperation)。）

外键和其他关系字段的处理略有不同：

```xml
<object pk="27" model="auth.permission">
    <!-- ... -->
    <field to="contenttypes.contenttype" name="content_type" rel="ManyToOneRel">9</field>
    <!-- ... -->
</object>
```

在这个例子中，我们指定 PK 为 27 的 `auth.Permission` 对象有一个指向 PK 为 9 的 `contenttypes.ContentType` 实例的外键。

多对多关系是为绑定它们的模型导出的。例如，`auth.User` 模型与 `auth.Permission` 模型之间就有这样的关系：

```xml
<object pk="1" model="auth.user">
    <!-- ... -->
    <field to="auth.permission" name="user_permissions" rel="ManyToManyRel">
        <object pk="46"></object>
        <object pk="47"></object>
    </field>
</object>
```

这个例子把给定的用户与 PK 为 46 和 47 的权限模型关联起来。

> **控制字符**
>
> 如果要序列化的内容包含 XML 1.0 标准中不接受的控件字符，序列化会失败并引发 [`ValueError`](https://docs.python.org/3/builtins/exceptions.html#ValueError) 异常。另请阅读 W3C 关于 [HTML、XHTML、XML 与控制码](https://www.w3.org/International/questions/qa-controls) 的解释。

在 Django 6.1 中更改：

当发现非预期的嵌套标签时，会引发 [`SuspiciousOperation`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.core.exceptions.SuspiciousOperation)。

### JSON

沿用之前相同的示例数据，它会被序列化成如下 JSON：

```python
[
    {
        "pk": "4b678b301dfd8a4e0dad910de3ae245b",
        "model": "sessions.session",
        "fields": {
            "expire_date": "2013-01-16T08:16:59.844Z",
            # ...
        },
    }
]
```

这里的格式比 XML 稍微简单一些。整个集合只是被表示为一个数组，对象由具有三个属性的 JSON 对象表示：“pk”、“model” 和 “fields”。“fields” 又是一个对象，其属性名是各字段的名称，属性值是对应的值。

外键以被链接对象的 PK 作为属性值。多对多关系是为定义它们的模型序列化的，并表示为 PK 列表。

请注意，并非所有 Django 输出都能不加修改地传给 [`json`](https://docs.python.org/3/library/json.html#module-json)。例如，如果你要序列化的对象中有某些自定义类型，你就需要为它编写一个自定义 [`json`](https://docs.python.org/3/library/json.html#module-json) 编码器。像下面这样做就可以：

```python
from django.core.serializers.json import DjangoJSONEncoder

class LazyEncoder(DjangoJSONEncoder):
    def default(self, obj):
        if isinstance(obj, YourCustomType):
            return str(obj)
        return super().default(obj)
```

然后你就可以把 `cls=LazyEncoder` 传给 `serializers.serialize()` 函数：

```python
from django.core.serializers import serialize

serialize("json", SomeModel.objects.all(), cls=LazyEncoder)
```

另请注意，GeoDjango 提供了一个 [定制的 GeoJSON 序列化器](https://docs.djangoproject.com/en/6.1/ref/contrib/gis/serializers/)。

#### `DjangoJSONEncoder`

**class django.core.serializers.json.DjangoJSONEncoder**

JSON 序列化器使用 `DjangoJSONEncoder` 进行编码。它是 [`JSONEncoder`](https://docs.python.org/3/library/json.html#json.JSONEncoder) 的子类，额外处理以下类型：

**[`datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime)**

形如 `YYYY-MM-DDTHH:mm:ss.sssZ` 或 `YYYY-MM-DDTHH:mm:ss.sss+HH:MM` 的字符串，如 [ECMA-262](https://262.ecma-international.org/5.1/#sec-15.9.1.15) 中所定义。

**[`date`](https://docs.python.org/3/library/datetime.html#datetime.date)**

形如 `YYYY-MM-DD` 的字符串，如 [ECMA-262](https://262.ecma-international.org/5.1/#sec-15.9.1.15) 中所定义。

**[`time`](https://docs.python.org/3/library/datetime.html#datetime.time)**

形如 `HH:MM:ss.sss` 的字符串，如 [ECMA-262](https://262.ecma-international.org/5.1/#sec-15.9.1.15) 中所定义。

**[`timedelta`](https://docs.python.org/3/library/datetime.html#datetime.timedelta)**

表示一段时长的字符串，如 ISO-8601 中所定义。例如，`timedelta(days=1, hours=2, seconds=3.4)` 表示为 `'P1DT02H00M03.400000S'`。

**[`Decimal`](https://docs.python.org/3/library/decimal.html#decimal.Decimal)、`Promise`（`django.utils.functional.lazy()` 对象）、[`UUID`](https://docs.python.org/3/library/uuid.html#uuid.UUID)**

对象的字符串表示。

### JSONL

*JSONL* 代表 *JSON Lines*。使用这种格式时，对象以换行分隔，每一行包含一个有效的 JSON 对象。JSONL 序列化数据看起来像这样：

```python
{"pk": "4b678b301dfd8a4e0dad910de3ae245b", "model": "sessions.session", "fields": {...}}
{"pk": "88bea72c02274f3c9bf1cb2bb8cee4fc", "model": "sessions.session", "fields": {...}}
{"pk": "9cf0e26691b64147a67e2a9f06ad7a53", "model": "sessions.session", "fields": {...}}
```

JSONL 对于填充大型数据库可能很有用，因为数据可以逐行处理，而不是一次性全部加载到内存中。

### YAML

YAML 序列化看起来与 JSON 非常相似。对象列表被序列化为一系列映射，键为 “pk”、“model” 和 “fields”。每个字段又是一个映射，键是字段名称，值是对应的值：

```yaml
- model: sessions.session
  pk: 4b678b301dfd8a4e0dad910de3ae245b
  fields:
    expire_date: 2013-01-16 08:16:59.844560+00:00
```

引用字段同样由 PK 或 PK 序列表示。

### 自定义序列化格式

除了默认格式，你还可以创建自定义的序列化格式。

例如，我们来考虑一个 csv 序列化器和反序列化器。首先，定义一个 `Serializer` 和一个 `Deserializer` 类。它们可以覆盖现有的序列化格式类：

**path/to/custom_csv_serializer.py**

```python
 import csv

 from django.apps import apps
 from django.core import serializers
 from django.core.serializers.base import DeserializationError

 class Serializer(serializers.python.Serializer):
     def get_dump_object(self, obj):
         dumped_object = super().get_dump_object(obj)
         row = [dumped_object["model"], str(dumped_object["pk"])]
         row += [str(value) for value in dumped_object["fields"].values()]
         return ",".join(row), dumped_object["model"]

     def end_object(self, obj):
         dumped_object_str, model = self.get_dump_object(obj)
         if self.first:
             fields = [field.name for field in apps.get_model(model)._meta.fields]
             header = ",".join(fields)
             self.stream.write(f"model,{header}\n")
         self.stream.write(f"{dumped_object_str}\n")

     def getvalue(self):
         return super(serializers.python.Serializer, self).getvalue()

 class Deserializer(serializers.python.Deserializer):
     def __init__(self, stream_or_string, **options):
         if isinstance(stream_or_string, bytes):
             stream_or_string = stream_or_string.decode()
         if isinstance(stream_or_string, str):
             stream_or_string = stream_or_string.splitlines()
         try:
             objects = csv.DictReader(stream_or_string)
         except Exception as exc:
             raise DeserializationError() from exc
         super().__init__(objects, **options)

     def _handle_object(self, obj):
         try:
             model_fields = apps.get_model(obj["model"])._meta.fields
             obj["fields"] = {
                 field.name: obj[field.name]
                 for field in model_fields
                 if field.name in obj
             }
             yield from super()._handle_object(obj)
         except (GeneratorExit, DeserializationError):
             raise
         except Exception as exc:
             raise DeserializationError(f"Error deserializing object: {exc}") from exc
```

然后把包含序列化器定义的模块添加到你的 [`SERIALIZATION_MODULES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SERIALIZATION_MODULES) 设置中：

```python
SERIALIZATION_MODULES = {
    "csv": "path.to.custom_csv_serializer",
    "json": "django.core.serializers.json",
}
```

## 自然键

外键和多对多关系的默认序列化策略是序列化关系中对象主键的值。这种策略对大多数对象都适用，但在某些情况下可能带来困难。

考虑这样一个列表：其中的对象有一个外键指向 [`ContentType`](https://docs.djangoproject.com/en/6.1/ref/contrib/contenttypes/#django.contrib.contenttypes.models.ContentType)。如果你要序列化一个引用内容类型的对象，那么你首先需要有一种方式来引用那个内容类型。由于 `ContentType` 对象是由 Django 在数据库同步过程中自动创建的，给定内容类型的主键并不容易预测；它取决于 [`migrate`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-migrate) 是如何以及何时执行的。对于所有自动生成对象的模型都是如此，尤其包括 [`Permission`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.Permission)、[`Group`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.Group) 和 [`User`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User)。

> **警告**
>
> 你绝不应把自动生成的对象包含在 fixture 或其他序列化数据中。碰巧时，fixture 中的主键可能与数据库中的一致，加载 fixture 将不产生任何效果。而在更可能的不一致情况下，fixture 加载会失败并抛出 [`IntegrityError`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.db.IntegrityError)。

还有一个便利性的问题。整数 id 并不总是引用对象最方便的方式；有时，更自然的引用会更有帮助。

正是由于这些原因，Django 提供了*自然键*。自然键是一个值的元组，可以在不使用主键值的情况下唯一标识一个对象实例。

### 自然键的反序列化

考虑以下两个模型：

```python
from django.db import models

class Person(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)

    birthdate = models.DateField()

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["first_name", "last_name"],
                name="unique_first_last_name",
            ),
        ]

class Book(models.Model):
    name = models.CharField(max_length=100)
    author = models.ForeignKey(Person, on_delete=models.CASCADE)
```

通常，`Book` 的序列化数据会用一个整数来引用作者。例如在 JSON 中，一本书可能被序列化为：

```python
...
{"pk": 1, "model": "store.book", "fields": {"name": "Mostly Harmless", "author": 42}}
...
```

这并不是引用作者的一种特别自然的方式。它要求你知道作者的主键值；它还要求这个主键值是稳定且可预测的。

不过，如果我们给 Person 添加自然键处理，fixture 就变得人性化得多。要添加自然键处理，你为 Person 定义一个默认的 Manager，其中包含一个 `get_by_natural_key()` 方法。对于 Person 来说，一个不错的自然键可能是名和姓组成的对：

```python
from django.db import models

class PersonManager(models.Manager):
    def get_by_natural_key(self, first_name, last_name):
        return self.get(first_name=first_name, last_name=last_name)

class Person(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    birthdate = models.DateField()

    objects = PersonManager()

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["first_name", "last_name"],
                name="unique_first_last_name",
            ),
        ]
```

现在图书就可以用这个自然键来引用 `Person` 对象了：

```python
...
{
    "pk": 1,
    "model": "store.book",
    "fields": {"name": "Mostly Harmless", "author": ["Douglas", "Adams"]},
}
...
```

当你尝试加载这段序列化数据时，Django 会使用 `get_by_natural_key()` 方法把 `["Douglas", "Adams"]` 解析为某个实际 `Person` 对象的主键。

> **注意**
>
> 你用于自然键的任何字段都必须能够唯一标识一个对象。这通常意味着你的模型会为自然键中的这个或这些字段设置唯一性约束（要么在单个字段上 `unique=True`，要么在多个字段上使用 `UniqueConstraint` 或 `unique_together`）。不过，唯一性不需要在数据库层面强制。如果你确信一组字段在实践中是唯一的，你仍然可以用这些字段作为自然键。

对没有主键的对象进行反序列化时，总是会检查模型的管理器是否有 `get_by_natural_key()` 方法，如果有，就用它来填充反序列化对象的主键。

### 自然键的序列化

那么，如何让 Django 在序列化对象时输出自然键呢？首先，你需要添加另一个方法——这次是添加到模型本身：

```python
class Person(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    birthdate = models.DateField()

    objects = PersonManager()

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["first_name", "last_name"],
                name="unique_first_last_name",
            ),
        ]

    def natural_key(self):
        return (self.first_name, self.last_name)
```

该方法应始终返回一个自然键元组——在本例中是 `(first name, last name)`。然后，当你调用 `serializers.serialize()` 时，提供 `use_natural_foreign_keys=True` 或 `use_natural_primary_keys=True` 参数：

```pycon
>>> serializers.serialize(
...     "json",
...     [book1, book2],
...     indent=2,
...     use_natural_foreign_keys=True,
...     use_natural_primary_keys=True,
... )
```

当指定 `use_natural_foreign_keys=True` 时，Django 会使用 `natural_key()` 方法序列化任何指向定义了该方法的类型的对象的外键引用。

当指定 `use_natural_primary_keys=True` 时，Django 不会在该对象的序列化数据中提供主键，因为它可以在反序列化期间被计算出来：

```python
...
{
    "model": "store.person",
    "fields": {
        "first_name": "Douglas",
        "last_name": "Adams",
        "birth_date": "1952-03-11",
    },
}
...
```

当你需要把序列化数据加载到一个已有的数据库中，而无法保证序列化的主键值尚未被使用，并且不需要确保反序列化的对象保留相同的主键时，这可能很有用。

如果你使用 [`dumpdata`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-dumpdata) 生成序列化数据，请使用 [`dumpdata --natural-foreign`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#cmdoption-dumpdata-natural-foreign) 和 [`dumpdata --natural-primary`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#cmdoption-dumpdata-natural-primary) 命令行标志来生成自然键。

> **注意**
>
> 你不需要同时定义 `natural_key()` 和 `get_by_natural_key()`。如果你不希望 Django 在序列化期间输出自然键，但想保留加载自然键的能力，那么你可以选择不实现 `natural_key()` 方法。
>
> 反过来，如果（出于某种奇怪的原因）你希望 Django 在序列化期间输出自然键，但*不*能加载那些键值，那就不要定义 `get_by_natural_key()` 方法。

子类可以通过从 `natural_key()` 返回空元组（`()`）来选择退出自然键序列化。这会告诉序列化器回退到标准主键。

在 Django 6.1 中更改：

添加了对通过返回空元组来选择退出自然键序列化的支持。

### 自然键与前向引用

有时当你使用 [自然外键](#topics-serialization-natural-keys) 时，你需要反序列化的数据中某个对象有一个指向另一个尚未被反序列化的对象的外键。这被称为“前向引用”。

例如，假设你的 fixture 中有以下对象：

```python
...
{
    "model": "store.book",
    "fields": {"name": "Mostly Harmless", "author": ["Douglas", "Adams"]},
},
...
{"model": "store.person", "fields": {"first_name": "Douglas", "last_name": "Adams"}},
...
```

为了处理这种情况，你需要把 `handle_forward_references=True` 传给 `serializers.deserialize()`。这会在 `DeserializedObject` 实例上设置 `deferred_fields` 属性。你需要跟踪那些该属性不为 `None` 的 `DeserializedObject` 实例，并在稍后对它们调用 `save_deferred_fields()`。

典型的用法看起来像这样：

```python
objs_with_deferred_fields = []

for obj in serializers.deserialize("json", data, handle_forward_references=True):
    obj.save()
    if obj.deferred_fields is not None:
        objs_with_deferred_fields.append(obj)

for obj in objs_with_deferred_fields:
    obj.save_deferred_fields()
```

为使其生效，引用方模型上的 `ForeignKey` 必须设置 `null=True`。

### 序列化期间的依赖

通过注意 fixture 中对象的顺序，往往可以避免显式处理前向引用。

为帮助做到这一点，使用 [`dumpdata
--natural-foreign`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#cmdoption-dumpdata-natural-foreign) 选项的 [`dumpdata`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-dumpdata) 调用，会在序列化标准主键对象之前，先序列化任何带有 `natural_key()` 方法的模型。

不过，这可能并不总是足够。如果你的自然键引用了另一个对象（通过把指向另一个对象的外键或自然键作为自然键的一部分），那么你需要能够确保自然键所依赖的对象在序列化数据中出现于自然键需要它们之前。

要控制这个顺序，你可以在 `natural_key()` 方法上定义依赖。做法是在 `natural_key()` 方法本身上设置一个 `dependencies` 属性。

例如，我们给上面示例中的 `Book` 模型添加一个自然键：

```python
class Book(models.Model):
    name = models.CharField(max_length=100)
    author = models.ForeignKey(Person, on_delete=models.CASCADE)

    def natural_key(self):
        return (self.name,) + self.author.natural_key()
```

`Book` 的自然键是其名称与作者的组合。这意味着 `Person` 必须在 `Book` 之前被序列化。要定义这个依赖，我们额外加一行：

```python
def natural_key(self):
    return (self.name,) + self.author.natural_key()

natural_key.dependencies = ["example_app.person"]
```

这个定义确保所有 `Person` 对象都在任何 `Book` 对象之前被序列化。反过来，任何引用 `Book` 的对象都会在 `Person` 和 `Book` 都被序列化之后才被序列化。
