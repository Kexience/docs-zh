---
source_url: https://www.odoo.com/documentation/19.0/developer/howtos/company.html
source_hash: sha256:5068bcd7ad13f7d4e8593f3924fb1246c02ee799cda1a86e640b67f9fde4c502
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 多公司指南

> **警告**
> 本教程要求具备良好的Odoo知识。如有需要，请先参阅[服务器框架101](../tutorials/server_framework_101.md)教程。

自13.0版本起，用户可以同时登录多个公司。这允许用户访问来自多个公司的信息，还可以在多公司环境中创建／编辑记录。

如果管理不当，它可能是许多不一致的多公司行为的根源。例如，同时登录公司A和B的用户可以在公司A中创建销售订单，并向其中添加属于公司B的产品。只有当用户退出公司B登录时，该销售订单才会出现访问错误。

为了正确管理多公司行为，Odoo的ORM提供了多项功能：

- [公司依存字段](#howto-company-company-dependent)
- [多公司一致性](#howto-company-check-company)
- [默认公司](#howto-company-default-company)
- [视图](#howto-company-views)
- [安全规则](#howto-company-security)

<a id="company-dependent-fields"></a>

## 公司依存字段

当一条记录可供多个公司使用时，我们必须预期，给定字段会被赋予不同的值，具体取决于设置该值的公司。

为了使同一记录的字段支持多个值，必须使用属性`company_dependent`将其定义为`True`。

```python
from odoo import api, fields, models

class Record(models.Model):
    _name = 'record.public'

    info = fields.Text()
    company_info = fields.Text(company_dependent=True)
    display_info = fields.Text(string='Infos', compute='_compute_display_info')

    @api.depends_context('company')
    def _compute_display_info(self):
        for record in self:
            record.display_info = record.info + record.company_info
```

> **注意**
> 方法`_compute_display_info`使用`depends_context('company')`进行了装饰（参见[`depends_context`](../reference/backend/orm.md#odoo.api.depends_context)），以确保计算字段根据当前公司（`self.env.company`）重新计算。

读取公司依存字段时，将使用当前公司来检索其值。换句话说，如果用户以A作为主公司同时登录公司A和B，并为公司B创建一条记录，公司依存字段的值将是公司A的值。

要读取由当前公司以外的其他公司设置的公司依存字段的值，我们需要确保我们使用的公司是正确的。这可以通过[`with_company()`](../reference/backend/orm.md#odoo.models.Model.with_company)来实现，它会更新当前公司。

```python
# Accessed as the main company (self.env.company)
val = record.company_dependent_field

# Accessed as the desired company (company_B)
val = record.with_company(company_B).company_dependent_field
# record.with_company(company_B).env.company == company_B
```

> **警告**
> 每当计算／创建……在不同公司中可能表现不同的内容时，应确保所做的任何操作都在正确的公司中进行。始终使用`with_company`以避免日后出现问题，其成本并不高。
>
> ```python
@api.onchange('field_name')
def _onchange_field_name(self):
 self = self.with_company(self.company_id)
 ...

@api.depends('field_2')
def _compute_field_3(self):
 for record in self:
   record = record.with_company(record.company_id)
   ...
```

<a id="multi-company-consistency"></a>

## 多公司一致性

当一条记录通过`company_id`字段在多个公司之间共享时，我们必须注意，不能通过关系字段将其链接到另一个公司的记录。例如，我们不希望销售订单与其发票属于不同的公司。

为确保这种多公司一致性，必须：

- 将类属性`_check_company_auto`设置为`True`。
- 如果其模型具有`company_id`字段，则使用属性`check_company`设置为`True`来定义关系字段。

在每次[`create()`](../reference/backend/orm.md#odoo.models.Model.create)和[`write()`](../reference/backend/orm.md#odoo.models.Model.write)时，都将触发自动检查，以确保记录的多公司一致性。

```python
from odoo import fields, models

class Record(models.Model):
    _name = 'record.shareable'
    _check_company_auto = True

    company_id = fields.Many2one('res.company')
    other_record_id = fields.Many2one('other.record', check_company=True)
```

> **注意**
> 字段`company_id`不得使用`check_company=True`进行定义。

`Model._check_company(fnames=None)`

检查给定字段名称的值的公司。

- **参数**——**fnames**（[*list*](https://docs.python.org/3/library/stdtypes.html#list)）——要检查的关系字段的名称
- **抛出**——[**UserError**](../reference/backend/orm.md#odoo.exceptions.UserError)——如果任何字段的值的`company_id`不在`[False, self.company_id]`中（如果是`res_company`，则为`self`）。

对于`res_users`关系字段，验证记录公司位于`company_ids`字段中。

主公司为A、可访问公司A和B的用户，可以被分配到公司B中的记录或与之关联。

> **警告**
> `check_company`功能执行严格检查！这意味着，如果一条记录没有`company_id`（即该字段不是必填字段），则不能将其链接到设置了`company_id`的记录。

> **注意**
> 当字段上未定义域且`check_company`设置为`True`时，将添加默认域：`['|', '('company_id', '=', False), ('company_id', '=', company_id)]`

<a id="default-company"></a>

## 默认公司

当模型上的字段`company_id`被设为必填时，最佳做法是设置默认公司。这简化了用户的设置流程，甚至在公司在视图中隐藏时也能保证其有效性。实际上，如果用户无权访问多个公司（即用户没有组`base.group_multi_company`），公司通常是隐藏的。

```python
from odoo import api, fields, models

class Record(models.Model):
    _name = 'record.restricted'
    _check_company_auto = True

    company_id = fields.Many2one(
        'res.company', required=True, default=lambda self: self.env.company
    )
    other_record_id = fields.Many2one('other.record', check_company=True)
```

<a id="views"></a>

## 视图

如[上文](#howto-company-default-company)所述，如果用户无权访问多个公司，公司通常在视图中隐藏。这通过组`base.group_multi_company`进行判断。

```xml
<record model="ir.ui.view" id="record_form_view">
    <field name="name">record.restricted.form</field>
    <field name="model">record.restricted</field>
    <field name="arch" type="xml">
        <form>
            <sheet>
                <group>
                    <group>
                        <field name="company_id" groups="base.group_multi_company"/>
                        <field name="other_record_id"/>
                    </group>
                </group>
            </sheet>
        </form>
    </field>
</record>
```

<a id="security-rules"></a>

## 安全规则

在处理跨公司共享的记录或限于单个公司的记录时，我们必须注意用户不能访问属于其他公司的记录。

这通过基于`company_ids`的安全规则来实现，其中包含用户的当前公司（用户在多公司微件中勾选的公司）。

```xml
<!-- Shareable Records -->
<record model="ir.rule" id="record_shared_company_rule">
    <field name="name">Shared Record: multi-company</field>
    <field name="model_id" ref="model_record_shared"/>
    <field name="global" eval="True"/>
    <field name="domain_force">
        ['|', ('company_id', '=', False), ('company_id', 'in', company_ids)]
    </field>
</record>
```

```xml
<!-- Company-restricted Records -->
<record model="ir.rule" id="record_restricted_company_rule">
    <field name="name">Restricted Record: multi-company</field>
    <field name="model_id" ref="model_record_restricted"/>
    <field name="global" eval="True"/>
    <field name="domain_force">
        [('company_id', 'in', company_ids)]
    </field>
</record>
```

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/howtos/company.html
