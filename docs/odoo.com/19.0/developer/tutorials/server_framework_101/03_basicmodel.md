---
source_url: https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/03_basicmodel.html
source_hash: sha256:22a11061af327bd0943040681d5ea176b1b78d3d02bd6a29177d15b70dbdebaf
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 第3章：模型与基本字段

在[上一章](./02_newapp.md)的结尾，我们能够创建一个Odoo模块。然而，此时它仍然是一个空壳，不允许我们存储任何数据。在我们的房地产模块中，我们希望将与房产相关的信息（名称、描述、价格、居住面积……）存储在数据库中。Odoo框架提供了便于数据库交互的工具。

在继续练习之前，请确保`estate`模块已安装，即它必须在应用列表中显示为“已安装”。

> **警告**
> 不要使用可变全局变量。
>
> 单个Odoo实例可以在同一个python进程内并行运行多个数据库。这些数据库中的每一个都可能安装了不同的模块，因此我们不能依赖会根据已安装模块而更新的全局变量。

<a id="object-relational-mapping"></a>

## 对象关系映射

**参考**：与本主题相关的文档可以在[模型](../../reference/backend/orm.md#reference-orm-model)API中找到。

> **注意**
> **目标**：在本节结束时，应创建表`estate_property`：
>
> ```text
$ psql -d rd-demo
rd-demo=# SELECT COUNT(*) FROM estate_property;
count
-------
    0
(1 row)
```

Odoo的一个关键组件是[ORM](https://en.wikipedia.org/wiki/Object-relational_mapping)层。该层避免了手动编写大多数[SQL](https://en.wikipedia.org/wiki/SQL)，并提供了可扩展性和安全性服务[2](#rawsql)。

业务对象被声明为扩展[`Model`](../../reference/backend/orm.md#odoo.models.Model)的Python类，这将其集成到自动持久化系统中。

可以通过在其定义中设置属性来配置模型。最重要的属性是`_name`，它是必需的，并在Odoo系统中定义模型的名称。以下是模型的最小定义：

```
from odoo import models

class TestModel(models.Model):
    _name = "test_model"
```

此定义足以让ORM生成名为`test_model`的数据库表。按照惯例，所有模型都位于`models`目录中，每个模型都在各自的Python文件中定义。

查看`crm_recurring_plan`表是如何定义的，以及相应的Python文件是如何导入的：

1. 模型在文件`crm/models/crm_recurring_plan.py`中定义（参见[此处](https://github.com/odoo/odoo/blob/e80911aaead031e7523173789e946ac1fd27c7dc/addons/crm/models/crm_recurring_plan.py#L1-L9)）
2. 文件`crm_recurring_plan.py`在`crm/models/__init__.py`中被导入（参见[此处](https://github.com/odoo/odoo/blob/e80911aaead031e7523173789e946ac1fd27c7dc/addons/crm/models/__init__.py#L15)）
3. 文件夹`models`在`crm/__init__.py`中被导入（参见[此处](https://github.com/odoo/odoo/blob/e80911aaead031e7523173789e946ac1fd27c7dc/addons/crm/__init__.py#L5)）

> **练习**
> 定义房地产物业模型。
>
> 基于CRM模块中给出的示例，为`estate_property`表创建相应的文件和文件夹。
>
> 文件创建完成后，为`estate.property`模型添加最小定义。

对Python文件的任何修改都需要重启Odoo服务器。当我们重启服务器时，我们将添加参数`-d`和`-u`：

```bash
$ ./odoo-bin --addons-path=addons,../enterprise/,../tutorials/ -d rd-demo -u estate
```

`-u estate`表示我们想要升级`estate`模块，即ORM将应用数据库架构更改。在本例中它会创建一个新表。`-d rd-demo`表示应在`rd-demo`数据库上执行升级。`-u`应始终与`-d`结合使用。

在启动过程中，你应该会看到以下警告：

```text
...
WARNING rd-demo odoo.models: The model estate.property has no _description
...
WARNING rd-demo odoo.modules.loading: The model estate.property has no access rules, consider adding one...
...
```

如果是这种情况，那么应该就没有问题了！为确保无误，请按照**目标**中演示的方法使用`psql`进行仔细检查。

> **练习**
> 添加描述。
>
> 向你的模型添加`_description`以消除其中一个警告。

## 模型字段

**参考**：与本主题相关的文档可以在[字段](../../reference/backend/orm.md#reference-orm-fields)API中找到。

字段用于定义模型可以存储的内容以及存储位置。字段被定义为模型类中的属性：

```
from odoo import fields, models

class TestModel(models.Model):
    _name = "test_model"
    _description = "Test Model"

    name = fields.Char()
```

`name`字段是一个[`Char`](../../reference/backend/orm.md#odoo.fields.Char)，它将表示为Python的unicode`str`和SQL的`VARCHAR`。

<a id="types"></a>

### 类型

> **注意**
> **目标**：在本节结束时，应已向`estate_property`表添加了几个基本字段：
>
> ```text
$ psql -d rd-demo

rd-demo=# \d estate_property;
                                            Table "public.estate_property"
    Column       |            Type             | Collation | Nullable |                   Default
--------------------+-----------------------------+-----------+----------+---------------------------------------------
id                 | integer                     |           | not null | nextval('estate_property_id_seq'::regclass)
create_uid         | integer                     |           |          |
create_date        | timestamp without time zone |           |          |
write_uid          | integer                     |           |          |
write_date         | timestamp without time zone |           |          |
name               | character varying           |           |          |
description        | text                        |           |          |
postcode           | character varying           |           |          |
date_availability  | date                        |           |          |
expected_price     | double precision            |           |          |
selling_price      | double precision            |           |          |
bedrooms           | integer                     |           |          |
living_area        | integer                     |           |          |
facades            | integer                     |           |          |
garage             | boolean                     |           |          |
garden             | boolean                     |           |          |
garden_area        | integer                     |           |          |
garden_orientation | character varying           |           |          |
Indexes:
    "estate_property_pkey" PRIMARY KEY, btree (id)
Foreign-key constraints:
    "estate_property_create_uid_fkey" FOREIGN KEY (create_uid) REFERENCES res_users(id) ON DELETE SET NULL
    "estate_property_write_uid_fkey" FOREIGN KEY (write_uid) REFERENCES res_users(id) ON DELETE SET NULL
```

字段有两大类：“简单”字段，即直接存储在模型表中的原子值；以及“关系”字段，即链接记录（同一模型或不同模型的记录）。

简单字段的示例有[`Boolean`](../../reference/backend/orm.md#odoo.fields.Boolean)、[`Float`](../../reference/backend/orm.md#odoo.fields.Float)、[`Char`](../../reference/backend/orm.md#odoo.fields.Char)、[`Text`](../../reference/backend/orm.md#odoo.fields.Text)、[`Date`](../../reference/backend/orm.md#odoo.fields.Date)和[`Selection`](../../reference/backend/orm.md#odoo.fields.Selection)。

> **练习**
> 向房地产物业表添加基本字段。
>
> 向该表添加以下基本字段：
>
> | 字段 | 类型 |
> |---|---|
> | name | Char |
> | description | Text |
> | postcode | Char |
> | date_availability | Date |
> | expected_price | Float |
> | selling_price | Float |
> | bedrooms | Integer |
> | living_area | Integer |
> | facades | Integer |
> | garage | Boolean |
> | garden | Boolean |
> | garden_area | Integer |
> | garden_orientation | Selection |
>
> `garden_orientation`字段必须具有4个可能的值：“North”、“South”、“East”和“West”。选择列表被定义为元组列表，示例请参见[此处](https://github.com/odoo/odoo/blob/b0e0035b585f976e912e97e7f95f66b525bc8e43/addons/crm/report/crm_activity_report.py#L31-L34)。

将字段添加到模型后，使用`-u estate`重启服务器

```bash
$ ./odoo-bin --addons-path=addons,../enterprise/,../tutorials/ -d rd-demo -u estate
```

连接到`psql`并检查`estate_property`表的结构。你会注意到表中还添加了一些额外的字段。我们稍后会重新讨论它们。

<a id="common-attributes"></a>

### 通用属性

> **注意**
> **目标**：在本节结束时，`estate_property`表中的`name`列和`expected_price`列应为不可为空：
>
> ```bash
rd-demo=# \d estate_property;
                                            Table "public.estate_property"
    Column       |            Type             | Collation | Nullable |                   Default
--------------------+-----------------------------+-----------+----------+---------------------------------------------
...
name               | character varying           |           | not null |
...
expected_price     | double precision            |           | not null |
...
```

与模型本身非常相似，可以通过传递配置属性作为参数来配置字段：

```
name = fields.Char(required=True)
```

所有字段上都有一些可用属性，以下是最常见的属性：

`string (str, default: field’s name)`

该字段在用户界面中的标签（用户可见）。

`required (bool, default: False)`

如果为`True`，则该字段不能为空。在创建记录时，它必须具有默认值或始终被赋予一个值。

`help (str, default: '')`

为用户界面中的用户提供长格式帮助提示。

`index (bool, default: False)`

请求Odoo在该列上创建[数据库索引](https://use-the-index-luke.com/sql/preface)。

> **练习**
> 为现有字段设置属性。
>
> 添加以下属性：
>
> | 字段 | 属性 |
> |---|---|
> | name | required |
> | expected_price | required |
>
> 重启服务器后，两个字段都应为不可为空。

<a id="automatic-fields"></a>

### 自动字段

**参考**：与本主题相关的文档可以在[自动字段](../../reference/backend/orm.md#reference-fields-automatic)中找到。

你可能已经注意到你的模型有一些你从未定义过的字段。Odoo在所有模型中都会创建一些字段[1](#autofields)。这些字段由系统管理，无法写入，但在有用或必要时可以读取：

`id (Id)`

该模型记录的唯一标识符。

`create_date (Datetime)`

记录的创建日期。

`create_uid (Many2one)`

创建记录的用户。

`write_date (Datetime)`

记录的最后修改日期。

`write_uid (Many2one)`

最后修改记录的用户。

现在我们已经创建了第一个模型，接下来[添加一些安全性](./04_securityintro.md)吧！

[1]可以[禁用某些字段的自动创建](../../reference/backend/orm.md#reference-fields-automatic-log-access)

[2]编写原始SQL查询是可能的，但需要谨慎，因为这会绕过所有Odoo身份验证和安全机制。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/03_basicmodel.html
