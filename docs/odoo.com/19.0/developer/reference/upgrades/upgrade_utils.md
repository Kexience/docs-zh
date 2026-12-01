---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/upgrades/upgrade_utils.html
source_hash: sha256:d6cf932a68f1d1242a85277394659c4790c03663277109b9c42c4f8de15c5948
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 升级工具

[升级工具](https://github.com/odoo/upgrade-util/)是一个包含辅助函数的库，旨在方便编写升级脚本。该库被Odoo用于标准模块的升级脚本，可提供可靠性并有助于加快升级过程：

- 辅助函数有助于确保数据库中的数据一致。
- 它会处理已更新记录的间接引用。
- 允许调用函数而避免编写代码，节省时间并降低开发风险。
- 辅助函数让您可以专注于升级的重要事项，而无需考虑细节。

<a id="installation"></a>

## 安装

在本地克隆[升级工具仓库](https://github.com/odoo/upgrade-util/)，并使用在`--upgrade-path`选项前添加`src`目录的方式启动`odoo`。

```bash
$ ./odoo-bin --upgrade-path=/path/to/upgrade-util/src,/path/to/other/upgrade/script/directory [...]
```

在您不自行管理Odoo的平台上，您可以通过`pip`安装此库：

```bash
$ python3 -m pip install git+https://github.com/odoo/upgrade-util@master
```

在[Odoo.sh](https://www.odoo.sh/)上，建议将其添加到自定义仓库的`requirements.txt`中。为此，请在该文件内添加以下行：

```
odoo_upgrade @ git+https://github.com/odoo/upgrade-util@master
```

<a id="using-upgrade-utils"></a>

## 使用升级工具

安装完成后，升级脚本可使用以下包：

- `odoo.upgrade.util`：辅助函数本身。
- [`odoo.upgrade.testing`](#module-odoo.upgrade.testing)：基础TestCase类。

要在升级脚本中使用它，只需将其导入：

```python
from odoo.upgrade import util


def migrate(cr, version):
   # Rest of the script
```

现在，可以通过`util`调用辅助函数。

<a id="util-functions"></a>

## 工具函数

升级工具提供了许多有用的函数来简化升级过程。在此，我们介绍其中一些最有用的函数。有关辅助函数的完整声明，请参阅[util文件夹](https://github.com/odoo/upgrade-util/tree/master/src/util)。

> **注意**
> 工具函数中的`cr`参数始终指数据库游标。请传递在[`migrate()`](./upgrade_scripts.md#migrate)中作为参数接收的游标。并非所有函数都需要此参数。

### 模块

用于模块级操作的实用函数。

在大多数情况下，模块操作（重命名、合并、删除……）应在`base`脚本中执行。原因是一旦`base`模块完成升级，有关模块的所有信息就应在数据库中设置完毕，以使升级过程正常运行。命令行选项`--pre-upgrade-scripts`（自Odoo 16起可用）允许在加载base*之前*运行升级脚本。这是在大版本升级后执行模块操作的推荐方式。

`force_install_module(cr, module, if_installed=None, reason='it has been explicitly asked for')`

强制ORM安装模块。

- **参数**——- **module**([*str*](https://docs.python.org/3/library/stdtypes.html#str))–要安装的模块的名称- **if_installed**([*list*](https://docs.python.org/3/library/stdtypes.html#list)*(*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*)或*[*None*](https://docs.python.org/3/library/constants.html#None))–仅在已安装这些模块时才强制安装
- **返回str**——模块的*新*状态

`force_upgrade_of_fresh_module(cr, module, init=True)`

强制为正在安装的模块执行升级脚本。

标准Odoo在安装模块时不会运行升级脚本。这是有道理的，因为从技术上讲，该模块并未升级。不过，（新）模块有时需要执行某些操作才能正确安装，例如从另一个模块获取数据。当某个模块在功能上被*拆分*为多个模块时，这种情况很常见。

- **参数**——- **module**([*str*](https://docs.python.org/3/library/stdtypes.html#str))–要强制执行升级脚本的模块的名称- **init**([*bool*](https://docs.python.org/3/library/functions.html#bool))–是否将模块设为*init*模式

处于init模式会带来不遵循noupdate标志的副作用，无论是在XML文件中还是在`ir_model_data`中。

`merge_module(cr, old, into, update_dependers=True, xmlid_mapping=None)`

将一个模块合并到另一个模块中。

此函数将源模块中的所有引用和记录移动到目标模块。

> **警告**
> 此函数不会删除任何记录。除非通过`xmlid_mapping`参数显式重命名，否则它会删除源模块中与目标模块中名称冲突的XMLID。

- **参数**——- **old**([*str*](https://docs.python.org/3/library/stdtypes.html#str))–要合并的模块的名称- **into**([*str*](https://docs.python.org/3/library/stdtypes.html#str))–要合并到的模块的名称- **update_dependers**([*bool*](https://docs.python.org/3/library/functions.html#bool))–是否更新依赖于`old`的模块的依赖项- **xmlid_mapping**([*dict*](https://docs.python.org/3/library/stdtypes.html#dict))–作为合并的一部分要重命名的XMLID的可选`{old_name: new_name}`映射。当来自`old`的XMLID按*名称*与`into`中已存在的XMLID冲突时，请使用此参数。请参阅[`rename_xmlid()`](#odoo.upgrade.util.records.rename_xmlid)

`module_installed(cr, module)`

返回模块是否已安装。

- **参数**——**module**([*str*](https://docs.python.org/3/library/stdtypes.html#str))–要检查的模块的名称
- **返回类型**——[bool](https://docs.python.org/3/library/functions.html#bool)

请参阅[`modules_installed()`](#odoo.upgrade.util.modules.modules_installed)。

`modules_installed(cr, *modules)`

返回是否已安装*所有*给定的模块。

- **参数**——**modules**([*str*](https://docs.python.org/3/library/stdtypes.html#str))–要检查的一个或多个模块名称（可变参数）
- **返回类型**——[bool](https://docs.python.org/3/library/functions.html#bool)

> **注意**
> 在升级的上下文中，如果模块被标记为待升级或待安装，则被视为已安装；即使它们尚未完全安装。

`move_model(cr, model, from_module, to_module, move_data=False, keep=())`

将模型从一个模块移动到另一个模块。

- **参数**——- **model**([*str*](https://docs.python.org/3/library/stdtypes.html#str))–要移动的模型的名称- **from_module**([*str*](https://docs.python.org/3/library/stdtypes.html#str))–最初定义该模型的模块的名称- **to_module**([*str*](https://docs.python.org/3/library/stdtypes.html#str))–要将模型移动到的目标模块的名称- **move_data**([*bool*](https://docs.python.org/3/library/functions.html#bool))–是否同时为该模型的记录更新`ir_model_data`- **keep**([*list*](https://docs.python.org/3/library/stdtypes.html#list)*(*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*)*)–要保留的XML ID列表——不移动

此函数可用于将模型的重写移动到另一个模块。由于它无法区分源模型或继承模型，如果目标模块未安装，它会引发异常。

`remove_module(cr, module)`

完全删除模块。

此操作等同于卸载并删除对该模块的*所有*引用——数据库中不会留下它的任何痕迹。

- **参数**——**module**([*str*](https://docs.python.org/3/library/stdtypes.html#str))–要删除的模块的名称

> **警告**
> 由于此函数会删除与该模块关联的*所有*数据。请确保在调用此函数之前重新分配记录。

`remove_theme(cr, theme, base_theme=None)`

卸载主题模块。

> **警告**
> 此函数只能在`post-`脚本中使用。

请参阅[`remove_module()`](#odoo.upgrade.util.modules.remove_module)和[`uninstall_theme()`](#odoo.upgrade.util.modules.uninstall_theme)。

`rename_module(cr, old, new)`

重命名模块及其所有引用。

- **参数**——- **old**([*str*](https://docs.python.org/3/library/stdtypes.html#str))–要重命名的模块的当前名称- **new**([*str*](https://docs.python.org/3/library/stdtypes.html#str))–要重命名的模块的新名称

`uninstall_module(cr, module)`

卸载模块并删除该模块拥有的所有记录。

- **参数**——**module**([*str*](https://docs.python.org/3/library/stdtypes.html#str))–要卸载的模块的名称

`uninstall_theme(cr, theme, base_theme=None)`

卸载主题模块并将其从网站中删除。

- **参数**——- **theme**([*str*](https://docs.python.org/3/library/stdtypes.html#str))–要卸载的主题模块的名称- **base_theme**([*str*](https://docs.python.org/3/library/stdtypes.html#str)*或*[*None*](https://docs.python.org/3/library/constants.html#None))–如果不是`None`，则先卸载此基础主题

> **警告**
> 由于此函数依赖于ORM，因此只能在`website`模块的`post-`脚本中使用。

请参阅[`remove_theme()`](#odoo.upgrade.util.modules.remove_theme)和[`uninstall_module()`](#odoo.upgrade.util.modules.uninstall_module)。

### 模型

用于修改模型的实用函数。

模型操作最好在相关模块的`pre-`脚本中完成。

`merge_model(cr, source, target, drop_table=True, fields_mapping=None, ignore_m2m=())`

将一个模型合并到另一个模型中。

此函数将`source`模型中的所有引用移动到`target`模型中，并*删除*`source`模型及其引用。默认情况下，仅将两个模型中同名的字段从源移动到目标，还可以选择提供名称不同的字段的映射。

> **警告**
> 此函数不会将记录从`source`模型移动到`target`模型。

- **参数**——- **source**([*str*](https://docs.python.org/3/library/stdtypes.html#str))–要合并的模型的名称- **target**([*str*](https://docs.python.org/3/library/stdtypes.html#str))–要合并到的目标模型的名称- **drop_table**([*bool*](https://docs.python.org/3/library/functions.html#bool))–是否删除源模型的表- **fields_mapping**([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)*或*[*None*](https://docs.python.org/3/library/constants.html#None))–从源模型到目标模型的字段名称映射，为`None`时仅移动同名字段- **ignore_m2m**([*list*](https://docs.python.org/3/library/stdtypes.html#list)*(*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*)或*[*str*](https://docs.python.org/3/library/stdtypes.html#str))–要忽略的m2m表列表，不从源模型中删除。

`remove_inherit_from_model(cr, model, inherit, keep=(), skip_inherit=(), with_inherit_parents=True, skip_update_references=())`

从`model`中删除`inherit`。

此函数从`model`及其所有后代模型中删除通过`inherit`继承的所有字段。来自继承的所有字段，包括来自其父模型的字段，也会被删除，除非未设置`with_inherit_parents`模式。在这种情况下，仅删除来自`inherit`的字段，不包括其父模型中的字段。`keep`中列出的字段永远不会被删除。如果`model`的某些后代列在`skip_inherit`中，它们将保留来自`inherit`的字段。

- **参数**——- **model**([*str*](https://docs.python.org/3/library/stdtypes.html#str))–要从中删除继承的模型的名称- **inherit**([*str*](https://docs.python.org/3/library/stdtypes.html#str))–要删除的被继承模型（或混合）的名称- **keep**([*tuple*](https://docs.python.org/3/library/stdtypes.html#tuple)*(*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*)*)–包含要保留的字段名称的元组- **skip_inherit**([*tuple*](https://docs.python.org/3/library/stdtypes.html#tuple)*(*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*)*)–不处理的`model`后代模型列表- **with_inherit_parents**(*boolean*)–如果未设置，仅删除来自`inherit`的字段，保留来自其父模型的所有字段- **skip_update_references**([*tuple*](https://docs.python.org/3/library/stdtypes.html#tuple)*(*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*)或**"*"*)–删除时不应更新其引用的字段名称。对所有字段使用`" * "`。

`remove_model(cr, model, drop_table=True, ignore_m2m=())`

从数据库中删除模型及其引用。

对该模型的一些必需间接引用将被*未知模型*替换——一个用作已删除模型的占位符的空模型。

- **参数**——- **model**([*str*](https://docs.python.org/3/library/stdtypes.html#str))–要删除的模型的名称- **drop_table**([*bool*](https://docs.python.org/3/library/functions.html#bool))–是否删除此模型的表- **ignore_m2m**([*list*](https://docs.python.org/3/library/stdtypes.html#list)*(*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*)或*[*str*](https://docs.python.org/3/library/stdtypes.html#str))–要忽略的m2m表列表——不删除，使用`" * "`忽略（保留）所有m2m表

`rename_model(cr, old, new, rename_table=True, ignored_m2ms='ALL_BEFORE_18_1')`

重命名模型。

更新数据库中对该模型名称的所有引用。

如果请求重命名表，自saas~18.1+起，m2m表也会更新，除非被忽略。在旧版本中，除非传递空列表，否则会跳过m2m表。

- **参数**——- **old**([*str*](https://docs.python.org/3/library/stdtypes.html#str))–当前模型名称- **new**([*str*](https://docs.python.org/3/library/stdtypes.html#str))–新模型名称- **rename_table**([*bool*](https://docs.python.org/3/library/functions.html#bool))–是否同时重命名该模型的表- **ignored_m2ms**–要跳过的m2m表。默认为`"ALL_BEFORE_18_1"`，在Odoo 18或更低版本中跳过全部，在saa~18.1+中不跳过。对于所有版本，如果该值不是默认值，则仅跳过指定的m2m表。

### 字段

用于修改模型字段的实用函数。

字段操作最好在相关模块的`pre-`脚本中完成。在某些情况下，可以在pre中完成初步操作，在post中完成。一个常见的例子是在pre-中删除字段但保留其列，稍后在post中使用该列，最终删除该列。

`change_field_selection_values(cr, model, field, mapping, skip_inherit=())`

替换选择字段值的引用。

此函数根据映射替换对选择值的所有引用。域也会更新。

- **参数** — - **model**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要更新的选择字段的模型名称 - **field**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要更新的选择字段的名称 - **mapping**（[*dict*](https://docs.python.org/3/library/stdtypes.html#dict)）–要更新的选择值，键值将被映射中对应的值替换 - **skip_inherit**（[*list*](https://docs.python.org/3/library/stdtypes.html#list)*(*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*)或*[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–在选择值更新中要跳过的继承模型列表，使用`" * "`跳过全部

`convert_m2o_field_to_m2m(cr, model, field, new_name=None, m2m_table=None, col1=None, col2=None)`

将Many2one字段转换为Many2many。

它会创建关系表并填充该表。

- **参数** — - **model**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要转换的字段的模型名称 - **field**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要转换的字段的当前名称 - **new_name**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要转换的字段的新名称。如果未提供，则为带有尾随“s”的`field`。 - **m2m_table**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–关系表的名称。如果未提供，则自动生成。 - **col1**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–引用`model`的列的名称。 - **col2**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–引用`field`目标的列的名称。

`dump_field_to_chatter(cr, model, field, res_id='id', res_model=None, label='%s', fk_display=None, fallback_column=None, where=None, html_escape=True, message_type='notification', subtype_xmlid=None)`

在每条记录上发布一条消息栏消息，以在列值被删除之前保留该列值。

当在迁移期间删除字段但客户端可能需要恢复其值时，这非常有用。该值作为`mail_message`发布在记录的消息栏上。

如果未安装`mail`模块（没有`mail_message`表），则在提供了`fallback_column`时将值转储到`fallback_column`中，否则该函数静默不执行任何操作。

> **示例**
```python
# Simple varchar column
util.dump_field_to_chatter(
    cr, "crm_lead", "mobile", label="Previous Mobile", where="{0}.phone != {0}.mobile"
)

# Drop team_id, save the team name
util.dump_field_to_chatter(
    cr, "res_partner", "team_id", label="Former Sales Team", fk_display="name"
)

# Dump from hr_version onto hr_employee's chatter
util.dump_field_to_chatter(
    cr, "hr_employee", "current_version_id", label="SSN", fk_display="ssnid"
)

# Raw HTML body (no label prefix)
util.dump_field_to_chatter(
    cr, "hr_employee", "notes", html_escape=False,
    message_type="comment", subtype_xmlid="mail.mt_note"
)
```

- **参数** — - **model**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要转储的字段的模型 - **field**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要保留其值的字段 - **label**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–消息格式。允许任何带有单个`%s`的有效PG `format`字符串。如果缺少`%s`，则会自动追加`: %s`。默认的`"%s"`生成不带前缀的原始值。 - **res_id**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–标识要在消息栏中发布消息的记录的id的列。 - **res_model**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)*或*[*None*](https://docs.python.org/3/library/constants.html#None)）–要在消息栏中发布消息的记录的模型，默认情况下根据`res_id`目标推断。 - **fk_display**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)*或*[*None*](https://docs.python.org/3/library/constants.html#None)）–当`column`为外键时，用作显示值的来自外键目标表的列（例如`"name"`）。外键目标表会自动检测。省略时，仅显示id。该id始终附加在括号中。 - **fallback_column**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)*或*[*None*](https://docs.python.org/3/library/constants.html#None)）–当未安装`mail`模块（没有`mail_message`表）时，用于将值转储到同一表上的列。该列必须存在（例如`res_partner.comment`），否则会报错。已翻译的（`jsonb`）列通过其`en_US`键写入。 - **where**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–源记录上的额外SQL `WHERE`条件。它是一个`str.format`模板，其`{0}`为源表别名；使用它来限定每个列引用，例如`where="{0}.phone != {0}.mobile"`。默认情况下，仅包含转储列不为`NULL`（对于文本类型且不为空）的行。 - **html_escape**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）–是否对值进行HTML转义（默认为`True`）。 - **message_type**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–`mail_message.message_type`（默认为`"notification"`）。 - **subtype_xmlid**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–消息子类型的可选XML ID（例如`"mail.mt_note"`）。

`invert_boolean_field(cr, model, old, new, skip_inherit=())`

重命名布尔字段并反转其值。

`make_field_non_stored(cr, model, field, selectable=False)`

将字段转换为非存储。

- **参数** — - **model**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要转换的字段的模型名称 - **fieldname**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要转换的字段的名称 - **selectable**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）–该字段是否仍可选，如果为True，则不更新自定义`ir.filters`

`move_field_to_module(cr, model, fieldname, old_module, new_module, skip_inherit=())`

将字段从一个模块移动到另一个模块。

此函数更新对特定字段的所有引用，从源模块切换到目标模块。它避免在注册表完全加载后删除数据。除非跳过，否则继承模型中的字段也会被移动。

- **参数** — - **model**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要移动的字段的属主模型的名称 - **fieldname**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要移动的字段的名称 - **old_module**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–从中移出字段的源模块名称 - **new_module**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–将字段移入的目标模块名称 - **skip_inherit**（[*list*](https://docs.python.org/3/library/stdtypes.html#list)*(*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*)或*[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–不移动该字段的继承模型列表，使用`" * "`跳过全部

`remove_field(cr, model, fieldname, cascade=False, drop_column=True, skip_inherit=(), keep_as_attachments=False, update_references=True)`

从数据库中删除字段及其引用。

此函数还会从继承模型中删除该字段，除非在`skip_inherit`中指定了例外。当字段已存储时，我们可以选择不删除该列。

- **参数** — - **model**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要删除的字段的模型名称 - **fieldname**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要删除的字段的名称 - **cascade**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）–是否以`CASCADE`模式删除字段列 - **drop_column**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）–是否删除该字段的列 - **skip_inherit**（[*list*](https://docs.python.org/3/library/stdtypes.html#list)*(*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*)或*[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要跳过删除该字段的继承模型列表，使用`" * "`跳过全部 - **keep_as_attachments**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）–对于二进制字段，数据是否应保留为附件 - **update_references**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）–是否更新所有引用。如果为`False`，则不更新仪表板、筛选器、导出路径、域以及关联字段的关系。

`rename_field(cr, model, old, new, update_references=True, domain_adapter=None, skip_inherit=())`

在给定的`model`上将字段及其引用从`old`重命名为`new`。

该字段会在所有继承模型中更新，`skip_inherit`中指定的模型除外。

此函数还会更新引用，包括间接或直接引用，包含筛选器、服务器动作、关联字段、电子邮件、仪表板、域等等。请参阅[`update_field_usage()`](#odoo.upgrade.util.fields.update_field_usage)

对于域的更新，可以使用特殊的适配器函数。默认适配器仅将每个域叶子中的`old`替换为`new`。有关域适配器的信息，请参阅[`adapt_domains()`](#odoo.upgrade.util.domains.adapt_domains)。

- **参数** — - **model**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要重命名的字段的模型名称 - **old**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要重命名的字段的当前名称 - **new**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要重命名的字段的新名称 - **update_references**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）–是否更新所有引用 - **domain_adapter**（*函数*）–用于域的适配器，请参阅[`adapt_domains()`](#odoo.upgrade.util.domains.adapt_domains) - **skip_inherit**（[*list*](https://docs.python.org/3/library/stdtypes.html#list)*(*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*)或*[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–在继承模型中重命名字段时要跳过的模型，使用`" * "`跳过全部

`update_field_usage(cr, model, old, new, domain_adapter=None, skip_inherit=())`

在不同位置将对字段`old`的所有引用替换为`new`。

`Search in:`

- ir_filters
- ir_exports_line
- ir_act_server
- mail_alias
- ir_ui_view_custom（仪表板）
- sign_item_type
- sign_item
- 域（使用`domain_adapter`）
- 关联字段

此函数可用于将字段的用法替换为另一个字段。域使用`domain_adapter`进行更新。默认情况下，域适配器仅将域叶子中的`old`替换为`new`。有关域适配器的更多信息，请参阅[`adapt_domains()`](#odoo.upgrade.util.domains.adapt_domains)。

- **参数** — - **model**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–该字段的模型名称 - **old**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要替换的字段的源名称 - **new**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要设置的字段的目标名称 - **domain_adapter**（*函数*）–用于域的适配器，请参阅[`adapt_domains()`](#odoo.upgrade.util.domains.adapt_domains) - **skip_inherit**（[*list*](https://docs.python.org/3/library/stdtypes.html#list)*(*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*)或*[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–在继承模型中重命名字段时要跳过的模型，使用`" * "`跳过全部

### 记录

用于记录级操作的实用函数。

`delete_unused(cr, *xmlids, **kwargs)`

删除未使用的记录。

此函数仅在`xmlids`指向的记录未被任何表引用时才会删除这些记录。对于分层记录（如产品类别），它会验证标记为级联删除的子项是否也未被引用。在这种情况下，该记录及其子项将被全部删除。

> **注意**
> 无法删除的记录将被设置为`noupdate=True`。

- **参数** — - **xmlids**（[*list*](https://docs.python.org/3/library/stdtypes.html#list)*(*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*)*）–要检查删除的xml_id列表 - **deactivate**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）–是否停用因被引用而无法删除的记录，默认为`False` - **keep_xmlids**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）–是否保留无法删除的记录的xml_id。默认情况下，最高18.0版本为`True`，从`saas~18.1`起为`False`。 - **include_m2m**（[*list*](https://docs.python.org/3/library/stdtypes.html#list)*(*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*)或*[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要包含在搜索中的m2m表列表。`" * "`表示全部。
- **返回** —已删除记录的id列表（如果有）
- **返回类型** —[list](https://docs.python.org/3/library/stdtypes.html#list)([int](https://docs.python.org/3/library/functions.html#int))

`edit_view(cr, xmlid=None, view_id=None, skip_if_not_noupdate=True, active='auto')`

用于编辑视图架构的上下文管理器。

此函数返回一个上下文管理器，该管理器可能会将视图的已解析架构作为[etree Element](https://lxml.de/tutorial.html#the-element-class)产生。在返回的对象中所做的任何更改将在退出上下文管理器后写回数据库，同时还会更新架构的已翻译版本。由于该函数可能不会产生，因此请使用[`skippable_cm()`](#odoo.upgrade.util.misc.skippable_cm)以避免错误。

```python
with util.skippable_cm(), util.edit_view(cr, "xml.id") as arch:
    arch.attrib["string"] = "My Form"
```

要选择要编辑的目标视图，请使用`xmlid`或`view_id`中的一个，不能同时使用两者。

当通过`view_id`标识视图时，如果视图存在，则始终会产生架构，而不考虑其可能关联的任何`noupdate`标志。当设置了`xmlid`时，如果视图的`noupdate`标志为`False`，则不会产生架构，*除非*将`skip_if_not_noupdate`设置为`False`。如果`noupdate`为`True`，则会产生该视图以进行编辑。

如果`active`参数为`True`或`False`，则会相应地设置视图的`active`标志。

> **注意**
> 如果`active`为“auto”（默认值），则通过`xmlid`选择的视图将被激活，而通过`view_id`选择的视图将保持不变。

- **参数** — - **xmlid**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–可选，要编辑的视图的xml_id - **view_id**（[*int*](https://docs.python.org/3/library/functions.html#int)）–可选，要编辑的视图的ID - **skip_if_not_noupdate**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）–是否强制编辑通过`xmlid`参数请求的视图，即使这些视图被标记为`noupdate=True`，如果设置了`view_id`则忽略 - **active**（[*bool*](https://docs.python.org/3/library/functions.html#bool)*或*[*None*](https://docs.python.org/3/library/constants.html#None)*或**"auto"*）–要设置的active标志值。当为`None`时保持不变。
- **返回** —产生已解析架构的上下文管理器，在退出上下文管理器后会写回更改。

`ensure_xmlid_match_record(cr, xmlid, model, values)`

确保xml_id引用具有特定值的记录。

此函数确保xml_id指向的记录与`values`参数中指定的字段的值相匹配。当xmlid存在但其指向的记录与这些值不匹配时，如果找到匹配这些值的记录，则会更新该xmlid以指向该记录。如果xmlid不存在，则会使用找到的记录创建它。当未找到匹配的记录时，不执行任何操作。在所有情况下，均返回xml_id在可能更新后所引用的记录。

- **参数** — - **xmlid**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–格式为`module.name`的记录xml_id - **model**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–记录的模型名称 - **values**（[*dict*](https://docs.python.org/3/library/stdtypes.html#dict)）–记录必须满足的字段名称到值的映射
> **示例**
```python
values = {"id": 123}
values = {"name": "INV/2024/0001", "company_id": 1}
```
- **返回** —匹配记录的ID，如果未找到记录则为`None`
- **返回类型** —[int](https://docs.python.org/3/library/functions.html#int)或[None](https://docs.python.org/3/library/constants.html#None)

此函数在将数据库内记录迁移到自定义模块时非常有用，可在模块更新之前创建xml_id并避免重复。

`force_noupdate(cr, xmlid, noupdate=True, warn=False)`

更新记录的`noupdate`标志。

- **参数** — - **xmlid**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–格式为`module.name`的记录xml_id - **noupdate**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）–要在`noupdate`标志上设置的值 - **warn**–当标志从`True`切换为`False`时，是否在日志中输出警告

`if_unchanged(cr, xmlid, callback, interval='1 minute', **kwargs)`

如果记录未更改，则运行`callback`。

当所引用的记录未更改时，此函数将运行`callback`。`xmlid`和任何额外参数（但不包括`interval`）将被传递给`callback`。如果记录已更改，则会将其标记为`noupdate=True`。另请参阅[`is_changed()`](#odoo.upgrade.util.records.is_changed)和[`force_noupdate()`](#odoo.upgrade.util.records.force_noupdate)。

此函数有助于*仅*在记录尚未更新时采取操作，一个常见示例是即使记录为`noupdate=True`，也强制从XML进行更新
```python
util.if_unchanged(cr, "mymodule.myrecord", util.update_record_from_xml)
```
- **参数** — - **xmlid**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要检查的记录的xml_id - **callback**（*function*）–在记录*未*更改时要执行的回调，此函数的所有额外参数都将传递给该回调 - **interval**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–`create_date`之后记录被视为_已更改_的时间间隔，请参阅`is_changed()`

`is_changed(cr, xmlid, interval='1 minute')`

返回记录是否已更改。

此函数检查记录是否在当前升级开始时间之前已更改。请参阅`upgrade-util/src/base/0.0.0/pre-00-upgrade-start.py`

此实用工具对符合以下条件的记录的xmlid将返回误报：
> - 已在当前升级之前的升级中更新
> - 尚未在当前升级中更新

如果`xmlid`在数据库中不存在，则此函数返回`None`。

- **参数** — - **xmlid**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要检查的记录的`xmlid` - **interval**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–SQL时间间隔，如果`write_date > create_date + interval`，则记录被视为已更改
- **返回类型** —[bool](https://docs.python.org/3/library/functions.html#bool)或[None](https://docs.python.org/3/library/constants.html#None)

`ref(cr, xmlid)`

返回给定[xml_id](../../glossary.md#term-external-identifier)对应的ID。

- **参数** —**xml_id**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–格式为`module.name`的记录xml_id
- **返回** —所引用记录的ID，如果未找到则为`None`。
- **返回类型** —[int](https://docs.python.org/3/library/functions.html#int)或[None](https://docs.python.org/3/library/constants.html#None)

`refs(cr, xmlids, strict=False)`

返回给定xmlid列表的xmlid到res_id的映射。

- **参数** — - **xmlids**（[*list*](https://docs.python.org/3/library/stdtypes.html#list)）–完全限定的xml_id列表，每个格式均为`module.name` - **strict**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）–如果为`True`，则仅包含数据库中存在的xmlid。
- **返回** —将每个xmlid映射到其res_id的字典；缺失的xmlid映射为`None`，除非`strict=True`，在这种情况下会从结果中省略它们。
- **返回类型** —[dict](https://docs.python.org/3/library/stdtypes.html#dict)

`remove_record(cr, name)`

删除与给定[xml_id](../../glossary.md#term-external-identifier)对应的记录及其引用。

- **参数** —**name**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–格式为`module.name`的记录xml_id

`remove_view(cr, xml_id=None, view_id=None, silent=False, key=None)`

删除视图及其所有子视图。

此函数递归删除给定视图及其继承视图，只要它们属于某个模块。它还会删除多网站COWed视图。

- **参数** — - **xml_id**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–可选，要删除的视图的xml_id - **view_id**（[*int*](https://docs.python.org/3/library/functions.html#int)）–可选，要删除的视图的ID - **silent**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）–是否在日志中显示已禁用的自定义视图 - **key**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)*或*[*None*](https://docs.python.org/3/library/constants.html#None)）–用于检测多网站COWed视图的键，如果为`None`，则在提供了`xml_id`时设为`xml_id`，否则设为引用ID为`view_id`的视图的xml_id（如果有）
> **警告**
> 必须设置`xml_id`或`view_id`。同时指定两者将引发错误。

删除多个视图时，请使用`remove_views()`，它会对开销较大的操作进行批处理：
```
util.remove_views(cr, "module.view_one", "module.view_two")
```
`remove_views(cr, *xml_ids, **kwargs)`

删除多个视图及其所有子视图。

此函数删除给定视图及其继承视图，只要它们属于某个模块。它还会删除多网站COWed视图。子视图或COWed视图是被删除还是仅被禁用，取决于其关联的[xml_id](../../glossary.md#term-external-identifier)；属于某个模块的视图会被删除，用户定义的视图会被禁用。

- **参数** —**xml_ids**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要删除的视图的[xml_ids](../../glossary.md#term-external-identifier)

`rename_xmlid(cr, old, new, noupdate=None, on_collision='fail')`

重命名记录的[外部标识符](../../glossary.md#term-external-identifier)（`xml_id`）。

当目标名称在数据库中已存在时，无法进行重命名。在这种情况下，有两个选项可控制此函数的行为：
- `fail`：引发异常并阻止重命名
- `merge`：重命名外部标识符，删除旧标识符，并*替换*引用。请参阅[`replace_record_references_batch()`](#odoo.upgrade.util.records.replace_record_references_batch)
> **注意**
> 此函数不删除记录，仅更新xml_id。

- **参数** — - **old**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–记录的当前xml_id，格式为`module.name` - **new**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–记录的新xml_id，格式为`module.name` - **noupdate**（[*bool*](https://docs.python.org/3/library/functions.html#bool)*或*[*None*](https://docs.python.org/3/library/constants.html#None)）–要在xml_id的`noupdate`标志上设置的值，如果为`None`则忽略 - **on_collision**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–如果xml_id已存在时的处理方式，选项为`merge`或`fail`（默认）
- **返回** —*新*xml_id所引用的记录的ID，当记录不存在时为`None`
- **返回类型** —[int](https://docs.python.org/3/library/functions.html#int)或[None](https://docs.python.org/3/library/constants.html#None)

`replace_in_all_jsonb_values(cr, table, column, old, new, extra_filter=None)`

替换JSONB列中的值。

此函数将JSONB值中的`old`替换为`new`。它有助于替换已翻译字段的*所有*翻译中的值。

- **参数** — - **table**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要替换值的表名称 - **column**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要替换值的列名称 - **old**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要替换的原始值，可以是简单词（str），也可以是由[`PGRegexp`](#odoo.upgrade.util.pg.PGRegexp)包装的Postgres正则表达式 - **new**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要设置的新值，可以是简单词，也可以在`old`为正则表达式时使用`<number>`表示法引用*捕获组*的表达式 - **extra_filter**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–用于筛选要更新的值的额外`WHERE`兼容子句，必须对表使用`t`别名，还可以包含`{parallel_filter}`以并行执行查询，请参阅[`explode_execute()`](#odoo.upgrade.util.pg.explode_execute)

`replace_record_references_batch(cr, id_mapping, model_src, model_dst=None, replace_xmlid=True, ignores=(), parent_field='parent_id')`

替换对记录的所有引用。

此函数将对`model_src`记录的*所有*直接或间接引用替换为映射中的对应记录。如果映射的目标模型与源模型不同，则必须设置`model_dst`参数。

- **参数** — - **id_mapping**（[*dict*](https://docs.python.org/3/library/stdtypes.html#dict)*(*[*int*](https://docs.python.org/3/library/functions.html#int)*,*[*int*](https://docs.python.org/3/library/functions.html#int)*)*）–要替换的ID映射，键值将被映射值替换 - **model_src**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要替换的记录的源模型名称 - **model_dst**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要替换的记录的目标模型名称，如果为`None`，则假定目标与源相同 - **replace_xmlid**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）–是否替换指向源记录的xml_id中的引用 - **ignores**（[*list*](https://docs.python.org/3/library/stdtypes.html#list)*(*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*)*）–更新引用值时要跳过的**表**名称列表
- **Paream str parent_field** —当目标模型和源模型相同，且模型表具有`parent_path`列时，将使用此字段对其进行更新。

`update_record_from_xml(cr, xmlid, reset_write_metadata=True, force_create=AUTO, from_module=None, reset_translations=(), ensure_references=False, fields=None)`

根据[数据文件](../backend/data.md)中的定义更新记录。

此函数忽略记录上的`noupdate`标志。它在xmlid所在模块的清单文件的所有XML文件中，或在设置了`from_module`参数时在该模块中，搜索匹配的定义。找到后，它会强制ORM按照数据文件中的规范更新记录。

此函数还可以选择重置某些字段的翻译。

- **参数** — - **xmlid**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–格式为`module.name`的记录xml_id - **reset_write_metadata**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）–是否更新记录的`write_date` - **force_create**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）–如果记录不存在是否创建该记录。默认为`True`，除非`fields`不是`None`。 - **from_module**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–用于更新记录的模块名称，仅在规范位于与xml_id中的模块不同的模块中时才需要 - **reset_translations**（[*set*](https://docs.python.org/3/library/stdtypes.html#set)*(*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*)*）–其翻译将被重置的字段名称 - **ensure_references**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）–通过`ref`XML属性引用的记录是否也应更新。 - **fields**（[*set*](https://docs.python.org/3/library/stdtypes.html#set)*(*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*)*或*[*None*](https://docs.python.org/3/library/constants.html#None)）–要包含在XML声明中的可选字段列表。如果设置，将忽略所有其他字段。设置后，如果记录缺失则不会创建，并且在XML声明中未找到的所有字段将被设为NULL／其默认值。
> **警告**
> 此函数使用ORM，因此只能在记录的数据规范中引用的**所有**模型均已**加载**后使用。实际上，这意味着此函数应在`post-`或`end-`脚本中使用。

> **注意**
> ORM的标准行为是如果记录不存在则创建该记录，包括其xml_id。除非将`force_create`设为`False`，否则此函数也会如此。

### ORM

通过ORM执行操作的实用工具函数。

此模块上的函数允许在升级期间安全地使用ORM。它们增强或修补ORM，使其能够以高性能的方式处理大量数据。在某些情况下，提供了与ORM自身函数完全不同的替代方案。此模块上的函数可与*所有*受支持版本的ORM配合使用。

`env(cr)`

创建新环境。

> **警告**
> 此函数*不会*清空游标上为具有空环境的超级用户维护的缓存。每次直接在数据库中修改数据时，可能都需要调用`invalidate_cache`。

- **返回** —新环境
- **返回类型** —[`Environment`](../backend/orm.md#odoo.api.Environment)

`get_inherit_model_names(model)`

获取该模型直接或间接`_inherit`的模型的名称。

- **参数** — **model** – 记录集
- **返回** — 模型直接或间接`_inherit`的模型的名称。如果返回的集合中不包含`model._name`，则该模型只定义了一次。对于非`base`模型，返回的集合中始终包含`base`。
- **返回类型** — [list](https://docs.python.org/3/library/stdtypes.html#list)[[str](https://docs.python.org/3/library/stdtypes.html#str)]

`class iter_browse(model, *args, **kw)`

迭代记录集。

此类返回的`callable`对象可用作迭代器，按块将记录加载到`recordset`中。在用完每个块后，其数据会被送回数据库——刷新或提交——并加载新块。

此类允许以如下方式运行代码：

```python
for record in env['my.model'].browse(ids):
    record.field1 = val

env['my.model'].browse(ids)._compute_field2()
env['my.model'].create(values)
```

以高性能的方式，同时避免`MemoryError`，即使`ids`或`values`有数百万个条目。使用此类时的替代写法如下：

> **示例**
> ```python
MyModel = util.env(cr)['my.model']
for record in util.iter_browse(MyModel, ids):
    record.field1 = val

util.iter_browse(MyModel, ids)._compute_field2()
util.iter_browse(MyModel, ids).create(values)
```

- **参数** — - **model** (`odoo.model.Model`) – 要迭代的模型 - **ids** (*iterable**(*[*int*](https://docs.python.org/3/library/functions.html#int)*)*) – 要迭代的记录的标识的可迭代对象 - **size** ([*int*](https://docs.python.org/3/library/functions.html#int)) – `ids`的长度。当`ids`没有`__length__`时，可用于启用进度日志记录 - **query** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 作为ids的替代方案，可生成这些标识的SQL查询。也可以是带有RETURNING子句的DML语句。另请参阅[`query_ids()`](#odoo.upgrade.util.pg.query_ids) - **chunk_size** ([*int*](https://docs.python.org/3/library/functions.html#int)) – 每个迭代块中要加载的记录数，默认为`200` - **yield_chunks** ([*bool*](https://docs.python.org/3/library/functions.html#bool)) – 迭代时，按`chunk_size`分块产出记录，而不是逐条产出。默认为`False` - **logger** ([`logging.Logger`](https://docs.python.org/3/library/logging.html#logging.Logger)) – 用于报告进度的日志记录器，默认为`_logger` - **strategy** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 是否在每个块上`flush`或`commit`，默认为`flush`
- **返回** — 此类返回的对象可用于迭代，或对数百万条记录安全地调用任何模型方法。

另请参阅[`env()`](#odoo.upgrade.util.orm.env)

`create(values=None, query=None, **kw)`

创建记录。

作为ORM默认`create`方法的替代方案，可安全地用于创建数百万条记录。

- **参数** — - **values** (*iterable**(*[*dict*](https://docs.python.org/3/library/stdtypes.html#dict)*)*) – 要创建的记录的值的可迭代对象 - **size** ([*int*](https://docs.python.org/3/library/functions.html#int)) – values或query产生的元素数量。当`ids`没有`__length__`时或与query一起使用时，可用于启用进度日志记录 - **query** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 作为values的替代方案，可生成这些值的SQL查询。也可以是带有RETURNING子句的DML语句。 - **multi** ([*bool*](https://docs.python.org/3/library/functions.html#bool)) – 是否使用`create`的多记录版本，从Odoo 12及以上版本起默认为`True`

`recompute_fields(cr, model, fields, ids=None, logger=<Logger odoo.upgrade.util.orm (WARNING)>, chunk_size=256, strategy='auto', query=None)`

重新计算字段值。

此函数将重新计算限于一组记录的模型的字段——或全部记录。重新计算不会同时在所有记录上进行，而是分成批次（块）进行。这可以避免性能问题，以及在最坏情况下因`MemoryError`导致的失败。在处理完每个块后，数据将根据以下策略之一送回数据库：

- *flush*：使用ORM的`flush`方法
- *commit*：`commit`游标——同时刷新
- *auto*：根据要计算的记录数和是否存在被跟踪的字段，在上述两者之间选择最佳方案。

*commit*策略在处理海量数据时不太可能导致`MemoryError`。

- **参数** — - **model** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 要重新计算的模型的名称 - **fields** ([*list*](https://docs.python.org/3/library/stdtypes.html#list)*(*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*)*) – 要重新计算的字段的名称列表 - **ids** ([*list*](https://docs.python.org/3/library/stdtypes.html#list)*(*[*int*](https://docs.python.org/3/library/functions.html#int)*) or*[*None*](https://docs.python.org/3/library/constants.html#None)) – 要重新计算的记录的标识列表，当为`None`时重新计算*全部*记录，除非同时设置了`query`（见下文） - **logger** ([`logging.Logger`](https://docs.python.org/3/library/logging.html#logging.Logger)) – 用于报告进度的日志记录器 - **chunk_size** ([*int*](https://docs.python.org/3/library/functions.html#int)) – 每个块的记录数——用于拆分处理 - **strategy** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 用于处理重新计算的策略 - **query** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 用于获取要重新计算的记录的标识的查询，同时设置`ids`和`query`是错误的。请注意，处理将始终按升序进行。如果不希望如此，则必须改用`ids`。

`adapt_domains(cr, model, old, new, adapter=None, skip_inherit=(), force_adapt=False)`

在使用`model`及继承模型的域中，将`old`替换为`new`。

`adapter`是用于适配叶子的回调函数。适配函数必须接受三个参数，并返回替代原始叶子的[域](https://www.odoo.com/documentation/19.0/developer/reference/upgrades/reference/orm/domains)。参数如下：

- `leaf`：一个域叶子，即形如`(left, op, right)`的`tuple`
- `in_or`：一个布尔值，当为`True`时表示该叶子属于OR（`"|"`）域的一部分，否则属于AND（`"&"`）域的一部分
- `negated`：一个布尔值，当为`True`时表示该叶子被否定（`"!"`）

> **示例**
> ```python
def adapter(leaf, in_or, negated):
    left, op, right = leaf
    ok, ko = (1, 2) if not negated else (2, 1)
    if op == "="
        return [(left, "=", ok)]
    elif op == "!=":
        return [(left, "=", ko)]
    return [leaf]
```

`adapter`仅在叶子中将`model`的`old`字段用作叶子的`left`部分的**最后**一部分时才会被调用，除非`force_adapt`为`True`。在后一种情况下，只要该字段出现在路径中的任何位置就会调用适配器，仅对关系字段有用。

适配器返回的域不需要在输入叶子的`left`部分中将`old`字段替换为`new`，对适配器返回的整个域无论如何都会进行替换。`adapter`的通常用途是修改输入叶子的运算符和`right`部分。当未设置`adapter`时，仅进行替换。

> **示例**
> 将`"field1"`替换为`"field2"`时，会发生以下情况：
>
> - 仅当`foo.bar.baz`指向的记录属于请求的`model`时，`("foo.bar.baz.field1", "=", 1)`才会被适配。
> - 即使`foo`指向`model`，`("foo.field1.baz", "=", 1)`也*不会*被适配，除非`force_adapt`为`True`，因为在此叶子中`field1`不是`left`的最后一部分。

> **注意**
> 此函数将替换所有*标准*域字段中的域，包括筛选器、仪表板以及已知表示域的标准字段。

- **参数** — - **model** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 要适配域的模型的名称 - **old** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 要适配的字段的名称 - **new** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 应替换`old`的字段的名称 - **adapter** (*函数*) – 用于叶子的适配器 - **skip_inherit** ([*list*](https://docs.python.org/3/library/stdtypes.html#list)*(*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*)*) – 不适配（跳过）的继承模型的名称列表 - **force_adapt** ([*bool*](https://docs.python.org/3/library/functions.html#bool)) – 当为`True`时，对在叶子的`left`部分（路径）中包含`new`的所有叶子运行`adapter`，在删除字段时有用（此时将忽略`new`）。

### SQL

用于与PostgreSQL交互的实用函数。

`class ColumnList(list_=(), quoted=())`

封装表示列名的元素列表。

生成的对象可以渲染为带有前导／尾随逗号或别名的字符串。

- **参数** — - **list** ([*list*](https://docs.python.org/3/library/stdtypes.html#list)*(*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*)*) – 列名列表 - **quoted** ([*list*](https://docs.python.org/3/library/stdtypes.html#list)*(*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*)*) – 带引号的列名列表，必须与`list_`参数相对应

> **示例**
> ```
>>> columns = ColumnList(["id", "field_Yx"], ["id", '"field_Yx"'])
```
>
> ```
>>> list(columns)
['id', '"field_Yx"']
```
>
> ```
>>> columns.using(alias="t").as_string(cr._obj)
'"t"."id", "t"."field_Yx"'
```
>
> ```
>>> columns.using(leading_comma=True).as_string(cr._obj)
', "id", "field_Yx"'
```
>
> ```
>>> util.format_query(cr, "SELECT {} t.name FROM table t", columns.using(alias="t", trailing_comma=True))
'SELECT "t"."id", "t"."field_Yx", t.name FROM table t'
```
>
> ```
>>> columns = ColumnList.from_unquoted(cr, ["foo", "BAR"])
```
>
> ```
>>> list(columns)
['"foo"', '"BAR"']
```
>
> ```
>>> list(columns.iter_unquoted())
['foo', 'BAR']
```

> **注意**
> 此类最好通过[`get_columns()`](#odoo.upgrade.util.pg.get_columns)使用

`classmethod from_unquoted(cr, list_)`

从可能需要加引号的列名列表构建ColumnList。

- **参数** — **list** ([*list*](https://docs.python.org/3/library/stdtypes.html#list)*(*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*)*) – 未加引号的列名列表

`using(leading_comma=KEEP_CURRENT, trailing_comma=KEEP_CURRENT, alias=KEEP_CURRENT)`

设置将此列表渲染为字符串的参数。

- **参数** — - **leading_comma** ([*bool*](https://docs.python.org/3/library/functions.html#bool)) – 是否在此列表前面渲染前导逗号 - **trailing_comma** ([*bool*](https://docs.python.org/3/library/functions.html#bool)) – 是否渲染尾随逗号 - **alias** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)*or*[*None*](https://docs.python.org/3/library/constants.html#None)) – 列所属表的别名，如果设置为`None`则不添加别名
- **返回** — 设置了参数的列表副本
- **返回类型** — [`ColumnList`](#odoo.upgrade.util.pg.ColumnList)

`iter_unquoted()`

迭代原始列名，未加引号。

如果加引号是在此对象之外完成的，这会很有用。也可用于获取如Postgres目录中的原始列名。

- **返回** — 原始列名的迭代器

`class PGRegexp`

参数语义的包装器：此字符串是Postgres正则表达式。

另请参阅[`replace_in_all_jsonb_values()`](#odoo.upgrade.util.records.replace_in_all_jsonb_values)

`class SQLStr`

参数语义的包装器：此字符串是有效的SQL片段。

另请参阅[`format_query()`](#odoo.upgrade.util.pg.format_query)

`alter_column_type(cr, table, column, type, using=None, where=None, logger=<Logger odoo.upgrade.util.pg (WARNING)>)`

更改列的类型。

使用临时列和并行UPDATE查询高效地完成。

- **参数** — - **table** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 受影响的表的名称。 - **column** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 要更改类型的列的名称。 - **type** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 列的新类型。 - **using** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 定义如何将值转换为新类型的SQL表达式。`{0}`占位符将被替换为列名。 - **where** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 用于限制通过`using`转换的值。 - **logger** ([`logging.Logger`](https://docs.python.org/3/library/logging.html#logging.Logger)) – 用于报告进度的日志记录器。

`bulk_update_table(cr, table, columns, mapping, key_col='id')`

基于映射更新表。

每个`mapping`条目为`key_col`值与键匹配的行定义指定`columns`的新值。

> **示例**
> ```python
# single column update
util.bulk_update_table(cr, "res_users", "active", {42: False, 27: True})

# multi-column update
util.bulk_update_table(
    cr,
    "res_users",
    ["active", "password"],
    {
        "admin": [True, "1234"],
        "demo": [True, "5678"],
    },
    key_col="login",
)
```

- **参数** — - **table** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 要更新的表。 - **columns** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)*|*[*list*](https://docs.python.org/3/library/stdtypes.html#list)*(*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*)*) – 更新的列规范。可以是单个列名或列名列表。`mapping`必须与该规范匹配。 - **mapping** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)) – 要设置的值，必须与`columns`中的规范匹配，并遵循**相同**的顺序 - **key_col** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 在更新期间用作键以从`mapping`获取值的列。

> **警告**
> 映射中的值将被转换为目标列的类型。此函数旨在更新标量值，避免通过映射设置数组或json数据。

`column_exists(cr, table, column)`

返回列是否存在。

- **参数** — - **table** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 要检查的表 - **column** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 要检查的列
- **返回类型** — [bool](https://docs.python.org/3/library/functions.html#bool)

`column_type(cr, table, column, sized=False)`

返回列的类型，如果存在。

- **参数** — - **table** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 要检查的表 - **column** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 要检查的列
- **返回类型** — 列的SQL类型

`copy_column(cr, table, column, new_name=AUTO)`

复制列。

如果列存在，此函数将复制该列。否则将引发错误。

- **参数** — - **table** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 列所在的表 - **column** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 列的名称 - **new_name** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 新列的名称，如果未传递，将使用原始列名加后缀`_upg_copy`。
- **返回** — 新列名
- **返回类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`create_column(cr, table, column, definition, **kwargs)`

创建列。

此函数仅在列*不存在*时创建该列。如果现有列具有不同类型，将记录错误。如果设置了`fk_table`，将确保外键已设置，必要时进行更新，并使用已设置的正确的`on_delete_action`。

- **参数** —
  - **table**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–新列所在的表
  - **column**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–新列的名称
  - **definition**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–新列的列类型。使用`AUTO`可从`fk_table`的`id`列推断类型。
  - **default**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）–要在新列上设置的默认值
  - **fk_table**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–如果新列是外键，则为外部表的名称
  - **on_delete_action**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–`ON DELETE`子句，默认为`NO ACTION`，仅在该列为外键时有效。
- **返回** —是否已创建该列
- **返回类型** —[bool](https://docs.python.org/3/library/functions.html#bool)

`create_m2m(cr, m2m, fk1, fk2, col1=None, col2=None)`

确保多对多表存在或被创建。

此函数创建与多对多字段关联的表。如果该表已存在，则对其运行`fixup_m2m()`。表名可以自动生成，应用与ORM相同的逻辑。为此，请对`m2m`参数使用值“auto”。

- **参数** —
  - **m2m**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要创建的表名，如果为`AUTO`则自动生成
  - **fk1**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–第一个外键表名
  - **fk2**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–第二个外键表名
  - **col1**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–引用`fk1`的列，默认为`"{fk1}_id"`
  - **col2**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–引用`fk2`的列，默认为`"{fk2}_id"`
- **返回** —刚刚创建／修复的表的名称
- **返回类型** —[str](https://docs.python.org/3/library/stdtypes.html#str)

`explode_execute(cr, query, table, alias=None, bucket_size=10000, logger=<Logger odoo.upgrade.util.pg (WARNING)>, qualifier='queries', explode_on='id')`

并行执行查询。

该查询按标识桶进行拆分，然后由工作进程并行处理。如果查询不包含特殊的`{parallel_filter}`值，则会将其添加到最后一个`WHERE`子句中，如果未找到也可能会添加。当查询已包含该过滤器时，则不执行任何操作。该过滤器始终展开为拆分策略。拆分为多个桶，每个单独查询中更新的标识不超过`bucket_size`个。

> **示例**
```python
util.explode_execute(
    cr,
    '''
    UPDATE res_users u
       SET active = False
     WHERE (u.login LIKE 'dummy' OR u.login = 'bob')
       AND {parallel_filter}
    ''',
    table="res_users"
    alias="u",
)
```

- **参数** —
  - **query**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要执行的查询。
  - **table**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–查询的*主*表名称，用于拆分处理
  - **alias**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–查询中主表使用的别名
  - **explode_on**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–用于拆分查询的列
  - **bucket_size**（[*int*](https://docs.python.org/3/library/functions.html#int)）–用于拆分处理的标识桶的大小
  - **logger**（[`logging.Logger`](https://docs.python.org/3/library/logging.html#logging.Logger)）–用于报告进度的记录器
  - **qualifier**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–查询的限定词。用于进度日志中
- **返回** —每次运行的查询的`cr.rowcount`之和
- **返回类型** —[int](https://docs.python.org/3/library/functions.html#int)

> **警告**
> 由调用者确保不同桶中的查询不会更新相同的记录。建议由于潜在的`ON DELETE`影响，切勿对具有自引用的表使用此函数执行`DELETE`查询。更多详情请参见[`parallel_execute()`](#odoo.upgrade.util.pg.parallel_execute)。

`format_query(cr, query, *args, **kwargs)`

安全地格式化查询。

假定此函数的`str`参数为SQL标识符。它们在通过[`str.format()`](https://docs.python.org/3/library/stdtypes.html#str.format)展开之前会被包裹在双引号中。其他任何[psycopg2.sql.Composable](https://www.psycopg.org/docs/sql.html#psycopg2.sql.Composable)也是允许的。这包括[`ColumnList`](#odoo.upgrade.util.pg.ColumnList)，另请参见[`get_columns()`](#odoo.upgrade.util.pg.get_columns)

> **示例**
```python
>>> util.format_query(cr, "SELECT {0} FROM {table}", "id", table="res_users")
SELECT "id" FROM "res_users"
```

- **参数** —**query**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要格式化的查询，可像`str.format()`中一样使用花括号`{}`

`get_columns(cr, table, ignore=('id',))`

返回表中的列列表。

- **参数** —
  - **table**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要检索其列的表名
  - **ignore**（[*list*](https://docs.python.org/3/library/stdtypes.html#list)*(*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*)*）–要在返回列表中忽略的列名列表
- **返回** —表中存在的列名列表
- **返回类型** —[`ColumnList`](#odoo.upgrade.util.pg.ColumnList)

`get_common_columns(cr, table1, table2, ignore=('id',), type_check=True)`

返回两个表中都存在的列列表。

- **参数** —
  - **table1**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要检索其列的第一个表名
  - **table2**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要检索其列的第二个表名
  - **ignore**（[*list*](https://docs.python.org/3/library/stdtypes.html#list)*(*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*)*）–要在返回列表中忽略的列名列表
  - **type_check**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）–仅返回具有兼容数据类型的公共列
- **返回** —两个表中都存在的列名列表
- **返回类型** —[`ColumnList`](#odoo.upgrade.util.pg.ColumnList)

`get_m2m_on(cr, table)`

返回与`table`关联的多对多表列表。

我们将所有只有两列且两列均为外键的表识别为多对多表。此函数将返回其中一个外键指向`table`的多对多表。

> **注意**
> 多对多表仅返回一次。无论同一列上是否定义了多个外键，也无论多对多的两列是否都引用`table`。在第二种情况下，列按字母顺序返回。

- **返回** —（多对多表、指向该表的外键列、另一个外键列、另一个表）元组的列表

`class named_cursor(cr, itersize=None)`

服务端游标。

此类包装了psycopg2服务端游标。它添加了便捷方法，如`dictfetchmany`和`dictfetchall`。应将其用作上下文管理器。

服务端游标有助于按块从数据库获取大量数据，同时继续使用主升级游标。

- **参数** —**itersize**（[*int*](https://docs.python.org/3/library/functions.html#int)）–决定一次从PG获取的行数。

`parallel_execute(cr, queries, logger=<Logger odoo.upgrade.util.pg (WARNING)>, qualifier='queries')`

并行执行查询。

> **示例**
```python
util.parallel_execute(cr, [util.format_query(cr, "REINDEX TABLE {}", t) for t in tables])
```

如果想加速单个查询，请参见[`explode_execute()`](#odoo.upgrade.util.pg.explode_execute)。

- **参数** —
  - **queries**（[*list*](https://docs.python.org/3/library/stdtypes.html#list)*(*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*)*）–要并发执行的查询列表
  - **logger**（[*Logger*](https://docs.python.org/3/library/logging.html#logging.Logger)）–用于报告进度的记录器
  - **qualifier**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–查询的限定词。用于进度日志中
- **返回** —每次运行的查询的`cr.rowcount`之和
- **返回类型** —[int](https://docs.python.org/3/library/functions.html#int)

> **警告**
> - 由于`cr.rowcount`的性质，此函数的返回值可能低估了实际受影响的记录数。例如，当由于`ondelete`子句而删除／更新了某些记录时，它们不会被计入。
> - 作为副作用，游标将被提交。

> **注意**
> 如果发生并发问题，*失败的*查询将按顺序重试。

`class query_ids(cr, query, itersize=None)`

查询返回的标识上的迭代器。

这允许在不耗尽内存的情况下迭代可能数量巨大的标识。

- **参数** —
  - **query**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–返回标识的查询。它可以是DML，例如`UPDATE table WHERE ... RETURNING id`。
  - **itersize**（[*int*](https://docs.python.org/3/library/functions.html#int)）–决定一次从PG获取的行数，请参见[`named_cursor()`](#odoo.upgrade.util.pg.named_cursor)。

`remove_constraint(cr, table, name, cascade=False, warn=True)`

移除表约束。

此函数从`table`中移除约束`name`。它还会从`ir_model_constraint`中移除记录及其外部标识。它会记录未找到的约束。

> **注意**
> 如果不存在约束`name`，此函数将尝试移除`{table}_{name}`，后者是ORM对从`_sql_constraints`创建的约束使用的默认名称。

- **参数** —
  - **table**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要从中移除约束的表
  - **name**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要移除的约束名称
  - **cascade**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）–级联移除约束
  - **warn**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）–在记录未找到的约束时使用警告级别，否则使用信息级别
- **返回** —是否已移除该约束
- **返回类型** —[bool](https://docs.python.org/3/library/functions.html#bool)

`rename_table(cr, old_table, new_table, remove_constraints=True)`

重命名表。

此函数将表`old_table`重命名为`new_table`，以及其主键（和序列）、索引和外键。

- **参数** —
  - **old_table**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要重命名的表名
  - **new_table**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–表的新名称
- **Para bool remove_constraints** —是否移除表约束

### 杂项

各种独立函数。

`chunks(iterable, size, fmt=None)`

将`iterable`拆分为大小为`size`的块，并使用`fmt`函数包装每个块。

此函数有助于将巨大的输入数据拆分为可独立处理的较小块。

> **示例**
```python
>>> list(chunks(range(10), 4, fmt=tuple))
[(0, 1, 2, 3), (4, 5, 6, 7), (8, 9)]
>>> ' '.join(chunks('abcdefghijklm', 3))
'abc def ghi jkl m'
```

- **参数** —
  - **iterable**（*iterable*）–要拆分的可迭代对象
  - **size**（[*int*](https://docs.python.org/3/library/functions.html#int)）–块大小
  - **fmt**（*function*）–应用于每个块的函数，当传入`None`时，如果`iterable`是字符串则`fmt`变为`"".join`，否则为`iter`
- **返回** —在每个块上应用`fmt`的结果上迭代的生成器

`expand_braces(s)`

展开输入中的花括号。

> **示例**
```python
>>> util.expand_braces("a_{this,that}_b")
['a_this_b', 'a_that_b']
```

- **参数** —**s**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要展开的字符串，必须恰好包含一对花括号。
- **返回** —展开后的输入

`import_code_upgrade(name)`

导入代码升级脚本。

允许导入[upgrade_code脚本](https://github.com/odoo/odoo/tree/HEAD/odoo/upgrade_code)以在升级脚本中使用。

- **参数** —**name**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要导入的脚本名称。

`import_script(path, name=None)`

导入升级脚本。

此函数允许将其他升级脚本中的函数导入到当前脚本中。

> **示例**
> 在`mymodule/15.0.1.0/pre-migrate.py`中
>
```python
def my_util(cr):
    # do stuff
```
>
> 在`myothermodule/16.0.1.0/post-migrate.py`中
>
```python
from odoo.upgrade import util

script = util.import_script("mymodule/15.0.1.0/pre-migrate.py")

def migrate(cr, version):
    script.my_util(cr)  # reuse the function
```
>
> 此函数返回Python`module`。
>
```python
>>> util.import_script("base/0.0.0/end-moved0.py", name="my-moved0")
<module 'my-moved0' from '/home/odoo/src/upgrade-util/src/base/0.0.0/end-moved0.py'>
```

- **参数** —
  - **path**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）–要导入的脚本的相对路径，格式为`$module/$version/$script-name`
  > **注意**
  > 该脚本必须位于升级路径中。
  - **name**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)*或*[*None*](https://docs.python.org/3/library/constants.html#None)）–要分配给返回模块的名称。当为`None`时，从`path`派生名称，以镜像Odoo（>=16）在加载迁移脚本时设置的名稱：`odoo.upgrade.<module>.<version>.<script>`。
- **返回** —由导入的升级脚本创建的模块

`class once(lower, upper, logger=None)`

在多步骤升级期间的版本区间内仅运行一次代码。

当升级源和目标已知时（通过`ODOO_UPG_DB_SOURCE_VERSION`和`ODOO_UPG_DB_TARGET_VERSION`环境变量），此对象仅在目标版本落在`[lower, upper]`内的*第一*个升级步骤中求值为真。在其他每个步骤中求值为假。

当不存在环境变量时（例如在单步骤或独立运行中），当当前版本位于区间`[lower, upper]`内时，该对象为真。`None`值表示无界。至少必须设置一个边界。

它可以用作普通布尔值或用作装饰器：

> **示例**
> 作为布尔值，仅在到达Odoo17的第一个步骤期间运行迁移：
>
```python
def migrate(cr, version):
    if util.once("17.0", "18.0"):
        util.rename_field(cr, "sale.order", "old_name", "new_name")
```
>
> 作为装饰器，效果相同，包装整个函数体：
>
```python
@util.once("17.0", "18.0")
def migrate(cr, version):
    util.rename_field(cr, "sale.order", "old_name", "new_name")
```

> **注意**
> 这仅在多步骤升级中有意义，即对于`0.0.0`脚本或符号链接的脚本。

- **参数** —
  - **lower**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)*或*[*None*](https://docs.python.org/3/library/constants.html#None)）–版本区间的下界，包含在内。当为`None`时默认为升级源版本。
  - **upper**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)*或*[*None*](https://docs.python.org/3/library/constants.html#None)）–版本区间的上界，包含在内。当为`None`时默认为升级目标版本。
  - **logger**（[*logging.Logger*](https://docs.python.org/3/library/logging.html#logging.Logger)*或*[*None*](https://docs.python.org/3/library/constants.html#None)）–设置后，在每次求值时发出消息，报告包装的代码在当前版本中是运行还是跳过。

`parse_version(s: str) → tuple[str, ...]`

将版本字符串转换为可按时间顺序排序的键

这是distutils的StrictVersion与LooseVersion之间的粗略结合；如果为其提供适用于StrictVersion的版本，则其行为相同；否则其行为类似于稍智能一些的LooseVersion。它*有可能*创建会欺骗此解析器的病态版本编码方案，但在实践中这种情况应该非常罕见。

返回值将是由字符串组成的元组。版本的数字部分会被填充至8位数字，以便按数值进行比较，而不依赖于数字相对于字符串的比较方式。点会被丢弃，但短横线会被保留。字母段或短横线之间的尾随零会被抑制，因此例如“2.4.0”被视为与“2.4”相同。字母数字部分会被转换为小写。

该算法假定像“−”这样的字符串以及按字母顺序排在“final”之后的任何字母字符串都表示“补丁级别”。因此，“2.4-1”被假定为“2.4”的分支或补丁，所以“2.4.1”被视为比“2.4-1”更新，而“2.4-1”又比“2.4”更新。

像“a”、“b”、“c”、“alpha”、“beta”、“candidate”等（按字母顺序排在“final”之前的）字符串被假定为预发布版本，因此版本“2.4”被视为比“2.4a1”更新。

最后，为了处理各种杂项情况，字符串“pre”、“preview”和“rc”被视为如同它们是“c”，即如同它们是候选发布版本，因此不如不包含它们的版本字符串新。

`skippable_cm()`

返回一个上下文管理器，以允许另一个上下文管理器不产生值。

请参阅[`edit_view()`](#odoo.upgrade.util.records.edit_view)以获取示例用法。

`version_between(a, b)`

返回当前运行的Odoo版本是否在范围[a,b]内。

另请参阅[`version_gte()`](#odoo.upgrade.util.misc.version_gte)

> **注意**
> 边界值包含在内。

- **参数** — - **a** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – Odoo版本，下限 - **b** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – Odoo版本，上限
- **返回类型** — [bool](https://docs.python.org/3/library/functions.html#bool)

`version_gte(version)`

返回当前运行的Odoo版本是否大于或等于`version`。

此函数对于在适用于多个版本的升级脚本中进行条件执行很有用，例如`0.0.0`脚本。

- **参数** — **version** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – Odoo版本，必须遵循格式`[saas~]X.Y`，其中`X`是Odoo主版本，仅当`Y`非零时才需要`saas~`
- **返回类型** — [bool](https://docs.python.org/3/library/functions.html#bool)

### 报表

用于报告升级更改的实用函数。

由报告函数生成的信息将在升级后作为帖子显示在管理员频道中。

`get_anchor_link_to_record(model, id, name=None, action_id=None)`

获取Odoo用户界面中指向记录的HTML链接。

- **参数** — - **model** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 技术模型名称。 - **id** ([*int*](https://docs.python.org/3/library/functions.html#int)) – 要链接到的记录ID。 - **name** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 链接文本（可选）；如果省略，则默认为“model(id=id)”。 - **action_id** ([*int*](https://docs.python.org/3/library/functions.html#int)) – 用于打开记录的可选动作。
- **返回** — HTML锚点标签，如果可用，则包装在Markup中。
- **返回类型** — str或`markupsafe.Markup`

`html_escape()`

替换字符串中的字符`&`、`<`、`>`、`'`和`"`为HTML安全序列。如果需要在HTML中显示可能包含此类字符的文本，请使用此函数。

如果对象具有`__html__`方法，则会调用该方法，并假定返回值对于HTML而言已经是安全的。

- **参数** — **s** – 要转换为字符串并进行转义的对象。
- **返回** — 包含转义后文本的`Markup`字符串。

`report_message(message, category='Other', format='text')`

使用新条目追加升级报表，并根据`format`设置格式。

- **参数** — - **message** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 要报告的内容。 - **category** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 报表条目的标题。 - **format** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 用于呈现`message`的格式。支持的值： - `text`：纯文本，经过转义并按原样显示。 - `html`：呈现为原始HTML标记。 - `md`：呈现为Markdown并转换为HTML。 - `rst`：呈现为reStructuredText并转换为HTML。

`report_with_list(summary, data, columns, row_format, links=None, total=None, limit=100, category='Other')`

使用显示记录列表的新条目追加升级报表。

该条目由类别（标题）和摘要（正文）组成。该条目显示先前由SQL查询返回的记录列表，或任何列表。

> **警告**
> 如果要呈现的列表为空，则报表中不会发布任何内容。

> **示例**

```python
total = cr.rowcount
data = cr.fetchmany(20)
util.report_with_list(
    summary="The following records were altered.",
    data=data,
    columns=("id", "name", "city", "comment", "company_id", "company_name"),
    row_format="Partner with id {partner_link} works at company {company_link} in {city}, ({comment})",
    links={"company_link": ("res.company", "company_id", "company_name"), "partner_link": ("res.partner", "id", "name")},
    total=total,
    category="Accounting"
)
```

- **参数** — - **summary** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 报表条目的描述。 - **data** ([*list*](https://docs.python.org/3/library/stdtypes.html#list)*(*[*tuple*](https://docs.python.org/3/library/stdtypes.html#tuple)*)*) – 要报告的数据，每个条目将是报表中的一行。 - **columns** ([*tuple*](https://docs.python.org/3/library/stdtypes.html#tuple)*(*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*)*) – `data`中的列，可在`row_format`中引用 - **row_format** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 行的格式，可以使用`columns`或`links`中的任何名称，例如：“业务伙伴{partner_link}居住在{city}，就职于公司{company_link}”。 - **links** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)*(*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*,*[*tuple*](https://docs.python.org/3/library/stdtypes.html#tuple)*(*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*,*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*,*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*)**)*) – 可选的模型/记录链接规范，其键可在`row_format`中引用。 - **total** ([*int*](https://docs.python.org/3/library/functions.html#int)) – 可选，记录总数。当传递`None`时，取为`len(data)`。当`data`已被调用方限制时很有用。 - **limit** ([*int*](https://docs.python.org/3/library/functions.html#int)) – 要在报表中列出的最大记录数。如果`data`包含的记录超过`limit`，则报表中还会包含`total`数量。设为`None`表示无限制。 - **category** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 报表条目的标题。

`report_with_summary(summary, details, category='Other')`

使用新条目追加升级报表。

- **参数** — - **summary** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 报表条目的描述。 - **details** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 默认折叠的详细描述。 - **category** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 报表条目的标题。

<a id="module-odoo.upgrade.testing"></a>

## 测试升级脚本

在升级期间用于测试主要有两个类。

- [`UpgradeCase`](#odoo.upgrade.testing.UpgradeCase)用于测试升级脚本，
- [`IntegrityCase`](#odoo.upgrade.testing.IntegrityCase)用于测试必须在各版本之间保持不变的不变值。

子类必须实现：

- 对于`UpgradeCase`：
  - `prepare`方法：在升级前准备数据，
  - `check`方法：检查数据是否已正确升级。
- 对于`IntegrityCase`：
  - `invariant`方法：计算在升级前后必须保持一致的值。

将测试类放在包含模块升级脚本的任一文件夹中的`tests`Python模块（文件夹）中。包含测试的脚本必须具有`test_`前缀。`tests`模块必须包含`__init__.py`文件才能被Odoo检测到。

示例目录结构：

```
myupgrades/
└── mymodule1/
    ├── 18.0.1.1.2/
    │   └── pre-myupgrade.py
    └── tests/
        ├── __init__.py
        └── test_myupgrade.py
```

> **注意**
> 上例中的测试仅在`mymodule1`正被**升级**时才会被加载。

### 运行升级测试

在收到已将所有标准Odoo模块升级到目标版本的升级后数据库后，您可以按照三步流程测试自定义模块的升级：

1. 准备测试数据
```bash
$ ~/odoo/$version/odoo-bin -d DB --test-tags=$prepare_test_tag \
  --upgrade-path=~/upgrade-util/src,~/myupgrades \
  --addons=~/odoo/$version/addons,~/enterprise/$version,~/mymodules --stop
```
2. 升级模块
```bash
$ ~/odoo/$version/odoo-bin -d DB -u mymodule1,mymodule2 \
  --upgrade-path=~/upgrade-util/src,~/myupgrades \
  --addons=~/odoo/$version/addons,~/enterprise/$version,~/mymodules --stop
```
3. 检查升级后的数据
```bash
$ ~/odoo/$version/odoo-bin -d DB --test-tags=$check_test_tag \
  --upgrade-path=~/upgrade-util/src,~/myupgrades \
  --addons=~/odoo/$version/addons,~/enterprise/$version,~/mymodules --stop
```

上例假定`$version`是升级的目标版本（例如`18.0`），`DB`是数据库的名称，而`mymodule1,mymodule2`是要升级的模块。目录结构假定`~/odoo/$version`和`~/enterprise/$version`分别包含目标Odoo版本的社区版和企业版源代码。`~/mymodules`包含自定义模块（`mymodule1`，…）的代码，`~/myupgrades`包含自定义升级脚本，`~/upgrade-util`包含[升级实用工具](https://github.com/odoo/upgrade-util/)仓库。

变量`$prepare_test_tag`和`$check_test_tag`必须根据下表设置：

| 变量 | `UpgradeCase` | `IntegrityCase` |
|---|---|---|
| `$prepare_test_tag` | `upgrade.test_prepare` | `integrity_case.test_prepare` |
| `$check_test_tag` | `upgrade.test_check` | `integrity_test.test_check` |

> **注意**
> `upgrade.test_prepare`也会运行`IntegrityCase`测试，因此您只需使用此标签即可为`UpgradeCase`和`IntegrityCase`测试准备数据。

> **警告**
> 在将数据库发送到[upgrade.odoo.com](https://upgrade.odoo.com)进行**生产**升级之前，请**不要**运行`UpgradeCase`的任何`prepare`方法。这样做可能会导致升级被阻止并标记为失败。

### API文档

`class IntegrityCase(methodName='runTest')`

用于验证升级不变量的测试用例。

重写：

- `invariant`以返回表示要检查的不变量的JSON可序列化值。

`invariant`方法在升级前后都会被调用，并比较结果。如果存在任何差异，则测试失败。

> **示例**

```python
from odoo.upgrade.testing import IntegrityCase


class NoNewUsers(IntegrityCase):
    def invariant(self):
        return self.env["res.users"].search_count([])
```

`class UpgradeCase(methodName='runTest')`

用于验证升级流程的测试用例。

重写：

- `prepare`以设置数据，
- `check`以断言升级后的预期。

ORM可用于这些方法中以执行被测功能流程。`prepare`的返回值会被持久化并作为参数传递给`check`。它必须是JSON可序列化的。

> **注意**
> 由于`prepare`会注入或修改数据，因此此类测试**仅用于开发**。在开发升级脚本时使用它来测试升级脚本。**不要**为生产升级运行这些测试。要验证升级在生产中保留了重要不变量，请改用`IntegrityCase`测试。

> **示例**

```python
from odoo.upgrade.testing import UpgradeCase, change_version


class DeactivateBobUsers(UpgradeCase):

    def prepare(self):
        u = self.env["res.users"].create({"login": "bob", "name": "Bob"})
        return u.id  # will be passed to check

    def check(self, uid):  # uid is the value returned by prepare
        self.env.cr.execute(
            "SELECT * FROM res_users WHERE id=%s AND NOT active", [uid]
        )
        self.assertEqual(self.env.cr.rowcount, 1)
```

`change_version(version_str)`

用于指定测试相关版本的类装饰器。

使用`@change_version(version)`表示：

- 仅当当前Odoo版本在范围`[next_major_version-1, version)`内时，才会运行`test_prepare`。
- 仅当当前Odoo版本在范围`[version, next_major_version)`内时，才会运行`test_check`。

`next_major_version`是`version`之后的下一个主版本，例如对于`saas~17.2`，它为`18.0`。

> **注意**
> 如果升级在同一主版本内，请勿使用此装饰器。否则，测试将不会运行。

`parametrize(argvalues)`

参数化测试函数。

用于升级测试函数的装饰器，用于参数化并从其生成多个测试。新测试函数被注入到包含类中。灵感来自[parameterized](https://pypi.org/project/parameterized/)包。

> **示例**

```python
@parametrize([(1, 2), (2, 4), (-1, -2), (0, 0)])
def test_double(self, input, expected):
    self.assertEqual(input * 2, expected)
```
>
> 这将生成四个测试方法：`test_double__0`、`test_double__1`、`test_double__2`和`test_double__3`，每个方法具有不同的参数值。

- **参数** — **argvalues** ([*list*](https://docs.python.org/3/library/stdtypes.html#list)*(*[*tuple*](https://docs.python.org/3/library/stdtypes.html#tuple)*)*) – 每个测试用例的参数。每个元组将被解包并作为参数传递给测试函数。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/upgrades/upgrade_utils.html
