---
source_url: https://www.odoo.com/documentation/19.0/developer/tutorials/backend.html
source_hash: sha256:b7fa48cb6d4f3aba9a36142e8ff9125a2603422f5e083404ac49b688aaa92733
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 构建模块

> **危险**
> 本教程已过时。我们建议改读[服务器框架101](./server_framework_101.md)。

> **警告**
> 本教程需要[已安装Odoo](https://www.odoo.com/documentation/19.0/administration/on_premise.html)

## 启动／停止Odoo服务器

Odoo使用客户端／服务器架构，其中客户端是通过RPC访问Odoo服务器的网页浏览器。

业务逻辑和扩展通常在服务器端执行，尽管可以将支持性客户端功能（例如诸如交互式地图之类的新数据表示）添加到客户端。

为了启动服务器，只需在shell中调用命令[odoo-bin](../reference/cli.md#reference-cmdline)，如有必要请添加文件的完整路径：

```bash
odoo-bin
```

通过在终端中按两次`Ctrl-C`，或通过终止相应的操作系统进程来停止服务器。

## 构建Odoo模块

服务器端和客户端扩展都打包为*模块*，可选择加载到*数据库*中。

Odoo模块既可以向Odoo系统添加全新的业务逻辑，也可以修改和扩展现有业务逻辑：可以创建一个模块，将贵国的会计规则添加到Odoo的通用会计支持中，而下一个模块则添加对公交车队实时可视化的支持。

因此，在Odoo中一切都始于模块，也终于模块。

<a id="composition-of-a-module"></a>

### 模块的组成

一个Odoo模块可以包含多个要素：

`Business objects`

声明为Python类，这些资源由Odoo根据其配置自动持久化

`Object views`

业务对象用户界面显示的定义

`Data files`

声明模型元数据的XML或CSV文件：

- [视图](../reference/user_interface/view_architectures.md)或[报表](../reference/backend/reports.md#reference-reports)，
- 配置数据（模块参数化、[安全规则](../reference/backend/security.md#reference-security)），
- 演示数据
- 等等

`Web controllers`

处理来自网页浏览器的请求

`Static web data`

Web界面或网站使用的图片、CSS或javascript文件

<a id="module-structure"></a>

### 模块结构

每个模块都是*模块目录*中的一个目录。使用[`--addons-path`](../reference/cli.md#cmdoption-odoo-bin-addons-path)选项指定模块目录。

大多数命令行选项也可以使用[配置文件](../reference/cli.md#reference-cmdline-config)进行设置

Odoo模块由其[清单文件](../reference/backend/module.md#reference-module-manifest)声明。

模块还是一个带有`__init__.py`文件的[Python包](http://docs.python.org/2/tutorial/modules.html#packages)，其中包含模块中各种Python文件的导入指令。

例如，如果模块只有一个`mymodule.py`文件，则`__init__.py`可能包含：

```
from . import mymodule
```

Odoo提供了一种机制来帮助建立新模块，[odoo-bin](../reference/cli.md#reference-cmdline-server)具有子命令[scaffold](../reference/cli.md#reference-cmdline-scaffold)来创建空模块：

```bash
$ odoo-bin scaffold <module name> <where to put it>
```

该命令为你的模块创建一个子目录，并自动创建一堆模块标准文件。其中大多数只包含注释代码或XML。本教程将陆续说明其中大多数文件的用法。

> **练习**
> 模块创建
>
> 使用上面的命令行创建空模块Open Academy，并将其安装到Odoo中。

<a id="object-relational-mapping"></a>

### 对象关系映射

Odoo的一个关键组件是ORM层。该层避免了手动编写大多数SQL，并提供可扩展性和安全服务[2](#rawsql)。

业务对象被声明为扩展[`Model`](../reference/backend/orm.md#odoo.models.Model)的Python类，从而将其集成到自动持久化系统中。

可以通过在其定义处设置多个属性来配置模型。最重要的属性是`_name`，它是必需的，并定义了模型在Odoo系统中的名称。以下是模型的最小完整定义：

```
from odoo import models
class MinimalModel(models.Model):
    _name = 'test.model'
```

### 模型字段

字段用于定义模型可以存储什么以及存储在哪里。字段被定义为模型类上的属性：

```
from odoo import models, fields

class LessMinimalModel(models.Model):
    _name = 'test.model2'

    name = fields.Char()
```

<a id="common-attributes"></a>

#### 通用属性

与模型本身一样，可以通过传递配置属性作为参数来配置其字段：

```
name = fields.Char(required=True)
```

某些属性适用于所有字段，以下是最常见的属性：

`string (unicode, default: field’s name)`

该字段在用户界面中的标签（用户可见）。

`required (bool, default: False)`

如果`True`，则该字段不能为空，它必须具有默认值或在创建记录时始终被赋予值。

`help (unicode, default: '')`

长格式，在用户界面中向用户提供帮助提示。

`index (bool, default: False)`

请求Odoo在该列上创建[数据库索引](https://use-the-index-luke.com/sql/preface)。

#### 简单字段

字段有两大类：“简单”字段是直接存储在模型表中的原子值，“关系”字段链接记录（同一模型或不同模型的记录）。

简单字段的示例有[`Boolean`](../reference/backend/orm.md#odoo.fields.Boolean)、[`Date`](../reference/backend/orm.md#odoo.fields.Date)、[`Char`](../reference/backend/orm.md#odoo.fields.Char)。

<a id="reserved-fields"></a>

#### 保留字段

Odoo在所有模型中创建了几个字段[1](#autofields)。这些字段由系统管理，不应写入。如有用或必要，可以读取它们：

`id (Id)`

记录在其模型中的唯一标识符。

`create_date (Datetime)`

记录的创建日期。

`create_uid (Many2one)`

创建该记录的用户。

`write_date (Datetime)`

记录的上次修改日期。

`write_uid (Many2one)`

上次修改该记录的用户。

#### 特殊字段

默认情况下，Odoo还要求所有模型上都有一个`name`字段，用于各种显示和搜索行为。可以通过设置`_rec_name`来覆盖用于这些目的的字段。

> **练习**
> 定义模型
>
> 在*openacademy*模块中定义新的数据模型*课程*。课程具有标题和描述。课程必须具有标题。

### 数据文件

Odoo是一个高度数据驱动的系统。尽管行为是使用[Python](https://python.org)代码定制的，但模块的部分价值在于其加载时设置的数据。

某些模块的存在仅仅是为了向Odoo中添加数据

模块数据通过[数据文件](../reference/backend/data.md#reference-data)声明，即带有`<record>`元素的XML文件。每个`<record>`元素创建或更新一条数据库记录。

```xml
<odoo>

        <record model="{model name}" id="{record identifier}">
            <field name="{a field name}">{a value}</field>
        </record>

</odoo>
```

- `model`是该记录的Odoo模型的名称。
- `id`是[外部标识符](../glossary.md#term-external-identifier)，它允许引用该记录（而无需知道其数据库内标识符）。
- `<field>`元素具有`name`，它是模型中字段的名称（例如`description`）。其正文是字段的值。

数据文件必须在清单文件中声明才能加载，它们可以在`'data'`列表（始终加载）或`'demo'`列表（仅在演示模式下加载）中声明。

> **练习**
> 定义演示数据
>
> 创建演示数据，用几个演示课程填充*课程*模型。

数据文件的内容仅在安装或更新模块时加载。

进行一些更改后，不要忘记使用[odoo-bin -u openacademy](../reference/cli.md#reference-cmdline)将更改保存到数据库中。

### 动作和菜单

动作和菜单是数据库中的常规记录，通常通过数据文件声明。动作可以通过三种方式触发：

1. 通过点击菜单项（链接到特定动作）
2. 通过点击视图中的按钮（如果这些按钮连接到动作）
3. 作为对象上的上下文动作

因为菜单声明起来有些复杂，所以有一个`<menuitem>`快捷方式，可以更轻松地声明`ir.ui.menu`并将其连接到相应的动作。

```xml
<record model="ir.actions.act_window" id="action_list_ideas">
    <field name="name">Ideas</field>
    <field name="res_model">idea.idea</field>
    <field name="view_mode">list,form</field>
</record>
<menuitem id="menu_ideas" parent="menu_root" name="Ideas" sequence="10"
          action="action_list_ideas"/>
```

> **危险**
> 该动作必须在XML文件中其相应菜单之前声明。
>
> 数据文件按顺序执行，动作的`id`必须在菜单创建之前存在于数据库中。

> **练习**
> 定义新菜单项
>
> 定义新的菜单项，以在OpenAcademy菜单项下访问课程。用户应该能够：
>
> - 显示所有课程的列表
> - 创建／修改课程

## 基本视图

视图定义模型的记录的显示方式。每种类型的视图代表一种可视化模式（记录列表、其聚合图等）。视图既可以通过其类型通用请求（例如*业务伙伴列表*），也可以通过其标识符特定请求。对于通用请求，将使用具有正确类型且优先级最低的视图（因此每种类型的最低优先级视图是该类型的默认视图）。

[视图继承](../reference/user_interface/view_records.md#reference-view-records-inheritance)允许修改在别处声明的视图（添加或删除内容）。

### 通用视图声明

视图被声明为模型`ir.ui.view`的记录。视图类型由`arch`字段的根元素暗示：

```xml
<record model="ir.ui.view" id="view_id">
    <field name="name">view.name</field>
    <field name="model">object_name</field>
    <field name="priority" eval="16"/>
    <field name="arch" type="xml">
        <!-- view content: <form>, <list>, <graph>, ... -->
    </field>
</record>
```

> **危险**
> 视图的内容是XML。
>
> 因此`arch`字段必须声明为`type="xml"`才能被正确解析。

### 列表视图

列表视图以表格形式显示记录。

其根元素是`<list>`。最简单的列表视图形式只列出要在表格中显示的所有字段（每个字段作为一列）：

```xml
<list string="Idea list">
    <field name="name"/>
    <field name="inventor_id"/>
</list>
```

### 表单视图

表单用于创建和编辑单个记录。

其根元素是`<form>`。它们由高级结构元素（组、笔记本）和交互元素（按钮和字段）组成：

```xml
<form string="Idea form">
    <group colspan="4">
        <group colspan="2" col="2">
            <separator string="General stuff" colspan="2"/>
            <field name="name"/>
            <field name="inventor_id"/>
        </group>

        <group colspan="2" col="2">
            <separator string="Dates" colspan="2"/>
            <field name="active"/>
            <field name="invent_date" readonly="1"/>
        </group>

        <notebook colspan="4">
            <page string="Description">
                <field name="description" nolabel="1"/>
            </page>
        </notebook>

        <field name="state"/>
    </group>
</form>
```

> **练习**
> 使用XML自定义表单视图
>
> 为课程对象创建自己的表单视图。显示的数据应为：课程的名称和描述。

> **练习**
> 笔记本
>
> 在课程表单视图中，将描述字段放在一个选项卡下，以便以后更容易添加包含附加信息的其他选项卡。

表单视图也可以使用纯HTML以实现更灵活的布局：

```xml
<form string="Idea Form">
    <header>
        <button string="Confirm" type="object" name="action_confirm"
                invisible="state != 'draft'" class="oe_highlight" />
        <button string="Mark as done" type="object" name="action_done"
                invisible="state != 'confirmed'" class="oe_highlight"/>
        <button string="Reset to draft" type="object" name="action_draft"
                invisible="state not in ['confirmed', 'done']" />
        <field name="state" widget="statusbar"/>
    </header>
    <sheet>
        <div class="oe_title">
            <label for="name" class="oe_edit_only" string="Idea Name" />
            <h1><field name="name" /></h1>
        </div>
        <separator string="General" colspan="2" />
        <group colspan="2" col="2">
            <field name="description" placeholder="Idea description..." />
        </group>
    </sheet>
</form>
```

### 搜索视图

搜索视图自定义与列表视图（和其他聚合视图）关联的搜索字段。其根元素是`<search>`，由定义可以搜索哪些字段的字段组成：

```xml
<search>
    <field name="name"/>
    <field name="inventor_id"/>
</search>
```

如果模型不存在搜索视图，Odoo会生成一个仅允许在`name`字段上搜索的视图。

> **练习**
> 搜索课程
>
> 允许基于标题或描述搜索课程。

## 模型之间的关系

一个模型的记录可能与另一个模型的记录相关。例如，销售订单记录与包含客户数据的客户记录相关；它还与其销售订单行记录相关。

> **练习**
> 创建场次模型
>
> 对于模块Open Academy，我们考虑一个*场次*模型：场次是在给定时间为给定受众教授的课程的一次开课。
>
> 为*场次*创建一个模型。场次具有名称、开始日期、持续时间和座位数。添加一个动作和一个菜单项来显示它们。通过菜单项使新模型可见。

<a id="relational-fields"></a>

### 关系字段

关系字段链接记录，可以是同一模型的记录（层次结构），也可以是不同模型之间的记录。

关系字段类型有：

`Many2one(other_model, ondelete='set null')`

到另一个对象的简单链接：

```
print(foo.other_id.name)
```

> **另见**
> [外键](http://www.postgresql.org/docs/12/static/tutorial-fk.html)

`One2many(other_model, related_field)`

一种虚拟关系，是[`Many2one`](../reference/backend/orm.md#odoo.fields.Many2one)的逆向。[`One2many`](../reference/backend/orm.md#odoo.fields.One2many)的行为类似于记录的容器，访问它会得到一个（可能为空的）记录集：

```
for other in foo.other_ids:
    print(other.name)
```

> **危险**
> 因为[`One2many`](../reference/backend/orm.md#odoo.fields.One2many)是一种虚拟关系，在`{other_model}`中*必须*有一个[`Many2one`](../reference/backend/orm.md#odoo.fields.Many2one)字段，并且其名称*必须*为`{related_field}`

`Many2many(other_model)`

双向多重关系，一侧的任何记录都可以与另一侧的任意数量的记录相关。其行为类似于记录的容器，访问它也会得到一个可能为空的记录集：

```
for other in foo.other_ids:
    print(other.name)
```

> **练习**
> Many2one关系
>
> 使用many2one，修改*课程*和*场次*模型以反映它们与其他模型的关系：
>
> - 课程具有*负责人*用户；该字段的值是内置模型`res.users`的记录。
> - 场次具有*讲师*；该字段的值是内置模型`res.partner`的记录。
> - 场次与*课程*相关；该字段的值是模型`openacademy.course`的记录，且为必填。
> - 调整视图。

> **练习**
> 反向one2many关系
>
> 使用反向关系字段one2many，修改模型以反映课程与场次之间的关系。

> **练习**
> 多重many2many关系
>
> 使用关系字段many2many，修改*场次*模型以将每个场次与一组*参会者*相关联。参会者将由业务伙伴记录表示，因此我们将关联到内置模型`res.partner`。相应地调整视图。

<a id="inheritance"></a>

## 继承

<a id="model-inheritance"></a>

### 模型继承

Odoo提供两种*继承*机制，以模块化方式扩展现有模型。

第一种继承机制允许模块修改在另一个模块中定义的模型的行为：

- 向模型添加字段，
- 覆盖模型上字段的定义，
- 向模型添加约束，
- 向模型添加方法，
- 覆盖模型上的现有方法。

第二种继承机制（委托）允许将模型的每条记录链接到父模型中的记录，并提供对父记录字段的透明访问。

![../../_images/inheritance_methods.png](https://www.odoo.com/documentation/19.0/_images/inheritance_methods.png)

> **另见**
> - `_inherit`
> - `_inherits`

<a id="view-inheritance"></a>

### 视图继承

Odoo不直接在原处修改现有视图（通过覆盖它们），而是提供视图继承，其中子“扩展”视图应用在根视图之上，可以从其父级添加或删除内容。

扩展视图使用`inherit_id`字段引用其父级，其`arch`字段不是由单个视图组成，而是由任意数量的`xpath`元素组成，这些元素选择并修改其父视图的内容：

```xml
<!-- improved idea categories list -->
<record id="idea_category_list2" model="ir.ui.view">
    <field name="name">id.category.list2</field>
    <field name="model">idea.category</field>
    <field name="inherit_id" ref="id_category_list"/>
    <field name="arch" type="xml">
        <!-- find field description and add the field
             idea_ids after it -->
        <xpath expr="//field[@name='description']" position="after">
          <field name="idea_ids" string="Number of ideas"/>
        </xpath>
    </field>
</record>
```

`expr`

一个选择父视图中单个元素的[XPath](https://w3.org/TR/xpath)表达式。如果它没有匹配到任何元素或匹配到多个元素，则会引发错误

`position`

要应用于匹配元素的操作：

`inside`

将`xpath`的主体追加到匹配元素的末尾

`replace`

用`xpath`的主体替换匹配元素，并用原始元素替换新主体中出现的任何`$0`节点

`before`

将`xpath`的主体作为同级元素插入到匹配元素之前

`after`

将`xpaths`的主体作为同级元素插入到匹配元素之后

`attributes`

使用`xpath`主体中的特殊`attribute`元素更改匹配元素的属性

匹配单个元素时，可以直接在要查找的元素上设置`position`属性。下面的两种继承将给出相同的结果。

> ```xml
<xpath expr="//field[@name='description']" position="after">
    <field name="idea_ids" />
</xpath>

<field name="description" position="after">
    <field name="idea_ids" />
</field>
```

> **练习**
> 更改现有内容
>
> - 使用模型继承，修改现有的*Partner*模型以添加一个`instructor`布尔字段，以及一个对应于会话-业务伙伴关系的many2many字段
> - 使用视图继承，在业务伙伴表单视图中显示这些字段

<a id="domains"></a>

#### 域

在Odoo中，[搜索域](../reference/backend/orm.md#reference-orm-domains)是对记录条件进行编码的值。域是用于选择模型记录子集的标准列表。每个标准是由字段名称、运算符和值组成的三元组。

例如，在*Product*模型上使用时，以下域选择所有单价超过*1000*的*services*：

```
[('product_type', '=', 'service'), ('unit_price', '>', 1000)]
```

默认情况下，标准通过隐式AND进行组合。逻辑运算符`&`（AND）、`|`（OR）和`!`（NOT）可用于显式组合标准。它们以前缀位置使用（运算符插入在其参数之前而不是之间）。例如，要选择产品“是服务*OR*单价*NOT*在1000到2000之间”：

```
['|',
    ('product_type', '=', 'service'),
    '!', '&',
        ('unit_price', '>=', 1000),
        ('unit_price', '<', 2000)]
```

可以将`domain`参数添加到关系字段，以在客户端界面中尝试选择记录时限制关系的有效记录。

> **练习**
> 关系字段上的域
>
> 当为*Session*选择讲师时，只应显示讲师（将`instructor`设置为`True`的业务伙伴）。

> **练习**
> 更复杂的域
>
> 创建新的业务伙伴类别*Teacher / Level 1*和*Teacher / Level 2*。会话的讲师可以是讲师或教师（任何级别）。

## 计算字段和默认值

到目前为止，字段都是直接存储在数据库中并直接从数据库中检索的。字段也可以是*计算的*。在这种情况下，字段的值不是从数据库中检索的，而是通过调用模型的方法即时计算的。

要创建计算字段，请创建一个字段并将其属性`compute`设置为方法的名称。计算方法应仅为`self`中的每条记录设置要计算的字段的值。

> **危险**
> `self`是一个集合
>
> `self`对象是一个*记录集*，即记录的有序集合。它支持对集合的标准Python操作，如`len(self)`和`iter(self)`，以及额外的集合操作，如`recs1 + recs2`。
>
> 遍历`self`会逐条给出记录，其中每条记录本身是大小为1的集合。您可以使用点表示法访问／分配单条记录上的字段，如`record.name`。

```python
import random
from odoo import models, fields, api

class ComputedModel(models.Model):
    _name = 'test.computed'

    name = fields.Char(compute='_compute_name')

    def _compute_name(self):
        for record in self:
            record.name = str(random.randint(1, 1e6))
```

<a id="dependencies"></a>

### 依赖

计算字段的值通常取决于所计算记录上其他字段的值。ORM期望开发人员使用装饰器[`depends()`](../reference/backend/orm.md#odoo.api.depends)在计算方法上指定这些依赖。当其某些依赖已被修改时，ORM使用给定的依赖来触发字段的重新计算：

```
from odoo import models, fields, api

class ComputedModel(models.Model):
    _name = 'test.computed'

    name = fields.Char(compute='_compute_name')
    value = fields.Integer()

    @api.depends('value')
    def _compute_name(self):
        for record in self:
            record.name = "Record with value %s" % record.value
```

> **练习**
> 计算字段
>
> - 将已占座位的百分比添加到*Session*模型
> - 在列表视图和表单视图中显示该字段
> - 将该字段显示为进度条

<a id="default-values"></a>

### 默认值

任何字段都可以给定默认值。在字段定义中，添加选项`default=X`，其中`X`是Python字面值（布尔、整数、浮点数、字符串），或是接受记录集并返回值的函数：

```
name = fields.Char(default="Unknown")
user_id = fields.Many2one('res.users', default=lambda self: self.env.user)
```

> **注意**
> `self.env`对象提供对请求参数和其他有用内容的访问：
>
> > - `self.env.cr`或`self._cr`是数据库*游标*对象；它用于查询数据库
> > - `self.env.uid`或`self._uid`是当前用户的数据库编号
> > - `self.env.user`是当前用户的记录
> > - `self.env.context`或`self._context`是上下文字典
> > - `self.env.ref(xml_id)`返回与XML编号对应的记录
> > - `self.env[model_name]`返回给定模型的实例

> **练习**
> 活动对象–默认值
>
> - 将start_date默认值定义为今天（参见[`Date`](../reference/backend/orm.md#odoo.fields.Date)）。
> - 在Session类中添加`active`字段，并默认将会话设置为活动。

## Onchange

“onchange”机制为客户端界面提供了一种方法，可在用户已在字段中填写值时更新表单，而无需向数据库保存任何内容。

例如，假设一个模型有三个字段`amount`、`unit_price`和`price`，并且您希望在修改其他字段中的任何一个时更新表单上的价格。为此，请定义一个方法，其中`self`表示表单视图中的记录，并使用[`onchange()`](../reference/backend/orm.md#odoo.api.onchange)对其进行装饰，以指定必须在哪个字段上触发它。您对`self`所做的任何更改都将反映在表单上。

```xml
<!-- content of form view -->
<field name="amount"/>
<field name="unit_price"/>
<field name="price" readonly="1"/>
```

```python
# onchange handler
@api.onchange('amount', 'unit_price')
def _onchange_price(self):
    # set auto-changing field
    self.price = self.amount * self.unit_price
    # Can optionally return a warning and domains
    return {
        'warning': {
            'title': "Something bad happened",
            'message': "It was very bad indeed",
        }
    }
```

对于计算字段，valued的`onchange`行为是内置的，正如通过操作*Session*表单可以看到的那样：更改座位数或参与者人数，`taken_seats`进度条会自动更新。

> **练习**
> 警告
>
> 添加显式onchange以警告无效值，如负数的座位数，或参与者人数多于座位数。

## 模型约束

Odoo提供了两种设置自动验证不变量的方法：[`Python约束`](../reference/backend/orm.md#odoo.api.constrains)和`SQL constraints`。以类似的方式，您可以添加更复杂的`SQL indexes`。

Python约束被定义为使用[`constrains()`](../reference/backend/orm.md#odoo.api.constrains)装饰的方法，并在记录集上调用。该装饰器指定约束中涉及哪些字段，以便在其中一个字段被修改时自动评估约束。如果其不变量未得到满足，则期望该方法引发异常：

```
from odoo.exceptions import ValidationError

@api.constrains('age')
def _check_something(self):
    for record in self:
        if record.age > 20:
            raise ValidationError("Your record is too old: %s" % record.age)
    # all records passed the test, don't return anything
```

> **练习**
> 添加Python约束
>
> 添加一个约束，检查讲师不存在于其自己会话的参与者中。

约束和索引是使用：`Constraint`、`Index`和`UniqueIndex`定义的。

> **练习**
> 添加SQL约束
>
> 借助[PostgreSQL文档](https://www.postgresql.org/docs/12/static/ddl-constraints.html)，添加以下约束：
>
> 1. CHECK课程描述和课程标题不同
> 2. 使Course的名称UNIQUE

> **练习**
> 练习6-添加复制选项
>
> 由于我们为Course名称唯一性添加了约束，因此不再可能使用“duplicate”功能（表单‣复制）。
>
> 重新实现您自己的“copy”方法，该方法允许复制Course对象，将原始名称更改为“Copy of [original name]”。

## 高级视图

<a id="id3"></a>

### 列表视图

列表视图可以采用补充属性以进一步自定义其行为：

`decoration-{$name}`

允许根据相应记录的属性更改行文本的样式。

值是Python表达式。对于每条记录，使用记录的属性作为上下文值对表达式求值，如果为`true`，则将相应的样式应用于行。以下是上下文中可用的其他一些值：

- `uid`：当前用户的编号，
- `today`：格式为`YYYY-MM-DD`字符串形式的当前本地日期，
- `now`：与`today`相同，但增加了当前时间。该值的格式为`YYYY-MM-DD hh:mm:ss`。

`{$name}`可以是`bf`（`font-weight: bold`）、`it`（`font-style: italic`）或任何[bootstrap上下文颜色](https://getbootstrap.com/docs/3.3/components/#available-variations)（`danger`、`info`、`muted`、`primary`、`success`或`warning`）。

```xml
<list string="Idea Categories" decoration-info="state=='draft'"
    decoration-danger="state=='trashed'">
    <field name="name"/>
    <field name="state"/>
</list>
```

`editable`

要么是`"top"`，要么是`"bottom"`。使列表视图可就地编辑（而不必通过表单视图），该值是新行出现的位置。

> **练习**
> 列表着色
>
> 修改Session列表视图，使持续时间少于5天的会话显示为蓝色，持续时间超过15天的会话显示为红色。

### 日历

将记录显示为日历事件。其根元素为`<calendar>`，其最常见的属性有：

`color`

用于*颜色分段*的字段的名称。颜色会自动分配给事件，但同一颜色分段中的事件（对其`@color`字段具有相同值的记录）将被赋予相同的颜色。

`date_start`

保存事件开始日期／时间的记录字段

`date_stop (optional)`

保存事件结束日期／时间的记录字段

`string`

用于定义每个日历事件标签的记录字段

```xml
<calendar string="Ideas" date_start="invent_date" color="inventor_id">
    <field name="name"/>
</calendar>
```

> **练习**
> 日历视图
>
> 向*Session*模型添加日历视图，使用户能够查看与Open Academy关联的事件。

### 搜索视图

搜索视图`<field>`元素可以具有`@filter_domain`，该属性会覆盖为在给定字段上搜索而生成的域。在给定域中，`self`表示用户输入的值。在下面的示例中，它用于在`name`和`description`两个字段上搜索。

搜索视图还可以包含`<filter>`元素，这些元素充当预定义搜索的开关。过滤器必须具有以下属性之一：

`domain`

将给定域添加到当前搜索

`context`

向当前搜索添加一些上下文；使用键`group_by`按给定字段名称对结果分组

```xml
<search string="Ideas">
    <field name="name"/>
    <field name="description" string="Name and description"
           filter_domain="['|', ('name', 'ilike', self), ('description', 'ilike', self)]"/>
    <field name="inventor_id"/>
    <field name="country_id" widget="selection"/>

    <filter name="my_ideas" string="My Ideas"
            domain="[('inventor_id', '=', uid)]"/>
    <group string="Group By">
        <filter name="group_by_inventor" string="Inventor"
                context="{'group_by': 'inventor_id'}"/>
    </group>
</search>
```

要在动作中使用非默认搜索视图，应使用动作记录的`search_view_id`字段进行链接。

动作还可以通过其`context`字段为搜索字段设置默认值：形式为`search_default_{field_name}`的上下文键将使用提供的值初始化*field_name*。搜索过滤器必须具有可选的`@name`才能具有默认值，并表现为布尔值（它们只能默认启用）。

> **练习**
> 搜索视图
>
> 1. 添加一个按钮，用于在课程搜索视图中过滤当前用户为负责人的课程。使其默认处于选中状态。
> 2. 添加一个按钮，用于按负责人用户对课程分组。

<a id="gantt"></a>

### Gantt

> **警告**
> gantt视图需要web_gantt模块，该模块存在于[企业版](https://www.odoo.com/documentation/19.0/administration.html#install-editions)版本中。

通常用于显示项目计划和进展的水平条形图，其根元素为`<gantt>`。

```xml
<gantt string="Ideas"
       date_start="invent_date"
       date_stop="date_finished"
       progress="progress"
       default_group_by="inventor_id" />
```

> **练习**
> Gantt图表
>
> 添加Gantt图表，使用户能够查看与Open Academy模块关联的会话安排。会话应按讲师分组。

### 图形视图

图形视图允许对模型进行聚合概览和分析，其根元素为`<graph>`。

> **注意**
> 透视表视图（元素`<pivot>`）是多维表，允许选择过滤器和维度以在转向更图形化的概览之前获得正确的聚合数据集。透视表视图与图形视图共享相同的内容定义。

图形视图有4种显示模式，使用`@type`属性选择默认模式。

`Bar (default)`

条形图，第一维度用于定义水平轴上的分组，其他维度定义每个分组内的聚合条形。

默认情况下条形是并排的，可以通过在`<graph>`上使用`@stacked="True"`将它们堆叠。

`Line`

二维折线图

`Pie`

二维饼图

图形视图包含具有强制性`@type`属性的`<field>`，该属性取以下值：

`row (default)`

该字段应默认聚合

`measure`

该字段应聚合而不是分组

```xml
<graph string="Total idea score by Inventor">
    <field name="inventor_id"/>
    <field name="score" type="measure"/>
</graph>
```

> **警告**
> 图形视图对数据库值执行聚合，它们不适用于未存储的计算字段。

> **练习**
> 图形视图
>
> 在Session对象中添加图形视图，以条形图形式显示每门课程的参与者人数。

<a id="kanban"></a>

### 看板

用于组织任务、生产流程等……，其根元素为`<kanban>`。

看板视图显示一组可能在列中分组的卡片。每张卡片表示一条记录，每列表示聚合字段的值。

例如，项目任务可以按阶段组织（每列是一个阶段），或按负责人组织（每列是一个用户），依此类推。

看板视图将每张卡片的结构定义为表单元素（包括基本HTML）和[QWeb模板](../reference/frontend/qweb.md#reference-qweb)的混合。

> **练习**
> 看板视图
>
> 添加一个看板视图，显示按课程分组的会话（因此列为课程）。

<a id="security"></a>

## 安全

必须配置访问控制机制以实现一致的安全策略。

### 基于组的访问控制机制

组作为模型`res.groups`上的普通记录创建，并通过菜单定义授予菜单访问权限。然而，即使没有菜单，对象仍可能被间接访问，因此必须为组定义实际的对象级权限（读取、写入、创建、取消链接）。它们通常通过模块内的CSV文件插入。还可以使用字段的groups属性限制对视图或对象上特定字段的访问。

<a id="access-rights"></a>

### 访问权限

访问权限被定义为模型`ir.model.access`的记录。每个访问权限与一个模型、一个组（全局访问则无组）以及一组权限相关联：读取、写入、创建、取消链接。此类访问权限通常由以其模型命名的CSV文件创建：`ir.model.access.csv`。

```text
id,name,model_id/id,group_id/id,perm_read,perm_write,perm_create,perm_unlink
access_idea_idea,idea.idea,model_idea_idea,base.group_user,1,1,1,0
access_idea_vote,idea.vote,model_idea_vote,base.group_user,1,1,1,0
```

> **练习**
> 通过Odoo界面添加访问控制
>
> 创建新用户“John Smith”。然后创建一个组“OpenAcademy / Session Read”，使其对*Session*模型具有读取访问权限。

> **练习**
> 通过模块中的数据文件添加访问控制
>
> 使用数据文件，
>
> - 创建一个组*OpenAcademy / Manager*，使其对所有OpenAcademy模型具有完全访问权限
> - 使*Session*和*Course*可供所有用户读取

<a id="record-rules"></a>

### 记录规则

记录规则将给定模型的访问权限限制为记录的子集。规则是模型`ir.rule`的一条记录，并与一个模型、多个组（many2many字段）、限制所适用的权限以及一个域相关联。该域指定访问权限被限制到哪些记录。

这里有一个规则示例，可防止删除状态不在`cancel`的潜在客户。请注意，字段`groups`的值必须遵循与ORM的方法[`write()`](../reference/backend/orm.md#odoo.models.Model.write)相同的约定。

```xml
<record id="delete_cancelled_only" model="ir.rule">
    <field name="name">Only cancelled leads may be deleted</field>
    <field name="model_id" ref="crm.model_crm_lead"/>
    <field name="groups" eval="[(4, ref('sales_team.group_sale_manager'))]"/>
    <field name="perm_read" eval="0"/>
    <field name="perm_write" eval="0"/>
    <field name="perm_create" eval="0"/>
    <field name="perm_unlink" eval="1" />
    <field name="domain_force">[('state','=','cancel')]</field>
</record>
```

> **练习**
> 记录规则
>
> 为模型Course和组“OpenAcademy / Manager”添加一条记录规则，将`write`和`unlink`访问限制为课程的负责人。如果课程没有负责人，该组的所有用户必须能够修改它。

## 向导

向导通过动态表单描述与用户的交互式会话（或对话框）。向导只是一个扩展类[`TransientModel`](../reference/backend/orm.md#odoo.models.TransientModel)而不是[`Model`](../reference/backend/orm.md#odoo.models.Model)的模型。类[`TransientModel`](../reference/backend/orm.md#odoo.models.TransientModel)扩展[`Model`](../reference/backend/orm.md#odoo.models.Model)并重用其所有现有机制，具有以下特殊性：

- 向导记录并非用于持久保存；它们在一定时间后会自动从数据库中删除。这就是它们被称为*瞬态*的原因。
- 向导记录可以通过关系字段（many2one或many2many）引用常规记录或向导记录，但常规记录*不能*通过many2one字段引用向导记录。

我们想要创建一个向导，允许用户为特定场次，或一次性为场次列表创建参与者。

> **练习**
> 定义向导
>
> 创建一个向导模型，该模型与*Session*模型具有many2one关系，与*Partner*模型具有many2many关系。

### 启动向导

向导只是将`target`字段设置为值`new`的[窗口动作](#howtos-module-actions)，它会在单独的对话框中打开视图（通常是[表单](#howtos-module-views-form)）。该动作可以通过菜单项触发，但更通常由按钮触发。

启动向导的另一种方法是通过列表视图或表单视图的动作菜单。这是通过动作的`binding_model_id`字段完成的。设置此字段将使该动作出现在该动作所“绑定”到的模型的视图上。

```xml
<record id="launch_the_wizard" model="ir.actions.act_window">
    <field name="name">Launch the Wizard</field>
    <field name="res_model">wizard.model.name</field>
    <field name="view_mode">form</field>
    <field name="target">new</field>
    <field name="binding_model_id" ref="model_context_model_ref"/>
</record>
```

虽然向导使用常规视图和按钮，但通常单击表单中的任何按钮会先保存表单然后关闭对话框。因为这在向导中通常是不可取的，所以提供了一个特殊属性`special="cancel"`，它会立即关闭向导而不保存表单。

> **练习**
> 启动向导
>
> 1. 为向导定义一个表单视图。
> 2. 在*Session*模型的上下文中添加用于启动它的动作。
> 3. 为向导中的session字段定义一个默认值；使用上下文参数`self._context`检索当前场次。

> **练习**
> 注册参与者
>
> 向向导添加按钮，并实现将参与者添加到给定场次的相应方法。

> **练习**
> 将参与者注册到多个场次
>
> 修改向导模型，以便可以将参与者注册到多个场次。

## 国际化

每个模块都可以在i18n目录中提供自己的翻译，方法是使用名为LANG.po的文件，其中LANG是语言的区域设置代码，或语言和国家组合（当它们不同时）（例如pt.po或pt_BR.po）。对于所有启用的语言，Odoo将自动加载翻译。开发人员在创建模块时始终使用英语，然后使用Odoo的gettext POT导出功能（设置‣翻译‣导入／导出‣不指定语言导出翻译）导出模块术语，以创建模块模板POT文件，然后派生翻译后的PO文件。许多IDE都有用于编辑和合并PO／POT文件的插件或模式。

由Odoo生成的Portable Object文件发布在[Odoo翻译平台](https://translate.odoo.com/)上，便于翻译该软件。

```text
|- idea/ # The module directory
   |- i18n/ # Translation files
      | - idea.pot # Translation Template (exported from Odoo)
      | - fr.po # French translation
      | - pt_BR.po # Brazilian Portuguese translation
      | (...)
```

默认情况下，Odoo的POT导出仅提取XML文件内或Python代码中字段定义内的标签，但任何Python字符串都可以通过用函数`odoo._()`将其包围（例如`_("Label")`）以这种方式翻译。

> **练习**
> 翻译模块
>
> 为您的Odoo安装选择第二种语言。使用Odoo提供的功能翻译您的模块。

## 报表

### 打印的报表

Odoo使用基于[QWeb模板](../reference/frontend/qweb.md#reference-qweb)、[Twitter Bootstrap](https://getbootstrap.com)和[Wkhtmltopdf](https://wkhtmltopdf.org)的报表引擎。

报表是两个元素的组合：

- 一个配置报表各种基本参数（默认类型、生成后是否应将报表保存到数据库，…）的`ir.actions.report`
  ```xml
<record id="account_invoices" model="ir.actions.report">
    <field name="name">Invoices</field>
    <field name="model">account.invoice</field>
    <field name="report_type">qweb-pdf</field>
    <field name="report_name">account.report_invoice</field>
    <field name="report_file">account.report_invoice</field>
    <field name="attachment_use" eval="True"/>
    <field name="attachment">(object.state in ('open','paid')) and
        ('INV'+(object.number or '').replace('/','')+'.pdf')</field>
    <field name="binding_model_id" ref="model_account_invoice"/>
    <field name="binding_type">report</field>
</record>
```
  因为它在很大程度上是一个标准动作，与[向导](#howto-module-wizard)一样，通过`binding_model_id`字段将报表添加为所报告模型的列表和／或表单视图上的*上下文项*通常很有用。
  在这里，我们还使用`binding_type`以便报表位于*报表*上下文菜单中，而不是*动作*菜单中。两者没有技术差异，但将元素放在正确的位置有助于用户。
- 用于实际报表的标准[QWeb视图](../reference/user_interface/view_architectures.md#reference-view-architectures-qweb)：
  ```xml
<t t-call="web.html_container">
    <t t-foreach="docs" t-as="o">
        <t t-call="web.external_layout">
            <div class="page">
                <h2>Report title</h2>
            </div>
        </t>
    </t>
</t>
```
  标准呈现上下文提供了许多元素，其中最重要的有：
  `docs`
  打印报表的记录
  `user`
  打印报表的用户

因为报表是标准网页，所以它们可通过URL获得，并且可通过此URL操作输出参数，例如*发票*报表的HTML版本可通过[http://localhost:8069/report/html/account.report_invoice/1](http://localhost:8069/report/html/account.report_invoice/1)获得（如果安装了`account`），PDF版本可通过[http://localhost:8069/report/pdf/account.report_invoice/1](http://localhost:8069/report/pdf/account.report_invoice/1)获得。

> **危险**
> 如果您的PDF报表似乎缺少样式（即文本出现，但样式／布局与html版本不同），则可能是您的[wkhtmltopdf](https://wkhtmltopdf.org)进程无法访问您的Web服务器以下载它们。
>
> 如果您检查服务器日志，发现生成PDF报表时未下载CSS样式，那么几乎可以肯定这就是问题所在。
>
> [wkhtmltopdf](https://wkhtmltopdf.org)进程将使用`web.base.url`系统参数作为所有链接文件的*根路径*，但每次管理员登录时都会自动更新此参数。如果您的服务器位于某种代理之后，则可能无法访问。您可以通过添加以下系统参数之一来修复此问题：
>
> - `report.url`，指向可从您的服务器访问的URL（可能是`http://localhost:8069`或类似地址）。它将仅用于此特定目的。
> - `web.base.url.freeze`，当设置为`True`时，将停止对`web.base.url`的自动更新。

> **练习**
> 为Session模型创建报表
>
> 对于每个场次，它应显示场次名称、其开始和结束，并列出该场次的参与者。

### 仪表板

> **练习**
> 定义仪表板
>
> 定义一个包含您创建的图形视图、场次日历视图和课程的列表视图（可切换到表单视图）的仪表板。此仪表板应可通过菜单中的菜单项获得，并在选择OpenAcademy主菜单时在Web客户端中自动显示。

[1] 可以[禁用某些字段的自动创建](../reference/backend/orm.md#reference-fields-automatic-log-access)

[2] 可以编写原始SQL查询，但需要谨慎，因为它绕过了所有Odoo身份验证和安全机制。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/tutorials/backend.html
