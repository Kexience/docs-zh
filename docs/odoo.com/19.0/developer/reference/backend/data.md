---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/backend/data.html
source_hash: sha256:e2a1f6e20f4edbfeb5ec2662ab552969a1c32086c3ee07cf66b5a539ad516eef
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 数据文件

Odoo在很大程度上由数据驱动，因此模块定义的一大部分就是定义其管理的各种记录：UI（菜单和视图）、安全（访问权限和记录规则）、报表和普通数据都是通过记录定义的。

<a id="structure"></a>

## 结构

在Odoo中定义数据的主要方式是通过XML数据文件：XML数据文件的总体结构如下：

- 在根元素`odoo`内的任意数量的操作元素

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!-- the root elements of the data file -->
<odoo>
    <operation/>
    ...
</odoo>
```

数据文件按顺序执行，操作只能引用先前定义的操作的结果

> **注意**
> 如果数据文件的内容预计仅应用一次，可以将odoo标志`noupdate`指定为1。如果文件中部分数据预计应用一次，可以将文件的这部分放在<data noupdate=”1”>域中。
>
> ```xml
<odoo>
    <data noupdate="1">
        <!-- Only loaded when installing the module (odoo-bin -i module) -->
        <operation/>
    </data>

    <!-- (Re)Loaded at install and update (odoo-bin -i/-u) -->
    <operation/>
</odoo>
```

<a id="core-operations"></a>

## 核心操作

### `record`

`record`恰当地定义或更新数据库记录，它具有以下属性：

`model (required)`

要创建（或更新）的模型的名称

`id`

此记录的[外部标识符](../../glossary.md#term-external-identifier)。强烈建议提供一个

- 对于记录创建，允许后续定义修改或引用此记录
- 对于记录修改，要修改的记录

`context`

创建记录时要使用的上下文

`forcecreate`

在更新模式下，如果记录不存在是否应创建该记录

需要[外部编号](../../glossary.md#term-external-id)，默认为`True`。

### `field`

每个记录可以由`field`标签组成，定义创建记录时要设置的值。没有`field`的`record`将使用所有默认值（创建）或不执行任何操作（更新）。

`field`具有强制性的`name`属性，即要设置的字段的名称，以及定义值本身的各种方法：

`Nothing`

如果未为该字段提供值，将在该字段上设置隐式的`False`。可用于清除字段，或避免对该字段使用默认值。

`search`

对于[关系字段](./orm.md#reference-fields-relational)，应为该字段模型上的[域](./orm.md#reference-orm-domains)。

将评估该域，使用它搜索该字段的模型，并将搜索结果设置为该字段的值。如果该字段是[`Many2one`](./orm.md#odoo.fields.Many2one)，则仅使用第一个结果

`ref`

如果提供了`ref`属性，其值必须是有效的[外部编号](../../glossary.md#term-external-id)，将查找该编号并将其设置为该字段的值。

主要用于[`Many2one`](./orm.md#odoo.fields.Many2one)和[`Reference`](./orm.md#odoo.fields.Reference)字段

`type`

如果提供了`type`属性，它用于解释和转换该字段的内容。该字段的内容可以通过使用`file`属性的外部文件提供，或通过节点的正文提供。

可用类型有：

`xml, html`

将`field`的子项提取为单个文档，评估以`%(external_id)s`形式指定的任何[外部编号](../../glossary.md#term-external-id)。`%%`可用于输出实际的*%*符号。

`file`

确保字段内容是当前模型中的有效文件路径，将`{module},{path}`对保存为字段值

`char`

直接将字段内容设置为该字段的值，不做更改

`base64`

[base64](https://tools.ietf.org/html/rfc3548.html#section-3)编码该字段的内容，与`file`*属性*结合使用很有用，例如将图像数据加载到附件中

`int`

将该字段的内容转换为整数并将其设置为该字段的值

`float`

将该字段的内容转换为浮点数并将其设置为该字段的值

`list, tuple`

应包含任意数量的具有与`field`相同属性的`value`元素，每个元素解析为生成的元组或列表的一项，并将生成的集合设置为该字段的值

`eval`

对于先前方法不适用的情况，`eval`属性仅评估提供给它的任何Python表达式，并将结果设置为该字段的值。

评估上下文包含各种模块（`time`、`datetime`、`timedelta`、`relativedelta`）、解析[外部标识符](../../glossary.md#term-external-identifiers)的函数（`ref`）以及适用时当前字段的模型对象（`obj`）

### `delete`

`delete`标签可以删除先前定义的任意数量的记录。它具有以下属性：

`model (required)`

应删除指定记录所在的模型

`id`

要删除的记录的[外部编号](../../glossary.md#term-external-id)

`search`

用于查找要删除的该模型的记录的[域](./orm.md#reference-orm-domains)

`id`和`search`是互斥的

<a id="function"></a>

### `function`

`function`标签使用提供的参数调用模型上的方法。它有两个强制性参数`model`和`name`，分别指定模型和要调用的方法的名称。

参数可以使用`eval`（应评估为调用该方法所用的一系列参数）或`value`元素（请参阅`list`值）提供。

```xml
<odoo>
    <data noupdate="1">
        <record id="partner_1" model="res.partner">
            <field name="name">Odude</field>
        </record>

        <function model="res.partner" name="send_inscription_notice"
            eval="[[ref('partner_1'), ref('partner_2')]]"/>

        <function model="res.users" name="send_vip_inscription_notice">
            <function eval="[[('vip','=',True)]]" model="res.partner" name="search"/>
        </function>
    </data>

    <record id="model_form_view" model="ir.ui.view">
        ...
    </record>
