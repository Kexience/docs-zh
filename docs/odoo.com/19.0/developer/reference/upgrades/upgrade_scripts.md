---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/upgrades/upgrade_scripts.html
source_hash: sha256:990bd4c4387038b0307991aa9dfdc1c6b31844f113862404225be27e51bae32e
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 升级脚本

升级脚本是一个Python文件，其中包含一个名为[`migrate()`](#migrate)的函数，升级过程会在模块更新期间调用该函数。

`migrate(cr, version)`

- **参数**—— - **cr** (`Cursor`)——当前数据库游标 - **version** ([*str*](https://docs.python.org/3/library/stdtypes.html#str))——模块的已安装版本

通常，此函数执行一个或多个SQL查询，还可以访问Odoo的ORM以及[升级实用工具](./upgrade_utils.md)。

<a id="writing-upgrade-scripts"></a>

## 编写升级脚本

升级脚本遵循特定的树形结构，其命名约定决定了它们的执行时机。

升级脚本路径的结构为`$module/migrations/$version/pre,post,end-*.py`，其中`$module`是脚本将运行的模块，`$version`是模块的完整版本（包括Odoo的主版本和模块的次版本），`{pre|post|end}-*.py`是需要执行的文件。文件名将决定[阶段](#upgrade-scripts-phases)以及该文件针对该模块和版本执行的顺序。

> **注意**
> 从Odoo 13开始，升级脚本的顶级目录也可以命名为`upgrades`。此命名是首选，因为它具有正确的含义：*migrate*可能会与*moving out of Odoo*混淆。因此，`$module/upgrades/$version/`同样有效。

> **注意**
> 升级脚本仅在模块更新时执行。因此，`$version`目录中设置的模块次版本需要高于模块的已安装版本，且等于或低于模块的更新后版本。

> **示例**
> 在Odoo 17上升级到版本`2.0`的名为`awesome_partner`的自定义模块的升级脚本的目录结构。
>
> ```text
awesome_partner/
|-- migrations/
|   |-- 17.0.2.0/
|   |   |-- pre-exclamation.py
```
>
> 两个升级脚本示例，内容为`pre-exclamation.py`文件，在业务伙伴名称末尾添加“！”：
>
> ```python
import logging

_logger = logging.getLogger(__name__)


def migrate(cr, version):
    cr.execute("UPDATE res_partner SET name = name || '!'")
    _logger.info("Updated %s partners", cr.rowcount)
```
>
> ```python
import logging
from odoo.upgrade import util

_logger = logging.getLogger(__name__)


def migrate(cr, version):
    env = util.env(cr)

    partners = env["res.partner"].search([])
    for partner in partners:
        partner.name += "!"

    _logger.info("Updated %s partners", len(partners))
```
>
> 请注意，在第二个示例中，该脚本利用[升级实用工具](./upgrade_utils.md)来访问ORM。查看该文档以了解有关此库的更多信息。

<a id="phases-of-upgrade-scripts"></a>

## 升级脚本的阶段

每个模块的每个版本的升级过程由三个阶段组成：

> 1. 预处理阶段，在模块加载之前。
> 2. 后处理阶段，在模块及其依赖项加载和更新之后。
> 3. 收尾阶段，在该版本的所有模块加载和更新之后。

升级脚本根据文件名的第一部分分组到相应的阶段。在每个阶段内，文件按字典顺序执行。

1. `pre-10-do_something.py`
2. `pre-20-something_else.py`
3. `post-do_something.py`
4. `post-something.py`
5. `end-01-migrate.py`
6. `end-migrate.py`

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/upgrades/upgrade_scripts.html
