---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/user_interface/view_records.html
source_hash: sha256:c14e0af5f47a2b9598d9daa13616c5d1d1a9e27d7b985dbc25665313f2e25926
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 视图记录

视图定义了记录应如何向最终用户显示。它们以XML指定，并作为记录本身存储，这意味着它们可以独立于其所代表的模型进行编辑。它们非常灵活，允许对其控制的屏幕进行高度定制。存在多种[视图类型](#reference-view-records-types)。每种代表一种可视化模式：*form*、*list*、*kanban*等。

<a id="generic-structure"></a>

## 通用结构

基本视图通常具有下面定义的通用最小结构。占位符以全大写表示。

```xml
<record id="ADDON.MODEL_view_TYPE" model="ir.ui.view">
  <field name="name">NAME</field>
  <field name="model">MODEL</field>
  <field name="arch" type="xml">
    <VIEW_TYPE>
      <views/>
    </VIEW_TYPE>
  </field>
</record>
```

<a id="view-types"></a>

## 视图类型

`Form`

显示并编辑单条记录的数据。

`List`

查看并编辑多条记录。

`Search`

应用过滤器并执行搜索。结果显示在当前的列表、看板……视图中。

`Kanban`

将记录显示为“卡片”，可配置为小模板。

`Qweb`

报表、网站……的模板化。

`Graph`

在多条记录或记录组上可视化聚合。

`Pivot`

将聚合显示为[透视表](https://en.wikipedia.org/wiki/Pivot_table)。

`Calendar`

将记录显示为按日、按周、按月或按年日历中的事件。

`Cohort Enterprise feature`

显示并理解某些数据在一段时间内的变化方式。

`Gantt Enterprise feature`

将记录显示为甘特图。

`Grid Enterprise feature`

在数字单元格中显示计算信息；几乎不可配置。

`Map Enterprise feature`

将记录显示在地图上，以及它们之间的路线。

<a id="fields"></a>

## 字段

视图记录公开了多个字段。

`class odoo.addons.base.models.ir_ui_view.IrUiView`

`name`

仅在某种列表中查找视图时用作视图的助记／描述。大多数Odoo视图名称以附加模块的名称开头，以所讨论的视图类型结尾。

- **要求** — 可选
- **类型** — [`Char`](../backend/orm.md#odoo.fields.Char)

`model`

与视图关联的模型（如适用）。

- **要求** — 必填
- **类型** — [`Char`](../backend/orm.md#odoo.fields.Char)

`arch`

根据[视图类型](./view_architectures.md)的视图布局描述。

- **要求** — 可选
- **类型** — [`Text`](../backend/orm.md#odoo.fields.Text)

`priority`

通过指定`model`和`type`请求视图时，将返回优先级最低的匹配视图（即默认视图）。

它还定义了[视图解析](#reference-view-records-inheritance-resolution)期间视图应用的顺序。当通过`id`请求视图且其模式不是`primary`时，将匹配其`mode`＝`primary`的*最近*父级。

- **要求** — 可选
- **类型** — [`Integer`](../backend/orm.md#odoo.fields.Integer)

`inherit_id`

对将应用[继承](#reference-view-records-inheritance)的父视图的引用。默认使用其值。使用`ref`属性并以`ref="ADDON.MODEL_parent_view_TYPE"`指定父级。

如果在同一模块的记录上进行继承，则不需要附加模块名称（点之前）。

有关更多信息，请参见[继承](#reference-view-records-inheritance)。

- **要求** — 可选
- **类型** — [`Many2one`](../backend/orm.md#odoo.fields.Many2one)

`mode`

仅当此视图继承自另一视图（设置了`inherit_id`）时适用。

`extension`

如果请求了该视图，则查找最近的主视图（通过`inherit_id`）。然后，应用所有使用此视图的模型继承自它的视图。

`primary`

最近的主视图将被完全解析（即使它使用与当前不同的模型）。然后，应用该视图的[继承规范](#reference-view-records-inheritance-specs)，结果将用作此视图的实际架构。

想要在使用`inherit_id`时覆盖`mode`的一种情况是委托继承。在这种情况下，派生模型与其父级分离，与其中一个匹配的视图不会与另一个匹配。假设从与父模型关联的视图继承，并希望自定义派生视图以显示来自派生模型的数据，则需要将派生视图的`mode`设置为`primary`，因为它是该派生模型的基础（且可能是唯一）视图。否则，[视图匹配](#reference-view-records-inheritance-resolution)规则将不适用。

有关更多信息，请参见[继承](#reference-view-records-inheritance)。

- **要求** — 可选
- **类型** — [`Selection`](../backend/orm.md#odoo.fields.Selection)：`extension` / `primary`
- **默认值** — `extension`

> **注意**
> 当前上下文和用户访问权限也可能影响视图功能。

<a id="inheritance"></a>

## 继承

继承允许自定义交付的视图。例如，它使得可以在安装模块时添加内容，或根据动作交付不同的显示。

继承视图通常具有下面定义的通用结构。占位符以全大写表示。此合成视图将更新由XPath定位的节点，以及由其名称和属性定位的另一个节点。

```xml
<record id="ADDON.MODEL_view_TYPE" model="ir.ui.view">
    <field name="model">MODEL</field>
    <field name="inherit_id" ref="VIEW_REFERENCE"/>
    <field name="mode">MODE</field>
    <field name="arch" type="xml">
        <xpath expr="XPATH" position="POSITION">
            <CONTENT/>
        </xpath>
        <NODE ATTRIBUTES="VALUES" position="POSITION">
            <CONTENT/>
        </NODE>
    </field>
</record>
```

`inherit_id`和`mode`字段决定[视图解析](#reference-view-records-inheritance-resolution)。`xpath`或`NODE`元素表示[继承规范](#reference-view-records-inheritance-specs)。`expr`和`position`属性指定[继承位置](#reference-view-records-inheritance-position)。

### 视图解析

解析按如下方式为请求／匹配的`primary`视图生成最终`arch`：

1. 如果视图有父级，则完全解析父级，然后应用当前视图的继承规范；
2. 如果视图没有父级，则按原样使用其`arch`；
3. 查找模式为`extension`的当前视图的子级，并深度优先应用其继承规范（先应用子视图，然后是其子级，然后是其同级）。

根据`inherit_id`字段应用继承。如果多条视图记录继承同一视图，则顺序由`priority`决定。

应用子视图的结果产生最终`arch`。

### 继承规范

继承规范按顺序应用，由以下组成：

1. 用于匹配父视图中被继承元素的元素定位器；
2. 用于修改被继承元素的子元素。

有三种元素定位器：

- 带有`expr`属性的`xpath`元素。`expr`是应用于当前`arch`的[XPath](https://en.wikipedia.org/wiki/XPath)表达式[1](#hasclass)，匹配其找到的第一个节点；
- 带有`name`属性的`field`元素，匹配具有相同`name`的第一个字段。
  > **注意**
  > 忽略所有其他属性。
- 任何其他元素，匹配具有相同`name`和相同属性的第一个元素。
  > **注意**
  > 忽略`position`和`version`属性。

[1]为在QWeb视图中更简单地匹配添加了扩展函数：如果上下文节点具有所有指定的类，则`hasclass(*classes)`匹配。

> **示例**
> ```xml
<xpath expr="page[@name='pg']/group[@name='gp']/field" position="inside">
    <field name="description"/>
</xpath>

<div name="name" position="replace">
    <field name="name2"/>
</div>
```

### 继承位置

继承规范接受可选的`position`属性，默认为`inside`，用于指定应如何修改匹配的节点。

`inside`

继承规范的内容将追加到匹配的节点内部。

> **示例**
> ```xml
<notebook position="inside">
    <page string="New feature">
        ...
    </page>
</notebook>
```

`after`

继承规范的内容将追加到匹配节点的父级中匹配节点之后。

> **示例**
> ```xml
<xpath expr="//field[@name='x_field']" position="after">
    <field name="x_other_field"/>
</xpath>
```

`before`

继承规范的内容将追加到匹配节点的父级中匹配节点之前。

> **示例**
> ```xml
<field name=x_field" position="before">
    <field name="x_other_field"/>
</field>
```

`replace`

继承规范的内容替换匹配的节点。规范内容中仅包含`$0`的任何文本节点将被匹配节点的副本替换，从而有效地包装匹配的节点。

> **示例**
> ```xml
<xpath expr="//field[@name='x_field']" position="replace">
    <div class="wrapper">$0</div>
</xpath>
```

<a id="attributes"></a>

`attributes`

继承规范的内容应仅由`attribute`元素组成，每个元素带有`name`属性和可选的主体。

- 如果`attribute`元素有主体，则以其`name`命名的新属性将添加到匹配的节点，其值为`attribute`元素的文本。
- 如果`attribute`元素没有主体，则从匹配的节点中删除以其`name`命名的属性。
- 如果`attribute`元素具有`add`属性、`remove`属性或两者，则以`name`命名的匹配节点属性的值将重新计算，以计入`add`、`remove`的值以及默认为`,`的可选`separator`属性。`add`包含其值，以`separator`分隔。`remove`删除其值，以`separator`分隔。

> **示例**
> ```xml
<field name="x_field" position="attributes">
    <attribute name="invisible">True</attribute>
    <attribute name="class" add="mt-1 mb-1" remove="mt-2 mb-2" separator=" "/>
</field>
```

`move`

在继承规范的内容上设置属性`position="move"`，以指定如何相对于继承规范的元素定位器移动节点，在该定位器上还必须设置属性`position`，其值为`inside`、`replace`、`after`或`before`。

> **示例**
> ```xml
<xpath expr="//@target" position="after">
    <xpath expr="//@node" position="move"/>
</xpath>

<field name="target_field" position="after">
    <field name="my_field" position="move"/>
</field>
```

<a id="model-commons"></a>

## 模型通用

`class odoo.addons.base.models.ir_ui_view.Base`

`get_views(views, options=None)`

返回给定视图的fields_views，以及当前模型的字段，以及可选的给定动作的过滤器。

该方法的返回值只能取决于请求的视图类型、访问权限（视图或其他记录）、视图访问规则、选项、上下文语言和TYPE_view_ref（不能使用其他上下文值）。

视图中包含的或表示域的Python表达式（在python字段上）将由客户端使用所有上下文值及其拥有的记录值进行求值。

- **参数** — - **views** – [view_id,view_type]的列表 - **options** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)) – 包含可选布尔标志的字典，设置为启用：`toolbar`在加载fields_views时包含上下文动作`load_filters`返回模型的过滤器`action_id`获取过滤器的动作的编号，否则加载全局过滤器或模型
- **返回** — 包含fields_views、字段以及可选过滤器的字典

`get_view([view_id | view_type='form'])`

获取请求视图的详细组成，如模型、视图架构。

该方法的返回值只能取决于请求的视图类型、访问权限（视图或其他记录）、视图访问规则、选项、上下文语言和TYPE_view_ref（不能使用其他上下文值）。

- **参数** — - **view_id** ([*int*](https://docs.python.org/3/library/functions.html#int)*或*[*None*](https://docs.python.org/3/library/constants.html#None)) – 视图的编号或None - **view_type** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 如果view_id为None时要返回的视图类型，`'form'`、`'list'`、……之一 - **options** – 返回附加功能的选项 - **param bool mobile** — 如果Web客户端当前正在使用响应式移动视图，则为真（对x2many字段使用看板视图而不是列表视图）
- **返回** — 请求视图的组成（包括继承的视图和扩展）
- **返回类型** — [dict](https://docs.python.org/3/library/stdtypes.html#dict)
- **引发** — [**AttributeError**](https://docs.python.org/3/library/exceptions.html#AttributeError) – - 如果继承的视图具有除‘before’、‘after’、‘inside’、‘replace’之外的未知位置 - 如果在父视图中发现除‘position’之外的其他标签

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/user_interface/view_records.html
