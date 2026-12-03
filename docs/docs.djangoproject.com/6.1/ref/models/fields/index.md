---
source_url: https://docs.djangoproject.com/en/6.1/ref/models/fields/
source_hash: sha256:ec6d478a1d55568179817777c2614075a9ff800d5a03e280e2ef6dd16ec312b9
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 模型字段参考

本文档包含 [`Field`](#django.db.models.Field) 的全部 API 参考，包括 Django 提供的[字段选项](#field-options)和[字段类型](#field-types)。

> **备注**
>
> 字段定义在 [`django.db.models.fields`](#module-django.db.models.fields) 中，但为了方便，它们会被导入到 [`django.db.models`](../../../topics/db/models/index.md#module-django.db.models) 中。标准约定是使用 `from django.db import models`，并将字段称为 `models.<Foo>Field`。

## 字段选项

以下参数适用于所有字段类型。所有参数都是可选的。

### `null`

**Field.null**

如果为 `True`，Django 会将空值以 `NULL` 存储在数据库中。默认为 `False`。

避免在基于字符串的字段（如 [`CharField`](#django.db.models.CharField) 和 [`TextField`](#django.db.models.TextField)）上使用 [`null`](#django.db.models.Field.null)。Django 的约定是对基于字符串的字段使用空字符串（而不是 `NULL`）作为“无数据”状态。如果基于字符串的字段设置了 `null=False`，仍然可以保存空字符串来表示“无数据”。如果基于字符串的字段设置了 `null=True`，那意味着它有“无数据”的两种可能取值：`NULL` 和空字符串。在大多数情况下，为“无数据”保留两种可能取值是多余的。一个例外是 [`CharField`](#django.db.models.CharField) 同时设置了 `unique=True` 和 `blank=True` 的情况。在这种情况下，需要 `null=True`，以避免在保存多个空白值的对象时出现唯一约束冲突。

对于基于字符串和非基于字符串的字段，如果你希望在表单中允许空值，还需要设置 `blank=True`，因为 [`null`](#django.db.models.Field.null) 参数只影响数据库存储（参见 [`blank`](#django.db.models.Field.blank)）。

> **备注**
>
> 使用 Oracle 数据库后端时，无论该属性如何设置，都会存储值 `NULL` 来表示空字符串。

### `blank`

**Field.blank**

如果为 `True`，该字段允许为空白。默认为 `False`。

请注意，这与 [`null`](#django.db.models.Field.null) 不同。[`null`](#django.db.models.Field.null) 纯粹与数据库相关，而 [`blank`](#django.db.models.Field.blank) 与验证相关。如果字段设置了 `blank=True`，表单验证将允许输入空值。如果字段设置了 `blank=False`，则该字段为必填。

> **提供缺失的值**
>
> `blank=True` 可以与设置了 `null=False` 的字段一起使用，但这需要在模型上实现 [`clean()`](../instances/index.md#django.db.models.Model.clean)，以便以编程方式提供任何缺失的值。

### `choices`

**Field.choices[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L588)**

一个按下面所述格式的映射或可迭代对象，用作该字段的选项。如果给出了选项，它们会由[模型验证](../instances/index.md#validating-objects)强制实施，并且默认表单部件将是带有这些选项的下拉框，而不是标准文本字段。

如果给出的是映射，则键元素是要设置到模型上的实际值，第二个元素是人类可读名称。例如：

```python
YEAR_IN_SCHOOL_CHOICES = {
    "FR": "Freshman",
    "SO": "Sophomore",
    "JR": "Junior",
    "SR": "Senior",
    "GR": "Graduate",
}
```

你也可以传入一个[序列](https://docs.python.org/3/glossary.html#term-sequence)，它本身由恰好包含两项的可迭代对象组成（例如 `[(A1, B1), (A2, B2), …]`）。每个元组的第一个元素是要设置到模型上的实际值，第二个元素是人类可读名称。例如：

```python
YEAR_IN_SCHOOL_CHOICES = [
    ("FR", "Freshman"),
    ("SO", "Sophomore"),
    ("JR", "Junior"),
    ("SR", "Senior"),
    ("GR", "Graduate"),
]
```

`choices` 也可以定义为不带参数并返回上述任一格式的可调用对象。例如：

```python
def get_currencies():
    return {i: i for i in settings.CURRENCIES}

class Expense(models.Model):
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    currency = models.CharField(max_length=3, choices=get_currencies)
```

为 `choices` 传入可调用对象在如下情况下特别方便，例如，当选项是：

- I/O 密集型操作的结果（可能可以被缓存），例如查询同一数据库或外部数据库中的表，或从静态文件访问选项。
- 一个基本稳定但可能随时间或随项目而变化的列表。这一类例子包括使用提供众所周知值清单的第三方应用，如货币、国家、语言、时区等。

一般来说，最好在模型类内部定义选项，并为每个值定义名称恰当的常量：

```python
from django.db import models

class Student(models.Model):
    FRESHMAN = "FR"
    SOPHOMORE = "SO"
    JUNIOR = "JR"
    SENIOR = "SR"
    GRADUATE = "GR"
    YEAR_IN_SCHOOL_CHOICES = {
        FRESHMAN: "Freshman",
        SOPHOMORE: "Sophomore",
        JUNIOR: "Junior",
        SENIOR: "Senior",
        GRADUATE: "Graduate",
    }
    year_in_school = models.CharField(
        max_length=2,
        choices=YEAR_IN_SCHOOL_CHOICES,
        default=FRESHMAN,
    )

    def is_upperclass(self):
        return self.year_in_school in {self.JUNIOR, self.SENIOR}
```

尽管你可以在模型类之外定义选项列表然后引用它，但在模型类内部为每个选项定义选项和名称，能让所有这些信息都保留在使用它的类中，并有助于引用这些选项（例如，`Student.SOPHOMORE` 在任何已导入 `Student` 模型的地方都能使用）。

你也可以把可用选项收集到命名的组中，以便于组织管理：

```python
MEDIA_CHOICES = {
    "Audio": {
        "vinyl": "Vinyl",
        "cd": "CD",
    },
    "Video": {
        "vhs": "VHS Tape",
        "dvd": "DVD",
    },
    "unknown": "Unknown",
}
```

映射的键是要应用到组上的名称，值是组内的选项，由字段值和选项的人类可读名称组成。分组选项可以与未分组选项组合在同一个映射中（如本例中的 `"unknown"` 选项）。

你也可以使用序列，例如由 2 元组组成的列表：

```python
MEDIA_CHOICES = [
    (
        "Audio",
        (
            ("vinyl", "Vinyl"),
            ("cd", "CD"),
        ),
    ),
    (
        "Video",
        (
            ("vhs", "VHS Tape"),
            ("dvd", "DVD"),
        ),
    ),
    ("unknown", "Unknown"),
]
```

请注意，选项可以是任何序列对象——不一定是列表或元组。这让你可以动态构造选项。但如果你发现自己在通过取巧的方式让 [`choices`](#django.db.models.Field.choices) 变成动态的，那你大概更适合使用带 [`ForeignKey`](#django.db.models.ForeignKey) 的正式数据库表。[`choices`](#django.db.models.Field.choices) 是为那些即使会变也变化不大的静态数据准备的。

> **备注**
>
> 每次 `choices` 的顺序发生变化时，都会创建一个新的迁移。

对于每个设置了 [`choices`](#django.db.models.Field.choices) 的模型字段，Django 会把选项规范化为一个 2 元组列表，并添加一个方法来获取字段当前值对应的人类可读名称。参见数据库 API 文档中的 [`get_FOO_display()`](../instances/index.md#django.db.models.Model.get_FOO_display)。

除非字段上设置了 [`blank=False`](#django.db.models.Field.blank) 并同时设置了 [`default`](#django.db.models.Field.default)，否则下拉框会渲染一个包含 `"- Select an option -"` 的标签。要覆盖此行为，可向 `choices` 添加一个包含 `None` 的元组；例如 `(None, 'Your String For Display')`。或者，在合理的情况下，你可以用空字符串代替 `None`——例如在 [`CharField`](#django.db.models.CharField) 上。

Django 6.1 中变更：

默认空白标签从 `"---------"` 改为 `"- Select an option -"`。

#### 枚举类型

此外，Django 还提供了一些枚举类型，你可以通过子类化它们来以简洁的方式定义选项：

```python
from django.utils.translation import gettext_lazy as _

class Student(models.Model):
    class YearInSchool(models.TextChoices):
        FRESHMAN = "FR", _("Freshman")
        SOPHOMORE = "SO", _("Sophomore")
        JUNIOR = "JR", _("Junior")
        SENIOR = "SR", _("Senior")
        GRADUATE = "GR", _("Graduate")

    year_in_school = models.CharField(
        max_length=2,
        choices=YearInSchool,
        default=YearInSchool.FRESHMAN,
    )

    def is_upperclass(self):
        return self.year_in_school in {
            self.YearInSchool.JUNIOR,
            self.YearInSchool.SENIOR,
        }
```

它们的工作方式类似于 Python 标准库中的 [`enum`](https://docs.python.org/3/library/enum.html#module-enum)，但做了一些修改：

- 枚举成员值是一个参数元组，用于构造具体的数据类型。Django 支持在此元组末尾添加一个额外的字符串值，用作人类可读名称，即 `label`。`label` 可以是惰性可翻译字符串。因此，在大多数情况下，成员值将是一个 `(value, label)` 2 元组。关于使用更复杂数据类型的[子类化选项示例](#field-choices-enum-subclassing)，见下文。如果没有提供元组，或者最后一项不是（惰性）字符串，则 `label` 会根据成员名称[自动生成](#field-choices-enum-auto-label)。
- 在值上添加了一个 `.label` 属性，用于返回人类可读名称。
- 枚举类上添加了若干自定义属性——`.choices`、`.labels`、`.values` 和 `.names`——以便更容易地访问枚举这些分离部分构成的列表。

  > **警告**
  >
  > 这些属性名不能用作成员名称，因为它们会冲突。
- 强制使用 [`enum.unique()`](https://docs.python.org/3/library/enum.html#enum.unique)，以确保值不能被重复定义。这在字段的选项中不太可能出现。

请注意，使用 `YearInSchool.SENIOR`、`YearInSchool['SENIOR']` 或 `YearInSchool('SR')` 来访问或查找枚举成员可以按预期工作，成员上的 `.name` 和 `.value` 属性同样如此。

如果你不需要翻译人类可读名称，可以让它们从成员名称推断出来（用空格替换下划线并使用首字母大写）：

```pycon
>>> class Vehicle(models.TextChoices):
...     CAR = "C"
...     TRUCK = "T"
...     JET_SKI = "J"
...
>>> Vehicle.JET_SKI.label
'Jet Ski'
```

由于枚举值需要是整数的情况极为常见，Django 提供了 `IntegerChoices` 类。例如：

```python
class Card(models.Model):
    class Suit(models.IntegerChoices):
        DIAMOND = 1
        SPADE = 2
        HEART = 3
        CLUB = 4

    suit = models.IntegerField(choices=Suit)
```

也可以使用 [Enum 函数式 API](https://docs.python.org/3/howto/enum.html#functional-api)，但要注意标签会像上面强调的那样自动生成：

```pycon
>>> MedalType = models.TextChoices("MedalType", "GOLD SILVER BRONZE")
>>> MedalType.choices
[('GOLD', 'Gold'), ('SILVER', 'Silver'), ('BRONZE', 'Bronze')]
>>> Place = models.IntegerChoices("Place", "FIRST SECOND THIRD")
>>> Place.choices
[(1, 'First'), (2, 'Second'), (3, 'Third')]
```

如果你需要支持 `int` 或 `str` 以外的具体数据类型，可以子类化 `Choices` 以及所需的具体数据类型，例如配合 [`DateField`](#django.db.models.DateField) 使用的 [`date`](https://docs.python.org/3/library/datetime.html#datetime.date)：

```python
class MoonLandings(datetime.date, models.Choices):
    APOLLO_11 = 1969, 7, 20, "Apollo 11 (Eagle)"
    APOLLO_12 = 1969, 11, 19, "Apollo 12 (Intrepid)"
    APOLLO_14 = 1971, 2, 5, "Apollo 14 (Antares)"
    APOLLO_15 = 1971, 7, 30, "Apollo 15 (Falcon)"
    APOLLO_16 = 1972, 4, 21, "Apollo 16 (Orion)"
    APOLLO_17 = 1972, 12, 11, "Apollo 17 (Challenger)"
```

还有一些额外的注意事项需要了解：

- 枚举类型不支持[命名分组](#field-choices-named-groups)。
- 因为带具体数据类型的枚举要求所有值都匹配该类型，所以无法通过创建一个值为 `None` 的成员来覆盖[空白标签](#field-choices-blank-label)。而应在类上设置 `__empty__` 属性：

  ```python
  class Answer(models.IntegerChoices):
      NO = 0, _("No")
      YES = 1, _("Yes")

      __empty__ = _("(Unknown)")
  ```

### `db_column`

**Field.db_column**

用于该字段的数据库列名称。如果没有给出，Django 将使用字段的名称。

如果你的数据库列名是 SQL 保留字，或者包含 Python 变量名中不允许的字符——尤其是连字符——那也没问题。Django 会在背后为列名和表名加引号。

### `db_comment`

**Field.db_comment**

用于该字段的数据库列注释。它有助于为可直接访问数据库、可能不会查看你的 Django 代码的人记录字段信息。例如：

```python
pub_date = models.DateTimeField(
    db_comment="Date and time when the article was published",
)
```

### `db_default`

**Field.db_default**

该字段由数据库计算的默认值。它可以是一个字面量值或数据库函数，例如 [`Now`](../database-functions/index.md#django.db.models.functions.Now)：

```python
created = models.DateTimeField(db_default=Now())
```

只要是由字面量和数据库函数构成，就可以使用更复杂的表达式：

```python
month_due = models.DateField(
    db_default=TruncMonth(
        Now() + timedelta(days=90),
        output_field=models.DateField(),
    )
)
```

数据库默认值不能引用其他字段或模型。例如，下面是无效的：

```python
end = models.IntegerField(db_default=F("start") + 50)
```

如果同时设置了 `db_default` 和 [`Field.default`](#django.db.models.Field.default)，则在 Python 代码中创建实例时 `default` 优先。`db_default` 仍会在数据库层面设置，并在 ORM 之外插入行或在迁移中添加新字段时使用。

如果字段有 `db_default` 而没有设置 `default`，并且没有为该字段赋值，那么在未保存的模型实例上，该字段值会返回一个 `DatabaseDefault` 对象。保存模型实例时，该字段的实际值由数据库确定。

### `db_index`

**Field.db_index**

如果为 `True`，将为该字段创建数据库索引。

> **请改用 [`indexes`](../options/index.md#django.db.models.Options.indexes) 选项。**
>
> 在可能的情况下，请改用 [`Meta.indexes`](../options/index.md#django.db.models.Options.indexes) 选项。几乎所有情况下，[`indexes`](../options/index.md#django.db.models.Options.indexes) 提供的功能都比 `db_index` 更多。`db_index` 将来可能被弃用。

### `db_tablespace`

**Field.db_tablespace[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L969)**

如果该字段被索引，则用于该字段索引的[数据库表空间](../../../topics/db/tablespaces/index.md)名称。默认是项目的 [`DEFAULT_INDEX_TABLESPACE`](../../settings/index.md#std-setting-DEFAULT_INDEX_TABLESPACE) 配置（如果设置了），或者模型的 [`db_tablespace`](../options/index.md#django.db.models.Options.db_tablespace)（如果有）。如果后端不支持索引表空间，则忽略该选项。

### `default`

**Field.default**

该字段的默认值。这可以是一个值或一个可调用对象。如果是可调用对象，则每次创建新对象时都会调用它。

默认值不能是可变对象（模型实例、`list`、`set` 等），因为在所有新的模型实例中都会使用对该对象同一实例的引用作为默认值。应改为把所需的默认值包装在可调用对象中。例如，如果你想为 [`JSONField`](#django.db.models.JSONField) 指定默认的 `dict`，请使用函数：

```python
def contact_default():
    return {"email": "to1@example.com"}

contact_info = JSONField("ContactInfo", default=contact_default)
```

`lambda` 不能用于 `default` 之类的字段选项，因为它们无法[被迁移序列化](../../../topics/migrations/index.md#migration-serializing)。其他注意事项参见该文档。

对于像 [`ForeignKey`](#django.db.models.ForeignKey) 这样映射到模型实例的字段，默认值应该是它们所引用字段的值（除非设置了 [`to_field`](#django.db.models.ForeignKey.to_field)，否则为 `pk`），而不是模型实例。

当创建新的模型实例且没有为该字段提供值时，会使用默认值。当字段是主键时，把字段设为 `None` 也会使用默认值。

默认值也可以在数据库层面通过 [`Field.db_default`](#django.db.models.Field.db_default) 设置。

### `editable`

**Field.editable**

如果为 `False`，该字段不会显示在管理后台或任何其他 [`ModelForm`](../../../topics/forms/modelforms/index.md#django.forms.ModelForm) 中。它也会在[模型验证](../instances/index.md#validating-objects)期间被跳过。默认为 `True`。

### `error_messages`

**Field.error_messages[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L807)**

`error_messages` 参数让你可以覆盖该字段将引发的默认消息。传入一个字典，其键与你想要覆盖的错误消息相匹配。

错误消息键包括 `null`、`blank`、`invalid`、`invalid_choice`、`unique` 和 `unique_for_date`。下面 [字段类型](#field-types) 一节中为每种字段指定了额外的错误消息键。

这些错误消息通常不会传播到表单。参见[关于模型的 error_messages 的注意事项](../../../topics/forms/modelforms/index.md#considerations-regarding-model-errormessages)。

### `help_text`

**Field.help_text**

随表单部件一起显示的额外“帮助”文本。即使你的字段不在表单中使用，它对于文档说明也有用。

请注意，此值在自动生成的表单中*不会*进行 HTML 转义。如果你愿意，这让你可以在 [`help_text`](#django.db.models.Field.help_text) 中包含 HTML。例如：

```python
help_text = "Please use the following format: <em>YYYY-MM-DD</em>."
```

或者，你可以使用纯文本并配合 [`django.utils.html.escape()`](../../utils/index.md#django.utils.html.escape) 来转义任何 HTML 特殊字符。请确保转义任何可能来自不受信任用户的帮助文本，以避免跨站脚本攻击。

### `primary_key`

**Field.primary_key**

如果为 `True`，该字段是模型的主键。

如果你没有为模型中的任何字段指定 `primary_key=True`，并且没有定义复合主键，Django 会自动添加一个字段来保存主键。因此，除非你想覆盖默认的主键行为，否则不需要在任何字段上设置 `primary_key=True`。自动创建的主键字段的类型可以在每个应用的 [`AppConfig.default_auto_field`](../../applications/index.md#django.apps.AppConfig.default_auto_field) 中指定，或在全局的 [`DEFAULT_AUTO_FIELD`](../../settings/index.md#std-setting-DEFAULT_AUTO_FIELD) 配置中指定。更多内容参见[自动主键字段](../../../topics/db/models/index.md#automatic-primary-key-fields)。

`primary_key=True` 意味着 [`null=False`](#django.db.models.Field.null) 和 [`unique=True`](#django.db.models.Field.unique)。每个模型只能有一个字段设置 `primary_key=True`。复合主键必须使用 [`CompositePrimaryKey`](#django.db.models.CompositePrimaryKey) 定义，而不能通过为所有字段将此标志设为 `True`，以维持这一不变性。

更改对象的主键并保存，不会更改数据库中原来的对象。如果另一个对象已经拥有新的主键，则更新该对象。否则，创建一个新对象。

调用模型实例的 [`delete()`](../instances/index.md#django.db.models.Model.delete) 方法时，主键字段会被设为 `None`。

### `unique`

**Field.unique[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L965)**

如果为 `True`，该字段在整个表中必须唯一。

这会在数据库层面以及通过模型验证来强制实施。如果你尝试保存一个在 [`unique`](#django.db.models.Field.unique) 字段中具有重复值的模型，模型的 [`save()`](../instances/index.md#django.db.models.Model.save) 方法将引发 [`django.db.IntegrityError`](../../exceptions/index.md#django.db.IntegrityError)。

该选项对所有字段类型都有效，但 [`ManyToManyField`](#django.db.models.ManyToManyField) 和 [`OneToOneField`](#django.db.models.OneToOneField) 除外。

请注意，当 `unique` 为 `True` 时，你不必指定 [`db_index`](#django.db.models.Field.db_index)，因为 `unique` 意味着会创建索引。

### `unique_for_date`

**Field.unique_for_date**

将其设置为 [`DateField`](#django.db.models.DateField) 或 [`DateTimeField`](#django.db.models.DateTimeField) 的名称，要求该字段在日期字段的值范围内唯一。

例如，如果你有一个字段 `title` 设置了 `unique_for_date="pub_date"`，那么 Django 将不允许输入两条具有相同 `title` 和 `pub_date` 的记录。

请注意，如果你将其设置为指向 [`DateTimeField`](#django.db.models.DateTimeField)，则只会考虑字段的日期部分。此外，当 [`USE_TZ`](../../settings/index.md#std-setting-USE_TZ) 为 `True` 时，检查将在对象保存时的[当前时区](../../../topics/i18n/timezones/index.md#default-current-time-zone)中进行。

这会在模型验证期间由 [`Model.validate_unique()`](../instances/index.md#django.db.models.Model.validate_unique) 强制实施，但不在数据库层面实施。如果任何 [`unique_for_date`](#django.db.models.Field.unique_for_date) 约束涉及不属于 [`ModelForm`](../../../topics/forms/modelforms/index.md#django.forms.ModelForm) 的字段（例如，某个字段被列在 `exclude` 中或设置了 [`editable=False`](#django.db.models.Field.editable)），[`Model.validate_unique()`](../instances/index.md#django.db.models.Model.validate_unique) 将跳过对该特定约束的验证。

### `unique_for_month`

**Field.unique_for_month**

类似 [`unique_for_date`](#django.db.models.Field.unique_for_date)，但要求该字段相对于月份唯一。

### `unique_for_year`

**Field.unique_for_year**

类似 [`unique_for_date`](#django.db.models.Field.unique_for_date) 和 [`unique_for_month`](#django.db.models.Field.unique_for_month)。

### `verbose_name`

**Field.verbose_name**

字段的人类可读名称。如果没有给出 verbose name，Django 将使用字段的属性名自动创建它，并将下划线转换为空格。参见[字段的详细名称](../../../topics/db/models/index.md#verbose-field-names)。

### `validators`

**Field.validators[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L815)**

为该字段运行的验证器列表。更多信息参见[验证器文档](../../validators/index.md)。

## 字段类型

### `AutoField`

**class AutoField(***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L2963)**

一个会根据可用 ID 自动递增的 [`IntegerField`](#django.db.models.IntegerField)。你通常不需要直接使用它；如果不另行指定，主键字段会自动添加到你的模型中。参见[自动主键字段](../../../topics/db/models/index.md#automatic-primary-key-fields)。

### `BigAutoField`

**class BigAutoField(***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L2971)**

一个 64 位整数，非常像 [`AutoField`](#django.db.models.AutoField)，但保证能容纳从 `1` 到 `9223372036854775807` 的数字。

### `BigIntegerField`

**class BigIntegerField(***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L2241)**

一个 64 位整数，非常像 [`IntegerField`](#django.db.models.IntegerField)，但保证能容纳从 `-9223372036854775808` 到 `9223372036854775807` 的数字。该字段的默认表单部件是 [`NumberInput`](../../forms/widgets/index.md#django.forms.NumberInput)。

### `BinaryField`

**class BinaryField(*max_length=None*, ***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L2744)**

用于存储原始二进制数据的字段。可以为其赋值 [`bytes`](https://docs.python.org/3/builtins/stdtypes.html#bytes)、[`bytearray`](https://docs.python.org/3/builtins/stdtypes.html#bytearray) 或 [`memoryview`](https://docs.python.org/3/builtins/stdtypes.html#memoryview)。

默认情况下，`BinaryField` 会把 [`editable`](#django.db.models.Field.editable) 设为 `False`，此时它不能包含在 [`ModelForm`](../../../topics/forms/modelforms/index.md#django.forms.ModelForm) 中。

**BinaryField.max_length**

可选。字段的最大长度（以字节为单位）。最大长度会在 Django 的验证中通过 [`MaxLengthValidator`](../../validators/index.md#django.core.validators.MaxLengthValidator) 强制实施。

> **滥用 `BinaryField`**
>
> 尽管你可能考虑把文件存储在数据库中，但要考虑到在 99% 的情况下这都是糟糕的设计。此字段*不是*正确[静态文件](../../../howto/static-files/index.md)处理的替代方案。

### `BooleanField`

**class BooleanField(***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L1200)**

一个 true/false 字段。

该字段的默认表单部件是 [`CheckboxInput`](../../forms/widgets/index.md#django.forms.CheckboxInput)，如果设置了 [`null=True`](#django.db.models.Field.null) 则为 [`NullBooleanSelect`](../../forms/widgets/index.md#django.forms.NullBooleanSelect)。

当没有定义 [`Field.default`](#django.db.models.Field.default) 时，`BooleanField` 的默认值为 `None`。

### `CompositePrimaryKey`

**class CompositePrimaryKey(**field_names*, ***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/composite.py#L50)**

一个用于定义复合主键的虚拟字段。

该字段必须定义为模型的 `pk` 属性。如果存在，Django 会创建带复合主键的底层模型表。

`*field_names` 参数是组成主键的位置字段名列表。

更多细节参见[复合主键](../../../topics/composite-primary-key/index.md)。

### `CharField`

**class CharField(*max_length=None*, ***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L1246)**

一个字符串字段，用于小型到大型字符串。

对于大量文本，请使用 [`TextField`](#django.db.models.TextField)。

该字段的默认表单部件是 [`TextInput`](../../forms/widgets/index.md#django.forms.TextInput)。

[`CharField`](#django.db.models.CharField) 有以下额外参数：

**CharField.max_length**

字段的最大长度（以字符数为单位）。`max_length` 会在数据库层面以及 Django 的验证中通过 [`MaxLengthValidator`](../../validators/index.md#django.core.validators.MaxLengthValidator) 强制实施。对于 Django 自带的所有数据库后端，除支持无长度限制 `VARCHAR` 列的 PostgreSQL 和 SQLite 外，该参数都是必需的。

> **备注**
>
> 如果你正在编写必须可移植到多个数据库后端的应用，你应该知道某些后端对 `max_length` 有限制。细节参见[数据库后端说明](../../databases/index.md)。

**CharField.db_collation**

可选。字段的数据库排序规则名称。

> **备注**
>
> 排序规则名称并未标准化。因此，这不能跨多个数据库后端移植。

> **Oracle**
>
> 只有当数据库初始化参数 `MAX_STRING_SIZE` 设为 `EXTENDED` 时，Oracle 才支持排序规则。

### `DateField`

**class DateField(*auto_now=False*, *auto_now_add=False*, ***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L1464)**

一个日期，在 Python 中由 `datetime.date` 实例表示。有一些额外的可选参数：

**DateField.auto_now**

每次保存对象时自动将字段设为当前时间。适用于“最后修改”时间戳。请注意*始终*使用当前日期；它不仅仅是一个你可以覆盖的默认值。

只有调用 [`Model.save()`](../instances/index.md#django.db.models.Model.save) 时字段才会自动更新。以其他方式更新其他字段（例如 [`QuerySet.update()`](../querysets/index.md#django.db.models.query.QuerySet.update)）时字段不会更新，不过你可以在这样的更新中为该字段指定自定义值。

**DateField.auto_now_add**

对象首次创建时自动将字段设为当前时间。适用于创建时间戳。请注意*始终*使用当前日期；它不仅仅是一个你可以覆盖的默认值。因此，即使你在创建对象时为该字段设置了值，它也会被忽略。如果你希望能够修改该字段，请设置以下内容，而不是 `auto_now_add=True`：

- 对于 [`DateField`](#django.db.models.DateField)：`default=date.today` —— 来自 [`datetime.date.today()`](https://docs.python.org/3/library/datetime.html#datetime.date.today)
- 对于 [`DateTimeField`](#django.db.models.DateTimeField)：`default=timezone.now` —— 来自 [`django.utils.timezone.now()`](../../utils/index.md#django.utils.timezone.now)

该字段的默认表单部件是 [`DateInput`](../../forms/widgets/index.md#django.forms.DateInput)。管理后台会添加一个 JavaScript 日历以及一个“今天”的快捷方式。包含一个额外的 `invalid_date` 错误消息键。

`auto_now_add`、`auto_now` 和 `default` 选项是互斥的。这些选项的任何组合都会导致错误。

> **备注**
>
> 按当前的实现，将 `auto_now` 或 `auto_now_add` 设为 `True` 会使该字段被设置为 `editable=False` 和 `blank=True`。

> **备注**
>
> `auto_now` 和 `auto_now_add` 选项始终使用创建或更新时刻[默认时区](../../../topics/i18n/timezones/index.md#default-current-time-zone)中的日期。如果你需要不同的行为，可以考虑使用自己的可调用默认值，或覆盖 `save()` 而不是使用 `auto_now` 或 `auto_now_add`；或者使用 `DateTimeField` 而不是 `DateField`，并自行决定在显示时如何处理从日期时间到日期的转换。

> **警告**
>
> 始终将 [`DateField`](#django.db.models.DateField) 与 `datetime.date` 实例一起使用。
>
> 如果你有一个 `datetime.datetime` 实例，建议先将其转换为 `datetime.date`。如果不这样做，[`DateField`](#django.db.models.DateField) 会把 `datetime.datetime` 本地化为[默认时区](../../../topics/i18n/timezones/index.md#default-current-time-zone)并转换为 `datetime.date` 实例，移除其时间部分。存储和比较都是如此。

> **警告**
>
> 在 PostgreSQL 和 MySQL 上，对 `DateField` 与 [`timedelta`](https://docs.python.org/3/library/datetime.html#datetime.timedelta) 进行算术运算会返回 `datetime` 而不是 `date`。出现这种情况是因为 Python 的 `timedelta` 会被转换为 SQL `INTERVAL`，而在这些数据库上 SQL 操作 `date +/- interval` 返回的是 `timestamp`。
>
> 要确保得到 `date` 结果，请使用以下方法之一。要么将结果显式转换为日期：
>
> ```python
> import datetime
> from django.db.models import DateField, F
> from django.db.models.functions import Cast
>
> qs = MyModel.objects.annotate(
>     previous_day=Cast(
>         F("date_field") - datetime.timedelta(days=1),
>         output_field=DateField(),
>     )
> )
> ```
>
> 或者仅在 PostgreSQL 上，使用整数算术来表示天数：
>
> ```python
> from django.db.models import DateField, ExpressionWrapper, F
>
> qs = MyModel.objects.annotate(
>     previous_day=ExpressionWrapper(
>         F("date_field") - 1,  # Subtract 1 day as integer
>         output_field=DateField(),
>     )
> )
> ```

### `DateTimeField`

**class DateTimeField(*auto_now=False*, *auto_now_add=False*, ***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L1599)**

一个日期和时间，在 Python 中由 `datetime.datetime` 实例表示。接受与 [`DateField`](#django.db.models.DateField) 相同的额外参数。

该字段的默认表单部件是单个 [`DateTimeInput`](../../forms/widgets/index.md#django.forms.DateTimeInput)。管理后台使用两个独立的 [`TextInput`](../../forms/widgets/index.md#django.forms.TextInput) 部件并配合 JavaScript 快捷方式。

> **警告**
>
> 始终将 [`DateTimeField`](#django.db.models.DateTimeField) 与 `datetime.datetime` 实例一起使用。
>
> 如果你有一个 `datetime.date` 实例，建议先将其转换为 `datetime.datetime`。如果不这样做，[`DateTimeField`](#django.db.models.DateTimeField) 会把[默认时区](../../../topics/i18n/timezones/index.md#default-current-time-zone)中的午夜作为时间部分。存储和比较都是如此。要将 [`DateTimeField`](#django.db.models.DateTimeField) 的日期部分与 `datetime.date` 实例比较，请使用 [`date`](../querysets/index.md#std-fieldlookup-date) 查找。

### `DecimalField`

**class DecimalField(*max_digits=None*, *decimal_places=None*, ***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L1740)**

一个固定精度的十进制数，在 Python 中由 [`Decimal`](https://docs.python.org/3/library/decimal.html#decimal.Decimal) 实例表示。它使用 [`DecimalValidator`](../../validators/index.md#django.core.validators.DecimalValidator) 验证输入。

有以下参数：

**DecimalField.max_digits**

数字中允许的最大位数。请注意，此数字必须大于或等于 `decimal_places`。在 MySQL 上它总是必需的，因为该数据库不支持不带精度的数值字段。当提供了 [`decimal_places`](#django.db.models.DecimalField.decimal_places) 时，它在所有数据库后端上也是必需的。

**DecimalField.decimal_places**

与数字一起存储的小数位数。在 MySQL 上它总是必需的，因为该数据库不支持不带精度的数值字段。当提供了 [`max_digits`](#django.db.models.DecimalField.max_digits) 时，它在所有数据库后端上也是必需的。

例如，要存储最大到 `999.99`、精度为 2 位小数的数字，你会使用：

```python
models.DecimalField(..., max_digits=5, decimal_places=2)
```

要存储大约十亿、精度为 10 位小数的数字：

```python
models.DecimalField(..., max_digits=19, decimal_places=10)
```

当 [`localize`](../../forms/fields/index.md#django.forms.Field.localize) 为 `False` 时，该字段的默认表单部件是 [`NumberInput`](../../forms/widgets/index.md#django.forms.NumberInput)，否则是 [`TextInput`](../../forms/widgets/index.md#django.forms.TextInput)。

> **备注**
>
> 关于 [`FloatField`](#django.db.models.FloatField) 和 [`DecimalField`](#django.db.models.DecimalField) 类之间差异的更多信息，请参见 [FloatField 与 DecimalField](#floatfield-vs-decimalfield)。你还应该了解十进制字段在 [SQLite 中的限制](../../databases/index.md#sqlite-decimal-handling)。

Django 6.1 中变更：

在 Oracle、PostgreSQL 和 SQLite 上添加了对不带精度的 `DecimalField` 的支持。

### `DurationField`

**class DurationField(***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L1936)**

一个用于存储时间段的字段——在 Python 中由 [`timedelta`](https://docs.python.org/3/library/datetime.html#datetime.timedelta) 建模。在 PostgreSQL 上使用时，使用的数据类型是 `interval`，在 Oracle 上数据类型是 `INTERVAL DAY(9) TO
SECOND(6)`。否则使用以微秒为单位的 `bigint`。

> **备注**
>
> 对 `DurationField` 的算术运算在大多数情况下都能工作。然而在所有非 PostgreSQL 的数据库上，将 `DurationField` 的值与 `DateTimeField` 实例上的算术运算进行比较将不会按预期工作。

### `EmailField`

**class EmailField(*max_length=254*, ***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L1997)**

一个 [`CharField`](#django.db.models.CharField)，使用 [`EmailValidator`](../../validators/index.md#django.core.validators.EmailValidator) 检查值是否为有效的电子邮件地址。

### `FileField`

**class FileField(*upload_to=''*, *storage=None*, *max_length=100*, ***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/files.py#L239)**

一个文件上传字段。

> **备注**
>
> 不支持 `primary_key` 参数，使用它会引发错误。

有以下可选参数：

**FileField.upload_to**

此属性提供了一种设置上传目录和文件名的途径，可以通过两种方式设置。在两种情况下，该值都会传递给 [`Storage.save()`](../../files/storage/index.md#django.core.files.storage.Storage.save) 方法。

如果你指定一个字符串值或一个 [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)，它可以包含 [`strftime()`](https://docs.python.org/3/library/time.html#time.strftime) 格式化，这将被替换为文件上传的日期/时间（这样上传的文件就不会把给定目录塞满）。例如：

```python
class MyModel(models.Model):
    # file will be uploaded to MEDIA_ROOT/uploads
    upload = models.FileField(upload_to="uploads/")
    # or...
    # file will be saved to MEDIA_ROOT/uploads/2015/01/30
    upload = models.FileField(upload_to="uploads/%Y/%m/%d/")
```

如果你使用的是默认的 [`FileSystemStorage`](../../files/storage/index.md#django.core.files.storage.FileSystemStorage)，字符串值会被追加到你的 [`MEDIA_ROOT`](../../settings/index.md#std-setting-MEDIA_ROOT) 路径，以形成上传文件将存储在本地文件系统上的位置。如果你使用的是其他存储，请查看该存储的文档，了解它如何处理 `upload_to`。

`upload_to` 也可以是一个可调用对象，例如一个函数。它将被调用来获取上传路径（包括文件名）。该可调用对象必须接受两个参数，并返回一个 Unix 风格的路径（使用正斜杠）以传递给存储系统。这两个参数是：

| 参数 | 描述 |
|---|---|
| `instance` | 定义 `FileField` 的模型的实例。更具体地说，是当前文件所附加到的那个特定实例。在大多数情况下，该对象尚未被保存到数据库，因此如果它使用默认的 `AutoField`，*它的主键字段可能还没有值*。 |
| `filename` | 最初赋予该文件的文件名。在确定最终目标路径时可能会也可能不会考虑它。 |

例如：

```python
def user_directory_path(instance, filename):
    # file will be uploaded to MEDIA_ROOT/user_<id>/<filename>
    return "user_{0}/{1}".format(instance.user.id, filename)

class MyModel(models.Model):
    upload = models.FileField(upload_to=user_directory_path)
```

**FileField.storage**

一个存储对象，或一个返回存储对象的可调用对象。它负责文件的存储和读取。有关如何提供该对象的细节，参见[管理文件](../../../topics/files/index.md)。

该字段的默认表单部件是 [`ClearableFileInput`](../../forms/widgets/index.md#django.forms.ClearableFileInput)。

在模型中使用 [`FileField`](#django.db.models.FileField) 或 [`ImageField`](#django.db.models.ImageField)（见下文）需要几个步骤：

1. 在你的配置文件中，你需要将 [`MEDIA_ROOT`](../../settings/index.md#std-setting-MEDIA_ROOT) 定义为你希望 Django 存储上传文件的目录的完整路径。（出于性能考虑，这些文件不会存储在数据库中。）将 [`MEDIA_URL`](../../settings/index.md#std-setting-MEDIA_URL) 定义为该目录的公开基础 URL。确保该目录对 Web 服务器的用户账户可写。
2. 将 [`FileField`](#django.db.models.FileField) 或 [`ImageField`](#django.db.models.ImageField) 添加到你的模型，定义 [`upload_to`](#django.db.models.FileField.upload_to) 选项以指定用于存放上传文件的 [`MEDIA_ROOT`](../../settings/index.md#std-setting-MEDIA_ROOT) 子目录。
3. 存储在你的数据库中的只是文件的路径（相对于 [`MEDIA_ROOT`](../../settings/index.md#std-setting-MEDIA_ROOT)）。你很可能会想使用 Django 提供的便捷 [`url`](#django.db.models.fields.files.FieldFile.url) 属性。例如，如果你的 [`ImageField`](#django.db.models.ImageField) 名为 `mug_shot`，你可以在模板中用 `{{ object.mug_shot.url }}` 获取图像的绝对路径。

举例来说，假设你的 [`MEDIA_ROOT`](../../settings/index.md#std-setting-MEDIA_ROOT) 设为 `'/home/media'`，[`upload_to`](#django.db.models.FileField.upload_to) 设为 `'photos/%Y/%m/%d'`。[`upload_to`](#django.db.models.FileField.upload_to) 中的 `'%Y/%m/%d'` 部分是 [`strftime()`](https://docs.python.org/3/library/time.html#time.strftime) 格式化；`'%Y'` 是四位年份，`'%m'` 是两位月份，`'%d'` 是两位日期。如果你在 2007 年 1 月 15 日上传一个文件，它将被保存在 `/home/media/photos/2007/01/15` 目录中。

如果你想获取上传文件在磁盘上的文件名，或文件大小，可以分别使用 [`name`](../../files/file/index.md#django.core.files.File.name) 和 [`size`](../../files/file/index.md#django.core.files.File.size) 属性；关于可用属性和方法的更多信息，参见 [`File`](../../files/file/index.md#django.core.files.File) 类参考以及[管理文件](../../../topics/files/index.md)主题指南。

> **备注**
>
> 文件是在把模型保存到数据库的过程中保存的，因此在模型保存完成之前，不能依赖磁盘上实际使用的文件名。

上传文件的相对 URL 可以使用 [`url`](#django.db.models.fields.files.FieldFile.url) 属性获取。在内部，这会调用底层 [`Storage`](../../files/storage/index.md#django.core.files.storage.Storage) 类的 [`url()`](../../files/storage/index.md#django.core.files.storage.Storage.url) 方法。

请注意，每当你处理上传文件时，都应密切关注你把它们上传到哪里以及它们是什么类型的文件，以避免安全漏洞。*验证所有上传的文件*，以确保文件确实是你认为的那样。例如，如果你不加验证地让某个人把文件上传到处于 Web 服务器文档根目录内的目录，那么有人就可能上传一个 CGI 或 PHP 脚本，并通过访问你站点上的其 URL 来执行该脚本。不要允许这种情况。

还要注意，即使是上传的 HTML 文件，由于它可以被浏览器执行（尽管不能由服务器执行），也可能带来等同于 XSS 或 CSRF 攻击的安全威胁。

[`FileField`](#django.db.models.FileField) 实例在你的数据库中被创建为 `varchar` 列，默认最大长度为 100 个字符。与其他字段一样，你可以使用 [`max_length`](#django.db.models.CharField.max_length) 参数更改最大长度。

#### `FileField` 与 `FieldFile`

**class FieldFile[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/files.py#L19)**

当你在模型上访问 [`FileField`](#django.db.models.FileField) 时，会得到一个 [`FieldFile`](#django.db.models.fields.files.FieldFile) 实例，作为访问底层文件的代理。

[`FieldFile`](#django.db.models.fields.files.FieldFile) 的 API 与 [`File`](../../files/file/index.md#django.core.files.File) 保持一致，但有一个关键区别：*该类包装的对象不一定是 Python 内置文件对象的包装器。*相反，它是对 [`Storage.open()`](../../files/storage/index.md#django.core.files.storage.Storage.open) 方法结果的包装器，该结果可能是一个 [`File`](../../files/file/index.md#django.core.files.File) 对象，也可能是自定义存储对 [`File`](../../files/file/index.md#django.core.files.File) API 的实现。

除了从 [`File`](../../files/file/index.md#django.core.files.File) 继承的 `read()` 和 `write()` 等 API 之外，[`FieldFile`](#django.db.models.fields.files.FieldFile) 还包含若干可用于与底层文件交互的方法：

> **警告**
>
> 该类的两个方法 [`save()`](#django.db.models.fields.files.FieldFile.save) 和 [`delete()`](#django.db.models.fields.files.FieldFile.delete) 默认会把关联 `FieldFile` 的模型对象保存到数据库中。

**FieldFile.name**

文件名，包含相对于关联 [`FileField`](#django.db.models.FileField) 的 [`Storage`](../../files/storage/index.md#django.core.files.storage.Storage) 根目录的相对路径。

**FieldFile.path[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/files.py#L65)**

一个只读属性，通过调用底层 [`Storage`](../../files/storage/index.md#django.core.files.storage.Storage) 类的 [`path()`](../../files/storage/index.md#django.core.files.storage.Storage.path) 方法来访问文件的本地文件系统路径。

**FieldFile.size[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/files.py#L75)**

底层 [`Storage.size()`](../../files/storage/index.md#django.core.files.storage.Storage.size) 方法的结果。

**FieldFile.url[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/files.py#L70)**

一个只读属性，通过调用底层 [`Storage`](../../files/storage/index.md#django.core.files.storage.Storage) 类的 [`url()`](../../files/storage/index.md#django.core.files.storage.Storage.url) 方法来访问文件的相对 URL。

**FieldFile.open(*mode='rb'*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/files.py#L81)**

以指定的 `mode` 打开或重新打开与该实例关联的文件。与标准的 Python `open()` 方法不同，它不返回文件描述符。

由于底层文件在访问时会隐式打开，因此除了重置指向底层文件的指针或更改 `mode` 之外，可能没有必要调用此方法。

**FieldFile.close()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/files.py#L136)**

行为类似于标准的 Python `file.close()` 方法，关闭与该实例关联的文件。

**FieldFile.save(*name*, *content*, *save=True*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/files.py#L99)**

此方法接受一个文件名和文件内容，将它们传递给该字段的存储类，然后把存储的文件关联到模型字段。如果你想手动把文件数据关联到模型上的 [`FileField`](#django.db.models.FileField) 实例，可以使用 `save()` 方法来持久化该文件数据。

接受两个必需参数：`name` 是文件名，`content` 是包含文件内容的对象。可选的 `save` 参数控制在与该字段关联的文件被更改后是否保存模型实例。默认为 `True`。

请注意，`content` 参数应该是 [`django.core.files.File`](../../files/file/index.md#django.core.files.File) 的实例，而不是 Python 内置的文件对象。你可以像这样从已有的 Python 文件对象构造一个 [`File`](../../files/file/index.md#django.core.files.File)：

```python
from django.core.files import File

# Open an existing file using Python's built-in open()
f = open("/path/to/hello.world")
myfile = File(f)
```

也可以像这样从 Python 字符串构造一个：

```python
from django.core.files.base import ContentFile

myfile = ContentFile("hello world")
```

更多信息参见[管理文件](../../../topics/files/index.md)。

**FieldFile.delete(*save=True*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/files.py#L111)**

删除与该实例关联的文件，并清除该字段上的所有属性。注意：如果调用 `delete()` 时文件恰好是打开的，此方法会关闭该文件。

可选的 `save` 参数控制在与该字段关联的文件被删除后是否保存模型实例。默认为 `True`。

请注意，删除模型时，相关文件不会被删除。如果你需要清理孤立的文件，需要自行处理（例如，使用一个可以手动运行或通过 cron 等方式定期运行的自定义管理命令）。

### `FilePathField`

**class FilePathField(*path=''*, *match=None*, *recursive=False*, *allow_files=True*, *allow_folders=False*, *max_length=100*, ***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L2023)**

一个 [`CharField`](#django.db.models.CharField)，其选项被限制为文件系统中某个目录内的文件名。有一些特殊参数，其中第一个是**必需的**：

**FilePathField.path**

必需。某个目录的绝对文件系统路径，该 [`FilePathField`](#django.db.models.FilePathField) 应从该目录获取其选项。示例：`"/home/images"`。

`path` 也可以是一个可调用对象，例如一个在运行时动态设置路径的函数。示例：

```python
import os
from django.conf import settings
from django.db import models

def images_path():
    return os.path.join(settings.LOCAL_FILE_DIR, "images")

class MyModel(models.Model):
    file = models.FilePathField(path=images_path)
```

**FilePathField.match**

可选。一个作为字符串的正则表达式，[`FilePathField`](#django.db.models.FilePathField) 将用它来过滤文件名。请注意，该正则表达式会应用于基础文件名，而不是完整路径。示例：`"foo.*\.txt$"`，它会匹配名为 `foo23.txt` 的文件，但不会匹配 `bar.txt` 或 `foo23.png`。

**FilePathField.recursive**

可选。`True` 或 `False`。默认为 `False`。指定是否应包含 [`path`](#django.db.models.FilePathField.path) 的所有子目录

**FilePathField.allow_files**

可选。`True` 或 `False`。默认为 `True`。指定是否应包含指定位置中的文件。此项或 [`allow_folders`](#django.db.models.FilePathField.allow_folders) 必须为 `True`。

**FilePathField.allow_folders**

可选。`True` 或 `False`。默认为 `False`。指定是否应包含指定位置中的文件夹。此项或 [`allow_files`](#django.db.models.FilePathField.allow_files) 必须为 `True`。

一个潜在的陷阱是 [`match`](#django.db.models.FilePathField.match) 应用于基础文件名，而不是完整路径。因此，这个例子：

```python
FilePathField(path="/home/images", match="foo.*", recursive=True)
```

……会匹配 `/home/images/foo.png`，但不会匹配 `/home/images/foo/bar.png`，因为 [`match`](#django.db.models.FilePathField.match) 应用于基础文件名（`foo.png` 和 `bar.png`）。

[`FilePathField`](#django.db.models.FilePathField) 实例在你的数据库中被创建为 `varchar` 列，默认最大长度为 100 个字符。与其他字段一样，你可以使用 [`max_length`](#django.db.models.CharField.max_length) 参数更改最大长度。

### `FloatField`

**class FloatField(***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L2099)**

一个浮点数，在 Python 中由 `float` 实例表示。

当 [`localize`](../../forms/fields/index.md#django.forms.Field.localize) 为 `False` 时，该字段的默认表单部件是 [`NumberInput`](../../forms/widgets/index.md#django.forms.NumberInput)，否则是 [`TextInput`](../../forms/widgets/index.md#django.forms.TextInput)。

> **`FloatField` 与 `DecimalField`**
>
> [`FloatField`](#django.db.models.FloatField) 类有时会与 [`DecimalField`](#django.db.models.DecimalField) 类混淆。尽管它们都表示实数，但它们表示这些数字的方式不同。`FloatField` 在内部使用 Python 的 `float` 类型，而 `DecimalField` 使用 Python 的 `Decimal` 类型。关于两者之间差异的信息，参见 Python 关于 [`decimal`](https://docs.python.org/3/library/decimal.html#module-decimal) 模块的文档。

### `GeneratedField`

**class GeneratedField(***, *expression*, *output_field*, *db_persist*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/generated.py#L11)**

一个始终基于模型中其他字段计算的字段。该字段由数据库自身管理和更新。使用 `GENERATED ALWAYS` SQL 语法。

生成列有两种：存储的和虚拟的。存储生成列在写入（插入或更新）时计算，并像普通列一样占用存储空间。虚拟生成列不占用存储空间，在读取时计算。因此，虚拟生成列类似于视图，存储生成列类似于物化视图。

**GeneratedField.expression**

数据库用来在模型每次更改时自动设置字段值的 [`Expression`](../expressions/index.md#django.db.models.Expression)。

这些表达式应是确定性的，并且只引用模型内部（同一数据库表中）的字段。生成字段不能引用其他生成字段。数据库后端可能会施加更多限制。

**GeneratedField.output_field**

一个模型字段实例，用于定义该字段的数据类型。

**GeneratedField.db_persist**

决定数据库列是否应像真实列一样占用存储空间。如果为 `False`，该列充当虚拟列，不占用数据库存储空间。

PostgreSQL < 18 只支持持久化列。Oracle < 23ai/26ai (23.7) 只支持虚拟列。

Django 6.1 中变更：

在 Postgres 18+ 上添加了对虚拟 `GeneratedField` 的支持，在 Oracle 23ai/26ai (23.7+) 上添加了对存储 `GeneratedField` 的支持。

> **数据库限制**
>
> 生成字段有许多数据库特定的限制，Django 不会验证它们，而数据库可能引发错误，例如 PostgreSQL 要求生成列中引用的函数和运算符被标记为 `IMMUTABLE`。
>
> 你应始终检查你的数据库是否支持该 `expression`。查阅 [MariaDB](https://mariadb.com/kb/en/generated-columns/#expression-support)、[MySQL](https://dev.mysql.com/doc/refman/en/create-table-generated-columns.html)、[Oracle](https://docs.oracle.com/en/database/oracle/oracle-database/21/sqlrf/CREATE-TABLE.html#GUID-F9CE0CC3-13AE-4744-A43C-EAC7A71AAAB6__BABIIGBD)、[PostgreSQL](https://www.postgresql.org/docs/current/ddl-generated-columns.html) 或 [SQLite](https://www.sqlite.org/gencol.html#limitations) 的文档。

Django 6.0 中变更：

现在，在支持该功能的后端上（SQLite、PostgreSQL 和 Oracle），`GeneratedField` 会从数据库自动刷新，在其他后端上则被标记为延迟。

### `GenericIPAddressField`

**class GenericIPAddressField(*protocol='both'*, *unpack_ipv4=False*, ***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L2296)**

一个 IPv4 或 IPv6 地址，采用字符串格式（例如 `192.0.2.30` 或 `2a02:42fe::4`）。该字段的默认表单部件是 [`TextInput`](../../forms/widgets/index.md#django.forms.TextInput)。

IPv6 地址规范化遵循 [**RFC 4291 第 2.2 节**](https://datatracker.ietf.org/doc/html/rfc4291.html#section-2.2) 第 2.2 节，包括使用该节第 3 段建议的 IPv4 格式，如 `::ffff:192.0.2.0`。例如，`2001:0::0:01` 会被规范化为 `2001::1`，`::ffff:0a0a:0a0a` 会被规范化为 `::ffff:10.10.10.10`。所有字符都被转换为小写。

**GenericIPAddressField.protocol**

将有效输入限制为指定的协议。可接受的值为 `'both'`（默认）、`'IPv4'` 或 `'IPv6'`。匹配不区分大小写。

**GenericIPAddressField.unpack_ipv4**

解包像 `::ffff:192.0.2.1` 这样的 IPv4 映射地址。如果启用此选项，该地址将被解包为 `192.0.2.1`。默认禁用。只有当 `protocol` 设为 `'both'` 时才能使用。

如果你允许空值，你必须同时允许 null 值，因为空值会被存储为 null。

### `ImageField`

**class ImageField(*upload_to=None*, *height_field=None*, *width_field=None*, *max_length=100*, ***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/files.py#L420)**

继承 [`FileField`](#django.db.models.FileField) 的所有属性和方法，并提供 `height` 和 `width` 属性。在模型字段层面不执行额外的图像特定验证。

为便于按 `height` 和 `width` 查询，[`ImageField`](#django.db.models.ImageField) 有以下可选参数：

**ImageField.height_field**

一个模型字段的名称，每次设置图像对象时都会用图像的高度自动填充。

**ImageField.width_field**

一个模型字段的名称，每次设置图像对象时都会用图像的宽度自动填充。

需要 [pillow](https://pypi.org/project/pillow/) 库。

[`ImageField`](#django.db.models.ImageField) 实例在你的数据库中被创建为 `varchar` 列，默认最大长度为 100 个字符。与其他字段一样，你可以使用 [`max_length`](#django.db.models.CharField.max_length) 参数更改最大长度。

该字段的默认表单部件是 [`ClearableFileInput`](../../forms/widgets/index.md#django.forms.ClearableFileInput)。

### `IntegerField`

**class IntegerField(***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L2141)**

一个整数。只允许某些（取决于数据库的）范围内的值。从 `-2147483648` 到 `2147483647` 的值在 Django 支持的所有数据库中都是兼容的。

它使用 [`MinValueValidator`](../../validators/index.md#django.core.validators.MinValueValidator) 和 [`MaxValueValidator`](../../validators/index.md#django.core.validators.MaxValueValidator) 基于默认数据库支持的值来验证输入。

当 [`localize`](../../forms/fields/index.md#django.forms.Field.localize) 为 `False` 时，该字段的默认表单部件是 [`NumberInput`](../../forms/widgets/index.md#django.forms.NumberInput)，否则是 [`TextInput`](../../forms/widgets/index.md#django.forms.TextInput)。

### `JSONField`

**class JSONField(*encoder=None*, *decoder=None*, ***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/json.py#L24)**

一个用于存储 JSON 编码数据的字段。在 Python 中，数据以其 Python 原生格式表示：字典、列表、字符串、数字、布尔值和 `None`。

`JSONField` 在 MariaDB、MySQL、Oracle、PostgreSQL 和 SQLite（需[启用 JSON1 扩展](../../databases/index.md#sqlite-json1)）上受支持。

**JSONField.encoder**

一个可选的 [`json.JSONEncoder`](https://docs.python.org/3/library/json.html#json.JSONEncoder) 子类，用于序列化标准 JSON 序列化器不支持的数据类型（例如 `datetime.datetime` 或 [`UUID`](https://docs.python.org/3/library/uuid.html#uuid.UUID)）。例如，你可以使用 [`DjangoJSONEncoder`](../../../topics/serialization/index.md#django.core.serializers.json.DjangoJSONEncoder) 类。

默认为 `json.JSONEncoder`。

**JSONField.decoder**

一个可选的 [`json.JSONDecoder`](https://docs.python.org/3/library/json.html#json.JSONDecoder) 子类，用于反序列化从数据库取回的值。该值将采用自定义编码器所选择的格式（通常是一个字符串）。你的反序列化可能需要考虑到你无法确定输入类型这一事实。例如，你可能返回一个 `datetime`，而它实际上只是一个恰好采用与 `datetime` 相同格式的字符串。

默认为 `json.JSONDecoder`。

要在数据库中对 `JSONField` 进行查询，参见[查询 JSONField](../../../topics/db/queries/index.md#querying-jsonfield)。

> **默认值**
>
> 如果你给该字段一个 [`default`](#django.db.models.Field.default)，请确保它是可调用对象，例如 [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict) 类，或一个每次都返回新对象的函数。错误地使用像 `default={}` 或 `default=[]` 这样的可变对象，会产生一个在所有实例之间共享的可变默认值。

> **不保证对象键的顺序被保留**
>
> JSON 对象是键/值对的无序集合（[**RFC 8259**](https://datatracker.ietf.org/doc/html/rfc8259.html)）。尽管 Python 的 [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict) 保留插入顺序，但你不应依赖 `JSONField` 在存储和取回数据时保留该顺序。

> **索引**
>
> [`Index`](../indexes/index.md#django.db.models.Index) 和 [`Field.db_index`](#django.db.models.Field.db_index) 都会创建 B-tree 索引，这在查询 `JSONField` 时并不特别有用。仅在 PostgreSQL 上，你可以使用更适合的 [`GinIndex`](../../contrib/postgres/indexes/index.md#django.contrib.postgres.indexes.GinIndex)。

> **PostgreSQL 用户**
>
> PostgreSQL 有两种基于 JSON 的原生数据类型：`json` 和 `jsonb`。它们之间的主要区别在于存储方式以及查询方式。PostgreSQL 的 `json` 字段以 JSON 的原始字符串表示存储，在基于键查询时必须即时解码。`jsonb` 字段基于 JSON 的实际结构存储，这允许建立索引，但不保留对象键的顺序。代价是写入 `jsonb` 字段时有少量额外开销。`JSONField` 使用 `jsonb`。
>
> 更多细节，参见 PostgreSQL 关于 [JSON 类型](https://www.postgresql.org/docs/current/datatype-json.html) 的文档。

> **Oracle 用户**
>
> Oracle Database 不支持存储 JSON 标量值。只支持 JSON 对象和数组（在 Python 中分别用 [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict) 和 [`list`](https://docs.python.org/3/builtins/stdtypes.html#list) 表示）。

### `PositiveBigIntegerField`

**class PositiveBigIntegerField(***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L2442)**

类似 [`PositiveIntegerField`](#django.db.models.PositiveIntegerField)，但只允许低于某个（取决于数据库的）范围的值。从 `0` 到 `9223372036854775807` 的值在 Django 支持的所有数据库中都是兼容的。

### `PositiveIntegerField`

**class PositiveIntegerField(***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L2457)**

类似 [`IntegerField`](#django.db.models.IntegerField)，但必须为正数或零（`0`）。只允许低于某个（取决于数据库的）范围的值。从 `0` 到 `2147483647` 的值在 Django 支持的所有数据库中都是兼容的。出于向后兼容的原因，接受值 `0`。

### `PositiveSmallIntegerField`

**class PositiveSmallIntegerField(***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L2472)**

类似 [`PositiveIntegerField`](#django.db.models.PositiveIntegerField)，但只允许低于某个（取决于数据库的）范围的值。从 `0` 到 `32767` 的值在 Django 支持的所有数据库中都是兼容的。

### `SlugField`

**class SlugField(*max_length=50*, ***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L2487)**

[Slug](../../../glossary/index.md#term-slug) 是一个报纸术语。slug 是某个事物的简短标签，只包含字母、数字、下划线或连字符。它们通常用于 URL 中。

与 CharField 一样，你可以指定 [`max_length`](#django.db.models.CharField.max_length)（也请阅读该节中关于数据库可移植性和 [`max_length`](#django.db.models.CharField.max_length) 的备注）。如果未指定 [`max_length`](#django.db.models.CharField.max_length)，Django 将使用默认长度 50。

意味着将 [`Field.db_index`](#django.db.models.Field.db_index) 设为 `True`。

基于其他某个值来自动预填充 SlugField 往往很有用。你可以在管理后台中使用 [`prepopulated_fields`](../../contrib/admin/index.md#django.contrib.admin.ModelAdmin.prepopulated_fields) 自动完成这一点。

它使用 [`validate_slug`](../../validators/index.md#django.core.validators.validate_slug) 或 [`validate_unicode_slug`](../../validators/index.md#django.core.validators.validate_unicode_slug) 进行验证。

**SlugField.allow_unicode**

如果为 `True`，该字段除 ASCII 字母外还接受 Unicode 字母。默认为 `False`。

### `SmallAutoField`

**class SmallAutoField(***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L2979)**

类似 [`AutoField`](#django.db.models.AutoField)，但只允许低于某个（取决于数据库的）限制的值。从 `1` 到 `32767` 的值在 Django 支持的所有数据库中都是兼容的。

### `SmallIntegerField`

**class SmallIntegerField(***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L2258)**

类似 [`IntegerField`](#django.db.models.IntegerField)，但只允许低于某个（取决于数据库的）范围的值。从 `-32768` 到 `32767` 的值在 Django 支持的所有数据库中都是兼容的。

### `TextField`

**class TextField(***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L2524)**

一个大文本字段。该字段的默认表单部件是 [`Textarea`](../../forms/widgets/index.md#django.forms.Textarea)。

如果你指定 `max_length` 属性，它会反映在自动生成的表单字段的 [`Textarea`](../../forms/widgets/index.md#django.forms.Textarea) 部件中。但它不会在模型或数据库层面被强制实施。请为此使用 [`CharField`](#django.db.models.CharField)。

**TextField.db_collation**

可选。字段的数据库排序规则名称。

> **备注**
>
> 排序规则名称并未标准化。因此，这不能跨多个数据库后端移植。

> **Oracle**
>
> Oracle 不支持 `TextField` 的排序规则。

### `TimeField`

**class TimeField(*auto_now=False*, *auto_now_add=False*, ***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L2601)**

一个时间，在 Python 中由 `datetime.time` 实例表示。接受与 [`DateField`](#django.db.models.DateField) 相同的自动填充选项。

该字段的默认表单部件是 [`TimeInput`](../../forms/widgets/index.md#django.forms.TimeInput)。管理后台会添加一些 JavaScript 快捷方式。

### `URLField`

**class URLField(*max_length=200*, ***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L2719)**

一个用于 URL 的 [`CharField`](#django.db.models.CharField)，由 [`URLValidator`](../../validators/index.md#django.core.validators.URLValidator) 验证。

该字段的默认表单部件是 [`URLInput`](../../forms/widgets/index.md#django.forms.URLInput)。

与所有 [`CharField`](#django.db.models.CharField) 子类一样，[`URLField`](#django.db.models.URLField) 接受可选的 [`max_length`](#django.db.models.CharField.max_length) 参数。如果你不指定 [`max_length`](#django.db.models.CharField.max_length)，则使用默认值 200。

### `UUIDField`

**class UUIDField(***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L2819)**

一个用于存储通用唯一标识符的字段。使用 Python 的 [`UUID`](https://docs.python.org/3/library/uuid.html#uuid.UUID) 类。在 PostgreSQL 和 MariaDB 上使用时，它以 `uuid` 数据类型存储，否则以 `char(32)` 存储。

通用唯一标识符是 [`primary_key`](#django.db.models.Field.primary_key) 替代 [`AutoField`](#django.db.models.AutoField) 的良好选择。数据库不会为你生成 UUID，因此建议使用 [`default`](#django.db.models.Field.default)：

```python
import uuid
from django.db import models

class MyUUIDModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    # other fields
```

请注意，传给 `default` 的是一个可调用对象（省略括号），而不是 `UUID` 的实例。

> **PostgreSQL 和 MariaDB 上的查找**
>
> 在 PostgreSQL 上，对不带连字符的值使用 [`iexact`](../querysets/index.md#std-fieldlookup-iexact)、[`contains`](../querysets/index.md#std-fieldlookup-contains)、[`icontains`](../querysets/index.md#std-fieldlookup-icontains)、[`startswith`](../querysets/index.md#std-fieldlookup-startswith)、[`istartswith`](../querysets/index.md#std-fieldlookup-istartswith)、[`endswith`](../querysets/index.md#std-fieldlookup-endswith) 或 [`iendswith`](../querysets/index.md#std-fieldlookup-iendswith) 查找不起作用，因为 PostgreSQL 和 MariaDB 把它们以带连字符的 uuid 数据类型存储。

## 关系字段

Django 还定义了一组表示关系的字段。

### `ForeignKey`

**class ForeignKey(*to*, *on_delete*, ***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/related.py#L970)**

一个多对一关系。需要两个位置参数：模型所关联的类，以及 [`on_delete`](#django.db.models.ForeignKey.on_delete) 选项：

```python
from django.db import models

class Manufacturer(models.Model):
    name = models.TextField()

class Car(models.Model):
    manufacturer = models.ForeignKey(Manufacturer, on_delete=models.CASCADE)
```

第一个位置参数可以是具体的模型类，也可以是对模型类的[惰性引用](#lazy-relationships)。也支持[递归关系](#recursive-relationships)，即模型与自身存在关系。

关于第二个位置参数的细节，参见 [`ForeignKey.on_delete`](#django.db.models.ForeignKey.on_delete)。

`ForeignKey` 上会自动创建数据库索引。你可以通过将 [`db_index`](#django.db.models.Field.db_index) 设为 `False` 来禁用它。如果你创建外键是为了保证一致性而不是为了连接，或者你打算创建替代索引（如部分索引或多列索引），你可能想避免索引带来的开销。

#### 数据库表示

在背后，Django 会为字段名追加 `"_id"` 来创建其数据库列名。在上面的例子中，`Car` 模型的数据库表将有一个 `manufacturer_id` 列。你可以通过指定 [`db_column`](#django.db.models.Field.db_column) 来显式更改这一点，不过你的代码永远不必处理数据库列名（除非你编写自定义 SQL）。你始终处理的是模型对象的字段名。

#### 参数

[`ForeignKey`](#django.db.models.ForeignKey) 还接受其他参数，用于定义关系如何运作的细节。

**ForeignKey.on_delete**

当被 [`ForeignKey`](#django.db.models.ForeignKey) 引用的对象被删除时，引用它的对象需要更新。[`on_delete`](#django.db.models.ForeignKey.on_delete) 参数指定了如何完成这一更新，以及由 Django 还是由你的数据库进行更新。例如，如果你有一个可为空的 [`ForeignKey`](#django.db.models.ForeignKey)，并且希望在被引用对象被删除时由 Django 将其设为 `None`：

```python
user = models.ForeignKey(
    User,
    models.SET_NULL,
    blank=True,
    null=True,
)
```

[`on_delete`](#django.db.models.ForeignKey.on_delete) 的可能值列在下面。请从 [`django.db.models`](../../../topics/db/models/index.md#module-django.db.models) 导入它们。`DB_*` 变体使用数据库来阻止删除或更新引用对象，而其他值让 Django 执行相关操作。

数据库变体更高效，因为它们避免取回相关对象，但在使用 `DB_CASCADE` 时不会发送 `pre_delete` 和 `post_delete` 信号。

在同一个模型中以及彼此相关的模型中，数据库变体不能与 Python 变体（[`DO_NOTHING`](#django.db.models.DO_NOTHING) 除外）混用。

Django 6.1 中变更：

添加了对 `on_delete` 属性的 `DB_*` 变体的支持。

[`on_delete`](#django.db.models.ForeignKey.on_delete) 的可能值可在 [`django.db.models`](../../../topics/db/models/index.md#module-django.db.models) 中找到：

- **CASCADE[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/deletion.py#L22)**

  级联删除。Django 模拟 SQL 约束 `ON
  DELETE CASCADE` 的行为，并且也会删除包含该 [`ForeignKey`](#django.db.models.ForeignKey) 的对象。

  相关模型上不会调用 [`Model.delete()`](../instances/index.md#django.db.models.Model.delete)，但会为所有被删除的对象发送 [`pre_delete`](../../signals/index.md#django.db.models.signals.pre_delete) 和 [`post_delete`](../../signals/index.md#django.db.models.signals.post_delete) 信号。
- **DB_CASCADE**

  Django 6.1 中新增。

  级联删除。[`CASCADE`](#django.db.models.CASCADE) 的数据库层面版本：数据库删除被引用的行以及包含该 `ForeignKey` 的行。
- **PROTECT[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/deletion.py#L34)**

  通过引发 [`ProtectedError`](../../exceptions/index.md#django.db.models.ProtectedError)（[`django.db.IntegrityError`](../../exceptions/index.md#django.db.IntegrityError) 的子类）来阻止删除被引用的对象。
- **RESTRICT[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/deletion.py#L47)**

  通过引发 [`RestrictedError`](../../exceptions/index.md#django.db.models.RestrictedError)（[`django.db.IntegrityError`](../../exceptions/index.md#django.db.IntegrityError) 的子类）来阻止删除被引用的对象。与 [`PROTECT`](#django.db.models.PROTECT) 不同，如果被引用对象同时还通过 [`CASCADE`](#django.db.models.CASCADE) 关系引用了另一个在同一操作中被删除的不同对象，则允许删除该被引用对象。

  考虑这组模型：

  ```python
  class Artist(models.Model):
      name = models.CharField(max_length=10)

  class Album(models.Model):
      artist = models.ForeignKey(Artist, on_delete=models.CASCADE)

  class Song(models.Model):
      artist = models.ForeignKey(Artist, on_delete=models.CASCADE)
      album = models.ForeignKey(Album, on_delete=models.RESTRICT)
  ```

  即使删除 `Artist` 意味着要删除被 `Song` 引用的 `Album`，`Artist` 也可以被删除，因为 `Song` 也通过级联关系引用了 `Artist` 自身。例如：

  ```pycon
  >>> artist_one = Artist.objects.create(name="artist one")
  >>> artist_two = Artist.objects.create(name="artist two")
  >>> album_one = Album.objects.create(artist=artist_one)
  >>> album_two = Album.objects.create(artist=artist_two)
  >>> song_one = Song.objects.create(artist=artist_one, album=album_one)
  >>> song_two = Song.objects.create(artist=artist_one, album=album_two)
  >>> album_one.delete()
  # Raises RestrictedError.
  >>> artist_two.delete()
  # Raises RestrictedError.
  >>> artist_one.delete()
  (4, {'Song': 2, 'Album': 1, 'Artist': 1})
  ```
- **SET_NULL[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/deletion.py#L69)**

  将 [`ForeignKey`](#django.db.models.ForeignKey) 设为 null；只有当 [`null`](#django.db.models.Field.null) 为 `True` 时才能这样做。
- **DB_SET_NULL**

  Django 6.1 中新增。

  将 [`ForeignKey`](#django.db.models.ForeignKey) 的值设为 `NULL`。只有当 [`null`](#django.db.models.Field.null) 为 `True` 时才能这样做。[`SET_NULL`](#django.db.models.SET_NULL) 的数据库层面版本。
- **SET_DEFAULT[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/deletion.py#L76)**

  将 [`ForeignKey`](#django.db.models.ForeignKey) 设为其默认值；必须为该 [`ForeignKey`](#django.db.models.ForeignKey) 设置默认值。
- **DB_SET_DEFAULT**

  Django 6.1 中新增。

  将 [`ForeignKey`](#django.db.models.ForeignKey) 的值设为其 [`Field.db_default`](#django.db.models.Field.db_default) 值，该值必须已设置。如果被引用表中的某一行被删除，引用表中的外键值将被更新为其 [`Field.db_default`](#django.db.models.Field.db_default) 值。

  `DB_SET_DEFAULT` 在 MySQL 和 MariaDB 上不受支持。
- **SET()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/deletion.py#L52)**

  将 [`ForeignKey`](#django.db.models.ForeignKey) 设为传给 [`SET()`](#django.db.models.SET) 的值，或者如果传入的是可调用对象，则设为调用它的结果。在大多数情况下，需要传入可调用对象，以避免在导入 `models.py` 时执行查询：

  ```python
  from django.conf import settings
  from django.contrib.auth import get_user_model
  from django.db import models

  def get_sentinel_user():
      return get_user_model().objects.get_or_create(username="deleted")[0]

  class MyModel(models.Model):
      user = models.ForeignKey(
          settings.AUTH_USER_MODEL,
          on_delete=models.SET(get_sentinel_user),
      )
  ```
- **DO_NOTHING[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/deletion.py#L80)**

  不采取任何操作。如果你的数据库后端强制实施引用完整性，这将导致 [`IntegrityError`](../../exceptions/index.md#django.db.IntegrityError)，除非你手动向该数据库字段添加 SQL `ON DELETE` 约束。

**ForeignKey.limit_choices_to**

当使用 `ModelForm` 或管理后台渲染该字段时，为该字段的可用选项设置限制（默认情况下，查询集中的所有对象都可选择）。可以使用字典、[`Q`](../querysets/index.md#django.db.models.Q) 对象，或返回字典或 [`Q`](../querysets/index.md#django.db.models.Q) 对象的可调用对象。

例如：

```python
staff_member = models.ForeignKey(
    User,
    on_delete=models.CASCADE,
    limit_choices_to={"is_staff": True},
)
```

会使 `ModelForm` 上对应的字段只列出 `is_staff=True` 的 `User` 实例。这在 Django 管理后台中可能很有用。

例如，与 Python 的 `datetime` 模块结合使用来按日期范围限制选择时，可调用对象形式会很有帮助。例如：

```python
def limit_pub_date_choices():
    return {"pub_date__lte": datetime.date.today()}

limit_choices_to = limit_pub_date_choices
```

如果 `limit_choices_to` 是或返回一个 [`Q 对象`](../querysets/index.md#django.db.models.Q)（这对[复杂查询](../../../topics/db/queries/index.md#complex-lookups-with-q)很有用），那么仅当该字段没有列在模型 `ModelAdmin` 的 [`raw_id_fields`](../../contrib/admin/index.md#django.contrib.admin.ModelAdmin.raw_id_fields) 中时，它才会对管理后台中的可用选项产生影响。

> **备注**
>
> 如果为 `limit_choices_to` 使用了可调用对象，则每次实例化新表单时都会调用它。在模型被验证时（例如由管理命令或管理后台验证）也可能调用它。管理后台会构造查询集来在各种边缘情况下多次验证其表单输入，因此你的可调用对象有可能被调用多次。

**ForeignKey.related_name**

用于从相关对象反向指回此对象的关系名称。它也是 [`related_query_name`](#django.db.models.ForeignKey.related_query_name) 的默认值（用于从目标模型进行反向过滤的名称）。完整说明和示例参见[相关对象文档](../../../topics/db/queries/index.md#backwards-related-objects)。请注意，在[抽象模型](../../../topics/db/models/index.md#abstract-base-classes)上定义关系时你必须设置该值；并且这样做时可以使用[一些特殊语法](../../../topics/db/models/index.md#abstract-related-name)。

如果你希望 Django 不创建反向关系，请将 `related_name` 设为 `'+'` 或让它以 `'+'` 结尾。例如，这将确保 `User` 模型不会与此模型有反向关系：

```python
user = models.ForeignKey(
    User,
    on_delete=models.CASCADE,
    related_name="+",
)
```

**ForeignKey.related_query_name**

用于从目标模型进行反向过滤的名称。它默认为 [`related_name`](#django.db.models.ForeignKey.related_name) 的值，或（如果设置了）[`default_related_name`](../options/index.md#django.db.models.Options.default_related_name) 的值，否则默认为模型名称：

```python
# Declare the ForeignKey with related_query_name
class Tag(models.Model):
    article = models.ForeignKey(
        Article,
        on_delete=models.CASCADE,
        related_name="tags",
        related_query_name="tag",
    )
    name = models.CharField(max_length=255)

# That's now the name of the reverse filter
Article.objects.filter(tag__name="important")
```

与 [`related_name`](#django.db.models.ForeignKey.related_name) 一样，`related_query_name` 通过[一些特殊语法](../../../topics/db/models/index.md#abstract-related-name)支持应用标签和类插值。

**ForeignKey.to_field**

关系所指向的相关对象上的字段。默认情况下，Django 使用相关对象的主键。如果你引用其他字段，该字段必须设置 `unique=True`。

**ForeignKey.db_constraint**

控制是否应在数据库中为该外键创建约束。默认是 `True`，这几乎肯定是你想要的；将其设为 `False` 可能对数据完整性非常不利。话虽如此，以下是一些你可能想这样做的场景：

- 你有无效的历史遗留数据。
- 你在对数据库进行分片。

如果将其设为 `False`，访问不存在的相关对象将引发其 `DoesNotExist` 异常。

**ForeignKey.swappable**

控制当该 [`ForeignKey`](#django.db.models.ForeignKey) 指向可替换模型时迁移框架的反应。如果为 `True`——默认值——那么当该 [`ForeignKey`](#django.db.models.ForeignKey) 指向的模型与 `settings.AUTH_USER_MODEL`（或其他可替换模型配置）的当前值匹配时，该关系将在迁移中使用对配置的引用存储，而不是直接引用模型。

只有当您确定您的模型应始终指向替换进来的模型时，才应将其覆盖为 `False`——例如，如果它是一个专门为你的自定义用户模型设计的配置文件模型。

将其设为 `False` 并不意味着你可以引用即使已被替换掉的可替换模型——`False` 意味着用该 [`ForeignKey`](#django.db.models.ForeignKey) 创建的迁移将始终引用你指定的确切模型（因此，例如如果用户尝试使用你不支持的 `User` 模型运行，就会硬性失败）。

如有疑问，就保留其默认值 `True`。

### `ManyToManyField`

**class ManyToManyField(*to*, ***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/related.py#L1458)**

一个多对多关系。需要一个位置参数：模型所关联的类，其工作方式与 [`ForeignKey`](#django.db.models.ForeignKey) 完全相同，包括[递归](#recursive-relationships)和[惰性](#lazy-relationships)关系。

可以使用该字段的 [`RelatedManager`](../relations/index.md#django.db.models.fields.related.RelatedManager) 添加、移除或创建相关对象。

#### 数据库表示

在背后，Django 会创建一个中间连接表来表示多对多关系。默认情况下，该表名使用多对多字段的名称以及包含该字段的模型所对应的表名生成。由于某些数据库不支持超过一定长度的表名，这些表名会被自动截断并使用唯一性哈希，例如 `author_books_9cdf`。你可以使用 [`db_table`](#django.db.models.ManyToManyField.db_table) 选项手动提供连接表的名称。

#### 参数

[`ManyToManyField`](#django.db.models.ManyToManyField) 接受一组额外参数——全部是可选的——用于控制关系如何运作。

**ManyToManyField.related_name**

与 [`ForeignKey.related_name`](#django.db.models.ForeignKey.related_name) 相同。

**ManyToManyField.related_query_name**

与 [`ForeignKey.related_query_name`](#django.db.models.ForeignKey.related_query_name) 相同。

**ManyToManyField.limit_choices_to**

与 [`ForeignKey.limit_choices_to`](#django.db.models.ForeignKey.limit_choices_to) 相同。

**ManyToManyField.symmetrical**

仅用于在自身上定义 ManyToManyField 的情况。考虑以下模型：

```python
from django.db import models

class Person(models.Model):
    friends = models.ManyToManyField("self")
```

当 Django 处理此模型时，它会识别出该模型在自身上有一个 [`ManyToManyField`](#django.db.models.ManyToManyField)，因此它不会向 `Person` 类添加 `person_set` 属性。相反，该 [`ManyToManyField`](#django.db.models.ManyToManyField) 被假定为对称的——也就是说，如果我是你的朋友，那么你就是我的朋友。

如果你不希望在 `self` 上的多对多关系中保持对称，请将 [`symmetrical`](#django.db.models.ManyToManyField.symmetrical) 设为 `False`。这将强制 Django 为反向关系添加描述符，从而允许 [`ManyToManyField`](#django.db.models.ManyToManyField) 关系是非对称的。

**ManyToManyField.through**

Django 会自动生成一个表来管理多对多关系。不过，如果你想手动指定中间表，可以使用 [`through`](#django.db.models.ManyToManyField.through) 选项来指定表示你想使用的中间表的 Django 模型。

可以使用模型类直接指定 `through` 模型，也可以使用对模型类的[惰性引用](#lazy-relationships)。

此选项最常见的用途是当你想要[将额外数据关联到多对多关系](../../../topics/db/models/index.md#intermediary-manytomany)时。

> **备注**
>
> 使用中间模型的递归关系无法确定反向访问器名称，因为它们会相同。你需要为其中至少一个设置 [`related_name`](#django.db.models.ForeignKey.related_name)。如果你希望 Django 不创建反向关系，请将 `related_name` 设为 `'+'`。

> **中间模型中外键的顺序**
>
> 当使用中间模型在模型与其自身之间定义非对称多对多关系，且没有定义 [`through_fields`](#django.db.models.ManyToManyField.through_fields) 时，中间模型中的第一个外键将被视为代表 `ManyToManyField` 的源端，第二个则代表目标端。例如：
>
> ```python
> from django.db import models
>
>
> class Manufacturer(models.Model):
>     name = models.CharField(max_length=255)
>     clients = models.ManyToManyField(
>         "self", symmetrical=False, related_name="suppliers", through="Supply"
>     )
>
>
> class Supply(models.Model):
>     supplier = models.ForeignKey(
>         Manufacturer, models.CASCADE, related_name="supplies_given"
>     )
>     client = models.ForeignKey(
>         Manufacturer, models.CASCADE, related_name="supplies_received"
>     )
>     product = models.CharField(max_length=255)
> ```
>
> 这里，`Manufacturer` 模型以供应商的角色通过 `clients` 定义多对多关系。因此，在中间模型 `Supply` 中，`supplier` 外键（源端）必须位于 `client` 外键（目标端）之前。
>
> 在 `ManyToManyField` 上指定 [`through_fields=("supplier", "client")`](#django.db.models.ManyToManyField.through_fields) 可使 `through` 模型上外键的顺序变得无关紧要。

如果你没有指定显式的 `through` 模型，仍然有一个隐式的 `through` 模型类，你可以用它来直接访问为保存关联而创建的表。它有三个字段来链接模型：一个主键和两个外键。两个外键上有一个唯一约束。

如果源模型和目标模型不同，将生成以下字段：

- `id`：关系的主键。
- `<containing_model>_id`：声明 `ManyToManyField` 的模型的 `id`。
- `<other_model>_id`：`ManyToManyField` 所指向的模型的 `id`。

如果 `ManyToManyField` 从同一个模型指向同一个模型，将生成以下字段：

- `id`：关系的主键。
- `from_<model>_id`：指向该模型的实例（即源实例）的 `id`。
- `to_<model>_id`：关系所指向的实例（即目标模型实例）的 `id`。

该类可以像普通模型一样，用于查询给定模型实例的关联记录：

```python
Model.m2mfield.through.objects.all()
```

**ManyToManyField.through_fields**

仅在指定了自定义中间模型时使用。Django 通常会自动确定要使用中间模型的哪些字段来建立多对多关系。不过，考虑以下模型：

```python
from django.db import models

class Person(models.Model):
    name = models.CharField(max_length=50)

class Group(models.Model):
    name = models.CharField(max_length=128)
    members = models.ManyToManyField(
        Person,
        through="Membership",
        through_fields=("group", "person"),
    )

class Membership(models.Model):
    group = models.ForeignKey(Group, on_delete=models.CASCADE)
    person = models.ForeignKey(Person, on_delete=models.CASCADE)
    inviter = models.ForeignKey(
        Person,
        on_delete=models.CASCADE,
        related_name="membership_invites",
    )
    invite_reason = models.CharField(max_length=64)
```

`Membership` 有*两个*指向 `Person` 的外键（`person` 和 `inviter`），这使关系变得模糊，Django 无法知道该使用哪一个。在这种情况下，你必须像上面的例子那样，使用 `through_fields` 显式指定 Django 应使用哪些外键。

`through_fields` 接受一个 2 元组 `('field1', 'field2')`，其中 `field1` 是指向定义 [`ManyToManyField`](#django.db.models.ManyToManyField) 的模型的外键名称（本例中为 `group`），`field2` 是指向目标模型的外键名称（本例中为 `person`）。

当中间模型上对参与多对多关系的任一个（甚至两个）模型有多个外键时，你*必须*指定 `through_fields`。这也适用于使用中间模型且对模型有两个以上外键的[递归关系](#recursive-relationships)，或者你希望显式指定 Django 应使用哪两个外键的情况。

**ManyToManyField.db_table**

为存储多对多数据而创建的表名。如果没有提供，Django 将根据以下名称假定一个默认名称：定义关系的模型的表名，以及字段本身的名称。

**ManyToManyField.db_constraint**

控制是否应在数据库中为中间表中的外键创建约束。默认是 `True`，这几乎肯定是你想要的；将其设为 `False` 可能对数据完整性非常不利。话虽如此，以下是一些你可能想这样做的场景：

- 你有无效的历史遗留数据。
- 你在对数据库进行分片。

同时传入 `db_constraint` 和 `through` 是错误的。

**ManyToManyField.swappable**

控制当该 [`ManyToManyField`](#django.db.models.ManyToManyField) 指向可替换模型时迁移框架的反应。如果为 `True`——默认值——那么当该 [`ManyToManyField`](#django.db.models.ManyToManyField) 指向的模型与 `settings.AUTH_USER_MODEL`（或其他可替换模型配置）的当前值匹配时，该关系将在迁移中使用对配置的引用存储，而不是直接引用模型。

只有当您确定您的模型应始终指向替换进来的模型时，才应将其覆盖为 `False`——例如，如果它是一个专门为你的自定义用户模型设计的配置文件模型。

如有疑问，就保留其默认值 `True`。

[`ManyToManyField`](#django.db.models.ManyToManyField) 不支持 [`validators`](#django.db.models.Field.validators)。

[`null`](#django.db.models.Field.null) 没有效果，因为在数据库层面无法要求关系必须存在。

### `OneToOneField`

**class OneToOneField(*to*, *on_delete*, *parent_link=False*, ***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/related.py#L1351)**

一个一对一关系。从概念上讲，这类似于带 [`unique=True`](#django.db.models.Field.unique) 的 [`ForeignKey`](#django.db.models.ForeignKey)，但关系的“反向”侧将直接返回单个对象。

这最常用作以某种方式“扩展”另一个模型的模型的主键；例如，[多表继承](../../../topics/db/models/index.md#multi-table-inheritance)就是通过从子模型到父模型添加一个隐式一对一关系来实现的。

需要一个位置参数：模型将要关联的类。其工作方式与 [`ForeignKey`](#django.db.models.ForeignKey) 完全相同，包括所有关于[递归](#recursive-relationships)和[惰性](#lazy-relationships)关系的选项。

如果你没有为 `OneToOneField` 指定 [`related_name`](#django.db.models.ForeignKey.related_name) 参数，Django 将使用当前模型的小写名称作为默认值。

在下面的例子中：

```python
from django.conf import settings
from django.db import models

class MySpecialUser(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
    )
    supervisor = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="supervisor_of",
    )
```

你得到的 `User` 模型将具有以下属性：

```pycon
>>> user = User.objects.get(pk=1)
>>> hasattr(user, "myspecialuser")
True
>>> hasattr(user, "supervisor_of")
True
```

如果相关表中不存在对应条目，访问反向关系时会引发 `RelatedObjectDoesNotExist` 异常。它是目标模型的 [`Model.DoesNotExist`](../class/index.md#django.db.models.Model.DoesNotExist) 异常的子类，可以作为反向访问器的属性访问。例如，如果某个用户没有 `MySpecialUser` 指定的主管：

```python
try:
    user.supervisor_of
except User.supervisor_of.RelatedObjectDoesNotExist:
    pass
```

此外，`OneToOneField` 接受 [`ForeignKey`](#django.db.models.ForeignKey) 接受的所有额外参数，外加一个额外参数：

**OneToOneField.parent_link**

当为 `True` 且用在一个继承自另一个[具体模型](../../../glossary/index.md#term-concrete-model)的模型中时，表示该字段应用作指回父类的链接，而不是本来会由子类化隐式创建的额外 `OneToOneField`。

`OneToOneField` 的用法示例参见[一对一关系](../../../topics/db/examples/one_to_one/index.md)。

### 惰性关系

惰性关系允许通过模型的名称（以字符串形式）来引用模型，或创建递归关系。字符串可以在任何关系字段中用作第一个参数，以惰性地引用模型。惰性引用可以是[递归的](#recursive-relationships)、[相对的](#relative-relationships)或[绝对的](#absolute-relationships)。

#### 递归

要定义模型引用自身的关系，请使用 `"self"` 作为关系字段的第一个参数：

```python
from django.db import models

class Manufacturer(models.Model):
    name = models.TextField()
    suppliers = models.ManyToManyField("self", symmetrical=False)
```

在[抽象模型](../../../topics/db/models/index.md#abstract-base-classes)中使用时，递归关系会解析为每个具体子类引用自身。

#### 相对

当需要与尚未定义的模型创建关系时，可以通过其名称而不是模型对象本身来引用它：

```python
from django.db import models

class Car(models.Model):
    manufacturer = models.ForeignKey(
        "Manufacturer",
        on_delete=models.CASCADE,
    )

class Manufacturer(models.Model):
    name = models.TextField()
    suppliers = models.ManyToManyField("self", symmetrical=False)
```

在[抽象模型](../../../topics/db/models/index.md#abstract-base-classes)上以这种方式定义的关系，会在模型被用作具体模型子类化时解析，并且不相对于抽象模型的 `app_label`：

**products/models.py**

```python
from django.db import models

class AbstractCar(models.Model):
    manufacturer = models.ForeignKey("Manufacturer", on_delete=models.CASCADE)

    class Meta:
        abstract = True
```

**production/models.py**

```python
from django.db import models
from products.models import AbstractCar

class Manufacturer(models.Model):
    name = models.TextField()

class Car(AbstractCar):
    pass
```

在这个例子中，`Car.manufacturer` 关系将解析为 `production.Manufacturer`，因为它指向定义在 `production/models.py` 文件中的具体模型。

> **带相对引用的可复用模型**
>
> 相对引用允许创建可复用的抽象模型，其关系可以在不同应用的不同子类中解析为被引用模型的不同实现。

#### 绝对

绝对引用使用模型的 `app_label` 和类名来指定模型，从而允许跨不同应用引用模型。这类惰性关系也有助于解决循环导入。

例如，如果 `Manufacturer` 模型定义在另一个名为 `thirdpartyapp` 的应用中，可以这样引用它：

```python
class Car(models.Model):
    manufacturer = models.ForeignKey(
        "thirdpartyapp.Manufacturer",
        on_delete=models.CASCADE,
    )
```

绝对引用始终指向同一个模型，即使在[抽象模型](../../../topics/db/models/index.md#abstract-base-classes)中使用也是如此。

## 字段 API 参考

**class Field[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L128)**

`Field` 是一个表示数据库表列的抽象类。Django 使用字段来创建数据库表（[`db_type()`](#django.db.models.Field.db_type)）、将 Python 类型映射到数据库（[`get_prep_value()`](#django.db.models.Field.get_prep_value)）以及反向映射（[`from_db_value()`](#django.db.models.Field.from_db_value)）。

因此，字段是多个 Django API 中的基础部分，尤其是 [`Model`](../instances/index.md#django.db.models.Model) 和 [`QuerySet`](../querysets/index.md#django.db.models.query.QuerySet) API。

在模型中，字段被实例化为类属性，表示一个特定的表列，参见[模型](../../../topics/db/models/index.md)。它具有 [`null`](#django.db.models.Field.null) 和 [`unique`](#django.db.models.Field.unique) 等属性，以及 Django 用来把字段值映射到数据库特定值的方法。

`Field` 是 [`RegisterLookupMixin`](../lookups/index.md#django.db.models.lookups.RegisterLookupMixin) 的子类，因此 [`Transform`](../lookups/index.md#django.db.models.Transform) 和 [`Lookup`](../lookups/index.md#django.db.models.Lookup) 都可以注册到它上面，以用于 `QuerySet`（例如 `field_name__exact="foo"`）。所有[内置查找](../querysets/index.md#field-lookups)默认都已注册。

Django 的所有内置字段（例如 [`CharField`](#django.db.models.CharField)）都是 `Field` 的特定实现。如果你需要自定义字段，可以子类化任何内置字段，或从头编写一个 `Field`。无论哪种情况，都请参见[如何创建自定义模型字段](../../../howto/custom-model-fields/index.md)。

**description**

字段的详细描述，例如用于 [`django.contrib.admindocs`](../../contrib/admin/admindocs/index.md#module-django.contrib.admindocs) 应用。

描述可以采用以下形式：

```python
description = _("String (up to %(max_length)s)")
```

其中参数从字段的 `__dict__` 插值而来。

**descriptor_class**

一个实现[描述符协议](https://docs.python.org/3/reference/datamodel.html#descriptors)的类，它被实例化并赋值给模型实例属性。构造函数必须接受单个参数，即 `Field` 实例。覆盖此类的属性可以自定义获取和设置行为。

为了把 `Field` 映射到数据库特定类型，Django 公开了若干方法：

**get_internal_type()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L1023)**

返回一个为后端特定目的命名该字段的字符串。默认情况下，它返回类名。

关于在自定义字段中的用法，参见[模拟内置字段类型](../../../howto/custom-model-fields/index.md#emulating-built-in-field-types)。

**db_type(*connection*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L897)**

返回 [`Field`](#django.db.models.Field) 的数据库列数据类型，并考虑 `connection`。

关于在自定义字段中的用法，参见[自定义数据库类型](../../../howto/custom-model-fields/index.md#custom-database-types)。

**rel_db_type(*connection*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L928)**

返回诸如 `ForeignKey` 和 `OneToOneField` 等指向该 [`Field`](#django.db.models.Field) 的字段的数据库列数据类型，并考虑 `connection`。

关于在自定义字段中的用法，参见[自定义数据库类型](../../../howto/custom-model-fields/index.md#custom-database-types)。

Django 需要与数据库后端和字段交互主要有三种情况：

- 查询数据库时（Python 值 -> 数据库后端值）
- 从数据库加载数据时（数据库后端值 -> Python 值）
- 保存到数据库时（Python 值 -> 数据库后端值）

查询时，使用 [`get_db_prep_value()`](#django.db.models.Field.get_db_prep_value) 和 [`get_prep_value()`](#django.db.models.Field.get_prep_value)：

**get_prep_value(*value*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L1030)**

`value` 是模型属性的当前值，该方法应返回已准备好用作查询参数的数据。

用法参见[将 Python 对象转换为查询值](../../../howto/custom-model-fields/index.md#converting-python-objects-to-query-values)。

**get_db_prep_value(*value*, *connection*, *prepared=False*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L1036)**

将 `value` 转换为后端特定的值。默认情况下，如果 `prepared=True`，它返回 `value`，否则返回 [`get_prep_value(value)`](#django.db.models.Field.get_prep_value)。

用法参见[将查询值转换为数据库值](../../../howto/custom-model-fields/index.md#converting-query-values-to-database-values)。

加载数据时，使用 [`from_db_value()`](#django.db.models.Field.from_db_value)：

**from_db_value(*value*, *expression*, *connection*)**

将由数据库返回的值转换为 Python 对象。它是 [`get_prep_value()`](#django.db.models.Field.get_prep_value) 的逆操作。

大多数内置字段不使用此方法，因为数据库后端已经返回正确的 Python 类型，或者后端本身完成了转换。

`expression` 与 `self` 相同。

用法参见[将值转换为 Python 对象](../../../howto/custom-model-fields/index.md#converting-values-to-python-objects)。

> **备注**
>
> 出于性能原因，对不需要该操作的字段（所有 Django 字段），`from_db_value` 并未实现为空操作。因此，你不能在你的定义中调用 `super`。

保存时，使用 [`pre_save()`](#django.db.models.Field.pre_save) 和 [`get_db_prep_save()`](#django.db.models.Field.get_db_prep_save)：

**get_db_prep_save(*value*, *connection*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L1047)**

与 [`get_db_prep_value()`](#django.db.models.Field.get_db_prep_value) 相同，但当字段值必须被*保存*到数据库时调用。默认返回 [`get_db_prep_value()`](#django.db.models.Field.get_db_prep_value)。

**pre_save(*model_instance*, *add*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L1026)**

在 [`get_db_prep_save()`](#django.db.models.Field.get_db_prep_save) 之前调用的方法，用于在保存前准备值（例如用于 [`DateField.auto_now`](#django.db.models.DateField.auto_now)）。

`model_instance` 是此字段所属的实例，`add` 表示该实例是否是首次保存到数据库。

它应返回 `model_instance` 上该字段对应属性的值。属性名在 `self.attname` 中（这是由 [`Field`](#django.db.models.Field) 设置的）。

用法参见[保存前预处理值](../../../howto/custom-model-fields/index.md#preprocessing-values-before-saving)。

字段经常以另一种类型接收它们的值，要么来自序列化，要么来自表单。

**to_python(*value*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L798)**

将值转换为正确的 Python 对象。它充当 [`value_to_string()`](#django.db.models.Field.value_to_string) 的逆操作，并且在 [`clean()`](../instances/index.md#django.db.models.Model.clean) 中也会被调用。

用法参见[将值转换为 Python 对象](../../../howto/custom-model-fields/index.md#converting-values-to-python-objects)。

除了保存到数据库之外，字段还需要知道如何序列化其值：

**value_from_object(*obj*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L1191)**

返回给定模型实例的该字段的值。

此方法常被 [`value_to_string()`](#django.db.models.Field.value_to_string) 使用。

**value_to_string(*obj*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L1127)**

将 `obj` 转换为字符串。用于序列化该字段的值。

用法参见[转换字段数据以便序列化](../../../howto/custom-model-fields/index.md#converting-model-field-to-serialization)。

使用[模型表单](../../../topics/forms/modelforms/index.md)时，`Field` 需要知道它应由哪个表单字段来表示：

**formfield(*form_class=None*, *choices_form_class=None*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L1142)**

返回该字段在 [`ModelForm`](../../../topics/forms/modelforms/index.md#django.forms.ModelForm) 中默认使用的 [`django.forms.Field`](../../forms/fields/index.md#django.forms.Field)。

如果覆盖 [`formfield()`](#django.db.models.Field.formfield) 使其返回 `None`，该字段会从 [`ModelForm`](../../../topics/forms/modelforms/index.md#django.forms.ModelForm) 中排除。

默认情况下，如果 `form_class` 和 `choices_form_class` 都为 `None`，它使用 [`CharField`](../../forms/fields/index.md#django.forms.CharField)。如果字段有 [`choices`](#django.db.models.Field.choices) 且未指定 `choices_form_class`，它使用 [`TypedChoiceField`](../../forms/fields/index.md#django.forms.TypedChoiceField)。

用法参见[为模型字段指定表单字段](../../../howto/custom-model-fields/index.md#specifying-form-field-for-model-field)。

**deconstruct()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/fields/__init__.py#L605)**

返回一个 4 元组，其中包含足以重建该字段的信息：

1. 字段在模型上的名称。
2. 字段的导入路径（例如 `"django.db.models.IntegerField"`）。这应该是最可移植的版本，因此不那么具体的可能更好。
3. 位置参数列表。
4. 关键字参数字典。

对于 1.7 之前的字段，必须添加此方法才能使用[迁移](../../../topics/migrations/index.md)迁移其数据。

## 注册和获取查找

`Field` 实现了[查找注册 API](../lookups/index.md#lookup-registration-api)。该 API 可用于自定义某个字段类及其实例可用的查找，以及如何从字段获取查找。

# 字段属性参考

每个 `Field` 实例都包含若干允许内省其行为的属性。当你需要编写依赖字段功能的代码时，请使用这些属性，而不是 `isinstance` 检查。这些属性可以与 [Model._meta API](../meta/index.md#model-meta-field-api) 结合使用，以缩小对特定字段类型的搜索范围。自定义模型字段应实现这些标志。

## 字段的属性

**Field.auto_created**

布尔标志，指示字段是否自动创建，例如模型继承所使用的 `OneToOneField`。

**Field.concrete**

布尔标志，指示字段是否有关联的数据库列。

**Field.hidden**

布尔标志，指示字段是否被隐藏，并且默认不应由 [`Options.get_fields()`](../meta/index.md#django.db.models.options.Options.get_fields) 返回。一个例子是 `related_name` 以 `'+'` 开头的 [`ForeignKey`](#django.db.models.ForeignKey) 的反向字段。

**Field.is_relation**

布尔标志，指示字段是否为实现其功能而包含对一个或多个其他模型的引用（例如 `ForeignKey`、`ManyToManyField`、`OneToOneField` 等）。

**Field.model**

返回定义该字段的模型。如果字段定义在某个模型的超类上，`model` 将指向超类，而不是实例的类。

## 带关系字段的属性

这些属性用于查询关系的基数和其他细节。这些属性存在于所有字段上；不过，只有当字段是关系类型（[`Field.is_relation=True`](#django.db.models.Field.is_relation)）时，它们才会有布尔值（而不是 `None`）。

**Field.many_to_many**

布尔标志，如果字段有多对多关系则为 `True`，否则为 `False`。Django 内置字段中唯一为 `True` 的是 `ManyToManyField`。

**Field.many_to_one**

布尔标志，如果字段有多对一关系（例如 `ForeignKey`）则为 `True`，否则为 `False`。

**Field.one_to_many**

布尔标志，如果字段有一对多关系（例如 `GenericRelation` 或 `ForeignKey` 的反向）则为 `True`，否则为 `False`。

**Field.one_to_one**

布尔标志，如果字段有一对一关系（例如 `OneToOneField`）则为 `True`，否则为 `False`。

**Field.related_model**

指向字段所关联的模型。例如 `ForeignKey(Author, on_delete=models.CASCADE)` 中的 `Author`。`GenericForeignKey` 的 `related_model` 始终为 `None`。
