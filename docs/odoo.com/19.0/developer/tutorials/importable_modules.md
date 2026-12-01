---
source_url: https://www.odoo.com/documentation/19.0/developer/tutorials/importable_modules.html
source_hash: sha256:f927a1db97facf58ba1350e62e27a9b114f7eeee081c126fd45069a0a1d6ebf6
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 编写可导入的模块

> **重要**
> 本教程假定您已熟悉[服务器框架101](./server_framework_101.md)教程和[定义模块数据](./define_module_data.md)教程。

尽管作为开发者，我们更希望拥有Python的全部能力来编写我们的模块，但有时无法做到这一点；通常是在不允许部署自定义Python代码的托管解决方案上，例如[Odoo.com](https://www.odoo.com/start)平台。

然而，Odoo灵活的特性旨在开箱即用地允许自定义。虽然使用[Studio](https://www.odoo.com/documentation/19.0/applications/studio.html)可以实现很多功能，但也可以在[XML数据文件](./define_module_data.md)中定义模型、字段和逻辑。这使得开发、维护和部署这些自定义更加容易。

在本教程中，我们将学习如何在XML数据文件中定义模型、字段和逻辑，并将它们打包到一个模块中。这些有时被称为*可导入的模块*或*数据模块*。我们还将看到这种模块开发方法的局限性。

<a id="problem-statement"></a>

## 问题陈述

与[服务器框架101](./server_framework_101.md)教程一样，我们将处理房地产概念。

我们的目标是创建一个新应用，以与[服务器框架101](./server_framework_101.md)教程类似（尽管更简单）的方式管理房地产物业。我们将在XML数据文件中定义模型、字段和逻辑，而不是在Python文件中定义。

在本教程结束时，我们将能够在我们的应用中实现以下功能：

- 管理待售的房地产物业
- 在网站上发布这些物业
- 从网站在线接受报价
- 在物业售出时向买方开具发票

<a id="module-structure"></a>

## 模块结构

与任何开发项目一样，清晰的结构使代码更易于管理和维护。

与使用Python和XML文件的标准Odoo模块不同，数据模块仅使用XML文件。因此，预计您的工作树将如下所示：

```bash
estate
├── actions
│   └── *.xml
├── models
│   └── *.xml
├── security
│   └── ir.model.access.csv
│   └── estate_security.xml
├── views
│   └── *.xml
├── __init__.py
└── __manifest__.py
```

您将拥有的唯一Python文件是`__init__.py`和`__manifest__.py`文件。`__manifest__.py`文件将与任何Odoo模块的相同，但还将在`data`列表中导入其模型。

请记住按依赖顺序在`__manifest__.py`的`data`部分列出文件，通常从模型文件开始。

`__init__.py`文件为空，但如果您希望以经典方式部署模块（通过将其添加到附加模块路径中），则Odoo需要它来识别该模块。对于将被*导入*的模块，它并非严格必需，但保留它是一种良好的做法。

<a id="deploying-the-module"></a>

## 部署模块

要部署该模块，您需要创建该模块的zip文件并将其上传到您的Odoo实例。确保您的实例上已安装`base_import_module`模块，然后转到应用‣导入模块并上传该zip文件。您必须处于[开发者模式](https://www.odoo.com/documentation/19.0/applications/general/developer_mode.html#developer-mode)才能看到`Import Module`菜单项。

如果您修改了该模块，则需要创建新的zip文件并再次上传，这将重新加载该模块中的所有数据。但请注意，某些操作是不可能的，例如更改先前创建的字段的类型。以前版本模块创建的数据（如已删除的字段）不会被自动删除。一般来说，最简单的处理方法是使用全新的数据库，或在上传新版本之前卸载该模块。

上传模块时，向导将接受两个选项：

- `Force init`：如果您的模块已安装并且您再次上传它；勾选此选项将强制更新XML文件中标记为`noupdate="1"`的所有数据。
- `Import demo data`：不言自明

也可以使用带有`deploy`命令的[odoo-bin](../reference/cli.md)命令行工具来部署该模块：

```bash
$ odoo-bin deploy <path_to_your_module> https://<your_odoo_instance> --login <your_login> --password <your_password>
```

此命令还接受`--force`选项，它等同于向导中的Force init选项。

请注意，用于部署该模块的用户必须具有`Administration/Settings`访问权限。

> **练习**
> 1. 创建以下文件夹和文件：
>    - `/home/$USER/src/tutorials/estate/__init__.py`
>    - `/home/$USER/src/tutorials/estate/__manifest__.py`
>    `__manifest__.py`文件应仅定义我们模块的名称和依赖项。目前唯一必需的框架模块是`base`（以及`base_import_module`——尽管严格来说您的模块并不*依赖*于它，但您需要它才能导入您的模块）。
> 2. 创建模块的zip文件并将其上传到您的Odoo实例。

## 模型和基本字段

您可以想象，在XML文件中定义模型和字段不如在Python中那么直接。

由于数据文件是按顺序读取的，因此您必须按正确的顺序定义元素。例如，您必须先定义模型，然后才能在该模型上定义字段，并且必须先定义字段，然后才能将它们添加到视图中。

此外，XML比Python冗长得多。

让我们首先在我们模块的`models`目录中定义一个简单的模型来表示房地产物业。

Odoo模型作为`ir.model`记录存储在数据库中。与任何其他记录一样，它们可以在XML文件中定义：

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <record id="model_real_estate_property" model="ir.model">
        <field name="name">Real Estate Property</field>
        <field name="model">x_estate.property</field>
    </record>
</odoo>
```

请注意，在数据文件中定义的所有模型和字段都必须以`x_`为前缀；这是强制性的，用于将它们与在Python文件中定义的模型和字段区分开来。

与在Python中定义的经典模型一样，Odoo将自动向该模型添加几个字段：

- `id`（`Id`）该模型的记录的唯一标识符。
- `create_date`（[`Datetime`](../reference/backend/orm.md#odoo.fields.Datetime)）记录的创建日期。
- `create_uid`（[`Many2one`](../reference/backend/orm.md#odoo.fields.Many2one)）创建该记录的用户。
- `write_date`（[`Datetime`](../reference/backend/orm.md#odoo.fields.Datetime)）记录的最后修改日期。
- `write_uid`（[`Many2one`](../reference/backend/orm.md#odoo.fields.Many2one)）上次修改该记录的用户。

我们还可以向新模型添加几个字段。让我们添加一些简单字段，例如名称（字符串）、售价（浮点）、描述（作为html）和邮政编码（作为字符）。

与模型一样，字段只是`ir.model.fields`模型的记录，可以在数据文件中如此定义：

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <!-- ...model definition from before... -->
    <record id="field_real_estate_property_name" model="ir.model.fields">
        <field name="model_id" ref="estate.model_real_estate_property" />
        <field name="name">x_name</field>
        <field name="field_description">Name</field>
        <field name="ttype">char</field>
        <field name="required">True</field>
    </record>

    <record id="field_real_estate_property_selling_price" model="ir.model.fields">
        <field name="model_id" ref="estate.model_real_estate_property" />
        <field name="name">x_selling_price</field>
        <field name="field_description">Selling Price</field>
        <field name="ttype">float</field>
        <field name="required">True</field>
    </record>

    <record id="field_real_estate_property_description" model="ir.model.fields">
        <field name="model_id" ref="estate.model_real_estate_property" />
        <field name="name">x_description</field>
        <field name="field_description">Description</field>
        <field name="ttype">html</field>
    </record>

    <record id="field_real_estate_property_postcode" model="ir.model.fields">
        <field name="model_id" ref="estate.model_real_estate_property" />
        <field name="name">x_postcode</field>
        <field name="field_description">Postcode</field>
        <field name="ttype">char</field>
    </record>
</odoo>
```

您可以为新字段设置各种属性。对于基本字段，这些属性包括：

- `name`：字段的技术名称（必须以`x_`开头）
- `field_description`：字段的标签
- `help`：字段的帮助文本，显示在界面中
- `ttype`：字段的类型（例如`char`、`integer`、`float`、`html`等）
- `required`：字段是否为必填（默认值：`False`）
- `readonly`：字段是否为只读（默认值：`False`）
- `index`：字段是否已索引（默认值：`False`）
- `copied`：复制记录时是否复制该字段（对于非关系非计算字段，默认值为`True`，对于关系和计算字段，默认值为`False`）
- `translate`：字段是否可翻译（默认值：`False`）

也可以使用属性来控制HTML清理以及其他更高级的功能；有关完整列表，请参阅设置‣技术‣数据库结构‣字段菜单中数据库中的`ir.model.fields`模型，或参阅`base`模块中的`ir.model.fields`模型定义。

> **练习**
> 向下表添加以下基本字段：
>
> | 字段 | 类型 | 必填 |
> |---|---|---|
> | x_date_availability | Date |  |
> | x_expected_price | Float | True |
> | x_bedrooms | Integer |  |
> | x_living_area | Integer |  |
> | x_facades | Integer |  |
> | x_garage | Boolean |  |
> | x_garden | Boolean |  |
> | x_garden_area | Integer |  |
> | x_garden_orientation | Selection |  |
>
> `x_garden_orientation`字段必须具有4个可能的值：‘North’、‘South’、‘East’和‘West’。必须首先为该字段本身创建`ir.model.fields`记录，然后创建`ir.model.fields.selection`记录来创建选择列表。这些记录采用三个字段：`field_id`、`name`（界面中的名称）和`value`（数据库中的值）。还可以设置`sequence`字段，它控制选项在界面中显示的顺序（较小的序列值优先显示）。

<a id="default-values"></a>

### 默认值

在Python中，可以使用字段声明中的`default`参数在字段上设置默认值。在数据模块中，通过为每个字段创建`ir.default`记录来设置默认值。例如，可以通过创建以下记录，将`x_selling_price`字段的默认值设置为`100000`，适用于所有物业：

```xml
<odoo>
    <!-- ...model definition from before... -->
    <record id="default_real_estate_property_selling_price" model="ir.default">
        <field name="field_id" ref="estate.field_real_estate_property_selling_price" />
        <field name="json_value">100000</field>
    </record>
</odoo>
```

有关更多详细信息，请参阅设置‣技术‣动作‣用户定义的默认值菜单中数据库中的`ir.default`模型，或参阅`base`模块中的`ir.default`模型定义。

> **警告**
> 这些默认值是静态的，但可以使用`ir.default`记录的`user_id`和`company_id`字段按公司和／或用户进行设置。这意味着，例如，无法为`x_date_availability`字段设置“今天”这样的动态默认值。

<a id="security"></a>

## 安全

数据模块中的安全与Python模块中的安全完全相同，可在[第4章：安全简介](./server_framework_101/04_securityintro.md)中找到。

有关详细信息，请参阅该教程。

> **练习**
> 1. 在相应的文件夹中创建`ir.model.access.csv`文件，并在`__manifest__.py`文件中定义它。
> 2. 向组`base.group_user`授予读取、写入、创建和取消链接权限。
>
> 日志中的警告消息为您提供了大部分解决方案 ;-)

<a id="views"></a>

## 视图

视图是允许用户与数据交互的界面组件。它们在XML文件中定义，可在模块的`views`目录中找到。

由于视图和动作已在[第5章：终于有了可以体验的界面](./server_framework_101/05_firstui.md)和[第6章：基本视图](./server_framework_101/06_basicviews.md)中定义，因此我们在此不再详细介绍。

> **练习**
> 向`estate`模块添加基本界面。
>
> 向`estate`模块添加基本界面，以允许用户查看、创建、编辑和删除房地产物业。
>
> - 为模型`x_estate.property`创建一个动作。
> - 为模型`x_estate.property`创建一个树形视图。
> - 为模型`x_estate.property`创建一个表单视图。
> - 将这些视图添加到该动作中。
> - 向主菜单添加一个菜单项，以允许用户访问该动作。

## 关系

像Odoo这样的关系系统的真正威力在于将记录链接在一起的能力。在普通的Python模块中，可以用单行代码在模型上定义新字段，以将其链接到其他模型。在数据模块中，这仍然可能，但需要更多的工作，因为我们不能使用与Python中相同的语法。

与[第7章：模型之间的关系](./server_framework_101/07_relations.md)一样，我们将向`estate`模块添加一些关系。我们将添加指向以下内容的链接：

- 购买该物业的客户
- 出售该物业的房地产经纪人
- 物业类型：房屋、公寓、顶层公寓、城堡……
- 描述该物业特征的标签列表：舒适、翻新过……
- 收到的报价列表

<a id="many-to-one"></a>

### 多对一

多对一是指向另一个对象的简单链接。例如，为了定义指向`res.partner`的链接，我们可以在模型中定义一个新字段：

```xml
<odoo>
    <!-- ...model definition from before... -->
    <record id="field_real_estate_property_partner_id" model="ir.model.fields">
        <field name="model_id" ref="estate.model_real_estate_property" />
        <field name="name">x_partner_id</field>
        <field name="field_description">Customer</field>
        <field name="ttype">many2one</field>
        <field name="relation">res.partner</field>
    </record>
</odoo>
```

对于多对一字段，可以设置几个属性来详细说明该关系：

- `relation`：要链接到的模型的名称（必填）
- `ondelete`：删除记录时要执行的动作（默认值：`set null`）
- `domain`：要应用于该关系的域过滤器

> **练习**
> 1. 使用以下字段创建新模型`x_estate.property.type`：
>    | 字段 | 类型 | 必填 |
>    |---|---|---|
>    | `name` | Char | True |
> 2. 为模型`x_estate.property.type`添加动作、列表视图和菜单项。
> 3. 向模型`x_estate.property.type`添加访问权限，以向用户授予访问权限。
> 4. 在模型`x_estate.property`上创建以下字段：
>    | 字段 | 类型 | 必填 |
>    |---|---|---|
>    | `x_property_type_id` | Many2one（`x_estate.property.type`） | True |
>    | `x_partner_id`（买方） | Many2one（`res.partner`） |  |
>    | `x_user_id`（销售员） | Many2one（`res.users`） |  |
> 5. 将新字段包含在模型`x_estate.property`的表单视图中。

<a id="many-to-many"></a>

### 多对多

多对多是指向对象列表的关系。在我们的示例中，我们将定义指向新模型`x_estate.property.tag`的多对多关系。此标签表示物业的特征，例如：翻新过、舒适等。

一个物业可以有多个标签，一个标签可以分配给多个物业——这是典型的多对多关系。

多对多字段的定义方式与多对一字段相同，但将`ttype`设置为`many2many`。`relation`属性也设置为要链接到的模型的名称。可以设置其他属性来控制该关系：

- `relation_table`：用于该关系的表的名称
- `column1`和`column2`：用于该关系的列的名称

这些属性是可选的，通常仅在两个模型之间存在多个多对多字段以避免冲突时才应指定；在大多数情况下，Odoo ORM将能够确定要使用的正确关系表和列。

> **练习**
> 1. 使用以下字段创建新模型`x_estate.property.tag`：
>    | 字段 | 类型 | 必填 |
>    |---|---|---|
>    | `name` | Char | True |
> 2. 为模型`x_estate.property.tag`添加动作、列表视图和菜单项。
> 3. 向模型`x_estate.property.tag`添加访问权限，以允许用户访问。
> 4. 在模型`x_estate.property`上创建以下字段：
>    | 字段 | 类型 |
>    |---|---|
>    | `x_property_tag_ids` | Many2many（`x_estate.property.tag`） |
> 5. 将新字段包含在模型`x_estate.property`的表单视图中。

<a id="one-to-many"></a>

### 一对多

一对多是指向对象列表的关系。在我们的示例中，我们将定义指向新模型`x_estate.property.offer`的一对多关系。此报价表示客户为购买物业而提出的报价。

一对多字段的定义方式与多对一字段相同，但将`ttype`设置为`one2many`。`relation`属性也被设置为要链接到的模型的名称。必须设置另一个属性来控制关联：

- `relation_field`：相关模型上包含对父模型引用的字段（多对一字段）的名称。这用于将两个模型链接在一起。

> **练习**
> 1. 使用以下字段创建新模型`x_estate.property.offer`：
>    | 字段 | 类型 | 必填 | 值 |
>    |---|---|---|---|
>    | `x_price` | Float | True |  |
>    | `x_status` | Selection |  | Accepted, Refused |
>    | `x_partner_id` | Many2one (`res.partner`) | True |  |
>    | `x_property_id` | Many2one (`x_estate.property`) | True |  |
> 2. 为`x_estate.property.offer`模型添加访问权限，以允许用户访问。
> 4. 将字段`x_offer_ids`添加到你的`x_estate.property`模型及其表单视图中。

## 代码和业务逻辑之前的计算字段和关联字段？不，标题为计算字段和关联字段

<a id="computed-fields"></a>

### 计算字段

计算字段是Odoo中的核心概念，用于定义基于其他字段计算的字段。这对于从其他字段派生的字段很有用，例如子记录的总和（将销售订单中所有项目的价格相加）。

**参考**：与本主题相关的文档可在[计算字段](../reference/backend/orm.md#reference-fields-compute)中找到。

数据模块可以定义任何类型的计算字段，但与Python模块相比受到很大限制。实际上，由于数据模块旨在部署在不允许运行任意代码的系统上，因此允许的Python代码非常有限。

> **注意**
> 为数据模块编写的所有Python代码都在沙盒环境中执行，该环境限制了可执行的操作。例如，你无法导入库，无法访问任何操作系统文件，甚至无法向控制台打印。提供了一些实用工具，但这因所使用的沙盒环境类型而异。
>
> 在计算方法的情况下，沙盒非常有限，仅提供允许执行代码的最基本的实用工具。除了Python内置功能外，你还可以访问`datetime`、`dateutil`和`time`模块（例如，以帮助进行日期计算）。
>
> 另请注意，沙盒中禁用了“点赋值”，因此你无法在计算方法中编写`property.x_total_area = 1`。你必须使用字典访问：`property['x_total_area'] = 1`。用于字段*访问*的点表示法可正常工作：`property.x_garden_area`将返回`x_garden_area`字段的值。

我们之前在`x_estate.property`模型上定义了两个“面积”字段：`living_area`和`garden_area`。要在该模型上定义一个返回两个面积总和的计算字段，我们可以在数据模块中添加以下代码：

```xml
<odoo>
    <!-- ...model definition from before... -->
    <record id="field_real_estate_property_total_area" model="ir.model.fields">
        <field name="model_id" ref="estate.model_real_estate_property" />
        <field name="name">x_total_area</field>
        <field name="field_description">Total Area</field>
        <field name="ttype">float</field>
        <field name="depends">x_living_area,x_garden_area</field>
        <field name="compute"><![CDATA[ for property in self: property['x_total_area'] = property.x_living_area + property.x_garden_area
        ]]>
        </field>
    </record>
</odoo>
```

> **注意**
> 在服务器动作中，你迭代的是`records`变量，而在计算字段的情况下，你迭代的是包含计算该字段的记录集的`self`变量。

`depends`属性用于定义计算字段所依赖的字段，`compute`属性用于定义为计算该字段而执行的代码（使用Python代码）。

与Python模块中不同，计算字段默认是存储的。如果你希望计算字段不被存储（例如，出于性能原因或为避免数据库膨胀），你可以将`store`属性设置为`False`。`readonly`同样适用：如果你希望计算字段不可编辑，你需要将`readonly`属性设置为`True`。

`CDATA`部分用于向XML解析器指定内容是字符串而非XML；这可防止解析器尝试将Python代码解释为XML，或在模块安装时将代码插入数据库时添加多余空格等。

> **练习**
> 1. 如上所示，向`x_estate.property`模型添加一个返回`x_living_area`和`x_garden_area`字段总和的计算字段。
> 2. 将该字段包含在`x_estate.property`模型的表单视图中。

> **注意**
> 与Python模块中不同，无法为计算字段定义反向或搜索方法。

<a id="related-fields"></a>

### 关联字段

关联字段是计算字段的简化形式，通过多对一关联镜像另一个字段的值。

**参考**：与本主题相关的文档可在[关联字段](../reference/backend/orm.md#reference-fields-related)中找到。

关联字段可以是任何类型（关联遍历另一端的字段的类型）。它们的定义方式就像直接向模型添加字段一样，只是增加了一个`related`属性，该属性指定相关模型上包含要镜像的值的目标字段。

例如，如果我们想直接从`x_estate.property`模型访问买家的国家/地区，我们可以在数据模块中添加以下代码：

```xml
<odoo>
    <!-- ...model definition from before... -->
    <record id="field_real_estate_property_country_id" model="ir.model.fields">
        <field name="model_id" ref="estate.model_real_estate_property" />
        <field name="name">x_country_id</field>
        <field name="field_description">Buyer's Country</field>
        <field name="ttype">many2one</field>
        <field name="relation">res.country</field>
        <field name="related">x_partner_id.country_id</field>
    </record>
</odoo>
```

`related`属性用于指定相关模型上包含要镜像的值的目标字段。这必须是点分隔的字段名列表。

## 代码和业务逻辑

<a id="server-actions"></a>

### 服务器动作

在Python模块中，你可以自由在模型上定义任何方法。一种常见的使用模式是在模型上添加所谓的“动作”方法，然后将这些方法绑定到用户界面中的按钮（例如确认报价、发布发票等）。

在数据模块中，你可以通过定义绑定到模型的[服务器动作](../reference/backend/actions.md#reference-actions-server)来实现相同效果。服务器动作表示在服务器上动态运行的逻辑片段。这些动作可以直接在数据库中通过设置‣技术‣动作‣服务器动作菜单手动配置，并且可以是不同类型；在我们的情况下，我们将使用`code`类型，它允许我们在沙盒环境中运行任何Python代码。

此环境包含多个实用工具，以帮助你与Odoo数据库交互：

- `env`：记录的环境
- `model`：记录的模型
- `user`和`uid`：当前用户及其编号
- `datetime`、`dateutil`、`timezone`和`time`：帮助进行日期／时间计算的库
- `float_compare`：以给定精度比较两个浮点值的实用函数
- `b64encode`和`b64decode`：以base64编码和解码值的实用函数
- `Command`：帮助构建复杂表达式和命令的实用类（请参阅[ORM参考](../reference/backend/orm.md#reference-fields-relational)中的`Command`类）

此外，你可以通过`record`和`records`变量访问执行该动作的记录集（从表单视图执行动作时通常为单个记录，从列表视图执行动作时为多个记录）。

> **注意**
> 如果你的动作需要向客户端返回一个动作（例如将用户重定向到另一个视图），你可以在服务器动作的代码内将其分配给`action`变量。代码沙盒将在执行后检查代码中定义的变量，如果检测到`action`变量的存在，将自动返回它。
>
> 如果安装了`website`模块，`request`对象将在代码沙盒中可用，你可以将`response`对象分配给`response`变量，以类似方式向客户端返回响应。这在[网站控制器](#tutorials-importable-modules-website-controllers)部分有更详细的探讨。

例如，我们可以在`x_estate.property`模型上定义一个将所有报价的`x_status`字段设置为`Refused`的动作：

```xml
<record id="action_x_estate_property_refuse_all_offers" model="ir.actions.server">
    <field name="name">Refuse all offers</field>
    <field name="model_id" ref="estate.model_real_estate_property"/>
    <field name="state">code</field>
    <field name="code"><![CDATA[ for property in records: property.x_offer_ids.write({'x_status': 'refused'})]]></field>
</record>
```

要将此动作作为按钮包含在`x_estate.property`模型的表单视图中，我们可以在表单视图的标题中添加以下[按钮](../reference/user_interface/view_architectures.md#reference-view-architectures-form-button)节点：

```xml
<!-- form view definition from your code... -->
<header>
    <button name="estate.action_x_estate_property_refuse_all_offers" type="action" string="Refuse all offers"/>
</header>
```

也可以在齿轮图标（**）中添加一个条目来运行此动作（例如，以避免向已经拥挤的视图添加按钮）。为此，你可以将服务器动作*绑定*到模型和特定类型的视图：

```xml
<record id="action_x_estate_property_refuse_all_offers" model="ir.actions.server">
    <field name="name">Refuse all offers</field>
    <field name="model_id" ref="estate.model_real_estate_property"/>
    <field name="state">code</field>
    <field name="binding_model_id" ref="estate.model_real_estate_property"/>
    <field name="binding_view_types">tree,form</field>
    <field name="code"><![CDATA[ for property in records: property.x_offer_ids.write({'x_status': 'refused'})]]></field>
</record>
```

这将使该动作在`x_estate.property`模型的齿轮图标（**）中可用，位于列表（通过复选框选择一条或多条记录时）和表单视图中。

> **练习**
> 1. 向`x_estate.property.offer`模型添加一个服务器动作，该动作将报价的`x_status`字段设置为`Accepted`，并相应更新所附房产的售价和买家。此动作还应将同一房产上的所有其他报价标记为`Refused`。
> 2. 在报价的嵌入式列表视图中包含一个允许执行此动作的按钮
>
> > ![../../_images/offer_accept_button.png](https://www.odoo.com/documentation/19.0/_images/offer_accept_button.png)

### 覆盖Python模型

<a id="via-ui-elements"></a>

#### 通过用户界面元素

与Python模块中不同，无法干净地覆盖Python模型的方法。

然而，在某些情况下，可以替换调用这些方法的用户界面元素，并在服务器动作中拦截对这些方法的调用。

一个典型的例子是与Odoo的`Sales`应用集成。假设你的房地产模块与销售应用程序集成，以便当销售特定产品时（例如，管理房产销售的报价），你希望在模块中自动创建新的房产记录。

要实现这一点，你需要：

- 创建一个调用按钮原始方法的服务器动作，并在该方法调用之前或之后添加自定义逻辑
- 将视图中的按钮替换为调用该服务器动作的自定义按钮

```xml
<record id="view_sale_order_form" model="ir.ui.view">
    <field name="name">sale.order.form.inherit.estate</field>
    <field name="model">sale.order</field>
    <field name="inherit_id" ref="sale.view_order_form" />
    <field name="arch" type="xml">
        <xpath expr="//button[@name='action_confirm'][@type='object']" position="attributes">
            <attribute name="type">action</attribute>
            <attribute name="name">estate.action_x_estate_property_create_from_sale_order</attribute>
        </xpath>
        <!-- since the button is present twice in the original view, we need to replace it twice -->
        <xpath expr="//button[@name='action_confirm'][@type='object']" position="attributes">
            <attribute name="type">action</attribute>
            <attribute name="name">estate.action_x_estate_property_create_from_sale_order</attribute>
        </xpath>
    </field>
</record>

<record id="action_x_estate_property_create_from_sale_order" model="ir.actions.server">
    <field name="name">Confirm and create property from sale order</field>
    <field name="model_id" ref="sale.model_sale_order"/>
    <field name="state">code</field>
    <field name="code"><![CDATA[ for order in records: order.action_confirm() property_type = env['x_estate.property.type'].sudo().search([('x_name', '=', 'Other')], limit=1)
    property = env['x_estate.property'].sudo().create({
        'x_name': order.name,
        'x_expected_price': 0,
        'x_selling_price': 0,
        'x_sale_order_id': order.id,
        'x_property_type_id': property_type.id,
    })
    ]]></field>
</record>
```

<a id="via-automation-rules"></a>

#### 通过自动化规则

自动化规则是一种基于特定触发器（如状态更改、添加标签等）对数据库中的记录自动执行动作的方法。它们可用于将行为与记录的生命周期事件关联，例如在报价被接受时发送电子邮件。

使用自动化规则来扩展标准行为可能比基于用户界面的方法更稳健，因为即使生命周期事件以按钮以外的其他方式触发（例如，通过网络钩子或直接调用方法；例如通过门户或电子商务确认报价时），它也会运行。然而，它们设置起来有点繁琐，因为需要通过设置要监视的特定字段等来确保自动化仅在适当的时刻运行。

**文档**：与本主题相关的更完整文档可在[自动化规则](https://www.odoo.com/documentation/19.0/applications/studio/automated_actions.html)中找到。

> **注意**
> 自动化规则不是`base`模块的一部分；它们随`base_automation`模块提供；因此，如果你在数据模块中定义自动化规则，你需要确保`base_automation`是模块依赖项的一部分。
>
> 安装后，自动化规则通过设置‣技术‣自动化‣自动化规则菜单进行管理。

自动化规则对于将数据模块与现有标准Odoo模块关联特别有用。由于数据模块无法覆盖方法，将自动化与标准模型的生命周期更改关联是扩展标准模块的常用方法。

如果我们使用自动化规则重写上一节中的示例，需要进行一些更改：

- 服务器动作不应再调用按钮的原始方法（相反，原始方法将触发更改，从而触发自动化规则）
- 不需要视图扩展
- 我们需要定义一个自动化规则，以便在适当的事件上触发服务器动作

```xml
<record id="action_x_estate_property_create_from_sale_order" model="ir.actions.server">
    <field name="name">Create property from sale order</field>
    <field name="model_id" ref="sale.model_sale_order"/>
    <field name="state">code</field>
    <field name="code"><![CDATA[ for order in records: property_type = env['x_estate.property.type'].sudo().search([('x_name', '=', 'Other')], limit=1)
    property = env['x_estate.property'].sudo().create({
        'x_name': order.name,
        'x_expected_price': 0,
        'x_selling_price': 0,
        'x_sale_order_id': order.id,
        'x_property_type_id': property_type.id,
    })
    ]]></field>
</record>

<record id="automation_rule_x_estate_property_create_from_sale_order" model="base.automation">
    <field name="name">Create property from sale order</field>
    <field name="model_id" ref="sale.model_sale_order"/>
    <field name="trigger">on_state_set</field>
    <field name="trg_selection_field_id" ref="sale.selection__sale_order__state__sale"/>
    <field name="trigger_field_ids" eval="[(4, ref('sale.field_sale_order__state'))]"/>
    <field name="action_server_ids" eval="[(4, ref('estate.action_x_estate_property_create_from_sale_order'))]"/>
</record>
```

请注意，指向标准Odoo模型、字段、选项值等的[XML标识](./define_module_data.md#tutorials-define-module-data-xml-id)可在Odoo实例本身中找到，方法是导航到技术菜单中的相应记录，并使用调试菜单的`View Metadata`菜单项。模型的XML标识只是将模型名称中的点替换为下划线并以`model_`为前缀（例如，`sale.model_sale_order`是在`sale`模块中定义的`sale.order`）；字段的XML标识是将模型名称中的点替换为下划线并以`field_`为前缀、加上模型名称和字段名称（例如，`sale.field_sale_order__name`是在`sale`模块中定义的`sale.order`模型的`name`字段的XML标识）。

<a id="website-controllers"></a>

### 网站控制器

Odoo中的HTTP控制器通常在模块的`controllers`目录中定义。在数据模块中，如果安装了网站模块，可以定义行为类似于控制器的服务器动作。

安装网站模块后，服务器动作可以标记为`Available on the website`并给定路径（完整路径始终以`/website/action`为前缀，以避免网址冲突）；全局`request`对象将在代码服务器动作的局部作用域中可用。

`request`对象提供了多种方法来访问请求正文：

- `request.get_http_params()`：从查询字符串和正文中存在的表单中提取键值对（包括`application/x-www-form-urlencoded`和`multipart/form-data`）。
- `request.get_json_data()`：从请求正文中提取JSON数据。

由于无法从服务器动作内返回值，要定义要返回的响应，可以将类似响应的对象分配给`response`变量，该变量将自动返回给网站。

以下是简单网站控制器的示例，当调用网址`/website/action/estate`时将返回房产列表：

```xml
<record id="server_action_estate_list" model="ir.actions.server">
    <field name="name">Estate List Controller</field>
    <field name="model_id" ref="estate.model_real_estate_property" />
    <field name="website_published">True</field>
    <field name="website_path">estate</field>
    <field name="state">code</field>
    <field name="code"><![CDATA[ html = '<html><body><h1>Properties</h1><ul>' for property in request.env['x_estate.property'].search([]):
    html += f'<li>{property.x_name}</li>'
html += '</ul></body></html>'
response = request.make_response(html)
    ]]></field>
</record>
```

`request`对象中有多种有用的方法可用于生成响应对象：

- `request.render(template, qcontext=None, lazy=True, **kw)`用于使用其xmlid渲染QWeb模板；额外的关键字参数会被转发到`werkzeug.Response`对象（例如用于设置cookies、headers等）。
- `request.redirect(location, code=303, local=True)`用于重定向到不同的网址；`local`参数用于指定重定向是否应相对于网站（默认为`True`）。
- `request.not_found()`用于返回`werkzeug.HTTPException`异常，以向网站发出404错误信号。
- `request.make_response(data, headers=None, cookies=None, status=200)`用于手动创建`werkzeug.Response`对象；`status`参数是要返回的HTTP状态码（默认为200）。
- `request.make_json_response(data, headers=None, cookies=None, status=200)`用于手动创建JSON响应；数据将使用`json.dumps`实用工具进行json序列化；这对于通过API调用建立服务器到服务器的通信可能很有用。

有关实现细节或其他（不太常见的）方法，请参阅`odoo.http`模块中`Request`对象的实现。

请注意，安全问题留给开发者处理（通常通过安全规则或使用`sudo`访问记录）。

> **注意**
> 服务器动作的`model_id`字段中使用的模型必须可供公共用户进行写入操作，服务器动作才能运行；否则服务器动作将返回403错误。避免授权的一种方法是将服务器动作链接到公共用户已可访问的模型，一个典型（虽然奇怪）的示例是将服务器动作链接到`ir.filters`模型。

> **练习**
> 向您的模块添加JSON API，以便外部服务可以检索待售房产列表。
>
> 1. 向模型添加新的`x_api_published`字段，以控制房产是否在API上发布
> 2. 添加访问权限记录，以允许公共用户读取和写入模型
> 3. 通过为写入操作添加带有不可能域的记录规则（例如`[('id', '=', False)]`），阻止公共用户的任何写入
> 4. 添加记录规则，以便公共用户可以读取标记为`x_api_published`的房产
> 5. 添加服务器动作，以便在调用网址`/website/action/estate`时以JSON格式返回房产列表

<a id="a-sprinkle-of-javascript"></a>

## JavaScript点缀

虽然可导入模块不能包含Python文件，但JavaScript文件没有此类限制。向可导入模块添加JavaScript文件与向标准Odoo模块添加完全相同。

这意味着可导入模块可以包含新的字段组件，甚至是全新的视图。

例如，让我们向Estate模块添加一个简单的‘tour’。Tour是Odoo中用于通过引导用户浏览应用程序来帮助用户上手的标准机制。

只需在`static/src/js/tour.js`中添加此文件，即可添加只有一个步骤的非常精简的tour：

```js
import { registry } from "@web/core/registry";


registry.category("web_tour.tours").add('estate_tour', {
    url: "/web",
    steps: () => [{
    trigger: '.o_app[data-menu-xmlid="estate.menu_root"]',
    content: 'Start selling your properties from this app!',
    run: "click",
    }],
});
```

然后，您需要在清单文件中将该文件包含在相应的资源包中：

```py
{
    "name": "Real Estate",
    # [...]
    "assets": {
        "web.assets_backend": [
            "estate/static/src/js/tour.js",
        ],
    },
}
```

您还需要在data文件夹中的新estate_tour.xml文件中添加一条xml记录，以便显示您的tour：

```xml
<record id="estate_tour" model="web_tour.tour">
    <field name="name">estate_tour</field>
    <field name="sequence">2</field>
    <field name="rainbow_man_message">Welcome! Happy exploring.</field>
</record>
```

> **注意**
> 与普通Python模块不同，可导入模块不支持glob扩展；因此，您需要具体列出要包含在模块中的每个文件。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/tutorials/importable_modules.html
