---
source_url: https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/14_qwebintro.html
source_hash: sha256:c4979a008bf7733f6e0fa20493cc7a72182080a1c4d0c1e4d0fe88e937672687
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 第14章：QWeb简史

到目前为止，我们的房地产模块的界面设计还相当有限。构建列表视图很简单，因为只需要字段列表即可。表单视图也是如此：尽管使用了诸如`<group>`或`<page>`之类的几个标签，但在设计方面几乎没有什么要做的。

然而，如果我们想让我们的应用程序拥有独特的外观，就有必要更进一步，能够设计新的视图。此外，诸如PDF报表或网站页面等其他功能需要用另一个工具以更灵活的方式创建：[模板](https://en.wikipedia.org/wiki/Template_processor)引擎。

您可能已经熟悉现有的引擎，例如Jinja（Python）、ERB（Ruby）或Twig（PHP）。Odoo附带了其自带的内置引擎：[QWeb模板](../../reference/frontend/qweb.md#reference-qweb)。QWeb是Odoo使用的主要模板引擎。它是一个XML模板引擎，主要用于生成HTML片段和页面。

您可能已经在Odoo中见过[看板](https://en.wikipedia.org/wiki/Kanban_board)，其中的记录以类似卡片的结构显示。我们将为我们的房地产模块构建这样一个视图。

<a id="concrete-example-a-kanban-view"></a>

## 具体示例：看板视图

**参考**：本主题相关的文档可以在[看板](../../reference/user_interface/view_architectures.md#reference-view-architectures-kanban)中找到。

> **注意**
> **目标**：在本节结束时，应创建一个房产的看板视图：
>
> ![看板视图](https://www.odoo.com/documentation/19.0/_images/kanban.png)

在我们的房地产应用程序中，我们希望添加一个看板视图来显示我们的房产。看板视图是一种标准的Odoo视图（如表单视图和列表视图），但其结构要灵活得多。事实上，每张卡片的结构是表单元素（包括基本HTML）和QWeb的混合。看板视图的定义与列表视图和表单视图的定义类似，只是其根元素是`<kanban>`。以其最简单的形式，看板视图如下所示：

```xml
<kanban>
    <templates>
        <t t-name="card">
            <div>
                <field name="name"/>
            </div>
        </t>
    </templates>
</kanban>
```

让我们来分解这个示例：

- `<templates>`：定义[QWeb模板](../../reference/frontend/qweb.md#reference-qweb)模板列表。看板视图*必须*定义至少一个根模板`card`，该模板将为每条记录渲染一次。
- `<t t-name="card">`：`<t>`是QWeb指令的占位符元素。在本例中，它用于将模板的`name`设置为`card`
- `<field name="name"/>`：这将在视图中添加`name`字段。

> **练习**
> 创建一个最小的看板视图。
>
> 使用所提供的简单示例，为房产创建一个最小的看板视图。要显示的唯一字段是`name`。
>
> 提示：您必须在相应的`ir.actions.act_window`的`view_mode`中添加`kanban`。

一旦看板视图开始工作，我们就可以开始改进它。如果我们想有条件地显示一个元素，可以使用`t-if`指令（参见[条件](../../reference/frontend/qweb.md#reference-qweb-conditionals)）。

```xml
<kanban>
    <field name="state"/>
    <templates>
        <t t-name="card">
            <div>
                <field name="name"/>
                <div t-if="record.state.raw_value == 'new'">
                    This is new!
                </div>
            </div>
        </t>
    </templates>
</kanban>
```

我们添加了一些内容：

- `t-if`：如果条件为真，则渲染`<div>`元素。
- `record`：一个以所有请求的字段作为其属性的对象。每个字段都有`value`和`raw_value`两个属性。前者根据当前用户参数进行格式化，后者是来自[`read()`](../../reference/backend/orm.md#odoo.models.Model.read)的直接值。

在上述示例中，字段`name`被添加在`<templates>`元素内，但`state`在其外部。当我们需要某个字段的值但不想在视图中显示它时，可以将其添加在`<templates>`元素外部。

> **练习**
> 改进看板视图。
>
> 将以下字段添加到看板视图中：预期价格、最高价格、售价和标签。请注意：最高价格仅在收到报价时显示，而售价仅在报价被接受时显示。
>
> 请参阅本节**目标**中的可视化示例。

让我们为我们的视图做最后的完善：房产必须默认按类型分组。您可能想查看[看板](../../reference/user_interface/view_architectures.md#reference-view-architectures-kanban)中描述的各种选项。

> **练习**
> 添加默认分组。
>
> 使用适当的属性默认按类型对房产进行分组。您还必须防止拖放。
>
> 请参阅本节**目标**中的可视化示例。

看板视图是一个典型的例子，说明从现有视图出发进行微调而不是从零开始总是一个好主意。有许多可用的选项和类，所以……请阅读和学习！

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/14_qwebintro.html
