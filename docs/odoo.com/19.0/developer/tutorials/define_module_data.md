---
source_url: https://www.odoo.com/documentation/19.0/developer/tutorials/define_module_data.html
source_hash: sha256:5a1ea021bf2621f3431c4a5abd78f113a0a2b785879ed8893d90e4365728b1a2
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 定义模块数据

> **重要**
> 本教程是[服务器框架101](./server_framework_101.md)教程的扩展。请确保您已完成该教程，并使用您已构建的`estate`模块作为本教程中练习的基础。

## 数据类型

<a id="master-data"></a>

### 主数据

主数据通常是模块技术或业务需求的一部分。换句话说，此类数据通常是模块正常工作所必需的。安装模块时将始终安装这些数据。

我们之前已经接触过技术数据，因为我们已经定义了[视图](../reference/user_interface/view_records.md)和[动作](../reference/backend/actions.md)。这些就是一种主数据。

除了技术数据之外，还可以定义业务数据，例如国家、货币、计量单位，以及完整的国家本地化（法定报表、税定义、会计科目表）等等……

<a id="demo-data"></a>

### 演示数据

除了模块正常工作所需的主数据之外，我们还可以提供用于演示目的的数据：

- 帮助销售代表快速进行演示。
- 为开发人员提供一组可用的数据，用于测试新功能，并查看这些新功能在他们自己可能未添加的数据下的显示效果。
- 测试数据是否正确加载，且不会引发错误。
- 在创建新数据库时快速设置大部分要使用的功能。