</odoo>
```

<a id="shortcuts"></a>

## 快捷方式

由于Odoo的一些重要结构模型复杂且涉及较多，数据文件提供了使用[记录标签](#reference-data-record)定义它们的更简短的替代方案：

### `menuitem`

使用多个默认值和回退定义`ir.ui.menu`记录：

`parent`

- 如果设置了`parent`属性，它应为另一个菜单项的[外部编号](../../glossary.md#term-external-id)，用作新项的父项
- 如果未提供`parent`，则尝试将`name`属性解释为以`/`分隔的菜单名称序列，并在菜单层次结构中找到位置。在该解释中，会自动创建中间菜单
- 否则，该菜单被定义为“顶级”菜单项（*并非*没有父项的菜单）

`name`

如果未指定`name`属性，则尝试从链接的动作（如果有）获取菜单名称。否则使用该记录的`id`

`groups`

`groups`属性被解释为`res.groups`模型的以逗号分隔的[外部标识符](../../glossary.md#term-external-identifiers)序列。如果[外部标识符](../../glossary.md#term-external-identifier)以减号（`-`）为前缀，则该组将从菜单的组中*删除*

`action`

如果指定，`action`属性应为打开菜单时要执行的动作的[外部编号](../../glossary.md#term-external-id)

`id`

该菜单项的[外部编号](../../glossary.md#term-external-id)

### `template`

创建[QWeb视图](../user_interface/view_architectures.md#reference-view-architectures-qweb)，仅需要视图的`arch`部分，并允许一些*可选*属性：

`id`

该视图的[外部标识符](../../glossary.md#term-external-identifier)

`name, inherit_id, priority`

与`ir.ui.view`上的相应字段相同（注：`inherit_id`应为[外部标识符](../../glossary.md#term-external-identifier)）

`primary`

如果设置为`True`并与`inherit_id`结合，则将该视图定义为主要视图

`groups`

以逗号分隔的组[外部标识符](../../glossary.md#term-external-identifiers)列表

`active`

指示该视图是否处于活动状态。如果处于非活动状态，其XPath规则将不会被应用，因此这主要与具有`inherit_id`的视图相关

> **注意**
> 在`<template>`节点本身上定义`active`值带有一个微妙之处：它仅在创建记录时被考虑。在后续更新中，该视图将被更新，但其`active`状态不会被更新。

### `asset`

创建[资源](../frontend/assets.md#frontend-assets-ir-asset)。

> **示例**
> ```xml
<asset id="website_something.some_style_asset" name="Some style asset" active="False">
    <bundle>web.assets_frontend</bundle>
    <path>website_something/static/src/some_style.scss</path>
</asset>
```

**属性**

`id`

该资源的[外部标识符](../../glossary.md#term-external-identifier)

`name`

与`ir.asset`上的相应字段相同

`active (optional)`

指示该资源是否处于活动状态

> **注意**
> 与`<template>`相同，在`<asset>`节点本身上定义`active`值带有一个微妙之处：它仅在创建记录时被考虑。在后续更新中，该资源将被更新，但其`active`状态不会被更新。

**子元素**

`<bundle> and <path>`

需要定义`ir.asset`上的相应字段（可以使用`<bundle>`子项上的`directive`属性控制`directive`字段）

`<field> (optional)`

就像在普通的`<record>`中一样，用于根据需要定义更多字段值

<a id="csv-data-files"></a>

## CSV数据文件

XML数据文件灵活且具有自描述性，但在批量创建同一模型的多个简单记录时非常冗长。

对于这种情况，数据文件也可以使用[csv](https://en.wikipedia.org/wiki/Comma-separated_values)，[访问权限](./security.md#reference-security-acl)通常就是这种情况：

- 文件名为`model_name.csv`
- 第一行列出要写入的字段，其中特殊字段`id`用于[外部标识符](../../glossary.md#term-external-identifiers)（用于创建或更新）
- 此后的每一行创建一个新记录

以下是定义国家/地区州`res.country.state.csv`的数据文件的前几行

```text
"id","country_id:id","name","code"
state_au_1,au,"Australian Capital Territory","ACT"
state_au_2,au,"New South Wales","NSW"
state_au_3,au,"Northern Territory","NT"
state_au_4,au,"Queensland","QLD"
state_au_5,au,"South Australia","SA"
state_au_6,au,"Tasmania","TAS"
state_au_7,au,"Victoria","VIC"
state_au_8,au,"Western Australia","WA"
state_us_1,us,"Alabama","AL"
state_us_2,us,"Alaska","AK"
state_us_3,us,"Arizona","AZ"
state_us_4,us,"Arkansas","AR"
state_us_5,us,"California","CA"
state_us_6,us,"Colorado","CO"
```

以更易读的格式呈现：

| id | country_id:id | name | code |
|---|---|---|---|
| state_au_1 | au | Australian Capital Territory | ACT |
| state_au_2 | au | New South Wales | NSW |
| state_au_3 | au | Northern Territory | NT |
| state_au_4 | au | Queensland | QLD |
| state_au_5 | au | South Australia | SA |
| state_au_6 | au | Tasmania | TAS |
| state_au_7 | au | Victoria | VIC |
| state_au_8 | au | Western Australia | WA |
| state_us_1 | us | Alabama | AL |
| state_us_2 | us | Alaska | AK |
| state_us_3 | us | Arizona | AZ |
| state_us_4 | us | Arkansas | AR |
| state_us_5 | us | California | CA |
| state_us_6 | us | Colorado | CO |

对于每一行（记录）：

- 第一列是要创建或更新的记录的[外部编号](../../glossary.md#term-external-id)
- 第二列是要链接到的国家/地区对象的[外部编号](../../glossary.md#term-external-id)（国家/地区对象必须事先已定义）
- 第三列是`res.country.state`的`name`字段
- 第四列是`res.country.state`的`code`字段

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/backend/data.html
