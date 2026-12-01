---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/backend/orm.html
source_hash: sha256:4bed21ddf378621f2204b7080c51071655782190de58a753a15bd0529387ec79
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# ORM API

- [更新日志](./orm/changelog.md)

<a id="models"></a>

## 模型

模型字段被定义为模型本身的属性：

```
from odoo import models, fields
class AModel(models.Model):
    _name = 'a.model.name'

    field1 = fields.Char()
```

> **警告**
> 这意味着不能定义同名的字段和方法，最后一个将静默覆盖前面的内容。

默认情况下，字段的标签（用户可见名称）是字段名称的首字母大写版本，可以使用`string`参数覆盖它。

```
field2 = fields.Integer(string="Field Label")
```

有关字段类型和参数的列表，请参见[字段参考](#reference-fields)。

默认值被定义为字段上的参数，可以是一个值：

```
name = fields.Char(default="a value")
```

也可以是一个用于计算默认值的函数，该函数应返回该值：

```
def _default_name(self):
    return self.get_value()

name = fields.Char(default=lambda self: self._default_name())
```

**API**

`class odoo.models.BaseModel`

Odoo模型的基类。

Odoo模型通过继承以下之一来创建：

- [`Model`](#odoo.models.Model)适用于常规持久化到数据库的模型
- [`TransientModel`](#odoo.models.TransientModel)适用于临时数据，这些数据存储在数据库中但会定期自动清理
- [`AbstractModel`](#odoo.models.AbstractModel)适用于抽象超类，旨在由多个继承模型共享

系统会为每个数据库自动实例化每个模型一次。这些实例表示每个数据库上可用的模型，并取决于该数据库上安装了哪些模块。每个实例的实际类由创建并继承自相应模型的Python类构建而成。

每个模型实例都是一个“记录集”，即该模型的记录的有序集合。记录集由诸如[`browse()`](#odoo.models.Model.browse)、[`search()`](#odoo.models.Model.search)之类的方法或字段访问返回。记录没有显式表示：一条记录被表示为包含一条记录的记录集。

要创建一个不应被实例化的类，可以将[`_register`](#odoo.models.BaseModel._register)属性设置为False。

`_auto: bool = False`

是否应创建数据库表。如果设置为`False`，请覆盖`init()`以创建数据库表。

对于抽象模型，自动默认为`True`。

要创建一个没有任何表的模型，请继承自[`AbstractModel`](#odoo.models.AbstractModel)。

`_log_access`

ORM是否应自动生成和更新[访问日志字段](#reference-fields-automatic-log-access)。

默认为为[`_auto`](#odoo.models.BaseModel._auto)所设置的值。

`_table: str = ''`

如果[`_auto`](#odoo.models.BaseModel._auto)为真，模型所使用的SQL表名

`_register: bool = False`

注册表可见性

`_abstract: bool = True`

该模型是否为*抽象*。

> **另见**
> [`AbstractModel`](#odoo.models.AbstractModel)

`_transient: bool = False`

该模型是否为*临时*。

> **另见**
> [`TransientModel`](#odoo.models.TransientModel)

`_name: str = None`

模型名称（点表示法，模块命名空间）

`_description: str | None = None`

模型的非正式名称

`_inherit: str | list[str] | tuple[str, ...] = ()`

Python继承的模型：

- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)或[list](https://docs.python.org/3/library/stdtypes.html#list)([str](https://docs.python.org/3/library/stdtypes.html#str))或[tuple](https://docs.python.org/3/library/stdtypes.html#tuple)([str](https://docs.python.org/3/library/stdtypes.html#str))

> **注意**
> - 如果设置了[`_name`](#odoo.models.BaseModel._name)，则为要继承的父模型的名称
> - 如果未设置[`_name`](#odoo.models.BaseModel._name)，则为要就地扩展的单个模型的名称

`_inherits: frozendict[str, str] = {}`

字典{‘parent_model’：‘m2o_field’}，将父业务对象的`_name`映射到要使用的相应外键字段的名称：

```
_inherits = {
    'a.model': 'a_field_id',
    'b.model': 'b_field_id'
}
```

实现基于组合的继承：新模型公开被继承模型的所有字段，但不存储其中任何字段：值本身仍存储在关联的记录上。

> **警告**
> 如果在`_inherits`的模型中定义了多个同名的字段，则继承的字段将对应于最后一个（按继承列表顺序）。

`_rec_name: str | None = None`

用于标记记录的字段，默认为`name`

`_order: str = 'id'`

搜索结果的默认排序字段

`_check_company_auto: bool = False`

在写入和创建时，调用`_check_company`以确保具有`check_company=True`属性的关系字段的公司一致性。

`_parent_name: str = 'parent_id'`

用作父字段的many2one字段

`_parent_store: bool = False`

设置为True以计算parent_path字段。

与[`parent_path`](#odoo.models.Model.parent_path)字段一起，为记录的树结构设置索引存储，以便使用`child_of`和`parent_of`域运算符对当前模型的记录启用更快的分层查询。

`_fold_name: str = 'fold'`

用于确定看板视图中折叠分组的字段

### AbstractModel

`odoo.models.AbstractModel`

[`odoo.orm.models.BaseModel`](#odoo.models.BaseModel)的别名

<a id="model"></a>

### Model

`class odoo.models.Model(env: Environment, ids: tuple[IdType, ...], prefetch_ids: Reversible[IdType])`

常规持久化到数据库的Odoo模型的主超类。

Odoo模型通过继承此类来创建：

```
class ResUsers(Model):
    ...
```

系统稍后将为每个数据库（安装了该类的模块的数据库）实例化该类一次。

`_auto: bool = True`

是否应创建数据库表。如果设置为`False`，请覆盖`init()`以创建数据库表。

对于抽象模型，自动默认为`True`。

要创建一个没有任何表的模型，请继承自[`AbstractModel`](#odoo.models.AbstractModel)。

`_abstract: typing.Literal[False] = False`

该模型是否为*抽象*。

> **另见**
> [`AbstractModel`](#odoo.models.AbstractModel)

### TransientModel

`class odoo.models.TransientModel(env: Environment, ids: tuple[IdType, ...], prefetch_ids: Reversible[IdType])`

用于临时记录的模型超类，旨在临时持久保存，并定期清理。

TransientModel通过访问控制列表和记录规则，使用与常规[`Model`](#odoo.models.Model)相同的访问权限机制。

`_transient_max_count = 0`

临时记录的最大数量，如果为`0`则无限制

`_transient_max_hours = 1.0`

最大空闲生存期（以小时为单位），如果为`0`则无限制

`_transient_vacuum()`

清理临时记录。

每当达到[`_transient_max_count`](#odoo.models.TransientModel._transient_max_count)或[`_transient_max_hours`](#odoo.models.TransientModel._transient_max_hours)条件（如果有）时，从临时模型的表中取消关联旧记录。

实际清理每5分钟只会发生一次。这意味着可以频繁调用此方法（例如，每当创建新记录时）。

同时启用max_hours和max_count的示例：

假设max_hours＝0.2（即12分钟），max_count＝20，表中有55行，其中10行在最近5分钟内创建／更改，另有12行在5至10分钟前创建／更改，其余行在12分钟前创建／更改。

- 基于期限的清理将保留在最近12分钟内创建／更改的22行
- 基于数量的清理将再清除12行。而不仅仅是2行，否则每次新增都会立即导致再次达到最大值。
- 在最近5分钟内创建／更改的10行将不会被删除

<a id="fields"></a>

## 字段

`class odoo.fields.Field`

字段描述符包含字段定义，并管理记录上相应字段的访问和赋值。实例化字段时可以提供以下属性：

- **参数** —
- **string** ([*str*](https://docs.python.org/3/library/stdtypes.html#str))——用户看到的字段标签；如果未设置，ORM将采用类中的字段名称（首字母大写）。
- **help** ([*str*](https://docs.python.org/3/library/stdtypes.html#str))——用户看到的字段提示框
- **readonly** ([*bool*](https://docs.python.org/3/library/functions.html#bool))——字段是否为只读（默认为`False`）这只对UI有影响。在代码中对字段的任何赋值都有效（如果字段是存储字段或可逆字段）。
- **required** ([*bool*](https://docs.python.org/3/library/functions.html#bool))——字段的值是否为必需（默认为`False`）
- **index** ([*str*](https://docs.python.org/3/library/stdtypes.html#str))——字段是否在数据库中建立索引，以及索引的种类。注意：这对非存储字段和虚拟字段没有影响。可能的值为：
- `"btree"`或`True`：标准索引，适用于many2one
- `"btree_not_null"`：不含NULL值的BTREE索引（当大多数` values are NULL, or when NULL is never searched for`时有用，或从不搜索NULL时有用）
- `"trigram"`：带三元组的广义倒排索引（GIN）（适用于全文搜索）
- `None`或`False`：无索引（默认）
- **default** (*value**or**callable*)——字段的默认值；它可以是静态值，也可以是接受记录集并返回值的函数；使用`default=None`丢弃该字段的默认值
- **groups** ([*str*](https://docs.python.org/3/library/stdtypes.html#str))——以逗号分隔的组xml编号列表（字符串）；这仅将字段访问限制为给定组的用户
- **company_dependent** ([*bool*](https://docs.python.org/3/library/functions.html#bool))——字段值是否依赖于当前公司；该值作为jsonb字典存储在模型表上，以公司编号作为键。存储在模型ir.default中的字段默认值用作jsonb字典中未指定值的后备。
- **copy** ([*bool*](https://docs.python.org/3/library/functions.html#bool))——复制记录时是否应复制字段值（对于普通字段默认为`True`，对于`one2many`和计算字段，包括属性字段和关联字段，默认为`False`）
- **store** ([*bool*](https://docs.python.org/3/library/functions.html#bool))——字段是否存储在数据库中（默认：`True`，计算字段为`False`）
- **default_export_compatible** ([*bool*](https://docs.python.org/3/library/functions.html#bool))——在兼容导入的导出中是否必须默认导出该字段
- **search** ([*str*](https://docs.python.org/3/library/stdtypes.html#str))——实现字段上搜索的方法的名称。该方法接受运算符和值。在调用此函数之前会运行基本域优化。例如，所有`'='`都会被转换为`'in'`，并且布尔字段条件会被处理为运算符为`'in'`／`'not in'`且值为`[True]`。如果不支持该运算符，该方法应`return NotImplemented`。在这种情况下，ORM可以尝试使用其他语义等效的运算符来调用它。例如，如果其对应的否定运算符未实现，则尝试使用肯定运算符。该方法必须返回一个[搜索域](#reference-orm-domains)，用于替换其域中的`(field, operator, value)`。注意，存储字段实际上可以具有搜索方法。将调用搜索方法来重写条件。例如，这可能有助于清理条件中使用的值。

```python
def _search_partner_ref(self, operator, value):
    if operator not in ('in', 'like'):
        return NotImplemented
    ...  # add your logic here, example
    return Domain('partner_id.ref', operator, value)
```

**聚合**

- **参数** —
- **aggregator** ([*str*](https://docs.python.org/3/library/stdtypes.html#str))——在使用“分组依据”功能时，网络客户端在此字段上使用的默认聚合函数。支持的聚合器有：
- `count`：行数
- `count_distinct`：不同行数
- `bool_and`：如果所有值都为真则为真，否则为假
- `bool_or`：如果至少一个值为真则为真，否则为假
- `max`：所有值中的最大值
- `min`：所有值中的最小值
- `avg`：所有值的平均值（算术平均数）
- `sum`：所有值的总和
- **group_expand** ([*str*](https://docs.python.org/3/library/stdtypes.html#str))——在看板／列表／甘特视图中按当前字段分组时用于展开结果的函数。对于选择字段，`group_expand=True`会自动展开所有选择键的分组。

```python
@api.model
def _read_group_selection_field(self, values, domain):
    return ['choice1', 'choice2', ...] # available selection choices.

@api.model
def _read_group_many2one_field(self, records, domain):
    return records + self.search([custom_domain])
```

**计算字段**

- **参数** —
- **compute** ([*str*](https://docs.python.org/3/library/stdtypes.html#str))——计算该字段的方法的名称
> **另见**
> [高级字段／计算字段](#reference-fields-compute)
- **precompute** ([*bool*](https://docs.python.org/3/library/functions.html#bool))——字段是否应在数据库中插入记录之前计算。当字段可以在插入记录之前计算时，应手动将某些字段指定为precompute=True。（例如，避免基于search/_read_group的统计字段），关联到上一条记录的many2one，…（默认为`False`）
> **警告**
> 仅当未向create()提供显式值和默认值时才会发生预计算。这意味着即使字段被指定为precompute=True，默认值也会禁用预计算。
>
> 如果给定模型的记录不是批量创建的，预计算字段可能会适得其反。考虑逐条创建多条记录的情况。如果字段未预计算，它通常会在flush()时批量计算，预取机制将有助于提高计算效率。另一方面，如果字段已预计算，计算将逐条进行，因此无法利用预取机制。
>
> 根据上述说明，预计算字段对于one2many的行可能很有用，这些行通常由ORM本身批量创建，前提是它们是通过写入包含它们的记录来创建的。
- **compute_sudo** ([*bool*](https://docs.python.org/3/library/functions.html#bool))——字段是否应作为超级用户重新计算以绕过访问权限（对于存储字段默认为`True`，对于非存储字段默认为`False`）
- **recursive** ([*bool*](https://docs.python.org/3/library/functions.html#bool))——字段是否具有递归依赖（字段`X`具有类似`parent_id.X`的依赖）；声明字段为递归必须是显式的，以保证重新计算正确
- **inverse** ([*str*](https://docs.python.org/3/library/stdtypes.html#str))——对字段求逆的方法的名称（可选）
- **related** ([*str*](https://docs.python.org/3/library/stdtypes.html#str))——字段名称序列
> **另见**
> [高级字段／关联字段](#reference-fields-related)

### 基础字段

`class odoo.fields.Boolean`

封装[`bool`](https://docs.python.org/3/library/functions.html#bool)。

`class odoo.fields.Char`

基本字符串字段，可以限制长度，通常在客户端中显示为单行字符串。

- **参数** — - **size**（[*int*](https://docs.python.org/3/library/functions.html#int)）–为该字段存储的值的最大尺寸 - **trim**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）–声明该值是否会被去除首尾空格（默认情况下为`True`）。请注意，去除首尾空格操作同时由服务端代码和网页客户端应用。这可确保导入的数据与用户界面输入的数据之间行为一致。 - 网页客户端在用户界面中的写入／创建流程中对用户输入进行去除首尾空格处理。 - 服务端在导入期间（在`base_import`中）对值进行去除首尾空格处理，以避免经去除首尾空格的表单输入与存储的数据库值之间出现差异。 - **translate**（[*bool*](https://docs.python.org/3/library/functions.html#bool)*或**callable*）–启用该字段值的翻译；使用`translate=True`可整体翻译字段值；`translate`也可以是可调用对象，使得`translate(callback, value)`通过使用`callback(term)`检索词条的翻译来翻译`value`。
`class odoo.fields.Float`
封装[`float`](https://docs.python.org/3/library/functions.html#float)。
精度位数由（可选的）`digits`属性给出。
- **参数** — - **digits**（[*tuple*](https://docs.python.org/3/library/stdtypes.html#tuple)*（*[*int*](https://docs.python.org/3/library/functions.html#int)*，*[*int*](https://docs.python.org/3/library/functions.html#int)*）或*[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–一对（总数，小数位数）或引用`DecimalPrecision`记录名称的字符串。 - **min_display_digits**（[*int*](https://docs.python.org/3/library/functions.html#int)*或*[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–一个整数或引用`DecimalPrecision`记录名称的字符串。表示在用户界面中显示的最少小数位数。因此，如果其等于3： - `3.1`将显示为`'3.100'`。 - `3.1234`将显示为`'3.1234'`。
当浮点数是与计量单位相关联的数量时，使用正确的工具以正确的精度比较或舍入值非常重要。
`Float`类为此提供了一些静态方法：
`round()`用于以给定的精度舍入浮点数。`is_zero()`用于检查浮点数在给定的精度下是否等于零。`compare()`用于以给定的精度比较两个浮点数。
要以计量单位的精度舍入数量：
```
fields.Float.round(self.product_uom_qty, precision_rounding=self.product_uom_id.rounding)
```
要以计量单位的精度检查数量是否为零：
```
fields.Float.is_zero(self.product_uom_qty, precision_rounding=self.product_uom_id.rounding)
```
要比较两个数量：
```
field.Float.compare(self.product_uom_qty, self.qty_done, precision_rounding=self.product_uom_id.rounding)
```
出于历史原因，比较辅助函数使用__cmp__语义，因此，正确、惯用的使用该辅助函数的方式如下：
> 如果result==0，则第一个和第二个浮点数相等；如果result<0，则第一个浮点数小于第二个；如果result>0，则第一个浮点数大于第二个。
`class odoo.fields.Integer`
封装[`int`](https://docs.python.org/3/library/functions.html#int)。
### 高级字段
`class odoo.fields.Binary`
封装二进制内容（例如文件）。
- **参数** — **attachment**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）–该字段应存储为`ir_attachment`还是存储在模型的表的列中（默认为`True`）。
`class odoo.fields.Html`
封装HTML代码内容。
- **参数** — - **sanitize**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）–值是否必须被清理（默认为`True`） - **sanitize_overridable**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）–属于`base.group_sanitize_override`组的用户是否可以绕过清理（默认为`False`） - **sanitize_tags**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）–是否清理标签（仅接受属性的白名单，默认为`True`） - **sanitize_attributes**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）–是否清理属性（仅接受属性的白名单，默认为`True`） - **sanitize_style**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）–是否清理样式属性（默认为`False`） - **sanitize_conditional_comments**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）–是否删除条件注释。（默认为`True`） - **sanitize_output_method**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）–使用HTML还是XHTML进行清理（默认为`html`） - **strip_style**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）–是否去除样式属性（已移除，因此不会被清理，默认为`False`） - **strip_classes**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）–是否去除类属性（默认为`False`）
`class odoo.fields.Image`
封装图像，扩展[`Binary`](#odoo.fields.Binary)。
如果图像尺寸大于`max_width`／`max_height`像素限制，图像将按保持纵横比的方式调整尺寸至该限制。
- **参数** — - **max_width**（[*int*](https://docs.python.org/3/library/functions.html#int)）–图像的最大宽度（默认为`0`，无限制） - **max_height**（[*int*](https://docs.python.org/3/library/functions.html#int)）–图像的最大高度（默认为`0`，无限制） - **verify_resolution**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）–是否应验证图像分辨率以确保其不超过最大图像分辨率（默认为`True`）。有关最大图像分辨率（默认为`50e6`），请参阅`odoo.tools.image.ImageProcess`。
> **注意**
> 如果未指定`max_width`／`max_height`（或将其设为0）且`verify_resolution`为False，则根本不会验证字段内容，此时应使用[`Binary`](#odoo.fields.Binary)字段。
`class odoo.fields.Monetary`
封装以给定的`res_currency`表示的[`float`](https://docs.python.org/3/library/functions.html#float)。
小数精度和货币符号取自`currency_field`属性。
- **参数** — **currency_field**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–持有该货币字段所用`res_currency`的[`Many2one`](#odoo.fields.Many2one)字段的名称（默认为`'currency_id'`）
`class odoo.fields.Selection`
封装不同值之间的排他性选择。
- **参数** — - **selection**（[*list*](https://docs.python.org/3/library/stdtypes.html#list)*（*[*tuple*](https://docs.python.org/3/library/stdtypes.html#tuple)*（*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*，*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*）**）或**callable**或*[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–指定该字段的可能值。以对列表`(value, label)`、模型方法或方法名称的形式给出。 - **selection_add**（[*list*](https://docs.python.org/3/library/stdtypes.html#list)*（*[*tuple*](https://docs.python.org/3/library/stdtypes.html#tuple)*（*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*，*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*）**）*）–在字段被重写的情况下提供选项的扩展。它是对列表`(value, label)`或单例`(value,)`，其中单例值必须出现在被重写的选项中。新值按与被重写的选项及此列表一致的顺序插入：
```
selection = [('a', 'A'), ('b', 'B')]
selection_add = [('c', 'C'), ('b',)]
> result = [('a', 'A'), ('c', 'C'), ('b', 'B')]
```
- **ondelete**–为任何带有selection_add的被重写字段提供回退机制。它是一个字典，将selection_add中的每个选项映射到回退动作。该回退动作将应用于所有其selection_add选项映射到该动作的记录。`The actions can be any of the following:` - ’set null’–默认值，带有此选项的所有记录的选项值将被设为False。 - ’cascade’–带有此选项的所有记录将连同该选项本身一起被删除。 - ’set default’–带有此选项的所有记录将被设为字段定义的默认值 - ’set VALUE’–带有此选项的所有记录将被设为给定值 - <callable>–一个可调用对象，其第一个且唯一的参数将是包含指定Selection选项的记录集，用于自定义处理
`selection`属性是强制性的，除非是`related`字段或扩展字段。
`class odoo.fields.Text`
与[`Char`](#odoo.fields.Char)非常相似，但用于更长的内容，没有尺寸，通常显示为多行文本框。
- **参数** — **translate**（[*bool*](https://docs.python.org/3/library/functions.html#bool)*或**callable*）–启用该字段值的翻译；使用`translate=True`可整体翻译字段值；`translate`也可以是可调用对象，使得`translate(callback, value)`通过使用`callback(term)`检索词条的翻译来翻译`value`。
#### 日期（时间）字段
[`Dates`](#odoo.fields.Date)和[`Datetimes`](#odoo.fields.Datetime)是任何业务应用中都非常重要的字段。误用它们可能会造成不易察觉却令人痛苦的错误，本节旨在为Odoo开发者提供避免误用这些字段所需的知识。
为日期／日期时间字段赋值时，以下选项有效：
- 一个`date`或`datetime`对象。
- 采用正确的服务端格式的字符串：
  - [`Date`](#odoo.fields.Date)字段使用`YYYY-MM-DD`，
  - [`Datetime`](#odoo.fields.Datetime)字段使用`YYYY-MM-DD HH:MM:SS`。
- `False`或`None`。
日期和日期时间字段类具有辅助方法，可尝试转换为兼容类型：
- [`to_date()`](#odoo.fields.Date.to_date)将转换为[`datetime.date`](https://docs.python.org/3/library/datetime.html#datetime.date)。
- [`to_datetime()`](#odoo.fields.Datetime.to_datetime)将转换为[`datetime.datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime)。
> **示例**
> 要解析来自外部来源的日期／日期时间：
>
```
fields.Date.to_date(self._context.get('date_from'))
```
日期／日期时间比较最佳实践：
- 日期字段**只能**与日期对象进行比较。
- 日期时间字段**只能**与日期时间对象进行比较。
> **警告**
> 表示日期和日期时间的字符串可以相互比较，但结果可能不是预期结果，因为日期时间字符串总是大于日期字符串，因此**强烈**不建议这种做法。
通过[`Date`](#odoo.fields.Date)和[`Datetime`](#odoo.fields.Datetime)公开了日期和日期时间的常见操作，例如加法、减法或获取期间的开始／结束。这些辅助函数也可通过导入`odoo.tools.date_utils`获得。
> **注意**
> 时区
>
> 日期时间字段在数据库中存储为`timestamp without timezone`列，并以UTC时区存储。这是特意设计的，因为这使Odoo数据库独立于托管服务端系统的时区。时区转换完全由客户端管理。
`class odoo.fields.Date`
封装Python[`date`](https://docs.python.org/3/library/datetime.html#datetime.date)对象。
`static today(*args) → datetime.date`
以ORM预期的格式返回当前日期。
> **注意**
> 此函数可用于计算默认值。
`static context_today(record: BaseModel, timestamp: date | datetime | None = None) → date`
以适合日期字段的格式返回在客户端时区中所见的当前日期。
> **注意**
> 此方法可用于计算默认值。
- **参数** — - **record**–将从中获取时区的记录集。 - **timestamp**–用于代替当前日期和时间的可选日期时间值（必须是日期时间，常规日期无法在时区之间转换）。
`static to_date(value) → datetime.date | None`
尝试将`value`转换为`date`对象。
> **警告**
> 如果给定的值为日期时间对象，它将被转换为日期对象，所有日期时间特有的信息都将丢失（时、分、秒、时区等）。
- **参数** — **value**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)*或**date**或**datetime*）–要转换的值。
- **返回** — 表示`value`的对象。
`static to_string(value: Union[datetime.date, Literal[False]]) → Union[str, Literal[False]]`
将`date`或`datetime`对象转换为字符串。
- **参数** — **value**–要转换的值。
- **返回** — 以服务端的日期格式表示`value`的字符串，如果`value`的类型为`datetime`，小时、分钟、秒、时区信息将被截断。
`static start_of(value: D, granularity: Granularity) → D`
从日期或日期时间获取时间段的开始。
- **参数** — - **value**–初始日期或日期时间。 - **granularity**–字符串形式的期间类型，可以是年、季度、月、周、日或小时。
- **返回** — 对应于指定期间开始的日期／日期时间对象。
`static end_of(value: D, granularity: Granularity) → D`
从日期或日期时间获取时间段的结束。
- **参数** — - **value**–初始日期或日期时间。 - **granularity**–字符串形式的期间类型，可以是年、季度、月、周、日或小时。
- **返回** — 对应于指定期间开始的日期／日期时间对象。
`static add(value: D, *args, **kwargs) → D`
返回`value`与`relativedelta`之和。
- **参数** — - **value**–初始日期或日期时间。 - **args**–直接传递给`relativedelta`的位置参数。 - **kwargs**–直接传递给`relativedelta`的关键字参数。
- **返回** — 所得的日期／日期时间。
`static subtract(value: D, *args, **kwargs) → D`
返回`value`与`relativedelta`之差。
- **参数** — - **value**–初始日期或日期时间。 - **args**–直接传递给`relativedelta`的位置参数。 - **kwargs**–直接传递给`relativedelta`的关键字参数。
- **返回** — 所得的日期／日期时间。
`class odoo.fields.Datetime`
封装Python[`datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime)对象。
`static now(*args) → datetime.datetime`
以ORM预期的格式返回当前日期和时间。
> **注意**
> 此函数可用于计算默认值。
`static today(*args) → datetime.datetime`
返回当前日期，时间为午夜（00:00:00）。
`static context_timestamp(record: BaseModel, timestamp: datetime) → datetime`
返回转换为客户端时区的给定时间戳。
> **注意**
> 此方法*并非*用作默认值初始化器，因为日期时间字段在客户端显示时会自动转换。对于默认值，应改用[`now()`](#odoo.fields.Datetime.now)。

- **参数** — - **record** – 将从中获取时区的记录集。- **timestamp**（*datetime*）– 要转换为客户端时区的朴素日期时间值（以UTC表示）。
- **返回** — 在上下文时区中转换为时区感知日期时间的时间戳。
- **返回类型** — datetime

`static to_datetime(value) → datetime.datetime | None`

将ORM的`value`转换为`datetime`值。

- **参数** — **value**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)*或**date**或**datetime*）– 要转换的值。
- **返回** — 表示`value`的对象。

`static to_string(value: Union[datetime.datetime, Literal[False]]) → Union[str, Literal[False]]`

将`datetime`或`date`对象转换为字符串。

- **参数** — **value**（*datetime**或**date*）– 要转换的值。
- **返回** — 以服务器日期时间格式表示`value`的字符串，如果`value`的类型为`date`，则时间部分将为午夜（00:00:00）。

`static start_of(value: D, granularity: Granularity) → D`

从日期或日期时间获取时间段的开始。

- **参数** — - **value** – 初始日期或日期时间。- **granularity** – 字符串形式的期间类型，可以是year、quarter、month、week、day或hour。
- **返回** — 对应于指定期间开始的日期／日期时间对象。

`static end_of(value: D, granularity: Granularity) → D`

从日期或日期时间获取时间段的结束。

- **参数** — - **value** – 初始日期或日期时间。- **granularity** – 字符串形式的期间类型，可以是year、quarter、month、week、day或hour。
- **返回** — 对应于指定期间开始的日期／日期时间对象。

`static add(value: D, *args, **kwargs) → D`

返回`value`与`relativedelta`之和。

- **参数** — - **value** – 初始日期或日期时间。- **args** – 直接传递给`relativedelta`的位置参数。- **kwargs** – 直接传递给`relativedelta`的关键字参数。
- **返回** — 所得的日期／日期时间。

`static subtract(value: D, *args, **kwargs) → D`

返回`value`与`relativedelta`之差。

- **参数** — - **value** – 初始日期或日期时间。- **args** – 直接传递给`relativedelta`的位置参数。- **kwargs** – 直接传递给`relativedelta`的关键字参数。
- **返回** — 所得的日期／日期时间。

<a id="relational-fields"></a>

#### 关系字段

`class odoo.fields.Many2one`

此类字段的值是大小为0（无记录）或1（单条记录）的记录集。

- **参数** — - **comodel_name**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）– 目标模型的名称，除关联字段或扩展字段外为`Mandatory`。- **domain** – 在客户端对候选值设置的可选域（域或将被求值以提供域的python表达式）- **context**（[*dict*](https://docs.python.org/3/library/stdtypes.html#dict)）– 在客户端处理该字段时要使用的可选上下文- **ondelete**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）– 当所引用的记录被删除时要执行的操作；可能的值为：`'set null'`、`'restrict'`、`'cascade'`- **bypass_search_access**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）– 是否绕过目标模型上的访问权限（默认为`False`）- **delegate**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）– 将其设为`True`以使目标模型的字段可从当前模型访问（对应于`_inherits`）- **check_company**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）– 标记要在[`_check_company()`](../../howtos/company.md#odoo.models.Model._check_company)中验证的字段。根据字段是否为company_dependent而具有不同行为。将非company_dependent字段约束为company_id与记录的company_id兼容的目标记录。将company_dependent字段约束为company_id与当前活动公司兼容的目标记录。

`class odoo.fields.One2many`

One2many字段；此类字段的值是`comodel_name`中所有记录的记录集，这些记录的字段`inverse_name`等于当前记录。

- **参数** — - **comodel_name**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）– 目标模型的名称- **inverse_name**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）– `comodel_name`中反向`Many2one`字段的名称- **domain** – 在客户端对候选值设置的可选域（域或将被求值以提供域的python表达式）- **context**（[*dict*](https://docs.python.org/3/library/stdtypes.html#dict)）– 在客户端处理该字段时要使用的可选上下文- **bypass_search_access**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）– 是否绕过目标模型上的访问权限（默认为`False`）

除关联字段或字段扩展的情况外，属性`comodel_name`和`inverse_name`为必填项。

`class odoo.fields.Many2many`

Many2many字段；此类字段的值为记录集。

- **参数** — - **comodel_name**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）– 目标模型的名称（字符串），除关联字段或扩展字段的情况外为必填- **relation**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）– 在数据库中存储关系的表的可选名称- **column1**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）– 表`relation`中引用“这些”记录的列的可选名称- **column2**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）– 表`relation`中引用“那些”记录的列的可选名称

属性`relation`、`column1`和`column2`为可选。如果未给出，则在`model_name`和`comodel_name`不同的前提下，名称将从模型名称自动生成！

请注意，ORM不接受在给定模型上对同一目标模型使用隐式关系参数的多个字段，因为这些字段将使用同一张表。除以下情况外，ORM会阻止两个many2many字段使用相同的关系参数：

- 两个字段使用相同的模型、目标模型，且关系参数为显式；或
- 至少一个字段属于`_auto = False`的模型。

- **参数** — - **domain** – 在客户端对候选值设置的可选域（域或将被求值以提供域的python表达式）- **context**（[*dict*](https://docs.python.org/3/library/stdtypes.html#dict)）– 在客户端处理该字段时要使用的可选上下文- **check_company**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）– 标记要在[`_check_company()`](../../howtos/company.md#odoo.models.Model._check_company)中验证的字段。根据字段属性添加默认公司域。

`class odoo.fields.Command`

[`One2many`](#odoo.fields.One2many)和[`Many2many`](#odoo.fields.Many2many)字段期望使用特殊命令来操作它们实现的关系。

在内部，每个命令是一个3元素元组，其中第一个元素是标识该命令的必填整数，第二个元素是要应用该命令的相关记录标识（update、delete、unlink和link命令）或为0（create、clear和set命令），第三个元素是要写入记录的`values`（create和update命令）或为相关记录的新`ids`列表（set命令）或为0（delete、unlink、link和clear命令）。该三元组被别名为`CommandValue`。

通过Python，我们鼓励开发者通过此命名空间的各种函数来创建新命令。我们还鼓励开发者在比较现有命令的第1个元素时使用命令标识符常量名称。

通过RPC，既不能使用函数，也不能使用命令常量名称。必须改为编写字面的3元素元组，其中第一个元素是命令的整数标识符。

`CREATE = 0`

`UPDATE = 1`

`DELETE = 2`

`UNLINK = 3`

`LINK = 4`

`CLEAR = 5`

`SET = 6`

`classmethod create(values: ValuesType) → CommandValue`

使用`values`在目标模型中创建新记录，将创建的记录链接到`self`。

在[`Many2many`](#odoo.fields.Many2many)关系的情况下，在目标模型中创建一个唯一的新记录，使`self`中的所有记录都链接到该新记录。

在[`One2many`](#odoo.fields.One2many)关系的情况下，为`self`中的每条记录在目标模型中创建一条新记录，使`self`中的每条记录恰好链接到其中一条新记录。

返回命令三元组`(CREATE, 0, {values})`

`classmethod update(id: int, values: ValuesType) → CommandValue`

在相关记录上写入`values`。

返回命令三元组`(UPDATE, {id}, {values})`

`classmethod delete(id: int) → CommandValue`

从数据库中移除相关记录并移除其与`self`的关系。

在[`Many2many`](#odoo.fields.Many2many)关系的情况下，如果该记录仍链接到其他记录，则可能会阻止从数据库中移除该记录。

返回命令三元组`(DELETE, {id}, 0)`

`classmethod unlink(id: int) → CommandValue`

移除`self`与相关记录之间的关系。

在[`One2many`](#odoo.fields.One2many)关系的情况下，如果反向字段设为`ondelete='cascade'`，则给定记录将从数据库中删除。否则，反向字段的值设为False并保留该记录。

返回命令三元组`(UNLINK, {id}, 0)`

`classmethod link(id: int) → CommandValue`

在`self`与相关记录之间添加关系。

返回命令三元组`(LINK, {id}, 0)`

`classmethod clear() → CommandValue`

从与`self`的关系中移除所有记录。其行为类似于对每条记录执行`unlink`命令。

返回命令三元组`(CLEAR, 0, 0)`

`classmethod set(ids: Collection[int]) → CommandValue`

用给定的关系替换`self`的当前关系。其行为类似于对每个移除的关系执行`unlink`命令，然后对每个新关系执行`link`命令。

返回命令三元组`(SET, 0, {ids})`

#### 伪关系字段

`class odoo.fields.Reference`

伪关系字段（数据库中无FK）。

字段值在数据库中按`"res_model,res_id"`模式存储为[`string`](https://docs.python.org/3/library/stdtypes.html#str)。

`class odoo.fields.Many2oneReference`

伪关系字段（数据库中无FK）。

字段值在数据库中存储为[`integer`](https://docs.python.org/3/library/functions.html#int)标识。

与[`Reference`](#odoo.fields.Reference)字段相反，模型必须在[`Char`](#odoo.fields.Char)字段中指定，对于当前[`Many2oneReference`](#odoo.fields.Many2oneReference)字段，其名称必须在`model_field`属性中指定。

- **参数** — **model_field**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）– 存储模型名称的[`Char`](#odoo.fields.Char)的名称。

<a id="computed-fields"></a>

#### 计算字段

字段可以使用`compute`参数进行计算（而不是直接从数据库读取）。**它必须将计算值赋给该字段**。如果它使用其他*字段*的值，则应使用[`depends()`](#odoo.api.depends)指定这些字段。

```
from odoo import api
total = fields.Float(compute='_compute_total')

@api.depends('value', 'tax')
def _compute_total(self):
    for record in self:
        record.total = record.value + record.value * record.tax
```

- 依赖项在使用子字段时可以是点分路径：
```
@api.depends('line_ids.value')
def _compute_total(self):
    for record in self:
        record.total = sum(line.value for line in record.line_ids)
```
- 计算字段默认不存储，它们在被请求时计算并返回。将`store=True`设置将在数据库中存储它们，并自动启用搜索和分组。请注意，默认情况下字段上设置了`compute_sudo=True`。
- 也可以通过设置`search`参数来启用对计算字段的搜索。该值是返回[搜索域](#reference-orm-domains)的方法名称。
```
upper_name = field.Char(compute='_compute_upper', search='_search_upper')

def _search_upper(self, operator, value):
    if operator == 'like':
        operator = 'ilike'
    return Domain('name', operator, value)
```
- 计算字段默认只读。要允许在计算字段上*设置*值，请使用`inverse`参数。它是反转计算并设置相关字段的函数的名称：
```
document = fields.Char(compute='_get_document', inverse='_set_document')

def _get_document(self):
    for record in self:
        with open(record.get_document_path) as f:
            record.document = f.read()
def _set_document(self):
    for record in self:
        if not record.document: continue
        with open(record.get_document_path()) as f:
            f.write(record.document)
```
- 多个字段可以由同一方法同时计算，只需在所有字段上使用同一方法并设置所有字段：
```
discount_value = fields.Float(compute='_apply_discount')
total = fields.Float(compute='_apply_discount')

@api.depends('value', 'discount')
def _apply_discount(self):
    for record in self:
        # compute actual discount from discount percentage
        discount = record.value * record.discount
        record.discount_value = discount
        record.total = record.value - discount
```

> **警告**
> 虽然可以对多个字段使用相同的计算方法，但不建议对反向方法执行相同操作。
>
> 在反向计算期间，使用所述反向的所有字段都受到保护，这意味着即使它们的值不在缓存中，也无法计算它们。
>
> 如果访问了其中任何字段且其值不在缓存中，ORM将仅为这些字段返回`False`的默认值。这意味着反向字段（触发反向方法的字段除外）的值可能无法给出其正确值，这可能会破坏反向方法的预期行为。

<a id="related-fields"></a>

#### 关联字段

计算字段的一个特例是*关联*（代理）字段，它提供当前记录上子字段的值。它们通过设置`related`参数来定义，与常规计算字段一样，它们可以存储：

```
nickname = fields.Char(related='user_id.partner_id.name', store=True)
```

关联字段的值通过跟踪一系列关系字段并读取到达模型上的字段来给出。要遍历的字段的完整序列由`related`属性指定。

如果未重新定义，某些字段属性将从源字段自动复制：`string`、`help`、`required`（仅当序列中的所有字段均为必填时）、`groups`、`digits`、`size`、`translate`、`sanitize`、`selection`、`comodel_name`、`domain`、`context`。所有无语义属性均从源字段复制。

默认情况下，关联字段：

- 不存储
- 不复制
- 只读
- 在超级用户模式下计算

添加属性`store=True`以使其存储，就像计算字段一样。当依赖项被修改时，关联字段会自动重新计算。

如果您不希望关联字段在任何依赖项更改时重新计算，可以指定精确的字段依赖项：

```
nickname = fields.Char(
    related='partner_id.name', store=True,
    depends=['partner_id'])
# The nickname will only be recomputed when the partner_id
# is modified, not when the name is modified on the partner.
```

> **警告**
> 您不能在`related`字段依赖项中链接[`Many2many`](#odoo.fields.Many2many)或[`One2many`](#odoo.fields.One2many)字段。
>
> `related`可用于引用另一模型上的[`One2many`](#odoo.fields.One2many)或[`Many2many`](#odoo.fields.Many2many)字段，条件是通过当前模型上的`Many2one`关系完成。不支持`One2many`和`Many2many`，结果将无法正确聚合：
>
> ```
m2o_id = fields.Many2one()
m2m_ids = fields.Many2many()
o2m_ids = fields.One2many()

# Supported
d_ids = fields.Many2many(related="m2o_id.m2m_ids")
e_ids = fields.One2many(related="m2o_id.o2m_ids")

# Won't work: use a custom Many2many computed field instead
f_ids = fields.Many2many(related="m2m_ids.m2m_ids")
g_ids = fields.One2many(related="o2m_ids.o2m_ids")
```

<a id="automatic-fields"></a>

### 自动字段

`Model.id`

标识符[`字段`](#odoo.fields.Field)

如果当前记录集的长度为1，则返回其中唯一记录的编号。

否则将引发错误。

`Model.display_name`

默认在网页客户端中显示的名称[`字段`](#odoo.fields.Char)

默认情况下，它等于[`_rec_name`](#odoo.models.BaseModel._rec_name)值字段，但可以通过重写`_compute_display_name`来自定义该行为。

#### 访问日志字段

如果启用了[`_log_access`](#odoo.models.BaseModel._log_access)，这些字段将自动设置和更新。可以禁用以避免在不需要这些字段的表上创建或更新这些字段。

默认情况下，[`_log_access`](#odoo.models.BaseModel._log_access)与[`_auto`](#odoo.models.BaseModel._auto)的值相同。

`Model.create_date`

存储记录的创建时间，[`Datetime`](#odoo.fields.Datetime)

`Model.create_uid`

存储*谁*创建了该记录，指向`res.users`的[`Many2one`](#odoo.fields.Many2one)。

`Model.write_date`

存储记录上次更新的时间，[`Datetime`](#odoo.fields.Datetime)

`Model.write_uid`

存储上次更新该记录的人员，指向`res.users`的[`Many2one`](#odoo.fields.Many2one)。

> **警告**
> [`_log_access`](#odoo.models.BaseModel._log_access)*必须*在[`TransientModel`](#odoo.models.TransientModel)上启用。

### 保留字段名称

一些字段名称被保留用于自动字段之外的预定义行为。当需要相关行为时，应在模型上定义这些字段：

`Model.name`

[`_rec_name`](#odoo.models.BaseModel._rec_name)的默认值，用于在需要代表性“命名”的上下文中显示记录。

[`Char`](#odoo.fields.Char)

`Model.active`

切换记录的全局可见性，如果`active`设为`False`，则该记录在大多数搜索和列表中不可见。

[`Boolean`](#odoo.fields.Boolean)

特殊方法：

`action_archive()`

将有效记录的记录集上的[`active`](#odoo.models.Model.active)设为`False`。

注意，如果希望在有效字段更改时采取动作，可能需要重写`write()`方法。

`Model.action_unarchive()`

将无效记录的记录集上的[`active`](#odoo.models.Model.active)设为`True`。

注意，如果希望在有效字段更改时采取动作，可能需要重写`write()`方法。

`Model.state`

对象的生命周期阶段，由[`字段`](#odoo.fields.Field)上的`states`属性使用。

[`Selection`](#odoo.fields.Selection)

`Model.parent_id`

[`_parent_name`](#odoo.models.BaseModel._parent_name)的默认值，用于将记录组织为树形结构，并启用域中的`child_of`和`parent_of`运算符。

[`Many2one`](#odoo.fields.Many2one)

`Model.parent_path`

当[`_parent_store`](#odoo.models.BaseModel._parent_store)设为True时，用于存储反映[`_parent_name`](#odoo.models.BaseModel._parent_name)树形结构的值，并优化[搜索域](#reference-orm-domains)中的`child_of`和`parent_of`运算符。必须使用`index=True`声明才能正常运行。

[`Char`](#odoo.fields.Char)

`Model.company_id`

用于Odoo多公司行为的主字段名称。

由`:meth:~odoo.models._check_company`用于检查多公司一致性。定义记录是在公司之间共享（无值），还是仅可由给定公司的用户访问。

[`Many2one`](#odoo.fields.Many2one)：类型：`res_company`

<a id="constraints-and-indexes"></a>

## 约束与索引

与字段类似，可以声明`Constraint`、`Index`和`UniqueIndex`。属性名称必须以下划线`_`开头，以避免与字段名称冲突。

可以自定义错误消息。错误消息可以是字符串，其译文将在内部反射约束表中提供。否则，错误消息可以是接受`(env, diag)`作为参数的函数，分别表示环境和psycopg诊断信息。

> **示例**

```python
class AModel(models.Model):
    _name = 'a.model'
    _my_check = models.Constraint("CHECK (x > y)", "x > y is not true")
    _name_idx = models.Index("(last_name, first_name)")
```

<a id="recordsets"></a>

## 记录集

与模型和记录的交互通过记录集执行，记录集是同一模型的记录的有序集合。

> **警告**
> 与名称所暗示的相反，目前记录集可能包含重复项。将来可能会改变。

在模型上定义的方法在记录集上执行，其`self`即为记录集：

```
class AModel(models.Model):
    _name = 'a.model'
    def a_method(self):
        # self can be anything between 0 records and all records in the
        # database
        self.do_operation()
```

对记录集进行迭代将产生*单条记录*的新集合（“单例”），就像对Python字符串进行迭代会产生单字符的字符串一样：

```
def do_operation(self):
    print(self) # => a.model(1, 2, 3, 4, 5)
    for record in self:
        print(record) # => a.model(1), then a.model(2), then a.model(3), ...
```

<a id="field-access"></a>

### 字段访问

记录集提供“Active Record”接口：模型字段可以直接作为属性从记录中读取和写入。

> **注意**
> 在可能包含多条记录的记录集上访问非关系字段时，请使用`mapped()`：
>

```
total_qty = sum(self.mapped('qty'))
```

字段值也可以像字典项一样访问，这比对动态字段名称使用`getattr()`更优雅、更安全。设置字段值将触发数据库更新：

```
>>> record.name
Example Name
>>> record.company_id.name
Company Name
>>> record.name = "Bob"
>>> field = "name"
>>> record[field]
Bob
```

> **警告**
> 尝试在多条记录上读取字段时，对于非关系字段将引发错误。

访问关系字段（[`Many2one`](#odoo.fields.Many2one)、[`One2many`](#odoo.fields.One2many)、[`Many2many`](#odoo.fields.Many2many)）*始终*返回记录集，如果字段未设置，则返回空记录集。

### 记录缓存与预取

Odoo为记录的字段维护缓存，因此并非每次字段访问都会发出数据库请求，否则性能会非常糟糕。以下示例仅为第一条语句查询数据库：

```
record.name             # first access reads value from database
record.name             # second access gets value from cache
```

为避免一次读取一条记录上的一个字段，Odoo按照某些启发式规则*预取*记录和字段以获得良好性能。一旦必须读取给定记录上的字段，ORM实际上会在更大的记录集上读取该字段，并将返回的值存储在缓存中以供以后使用。预取的记录集通常是该记录通过迭代所来源的记录集。此外，所有简单存储字段（boolean、integer、float、char、text、date、datetime、selection、many2one）将一起获取；它们对应于模型表的列，并在同一查询中高效获取。

考虑以下示例，其中`partners`是包含1000条记录的记录集。如果没有预取，该循环将向数据库发出2000次查询。有了预取，仅发出一次查询：

```
for partner in partners:
    print partner.name          # first pass prefetches 'name' and 'lang'
                                # (and other fields) on all 'partners'
    print partner.lang
```

预取也适用于*次级记录*：读取关系字段时，其值（即记录）会被订阅以供将来预取。访问其中一条次级记录将预取同一模型的所有次级记录。这使得以下示例仅生成两次查询，一次针对业务伙伴，一次针对国家：

```
countries = set()
for partner in partners:
    country = partner.country_id        # first pass prefetches all partners
    countries.add(country.name)         # first pass prefetches all countries
```

> **另见**
> [`search_fetch()`](#odoo.models.Model.search_fetch)和[`fetch()`](#odoo.models.Model.fetch)方法可用于填充记录的缓存，通常用于预取机制效果不佳的情况。

<a id="module-odoo.api"></a>

## 方法装饰器

`odoo.api.autovacuum(method: C) → C`

装饰一个方法，使其由每日真空清理定时任务（模型`ir.autovacuum`）调用。这通常用于类似垃圾回收的任务，这些任务不值得设置特定的定时任务。

返回值可以是元组(done、remaining)，其含义与[`_commit_progress()`](./actions.md#odoo.addons.base.models.ir_cron.IrCron._commit_progress)中的类似。

`odoo.api.constrains(*args) → Decorator`

装饰约束检查器。

每个参数必须是检查中使用的字段名称：

```
@api.constrains('name', 'description')
def _check_description(self):
    for record in self:
        if record.name == record.description:
            raise ValidationError("Fields name and description must be different")
```

在其中一个指定字段已被修改的记录上调用。

如果验证失败，应引发[`ValidationError`](#odoo.exceptions.ValidationError)。

> **警告**
> `@constrains`仅支持简单字段名称，不支持点分名称（关系字段的字段，例如`partner_id.customer`），将被忽略。
>
> 仅当修饰方法中声明的字段包含在`create`或`write`调用中时，才会触发`@constrains`。这意味着视图中不存在的字段在记录创建期间不会触发调用。必须重写`create`才能确保约束始终被触发（例如，用于测试值的缺失）。

也可以传递单个函数作为参数。在这种情况下，通过使用模型实例调用该函数来给出字段名称。

`odoo.api.depends(*args) → Decorator`

返回指定“计算”方法（用于新式函数字段）的字段依赖关系的装饰器。每个参数必须是字符串，由以点分隔的字段名称序列组成：

```
pname = fields.Char(compute='_compute_pname')

@api.depends('partner_id.name', 'partner_id.is_company')
def _compute_pname(self):
    for record in self:
        if record.partner_id.is_company:
            record.pname = (record.partner_id.name or "").upper()
        else:
            record.pname = record.partner_id.name
```

也可以传递单个函数作为参数。在这种情况下，通过使用字段的模型调用该函数来给出依赖关系。

`odoo.api.depends_context(*args: str) → Decorator`

返回指定非存储“计算”方法的上下文依赖关系的装饰器。每个参数是上下文字典中的键：

```
price = fields.Float(compute='_compute_product_price')

@api.depends_context('pricelist')
def _compute_product_price(self):
    for product in self:
        if product.env.context.get('pricelist'):
            pricelist = self.env['product.pricelist'].browse(product.env.context['pricelist'])
        else:
            pricelist = self.env['product.pricelist'].get_default_pricelist()
        product.price = pricelist._get_products_price(product).get(product.id, 0.0)
```

所有依赖项必须是可哈希的。以下键具有特殊支持：

- `company`（上下文中的值或当前公司编号）、
- `uid`（当前用户编号和超级用户标志）、
- `active_test`（`env.context`中的值或字段上下文中的值）。

`odoo.api.model(method: C) → C`

装饰记录式方法，其中`self`是记录集，但其内容无关紧要，仅模型相关。此类方法：

```
@api.model
def method(self, args):
    ...
```

`odoo.api.model_create_multi(method: Callable[[T, list[ValuesType]], T]) → Callable[[T, list[ValuesType] | ValuesType], T]`

装饰接受字典列表并创建多条记录的方法。该方法可以使用单个字典或字典列表调用：

```
record = model.create(vals)
records = model.create([vals, ...])
```

`odoo.api.onchange(*args: str) → Decorator`

返回用于为给定字段装饰onchange方法的装饰器。

在字段出现的表单视图中，当修改其中一个给定字段时，将调用该方法。该方法在包含表单中现有值的伪记录上调用。对该记录的字段赋值将自动发送回客户端。

每个参数必须是字段名称：

```
@api.onchange('partner_id')
def _onchange_partner(self):
    self.message = "Dear %s" % (self.partner_id.name or "")
```

```python
return {
    'warning': {'title': "Warning", 'message': "What is this?", 'type': 'notification'},
}
```

如果类型设为notification，警告将显示在通知中。否则，默认将显示在对话框中。

> **警告**
> `@onchange`仅支持简单字段名称，不支持点分名称（关系字段的字段，例如`partner_id.tz`），将被忽略。

> **危险**
> 由于`@onchange`返回伪记录的记录集，因此对上述记录集调用任何CRUD方法（`create()`、`read()`、`write()`、`unlink()`）属于未定义行为，因为它们可能在数据库中尚不存在。
>
> 相反，只需如上例所示设置记录的字段，或调用`update()`方法。

> **警告**
> `one2many`或`many2many`字段无法通过onchange修改自身。这是网页客户端限制——请参阅[#2693](https://github.com/odoo/odoo/issues/2693)。

`odoo.api.ondelete(*, at_uninstall: bool) → Decorator`

标记在`unlink()`期间执行的方法。

此装饰器的目标是，当从业务角度来看删除此类记录不合理时，允许在取消链接记录时出现客户端错误。例如，用户不应能够删除已验证的销售订单。

虽然这可以通过简单地重写模型上的`unlink`方法来实现，但其缺点是与模块卸载不兼容。卸载模块时，重写可能会引发用户错误，但我们不应关心，因为模块正在被卸载，因此与该模块相关的**所有**记录无论如何都应被删除。

这意味着，通过重写`unlink`，已卸载模块的某些表／记录很可能作为遗留数据保留。这会使数据库处于不一致状态。此外，如果在该数据库上重新安装该模块，还存在冲突风险。

使用`@ondelete`装饰的方法应根据某些条件引发错误，按照约定，该方法应命名为`_unlink_if_<condition>`或`_unlink_except_<not_condition>`。

```python
@api.ondelete(at_uninstall=False)
def _unlink_if_user_inactive(self):
    if any(user.active for user in self):
        raise UserError("Can't delete an active user!")

# same as above but with _unlink_except_* as method name
@api.ondelete(at_uninstall=False)
def _unlink_except_active_user(self):
    if any(user.active for user in self):
        raise UserError("Can't delete an active user!")
```

- **参数**——**at_uninstall**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）——如果实现所述方法的模块正在被卸载，是否应调用修饰的方法。几乎始终应为`False`，以便模块卸载不会触发这些错误。

> **危险**
> 仅当实现的检查在卸载模块时同样适用时，才应将参数`at_uninstall`设为`True`。
>
> 例如，卸载`sale`时删除已验证的销售订单并不重要，因为与`sale`相关的所有数据无论如何都应被删除，在这种情况下应将`at_uninstall`设为`False`。
>
> 但是，如果未安装其他语言，防止删除默认语言是有意义的，因为删除默认语言会破坏许多基本行为。在这种情况下，应将`at_uninstall`设为`True`。

`odoo.api.private(method: C) → C`

装饰记录式方法，以指示该方法无法使用RPC调用。例如：

```
@api.private
def method(self, args):
    ...
```

如果有不应通过RPC调用的业务方法，应为其添加“_”前缀。此装饰器可用于现有公共方法变为不可通过RPC调用的情况，或用于ORM方法。

<a id="environment"></a>

## 环境

`class odoo.api.Environment(cr: odoo.sql_db.BaseCursor, uid: int, context: dict, su: bool = False)`

环境存储ORM使用的各种上下文数据：

- `cr`：当前数据库游标（用于数据库查询）；
- `uid`：当前用户编号（用于访问权限检查）；
- `context`：当前上下文字典（任意元数据）；
- `su`：是否处于超级用户模式。

它通过实现从模型名称到模型的映射来提供对注册表的访问。它还保存记录的缓存，以及用于管理重新计算的数据结构。

```bash
>>> records.env
<Environment object ...>
>>> records.env.uid
3
>>> records.env.user
res.user(3)
>>> records.env.cr
<Cursor object ...>
```

从另一个记录集创建记录集时，将继承环境。环境可用于在另一个模型中获取空记录集，并查询该模型：

```bash
>>> self.env['res.partner']
res.partner()
>>> self.env['res.partner'].search([('is_company', '=', True), ('customer', '=', True)])
res.partner(7, 18, 12, 14, 17, 19, 8, 31, 26, 16, 13, 20, 30, 22, 29, 15, 23, 28, 74)
```

一些延迟属性可用于访问环境（上下文）数据：

`Environment.lang`

返回当前语言代码。

`Environment.user`

返回当前用户（作为实例）。

- **返回**——当前用户-提权后
- **返回类型**——`res.users record`

`Environment.company`

返回当前公司（作为实例）。

如果上下文中未指定（`allowed_company_ids`），则回退到当前用户的主公司。

- **引发** — [**AccessError**](#odoo.exceptions.AccessError) – `allowed_company_ids`上下文键的内容无效或未授权。
- **返回** — 当前公司（默认值=`self.user.company_id`），使用当前环境
- **返回类型** — `res.company record`

> **警告**
> 在超级用户模式下不应用合理性检查！在超级用户模式下，用户可以访问任何公司，即使该公司不在其允许的公司中。
>
> 这允许触发公司间修改，即使当前用户无权访问目标公司。

`Environment.companies`

返回用户启用的公司的记录集。

如果上下文（`allowed_company_ids`）中未指定，则回退到当前用户的公司。

- **引发** — [**AccessError**](#odoo.exceptions.AccessError) – `allowed_company_ids`上下文键的内容无效或未授权。
- **返回** — 当前公司（默认值=`self.user.company_ids`），使用当前环境
- **返回类型** — `res.company recordset`

> **警告**
> 在超级用户模式下不应用合理性检查！在超级用户模式下，用户可以访问任何公司，即使该公司不在其允许的公司中。
>
> 这允许触发公司间修改，即使当前用户无权访问目标公司。

### 有用的环境方法

`Environment.ref(xml_id: str, raise_if_not_found: Literal[True] = True) → BaseModel`

`Environment.ref(xml_id: str, raise_if_not_found: Literal[False]) → BaseModel | None`

返回与给定`xml_id`对应的记录。

- **参数** — - **xml_id** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 格式为`<module.id>`的记录xml_id - **raise_if_not_found** ([*bool*](https://docs.python.org/3/library/functions.html#bool)) – 如果未找到记录，该方法是否应引发异常
- **返回** — 找到的记录或None
- **引发** — [**ValueError**](https://docs.python.org/3/library/exceptions.html#ValueError) – 如果未找到记录且`raise_if_not_found`为True

`Environment.is_superuser() → bool`

返回环境是否处于超级用户模式。

`Environment.is_admin() → bool`

返回当前用户是否拥有“Access Rights”组，或是否处于超级用户模式。

`Environment.is_system() → bool`

返回当前用户是否拥有“Settings”组，或是否处于超级用户模式。

`Environment.execute_query(query: odoo.tools.sql.SQL) → list[tuple]`

执行给定查询，获取其结果并将其作为元组列表返回（如果没有要获取的结果，则返回空列表）。该方法会自动刷新查询元数据中的所有字段。

### 更改环境

`Model.with_context(ctx: dict[str, typing.Any] | None = None, /, **overrides) → Self`

返回附加到扩展上下文的此记录集的新版本。

扩展上下文要么是在其中合并`overrides`的所提供的`context`，要么是在其中合并`overrides`的*当前*上下文，例如：

```
# current context is {'key1': True}
r2 = records.with_context({}, key2=True)
# -> r2.env.context is {'key2': True}
r2 = records.with_context(key2=True)
# -> r2.env.context is {'key1': True, 'key2': True}
```

`Model.with_user(user: BaseModel | IdType) → Self`

返回附加到给定用户的此记录集的新版本，处于非超级用户模式，除非`user`为超级用户（按照约定，超级用户始终处于超级用户模式。）

`Model.with_company(company: BaseModel | IdType) → Self`

返回具有修改后上下文的此记录集的新版本，使得：

```
result.env.company = company
result.env.companies = self.env.companies | company
```

> **警告**
> 当为当前用户使用未授权公司时，如果不是在已提权的超级用户环境中完成，在环境上访问公司可能会触发AccessError。

`Model.with_env(env: Environment) → Self`

返回附加到所提供环境的此记录集的新版本。

> **注意**
> 返回的记录集与`self`具有相同的预取对象。

`Model.sudo(flag: bool = True) → Self`

返回根据`flag`启用或禁用超级用户模式的此记录集的新版本。超级用户模式不会更改当前用户，只是绕过访问权限检查。

> **警告**
> 使用`sudo`可能导致数据访问跨越记录规则的边界，可能混合本应隔离的记录（例如多公司环境中来自不同公司的记录）。
>
> 这可能导致在众多记录中选择一条记录的方法中出现不符合直觉的结果——例如获取默认公司，或选择物料清单。

> **注意**
> 返回的记录集与`self`具有相同的预取对象。

### SQL执行

环境上的`cr`属性是当前数据库事务的游标，允许直接执行SQL，既可用于难以使用ORM表达的查询（例如复杂联接），也可出于性能原因使用：

```
self.env.cr.execute("some_sql", params)
```

> **警告**
> 执行原生SQL会绕过ORM，并因此绕过Odoo安全规则。使用用户输入时，请确保查询已消毒，如果确实不需要使用SQL查询，请优先使用ORM实用程序。

构建SQL查询的推荐方法是使用包装对象

`class odoo.tools.SQL(code: str | SQL = '', /, *args, to_flush: Field | Iterable[Field] | None = None, **kwargs)`

一个用其参数包装SQL代码的对象，例如：

```
sql = SQL("UPDATE TABLE foo SET a = %s, b = %s", 'hello', 42)
cr.execute(sql)
```

代码以`%`格式字符串给出，支持位置参数（使用`%s`）或命名参数（使用`%(name)s`）。这些参数旨在使用`%`格式化运算符合并到代码中。请注意，字符`%`必须始终转义（为`%%`），即使代码没有参数，例如在`SQL("foo LIKE 'a%%'")`中。

SQL包装器设计为可组合的：参数可以是实际参数，也可以是SQL对象本身：

```
sql = SQL(
    "UPDATE TABLE %s SET %s",
    SQL.identifier(tablename),
    SQL("%s = %s", SQL.identifier(columnname), value),
)
```

组合后的SQL代码由`sql.code`给出，而相应的组合参数由列表`sql.params`给出。这允许组合任意数量的SQL项，而无需单独组合其参数，后者可能繁琐、容易出错，并且是`psycopg2.sql <https://www.psycopg.org/docs/sql.html>`的主要缺点。

该包装器的第二个目的是防止SQL注入。事实上，如果`code`是字符串字面量（而非动态字符串），则用`code`制成的SQL对象保证是安全的，前提是其参数中的SQL对象本身也是安全的。

该包装器还可能包含一些元数据`to_flush`。如果不是`None`，其值为SQL代码所依赖的字段。包装器及其组成部分的元数据可通过迭代器`sql.to_flush`访问。

`join(args: Iterable) → SQL`

以`self`为分隔符联接SQL对象或参数。

`classmethod identifier(name: str, subname: str | None = None, to_flush: Field | None = None) → SQL`

返回表示标识符的SQL对象。

关于模型需要了解的一个重要事项是，它们不一定会立即执行数据库更新。事实上，出于性能原因，框架会延迟在修改记录后重新计算字段。并且一些数据库更新也会被延迟。因此，在查询数据库之前，必须确保其中包含与查询相关的数据。此操作称为*刷新*，并执行预期的数据库更新。

> **示例**
> ```python
# make sure that 'partner_id' is up-to-date in database
self.env['model'].flush_model(['partner_id'])

self.env.cr.execute(SQL("SELECT id FROM model WHERE partner_id IN %s", ids))
ids = [row[0] for row in self.env.cr.fetchall()]
```

在每次SQL查询之前，必须刷新该查询所需的数据。刷新有三个级别，每个级别都有自己的API。可以刷新所有内容、某个模型的所有记录或某些特定记录。由于延迟更新通常可以提高性能，我们建议在刷新时做到*具体*。

`Environment.flush_all() → None`

将所有待处理的计算和更新刷新到数据库。

`Model.flush_model(fnames: Collection[str] | None = None) → None`

处理`self`模型上待处理的计算和数据库更新。当给出该参数时，该方法保证至少将给定字段刷新到数据库。不过，可能会刷新更多字段。

- **参数** — **fnames** – 要刷新的字段名称的可选可迭代对象

`Model.flush_recordset(fnames: Collection[str] | None = None) → None`

处理记录`self`上待处理的计算和数据库更新。当给出该参数时，该方法保证至少将记录`self`上的给定字段刷新到数据库。不过，可能会刷新更多字段和记录。

- **参数** — **fnames** – 要刷新的字段名称的可选可迭代对象

由于模型使用相同的游标，并且[`Environment`](#odoo.api.Environment)持有各种缓存，因此在用原生SQL*更改*数据库时必须使这些缓存失效，否则模型的后续使用可能会变得不一致。在SQL中使用`CREATE`、`UPDATE`或`DELETE`时必须清除缓存，但使用`SELECT`（仅读取数据库）时则不需要。

> **示例**
> ```python
# make sure 'state' is up-to-date in database
self.env['model'].flush_model(['state'])

self.env.cr.execute("UPDATE model SET state=%s WHERE state=%s", ['new', 'old'])

# invalidate 'state' from the cache
self.env['model'].invalidate_model(['state'])
```

与刷新一样，可以使整个缓存、某个模型所有记录的缓存或特定记录的缓存失效。甚至可以使某些记录或某个模型所有记录上的特定字段失效。由于缓存通常可以提高性能，我们建议在失效时做到*具体*。

`Environment.invalidate_all(flush: bool = True) → None`

使所有记录的缓存失效。

- **参数** — **flush** – 在失效之前是否应刷新待处理的更新。默认为`True`，这可确保缓存一致性。除非您知道自己在做什么，否则请勿使用此参数。

`Model.invalidate_model(fnames: Collection[str] | None = None, flush: bool = True) → None`

当缓存值不再与数据库值对应时，使`self`模型的所有记录的缓存失效。如果给出该参数，则仅从缓存中使给定字段失效。

- **参数** — - **fnames** – 要失效的字段名称的可选可迭代对象 - **flush** – 在失效之前是否应刷新待处理的更新。默认为`True`，这可确保缓存一致性。除非您知道自己在做什么，否则请勿使用此参数。

`Model.invalidate_recordset(fnames: Collection[str] | None = None, flush: bool = True) → None`

当缓存值不再与数据库值对应时，使`self`中的记录的缓存失效。如果给出该参数，则仅从缓存中使`self`上的给定字段失效。

- **参数** — - **fnames** – 要失效的字段名称的可选可迭代对象 - **flush** – 在失效之前是否应刷新待处理的更新。默认为`True`，这可确保缓存一致性。除非您知道自己在做什么，否则请勿使用此参数。

上述方法使缓存与数据库彼此保持一致。但是，如果数据库中计算字段依赖项已被修改，则必须通知模型以重新计算计算字段。框架唯一需要知道的是*哪些*记录上的*什么*字段已更改。

> **示例**
> ```python
# make sure 'state' is up-to-date in database
self.env['model'].flush_model(['state'])

# use the RETURNING clause to retrieve which rows have changed
self.env.cr.execute("UPDATE model SET state=%s WHERE state=%s RETURNING id", ['new', 'old'])
ids = [row[0] for row in self.env.cr.fetchall()]

# invalidate the cache, and notify the update to the framework
records = self.env['model'].browse(ids)
records.invalidate_recordset(['state'])
records.modified(['state'])
```

必须弄清楚哪些记录已被修改。有许多方法可以做到这一点，可能涉及额外的SQL查询。在上面的示例中，我们利用PostgreSQL的`RETURNING`子句在没有额外查询的情况下检索信息。在通过失效使缓存一致后，在已修改的记录上调用方法`modified`，并传入已更新的字段。

`Model.modified(fnames: Collection[str], create: bool = False, before: bool = False) → None`

通知`self`上的字段将要或已经被修改。这会在必要时使缓存失效，并准备重新计算依赖的存储字段。

- **参数** — - **fnames** – 在记录`self`上修改的字段名称的可迭代对象 - **create** – 是否在记录创建的上下文中调用 - **before** – 是否在修改记录`self`之前调用

<a id="common-orm-methods"></a>

## 常用ORM方法

### 创建／更新

`Model.create(vals_list: list[ValuesType]) → Self`

为该模型创建新记录。

新记录使用字典列表`vals_list`中的值进行初始化，必要时使用来自[`default_get()`](#odoo.models.Model.default_get)的值。

- **参数** — **vals_list** – 该模型字段的值，作为字典列表：
```
[{'field_name': field_value, ...}, ...]
```
为了向后兼容，`vals_list`可以是字典。它被视为单例列表`[vals]`，并返回单条记录。详情请参阅[`write()`](#odoo.models.Model.write)
- **返回** — 创建的记录
- **引发** — - [**AccessError**](#odoo.exceptions.AccessError) – 如果当前用户不允许创建指定模型的记录 - [**ValidationError**](#odoo.exceptions.ValidationError) – 如果用户试图为选择字段输入无效值 - [**ValueError**](https://docs.python.org/3/library/exceptions.html#ValueError) – 如果创建值中指定的字段名称不存在。 - [**UserError**](#odoo.exceptions.UserError) – 如果操作的结果会在对象层次结构中造成循环（例如将对象设为其自身的父级）

`Model.copy(default: ValuesType | None = None) → Self`

复制记录`self`并用默认值更新它。

- **参数** — **default** – 用于覆盖所复制记录原始值中字段值的字典，例如：`{'field_name': overridden_value, ...}`
- **返回** — 新记录

`Model.default_get(fields: Sequence[str]) → ValuesType`

返回`fields_list`中字段的默认值。默认值由上下文、用户默认值、用户回退值和模型本身决定。

- **参数** — **fields** – 请求默认值的字段的名称
- **返回** — 将字段名称映射到其相应默认值的字典（如果它们有默认值）。

> **注意**
> 未请求的默认值将不予考虑，无需为名称不在`fields_list`中的字段返回值。

`Model.name_create(name: str) → Union[tuple[int, str], Literal[False]]`

通过调用[`create()`](#odoo.models.Model.create)并仅提供一个值来创建新记录：新记录的显示名称。

新记录将使用适用于此模型的任何默认值，或通过上下文提供的值进行初始化。[`create()`](#odoo.models.Model.create)的常规行为适用。

- **参数** — **name** – 要创建的记录的显示名称
- **返回** — 所创建记录的（id，display_name）对值

`Model.write(vals: ValuesType) → typing.Literal[True]`

使用所提供的值更新`self`中的所有记录。

- **参数** — **vals** – 要更新的字段以及要设置在它们上面的值
- **引发** — - [**AccessError**](#odoo.exceptions.AccessError) – 如果用户不允许修改指定的记录／字段 - [**ValidationError**](#odoo.exceptions.ValidationError) – 如果为选择字段指定了无效值 - [**UserError**](#odoo.exceptions.UserError) – 如果操作的结果会在对象层次结构中造成循环（例如将对象设为其自身的父级）

- 对于数值字段（[`Integer`](#odoo.fields.Integer)、[`Float`](#odoo.fields.Float)），值应为相应类型
- 对于[`Boolean`](#odoo.fields.Boolean)，值应为[`bool`](https://docs.python.org/3/library/functions.html#bool)
- 对于[`Selection`](#odoo.fields.Selection)，值应与选项值匹配（一般为[`str`](https://docs.python.org/3/library/stdtypes.html#str)，有时为[`int`](https://docs.python.org/3/library/functions.html#int)）
- 对于[`Many2one`](#odoo.fields.Many2one)，值应为要设置的记录的数据库标识符
- [`One2many`](#odoo.fields.One2many)或[`Many2many`](#odoo.fields.Many2many)关系字段的期望值为操作其所实现关系的一列[`Command`](#odoo.fields.Command)。共有7个命令：[`create()`](#odoo.fields.Command.create)、[`update()`](#odoo.fields.Command.update)、[`delete()`](#odoo.fields.Command.delete)、[`unlink()`](#odoo.fields.Command.unlink)、[`link()`](#odoo.fields.Command.link)、[`clear()`](#odoo.fields.Command.clear)和[`set()`](#odoo.fields.Command.set)。
- 对于[`Date`](#odoo.fields.Date)和`~odoo.fields.Datetime`，值应为日期（时间）或字符串。
  > **警告**
  > 如果为日期（时间）字段提供字符串，则该字符串必须仅为UTC，并按照`odoo.tools.misc.DEFAULT_SERVER_DATE_FORMAT`和`odoo.tools.misc.DEFAULT_SERVER_DATETIME_FORMAT`设置格式
- 其他非关系字段使用字符串作为值

### 搜索/读取

`Model.browse(ids: int | typing.Iterable[IdType] = ()) → Self`

在当前环境中，为作为参数提供的标识符返回记录集。

```python
self.browse([7, 18, 12])
res.partner(7, 18, 12)
```

`Model.search(domain: DomainType, offset: int = 0, limit: int | None = None, order: str | None = None) → Self`

搜索满足给定`domain`[搜索域](#reference-orm-domains)的记录。

- **参数** — - **domain** – [搜索域](#reference-orm-domains)。使用空列表匹配所有记录。 - **offset** – 要忽略的结果数量（默认值：无） - **limit** – 要返回的最大记录数（默认值：全部） - **order** – 排序字符串
- **返回** — 最多返回符合搜索条件的`limit`条记录
- **引发** — [**AccessError**](#odoo.exceptions.AccessError) – 如果不允许用户访问所请求的信息

这是一种不应被重写的高级方法。其实际实现由方法`_search()`完成。

`Model.search_count(domain: DomainType, limit: int | None = None) → int`

返回当前模型中符合[所提供的域](#reference-orm-domains)的记录数量。

- **参数** — - **domain** – [搜索域](#reference-orm-domains)。使用空列表匹配所有记录。 - **limit** – 要计数的最大记录数（上限）（默认值：全部）

这是一种不应被重写的高级方法。其实际实现由方法`_search()`完成。

`Model.search_fetch(domain: DomainType, field_names: Sequence[str] | None = None, offset: int = 0, limit: int | None = None, order: str | None = None) → Self`

搜索满足给定`domain`[搜索域](#reference-orm-domains)的记录，并将给定字段提取到缓存中。该方法类似于方法[`search()`](#odoo.models.Model.search)和[`fetch()`](#odoo.models.Model.fetch)的组合，但它以最少的SQL查询数量执行这两项任务。

- **参数** — - **domain** – [搜索域](#reference-orm-domains)。使用空列表匹配所有记录。 - **field_names** – 要提取的字段名集合，或为`None`表示所有标记为`prefetch=True`的可访问字段 - **offset** – 要忽略的结果数量（默认值：无） - **limit** – 要返回的最大记录数（默认值：全部） - **order** – 排序字符串
- **返回** — 最多返回符合搜索条件的`limit`条记录
- **引发** — [**AccessError**](#odoo.exceptions.AccessError) – 如果不允许用户访问所请求的信息

`Model.name_search(name: str = '', domain: DomainType | None = None, operator: str = 'ilike', limit: int = 100) → list[tuple[int, str]]`

搜索显示名称在与给定`operator`比较时与给定`name`模式匹配，同时还符合可选搜索域（`domain`）的记录。

例如，这用于根据关系字段的部分值为建议提供依据。通常其行为应与`display_name`相反，但这并不能保证。

该方法等同于使用基于`display_name`的搜索域调用[`search()`](#odoo.models.Model.search)，并在所得搜索结果上映射标识符和显示名称。

- **参数** — - **name** – 要匹配的名称模式 - **domain** – 搜索域（语法请参阅[`search()`](#odoo.models.Model.search)），用于指定进一步限制 - **operator** – 用于匹配`name`的域运算符，例如`'like'`或`'='`。 - **limit** – 要返回的最大记录数
- **返回** — 所有匹配记录的`(id, display_name)`对列表。

`Model.fetch(field_names: Collection[str] | None = None) → None`

通过从数据库中提取必要内容，确保`self`中记录的给定字段位于内存中。非存储字段大多会被忽略，其存储的依赖项除外。应调用该方法以优化代码。

- **参数** — **field_names** – 要提取的字段名集合，或为`None`表示所有标记为`prefetch=True`的可访问字段
- **引发** — [**AccessError**](#odoo.exceptions.AccessError) – 如果不允许用户访问所请求的信息

该方法借助方法`_search()`和`_fetch_query()`实现，不应被重写。

`Model.read(fields: Sequence[str] | None = None, load: str = '_classic_read') → list[ValuesType]`

读取`self`中记录的请求字段，并将其值作为字典列表返回。

- **参数** — - **fields** – 要返回的字段名（默认为所有字段） - **load** – 加载模式，目前唯一选项是设置为`None`以避免加载多对一字段的`display_name`
- **返回** — 将字段名映射到其值的字典列表，每条记录对应一个字典
- **引发** — - [**AccessError**](#odoo.exceptions.AccessError) – 如果不允许用户访问所请求的信息 - [**ValueError**](https://docs.python.org/3/library/exceptions.html#ValueError) – 如果请求的字段不存在

这是不应被重写的高级方法。若要修改从数据库读取字段的方式，请参阅方法`_fetch_query()`和`_read_format()`。

`Model._read_group(domain: DomainType, groupby: Sequence[str] = (), aggregates: Sequence[str] = (), having: DomainType = (), offset: int = 0, limit: int | None = None, order: str | None = None) → list[tuple]`

获取按给定`groupby`字段分组、由`aggregates`指定的字段聚合，其中记录由`domain`过滤。

- **参数** — - **domain** – [搜索域](#reference-orm-domains)。使用空列表匹配所有记录。 - **groupby** – 记录将据以分组的分组依据描述列表。分组依据描述可以是字段（此时将按该字段分组），也可以是字符串`'field:granularity'`。目前，唯一支持的粒度为`'day'`、`'week'`、`'month'`、`'quarter'`或`'year'`，且它们仅对日期/日期时间字段有意义。此外，还支持整数日期部分：`'year_number'`、`'quarter_number'`、`'month_number'`、`'iso_week_number'`、`'day_of_year'`、`'day_of_month'`、`‘day_of_week’`、`‘hour_number’`、`‘minute_number’`和`‘second_number’`。 - **aggregates** – 聚合规范列表。每个元素为`'field:agg'`（带有聚合函数`'agg'`的聚合字段）。可能的聚合函数为[PostgreSQL](https://www.postgresql.org/docs/current/static/functions-aggregate.html)提供的函数、具有预期含义的`'count_distinct'`以及作用类似于转换为记录集的`'array_agg'`的`'recordset'`。 - **having** – 有效“字段”为聚合的域。 - **offset** – 要跳过的可选分组数 - **limit** – 要返回的可选最大分组数 - **order** – 可选`order by`规范，用于覆盖分组的自然排序顺序，另请参阅[`search()`](#odoo.models.Model.search)。
- **返回** — 按顺序包含分组值和聚合值（扁平化）的元组列表：`[(groupby_1_value, ... , aggregate_1_value_aggregate, ...), ...]`。如果分组为关系字段，则其值将为记录集（带有正确的预提取集）。
- **引发** — [**AccessError**](#odoo.exceptions.AccessError) – 如果不允许用户访问所请求的信息

#### 字段

`Model.fields_get(allfields: Collection[str] | None = None, attributes: Collection[str] | None = None) → dict[str, ValuesType]`

返回每个字段的定义。

返回值为字典的字典（按字段名索引）。包含_inherits’d字段。字符串、帮助和选项（如果存在）属性会被翻译。

- **参数** — - **allfields** – 要记录的字段，为空或未提供时表示全部 - **attributes** – 每个字段要返回的属性，为空或未提供时表示全部
- **返回** — 将字段名映射到将属性映射到值的字典的字典。

#### 搜索域

搜索域是用于过滤和搜索记录集的一阶逻辑谓词。您可以使用逻辑运算符组合字段表达式上的简单条件。

`Domain`可用作域的构建器。

```python
# simple condition domains
d1 = Domain('name', '=', 'abc')
d2 = Domain('phone', 'like', '7620')

# combine domains
d3 = d1 & d2  # and
d4 = d1 | d2  # or
d5 = ~d1      # not

# combine and parse multiple domains (any iterable of domains)
Domain.AND([d1, d2, d3, ...])
Domain.OR([d4, d5, ...])

# constants
Domain.TRUE   # true domain
Domain.FALSE  # false domain
```

域可以是简单条件`(field_expr, operator, value)`，其中：

- `field_expr (str)`
  当前模型的字段名，或使用点表示法遍历[`Many2one`](#odoo.fields.Many2one)关系，例如`'street'`或`'partner_id.country'`。如果该字段为日期（时间）字段，您还可以使用`'field_name.granularity'`指定日期的一部分。支持的粒度为`'year_number'`、`'quarter_number'`、`'month_number'`、`'iso_week_number'`、`'day_of_week'`、`'day_of_month'`、`'day_of_year'`、`'hour_number'`、`'minute_number'`、`'second_number'`。它们都使用整数作为值。
- `operator (str)`
  用于将`field_expr`与`value`进行比较的运算符。有效运算符为：
  `=`
  等于
  `!=`
  不等于
  `>`
  大于
  `>=`
  大于或等于
  `<`
  小于
  `<=`
  小于或等于
  `=?`
  未设置或等于（如果`value`为`None`或`False`，则返回真，否则行为类似于`=`）
  `=like (and not =like)`
  将`field_expr`与`value`模式进行匹配。模式中的下划线`_`代表（匹配）任意单个字符；百分号`%`匹配零个或多个字符组成的任意字符串。
  `like (and not like)`
  将`field_expr`与`%value%`模式进行匹配。与`=like`类似，但会在匹配前用‘%’包裹`value`
  `ilike (and not ilike)`
  不区分大小写的`like`
  `=ilike (and not =ilike)`
  不区分大小写的`=like`
  `in (and not in)`
  等于`value`中任意项，`value`应为项的集合
  `child_of`
  为`value`记录的子级（后代）（值可以为一项或项列表）。
  会考虑模型的语义（即遵循由`_parent_name`命名的关系字段）。
  `parent_of`
  为`value`记录的父级（祖先）（值可以为一项或项列表）。
  会考虑模型的语义（即遵循由`_parent_name`命名的关系字段）。
  `any (and not any)`
  如果通过`field_expr`（[`Many2one`](#odoo.fields.Many2one)、[`One2many`](#odoo.fields.One2many)或[`Many2many`](#odoo.fields.Many2many)）进行关系遍历中的任意记录满足所提供的域`value`，则匹配。`field_expr`应为字段名。
  `any! (and not any!)`
  类似于`any`，但绕过访问检查。
- `value`
  变量类型，必须（通过`operator`）可与命名字段比较。

> **示例**
> 要搜索名为*ABC*、电话或手机号码包含*7620*的业务伙伴：
>
> ```
Domain('name', '=', 'ABC') & (
  Domain('phone', 'ilike', '7620') | Domain('mobile', 'ilike', '7620')
)
```
>
> 要搜索待开票的销售订单，这些订单至少有一行其产品缺货：
>
> ```
Domain('invoice_status', '=', 'to invoice') \
  & Domain('order_line', 'any', Domain('product_id.qty_available', '<=', 0))
```
>
> 要搜索所有出生于二月份的业务伙伴：
>
> ```
Domain('birthday.month_number', '=', 2)
```

`Domain`可用于将域序列化为由3项`tuple`（或`list`）表示的简单条件的`list`。这种序列化形式有时读写可能更快。域条件可以使用*前缀*表示法通过逻辑运算符组合。您可以使用`'&'`（与）、`'|'`（或）组合2个域，并可以使用`'!'`（非）对1个取反。

```python
# parse a domain (from list to Domain)
domain = Domain([('name', '=', 'abc'), ('phone', 'like', '7620')])

# serialize domain as a list (from Domain to list)
domain_list = list(domain)
# will output:
# ['&', ('name', '=', 'abc'), ('phone', 'like', '7620')]
```

`Domain.iter_conditions() → Iterable[DomainCondition]`

产生域的简单条件

`Domain.map_conditions(function: Callable[[DomainCondition], Domain]) → Domain`

将函数映射到每个条件并返回组合结果

`Domain.optimize(model: BaseModel) → Domain`

执行给定模型的节点的优化。

它是将域重写为逻辑等价域的预处理步骤，该逻辑等价域是谓词更规范的表示。可以将多个条件合并在一起。

它仅应用基本优化。这些优化与事务无关；它们仅取决于模型的字段定义。不使用特定于模型的重写，所得域可在另一事务中重用而无语义影响。模型的字段用于验证条件并应用与类型相关的优化。此优化级别可用于简化发送到客户端的域，从而减少其负载/复杂性。

`Domain.validate(model: BaseModel) → None`

验证当前域正确，否则引发异常

#### 动态时间值

在搜索域的上下文中，对于[日期和日期时间字段](#reference-fields-date)，值可以是用户时区中相对于*现在*的时刻。提供了一种简单语言来指定这些日期。它是由空格分隔的项组成的字符串。第一项是可选的，为“today”（午夜）或“now”。然后，每项以“+”（加）、“-”（减）或“=”（设置）开头，后跟整数和日期单位或小写星期。

日期单位为：“d”（天）、“w”（周）、“m”（月）、“y”（年）、“H”（小时）、“M”（分钟）、“S”（秒）。对于星期，“+”和“-”表示下一个和上一个星期几（除非我们已处于该星期几），“=”表示在周一开始的当前周内。设置日期时，低位单位（小时、分钟和秒）会被设为0。

> **示例**
> ```python
Domain('some_date', '<', 'now')  # now
Domain('some_date', '<', 'today')  # today at midnight
Domain('some_date', '<', '-3d +1H')  # now - 3 days + 1 hour
Domain('some_date', '<', '=3H')  # today at 3:00:00
Domain('some_date', '<', '=5d')  # 5th day of current month at midnight
Domain('some_date', '<', '=1m')  # January, same day of month at midnight
Domain('some_date', '>=', '=monday -1w')  # Monday of the previous week
```

### 删除

`Model.unlink() → Literal[True]`

删除`self`中的记录。

- **引发**——
  - [**AccessError**](#odoo.exceptions.AccessError)——如果不允许用户删除所有给定记录
  - [**UserError**](#odoo.exceptions.UserError)——如果该记录是其他记录的默认属性

### 记录（集）信息

`Model.ids`

返回与`self`对应的实际记录编号列表。

`odoo.models.env`

返回给定记录集的环境。

- **类型**——[`Environment`](#odoo.api.Environment)

`Model.exists() → Self`

`self`中存在的记录子集。它可用作对记录的测试：

```
if record.exists():
    ...
```

按照约定，新记录将作为存在的记录返回。

`Model.ensure_one() → Self`

验证当前记录集仅包含一条记录。

- **引发**——**odoo.exceptions.ValueError**——`len(self) != 1`

`Model.get_metadata() → list[ValuesType]`

返回有关给定记录的一些元数据。

- **返回**——针对每个请求记录的所有权字典列表，包含以下键：
  - id：对象编号
  - create_uid：创建该记录的用户
  - create_date：创建该记录的日期
  - write_uid：最后更改该记录的用户
  - write_date：该记录最后更改的日期
  - xmlid：用于引用此记录的XML编号（如果有），格式为`module.name`
  - xmlids：字典列表，其中xmlid格式为`module.name`，noupdate为布尔值
  - noupdate：一个布尔值，说明该记录是否会被更新

### 操作

记录集是不可变的，但可以使用各种集合运算组合相同模型的集合，从而返回新的记录集。

- `record in set`返回`record`（必须是单元素记录集）是否存在于`set`中。`record not in set`为相反的操作
- `set1 <= set2`和`set1 < set2`返回`set1`是否为`set2`的子集（分别为子集与真子集）
- `set1 >= set2`和`set1 > set2`返回`set1`是否为`set2`的超集（分别为超集与真超集）
- `set1 | set2`返回两个记录集的并集，即包含任一来源中所有记录的新记录集
- `set1 & set2`返回两个记录集的交集，即仅包含两个来源中都存在的记录的新记录集
- `set1 - set2`返回仅包含`set1`中*不在*`set2`中的记录的新记录集

记录集是可迭代的，因此可以使用常用的Python工具进行转换（[`map()`](https://docs.python.org/3/library/functions.html#map)、[`sorted()`](https://docs.python.org/3/library/functions.html#sorted)、`ifilter()`、…），但这些工具返回的要么是[`list`](https://docs.python.org/3/library/stdtypes.html#list)，要么是[迭代器](https://docs.python.org/3/glossary.html#term-iterator)，从而无法在其结果上调用方法，也无法使用集合运算。

因此，记录集提供了以下操作（在可能的情况下）返回记录集本身：

#### 筛选

`Model.filtered(func: str | Callable[[Self], bool] | Domain) → Self`

返回`self`中满足`func`的记录。

- **参数**——**func**——函数、域或以点分隔的字段名序列
- **返回**——满足func的记录的记录集，可能为空。

```python3
# only keep records whose company is the current user's
records.filtered(lambda r: r.company_id == user.company_id)

# only keep records whose partner is a company
records.filtered("partner_id.is_company")
```

`Model.filtered_domain(domain: DomainType) → Self`

返回`self`中满足该域并保持相同顺序的记录。

- **参数**——**domain**——[搜索域](#reference-orm-domains)。

<a id="map"></a>

#### 映射

`Model.mapped(func: str | Callable[[Self], T]) → list | BaseModel`

对`self`中的所有记录应用`func`，并将结果作为列表或记录集返回（如果`func`返回记录集）。在后一种情况下，返回的记录集的顺序是任意的。

- **参数**——**func**——函数或以点分隔的字段名序列
- **返回**——如果func为假则返回self，将func应用于所有`self`记录的结果。

```python3
# returns a list of summing two fields for each record in the set
records.mapped(lambda r: r.field1 + r.field2)
```

所提供的函数可以是字符串，以获取字段值：

```python3
# returns a list of names
records.mapped('name')

# returns a recordset of partners
records.mapped('partner_id')

# returns the union of all partner banks, with duplicates removed
records.mapped('partner_id.bank_ids')
```

> **注意**
> 自V13起，支持多关系字段访问，其工作方式类似于映射调用：
>
> ```python3
records.partner_id  # == records.mapped('partner_id')
records.partner_id.bank_ids  # == records.mapped('partner_id.bank_ids')
records.partner_id.mapped('name')  # == records.mapped('partner_id.name')
```

#### 排序

`Model.sorted(key: Callable[[Self], typing.Any] | str | None = None, reverse: bool = False) → Self`

返回按`key`排序的记录集`self`。

- **参数**——
  - **key**——可以是以下任一：
    - 返回每条记录比较键的单参数函数
    - 表示以逗号分隔的字段名列表的字符串，可带有可选的NULLS（FIRST|LAST）和（ASC|DESC）方向
    - `None`，在这种情况下，记录将按照默认模型的顺序排序
  - **reverse**——如果为`True`，则以相反顺序返回结果

```python3
# sort records by name
records.sorted(key=lambda r: r.name)
# sort records by name in descending order, then by id
records.sorted('name DESC, id')
# sort records using default order
records.sorted()
```

#### 分组

`Model.grouped(key: str | Callable[[Self], T]) → dict[typing.Any, Self]`

按`key`积极地对`self`的记录进行分组，返回从`key`的结果到记录集的字典。保证所有结果记录集都属于同一预取集。

提供了一种便捷方法，无需[`_read_group()`](#odoo.models.Model._read_group)的开销即可划分现有记录集，但不执行聚合。

> **注意**
> 与[`itertools.groupby()`](https://docs.python.org/3/library/itertools.html#itertools.groupby)不同，不关心输入顺序，但代价是无法延迟执行

- **参数**——**key**——从[`Model`](#odoo.models.Model)到（可哈希）值的可调用对象，或字段名。在后一种情况下，它等同于`itemgetter(key)`（即指定字段的值）

<a id="inheritance-and-extension"></a>

## 继承与扩展

Odoo提供了三种不同的机制，以模块化的方式扩展模型：

- 从现有模型创建新模型，向副本添加新信息，但保持原始模块不变
- 就地扩展其他模块中定义的模型，替换以前的版本
- 将模型的部分字段委托给其包含的记录

![../../../_images/inheritance_methods.png](https://www.odoo.com/documentation/19.0/_images/inheritance_methods.png)

### 经典继承

当同时使用`_inherit`和`_name`属性时，Odoo会使用现有模型（通过`_inherit`提供）作为基创建新模型。新模型从其基获得所有字段、方法和元信息（默认值等）。

```python
class Inheritance0(models.Model):
    _name = 'inheritance.0'
    _description = 'Inheritance Zero'

    name = fields.Char()

    def call(self):
        return self.check("model 0")

    def check(self, s):
        return "This is {} record {}".format(s, self.name)

class Inheritance1(models.Model):
    _name = 'inheritance.1'
    _inherit = ['inheritance.0']
    _description = 'Inheritance One'

    def call(self):
        return self.check("model 1")
```

并使用它们：

```
a = env['inheritance.0'].create({'name': 'A'})
b = env['inheritance.1'].create({'name': 'B'})

a.call()
b.call()
```

将产生：

> “这是模型0记录A”“这是模型1记录B”

第二个模型从第一个模型的`check`方法和其`name`字段继承，但重写了`call`方法，如同使用标准的[Python继承](https://docs.python.org/3/tutorial/classes.html#tut-inheritance)一样。

### 扩展

当使用`_inherit`但省略`_name`时，新模型将替换现有模型，实质上是就地扩展它。这对于向现有模型（在其他模块中创建）添加新字段或方法，或对其进行自定义或重新配置（例如更改其默认排序顺序）非常有用

```python
class Extension0(models.Model):
    _name = 'extension.0'
    _description = 'Extension zero'

    name = fields.Char(default="A")

class Extension0(models.Model):
    _inherit = 'extension.0'

    description = fields.Char(default="Extended")
```

```python3
record = env['extension.0'].create({})
record.read()[0]
```

将产生：

```
{'name': "A", 'description': "Extended"}
```

> **警告**
> 当`_inherit`设置为字符串时，则`_name`将被设置为相同的值，除非明确设置了`_name`。

> **注意**
> 除非已禁用，否则它还将产生各种[自动字段](#reference-fields-automatic)

### 委托

第三种继承机制提供了更大的灵活性（可在运行时更改）但功能较弱：使用`_inherits`，模型将当前模型上未找到的任何字段的查找*委托*给“子”模型。委托通过在父模型上自动设置的[`Reference`](#odoo.fields.Reference)字段执行。

主要区别在于含义。使用委托时，模型**具有一个**而不是**是一个**，从而将关系变为组合而不是继承

```python
class Screen(models.Model):
    _name = 'delegation.screen'
    _description = 'Screen'

    size = fields.Float(string='Screen Size in inches')

class Keyboard(models.Model):
    _name = 'delegation.keyboard'
    _description = 'Keyboard'

    layout = fields.Char(string='Layout')

class Laptop(models.Model):
    _name = 'delegation.laptop'
    _description = 'Laptop'

    _inherits = {
        'delegation.screen': 'screen_id',
        'delegation.keyboard': 'keyboard_id',
    }

    name = fields.Char(string='Name')
    maker = fields.Char(string='Maker')

    # a Laptop has a screen
    screen_id = fields.Many2one('delegation.screen', required=True, ondelete="cascade")
    # a Laptop has a keyboard
    keyboard_id = fields.Many2one('delegation.keyboard', required=True, ondelete="cascade")
```

```python3
record = env['delegation.laptop'].create({
    'screen_id': env['delegation.screen'].create({'size': 13.0}).id,
    'keyboard_id': env['delegation.keyboard'].create({'layout': 'QWERTY'}).id,
})
record.size
record.layout
```

将导致：

```
13.0
'QWERTY'
```

并且可以直接在委托字段上写入：

```
record.write({'size': 14.0})
```

> **警告**
> 使用委托继承时，方法*不会*被继承，只有字段会被继承

> **警告**
> - `_inherits`或多或少已实现，如果可以请避免使用它；
> - 链式`_inherits`基本上未实现，我们无法保证最终行为。

### 字段增量定义

字段被定义为模型类上的类属性。如果模型被扩展，还可以通过在子类上重新定义具有相同名称和相同类型的字段来扩展字段定义。在这种情况下，字段的属性取自父类，并被子类中给定的属性重写。

例如，下面的第二个类仅在字段`state`上添加了工具提示

```python
class FirstFoo(models.Model):
    state = fields.Selection([...], required=True)

class FirstFoo(models.Model):
    _inherit = ['first.foo']
    state = fields.Selection(help="Blah blah blah")

class WrongFirstFooClassName(models.Model):
    _name = 'first.foo'  # force the model name
    _inherit = ['first.foo']
    state = fields.Selection(help="Blah blah blah")
```

<a id="module-odoo.exceptions"></a>

## 错误管理

Odoo异常模块定义了几种核心异常类型。

这些类型可被RPC层理解。冒泡到RPC层的任何其他异常类型都将被视为“服务器错误”。

`exception odoo.exceptions.UserError(message)`

由客户端管理的一般错误。

通常是在用户尝试执行与记录当前状态不符的操作时。

`exception odoo.exceptions.RedirectWarning(message, action, button_text, additional_context=None)`

带有重定向用户可能性的警告，而不仅仅是显示警告消息。

- **参数**——
  - **message**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）——异常消息和前端模态内容
  - **action_id**（[*int*](https://docs.python.org/3/library/functions.html#int)）——执行重定向的动作的编号
  - **button_text**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）——放在将触发重定向的按钮上的文本。
  - **additional_context**（[*dict*](https://docs.python.org/3/library/stdtypes.html#dict)）——传递给action_id的参数。例如可用于将视图限制为active_ids。

`exception odoo.exceptions.AccessDenied(message='Access Denied')`

登录／密码错误。

> **注意**
> 回溯仅在日志中可见。

当您尝试使用错误的密码登录时。

`suppress_traceback()`

删除异常的回溯、原因和上下文，隐藏异常发生的位置，但保留异常消息。

在即将向用户打印此异常的所有情况下，都必须调用此方法。

如果异常仅记录在日志中，则可以保留回溯（即*不*调用此方法），因为日志只能由系统管理员访问。

`exception odoo.exceptions.AccessError(message)`

访问权限错误。

当您尝试读取不允许读取的记录时。

`exception odoo.exceptions.CacheMiss(record, field)`

缓存中缺少值。

当您尝试读取已刷新的缓存中的值时。

`exception odoo.exceptions.MissingError(message)`

缺少记录。

当您尝试在已删除的记录上写入时。

`exception odoo.exceptions.ValidationError(message)`

违反Python约束。

当您尝试使用数据库中已存在的登录名创建新用户时。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/backend/orm.html