数据库管理器允许您创建带有演示数据的数据库。通过命令行使用[`--with-demo`](../reference/cli.md#cmdoption-odoo-bin-with-demo)也可以实现同样的效果。

```bash
$ ./odoo-bin -h
Usage: odoo-bin [options]

Options:
--version             show program's version number and exit
-h, --help            show this help message and exit

Common options:
  [...]
  --with-demo         install demo data in new databases
[...]

$ ./odoo-bin --addons-path=... -d new-db -i base --with-demo
```

## 数据声明

<a id="manifest"></a>

### 清单文件

**参考**：与本主题相关的文档可以在[模块清单文件](../reference/backend/module.md#reference-module-manifest)中找到。

数据通过CSV或XML进行声明。每个包含数据的文件都必须添加到清单文件中才能被加载。

在清单文件中用于添加新数据的键是用于主数据的`data`和用于演示数据的`demo`。这两个值都应该是字符串列表，表示声明数据的文件的相对路径。

通常，演示数据位于`demo`文件夹中，视图和动作位于`views`文件夹中，与安全相关的数据位于`security`文件夹中，其他数据位于`data`文件夹中。

如果您的工作树如下所示：

```bash
estate
├── data
│   └── master_data.xml
├── demo
│   └── demo_data.xml
├── models
│   ├── *.py
│   └── __init__.py
├── security
│   └── ir.model.access.csv
├── views
│   └── estate_property_offer_views.xml
├── __init__.py
└── __manifest__.py
```

您的清单文件应如下所示：

```python
# -*- coding: utf-8 -*-

{
    "name": "Real Estate",
    "depends": [
        ...
    ],
    "data": [
        "security/ir.model.access.csv",  # CSV and XML files are loaded at the same place
        "views/estate_property_offer_views.xml",  # Views are data too
        "data/master_data.xml",  # Split the data in multiple files depending on the model
    ],
    "demo": [
        "demo/demo_data.xml",
    ]
    "application": True,
}
```

<a id="csv"></a>

### CSV

**参考**：与本主题相关的文档可以在[CSV数据文件](../reference/backend/data.md#reference-data-csvdatafiles)中找到。

声明简单数据最简单的方法是使用CSV格式。但其功能有限：对于简单模型的长列表请使用它，其他情况请优先使用XML。

```text
id,field_a,field_b,related_id:id
id1,valueA1,valueB1,module.relatedid
id2,valueA2,valueB2,module.relatedid
```

您的IDE可能有一个扩展，可以为CSV文件提供语法高亮

- [Atom](https://atom.io/packages/rainbow-csv)。
- [PyCharm/IntelliJ](https://plugins.jetbrains.com/plugin/10037-csv-plugin)。
- [Vim](https://github.com/mechatroner/rainbow_csv)。
- [Visual Studio](https://marketplace.visualstudio.com/items?itemName=mechatroner.rainbow-csv)。

> **练习**
> 为`estate`模块添加一些标准的房地产物业类型：Residential、Commercial、Industrial和Land。这些应始终被安装。

### XML

**参考**：与本主题相关的文档可以在[数据文件](../reference/backend/data.md#reference-data)中找到。

当要创建的数据更复杂时，用XML来完成可能有用，甚至是必要的。

```xml
<odoo>
  <record id="id1" model="tutorial.example">
    <field name="field_a">valueA1</field>
    <field name="field_b">valueB1</field>
  </record>

  <record id="id2" model="tutorial.example">
    <field name="field_a">valueA2</field>
    <field name="field_b">valueB2</field>
  </record>
</odoo>
```

> **练习**
> 为`estate`模块创建一些演示数据。
>
> | 字段 | 值 | 值 |
> |---|---|---|
> | name | Big Villa | Trailer home |
> | state | New | Cancelled |
> | description | A nice and big villa | Home in a trailer park |
> | postcode | 12345 | 54321 |
> | date_availability | 2020-02-02 | 1970-01-01 |
> | expected_price | 1,600,000 | 100,000 |
> | selling_price |  | 120,000 |
> | bedrooms | 6 | 1 |
> | living_area | 100 | 10 |
> | facades | 4 | 4 |
> | garage | True | False |
> | garden | True |  |
> | garden_area | 100000 |  |
> | garden_orientation | South |  |

<a id="data-extension"></a>

#### 数据扩展

在核心培训期间，我们在[第12章：继承](./server_framework_101/12_inheritance.md)一章中看到，我们可以继承（扩展）现有视图。这是数据扩展的一个特例：任何数据都可以在模块中扩展。

当您在新模块中向现有模型添加新字段时，您可能希望在您所依赖的模块中创建的记录上填充这些字段。这通过给出您要扩展的记录的`xml_id`来完成。它不会替换它，在本例中，我们将为这两条记录将`field_c`设置为给定值。

```xml
<odoo>
  <record id="id1" model="tutorial.example">
    <field name="field_c">valueC1</field>
  </record>

  <record id="id2" model="tutorial.example">
    <field name="field_c">valueC2</field>
  </record>
</odoo>
```

<a id="ref"></a>

#### `ref`

关联字段可以使用`ref`键进行设置。该键的值是您要关联的记录的`xml_id`。请记住，`xml_id`由首次声明数据的模块的名称、后跟一个点、后跟记录的`id`组成（如果您位于声明它的模块中，仅使用`id`也可以）。

```xml
<odoo>
  <record id="id1" model="tutorial.example">
    <field name="related_id" ref="module.relatedid"/>
  </record>
</odoo>
```

> **练习**
> 为您创建的物业创建一些演示数据报价。
>
> 使用`base`中定义的业务伙伴创建报价。
>
> | 业务伙伴 | 房地产 | 价格 | 有效期 |
> |---|---|---|---|
> | Azure Interior | Big Villa | 10000 | 14 |
> | Azure Interior | Big Villa | 1500000 | 14 |
> | Deco Addict | Big Villa | 1500001 | 14 |

> **练习**
> 确保您的两个演示物业在创建时其物业类型均设置为Residential。

<a id="eval"></a>

#### `eval`

要分配给字段的值并不总是简单的字符串，您可能需要对其进行计算。它还可用于优化关联值的插入，或因为约束迫使您批量添加关联值。请参阅：[添加X2many字段](#tutorials-define-module-data-x2m)。

```xml
<odoo>
  <record id="id1" model="tutorial.example">
    <field name="year" eval="datetime.now().year+1"/>
  </record>
</odoo>
```

> **练习**
> 您添加的报价应始终采用相对于模块安装的日期。

<a id="search"></a>

#### `search`

有时，您需要调用ORM来执行`search`。这在CSV格式中是不可行的。

```xml
<odoo>
  <record id="id1" model="account.move.line">
    <field name="account_id" search="[
      ('user_type_id', '=', ref('account.data_account_type_direct_costs')),
      ('company_id', '=', obj().env.company.id)]
    "/>
  </record>
</odoo>
```

在此代码片段中，需要这样做是因为主数据取决于已安装的本地化。

<a id="function"></a>

#### `function`

在加载数据时，您可能还需要执行python代码。

```xml
<function model="tutorial.example" name="action_validate">
    <value eval="[ref('demo_invoice_1')]"/>
</function>
```

> **练习**
> 使用“接受报价”按钮验证其中一个演示数据报价。拒绝其他报价。

<a id="add-x2many-fields"></a>

### 添加X2many字段

**参考**：与本主题相关的文档可以在[`Command`](../reference/backend/orm.md#odoo.fields.Command)中找到。

如果您需要在One2many或Many2many字段中添加关联数据，可以使用[`Command`](../reference/backend/orm.md#odoo.fields.Command)方法来实现。

```xml
<odoo>
  <record id="id1" model="tutorial.example">
    <field name="related_ids" eval="[
        Command.create({
            'name': 'My name',
        }),
        Command.create({
            'name': 'Your name',
        }),
        Command.link(ref('model.xml_id')),
    ]"/>
  </record>
</odoo>
```

> **练习**
> 创建一个新的物业，但这次在关联到报价的One2many字段内直接创建一些报价。

<a id="accessing-the-data"></a>

## 访问数据

> **警告**
> 您绝不应在演示数据声明之外访问演示数据，即使在测试中也不行。

有多种方法可以访问主数据／演示数据。

在python代码中，您可以使用`env.ref(self, xml_id, raise_if_not_found=True)`方法。它返回与您指定的`xml_id`关联的记录集。

在XML中，您可以像这样使用`ref`键

```xml
<odoo>
  <record id="id1" model="tutorial.example">
    <field name="related_id" ref="module.relatedid"/>
  </record>
</odoo>
```

它将调用ref方法，并将返回的记录的标识存储在标识为`id1`的`tutorial.example`类型记录的`related_id`字段上。

在CSV中，列的标题必须以后缀`:id`或`/id`结尾。

```text
id,parent_id:id,name
"child1","module.parent","Name1"
"child2","module.parent","Name2"
"child3","module.parent","Name3"
```

在SQL中，这更复杂，请参阅[高级部分](#tutorials-define-module-data-xml-id)。

> **警告**
> 数据始终可能被用户删除。编写代码时请始终考虑到这一点，采取防御性编码。

## 高级

<a id="what-is-the-xml-id"></a>

### 什么是XML标识？

因为我们不希望数据库的每个SQL表中都有一个`xml_id`列，所以我们需要一种机制来存储它。这通过`ir.model.data`模型来完成。

它包含记录的名称（即`xml_id`）以及定义它的模块、定义它的模型和它的标识。

<a id="no-update"></a>

### 不更新

使用`noupdate`标志创建的记录在升级创建它们的模块时不会被更新，但如果它们尚不存在，则会被创建。

> **注意**
> `odoo-bin -i module`将绕过此设置并始终加载数据。但通常不应在生产数据库上这样做。

```xml
<odoo noupdate="1">
  <record id="id1" model="model">
    <field name="fieldA" eval="True"/>
  </record>
</odoo>
```

<a id="import-as-sql"></a>

### 作为SQL导入

在某些情况下，直接在SQL中进行导入是有意义的。但不建议这样做，因为它绕过了ORM的所有功能、计算字段（包括元数据）和python约束。

> **注意**
> 通常，使用原生SQL也会绕过ACL并增加注入的风险。
>
> **参考**：[Odoo中的安全性](../reference/backend/security.md#reference-security)

- 它可以极大地加快导入时间[对于大文件](https://github.com/odoo/enterprise/blob/d46cceef8c594b9056d0115edb7169e207a5986f/product_unspsc/hooks.py#L19)。
- 对于更复杂的导入，例如[翻译](https://github.com/odoo/odoo/blob/e1f8d549895cd9c459e6350430f30d541d02838a/odoo/addons/base/models/ir_translation.py#L24)。
- 可能需要[初始化数据库](https://github.com/odoo/odoo/blob/e1f8d549895cd9c459e6350430f30d541d02838a/odoo/addons/base/data/base_data.sql)。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/tutorials/define_module_data.html
