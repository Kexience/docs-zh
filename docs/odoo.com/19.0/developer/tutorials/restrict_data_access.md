---
source_url: https://www.odoo.com/documentation/19.0/developer/tutorials/restrict_data_access.html
source_hash: sha256:693dd3bf6b35fe80385f76bad6e4d1ceb370d4fca91c86bc705c284d5d056d53
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 限制对数据的访问

> **重要**
> 本教程是[服务器框架101](./server_framework_101.md)教程的扩展。请确保您已完成该教程，并使用您已构建的`estate`模块作为本教程中练习的基础。

到目前为止，我们主要关注实现有用的功能。然而在大多数业务场景中，*安全*很快就会成为一个问题：目前，

- 任何员工（即`group_user`所代表的含义）都可以创建、读取、更新或删除房产、房产类型或房产标签。
- 如果安装了`estate_account`，则只有被允许与开票交互的经纪人才能确认销售，因为这对于[创建发票](./server_framework_101/13_other_module.md#tutorials-server-framework-101-13-other-module-create)是必要的。

然而：

- 我们不希望第三方能够直接访问房产。
- 并非我们所有的员工都可能是房地产经纪人（例如行政人员、物业经理……），我们不希望非经纪人看到可用的房产。
- 房地产经纪人不需要或无权决定哪些房产类型或标签是*可用*的。
- 房地产经纪人可以拥有*专属*房产，我们不希望一名经纪人能够管理另一名经纪人的专属房产。
- 所有房地产经纪人都应该能够确认其可管理的房产的销售，但我们不希望他们能够验证系统中的任何发票或将其标记为已付款。

> **注意**
> 对于小型企业，我们实际上可能可以接受其中部分或大部分情况。
>
> 因为对用户来说，禁用不必要的安全规则比从零开始创建它们更容易，所以最好谨慎行事并限制访问：用户可以在必要或方便时放宽该访问。

<a id="groups"></a>

## 组

> **另见**
> 与本主题相关的文档可以在[安全参考](../reference/backend/security.md#reference-security)中找到。
>
> [编码指南](https://www.odoo.com/documentation/19.0/contributing/development/coding_guidelines.html)记录了主数据的格式和位置。

在本节结束时，

- 我们可以将员工设为*房地产经纪人*或*房地产经理*。
- `admin`用户是房地产经理。
- 我们有一名新的*房地产经纪人*员工，其无权访问开票或管理功能。

每次需要更改时都将单独的安全规则附加到员工身上是不切实际的，因此*组*将安全规则和用户联系起来。它们对应于可以分配给员工的角色。

对于大多数Odoo应用[1](#app)，一个好的基线是拥有*用户*和*经理*（或管理员）角色：经理可以更改应用的配置并监督其全部使用情况，而用户则可以使用该应用[2](#appuser)。

该基线对我们来说似乎足够了：

- 房地产经理可以配置系统（管理可用的类型和标签），并监督管道中的每一处房产。
- 房地产经纪人可以管理其负责的房产，或未明确由任何经纪人负责的房产。

为符合Odoo数据驱动的特性，组不过是`res.groups`模型的一条记录。它们通常是模块的[主数据](./define_module_data.md)的一部分，在模块的数据文件之一中定义。

一个简单的示例[可在此处找到](https://github.com/odoo/odoo/blob/532c083cbbe0ee6e7a940e2bdc9c677bd56b62fa/addons/hr/security/hr_security.xml#L9-L14)。

> **练习**
> 1. 在相应的文件夹中创建`security.xml`文件，并将其添加到`__manifest__.py`文件中。
> 2. 如果尚未添加，请向您的`__manifest__.py`添加`'category'`字段，其值为`Real Estate/Brokerage`。
> 3. 添加一条记录以创建组权限，其编号为`groups_privilege_real_estate`、名称为“Real Estate”、类别为`base.module_category_real_estate_brokerage`。
> 4. 添加一条记录以创建组，其编号为`estate_group_user`、名称为“Agent”、组权限为`groups_privilege_real_estate`。
> 5. 在其下方，再添加一条记录以创建组，其编号为`estate_group_manager`、名称为“Manager”、组权限为`groups_privilege_real_estate`。`estate_group_manager`组需要包含`estate_group_user`。
>
> > **注意**
> > 那个**category**来自哪里？它是一个*模块类别*。在这里，我们使用的类别编号`base.module_category_real_estate_brokerage`是Odoo根据模块的`__manifest__.py`中设置的`category`自动生成的。您还可以在此处找到Odoo提供的[默认模块类别](https://github.com/odoo/odoo/blob/71da80deb044852a2af6b111d695f94aad7803ac/odoo/addons/base/data/ir_module_category_data.xml)列表。
>
> 由于我们修改了数据文件，请记住重启Odoo并使用`-u estate`更新模块。
>
> 如果您前往Settings ‣ Manage Users并打开`admin`用户（“Mitchell Admin”），您应该会看到一个新的部分：
>
> ![../../_images/groups.png](https://www.odoo.com/documentation/19.0/_images/groups.png)
>
> 将admin用户设为*房地产经理*。

> **练习**
> 通过网页界面，仅使用“real estate agent”访问权限创建一个新用户。该用户不应具有任何Invoicing或Administration访问权限。
>
> 使用隐私标签页或窗口以新用户身份登录（记住设置密码），作为房地产经纪人，您应该只能看到房地产应用，以及可能的Discuss（聊天）应用：
>
> ![../../_images/agent.png](https://www.odoo.com/documentation/19.0/_images/agent.png)

<a id="access-rights"></a>

## 访问权限

> **另见**
> 与本主题相关的文档可以在[访问权限](../reference/backend/security.md#reference-security-acl)中找到。

在本节结束时，

- 并非至少是房地产经纪人的员工将看不到房地产应用。
- 房地产经纪人将无法更新房产类型或标签。

访问权限首次在[第4章：安全——简要介绍](./server_framework_101/04_securityintro.md)中介绍。

访问权限是一种通过组向用户授予对模型的访问权限的方式：将一项访问权限关联到组，然后拥有该组的所有用户都将拥有该访问权限。

例如，我们不希望房地产经纪人能够修改可用的房产类型，因此我们不会将该访问权限链接到“user”组。

访问权限只能授予访问权限，不能移除访问权限：检查访问权限时，系统会查看与用户关联的（通过任何组）*任何*访问权限是否授予了该访问权限。

| 组 | 创建 | 读取 | 更新 | 删除 |
|---|---|---|---|---|
| A | X | X |  |  |
| B |  | X |  |  |
| C |  |  | X |  |

拥有组A和C的用户将能够执行除删除对象之外的任何操作，而拥有B和C的用户将能够读取和更新它，但不能创建或删除它。

> **注意**
> - 访问权限的组可以省略，这意味着该ACL适用于*每一位用户*，这是一个有用但有风险的回退方案，因为根据已安装的应用，它甚至可以向非用户授予对模型的访问权限。
> - 如果没有访问权限适用于用户，则不会授予其访问权限（默认拒绝）。
> - 如果某个菜单项指向用户无权访问的模型，并且没有用户可见的子菜单，则不会显示该菜单。

> **练习**
> 更新访问权限文件以：
>
> - 向您的Real Estate Manager组授予对所有对象的完全访问权限。
> - 仅向经纪人（房地产用户）授予对类型和标签的读取访问权限。
> - 不向任何人授予删除房产的权限。
> - 检查您的经纪人用户是否无法更改类型或标签，或删除房产，但是否仍可以创建或更新房产。
>
> > **警告**
> > 记住为您的`ir.model.access`记录指定不同的xid，否则它们将相互覆盖。

由于“demo”用户未被设为房地产经纪人或经理，他们甚至不应该能够看到房地产应用。使用隐私标签页或窗口检查这一点（“demo”用户的密码为“demo”）。

<a id="record-rules"></a>

## 记录规则

> **另见**
> 与本主题相关的文档可以在[记录规则](../reference/backend/security.md#reference-security-rules)中找到。

在本节结束时，经纪人将无法看到其同事专属的房产；但经理仍将能够看到所有内容。

访问权限可以授予对整个模型的访问权限，但我们常常需要更具体：虽然经纪人一般可以与房产交互，但我们可能不希望他们更新甚至查看由其同事之一管理的房产。

记录*规则*提供了这种精确性：它们可以授予或拒绝访问单条记录：

```xml
<record id="rule_id" model="ir.rule">
    <field name="name">A description of the rule's role</field>
    <field name="model_id" ref="model_to_manage"/>
    <field name="perm_read" eval="False"/>
    <field name="groups" eval="[Command.link(ref('base.group_user'))]"/>
    <field name="domain_force">[
        '|', ('user_id', '=', user.id),
             ('user_id', '=', False)
    ]</field>
</record>
```

[搜索域](../reference/backend/orm.md#reference-orm-domains)是管理访问权限的方式：如果记录通过，则授予访问权限，否则拒绝访问权限。

因为规则往往相当复杂且不是批量创建的，所以它们通常用XML而不是用于访问权限的CSV来创建。

上述规则：

- 仅适用于“create”、“update”（write）和“delete”（unlink）操作：在这里，我们希望每位员工都能看到其他用户的记录，但只有作者／受让人才能更新记录。
- 是[非全局](../reference/backend/security.md#reference-security-rules-global)的，因此我们可以为例如经理提供额外的规则。
- 如果当前用户（`user.id`）已在记录上设置（例如已创建，或已被分配），或者记录根本没有关联用户，则允许该操作。

> **注意**
> 如果没有为模型和操作定义或适用规则，则允许该操作（*默认允许*），如果访问权限设置不正确（过于宽松），这可能会产生奇怪的影响。

> **练习**
> 定义一条规则，将经纪人限制为只能查看或修改没有销售人员、或其本人为销售人员的房产。
>
> 您可能希望创建第二个房地产经纪人用户，或创建几处销售人员为经理或其他用户的房产。
>
> 验证您的房地产经理是否仍能看到所有房产。如果不能，为什么不能？请记住：
>
> > `estate_group_manager`组需要包含`estate_group_user`。

## 安全覆盖

<a id="bypassing-security"></a>

### 绕过安全

在本节结束时，经纪人应该能够确认房产销售，而无需开票访问权限。

如果您尝试以房地产经纪人的身份将房产标记为“sold”，您应该会收到访问错误：

![../../_images/error1.png](https://www.odoo.com/documentation/19.0/_images/error1.png)

发生这种情况是因为`estate_account`在过程中尝试创建发票，但创建发票需要所有发票管理的权限。

我们希望经纪人能够确认销售，而无需他们拥有完整的开票访问权限，这意味着我们需要*绕过*Odoo的正常安全检查，以便在当前用户无权执行此操作的情况下*仍然*创建发票。

在Odoo中，有两种主要方式可以绕过现有的安全检查，无论是有意的还是作为副作用：

- `sudo()`方法将在“sudo模式”下创建新的记录集，这将忽略所有访问权限和记录规则（尽管硬编码的组和用户检查可能仍然适用）。
- 执行原始SQL查询将作为绕过ORM本身的副作用绕过访问权限和记录规则。

> **练习**
> 更新`estate_account`以在创建发票时绕过访问权限和规则。

> **危险**
> 这些功能通常应避免使用，并且仅在已检查当前用户和操作应该能够绕过正常访问权限验证后，才极其谨慎地使用。
>
> 在此类模式下执行的操作还应尽可能少地依赖用户输入，并应最大程度地对其进行验证。

<a id="programmatically-checking-security"></a>

### 以编程方式检查安全

在本节结束时，发票的创建应该能够抵御安全问题，而不受对`estate`的更改影响。

在Odoo中，访问权限和记录规则仅在*通过ORM执行数据访问时*进行检查，例如通过ORM方法创建、读取、搜索、写入或取消链接记录。其他方法*不*一定会根据任何访问权限进行检查。

在上一节中，我们在`action_sold`中创建发票时绕过了记录规则。任何用户都可以到达此绕过，而不会检查任何访问权限：

- 在创建发票之前，向`estate_account`中的`action_sold`添加打印（因为创建发票会访问房产，因此会触发ACL检查），例如：

```
print(" reached ".center(100, '='))
```

您应该会在Odoo日志中看到`reached`，后跟访问错误。

> **危险**
> 仅仅因为您已经在Python代码中，并不意味着已检查或将检查任何访问权限或规则。

*目前*，通过访问`self`上的数据以及调用`super()`（其执行相同的操作并*更新*`self`）来隐式检查访问权限，从而触发访问错误并取消事务，“取消创建”我们的发票。

*然而*，如果将来这种情况发生变化，或者我们向该方法添加副作用（例如向政府机构报告销售），或者`estate`中引入了错误……非经纪人就可能触发他们不应有权访问的操作。

因此，在执行非CRUD操作、或合法绕过ORM或安全、或触发其他副作用时，执行*显式安全检查*极为重要。

显式安全检查可以通过以下方式执行：

- 检查当前用户是谁（`self.env.user`）并将其与特定模型或记录进行匹配。
- 检查当前用户是否拥有硬编码的特定组以允许或拒绝操作（`self.env.user.has_group`）。
- 在记录集上调用`check_access(operations)`，这将验证当前用户是否被允许对该集合中的*每条*记录执行操作。作为特例，当记录集为空时，它将验证当前用户是否具有对该模型执行该操作的某些访问权限。

> **练习**
> 在创建发票之前，使用`check_access`确保当前用户可以更新该发票所对应的房产。
>
> 重新运行绕过脚本，检查错误是否在打印之前发生。

<a id="multi-company-security"></a>

## 多公司安全

> **另见**
> [多公司指南](../howtos/company.md#reference-howtos-company)概述了一般的多公司设施，特别是[多公司安全规则](../howtos/company.md#howto-company-security)。
>
> 关于一般规则的文档同样可以在[记录规则](../reference/backend/security.md#reference-security-rules)中找到。

在本节结束时，经纪人应该只能访问其所属代理机构（或多个代理机构）的房产。

由于某种原因，我们可能需要将我们的房地产业务作为多家公司进行管理，例如，我们可能拥有高度自治的代理机构、特许经营体系或多个品牌（可能是收购其他房地产业务而来），它们在法律或财务上彼此独立。

Odoo可用于在同一系统中管理多家公司，但实际处理取决于各个模块：Odoo本身提供了管理依赖公司的字段问题和*多公司规则*的工具，这正是我们要关注的内容。

我们希望不同代理机构彼此“隔离”，房产归属于特定代理机构，用户（无论是经纪人还是经理）只能看到与其代理机构关联的房产。

与之前一样，由于这是基于重要记录，用户放宽规则比收紧规则更容易，因此默认采用相对更强的安全模型是有意义的。

多公司规则只是基于`company_ids`或`company_id`字段的记录规则：

- `company_ids`是当前用户有权访问的所有公司
- `company_id`是当前活动公司（用户当前正在为其工作的公司）。

多公司规则*通常*会使用前者，即检查记录是否与用户有权访问的*一家*公司相关联：

```xml
<record model="ir.rule" id="hr_appraisal_plan_comp_rule">
    <field name="name">Appraisal Plan multi-company</field>
    <field name="model_id" ref="model_hr_appraisal_plan"/>
    <field name="domain_force">[
        '|', ('company_id', '=', False),
             ('company_id', 'in', company_ids)
    ]</field>
</record>
```

> **危险**
> 多公司规则通常是[全局](../reference/backend/security.md#reference-security-rules-global)，否则附加规则很可能会允许绕过多公司规则。

> **练习**
> - 向`estate.property`添加`company_id`字段，该字段应为必填（我们不希望存在无代理机构的房产），并应默认为当前用户的当前公司。
> - 创建一家新公司，并在该公司中新增一名房地产经纪人。
> - 经理应同时隶属于两家公司。
> - 老经纪人应仅隶属于老公司。
> - 在每家公司中创建几处房产（既可以经理身份使用公司选择器，也可以经纪人身份创建）。取消设置默认销售员，以避免触发*该*规则。
> - 所有经纪人都能看到所有公司，这是不希望的，添加限制此行为的记录规则。

> **警告**
> 更改其模型或数据时，记得使用`--update`更新你的模块

<a id="visibility-security"></a>

## 可见性!=安全性

在本节结束时，房地产经纪人不应看到房地产应用的设置菜单，但仍应能够设置房产类型或标签。

特定Odoo模型可直接与组（或公司，或用户）关联。在使用之前，重要的是弄清楚这种关联是*安全性*功能还是*可见性*功能：

- *可见性*功能意味着用户仍可通过其他方式访问模型或记录，既可以通过界面的另一部分，也可以通过[使用RPC远程执行操作](../reference/external_api.md)，只是在某些上下文中，内容可能在网页界面中不可见。
- *安全性*功能意味着用户无法访问记录、字段或操作。

示例如下：

- *模型字段*（在Python中）上的组是安全性功能，组外用户将无法检索该字段，甚至不知道其存在。
  示例：在服务器动作中，[只有系统用户才能查看或更新Python代码](https://github.com/odoo/odoo/blob/7058e338a980268df1c502b8b2860bdd8be9f727/odoo/addons/base/models/ir_actions.py#L414-L417)。
- *视图元素*（在XML中）上的组是可见性功能，组外用户将无法在表单中看到该元素或其内容，但他们仍可与该对象进行交互（包括该字段）。
  示例：[只有经理才有即时筛选器来查看其团队的休假](https://github.com/odoo/odoo/blob/8e19904bcaff8300803a7b596c02ec45fcf36ae6/addons/hr_holidays/report/hr_leave_reports.xml#L16)。
- 菜单和动作上的组是可见性功能，菜单或动作将不会在界面中显示，但这并不妨碍直接与底层对象进行交互。
  示例：[只有系统管理员才能看到在线学习设置菜单](https://github.com/odoo/odoo/blob/ff828a3e0c5386dc54e6a46fd71de9272ef3b691/addons/website_slides/views/website_slides_menu_views.xml#L64-L69)。

> **练习**
> 房地产经纪人无法添加房产类型或标签，但在创建房产时可从房产表单视图中看到其选项。
>
> 设置菜单只会给其界面增加干扰，使其仅对经理可见。

尽管经纪人不再有权访问房产类型和房产标签菜单，但由于他们仍可选择要设置在其房产上的标签或类型，因此仍可访问底层对象。

[1] Odoo应用是一组涵盖业务领域或范围的相关模块，通常由一个基础模块和该基础上的多个扩展组成，以添加可选或特定功能，或链接到其他业务领域。

[2] 对于大多数或所有员工都会使用的应用，可能会取消“应用用户”角色，并将其权限直接授予所有员工，例如，通常所有员工都可以提交费用或请休假。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/tutorials/restrict_data_access.html
