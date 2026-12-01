---
source_url: https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/05_firstui.html
source_hash: sha256:4f24416e814f13ea264326e4f81f3e551740c52be40d1d71fbaecd1e3bcc8adb
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 第5章：终于有了一些可以体验的用户界面

既然我们已经创建了新的[模型](./03_basicmodel.md)及其相应的[访问权限](./04_securityintro.md)，现在是时候与用户界面进行交互了。

在本章结束时，我们将创建几个菜单，以便访问默认列表视图和表单视图。

<a id="data-files-xml"></a>

## 数据文件（XML）

**参考**：与本主题相关的文档可以在[数据文件](../../reference/backend/data.md#reference-data)中找到。

在[第4章：安全——简介](./04_securityintro.md)中，我们通过CSV文件添加了数据。当要加载的数据具有简单格式时，CSV格式很方便。当格式更复杂时（例如加载视图的结构或电子邮件模板），我们使用XML格式。例如，此[帮助字段](https://github.com/odoo/odoo/blob/09c59012bf80d2ccbafe21c39e604d6cfda72924/addons/crm/views/crm_lost_reason_views.xml#L61-L69)包含HTML标签。虽然可以通过CSV文件加载此类数据，但使用XML文件更方便。

XML文件必须添加到与CSV文件相同的文件夹中，并在`__manifest__.py`中以类似方式定义。安装或更新模块时，数据文件的内容也会按顺序加载，因此针对CSV文件的所有说明同样适用于XML文件。当数据与视图关联时，我们将其添加到`views`文件夹中。

在本章中，我们将通过XML文件加载我们的第一个动作和菜单。动作和菜单是数据库中的标准记录。

> **注意**
> 当性能很重要时，CSV格式比XML格式更受青睐。在Odoo中就是这种情况，其中加载CSV文件比加载XML文件更快。

在Odoo中，用户界面（动作、菜单和视图）很大程度上是通过创建和组合在XML文件中定义的记录来定义的。常见模式是菜单＞动作＞视图。要访问记录，用户需要浏览多个菜单级别；最深级别是一个动作，它会触发打开记录列表。

<a id="actions"></a>

## 动作

**参考**：与本主题相关的文档可以在[动作](../../reference/backend/actions.md)中找到。

> **注意**
> **目标**：在本节结束时，系统中应加载一个动作。我们在用户界面中还看不到任何内容，但日志中应已加载该文件：
>
> ```text
INFO rd-demo odoo.modules.loading: loading estate/views/estate_property_views.xml
```

动作可以通过三种方式触发：

1. 通过点击菜单项（链接到特定动作）
2. 通过点击视图中的按钮（如果这些按钮连接到动作）
3. 作为对象上的上下文动作

在本章中，我们将只介绍第一种情况。第二种情况将在[后面的章节](./09_actions.md)中介绍，而最后一种是高级主题的重点。在我们的房地产示例中，我们希望将菜单链接到`estate.property`模型，以便能够创建新记录。动作可以看作是菜单与模型之间的链接。

我们的`test_model`的基本动作如下：

```xml
<record id="test_model_action" model="ir.actions.act_window">
    <field name="name">Test action</field>
    <field name="res_model">test_model</field>
    <field name="view_mode">list,form</field>
</record>
```

- `id`是一个[外部标识符](../../glossary.md#term-external-identifier)。它可用于引用记录（而无需知道其数据库内标识符）。
- `model`具有固定值`ir.actions.act_window`（[窗口动作（ir.actions.act_window）](../../reference/backend/actions.md#reference-actions-window)）。
- `name`是动作的名称。
- `res_model`是动作所应用的模型。
- `view_mode`是可用的视图；在本例中，它们是列表视图和表单视图。我们将在[后面](./14_qwebintro.md)看到还可以有其他视图模式。

在Odoo中随处都可以找到示例，但[此示例](https://github.com/odoo/odoo/blob/09c59012bf80d2ccbafe21c39e604d6cfda72924/addons/crm/views/crm_lost_reason_views.xml#L57-L70)是一个简单动作的好示例。请注意XML数据文件的结构，因为在下面的练习中您将需要它。

> **练习**
> 添加一个动作。
>
> 在适当的文件夹中创建`estate_property_views.xml`文件，并在`__manifest__.py`文件中定义它。
>
> 为模型`estate.property`创建一个动作。

重新启动服务器，您应该会在日志中看到已加载该文件。

<a id="menus"></a>

## 菜单

**参考**：与本主题相关的文档可以在[快捷方式](../../reference/backend/data.md#reference-data-shortcuts)中找到。

> **注意**
> **目标**：在本节结束时，应创建三个菜单，并显示默认视图：
>
> ![根菜单](https://www.odoo.com/documentation/19.0/_images/estate_menu_root.png)
>
> ![第一级菜单和动作菜单](https://www.odoo.com/documentation/19.0/_images/estate_menu_action.png)
>
> ![默认表单视图](https://www.odoo.com/documentation/19.0/_images/estate_form_default.png)

为了降低声明菜单（`ir.ui.menu`）并将其连接到相应动作的复杂性，我们可以使用`<menuitem>`快捷方式。

我们的`test_model_action`的基本菜单如下：

```xml
<menuitem id="test_model_menu_action" action="test_model_action"/>
```

菜单`test_model_menu_action`链接到动作`test_model_action`，而该动作链接到模型`test_model`。如前所述，动作可以看作是菜单与模型之间的链接。

然而，菜单始终遵循一种架构，实际上有三个级别的菜单：

1. 根菜单，显示在应用切换器中（Odoo社区版应用切换器是一个下拉菜单）
2. 第一级菜单，显示在顶栏中
3. 动作菜单
   ![根菜单](https://www.odoo.com/documentation/19.0/_images/menu_01.png)
   ![第一级菜单和动作菜单](https://www.odoo.com/documentation/19.0/_images/menu_02.png)

定义该结构最简单的方法是在XML文件中创建它。我们的`test_model_action`的基本结构如下：

```xml
<menuitem id="test_menu_root" name="Test">
    <menuitem id="test_first_level_menu" name="First Level">
        <menuitem id="test_model_menu_action" action="test_model_action"/>
    </menuitem>
</menuitem>
```

第三个菜单的名称取自`action`的名称。

> **练习**
> 添加菜单。
>
> 在适当的文件夹中创建`estate_menus.xml`文件，并在`__manifest__.py`文件中定义它。记住数据文件的顺序加载;-)
>
> 为上一练习中创建的`estate.property`动作创建三个级别的菜单。有关预期结果，请参阅本节的**目标**。

重新启动服务器并**刷新浏览器**[1](#refresh)。您现在应该可以看到菜单，甚至能够创建您的第一个房地产广告！

## 字段、属性和视图

> **注意**
> **目标**：在本节结束时，售价应为只读，卧室数量和可用日期应具有默认值。此外，复制记录时不会复制售价和可用日期的值。
>
> ![模型与视图之间的交互](https://www.odoo.com/documentation/19.0/_images/attribute_and_default.gif)
>
> 保留字段`active`和`state`已添加到`estate.property`模型中。

到目前为止，我们对房地产广告只使用了通用视图，但在大多数情况下，我们希望微调视图。在Odoo中有许多可能的微调，但通常第一步是确保：

- 一些字段具有默认值
- 一些字段为只读
- 复制记录时不复制一些字段

在我们的房地产业务案例中，我们希望如下：

- 售价应为只读（稍后将自动填写）
- 复制记录时不应复制可用日期和售价
- 默认卧室数量应为2
- 默认可用日期应为3个月后

<a id="some-new-attributes"></a>

### 一些新属性

在进一步进行视图设计之前，让我们回到我们的模型定义。我们看到，一些属性，例如`required=True`，会影响数据库中的表架构。其他属性将影响视图或提供默认值。

> **练习**
> 向字段添加新属性。
>
> 找到适当的属性（参见[`Field`](../../reference/backend/orm.md#odoo.fields.Field)）以：
>
> - 将售价设置为只读
> - 防止复制可用日期和售价值

重新启动服务器并刷新浏览器。您应该无法设置任何售价。复制记录时，可用日期应为空。

<a id="default-values"></a>

### 默认值

任何字段都可以给定默认值。在字段定义中，添加选项`default=X`，其中`X`是Python字面值（布尔值、整数、浮点数、字符串）或接受模型并返回值的函数：

```
name = fields.Char(default="Unknown")
last_seen = fields.Datetime("Last Seen", default=fields.Datetime.now)
```

`name`字段默认将具有值‘Unknown’，而`last_seen`字段将被设置为当前时间。

> **练习**
> 设置默认值。
>
> 添加适当的默认属性，以便：
>
> - 默认卧室数量为2
> - 默认可用日期为3个月后
>
> 提示：这可能对您有帮助：[`today()`](../../reference/backend/orm.md#odoo.fields.Date.today)

检查默认值是否按预期设置。

<a id="reserved-fields"></a>

### 保留字段

**参考**：与本主题相关的文档可以在[保留字段名称](../../reference/backend/orm.md#reference-orm-fields-reserved)中找到。

一些字段名称保留用于预定义行为。当需要相关行为时，应在模型上定义它们。

> **练习**
> 添加active字段。
>
> 将`active`字段添加到`estate.property`模型中。

重新启动服务器，创建一个新房产，然后返回到列表视图……该房产将不会列出！`active`是具有特定行为的保留字段的示例：当记录具有`active=False`时，它会自动从任何搜索中移除。要显示已创建的房产，您需要专门搜索非活动记录。

![非活动记录](https://www.odoo.com/documentation/19.0/_images/inactive.gif)

> **练习**
> 为active字段设置默认值。
>
> 为`active`字段设置适当的默认值，使其不再消失。

请注意，默认值`active=False`已分配给所有现有记录。

> **练习**
> 添加state字段。
>
> 向`estate.property`模型添加`state`字段。五个可能的值：New、Offer Received、Offer Accepted、Sold和Cancelled。它必须为必填，不应被复制，并且应将其默认值设置为‘New’。
>
> 确保使用正确的类型！

`state`稍后将用于多项用户界面增强。

现在，由于默认视图，我们能够与用户界面进行交互，下一步显而易见：我们希望定义[我们自己的视图](./06_basicviews.md)。

[1]需要刷新，因为Web客户端出于性能原因会缓存各种菜单和视图。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/05_firstui.html
