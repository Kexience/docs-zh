---
source_url: https://docs.djangoproject.com/en/6.1/howto/custom-model-fields/
source_hash: sha256:5926a441988c68f63b3afadb6bff5e0602ab96ad2b7dc89784186718449e3744
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 如何创建自定义模型字段

## 介绍

[模型参考](../../topics/db/models/index.md)文档说明了如何使用 Django 的标准字段类——[`CharField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.CharField)、[`DateField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.DateField) 等。许多情况下，这些类就足够用了。但有时 Django 版本无法满足你的确切需求，或者你想使用与 Django 自带字段完全不同的字段。

Django 内置的字段类型并未覆盖所有可能的数据库列类型——只覆盖了常见类型，例如 `VARCHAR` 和 `INTEGER`。对于更冷僻的列类型，例如地理多边形，甚至是用户创建的类型，例如 [PostgreSQL 自定义类型](https://www.postgresql.org/docs/current/sql-createtype.html)，你可以定义自己的 Django `Field` 子类。

另一种情况是，你可能有一个复杂的 Python 对象，它能以某种方式被序列化以适配标准的数据库列类型。这是 `Field` 子类能帮助你把自己的对象用于模型的又一个场景。

### 我们的示例对象

创建自定义字段需要留意一些细节。为了让内容更易理解，我们在本文档中始终使用同一个示例：包装一个 Python 对象，它表示一局[桥牌](https://en.wikipedia.org/wiki/Contract_bridge)中被发到某一家手里的牌。不必担心，你不需要会打桥牌就能跟上这个示例。你只需要知道 52 张牌被平均分给四位玩家，传统上称为*北*、*东*、*南*和*西*。我们的类大致如下：

```python
class Hand:
    """A hand of cards (bridge style)"""

    def __init__(self, north, east, south, west):
        # Input parameters are lists of cards ('Ah', '9s', etc.)
        self.north = north
        self.east = east
        self.south = south
        self.west = west

    # ... (other possibly useful methods omitted) ...
```

这是一个普通的 Python 类，没有任何 Django 特有的内容。我们希望能在模型中做这样的事情（我们假定模型上的 `hand` 属性是 `Hand` 的实例）：

```python
example = MyModel.objects.get(pk=1)
print(example.hand.north)

new_hand = Hand(north, east, south, west)
example.hand = new_hand
example.save()
```

我们在模型中给 `hand` 属性赋值以及从它读取值，就像任何其他 Python 类一样。诀窍在于告诉 Django 如何处理这类对象的保存与加载。

为了在模型中使用 `Hand` 类，我们**完全不必**修改这个类。这很理想，因为这意味着你可以轻松地为无法修改其源代码的已有类编写模型支持。

> **备注**
>
> 你可能只是想利用自定义的数据库列类型，并在模型中以标准 Python 类型（例如字符串或浮点数）处理数据。这种情况与我们的 `Hand` 示例类似，我们会在过程中指出任何差异。

## 背景理论

### 数据库存储

让我们从模型字段开始。细分来看，模型字段提供了一种方式，把普通的 Python 对象——字符串、布尔值、`datetime`，或像 `Hand` 这样更复杂的对象——与处理数据库时有用的格式相互转换。（这种格式对序列化也有用，但正如我们稍后会看到的，一旦你把数据库这一侧掌控好，那部分会更容易）。

模型中的字段必须以某种方式被转换，以适配已有的数据库列类型。不同的数据库提供不同的有效列类型集合，但规则仍然相同：这些就是你必须使用的类型。你想存储在数据库中的任何东西都必须能放进这些类型之一。

通常，你要么编写一个与特定数据库列类型匹配的 Django 字段，要么需要一种把数据转换为（比如说）字符串的方法。

对于我们的 `Hand` 示例，我们可以按预定顺序把所有牌拼接起来，把牌面数据转换成 104 个字符的字符串——比如先放所有*北*家的牌，然后依次是*东*、*南*和*西*的牌。这样 `Hand` 对象就能保存到数据库的文本或字符列中。

### 字段类做什么？

Django 的所有字段（在本文档中提到*字段*时，我们总是指模型字段，而不是[表单字段](https://docs.djangoproject.com/en/6.1/ref/forms/fields/)）都是 [`django.db.models.Field`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field) 的子类。Django 记录的关于字段的大部分信息对所有字段都是通用的——名称、帮助文本、唯一性等等。保存所有这些信息由 `Field` 处理。我们稍后会深入探讨 `Field` 能做什么的精确细节；现在只需说明：一切都继承自 `Field`，然后定制该类行为的关键部分。

重要的是要认识到，Django 字段类并不是存储在模型属性中的东西。模型属性包含普通的 Python 对象。你在模型中定义的字段类实际上在模型类创建时被存储在 `Meta` 类中（具体如何做到的细节在这里并不重要）。这是因为当你只是创建和修改属性时，并不需要字段类。相反，它们提供了在属性值与数据库中存储的内容或发送给[序列化器](../../topics/serialization/index.md)的内容之间进行转换的机制。

在创建你自己的自定义字段时请记住这一点。你编写的 Django `Field` 子类以各种方式提供在你的 Python 实例与数据库／序列化器值之间进行转换的机制（例如，存储一个值与在查找中使用一个值之间存在差异）。如果这听起来有点棘手，别担心——下面的示例会更清楚。只需记住，当你想要自定义字段时，通常最终会创建两个类：

- 第一个类是用户要操作的 Python 对象。他们会把它赋给模型属性，为显示目的从它读取，诸如此类。在我们的示例中这就是 `Hand` 类。
- 第二个类是 `Field` 子类。这个类知道如何在第一个类的永久存储形式与 Python 形式之间来回转换。

## 编写字段子类

在规划你的 [`Field`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field) 子类时，请先想一想你的新字段与哪个已有的 [`Field`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field) 类最相似。你能子类化一个已有的 Django 字段从而省下一些工作吗？如果不能，你应该子类化 [`Field`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field) 类，一切皆派生自它。

初始化新字段就是把针对你这种情况的参数与通用参数区分开，并把后者传给 [`Field`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field)（或你的父类）的 `__init__()` 方法。

在我们的示例中，我们把字段称为 `HandField`。（建议把你的 [`Field`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field) 子类命名为 `<Something>Field`，这样它很容易被识别为 [`Field`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field) 子类。）它的行为与任何已有字段都不同，所以我们直接子类化 [`Field`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field)：

```python
from django.db import models

class HandField(models.Field):
    description = "A hand of cards (bridge style)"

    def __init__(self, *args, **kwargs):
        kwargs["max_length"] = 104
        super().__init__(*args, **kwargs)
```

我们的 `HandField` 接受大多数标准字段选项（见下面的列表），但我们确保它具有固定长度，因为它只需要存放 52 张牌的值及其花色；总共 104 个字符。

> **备注**
>
> Django 的许多模型字段接受它们并不做任何处理的选项。例如，你可以同时把 [`editable`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.editable) 和 [`auto_now`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.DateField.auto_now) 传给 [`django.db.models.DateField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.DateField)，它会忽略 [`editable`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.editable) 参数（设置 [`auto_now`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.DateField.auto_now) 意味着 `editable=False`）。在这种情况下不会抛出错误。
>
> 这种行为简化了字段类，因为它们不需要检查不需要的选项。它们把所有选项传给父类，之后就不再使用。你的字段是对所选选项更严格，还是采用当前字段更宽松的行为，由你决定。

`Field.__init__()` 方法接受以下参数：

- [`verbose_name`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.verbose_name)
- `name`
- [`primary_key`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.primary_key)
- [`max_length`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.CharField.max_length)
- [`unique`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.unique)
- [`blank`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.blank)
- [`null`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.null)
- [`db_index`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.db_index)
- `rel`：用于关联字段（例如 [`ForeignKey`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ForeignKey)）。仅供高级用法。
- [`default`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.default)
- [`editable`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.editable)
- `serialize`：如果为 `False`，当模型被传给 Django 的[序列化器](../../topics/serialization/index.md)时该字段不会被序列化。默认为 `True`。
- [`unique_for_date`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.unique_for_date)
- [`unique_for_month`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.unique_for_month)
- [`unique_for_year`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.unique_for_year)
- [`choices`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.choices)
- [`help_text`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.help_text)
- [`db_column`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.db_column)
- [`db_tablespace`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.db_tablespace)：仅用于创建索引，前提是后端支持[表空间](../../topics/db/tablespaces/index.md)。通常可以忽略此选项。
- [`auto_created`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.auto_created)：如果字段是自动创建的（例如模型继承所用的 [`OneToOneField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.OneToOneField)），则为 `True`。仅供高级用法。

上面列表中没有解释的所有选项，其含义与普通 Django 字段相同。请参阅[字段文档](https://docs.djangoproject.com/en/6.1/ref/models/fields/)获取示例和细节。

### 字段反构造

与编写 `__init__()` 方法相对应的是编写 [`deconstruct()`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.deconstruct) 方法。它在[模型迁移](../../topics/migrations/index.md)期间使用，用来告诉 Django 如何取你的新字段实例并把它简化为可序列化的形式——具体来说，就是要把哪些参数传给 `__init__()` 才能重建它。

如果你没有在所继承的字段之上添加任何额外选项，那么就不需要编写新的 `deconstruct()` 方法。但如果你改变了传给 `__init__()` 的参数（就像我们在 `HandField` 中所做的那样），就需要补充传入的值。

`deconstruct()` 返回一个包含四项的元组：字段的属性名、字段类的完整导入路径、位置参数（作为列表）和关键字参数（作为字典）。注意这与[自定义类](../../topics/migrations/index.md#custom-deconstruct-method)的 `deconstruct()` 方法不同，后者返回包含三项的元组。

作为自定义字段的作者，你不需要关心前两个值；基类 `Field` 拥有计算字段属性名和导入路径的全部代码。不过你确实需要关心位置参数和关键字参数，因为这些很可能就是你在改变的东西。

例如，在我们的 `HandField` 类中，我们总是在 `__init__()` 中强制设置 max_length。基类 `Field` 上的 `deconstruct()` 方法会看到这一点并尝试把它放进关键字参数中返回；因此，为了提高可读性，我们可以把它从关键字参数中去掉：

```python
from django.db import models

class HandField(models.Field):
    def __init__(self, *args, **kwargs):
        kwargs["max_length"] = 104
        super().__init__(*args, **kwargs)

    def deconstruct(self):
        name, path, args, kwargs = super().deconstruct()
        del kwargs["max_length"]
        return name, path, args, kwargs
```

如果你添加了新的关键字参数，你需要在 `deconstruct()` 中编写代码，自己把它的值放进 `kwargs`。当重建字段状态并不需要该值时，你也应该把它从 `kwargs` 中省略，例如在使用默认值时：

```python
from django.db import models

class CommaSepField(models.Field):
    "Implements comma-separated storage of lists"

    def __init__(self, separator=",", *args, **kwargs):
        self.separator = separator
        super().__init__(*args, **kwargs)

    def deconstruct(self):
        name, path, args, kwargs = super().deconstruct()
        # Only include kwarg if it's not the default
        if self.separator != ",":
            kwargs["separator"] = self.separator
        return name, path, args, kwargs
```

更复杂的示例超出了本文档的范围，但请记住——对于你的 Field 实例的任何配置，`deconstruct()` 都必须返回能够传给 `__init__` 以重建该状态的参数。

如果在 `Field` 超类中为参数设置了新的默认值，请格外小心；你要确保它们总是被包含，而不是在取旧默认值时消失。

此外，尽量避免把值作为位置参数返回；在可能的情况下，把值作为关键字参数返回以获得最大的未来兼容性。如果你改变事物名称的频率高于它们在构造函数参数列表中位置的频率，你可能会更偏好位置参数，但要记住，人们会在相当长的时间内（可能是数年）从序列化版本重建你的字段，这取决于你的迁移存在多久。

你可以查看包含该字段的迁移来了解反构造的结果，也可以在单元测试中通过反构造并重建字段来测试反构造：

```python
name, path, args, kwargs = my_field_instance.deconstruct()
new_instance = MyField(*args, **kwargs)
self.assertEqual(my_field_instance.some_attribute, new_instance.some_attribute)
```

### 不影响数据库列定义的字段属性

你可以覆盖 `Field.non_db_attrs` 来自定义字段中不影响列定义的属性。它在模型迁移期间用于检测无实际操作的 `AlterField` 操作。

例如：

```python
class CommaSepField(models.Field):
    @property
    def non_db_attrs(self):
        return super().non_db_attrs + ("separator",)
```

### 更改自定义字段的基类

你不能更改自定义字段的基类，因为 Django 不会检测到这种变化并为其生成迁移。例如，如果你开始于：

```python
class CustomCharField(models.CharField): ...
```

然后决定改用 `TextField`，你不能像这样改变子类：

```python
class CustomCharField(models.TextField): ...
```

相反，你必须创建一个新的自定义字段类，并更新你的模型以引用它：

```python
class CustomCharField(models.CharField): ...

class CustomTextField(models.TextField): ...
```

正如[移除字段](../../topics/migrations/index.md#migrations-removing-model-fields)中所讨论的，只要还有引用原始 `CustomCharField` 类的迁移，你就必须保留该类。

### 为自定义字段编写文档

一如既往，你应该为你的字段类型编写文档，以便用户知道它是什么。除了为它提供 docstring（这对开发者有用）之外，你还可以通过 [django.contrib.admindocs](../../ref/contrib/admin/admindocs/index.md) 应用让管理后台的用户看到该字段类型的简短描述。为此，请在你的自定义字段的 [`description`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.description) 类属性中提供描述性文本。在上面的示例中，`admindocs` 应用为 `HandField` 显示的描述将是“A hand of cards (bridge style)”。

在 [`django.contrib.admindocs`](../../ref/contrib/admin/admindocs/index.md#module-django.contrib.admindocs) 的显示中，字段描述会与 `field.__dict__` 进行插值，这使描述能够包含字段的参数。例如，[`CharField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.CharField) 的描述是：

```python
description = _("String (up to %(max_length)s)")
```

### 有用的方法

创建好你的 [`Field`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field) 子类之后，你可能需要考虑覆盖一些标准方法，具体取决于你的字段行为。下面的方法列表大致按重要性递减排列，所以从最上面开始。

#### 自定义数据库类型

假设你创建了一个名为 `mytype` 的 PostgreSQL 自定义类型。你可以子类化 `Field` 并实现 [`db_type()`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.db_type) 方法，如下所示：

```python
from django.db import models

class MytypeField(models.Field):
    def db_type(self, connection):
        return "mytype"
```

有了 `MytypeField` 之后，你可以在任何模型中使用它，就像任何其他 `Field` 类型一样：

```python
class Person(models.Model):
    name = models.CharField(max_length=80)
    something_else = MytypeField()
```

如果你的目标是构建一个与数据库无关的应用，你应当考虑数据库列类型的差异。例如，PostgreSQL 中的日期／时间列类型称为 `timestamp`，而 MySQL 中同样的列称为 `datetime`。你可以在 [`db_type()`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.db_type) 方法中检查 `connection.vendor` 属性来处理这一点。目前内置的厂商名是：`sqlite`、`postgresql`、`mysql` 和 `oracle`。

例如：

```python
class MyDateField(models.Field):
    def db_type(self, connection):
        if connection.vendor == "mysql":
            return "datetime"
        else:
            return "timestamp"
```

当框架为你的应用构造 `CREATE TABLE` 语句时——也就是你首次创建表时——Django 会调用 [`db_type()`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.db_type) 和 [`rel_db_type()`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.rel_db_type) 方法。在构造包含该模型字段的 `WHERE` 子句时也会调用这些方法——也就是当你使用 `get()`、`filter()` 和 `exclude()` 等 QuerySet 方法检索数据并以该模型字段作为参数时。

有些数据库列类型接受参数，例如 `CHAR(25)`，其中参数 `25` 表示最大列长度。在这种情况下，如果在模型中指定该参数，而不是在 `db_type()` 方法中硬编码，会更加灵活。例如，这里展示的 `CharMaxlength25Field` 就没有太大意义：

```python
# This is a silly example of hardcoded parameters.
class CharMaxlength25Field(models.Field):
    def db_type(self, connection):
        return "char(25)"

# In the model:
class MyModel(models.Model):
    # ...
    my_field = CharMaxlength25Field()
```

更好的做法是让参数可以在运行时指定——即在实例化该类时指定。为此，实现 `Field.__init__()`，如下所示：

```python
# This is a much more flexible example.
class BetterCharField(models.Field):
    def __init__(self, max_length, *args, **kwargs):
        self.max_length = max_length
        super().__init__(*args, **kwargs)

    def db_type(self, connection):
        return "char(%s)" % self.max_length

# In the model:
class MyModel(models.Model):
    # ...
    my_field = BetterCharField(25)
```

最后，如果你的列需要真正复杂的 SQL 设置，请从 [`db_type()`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.db_type) 返回 `None`。这会让 Django 的 SQL 创建代码跳过该字段。之后你就需要以其他方式负责在正确的表中创建该列，但这给了你一种告诉 Django 让开的方式。

[`rel_db_type()`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.rel_db_type) 方法由诸如 `ForeignKey` 和 `OneToOneField` 这类指向另一个字段的字段调用，用以确定它们的数据库列数据类型。例如，如果你有一个 `UnsignedAutoField`，那么指向该字段的外键也需要使用相同的数据类型：

```python
# MySQL unsigned integer (range 0 to 4294967295).
class UnsignedAutoField(models.AutoField):
    def db_type(self, connection):
        return "integer UNSIGNED AUTO_INCREMENT"

    def rel_db_type(self, connection):
        return "integer UNSIGNED"
```

#### 把值转换为 Python 对象

如果你的自定义 [`Field`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field) 类处理的数据结构比字符串、日期、整数或浮点数更复杂，那么你可能需要覆盖 [`from_db_value()`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.from_db_value) 和 [`to_python()`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.to_python)。

如果字段子类提供了 `from_db_value()`，那么在所有从数据库加载数据的情况下都会调用它，包括聚合和 [`values()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.values) 调用中。

`to_python()` 由反序列化调用，以及在表单中使用的 [`clean()`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model.clean) 方法期间调用。

作为一般规则，`to_python()` 应当优雅地处理以下任何参数：

- 正确类型的实例（例如我们持续示例中的 `Hand`）。
- 字符串
- `None`（如果该字段允许 `null=True`）

在我们的 `HandField` 类中，我们把数据存储为数据库中的 `VARCHAR` 字段，因此我们应能在 `from_db_value()` 中处理字符串和 `None`。在 `to_python()` 中，我们还需要处理 `Hand` 实例：

```python
import re

from django.core.exceptions import ValidationError
from django.db import models
from django.utils.translation import gettext_lazy as _

def parse_hand(hand_string):
    """Takes a string of cards and splits into a full hand."""
    p1 = re.compile(".{26}")
    p2 = re.compile("..")
    args = [p2.findall(x) for x in p1.findall(hand_string)]
    if len(args) != 4:
        raise ValidationError(_("Invalid input for a Hand instance"))
    return Hand(*args)

class HandField(models.Field):
    # ...

    def from_db_value(self, value, expression, connection):
        if value is None:
            return value
        return parse_hand(value)

    def to_python(self, value):
        if isinstance(value, Hand):
            return value

        if value is None:
            return value

        return parse_hand(value)
```

注意我们总是从这些方法返回 `Hand` 实例。这就是我们希望存储在模型属性中的 Python 对象类型。

对于 `to_python()`，如果值转换过程中出了任何问题，你应该抛出 [`ValidationError`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.core.exceptions.ValidationError) 异常。

#### 把 Python 对象转换为查询值

由于使用数据库需要双向转换，如果你覆盖了 [`from_db_value()`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.from_db_value)，你也必须覆盖 [`get_prep_value()`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.get_prep_value)，以便把 Python 对象转换回查询值。

例如：

```python
class HandField(models.Field):
    # ...

    def get_prep_value(self, value):
        return "".join(
            ["".join(l) for l in (value.north, value.east, value.south, value.west)]
        )
```

> **警告**
>
> 如果你的自定义字段对 MySQL 使用 `CHAR`、`VARCHAR` 或 `TEXT` 类型，你必须确保 [`get_prep_value()`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.get_prep_value) 始终返回字符串类型。当对这类类型执行查询而提供的值是整数时，MySQL 会执行灵活且出乎意料的匹配，这可能导致查询结果中包含意料之外的对象。如果你总是从 [`get_prep_value()`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.get_prep_value) 返回字符串类型，就不会出现这个问题。

#### 把查询值转换为数据库值

有些数据类型（例如日期）在被数据库后端使用之前需要采用特定格式。[`get_db_prep_value()`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.get_db_prep_value) 就是应该进行这些转换的方法。将用于查询的特定连接会作为 `connection` 参数传入。这使你在需要时可以使用特定于后端的转换逻辑。

例如，Django 为其 [`BinaryField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.BinaryField) 使用以下方法：

```python
def get_db_prep_value(self, value, connection, prepared=False):
    value = super().get_db_prep_value(value, connection, prepared)
    if value is not None:
        return connection.Database.Binary(value)
    return value
```

如果你的自定义字段在保存时需要与普通查询参数不同的特殊转换，你可以覆盖 [`get_db_prep_save()`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.get_db_prep_save)。

#### 在保存前预处理值

如果你想在保存前立即对值进行预处理，可以使用 [`pre_save()`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.pre_save)。例如，Django 的 [`DateTimeField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.DateTimeField) 使用该方法在 [`auto_now`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.DateField.auto_now) 或 [`auto_now_add`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.DateField.auto_now_add) 的情况下正确设置属性。

如果你确实覆盖了此方法，则必须在最后返回该属性的值。如果你对值做了任何修改，还应更新模型的属性，以便持有该模型引用的代码始终能看到正确的值。

#### 为模型字段指定表单字段

要自定义 [`ModelForm`](../../topics/forms/modelforms/index.md#django.forms.ModelForm) 使用的表单字段，你可以覆盖 [`formfield()`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.formfield)。

表单字段类可以通过 `form_class` 和 `choices_form_class` 参数指定；如果字段指定了 choices，则使用后者，否则使用前者。如果未提供这些参数，将使用 [`CharField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.CharField) 或 [`TypedChoiceField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.TypedChoiceField)。

整个 `kwargs` 字典会直接传给表单字段的 `__init__()` 方法。通常，你只需要为 `form_class`（可能还有 `choices_form_class`）参数设置一个好的默认值，然后把进一步的处理委托给父类。这可能需要你编写自定义表单字段（甚至表单控件）。相关信息请参阅[表单文档](../../topics/forms/index.md)。

如果你希望把该字段从 [`ModelForm`](../../topics/forms/modelforms/index.md#django.forms.ModelForm) 中排除，可以覆盖 [`formfield()`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.formfield) 方法使其返回 `None`。

继续我们的示例，我们可以把 [`formfield()`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.formfield) 方法编写为：

```python
class HandField(models.Field):
    # ...

    def formfield(self, **kwargs):
        # Exclude the field from the ModelForm when some condition is met.
        some_condition = kwargs.get("some_condition", False)
        if some_condition:
            return None

        # Set up some defaults while letting the caller override them.
        defaults = {"form_class": MyFormField}
        defaults.update(kwargs)
        return super().formfield(**defaults)
```

这假定我们已导入一个 `MyFormField` 字段类（它有自己的默认控件）。本文档不涵盖编写自定义表单字段的细节。

#### 模拟内置字段类型

如果你已经创建了 [`db_type()`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.db_type) 方法，就不需要担心 [`get_internal_type()`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.get_internal_type)——它不会被大量使用。不过，有时你的数据库存储类型与某个其他字段相似，那么你可以利用那个字段的逻辑来创建正确的列。

例如：

```python
class HandField(models.Field):
    # ...

    def get_internal_type(self):
        return "CharField"
```

无论我们使用哪个数据库后端，这都意味着 [`migrate`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-migrate) 和其他 SQL 命令都会创建正确的列类型来存储字符串。

如果 [`get_internal_type()`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.get_internal_type) 返回的字符串对于你使用的数据库后端来说不为 Django 所知——也就是说，它没有出现在 `django.db.backends.<db_name>.base.DatabaseWrapper.data_types` 中——该字符串仍会被序列化器使用，但默认的 [`db_type()`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.db_type) 方法会返回 `None`。关于这可能有什么用的原因，请参阅 [`db_type()`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.db_type) 的文档。如果你以后要在 Django 之外的某个其他位置使用序列化器输出，把描述性字符串作为字段类型提供给序列化器是个有用的主意。

#### 为序列化转换字段数据

要自定义序列化器如何序列化值，你可以覆盖 [`value_to_string()`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.value_to_string)。使用 [`value_from_object()`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.value_from_object) 是在序列化之前获取字段值的最佳方式。例如，由于 `HandField` 本来就用字符串存储数据，我们可以复用一些已有的转换代码：

```python
class HandField(models.Field):
    # ...

    def value_to_string(self, obj):
        value = self.value_from_object(obj)
        return self.get_prep_value(value)
```

### 一些通用建议

编写自定义字段可能是个棘手的过程，特别是当你要在 Python 类型与数据库及序列化格式之间进行复杂转换时。以下是几条让事情更顺利的建议：

1. 看一下现有的 Django 字段（位于 [django/db/models/fields/__init__.py](https://github.com/django/django/blob/main/django/db/models/fields/__init__.py)）寻找灵感。尝试找到一个与你想要的东西相似的字段并稍作扩展，而不是从零开始创建一个全新的字段。
2. 在你包装为字段的类上放置 `__str__()` 方法。字段代码在许多地方默认会对值调用 `str()`。（在本文档的示例中，`value` 会是 `Hand` 实例，而不是 `HandField`）。所以如果你的 `__str__()` 方法能自动转换为你的 Python 对象的字符串形式，你就能省下大量工作。

## 编写 `FileField` 子类

除上述方法外，处理文件的字段还有一些必须考虑的其他特殊要求。`FileField` 提供的大部分机制（例如控制数据库存储与检索）可以保持不变，让子类去应对支持特定类型文件的挑战。

Django 提供了一个 `File` 类，它被用作文件内容及操作的代理。可以子类化它来自定义文件的访问方式以及可用的方法。它位于 `django.db.models.fields.files`，其默认行为在[文件文档](https://docs.djangoproject.com/en/6.1/ref/files/file/)中有说明。

创建好 `File` 的子类后，必须告诉新的 `FileField` 子类使用它。为此，把新的 `File` 子类赋给 `FileField` 子类的特殊 `attr_class` 属性。

### 几点建议

除上述细节之外，还有几条准则可以极大提升字段代码的效率与可读性。

1. Django 自己的 `ImageField` 的源码（位于 [django/db/models/fields/files.py](https://github.com/django/django/blob/main/django/db/models/fields/files.py)）是如何子类化 `FileField` 以支持特定类型文件的绝佳示例，因为它融合了上面描述的所有技巧。
2. 尽可能缓存文件属性。由于文件可能存储在远程存储系统中，检索它们可能需要花费额外的时间甚至金钱，而这并不总是必要的。一旦检索到文件以获取其内容的某些数据，就尽可能多地缓存这些数据，以减少后续请求该信息时必须重复检索文件的次数。
