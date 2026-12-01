---
source_url: https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/07_relations.html
source_hash: sha256:c6efe27c4ed50f82b6a60be2cde91738a354a440d0d8b6abec89bdb505ec020f
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 第7章：模型之间的关系

[上一章](./06_basicviews.md)介绍了为包含基本字段的模型创建自定义视图。然而，在任何实际业务场景中，我们都需要不止一个模型。此外，模型之间的关联是必要的。可以很容易地想象一个模型包含客户，另一个模型包含用户列表。你可能需要在任何现有业务模型上引用客户或用户。

在我们的房地产模块中，我们希望房产具有以下信息：

- 购买该房产的客户
- 出售该房产的房地产经纪人
- 房产类型：住宅、公寓、顶层公寓、城堡…
- 描述该房产特征的标签列表：温馨、翻新过…
- 收到的报价列表

<a id="many2one"></a>

## Many2one

**参考**：与本主题相关的文档可参见[`Many2one`](../../reference/backend/orm.md#odoo.fields.Many2one)。

> **注意**
> **目标**：在本节结束时：
>
> - 应创建新的`estate.property.type`模型以及相应的菜单、动作和视图。
>
> ![房产类型](https://www.odoo.com/documentation/19.0/_images/property_type.png)
>
> - 应将三个Many2one字段添加到`estate.property`模型中：房产类型、买方和卖方。
>
> ![房产](https://www.odoo.com/documentation/19.0/_images/property_many2one.png)

在我们的房地产模块中，我们想要定义房产类型的概念。房产类型例如是住宅或公寓。按类型对房产进行分类是标准的业务需求，特别是为了细化筛选。

一处房产可以拥有**一种**类型，但同一种类型可以分配给**多处**房产。这由**many2one**概念支持。

many2one是对另一个对象的简单链接。例如，为了在我们的测试模型中定义到`res.partner`的链接，我们可以编写：

```
partner_id = fields.Many2one("res.partner", string="Partner")
```

按惯例，many2one字段带有`_id`后缀。然后可以通过以下方式轻松访问业务伙伴中的数据：

```
print(my_test_object.partner_id.name)
```

在实践中，many2one可以看作表单视图中的下拉列表。

> **另见**
> [外键](https://www.postgresql.org/docs/12/tutorial-fk.html)

> **练习**
> 添加房地产房产类型表。
>
> - 创建`estate.property.type`模型并添加以下字段：
>
> | 字段 | 类型 | 属性 |
> |---|---|---|
> | name | Char | required |
>
> - 按照本节**目标**中显示的方式添加菜单
> - 将`property_type_id`字段添加到你的`estate.property`模型及其表单、列表和搜索视图中
>
> 本练习是对前几章的很好回顾：你需要创建[模型](./03_basicmodel.md)，设置[模型](./04_securityintro.md)，添加[动作和菜单](./05_firstui.md)，并[创建视图](./06_basicviews.md)。
>
> 提示：不要忘记在`__init__.py`中导入任何新的Python文件，在`__manifest.py__`中添加新的数据文件，或添加访问权限；-)

再次重启服务器并刷新以查看结果！

在房地产模块中，房产上仍然缺少我们想要的两条信息：买方和销售人员。买方可以是任何个人，但另一方面，销售人员必须是房地产经纪公司的员工（即Odoo用户）。

在Odoo中，有两个我们经常引用的模型：

- `res.partner`：业务伙伴是自然人或法人实体。它可以是一家公司、一个人，甚至是一个联系地址。
- `res.users`：系统的用户。用户可以是“内部”用户，即他们可以访问Odoo后端。或者他们可以是“门户”用户，即他们无法访问后端，只能访问前端（例如，在电子商务中访问其以前的订单）。

> **练习**
> 添加买方和销售人员。
>
> 使用上述两个常用模型将买方和销售人员添加到`estate.property`模型中。如本节**目标**中所示，它们应添加在表单视图的新选项卡中。
>
> 销售人员的默认值必须是当前用户。买方不应被复制。
>
> 提示：要获取默认值，请查看下面的注意事项或查看[此处](https://github.com/odoo/odoo/blob/5bb8b927524d062be32f92eb326ef64091301de1/addons/crm/models/crm_lead.py#L92)的示例。

> **注意**
> 对象`self.env`提供对请求参数和其他有用内容的访问：
>
> - `self.env.cr`或`self._cr`是数据库*游标*对象；它用于查询数据库
> - `self.env.uid`或`self._uid`是当前用户的数据库编号
> - `self.env.user`是当前用户的记录
> - `self.env.context`或`self._context`是上下文字典
> - `self.env.ref(xml_id)`返回与XML编号对应的记录
> - `self.env[model_name]`返回给定模型的实例

现在，让我们看看其他类型的关联。

<a id="many2many"></a>

## Many2many

**参考**：与本主题相关的文档可参见[`Many2many`](../../reference/backend/orm.md#odoo.fields.Many2many)。

> **注意**
> **目标**：在本节结束时：
>
> - 应创建新的`estate.property.tag`模型以及相应的菜单和动作。
>
> ![房产标签](https://www.odoo.com/documentation/19.0/_images/property_tag.png)
>
> - 应将标签添加到`estate.property`模型中：
>
> ![房产](https://www.odoo.com/documentation/19.0/_images/property_many2many.png)

在我们的房地产模块中，我们想要定义房产标签的概念。房产标签例如是“温馨”或“翻新过”的房产。

一处房产可以拥有**多个**标签，一个标签可以分配给**多处**房产。这由**many2many**概念支持。

many2many是一种双向多重关系：一侧的任何记录都可以与另一侧的任意数量的记录相关联。例如，为了在我们的测试模型上定义到`account.tax`模型的链接，我们可以编写：

```
tax_ids = fields.Many2many("account.tax", string="Taxes")
```

按惯例，many2many字段带有`_ids`后缀。这意味着可以将多个税添加到我们的测试模型中。它的行为类似于记录列表，这意味着必须在循环中访问数据：

```
for tax in my_test_object.tax_ids:
    print(tax.name)
```

记录列表称为*记录集*，即记录的有序集合。它支持对集合的标准Python操作，例如`len()`和`iter()`，以及额外的集合操作，例如`recs1 | recs2`。

> **练习**
> 添加房地产房产标签表。
>
> - 创建`estate.property.tag`模型并添加以下字段：
>
> | 字段 | 类型 | 属性 |
> |---|---|---|
> | name | Char | required |
>
> - 按照本节**目标**中显示的方式添加菜单
> - 将`tag_ids`字段添加到你的`estate.property`模型及其表单和列表视图中
>
> 提示：在视图中，使用如[此处](https://github.com/odoo/odoo/blob/5bb8b927524d062be32f92eb326ef64091301de1/addons/crm_iap_lead_website/views/crm_reveal_views.xml#L36)所示的`widget="many2many_tags"`属性。`widget`属性将在[培训的后续章节](./11_sprinkles.md)中详细解释。目前，你可以尝试添加和删除它并查看结果；-)

<a id="one2many"></a>

## One2many

**参考**：与本主题相关的文档可参见[`One2many`](../../reference/backend/orm.md#odoo.fields.One2many)。

> **注意**
> **目标**：在本节结束时：
>
> - 应创建新的`estate.property.offer`模型以及相应的表单视图和列表视图。
> - 应将报价添加到`estate.property`模型中：
>
> ![房产报价](https://www.odoo.com/documentation/19.0/_images/property_offer.png)

在我们的房地产模块中，我们想要定义房产报价的概念。房产报价是潜在买方向卖方提供的金额。报价可以低于或高于预期价格。

一份报价适用于**一处**房产，但同一处房产可以有多份**报价**。**many2one**的概念再次出现。然而，在这种情况下，我们想要显示给定房产的报价列表，因此我们将使用**one2many**概念。

one2many是many2one的反向。例如，我们通过`partner_id`字段在测试模型上定义了到`res.partner`模型的链接。我们可以定义反向关系，即链接到我们的业务伙伴的测试模型列表：

```
test_ids = fields.One2many("test_model", "partner_id", string="Tests")
```

第一个参数称为`comodel`，第二个参数是我们想要反转的字段。

按惯例，one2many字段带有`_ids`后缀。它们的行为类似于记录列表，这意味着必须在循环中访问数据：

```
for test in partner.test_ids:
    print(test.name)
```

> **危险**
> 因为[`One2many`](../../reference/backend/orm.md#odoo.fields.One2many)是一种虚拟关系，所以在comodel中*必须*定义[`Many2one`](../../reference/backend/orm.md#odoo.fields.Many2one)字段。

> **练习**
> 添加房地产房产报价表。
>
> - 创建`estate.property.offer`模型并添加以下字段：
>
> | 字段 | 类型 | 属性 | 值 |
> |---|---|---|---|
> | price | Float |  |  |
> | status | Selection | no copy | Accepted, Refused |
> | partner_id | Many2one (`res.partner`) | required |  |
> | property_id | Many2one (`estate.property`) | required |  |
>
> - 使用`price`、`partner_id`和`status`字段创建列表视图和表单视图。无需创建动作或菜单。
> - 如本节**目标**中所示，将`offer_ids`字段添加到你的`estate.property`模型及其表单视图中。

这里有几个需要注意的重要事项。首先，我们不需要为所有模型提供动作或菜单。某些模型仅打算通过另一个模型进行访问。我们的练习就是这种情况：报价始终通过房产进行访问。

其次，尽管`property_id`字段是必填的，但我们没有将其包含在视图中。Odoo如何知道我们的报价链接到哪处房产？嗯，这就是使用Odoo框架的神奇之处：有时事情是隐式定义的。当我们通过one2many字段创建记录时，相应的many2one会自动填充以方便使用。

还好吗？本章肯定不是最简单的一章。它在依赖之前介绍的所有内容的同时引入了几个新概念。[下一章](./08_compute_onchange.md)会轻松一些，别担心；-)

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/07_relations.html
