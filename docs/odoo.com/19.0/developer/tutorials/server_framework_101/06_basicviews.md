---
source_url: https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/06_basicviews.html
source_hash: sha256:6cf94efc57b31a3ba281f895dd8f4d77016fe583b72ff2383827396630e7b4c1
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 第6章：基本视图

我们已在[上一章](./05_firstui.md)中看到，Odoo能够为给定模型生成默认视图。在实践中，默认视图**从不**适用于业务应用。相反，我们至少应以逻辑方式组织各个字段。

视图在XML文件中与动作和菜单一起定义。它们是`ir.ui.view`模型的实例。

在我们的房地产模块中，我们需要以逻辑方式组织字段：

- 在列表视图中，我们希望显示的不仅仅是名称。
- 在表单视图中，字段应分组。
- 在搜索视图中，我们必须能够搜索的不仅仅是名称。具体而言，我们希望为‘Available’房产设置一个筛选器，并提供按邮政编码分组的快捷方式。

<a id="list"></a>

## 列表

**参考**：与本主题相关的文档可在[列表](../../reference/user_interface/view_architectures.md#reference-view-architectures-list)中找到。

> **注意**
> **目标**：在本节结束时，列表视图应如下所示：
>
> ![列表视图](https://www.odoo.com/documentation/19.0/_images/list1.png)

列表视图以表格形式显示记录。

它们的根元素是`<list>`。此视图最基本的版本仅列出要在表格中显示的所有字段（其中每个字段是一列）：

```xml
<list string="Tests">
    <field name="name"/>
    <field name="last_seen"/>
</list>
```

可在[此处](https://github.com/odoo/odoo/blob/18.0/addons/crm/views/crm_lost_reason_views.xml#L45-L53)找到一个简单示例。

> **练习**
> 添加自定义列表视图。
>
> 在适当的XML文件中为`estate.property`模型定义列表视图。查看本节的**目标**以了解要显示的字段。
>
> 提示：
>
> - 不要添加在上述示例中可以找到的`editable="bottom"`属性。我们稍后会再讨论它。
> - 某些字段标签可能需要调整以匹配参考。

与往常一样，需要重启服务器（不要忘记`-u`选项）并刷新浏览器以查看结果。

> **警告**
> 在本章中您可能会使用一些复制粘贴，因此务必确保每个视图的`id`保持唯一！

> **警告**
> 记得按照[安全简介](./04_securityintro.md)中的说明为用户设置正确的访问权限！
>
> 如果用户只有读取权限，则不会显示创建按钮。

<a id="form"></a>

## 表单

**参考**：与本主题相关的文档可在[表单](../../reference/user_interface/view_architectures.md#reference-view-architectures-form)中找到。

> **注意**
> **目标**：在本节结束时，表单视图应如下所示：
>
> ![表单视图](https://www.odoo.com/documentation/19.0/_images/form.png)

表单用于创建和编辑单个记录。

它们的根元素是`<form>`。它们由高级结构元素（分组和笔记本页）和交互元素（按钮和字段）组成：

```xml
<form string="Test">
    <sheet>
        <group>
            <group>
                <field name="name"/>
            </group>
            <group>
                <field name="last_seen"/>
            </group>
        </group>
        <notebook>
            <page string="Description">
                <field name="description"/>
            </page>
        </notebook>
    </sheet>
</form>
```

可以使用常规HTML标签，例如`div`和`h1`，以及`class`属性（Odoo提供了一些内置类）来微调外观。

可在[此处](https://github.com/odoo/odoo/blob/6da14a3aadeb3efc40f145f6c11fc33314b2f15e/addons/crm/views/crm_lost_reason_views.xml#L16-L44)找到一个简单示例。

> **练习**
> 添加自定义表单视图。
>
> 在适当的XML文件中为`estate.property`模型定义表单视图。查看本节的**目标**以了解页面的预期最终设计。

在得到预期结果之前，这可能需要一些反复试验;-）。建议一次添加一个字段和标签，以帮助理解其工作原理。

为了避免每次修改视图时都重新启动服务器，在启动服务器时使用`--dev xml`参数会很方便：

```bash
$ ./odoo-bin --addons-path=addons,../enterprise/,../tutorials/ -d rd-demo -u estate --dev xml
```

此参数允许您只需刷新页面即可查看视图修改。

<a id="search"></a>

## 搜索

**参考**：与本主题相关的文档可在[搜索](../../reference/user_interface/view_architectures.md#reference-view-architectures-search)中找到。

> **注意**
> **目标**：在本节结束时，搜索视图应如下所示：
>
> ![搜索字段](https://www.odoo.com/documentation/19.0/_images/search_01.png)
>
> ![筛选器](https://www.odoo.com/documentation/19.0/_images/search_02.png)
>
> ![分组依据](https://www.odoo.com/documentation/19.0/_images/search_03.png)

搜索视图与列表视图和表单视图略有不同，因为它们不显示*内容*。尽管它们应用于特定模型，但它们用于筛选其他视图的内容（通常是聚合视图，例如[列表](../../reference/user_interface/view_architectures.md#reference-view-architectures-list)）。除了用例不同之外，它们的定义方式相同。

它们的根元素是`<search>`。此视图最基本的版本仅列出需要快捷方式的所有字段：

```xml
<search string="Tests">
    <field name="name"/>
    <field name="last_seen"/>
</search>
```

Odoo生成的默认搜索视图提供了按`name`筛选的快捷方式。在自定义搜索视图中添加用户可能筛选的字段是非常常见的。

> **练习**
> 添加自定义搜索视图。
>
> 在适当的XML文件中为`estate.property`模型定义搜索视图。查看本节**目标**的第一张图片以了解字段列表。

重启服务器后，应该可以按给定字段进行筛选。

搜索视图还可以包含`<filter>`元素，这些元素充当预定义搜索的开关。筛选器必须具有以下属性之一：

- `domain`：将给定域添加到当前搜索
- `context`：向当前搜索添加一些上下文；使用键`group_by`按给定字段名称对结果分组

可在[此处](https://github.com/odoo/odoo/blob/b71994b66bc42b9ba8c654037f10a6d417fd61b8/addons/delivery/views/delivery_carrier_views.xml#L22-L36)找到一个简单示例。

在继续练习之前，有必要介绍“域”概念。

<a id="domains"></a>

### 域

**参考**：与本主题相关的文档可在[搜索域](../../reference/backend/orm.md#reference-orm-domains)中找到。

在Odoo中，域对记录的条件进行编码：域是用于选择模型记录子集的标准列表。每个标准是由*字段名称*、*运算符*和*值*组成的三元组。如果指定字段满足应用于值的运算符条件，则记录满足该标准。

例如，在*产品*模型上使用时，以下域选择单价大于*1000*的所有*服务*：

```
[('product_type', '=', 'service'), ('unit_price', '>', 1000)]
```

默认情况下，标准通过隐式AND组合，意味着记录要匹配域，*每个*标准都必须满足。逻辑运算符`&`（AND）、`|`（OR）和`!`（NOT）可用于显式组合标准。它们以前缀位置使用（运算符插入在其参数之前而非之间）。例如，要选择“是服务*或*单价*不在*1000到2000之间”的产品：

```
['|',
    ('product_type', '=', 'service'),
    '!', '&',
        ('unit_price', '>=', 1000),
        ('unit_price', '<', 2000)]
```

> **注意**
> XML不允许在XML元素内部使用`<`和`&`。为避免解析错误，应使用实体引用：`&lt;`表示`<`，`&amp;`表示`&`。其他实体引用（`&gt;`、`&apos;`和`&quot;`）是可选的。
>
> > **示例**
> > ```xml
<filter name="negative" domain="[('test_val', '&lt;', 0)]"/>
```

> **练习**
> 添加筛选器和分组依据。
>
> 以下内容应添加到先前创建的搜索视图中：
>
> - 显示可用房产的筛选器，即状态应为‘New’或‘Offer Received’。
> - 按邮政编码对结果分组的功能。

看起来不错？至此，我们已经能够创建模型并设计在业务上有意义的用户界面。然而，仍缺少一个关键组件：模型之间的[链接](./07_relations.md)。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/06_basicviews.html
