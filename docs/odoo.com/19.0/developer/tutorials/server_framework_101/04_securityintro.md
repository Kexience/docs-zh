---
source_url: https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/04_securityintro.html
source_hash: sha256:2a386d91d2afd727ed20e4af78aa8d76a2508d5abf04a864034f70301762dbbc
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 第4章：安全——简要介绍

在[上一章](./03_basicmodel.md)中，我们创建了用于存储业务数据的第一张表。在Odoo这样的业务应用中，要考虑的首要问题之一是谁[1](#who)可以访问这些数据。Odoo提供了一种安全机制，允许特定用户组访问这些数据。

关于安全的主题，在[限制数据访问](../restrict_data_access.md)中有更详细的介绍。本章旨在介绍新模块所需的最低限度内容。

<a id="data-files-csv"></a>

## 数据文件（CSV）

Odoo是一个高度数据驱动的系统。虽然行为是使用Python代码定制的，但模块的部分价值在于其加载时设置的数据。加载数据的一种方式是通过CSV文件。一个例子是[国家／地区州列表](https://github.com/odoo/odoo/blob/19.0/odoo/addons/base/data/res.country.state.csv)，它在安装`base`模块时加载。

```text
"id","country_id:id","name","code"
state_au_1,au,"Australian Capital Territory","ACT"
state_au_2,au,"New South Wales","NSW"
state_au_3,au,"Northern Territory","NT"
state_au_4,au,"Queensland","QLD"
...
```

- `id`是[外部标识符](../../glossary.md#term-external-identifier)。它可用于引用记录（无需知道其在数据库中的标识符）。
- `country_id:id`通过使用其[外部标识符](../../glossary.md#term-external-identifier)来引用国家／地区。
- `name`是州的名称。
- `code`是州的代码。

这三个字段在`res.country.state`模型中[定义](https://github.com/odoo/odoo/blob/2ad2f3d6567b6266fc42c6d2999d11f3066b282c/odoo/addons/base/models/res_country.py#L108-L111)。

按照约定，导入数据的文件位于模块的`data`文件夹中。当数据与安全相关时，它位于`security`文件夹中。当数据与视图和动作相关时（我们稍后会介绍），它位于`views`文件夹中。此外，所有这些文件都必须在`__manifest__.py`文件中的`data`列表内声明。我们的示例文件在[基础模块的清单文件中定义](https://github.com/odoo/odoo/blob/e8697f609372cd61b045c4ee2c7f0fcfb496f58a/odoo/addons/base/__manifest__.py#L29)。

另请注意，数据文件的内容仅在安装或更新模块时加载。

> **警告**
> 数据文件按照其在`__manifest__.py`文件中的顺序依次加载。这意味着，如果数据`A`引用数据`B`，则必须确保`B`在`A`之前加载。
>
> 以国家／地区州为例，你会注意到[国家／地区列表](https://github.com/odoo/odoo/blob/e8697f609372cd61b045c4ee2c7f0fcfb496f58a/odoo/addons/base/__manifest__.py#L22)在[国家／地区州列表](https://github.com/odoo/odoo/blob/e8697f609372cd61b045c4ee2c7f0fcfb496f58a/odoo/addons/base/__manifest__.py#L29)**之前**加载。这是因为州引用了国家／地区。

为什么所有这些对安全很重要？因为模型的所有安全配置都是通过数据文件加载的，正如我们将在下一节中看到的那样。

<a id="access-rights"></a>

## 访问权限

**参考**：与本主题相关的文档可参见[访问权限](../../reference/backend/security.md#reference-security-acl)。

> **注意**
> **目标**：在本节结束时，以下警告不应再出现：
>
> ```text
WARNING rd-demo odoo.modules.loading: The models ['estate.property'] have no access rules...
```

当模型上未定义访问权限时，Odoo会认定没有任何用户可以访问这些数据。甚至会在日志中通知：

```text
WARNING rd-demo odoo.modules.loading: The models ['estate.property'] have no access rules in module estate, consider adding some, like:
id,name,model_id:id,group_id:id,perm_read,perm_write,perm_create,perm_unlink
```

访问权限被定义为模型`ir.model.access`的记录。每条访问权限都与一个模型、一个组（全局访问则无组）以及一组权限相关联：创建、读取、写入和unlink[2](#unlink)。此类访问权限通常在名为`ir.model.access.csv`的CSV文件中定义。

以下是我们之前的`test_model`的示例：

```text
id,name,model_id/id,group_id/id,perm_read,perm_write,perm_create,perm_unlink
access_test_model,access_test_model,model_test_model,base.group_user,1,0,0,0
```

- `id`是[外部标识符](../../glossary.md#term-external-identifier)。
- `name`是`ir.model.access`的名称。
- `model_id/id`引用访问权限所适用的模型。引用模型的标准方式是`model_<model_name>`，其中`<model_name>`是模型的`_name`，并将`.`替换为`_`。看起来很麻烦？确实如此……
- `group_id/id`引用访问权限所适用的组。
- `perm_read,perm_write,perm_create,perm_unlink`：读取、写入、创建和unlink权限

> **练习**
> 添加访问权限。
>
> 在适当的文件夹中创建`ir.model.access.csv`文件，并在`__manifest__.py`文件中定义它。
>
> 将读取、写入、创建和unlink权限授予组`base.group_user`。
>
> 提示：日志中的警告消息为你提供了大部分解决方案；-)

重新启动服务器，警告消息应该已经消失！

现在终于到了[与用户界面交互](./05_firstui.md)的时候了！

[1]意指哪个Odoo用户（或用户组）

[2]‘unlink’等同于‘delete’

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/04_securityintro.html
