---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/user_interface/view_architectures.html
source_hash: sha256:640fdc3831f1fab8691045afe4d0f600580b955c5caccc3d1d34482a923cebda
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 视图架构

<a id="generic-architecture"></a>

## 通用架构

视图的架构由JavaScript框架解释的XML数据定义。

对于大多数视图，都有一个`*.rng`文件定义属性和可能的架构。某些视图不受此类文件约束，因为它们接受HTML内容，或出于性能原因。

> **注意**
> 当前上下文和用户访问权限可能会影响视图功能。

> **另见**
> [视图记录](./view_records.md)

<a id="python-expression"></a>

## Python表达式

在评估节点属性时，例如`readonly`修饰符，可以提供将在可访问以下变量的环境中执行的**Python表达式**：

- 当前视图中存在的所有字段的名称，包含当前记录的值，但在[列表视图](#reference-view-architectures-list-field)中的`column_invisible`除外；关系字段以ID列表形式给出；
- 当前记录的ID；
- `parent`：引用容器的记录；仅在[关系字段](https://www.odoo.com/documentation/19.0/applications/studio/fields.html#studio-fields-relational-fields)的子视图内部；
- `context (dict)`：当前视图的上下文；
- `uid (int)`：当前用户的ID；
- `today (str)`：`YYYY-MM-DD`格式的当前本地日期；
- `now (str)`：`YYYY-MM-DD hh:mm:ss`格式的当前本地日期时间。

> **示例**
> ```xml
<field name="field_a" readonly="True"/>
<field name="field_b" invisible="context.get('show_me') and field_a == 4"/>
```

> **示例**
> ```xml
<field name="field_a"/>
<field name="x2m">
    <!-- sub-view -->
    <form>
        <field name="field_b" invisible="parent.field_a"/>
    </form>
</field>
```

<a id="form"></a>

## 表单

表单视图用于显示单个记录的数据。它们由常规[HTML](https://en.wikipedia.org/wiki/HTML)以及额外的语义和结构组件组成。

表单视图的根元素是`form`。

```xml
<form>
    ...
</form>
```

### 根属性

可以向根元素`form`添加可选属性以自定义视图。

`string`

该视图标题。仅当打开没有名称且目标为`new`（打开对话框）的动作时才显示。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`create`

在视图上禁用／启用记录创建。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认值** — `True`

`edit`

在视图上禁用／启用记录编辑。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认值** — `True`

`duplicate`

通过**动作**下拉菜单在视图上禁用／启用记录复制。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认值** — `True`

`delete`

通过动作下拉菜单在视图上禁用／启用记录删除。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认值** — `True`

`js_class`

Web客户端将实例化的JavaScript组件的名称，用于替代表单视图。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`disable_autofocus`

禁用视图中第一个字段的自动聚焦。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认值** — `False`

### 语义组件

语义组件与Odoo系统关联并允许与其交互。

表单视图接受以下子语义组件：[字段](#reference-view-architectures-form-field)、[标签](#reference-view-architectures-form-label)、[按钮](#reference-view-architectures-form-button)、[消息栏小部件](#reference-view-architectures-form-chatter)和[附件预览小部件](#reference-view-architectures-form-attachment)。

占位符以全大写表示。

#### `field`：显示字段值

`field`元素渲染当前记录的单个字段（并可能允许编辑）。

支持在表单视图中多次使用同一字段，这些字段可以为`invisible`和`readonly`属性接收不同的值。这些字段可以具有相同的值，但可以不同地显示。然而，当存在多个字段且`required`属性具有不同值时，不保证其行为。

```xml
<form>
    <field name="FIELD_NAME"/>
</form>
```

`field`元素可以具有以下属性：

`name`

要渲染的字段的名称。

- **要求** — 必填
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`widget`

用于表示字段的小部件。所选小部件可以更改字段的渲染方式和／或编辑方式。它指的是注册到`fields`注册表的一个Javascript实现（一个Owl组件）。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`id`

节点ID。当视图中存在同一字段的多个实例时有用（请参阅[标签：显示字段标签](#reference-view-architectures-form-label)）。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — 字段名称

`string`

该字段的标签。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — 模型的字段的`string`属性

`help`

悬停在字段或其标签上时显示的工具提示。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`options`

该字段小部件（包括默认小部件）的配置选项，为求值为字典的Python表达式。

对于关系字段，可用以下选项：`no_create`、`no_quick_create`、`no_open`和`no_create_edit`。

> **示例**
> ```xml
<field name="tag_ids" widget="many2many_tags" options="{'color_field': 'FIELD_NAME', 'no_quick_create': True}"/>
```

- **要求** — 可选
- **类型** — [Python表达式](#reference-view-architectures-python-expression)
- **默认值** — `{}`

`readonly`

该字段可由用户修改（`False`）还是只读（`True`），为求值为布尔值的Python表达式。

> **示例**
> ```xml
<field name="fname_a" readonly="True"/>
<field name="fname_b" readonly="name_a in [fname_b, parent.fname_d]"/>
```

- **要求** — 可选
- **类型** — [Python表达式](#reference-view-architectures-python-expression)
- **默认值** — `False`

`required`

该字段可留空（`False`）还是必须设置（`True`），为求值为布尔值的Python表达式。

> **示例**
> ```xml
<field name="fname_a" required="True"/>
<field name="fname_b" required="fname_c != 3"/>
```

- **要求** — 可选
- **类型** — [Python表达式](#reference-view-architectures-python-expression)
- **默认值** — `False`

`invisible`

该元素可见（`False`）还是隐藏（`True`），为求值为布尔值的Python表达式。

> **注意**
> `invisible`属性有两种用途：
>
> - 易用性：根据内容，避免视图过载并使用户更易阅读。
> - 技术性：字段必须存在于视图中（不可见即可）才能在Python表达式中使用。

> **示例**
> ```xml
<field name="fname_b" invisible="fname_c != 3 and fname_a == parent.fname_d"/>
<group invisible="fname_c != 4">
    <field name="fname_c"/>
    <field name="fname_d"/>
<group>
```

- **要求** — 可选
- **类型** — [Python表达式](#reference-view-architectures-python-expression)
- **默认值** — `False`

`groups`

显示该元素的用户组的逗号分隔列表。不属于其中至少一个组的用户无法看到该元素。组可以用否定`!`运算符作为前缀以排除它们。

> **示例**
> ```xml
<field name="FIELD_NAME" groups="base.group_no_one,!base.group_multi_company"/>
```

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`domain`

在显示现有记录以供选择时应用的过滤器，为求值为[域](../backend/orm.md#reference-orm-domains)的Python表达式。

> **示例**
> ```xml
<field name="fname" domain="[('fname_a', '=', parent.fname_b)]"/>
```

- **要求** — 可选
- **类型** — [Python表达式](#reference-view-architectures-python-expression)
- **默认值** — `[]`
- **范围** — 关系字段

`context`

在获取可能值以及创建或搜索记录时使用的上下文，为求值为字典的Python表达式。

> **示例**
> ```xml
<field name="fname" context="{
    'TYPE_view_ref': 'ADDON.MODEL_view_TYPE',
    'group_by': 'FIELD_NAME',
    'default_FIELD_NAME': ANY,
    'search_default_FIELD_NAME': True,
    'OTHER_BUSINESS_KEY': ANY,
  }"/>
```

- **要求** — 可选
- **类型** — [Python表达式](#reference-view-architectures-python-expression)
- **默认值** — `{}`
- **范围** — 关系字段

`nolabel`

字段标签是否应隐藏。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认值** — `False`
- **范围** — 作为`group`元素的直接子级的字段

`placeholder`

在*空*字段上显示的帮助信息。它可以在复杂表单中替代字段标签。然而，它*不应*是数据示例，因为用户可能会将占位符文本与已填写的字段混淆。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`mode`

用于该字段关联记录的显示模式（视图类型）的逗号分隔列表。允许的模式有：`list`、`form`、`kanban`和`graph`。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `list`
- **范围** — [`One2many`](../backend/orm.md#odoo.fields.One2many)和[`Many2many`](../backend/orm.md#odoo.fields.Many2many)字段

`class`

要在生成的元素上设置的[HTML类](https://en.wikipedia.org/wiki/HTML_attribute)。

样式使用[Bootstrap](https://getbootstrap.com)框架和[UI图标](./icons.md#reference-user-interface-ui-icons)。常见的Odoo类包括：

- `oe_inline`：防止字段后通常的换行，并限制其跨度；
- `oe_left`、`oe_right`：将元素[浮动](https://developer.mozilla.org/en-US/docs/Web/CSS/float)到相应方向；
- `oe_read_only`、`oe_edit_only`：仅在相应的表单模式下显示该元素；
- `oe_avatar`：对于图像字段，将图像显示为“头像”（最大90x90正方形）；
- `oe_stat_button`：定义特定渲染以动态显示信息，同时可点击以触发动作。

> **示例**
> ```xml
<field name="fname" class="oe_inline oe_left oe_avatar"/>
```

> **示例**
> ```xml
<button type="object" name="ACTION" class="oe_stat_button" icon="FONT_AWESOME" help="HELP">
   <div class="o_field_widget o_stat_info">
      <span class="o_stat_value"><FIELD/></span>
      <span class="o_stat_text">TEXT</span>
   </div>
</button>
```

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`filename`

提供文件名称的相关字段的名称。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`
- **范围** — [`Binary`](../backend/orm.md#odoo.fields.Binary)字段

`password`

该字段是否存储密码，因此不应显示其数据。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认值** — `False`
- **范围** — [`Char`](../backend/orm.md#odoo.fields.Char)字段

`kanban_view_ref`

在移动环境中选择记录时应使用的特定看板[视图记录](./view_records.md)的XMLID。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`
- **范围** — 关系字段

`default_focus`

视图打开时该字段是否聚焦。它只能应用于视图的一个字段。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认值** — `False`

> **注意**
> [关系字段](https://www.odoo.com/documentation/19.0/applications/studio/fields.html#studio-fields-relational-fields)节点可以包含特定子视图。
>
> > **示例**
> > ```xml
<field name="children_ids">
   <list>
      <field name="name"/>
   </list>
   <form>
      <field name="id"/>
      <field name="name"/>
   </form>
</field>
```

#### `label`：显示字段标签

当[字段](#reference-view-architectures-form-field)组件未直接放置在[组](#reference-view-architectures-form-group)内部，或其`nolabel`属性已设置时，字段的标签不会与其值一起自动显示。`label`组件是显示字段标签的手动替代方案。

```xml
<form>
    <div class="col col-md-auto">
        <label for="FIELD_NAME" string="LABEL"/>
        <div>
            <field name="FIELD_NAME" class="oe_inline"/>
        </div>
    </div>
</form>
```

`label`元素可以具有以下属性：

`for`

对与标签关联的字段的引用。它可以是字段的名称，或其ID（在[字段](#reference-view-architectures-form-field)上设置的`id`属性）。

当视图中存在同一字段的多个实例，且存在多个与这些字段节点关联的`label`组件时，这些标签必须具有唯一的`for`属性；在这种情况下，引用相应字段节点的`id`属性。

- **要求** — 必填
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`string`

要显示的标签。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — 来自模型上字段定义的字段标签

`class`

要在生成的元素上设置的[HTML类](https://en.wikipedia.org/wiki/HTML_attribute)。

样式使用[Bootstrap](https://getbootstrap.com)框架和[UI图标](./icons.md#reference-user-interface-ui-icons)。常见的Odoo类包括：

- `oe_inline`：防止字段后通常的换行，并限制其跨度；
- `oe_left`、`oe_right`：将元素[浮动](https://developer.mozilla.org/en-US/docs/Web/CSS/float)到相应方向；
- `oe_read_only`、`oe_edit_only`：仅在相应的表单模式下显示该元素；
- `oe_avatar`：对于图像字段，将图像显示为“头像”（最大90x90正方形）；
- `oe_stat_button`：定义特定渲染以动态显示信息，同时可点击以触发动作。

> **示例**
> ```xml
<field name="fname" class="oe_inline oe_left oe_avatar"/>
```

> **示例**
> ```xml
<button type="object" name="ACTION" class="oe_stat_button" icon="FONT_AWESOME" help="HELP">
   <div class="o_field_widget o_stat_info">
      <span class="o_stat_value"><FIELD/></span>
      <span class="o_stat_text">TEXT</span>
   </div>
</button>
```

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`invisible`

该元素可见（`False`）还是隐藏（`True`），为求值为布尔值的Python表达式。

> **注意**
> `invisible`属性有两种用途：
>
> - 易用性：根据内容，避免视图过载并使用户更易阅读。
> - 技术性：字段必须存在于视图中（不可见即可）才能在Python表达式中使用。

> **示例**
> ```xml
<field name="fname_b" invisible="fname_c != 3 and fname_a == parent.fname_d"/>
<group invisible="fname_c != 4">
    <field name="fname_c"/>
    <field name="fname_d"/>
<group>
```

- **要求** — 可选
- **类型** — [Python表达式](#reference-view-architectures-python-expression)
- **默认值** — `False`

#### `button`：显示动作按钮

```xml
<form>
    <button type="object" name="ACTION" string="LABEL"/>
    <button type="object" name="ACTION" icon="FONT_AWESOME"/>
</form>
```

`button`元素可以具有以下属性：

`type`

指示按钮行为方式的按钮类型。它可以有两个不同的值：

`object`

在视图的模型上调用方法。按钮的`name`是使用当前记录ID和当前`context`调用的方法。

`action`

加载并执行`ir.actions`动作记录。按钮的`name`是要加载的动作的XMLID。`context`使用视图的模型（作为`active_model`）和当前记录（作为`active_id`）进行扩展。

> **示例**
> ```xml
<button type="object" name="action_create_new" string="Create document"/>
<button type="action" name="addon.action_create_view" string="Create and Edit"/>
```

- **要求** — 如果未设置`special`属性，则为必填
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`name`

如果`type`为`object`，则为要调用的方法。如果`type`为`action`，则为要加载的动作的[XMLID](../../glossary.md#term-external-identifier)，可以是原始格式，也可以是`%(XMLID)d`格式。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`string`

如果没有`icon`，则为按钮的文本，否则为图标的`alt`文本。

> **示例**
> ```xml
<button type="object" name="action_create_new" string="Create document"/>
```

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`icon`

用于显示按钮的图标。有关参考列表，请参阅[图标](./icons.md#reference-user-interface-ui-icons)。

> **示例**
> ```xml
<button type="object" name="remove" icon="fa-trash"/>
```

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`help`

当鼠标光标悬停时显示的工具提示消息。

> **示例**
> ```xml
<button type="object" name="remove" icon="fa-trash" help="Revoke"/>
```

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`context`

执行按钮调用时合并到视图上下文中的上下文，作为求值为字典的Python表达式。

> **示例**
> ```xml
<button name="button_confirm" type="object" context="{'BUSINESS_KEY': ANY}" string="LABEL"/>
```

- **要求** — 可选
- **类型** — [Python表达式](#reference-view-architectures-python-expression)
- **默认值** — `{}`

`groups`

显示该元素的用户组的逗号分隔列表。不属于其中至少一个组的用户无法看到该元素。组可以用否定`!`运算符作为前缀以排除它们。

> **示例**
> ```xml
<field name="FIELD_NAME" groups="base.group_no_one,!base.group_multi_company"/>
```

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`invisible`

该元素是可见（`False`）还是隐藏（`True`），作为求值为布尔值的Python表达式。

> **注意**
> `invisible`属性有两种用途：
>
> - 易用性：根据内容，避免视图过载，并使用户更易于阅读。
> - 技术性：视图中必须存在字段（不可见即可）才能在Python表达式中使用。

> **示例**
> ```xml
<field name="fname_b" invisible="fname_c != 3 and fname_a == parent.fname_d"/>
<group invisible="fname_c != 4">
    <field name="fname_c"/>
    <field name="fname_d"/>
<group>
```

- **要求** — 可选
- **类型** — [Python表达式](#reference-view-architectures-python-expression)
- **默认值** — `False`

`class`

要在生成的元素上设置的[HTML类](https://en.wikipedia.org/wiki/HTML_attribute)。

样式使用[Bootstrap](https://getbootstrap.com)框架和[界面图标](./icons.md#reference-user-interface-ui-icons)。常见的Odoo类包括：

- `oe_inline`：防止字段后通常的换行，并限制其跨度；
- `oe_left`、`oe_right`：将元素[浮动](https://developer.mozilla.org/en-US/docs/Web/CSS/float)到相应方向；
- `oe_read_only`、`oe_edit_only`：仅在相应的表单模式下显示该元素；
- `oe_avatar`：对于图片字段，将图片显示为“头像”（最大90x90正方形）；
- `oe_stat_button`：定义特定渲染，以便动态显示信息，同时可点击以指向某个动作。

> **示例**
> ```xml
<field name="fname" class="oe_inline oe_left oe_avatar"/>
```

> **示例**
> ```xml
<button type="object" name="ACTION" class="oe_stat_button" icon="FONT_AWESOME" help="HELP">
   <div class="o_field_widget o_stat_info">
      <span class="o_stat_value"><FIELD/></span>
      <span class="o_stat_text">TEXT</span>
   </div>
</button>
```

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`special`

对于在对话框中打开的表单视图，按钮的行为。它可以有两个不同的值：

`save`

保存记录并关闭对话框。

`cancel`

关闭对话框而不保存。

> **示例**
> ```xml
<button special="cancel" icon="fa-trash"/>
```

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`confirm`

在执行按钮的动作之前要显示（并由用户确认）的确认消息。

> **示例**
> ```xml
<button name="action_destroye_gate" string="Send the goa'uld" type="object" confirm="Do you confirm the action?"/>
```

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`data-hotkey`

绑定到按钮的热键（[键盘快捷键](https://en.wikipedia.org/wiki/Keyboard_shortcut)，类似于[accesskey](https://www.w3.org/TR/html5/editing.html#the-accesskey-attribute)）。当`alt`键与所选字符一起按下时启用，或者当值以`shift+`为前缀时，当`shift`键与所选字符一起按下时启用。

> **示例**
> ```xml
<button type="object" name="action_confirm" string="Confirm" data-hotkey="c"/>
<button type="object" name="action_tear" string="Tear the sheet" data-hotkey="shift+k"/>
```

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

#### 消息栏微件

[消息栏微件](../backend/mixins.md#reference-mixins-mail-chatter)是一种沟通和日志工具，允许直接从记录（任务、订单、发票、活动、备注……）向同事和客户发送电子邮件。

当模型继承`mail.thread`混合时，使用`chatter`元素添加它。

> **示例**
> ```xml
<form>
    <sheet>
        ...
    </sheet>
    <chatter/>
</form>
```

#### 附件预览微件

附件预览微件通过具有`o_attachment_preview`类的*空*`div`元素添加。

> **示例**
> ```xml
<form>
    <sheet>
        ...
    </sheet>
    <div class="o_attachment_preview"/>
<form>
```

### 结构组件

结构组件提供结构或“视觉”功能，逻辑很少。它们在表单视图中用作元素或元素集。

表单视图接受以下子结构组件：[分组](#reference-view-architectures-form-group)、[工作表](#reference-view-architectures-form-sheet)、[笔记本](#reference-view-architectures-form-notebook)、[笔记本](#reference-view-architectures-form-notebook)、[换行](#reference-view-architectures-form-newline)、[分隔符](#reference-view-architectures-form-separator)、[页眉](#reference-view-architectures-form-header)、[页脚](#reference-view-architectures-form-footer)、[按钮容器](#reference-view-architectures-form-button-container)和[标题容器](#reference-view-architectures-form-title-container)。

占位符以全大写表示。

#### `group`：定义列布局

`group`元素用于定义表单中的列布局。默认情况下，分组定义2列，分组的大多数直接子元素占单列。

作为分组直接子元素的[字段](#reference-view-architectures-form-field)元素默认显示`label`，标签和字段本身的`colspan`各为`1`。

子元素水平布局（它们在换行前尝试填充下一列）。

```xml
 <form>
     <group>
         ...
     </group>
</form>
```

`group`元素可以具有以下属性：

`string`

为分组显示的标题。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`col`

`group`中的列数。

- **要求** — 可选
- **类型** — [int](https://docs.python.org/3/library/functions.html#int)
- **默认值** — `2`

`colspan`

子元素占用的列数。

- **要求** — 可选
- **类型** — [int](https://docs.python.org/3/library/functions.html#int)
- **默认值** — `1`

`invisible`

该元素是可见（`False`）还是隐藏（`True`），作为求值为布尔值的Python表达式。

> **注意**
> `invisible`属性有两种用途：
>
> - 易用性：根据内容，避免视图过载，并使用户更易于阅读。
> - 技术性：视图中必须存在字段（不可见即可）才能在Python表达式中使用。

> **示例**
> ```xml
<field name="fname_b" invisible="fname_c != 3 and fname_a == parent.fname_d"/>
<group invisible="fname_c != 4">
    <field name="fname_c"/>
    <field name="fname_d"/>
<group>
```

- **要求** — 可选
- **类型** — [Python表达式](#reference-view-architectures-python-expression)
- **默认值** — `False`

| ![../../../_images/form_group.svg](https://www.odoo.com/documentation/19.0/_images/form_group.svg) |
|---|
| ```xml
<group>
    <field name="a" string="custom"/>
    <field name="b"/>
</group>
<group string="title 1">
    <group string="title 2">
        <field name="c"/>
        <field name="d"/>
    </group>
    <group>
        <field name="e"/>
        <field name="f"/>
        <field name="g"/>
    </group>
</group>
<group col="12">
    <group colspan="8">
        <field name="h"/>
    </group>
    <group colspan="4">
        <field name="i"/>
    </group>
</group>
``` |

#### `sheet`：使布局响应式

`sheet`元素可用作[表单](#reference-view-architectures-form)根元素的直接子元素，以实现更窄且响应性更强的表单布局（居中页面、边距……）。它通常包含[分组](#reference-view-architectures-form-group)元素。

```xml
<form>
    <sheet>
        ...
    </sheet>
</form>
```

#### `notebook`和`page`：添加选项卡式分区

`notebook`元素定义选项卡式分区。每个选项卡通过`page`子元素定义。

`notebook`元素不应放置在`group`元素内。

```xml
<form>
    <notebook>
        <page string="LABEL">
            ...
        </page>
    </notebook>
</form>
```

`page`元素可以具有以下属性：

`string`

选项卡的标题。

- **要求** — 可选
- **类型** — `str`
- **默认值** — `''`

`invisible`

该元素是可见（`False`）还是隐藏（`True`），作为求值为布尔值的Python表达式。

> **注意**
> `invisible`属性有两种用途：
>
> - 易用性：根据内容，避免视图过载，并使用户更易于阅读。
> - 技术性：视图中必须存在字段（不可见即可）才能在Python表达式中使用。

> **示例**
> ```xml
<field name="fname_b" invisible="fname_c != 3 and fname_a == parent.fname_d"/>
<group invisible="fname_c != 4">
    <field name="fname_c"/>
    <field name="fname_d"/>
<group>
```

- **要求** — 可选
- **类型** — [Python表达式](#reference-view-architectures-python-expression)
- **默认值** — `False`

| ![../../../_images/form_notebook.svg](https://www.odoo.com/documentation/19.0/_images/form_notebook.svg) |
|---|
| ```xml
<form>
    <notebook>
        <page string="Page1">
            ...
        </page>
        <page string="Page2">
            ...
        </page>
    </notebook>
</form>
``` |

#### `newline`：开始新的分组行

`newline`元素在[分组](#reference-view-architectures-form-group)元素内使用，用于提前结束当前行并立即切换到新行，而无需事先填充任何剩余列。

```xml
<form>
    <group>
        ...
        <newline/>
        ...
    </group>
</form>
```

| ![../../../_images/form_newline.svg](https://www.odoo.com/documentation/19.0/_images/form_newline.svg) |
|---|
| ```xml
<form>
    <group string="Title 1">
        <group string="Title 1.1">...</group>
        <newline/>
        <group string="Title 1.2">...</group>
        <group string="Title 1.3">...</group>
    </group>
</form>
``` |

#### `separator`：添加水平间距

`separator`元素在分组内的元素之间添加垂直间距。

```xml
<form>
    ...
    <separator/>
    ...
</form>
```

`<separator>`元素可以具有以下属性：

`string`

作为分节标题的标题。

- **要求** — 可选
- **类型** — `str`
- **默认值** — `''`

| ![../../../_images/form_separator.svg](https://www.odoo.com/documentation/19.0/_images/form_separator.svg) |
|---|
| ```xml
<form>
    <group>
        <FIELD/>
        <separator string="Title 1"/>
        <FIELD/>
        <group>
            <FIELD/>
            <separator string="Title 2"/>
            <FIELD/>
        </group>
        <group>
            <FIELD/>
            <FIELD/>
        </group>
    </group>
</form>
``` |

`separator`元素可用于在同一内部`group`元素内的元素之间实现视觉分隔，同时保持它们水平对齐。

#### `header`：显示工作流按钮和状态

`header`元素与[工作表](#reference-view-architectures-form-sheet)元素结合，在工作表本身上方提供全宽位置，通常用于显示工作流[按钮](#reference-view-architectures-form-button)元素和呈现为状态微件的[字段](#reference-view-architectures-form-field)元素。

```xml
<form>
    <header>
        <BUTTONS/>
    </header>
    <sheet>
        ...
    </sheet>
</form>
```

> **示例**
> ```xml
<header>
    <button string="Reset" type="object" name="set_draft" invisible="state != 'done'"/>
    <field name="state" widget="statusbar" statusbar_visible="draft,posted" options="{'clickable': 1}"/>
</header>
```

#### `footer`：显示对话框按钮

`footer`元素用于在对话框末尾显示[按钮](#reference-view-architectures-form-button)元素。

```xml
<form>
    <sheet>
        ...
    </sheet>
    <footer>
        <BUTTONS/>
    </footer>
</form>
```

> **示例**
> ```xml
<footer>
    <button string="Save" special="save"/>
    <button string="Feature action" type="object" name="my_action" class="btn-primary"/>
    <button string="Discard" special="cancel"/>
</footer>
```

如果未指定`footer`元素，视图的标准按钮（如保存或放弃）将默认存在。也可以通过使用`replace`属性来避免替换表单或x2many对话框中的标准按钮。如果未指定，此属性默认为`True`，但将其设置为`False`（或0）将使指定的`footer`添加到默认按钮旁边，而不是替换它们。

> **示例**
> ```xml
<footer replace="0">
    <button string="Custom added action" type="object" name="my_action" class="btn-primary"/>
</footer>
```

#### 按钮容器

可以使用具有`button_box`类的`div`元素创建[按钮](#reference-view-architectures-form-button)元素容器。

```xml
<form>
    <div name="button_box">
        <BUTTONS/>
    </div>
<form>
```

| ![../../../_images/form_button_box.svg](https://www.odoo.com/documentation/19.0/_images/form_button_box.svg) |
|---|
| ```xml
<form>
    <div name="button_box">
        <button type="edit" name="edit" icon="fa-edit" string="Button1"/>
        <button type="object" name="my_action" icon="fa-dollar">
            <field name="total_inv" widget="statinfo" string="Invoices"/>
        </button>
    </div>
<form>
``` |

#### 标题容器

可以使用具有`oe_title`类的`div`元素创建标题[字段](#reference-view-architectures-form-field)元素容器。

```xml
<form>
    <sheet>
        <div class="oe_title">
            <h1><FIELD/></h1>
        </div>
    </sheet>
<form>
```

<a id="settings"></a>

## 设置

设置视图是[表单](#reference-view-architectures-form)视图的定制。它们用于在集中位置显示设置。它们与通用表单视图的不同之处在于它们具有搜索栏和侧边栏。

> **示例**
> ```xml
<app string="CRM" name="crm">
    <setting type="header" string="Foo">
        <field name="foo" title="Foo?."/>
        <button name="nameAction" type="object" string="Button"/>
    </setting>
    <block title="Title of group Bar">
        <setting help="this is bar" documentation="/applications/technical/web/settings/this_is_a_test.html">
            <field name="bar"/>
        </setting>
        <setting string="This is Big BAR" company_specific="1">
            <field name="bar"/>
        </setting>
    </block>
    <block title="Title of group Foo">
        <setting string="Personalize setting" help="this is full personalize setting">
            <div>This is a different setting</div>
        </setting>
    </block>
</app>
```

### 组件

设置视图接受[表单](#reference-view-architectures-form)视图的[字段](#reference-view-architectures-form-field)、[标签](#reference-view-architectures-form-label)和[按钮](#reference-view-architectures-form-button)元素，以及三个额外的子元素：[应用](#reference-view-architectures-settings-app)、[区块](#reference-view-architectures-settings-block)和[设置](#reference-view-architectures-settings-setting)。

占位符以全大写表示。

#### `app`：声明应用

`app`元素用于在设置视图上声明应用。它在视图的侧边栏上创建带有应用徽标的条目。它在搜索时还充当分隔符。

```xml
<form>
    <app string="NAME" name="TECHNICAL_NAME">
    ...
    </app>
</form>
```

`app`元素可以具有以下属性：

`string`

应用的名称。

- **要求** — 必填
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`name`

应用的技术名称（模块的名称）。

- **要求** — 必填
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`logo`

徽标的[相对路径](https://en.wikipedia.org/wiki/URL)。

- **要求** — 可选
- **类型** — [路径](https://en.wikipedia.org/wiki/Path_(computing))
- **默认值** — 使用`name`属性计算的路径：`/name/static/description/icon.png`

`groups`

显示该元素的用户组的逗号分隔列表。不属于其中至少一个组的用户无法看到该元素。组可以用否定`!`运算符作为前缀以排除它们。

> **示例**
> ```xml
<field name="FIELD_NAME" groups="base.group_no_one,!base.group_multi_company"/>
```

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`invisible`

该元素是可见（`False`）还是隐藏（`True`），作为求值为布尔值的Python表达式。

> **注意**
> `invisible`属性有两种用途：
>
> - 易用性：根据内容，避免视图过载，并使用户更易于阅读。
> - 技术性：视图中必须存在字段（不可见即可）才能在Python表达式中使用。

> **示例**
> ```xml
<field name="fname_b" invisible="fname_c != 3 and fname_a == parent.fname_d"/>
<group invisible="fname_c != 4">
    <field name="fname_c"/>
    <field name="fname_d"/>
<group>
```

- **要求** — 可选
- **类型** — [Python表达式](#reference-view-architectures-python-expression)
- **默认值** — `False`

#### `block`：声明一组设置

`block`元素用于声明一组设置。该组可以具有标题和描述。

```xml
 <form>
     <app string="NAME" name="TECHNICAL_NAME">
         ...
         <block title="TITLE">
             ...
         </block>
         ...
     </app>
</form>
```

`block`元素可以具有以下属性：

`title`

设置区块的标题。可以搜索其值。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`help`

设置区块的描述。可以搜索其值。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`groups`

显示该元素的用户组逗号分隔列表。不属于其中至少一个组的用户无法看到该元素。组可以带有否定`!`运算符前缀以排除它们。

> **示例**
> ```xml
<field name="FIELD_NAME" groups="base.group_no_one,!base.group_multi_company"/>
```

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`invisible`

作为求值为布尔值的Python表达式，元素可见（`False`）还是隐藏（`True`）。

> **注意**
> `invisible`属性有两种用途：
>
> - 易用性：为避免视图过载，并根据内容使用户更易于阅读。
> - 技术性：视图中必须存在字段（不可见即足够），才能在Python表达式中使用。

> **示例**
> ```xml
<field name="fname_b" invisible="fname_c != 3 and fname_a == parent.fname_d"/>
<group invisible="fname_c != 4">
    <field name="fname_c"/>
    <field name="fname_d"/>
<group>
```

- **要求** — 可选
- **类型** — [Python表达式](#reference-view-architectures-python-expression)
- **默认值** — `False`

#### `setting`：声明设置

`setting`元素用于声明设置本身。

设置中的第一个[字段](#reference-view-architectures-form-field)元素用作主字段。如果它是布尔字段，则放置在左侧面板，否则放置在右侧面板顶部。如果未定义`string`属性，该字段还用于创建设置标签。

`setting`元素还可以包含其他元素（例如HTML）。所有这些元素都在右侧面板中呈现。

```xml
<form>
    <app string="NAME" name="TECHNICAL_NAME">
        <block title="TITLE">
            ...
            <setting string="SETTING_NAME">
                ...
                <field name="FIELD_NAME"/>
                ...
            </setting>
            ...
        </block>
    </app>
</form>
```

`<setting>`元素可以具有以下属性：

`type`

默认情况下，设置在视觉上分为两个面板（左侧和右侧），用于编辑给定的[字段](#reference-view-architectures-form-field)。通过定义`type="header"`，将呈现一种特殊设置。此设置用于修改其他设置的作用域。例如，在网站应用中，此设置用于指示其他设置适用于哪个网站。标头设置在视觉上显示为屏幕顶部的横幅。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`string`

用作设置标签的文本。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — 第一个字段的标签

`title`

用作工具提示的文本。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`help`

设置的描述。此文本显示在设置标签正下方（带有类`text-muted`）。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`company_dependent`

设置是否为公司特定设置。如果设置，则在设置标签旁边显示图标。

它仅接受值`'1'`。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`documentation`

到设置文档的[路径](https://en.wikipedia.org/wiki/Path_(computing))。如果设置，则在设置标签旁边显示可点击图标。该路径可以是绝对路径或[相对路径](https://en.wikipedia.org/wiki/URL)。在后一种情况下，它相对于`https://www.odoo.com/documentation/<version>`。

- **要求** — 可选
- **类型** — `path_`
- **默认值** — `''`

`groups`

显示该元素的用户组逗号分隔列表。不属于其中至少一个组的用户无法看到该元素。组可以带有否定`!`运算符前缀以排除它们。

> **示例**
> ```xml
<field name="FIELD_NAME" groups="base.group_no_one,!base.group_multi_company"/>
```

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`invisible`

作为求值为布尔值的Python表达式，元素可见（`False`）还是隐藏（`True`）。

> **注意**
> `invisible`属性有两种用途：
>
> - 易用性：为避免视图过载，并根据内容使用户更易于阅读。
> - 技术性：视图中必须存在字段（不可见即足够），才能在Python表达式中使用。

> **示例**
> ```xml
<field name="fname_b" invisible="fname_c != 3 and fname_a == parent.fname_d"/>
<group invisible="fname_c != 4">
    <field name="fname_c"/>
    <field name="fname_d"/>
<group>
```

- **要求** — 可选
- **类型** — [Python表达式](#reference-view-architectures-python-expression)
- **默认值** — `False`

<a id="list"></a>

## 列表视图

列表视图的根元素是`list`（以前的名称是`tree`）。

| ![../../../_images/list.svg](https://www.odoo.com/documentation/19.0/_images/list.svg) |
|---|
| ```xml
<list>
    ...
</list>
``` |

### 根属性

可以向根元素`list`添加可选属性以自定义视图。

`string`

视图标题。仅当打开没有名称且目标为`new`（打开对话框）的动作时才显示。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`create`

禁用/启用视图上的记录创建。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认值** — `True`

`edit`

禁用/启用视图上的记录编辑。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认值** — `True`

`delete`

通过动作下拉菜单禁用/启用视图上的记录删除。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认值** — `True`

`import`

禁用/启用视图上从数据导入记录。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认值** — `True`

`export_xlsx`

禁用/启用视图上导出记录到数据。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认值** — `True`

`editable`

使视图的记录可就地编辑，并允许从列表的一行创建新记录。它可以有两个不同的值：

`top`

从列表顶部创建新记录。

`bottom`

从列表底部创建新记录。

内联[表单](#reference-view-architectures-form)视图的架构源自列表视图。因此，表单视图字段和按钮上有效的大多数属性可被列表视图接受，尽管如果列表视图不可编辑，它们可能没有任何意义。

> **重要**
> 如果`edit`属性设置为`False`，则禁用此行为。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`multi_edit`

激活多重编辑功能，该功能允许一次将多个记录的字段更新为相同的值。

它仅接受值`'1'`。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`open_form_view`

在每行末尾显示一个按钮，以在表单视图中打开记录。

如果视图不可编辑，则无效。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认值** — `False`

`default_group_by`

如果未通过动作或当前[搜索视图](#reference-view-architectures-search)指定分组，则默认应对记录进行分组的字段名称。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`default_order`

以逗号分隔的字段名称列表，它覆盖通过[`_order`](../backend/orm.md#odoo.models.BaseModel._order)属性在模型上定义的排序。

要反转字段的排序顺序，请在其后附加`desc`，以空格分隔。

> **示例**
> ```xml
<list default_order="sequence,name desc">
    ...
</list>
```

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`decoration-<style>`

应应用于匹配记录行的样式，作为求值为布尔值的Python表达式。

`<style>`必须替换为`bf`（粗体）、`it`（斜体）、`info`、`warning`、`danger`、`muted`、`primary`和`success`之一。

> **示例**
> ```xml
<list decoration-danger="field_qty &gt; field_limit">
    ...
</list>
```

- **要求** — 可选
- **类型** — [Python表达式](#reference-view-architectures-python-expression)
- **默认值** — `False`

`limit`

页面的默认大小。它必须为严格正数。

- **要求** — 可选
- **类型** — [int](https://docs.python.org/3/library/functions.html#int)
- **默认值** — 列表视图为`80`，表单视图中的X2many列表为`40`

`groups_limit`

列表视图分组时页面上组的默认数量。它必须为严格正数。

- **要求** — 可选
- **类型** — [int](https://docs.python.org/3/library/functions.html#int)
- **默认值** — 列表视图为`80`，表单视图中的X2many列表为`40`

`expand`

列表视图分组时是否默认打开第一级分组。

> **警告**
> 根据组的数量，它可能会很慢。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认值** — `False`

`sample`

如果当前模型没有找到记录，视图是否应填充一组示例记录。

这些虚假记录对某些字段名称/模型具有启发式规则。例如，模型`res.users`上的字段`display_name`将填充示例人名，而`email`字段将采用`firstname.lastname@sample.demo`形式。

用户无法与这些数据交互，一旦执行动作（创建记录、添加列等），它们将被丢弃。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认值** — `False`

### 组件

列表视图接受以下子元素：[字段](#reference-view-architectures-list-field)、[按钮](#reference-view-architectures-list-button)、[分组](#reference-view-architectures-list-groupby)、[标头](#reference-view-architectures-list-header)、[control和create](#reference-view-architectures-list-control)。

占位符以全大写表示。

#### `field`：显示字段值

`field`元素将所有当前记录的单个字段呈现为一列（并可能允许编辑）。

在列表视图中多次使用同一字段不受支持

```xml
<list>
    <field name="FIELD_NAME"/>
</list>
```

`field`元素可以具有以下属性：

`name`

要呈现的字段名称。

- **要求** — 必填
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`widget`

用于表示字段的微件。所选微件可以更改字段的呈现方式和/或编辑方式。它指的是注册到`fields`注册表的Javascript实现（Owl组件）。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`string`

字段的标签。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — 模型的字段的`string`属性

`optional`

使字段的可见性为可选。可以通过视图标头上的按钮隐藏或显示字段列。

它可以有两个不同的值：

`show`

该字段默认显示。

`hide`

该字段默认隐藏。

> **示例**
> ```xml
<field name="fname_a" optional="show"/>
<field name="fname_b" optional="hide"/>
```

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`readonly`

作为求值为布尔值的Python表达式，用户是否可以修改字段（`False`）或字段为只读（`True`）。

> **示例**
> ```xml
<field name="fname_a" readonly="True"/>
<field name="fname_b" readonly="name_a in [fname_b, parent.fname_d]"/>
```

- **要求** — 可选
- **类型** — [Python表达式](#reference-view-architectures-python-expression)
- **默认值** — `False`

`required`

作为求值为布尔值的Python表达式，字段是否可以留空（`False`）或必须设置（`True`）。

> **示例**
> ```xml
<field name="fname_a" required="True"/>
<field name="fname_b" required="fname_c != 3"/>
```

- **要求** — 可选
- **类型** — [Python表达式](#reference-view-architectures-python-expression)
- **默认值** — `False`

`invisible`

作为求值为布尔值的Python表达式，元素可见（`False`）还是隐藏（`True`）。

> **注意**
> `invisible`属性有两种用途：
>
> - 易用性：为避免视图过载，并根据内容使用户更易于阅读。
> - 技术性：视图中必须存在字段（不可见即足够），才能在Python表达式中使用。

> **示例**
> ```xml
<field name="fname_b" invisible="fname_c != 3 and fname_a == parent.fname_d"/>
<group invisible="fname_c != 4">
    <field name="fname_c"/>
    <field name="fname_d"/>
<group>
```

- **要求** — 可选
- **类型** — [Python表达式](#reference-view-architectures-python-expression)
- **默认值** — `False`

`column_invisible`

作为求值为布尔值的Python表达式，列可见（`False`）还是隐藏（`True`）。

与`invisible`不同，它影响整个列，并且在没有子树值的情况下进行评估。

> **示例**
> ```xml
<field name="product_is_late" column_invisible="parent.has_late_products == False"/>
<button type="object" name="action_confirm" column_invisible="context.get('hide_confirm')"/>
```

- **要求** — 可选
- **类型** — [Python表达式](#reference-view-architectures-python-expression)
- **默认值** — `False`

`groups`

显示该元素的用户组逗号分隔列表。不属于其中至少一个组的用户无法看到该元素。组可以带有否定`!`运算符前缀以排除它们。

> **示例**
> ```xml
<field name="FIELD_NAME" groups="base.group_no_one,!base.group_multi_company"/>
```

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`decoration-<style>`

应应用于匹配记录字段的样式，作为求值为布尔值的Python表达式。

`<style>`必须替换为`bf`（粗体）、`it`（斜体）、`info`、`warning`、`danger`、`muted`、`primary`和`success`之一。

> **示例**
> ```xml
<field name="name" decoration-bf="1"/>
<field name="quantity" decoration-info="state == 'draft'"/>
```

- **要求** — 可选
- **类型** — [Python表达式](#reference-view-architectures-python-expression)
- **默认值** — `False`

`sum, avg`

在列底部显示的聚合。聚合仅对当前显示的记录计算。聚合操作必须与相应字段的`aggregator`匹配。

> **示例**
> ```xml
<field name="sent" sum="Total" />
<field name="clicks_ratio" avg="Average"/>
```

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`width`

列表视图始终尝试优化列之间的可用空间。对于某些字段类型，这是通过根据字段类型强制宽度来完成的。例如，我们确切知道显示日期所需的像素数，因此可以确保日期字段的列不会占用超过严格必要的空间，从而将额外空间留给其他列。然而，框架无法猜测每种字段类型的合适宽度。例如，char字段可用于编码大值或3字母国家代码。在后一种情况下，可以直接在架构中设置宽度（例如`width="40px"`）。它表示呈现单元格内值所需的宽度（始终以像素为单位）。列的宽度将是给定值与单元格左右内边距之和。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`nolabel`

字段的列标头是否应保持为空。如果设置，该列将不可排序。

它仅接受值`'1'`。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

> **注意**
> 当列表视图分组时，数字字段会聚合，并为每个分组显示。此外，如果分组中的记录太多，分组行右侧会出现分页器。因此，当列表视图处于可分组的情况下，在最后一列放置数字字段是不好的做法。然而，这对表单视图中的X2many字段不构成问题，因为它们不能分组。

| ![../../../_images/list_field.svg](https://www.odoo.com/documentation/19.0/_images/list_field.svg) |
|---|
| ```xml
<list>
    <field name="name" string="My Custom Name"/>
    <field name="amount" sum="Total"/>
    <field name="currency_id"/>
    <field name="tax_id"/>
</list>
``` |

#### `button`：显示动作按钮

```xml
<list>
    <button type="object" name="ACTION" string="LABEL"/>
    <button type="object" name="ACTION" icon="FONT_AWESOME"/>
</list>
```

`button`元素可以具有以下属性：

`type`

指示按钮行为方式的按钮类型。它可以具有两个不同的值：

`object`

在视图的模型上调用方法。按钮的`name`是使用当前记录ID和当前`context`调用的方法。

`action`

加载并执行`ir.actions`动作记录。按钮的`name`是要加载的动作的XMLID。`context`通过视图的模型（作为`active_model`）和当前记录（作为`active_id`）进行扩展。

> **示例**
> ```xml
<button type="object" name="action_create_new" string="Create document"/>
<button type="action" name="addon.action_create_view" string="Create and Edit"/>
```

- **要求** — 如果未设置`special`属性，则为必填
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`name`

如果`type`为`object`，则为要调用的方法。如果`type`为`action`，则为要加载的动作的[XMLID](../../glossary.md#term-external-identifier)，采用原始格式或`%(XMLID)d`格式。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`string`

如果没有`icon`，则为按钮的文本，否则为图标的`alt`文本。

> **示例**
> ```xml
<button type="object" name="action_create_new" string="Create document"/>
```

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`icon`

用于显示按钮的图标。有关参考列表，请参阅[图标](./icons.md#reference-user-interface-ui-icons)。

> **示例**
> ```xml
<button type="object" name="remove" icon="fa-trash"/>
```

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`help`

当鼠标光标悬停时显示的工具提示消息。

> **示例**
> ```xml
<button type="object" name="remove" icon="fa-trash" help="Revoke"/>
```

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`context`

执行按钮调用时合并到视图上下文中的上下文，作为求值为字典的Python表达式。

> **示例**
> ```xml
<button name="button_confirm" type="object" context="{'BUSINESS_KEY': ANY}" string="LABEL"/>
```

- **要求** — 可选
- **类型** — [Python表达式](#reference-view-architectures-python-expression)
- **默认值** — `{}`

`groups`

显示该元素的用户组的逗号分隔列表。不属于其中至少一个组的用户无法看到该元素。组可以加上否定`!`运算符前缀以排除它们。

> **示例**
> ```xml
<field name="FIELD_NAME" groups="base.group_no_one,!base.group_multi_company"/>
```

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`invisible`

元素是可见（`False`）还是隐藏（`True`），作为求值为布尔值的Python表达式。

> **注意**
> `invisible`属性有两种用途：
>
> - 易用性：根据内容，避免视图过载，并使用户更易于阅读。
> - 技术性：字段必须存在于视图中（不可见即可），才能在Python表达式中使用。

> **示例**
> ```xml
<field name="fname_b" invisible="fname_c != 3 and fname_a == parent.fname_d"/>
<group invisible="fname_c != 4">
    <field name="fname_c"/>
    <field name="fname_d"/>
<group>
```

- **要求** — 可选
- **类型** — [Python表达式](#reference-view-architectures-python-expression)
- **默认值** — `False`

`column_invisible`

列是可见（`False`）还是隐藏（`True`），作为求值为布尔值的Python表达式。

与`invisible`不同，它影响整个列，并且在不使用子树值的情况下求值。

> **示例**
> ```xml
<field name="product_is_late" column_invisible="parent.has_late_products == False"/>
<button type="object" name="action_confirm" column_invisible="context.get('hide_confirm')"/>
```

- **要求** — 可选
- **类型** — [Python表达式](#reference-view-architectures-python-expression)
- **默认值** — `False`

`class`

要在生成的元素上设置的[HTML类](https://en.wikipedia.org/wiki/HTML_attribute)。

样式使用[Bootstrap](https://getbootstrap.com)框架和[用户界面图标](./icons.md#reference-user-interface-ui-icons)。常见的Odoo类包括：

- `oe_inline`：防止字段后通常的换行，并限制其范围；
- `oe_left`、`oe_right`：将元素[浮动](https://developer.mozilla.org/en-US/docs/Web/CSS/float)到相应方向；
- `oe_read_only`、`oe_edit_only`：仅在相应的表单模式下显示元素；
- `oe_avatar`：对于图片字段，将图片显示为“头像”（最大90x90正方形）；
- `oe_stat_button`：定义特定呈现以动态显示信息，同时可点击以定位动作。

> **示例**
> ```xml
<field name="fname" class="oe_inline oe_left oe_avatar"/>
```

> **示例**
> ```xml
<button type="object" name="ACTION" class="oe_stat_button" icon="FONT_AWESOME" help="HELP">
   <div class="o_field_widget o_stat_info">
      <span class="o_stat_value"><FIELD/></span>
      <span class="o_stat_text">TEXT</span>
   </div>
</button>
```

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

| ![../../../_images/list_button.svg](https://www.odoo.com/documentation/19.0/_images/list_button.svg) |
|---|
| ```xml
<list>
    <field name="name"/>
    <button type="edit" name="edit" icon="fa-edit" title="Edit"/>
    <button type="object" name="my_method" string="Button1" column_invisible="context.get('hide_button')" invisible="amount &gt; 3"/>
    <field name="amount"/>
    <field name="currency_id"/>
    <field name="tax_id"/>
</list>
``` |

#### `groupby`：定义分组标头

`groupby`元素用于在[`Many2one`](../backend/orm.md#odoo.fields.Many2one)字段上对记录分组时，使用[按钮](#reference-view-architectures-list-button)元素定义分组标头。它还接受[字段](#reference-view-architectures-list-field)元素，这些元素可用于修饰符。因此，这些字段属于Many2one关联模型。这些额外字段会批量获取。

```xml
<list>
    ...
    <groupby name="FIELD_NAME">
        <BUTTONS/>
        <FIELDS/>
    </groupby>
</list>
```

`groupby`元素可以具有以下属性：

`name`

用作标头的[`Many2one`](../backend/orm.md#odoo.fields.Many2one)字段的名称。

可以定义具有`type="edit"`的特殊[按钮](#reference-view-architectures-list-button)元素，以打开Many2one字段的表单视图。

- **要求** — 必填
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

| ![../../../_images/list_groupby.svg](https://www.odoo.com/documentation/19.0/_images/list_groupby.svg) |
|---|
| ```xml
<list>
    <field name="name"/>
    <field name="amount"/>
    <field name="currency"/>
    <field name="tax_id"/>

    <groupby name="partner_id">
        <button type="edit" name="edit" icon="fa-edit" title="Edit"/>
        <field name="email"/>
        <button type="object" name="my_method" string="Button1" invisible="email == 'jhon@conor.com'"/>
    </groupby>
</list>
``` |

> **注意**
> `groupby`元素内的字段仅用于获取和存储值，但从不显示。

#### `header`：显示工作流按钮

```xml
<list>
    <header>
        <BUTTONS/>
    </header>
    ...
</list>
```

`header`元素接受以下子元素：

`button`

`button`元素允许在控制面板中定义按钮。它与[列表视图中的按钮元素](#reference-view-architectures-list-button)相同，但放置在`header`元素内时，它接受多一个属性：

`display`

使按钮始终可用，而无需选择记录。

它仅接受值`always`。

> **示例**
> ```xml
<header>
    <button name="toDoAlways" type="object" string="Always displayed" display="always"/>
    <button name="toDoSelection" type="object" string="Displayed if selection"/>
</header>
```

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

| ![../../../_images/list_header.svg](https://www.odoo.com/documentation/19.0/_images/list_header.svg) |
|---|
| ```xml
<list>
    <header>
        <button type="object" name="to_draft" string="Button1" invisible="context.get('hide_button')"/>
    </header>
    <field name="name"/>
    <field name="amount"/>
    <field name="currency"/>
    <field name="tax_id"/>
</list>
``` |

#### `control`：自定义创建和删除动作

`control`元素允许自定义创建和删除动作。特别是，它允许添加具有特定上下文的特殊创建按钮，将常规视图按钮用作创建动作，并使创建和删除动作仅在特定条件下可用。

> **重要**
> `control`元素仅在[`One2many`](../backend/orm.md#odoo.fields.One2many)或[`Many2many`](../backend/orm.md#odoo.fields.Many2many)字段内的列表视图中受支持。

```xml
<list>
   <control>
       <create string="LABEL"/>
       <BUTTONS/>
       <delete invisible="parent.is_sent">
    </control>
    ...
</list>
```

`control`元素不接受属性。它接受以下子元素：

`create`

给定的`create`元素替换默认的添加行按钮。`create`元素可以具有以下属性：

`string`

按钮的文本。

- **要求** — 必填
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`context`

执行按钮调用时合并到视图上下文中的上下文，作为求值为字典的Python表达式。

- **要求** — 可选
- **类型** — [Python表达式](#reference-view-architectures-python-expression)
- **默认值** — `{}`

`invisible`

元素是可见（`False`）还是隐藏（`True`），作为求值为布尔值的Python表达式。父记录和上下文可在表达式中使用。

- **要求** — 可选
- **类型** — [Python表达式](#reference-view-architectures-python-expression)
- **默认值** — `False`

`button`

与[常规视图按钮](#reference-view-architectures-list-button)相同

`delete`

`delete`元素允许逐行有条件地隐藏删除图标。只能有一个此类型的子元素。它只能具有一个属性：

`invisible`

与`create`相同，只是此时记录本身也可在表达式中使用。

| ![../../../_images/list_control.svg](https://www.odoo.com/documentation/19.0/_images/list_control.svg) |
|---|
| ```xml
<list>
    <field name="name"/>
    <field name="amount"/>
    <field name="currency"/>
    <field name="tax_id"/>
    <control>
        <create string="Add an item"/>
        <create string="Add a section" context="{'default_type': 'section'}"/>
        <create string="Add a note" context="{'default_type': 'note'}"/>
    </control>
</list>
``` |

<a id="search"></a>

## 搜索

搜索视图与其他视图类型不同，因为它们不用于显示内容。尽管它们应用于特定模型，但它们用于过滤另一个视图的内容（通常是聚合视图；例如，[列表](#reference-view-architectures-list)和[图表](#reference-view-architectures-graph)）。

搜索视图的根元素是`search`。

它不接受属性。

| ![../../../_images/search.svg](https://www.odoo.com/documentation/19.0/_images/search.svg) |
|---|
| ```xml
<search>
    ...
</search>
``` |

### 组件

搜索视图接受以下子元素：[字段](#reference-view-architectures-search-field)、[过滤器](#reference-view-architectures-search-filter)、[分隔符](#reference-view-architectures-search-separator)、[分组](#reference-view-architectures-search-group)和[搜索面板](#reference-view-architectures-search-searchpanel)。

占位符以全大写表示。

#### `field`：基于字段值过滤

`field`元素使用用户提供的值定义域或上下文。当生成搜索域时，字段域使用**AND**运算符彼此连接，并与过滤器连接。

```xml
<search>
    <field name="FIELD_NAME"/>
</search>
```

`field`元素可以具有以下属性：

`name`

要过滤的字段的名称。

- **要求** — 必填
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`string`

字段的标签。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — 模型的字段的`string`属性

`operator`

默认情况下，字段生成形如`[(name, {operator}, value)]`的域，其中`name`是字段的名称，`value`是用户提供的值，可能经过过滤或转换（例如，用户应提供选择字段值的*标签*，而不是值本身）。

`operator`属性允许覆盖默认运算符，该运算符取决于字段的类型（例如，浮点字段使用`=`，但char字段使用`ilike`，many2one使用`child_of`）。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `=`

`filter_domain`

用作字段搜索域的域，作为求值为[域](../backend/orm.md#reference-orm-domains)的Python表达式。

它可以使用`self`变量将提供的值注入自定义域。它可用于生成比仅使用`operator`属性灵活得多的域（例如，同时在多个字段上搜索）。

如果同时提供了`operator`和`filter_domain`属性，则`filter_domain`优先。

- **要求** — 可选
- **类型** — [Python表达式](#reference-view-architectures-python-expression)
- **默认值** — `[]`

`context`

要合并到搜索视图所针对的视图上下文中的上下文，作为求值为字典的Python表达式。

它可以包含用户提供的值，这些值可通过`self`变量获得。

- **要求** — 可选
- **类型** — [Python表达式](#reference-view-architectures-python-expression)
- **默认值** — `{}`

`domain`

对允许自动补全的字段的补全结果应用的过滤器（例如，[`Many2one`](../backend/orm.md#odoo.fields.Many2one)）。

- **要求** — 可选
- **类型** — [Python表达式](#reference-view-architectures-python-expression)
- **默认值** — `[]`

`groups`

显示该元素的用户组的逗号分隔列表。不属于其中至少一个组的用户无法看到该元素。组可以加上否定`!`运算符前缀以排除它们。

> **示例**
> ```xml
<field name="FIELD_NAME" groups="base.group_no_one,!base.group_multi_company"/>
```

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`invisible`

元素是可见（`False`）还是隐藏（`True`），作为求值为布尔值的Python表达式。

> **注意**
> `invisible`属性有两种用途：
>
> - 易用性：根据内容，避免视图过载，并使用户更易于阅读。
> - 技术性：字段必须存在于视图中（不可见即可），才能在Python表达式中使用。

> **示例**
> ```xml
<field name="fname_b" invisible="fname_c != 3 and fname_a == parent.fname_d"/>
<group invisible="fname_c != 4">
    <field name="fname_c"/>
    <field name="fname_d"/>
<group>
```

- **要求** — 可选
- **类型** — [Python表达式](#reference-view-architectures-python-expression)
- **默认值** — `False`

| ![../../../_images/search_field.svg](https://www.odoo.com/documentation/19.0/_images/search_field.svg) |
|---|
| ```xml
<search>
    <field name="name" string="My Custom Name"/>
    <field name="amount"/>
    <field name="currency_id"/>
    <field name="ref" filter_domain="[('name', 'like', self)]"/>
</search>
``` |

#### `filter`：创建预定义过滤器

`filter`元素用于创建可在搜索视图中切换的预定义筛选器。它允许向搜索上下文（传递给数据视图以进行搜索／筛选的上下文）添加数据，或向搜索筛选器追加新部分。

```xml
<search>
    <filter string="LABEL" domain="DOMAIN"/>
</search>
```

`filter`元素可以具有以下属性：

`name`

筛选器的技术名称。它可用于[默认启用](#reference-view-architectures-search-defaults)或用作[继承钩子](./view_records.md#reference-view-records-inheritance)。

- **要求** — 必填
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`string`

筛选器的标签。

- **要求** — 必填
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`help`

悬停在筛选器上时显示的工具提示。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`domain`

作为搜索域的一部分追加到动作的域的域。

- **要求** — 可选
- **类型** — [Python表达式](#reference-view-architectures-python-expression)
- **默认值** — `[]`

`date`

要筛选的`date`或`datetime`字段的名称。

使用时，此属性将在筛选菜单的子菜单中创建一组可用的筛选器。可用筛选器与时间相关，但并非动态意义上的，因为它们的域在控制面板实例化时求值。

> **示例**
> ```xml
<filter string="Creation Date" name="filter_create_date" date="create_date"/>
```

默认情况下，这些筛选器包含一个下拉菜单，其中包含不同的子筛选器，允许基于月份、季度和年份进行筛选。此外，可以创建允许使用域进行筛选的自定义子筛选器。这些自定义筛选器必须具有以下属性：`name`、`string`和`domain`。

> **示例**
> ```xml
<filter string="Creation Date" name="filter_create_date" date="create_date">
   <filter name="create_date_last_30_days" string="Last 30 Days" domain="[('create_date', '&gt;', datetime.datetime.combine(context_today() - relativedelta(days=30), datetime.time(23, 59, 59)).to_utc())]"/>
</filter>
```

请注意，以此方式定义的所有自定义筛选器彼此互斥，也与其他子筛选器互斥。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`start_month`

将在日期筛选器的下拉菜单中显示的最早月份，作为相对于当前月份的偏移量。

> **示例**
> ```xml
<filter string="Creation Date" name="filter_create_date" date="create_date" start_month="-3"/>
```
>
> 如果当前月份为二月，则下拉菜单中可选择的最早月份为十一月。

- **要求** — 可选
- **类型** — [int](https://docs.python.org/3/library/functions.html#int)
- **默认值** — `-2`
- **适用范围** — 具有非空`date`属性的筛选器

`end_month`

将在日期筛选器的下拉菜单中显示的最晚月份，作为相对于当前月份的偏移量。

> **示例**
> ```xml
<filter string="Creation Date" name="filter_create_date" date="create_date" end_month="2"/>
```
>
> 如果当前月份为二月，则下拉菜单中可选择的最晚月份为三月。

- **要求** — 可选
- **类型** — [int](https://docs.python.org/3/library/functions.html#int)
- **默认值** — `0`
- **适用范围** — 具有非空`date`属性的筛选器

`start_year`

将在日期筛选器的下拉菜单中显示的最早年份，作为相对于当前年份的偏移量。

> **示例**
> ```xml
<filter string="Creation Date" name="filter_create_date" date="create_date" start_year="-3"/>
```
>
> 如果当前年份为2024年，则下拉菜单中可选择的最早年份为2021年。

- **要求** — 可选
- **类型** — [int](https://docs.python.org/3/library/functions.html#int)
- **默认值** — `-2`
- **适用范围** — 具有非空`date`属性的筛选器

`end_year`

将在日期筛选器的下拉菜单中显示的最晚年份，作为相对于当前年份的偏移量。

> **示例**
> ```xml
<filter string="Creation Date" name="filter_create_date" date="create_date" end_year="2"/>
```
>
> 如果当前年份为2024年，则下拉菜单中可选择的最晚年份为2025年。

- **要求** — 可选
- **类型** — [int](https://docs.python.org/3/library/functions.html#int)
- **默认值** — `0`
- **适用范围** — 具有非空`date`属性的筛选器

`default_period`

基于时间的筛选器（带有`date`属性）的默认期间。它必须是一个有效的筛选器编号，或以逗号分隔的有效筛选器编号列表。

有效筛选器编号包括以下内容：

- `first_quarter`、`second_quarter`、`third_quarter`和`fourth_quarter`。
- `month`、`month-x`和`month+x`之一，其中`x`是介于`start_month`和`end_month`之间的非零整数值。
- `year`、`year-x`和`year+x`之一，其中`x`是介于`start_year`和`end_year`之间的非零整数值。
- 在筛选器内定义的任何自定义筛选器的`name`，并以`custom_`为前缀。

该筛选器必须位于视图初始化时激活的默认筛选器集中。

> **示例**
> ```xml
<filter string="Creation Date" name="filter_create_date" date="create_date" default_period="year,month-1"/>
```

> **示例**
> ```xml
<filter string="Creation Date" name="filter_create_date" date="create_date" default_period="custom_create_date_last_30_days">
   <filter name="create_date_last_30_days" string="Last 30 Days" domain="[('create_date', '&gt;', datetime.datetime.combine(context_today() - relativedelta(days=30), datetime.time(23, 59, 59)).to_utc())]"/>
</filter>
```

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `month`，如果不可用，则为最接近当前月份的值
- **适用范围** — 具有非空`date`属性的筛选器

`invisible`

元素是否可见（`False`）或隐藏（`True`），作为求值为布尔值的Python表达式。

> **注意**
> `invisible`属性有两种用途：
>
> - 可用性：根据内容避免视图过载，并使用户更易于阅读。
> - 技术性：字段必须存在于视图中（不可见即可），才能在Python表达式中使用。

> **示例**
> ```xml
<field name="fname_b" invisible="fname_c != 3 and fname_a == parent.fname_d"/>
<group invisible="fname_c != 4">
    <field name="fname_c"/>
    <field name="fname_d"/>
<group>
```

- **要求** — 可选
- **类型** — [Python表达式](#reference-view-architectures-python-expression)
- **默认值** — `False`

`groups`

向其显示元素的用户组的逗号分隔列表。不属于其中至少一个组的用户无法看到该元素。组可以带有否定`!`运算符前缀以排除它们。

> **示例**
> ```xml
<field name="FIELD_NAME" groups="base.group_no_one,!base.group_multi_company"/>
```

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`context`

合并到动作的域中以生成搜索域的上下文

以字段作为值设置的上下文键`group_by`可用于定义分组依据菜单中可用的分组。当字段类型为`date`或`datetime`时，该筛选器将生成分组依据菜单的子菜单，并提供以下间隔选项：年、季度、月、周和日。

> **示例**
> ```xml
<filter string="Category" name="groupby_category" context="{'group_by': 'category_id'}"/>
<filter string="Creation Date" name="groupby_create_date" context="{'group_by': 'create_date:week'}"/>
```

> **注意**
> 在字段上分组的`formatted_read_group`的结果可能受其`group_expand`属性的影响，允许在需要时显示空分组。有关更多信息，请参阅[`Field`](../backend/orm.md#odoo.fields.Field)。

- **要求** — 可选
- **类型** — [Python表达式](#reference-view-architectures-python-expression)
- **默认值** — `{}`

> **小心**
> 筛选器序列（中间没有非筛选器元素分隔）被视为包含性组合：它们将以`OR`而非通常的`AND`进行组合。
>
> > **示例**
> > ```xml
<filter domain="[('state', '=', 'draft')]"/>
<filter domain="[('state', '=', 'done')]"/>
```
> >
> > 显示`state`字段为`draft`或`done`的记录。
>
> > **示例**
> > ```xml
<filter domain="[('state', '=', 'draft')]"/>
<separator/>
<filter domain="[('delay', '&lt;', 15)]"/>
```
> >
> > `state`字段为`draft`**并且**`delay`字段低于15的记录。

| ![../../../_images/search_filter.svg](https://www.odoo.com/documentation/19.0/_images/search_filter.svg) |
|---|
| ```xml
<search>
    <filter string="My Custom Name" domain="[('name', 'ilike', 'AAA')]"/>
    <filter string="My orders" domain="[('user_id', '=', uid)]"/>
    <filter string="Category" context="{'group_by': 'category_id'}"/>
</search>
``` |

#### `separator`：分隔筛选器组

`separator`元素用于在简单搜索视图中分隔[筛选器](#reference-view-architectures-search-filter)组。对于更复杂的搜索视图，建议使用[group](#reference-view-architectures-search-group)元素。

```xml
<search>
    <FILTERS/>
    <separator/>
    <FILTERS/>
</search>
```

`separator`元素不带任何属性。

#### `group`：分隔筛选器组

`group`元素用于在杂乱的搜索视图中分隔[筛选器](#reference-view-architectures-search-filter)组。在较简单的搜索视图中，可以用[separator](#reference-view-architectures-search-group)元素代替它。

```xml
<search>
    <group>
        <FILTERS/>
    </group>
</search>
```

`group`元素不带任何属性。

#### `searchpanel`：显示搜索面板

`searchpanel`元素在多记录视图的左侧显示搜索面板。它允许基于给定字段快速筛选数据。

```xml
<search>
    <searchpanel>
        <FIELDS/>
    </searchpanel>
</search>
```

`searchpanel`元素仅接受`field`子元素。

用作`searchpanel`元素的子元素的`field`元素可以具有以下属性：

`name`

要筛选的字段的名称。

- **要求** — 必填
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`string`

字段的标签。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — 模型字段的`string`属性

`select`

字段的行为和显示。它可以有两个不同的值：

`one`

最多可选择一个值。支持的字段类型为`many2one`和`selection`。

`multi`

可选择多个值。支持的字段类型为`many2one`、`many2many`和`selection`。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `one`

`groups`

向其显示元素的用户组的逗号分隔列表。不属于其中至少一个组的用户无法看到该元素。组可以带有否定`!`运算符前缀以排除它们。

> **示例**
> ```xml
<field name="FIELD_NAME" groups="base.group_no_one,!base.group_multi_company"/>
```

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`icon`

字段的图标。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`color`

字段的颜色。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

当`field`元素设置了`select=one`属性时，它可以具有以下附加属性：

`hierarchize`

子类别应显示在其父类别下，还是显示在同一层级。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认值** — `True`
- **适用范围** — [`Many2one`](../backend/orm.md#odoo.fields.Many2one)字段

`depth`

如果设置为非零整数，则层级（如有）将展开到给定级别。

- **要求** — 可选
- **类型** — 整数
- **默认值** — `0`
- **适用范围** — [`Many2one`](../backend/orm.md#odoo.fields.Many2one)字段

当`field`元素设置了`select=multi`属性时，它可以具有以下附加属性：

`enable_counters`

是否计算记录计数器并在非零时显示。

此属性的存在是为了避免影响性能。解决性能问题的另一种方法是重写`search_panel_select_range`和`search_panel_select_multi_range`方法。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认值** — `False`

`expand`

是否应显示没有记录的类别和筛选器。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认值** — `False`

`limit`

要为字段获取的值的最大数量。如果达到限制，搜索面板上不显示任何值，而是显示错误消息。如果设置为0，则获取所有值。

- **要求** — 可选
- **类型** — [int](https://docs.python.org/3/library/functions.html#int)
- **默认值** — `200`

`domain`

记录必须满足的条件。

> **示例**
> ```xml
<searchpanel>
    <field name="department_id"/>
    <field name="manager_id" select="multi" domain="[('department_id', '=', department_id)]"/>
</searchpanel>
```

- **要求** — 可选
- **类型** — [Python表达式](#reference-view-architectures-python-expression)
- **默认值** — `[]`

`groupby`

应对值进行分组的字段名称。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`
- **适用范围** — [`Many2one`](../backend/orm.md#odoo.fields.Many2one)和[`Many2many`](../backend/orm.md#odoo.fields.Many2many)字段

### 搜索默认值

搜索字段和筛选器可以通过动作的`context`使用`search_default_{name}`键进行配置。对于字段，该值必须是为字段设置的值。对于筛选器，它必须是布尔值或数字。

> **示例**
> 对于作为字段的`foo`和作为筛选器的`bar`，以下动作上下文将在`acro`上搜索`foo`并默认启用`bar`：
>
> ```python
{
    'search_default_foo': 'acro',
    'search_default_bar': 1
}
```

可以使用数值（介于1和99之间）来定义默认*groupby*筛选器的顺序。

> **示例**
> 对于作为两个*groupby*筛选器的`foo`和`bar`，以下动作上下文将首先启用`bar`，然后启用`foo`。
>
> ```python
{
    'search_default_foo': 2,
    'search_default_bar': 1
}
```

<a id="kanban"></a>

## 看板

看板视图用作[看板](https://en.wikipedia.org/wiki/Kanban_board)可视化：它们将记录显示为“卡片”，介于[列表](#reference-view-architectures-list)视图和[表单](#reference-view-architectures-form)视图之间。

记录可以按列分组，用于工作流可视化或操作（例如，任务或工作进度管理），也可以不分组（仅用于可视化记录）。

看板视图的根元素是`kanban`。

| ![../../../_images/kanban.svg](https://www.odoo.com/documentation/19.0/_images/kanban.svg) |
|---|
| ```xml
<kanban>
    ...
</kanban>
``` |

> **注意**
> 看板视图最多加载并显示十列。此后的任何列都会关闭，但用户仍可打开。

### 根属性

可以将可选属性添加到根元素`kanban`以自定义视图。

`string`

视图标题。仅当打开没有名称且目标为`new`的动作（打开对话框）时才显示。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`create`

在视图上禁用／启用记录创建。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认值** — `True`

`edit`

在视图上禁用／启用记录编辑。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认值** — `True`

`delete`

通过动作下拉菜单在视图上禁用／启用记录删除。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认值** — `True`

`default_group_by`

如果未通过动作或当前[搜索](#reference-view-architectures-search)指定分组，则默认应对记录进行分组的字段的名称。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`default_order`

以逗号分隔的字段名称列表，将覆盖通过[`_order`](../backend/orm.md#odoo.models.BaseModel._order)属性在模型上定义的排序。

要反转字段的排序顺序，请在其后附加`desc`，并用空格分隔。

> **示例**
> ```xml
<list default_order="sequence,name desc">
    ...
</list>
```

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`class`

将HTML类添加到视图的根HTML元素。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`examples`

分组看板视图中创建新列时可浏览的示例在`KanbanExamplesRegistry`中的键。

> **另见**
> [在utm模块中对examples属性的使用](https://github.com/odoo/odoo/blob/19.0/addons/utm/static/src/js/utm_campaign_kanban_examples.js)

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`group_create`

添加新列栏是否可见。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认值** — `True`

`group_delete`

是否可以通过齿轮菜单删除列。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认值** — `True`

`group_edit`

是否可以通过齿轮菜单编辑列。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认值** — `True`

`groups_draggable`

列是否可以重新排序。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认值** — `True`

`records_draggable`

看板视图分组后记录是否可以拖拽。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认值** — `True`

`archivable`

当模型上定义了`active`字段时，属于某列的记录是否可以归档和取消归档。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认值** — `True`

`quick_create`

是否可以在不切换到表单视图的情况下创建记录。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认值** — 当看板视图按many2one、selection、char或boolean字段分组时为`True`，否则为`False`

`quick_create_view`

使用快速创建记录时要打开的[表单](#reference-view-architectures-form)视图的引用。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`on_create`

单击创建时要调用的自定义动作。

如果设置为`'quick_create'`，则改用记录的快速创建。如果禁用了快速创建，则调用标准的创建动作。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

`can_open`

默认情况下，单击看板卡片会在表单视图中打开相应的记录。将属性`can_open`设置为`False`可禁用此行为。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认值** — `True`

`highlight_color`

用于为看板卡片左边框着色的整数字段的名称。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`sample`

如果当前模型没有找到记录，视图是否应填充一组示例记录。

这些虚假记录对特定字段名称／模型具有启发式规则。例如，模型`res.users`上的字段`display_name`将填充示例人名，而`email`字段将采用`firstname.lastname@sample.demo`的形式。

用户无法与这些数据交互，一旦执行动作（创建记录、添加列等），它们将被丢弃。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认值** — `False`

### 组件

看板视图接受以下子元素：[模板](#reference-view-architectures-kanban-templates)、[字段](#reference-view-architectures-kanban-field)、[标头](#reference-view-architectures-kanban-header)、[进度条](#reference-view-architectures-kanban-progressbar)。

#### `templates`：定义卡片结构

`templates`元素用于定义构成看板卡片结构的[QWeb模板](../frontend/qweb.md#reference-qweb)。

为清晰起见，卡片结构的定义可以拆分为多个模板，但必须至少定义一个根`card`模板。

可以定义一个附加模板：`menu`。如果已定义，它将在下拉菜单中渲染，可通过卡片右上角的垂直省略号（⋮）切换显示。

这些模板使用[JavaScript QWeb](../frontend/qweb.md#reference-qweb-javascript)编写。

```xml
<kanban>
   <templates>
      <t t-name="card">
         <field name="name"/>
      </t>
   </templates>
</kanban>
```

> **警告**
> 这些是QWeb模板，而非[Owl](https://github.com/odoo/owl)模板，这意味着像`t-on-click`这样的指令不可用。

<a id="fields"></a>

##### 字段

在这些模板中，`field`元素用于渲染字段。它可以具有以下属性：

`name`

要渲染的字段的名称。

- **要求** — 必填
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`widget`

用于表示字段的微件。所选微件可以改变字段的渲染方式和／或编辑方式。它引用注册到`fields`注册表的Javascript实现（一个Owl组件）。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

默认情况下，字段节点会被替换为包含其格式化值的`span`，除非指定了`widget`属性，在这种情况下，其渲染和行为取决于相应的微件。`widget`属性可以具有不同的值，包括：

> `handle`
>
> 允许使用相应的字段作为顺序，通过拖放对记录重新排序。
>
> `kanban_color_picker`
>
> 允许编辑颜色（整数）字段。与根属性`highlight_color`结合使用时，允许编辑卡片的颜色。

请参阅[字段部分](../frontend/javascript_reference.md#reference-js-widgets)，以了解各种微件及其选项。

##### 渲染上下文

使用[QWeb引擎](../frontend/qweb.md#reference-qweb-javascript)渲染看板模板时，它们具有*渲染上下文*，即模板中可用的一组变量，其中包含有用的信息和工具。以下是可用的变量：

`record`

包含视图中定义的所有字段的对象。每个字段有两个属性：`value`和`raw_value`。前者根据当前用户参数格式化，而后者是原始值（例如many2one字段的`id`）。例如，该对象可用于在`t-if`条件中使用字段值。出于显示目的，建议使用`<field>`标签。

> **示例**
> ```xml
<kanban>
   <templates>
      <field name="is_company"/>
      <t t-name="card">
         <field name="name"/>
         <field t-if="!record.is_company.raw_value" name="parent_id">
      </t>
   </templates>
</kanban>
```

`widget`

包含2个键的对象，用于定义用户可用的动作：

- `editable`：如果用户可以编辑记录则为真，否则为假；
- `deletable`：如果用户可以删除记录则为真，否则为假。

这对于有条件地显示需要特定访问权限的元素很有用。

> **示例**
> ```xml
<kanban>
   <templates>
      <t t-name="card">
         <field name="name"/>
      </t>
      <t t-name="menu">
         <a t-if="widget.deletable" role="menuitem" type="delete" class="dropdown-item">Delete</a>
      </t>
   </templates>
</kanban>
```

`context`

从打开看板视图的动作或在表单视图中嵌入看板视图的one2many或many2many字段传播而来的当前上下文。

`read_only_mode`

指示视图为只读。

- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)

`selection_mode`

看板视图是否在选择many2one或many2many字段时打开（在移动环境中）。

- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)

`luxon`

[luxon](https://moment.github.io/luxon/api-docs/index.html)对象，允许操作日期和日期时间字段值。

`JSON`

Javascript [JSON](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON)命名空间对象，包含`parse`方法，允许将json字段值解析为Javascript对象。

##### 按钮和链接

虽然大多数看板模板是标准的[QWeb模板](../frontend/qweb.md#reference-qweb)，但看板视图以特殊方式处理`button`和`a`元素。带有`type`属性的按钮和链接执行与其标准HTML功能不同的操作。`type`属性可以具有[常规按钮](#reference-view-architectures-list-button)的`action`和`object`值，或以下值：

> `open`
>
> 单击该元素将在表单视图中打开卡片的记录。
>
> `delete`
>
> 单击该元素将删除卡片的记录并移除卡片。
>
> `archive`
>
> 单击该元素将归档卡片的记录并移除卡片。
>
> `unarchive`
>
> 单击该元素将取消归档卡片的记录并移除卡片。
>
> `set_cover`
>
> 单击该元素可选择图片以设置为记录的封面图片。

<a id="widgets"></a>

##### 微件

`widget`元素允许在卡片中插入（在Javascript中）动态生成的html。它具有必填的`name`属性，引用注册到`view_widgets`注册表的Javascript实现（一个Owl组件）。

请参阅[微件部分](../frontend/javascript_reference.md#reference-javascript-reference-view-widgets)，以了解各种微件及其选项。

##### 布局

使用标准html元素和[Bootstrap工具类](https://getbootstrap.com/docs/5.0/utilities/api/)可以轻松获得多种卡片布局。默认情况下，卡片是具有`column`方向的[弹性盒容器](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_flexible_box_layout/Basic_concepts_of_flexbox)。

> **示例**
> ```xml
<kanban>
   <templates>
      <t t-name="card">
         <field class="fw-bold fs-5" name="display_name"/>
         <field class="text-muted" name="parent_id"/>
         <field name="tag_ids" widget="many2many_tags"/>
      </t>
   </templates>
</kanban>
```

`footer` html元素被样式化为固定在卡片底部，并且是具有`row`方向的弹性盒容器，允许在同一行轻松显示多个字段。

> **示例**
> ```xml
<kanban>
   <templates>
      <t t-name="card">
         <field class="fw-bold fs-5" name="display_name"/>
         <field class="text-muted" name="parent_id"/>
         <field name="tag_ids" widget="many2many_tags"/>
         <footer>
            <field name="priority" widget="priority"/> <!-- bottom left corner -->
            <field class="ms-auto" name="activity_ids" widget="kanban_activity"/> <!-- bottom right corner -->
         </footer>
      </t>
   </templates>
</kanban>
```

要在卡片侧面显示某些内容（例如图片），可以在卡片上使用带有`flex-row`类名的`aside`和`main` html元素。`main`节点是弹性盒容器，就像没有`aside`时的卡片一样。

> **示例**
> ```xml
<kanban>
   <templates>
      <t t-name="card" class="flex-row">
         <aside>
            <field name="avatar_128" widget="image" alt="Avatar"/>
         </aside>
         <main class="ms-2">
            <field class="fw-bold fs-5" name="display_name"/>
            <field class="text-muted" name="parent_id"/>
            <field name="tag_ids" widget="many2many_tags"/>
            <footer>
               <field name="priority" widget="priority"/>
               <field class="ms-auto" name="activity_ids" widget="kanban_activity"/>
            </footer>
         </main>
      </t>
   </templates>
</kanban>
```

在`aside`元素上设置的类名`o_kanban_aside_full`会移除内边距，使图片扩展到卡片的边框。

#### `field`：声明要获取的更多字段

`field`元素也可以在看板[模板](#reference-view-architectures-kanban-templates)*之外*使用。在这种情况下，它允许声明未在卡片中显示但仍需获取的字段，例如因为其值在`t-if`条件中使用。

> **示例**
> ```xml
<kanban>
   <templates>
      <field name="is_company"/>
      <t t-name="card">
         <field name="name"/>
         <field t-if="!record.is_company.raw_value" name="parent_id">
      </t>
   </templates>
</kanban>
```

#### `header`：在控制面板中显示按钮

`header`元素用于在控制面板中插入自定义按钮。

```xml
<kanban>
   <header>
      ...
   </header>
   ...
</kanban>
```

`header`元素仅接受`button`子元素，类似于[列表视图的按钮](#reference-view-architectures-list-button)元素。

用作`header`元素的子元素的`button`元素可以具有以下附加属性：

`display`

按钮的显示模式。它可以具有两个不同的值：

`display`

仅在选择了某些记录时显示按钮；其动作应用于所选记录。

`always`

始终显示按钮，即使未选择任何记录。

> **重要**
> 因为尚无法在看板视图中选择记录，所以仅`always`显示模式可用。

> **示例**
> ```xml
<header>
    <button name="toDoAlways" type="object" string="Always displayed" display="always"/>
    <button name="toDoSelection" type="object" string="Displayed if selection"/>
</header>
```

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `display`

#### `progressbar`：在列顶部显示进度条

`progressbar`元素用于定义要在分组看板视图中的看板列顶部显示的进度条。

```xml
<kanban>
    <progressbar field="FIELD_NAME"/>
    ...
</kanban>
```

`progressbar`元素可以具有以下属性：

`field`

进度条子分组所基于的字段的名称。

- **要求** — 必填
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`colors`

进度条字段值到颜色值`muted`、`success`、`warning`和`danger`的映射。

- **要求** — 必填
- **类型** — [JSON](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON)

`sum_field`

用于在进度条旁边显示的合计中的字段的名称。如果未设置，则改为显示记录总数。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

| ![../../../_images/kanban_progressbar.svg](https://www.odoo.com/documentation/19.0/_images/kanban_progressbar.svg) |
|---|
| ```xml
<kanban>
    <progressbar field="activity_state"
                 colors="{'planned': 'success', 'today': 'warning', 'overdue': 'danger'}"
                 sum_field="expected_revenue"/>
    <templates>
        ...
    </templates>
</kanban>
``` |

#### `control`：自定义创建和删除动作

与[列表视图](#reference-view-architectures-list-control)相同。

<a id="qweb"></a>

## QWeb

QWeb视图是视图`arch`内的标准[QWeb模板](../frontend/qweb.md#reference-qweb)模板。它们没有特定的根元素。由于QWeb视图没有特定的根元素，因此必须显式指定其类型（无法从`arch`字段的根元素推断）。

QWeb视图有两种用例：

- 它们可以用作前端模板，在这种情况下应使用[模板](../backend/data.md#reference-data-template)作为快捷方式。
- 它们可以用作实际的qweb视图（在动作内打开），在这种情况下应将其定义为具有显式`type`（无法推断）和模型的常规视图。

qweb-as-view相对于基本qweb-as-template的主要补充如下：

- qweb-as-view对带有CSS类`o_qweb_cp_buttons`的`<nav>`元素有特殊处理：其内容应为按钮，并将被提取和移动到控制面板的按钮区域，`<nav>`本身将被移除，这是针对控制面板视图尚不存在的变通方法
- qweb-as-view渲染向标准qweb渲染上下文添加了几个项目：
  `model`
  qweb视图绑定的模型
  `domain`
  搜索视图提供的域
  `context`
  搜索视图提供的上下文
  `records`
  对`model.search(domain)`的惰性代理，如果只想迭代记录而不执行更复杂的操作（例如分组），可以使用它
- qweb-as-view还提供附加的渲染钩子：
  - `_qweb_prepare_context(view_id, domain)`准备特定于qweb-as-view的渲染上下文
  - `qweb_render_view(view_id, domain)`是客户端调用的方法，将调用上下文准备方法，并最终调用`env['ir.qweb'].render()`。

<a id="graph"></a>

## 图表

图表视图用于可视化多个记录或记录组的聚合。其根元素为`<graph>`，可采用以下属性：

`type (optional)`

`bar`（默认）、`pie`和`line`之一，要使用的图表类型

`stacked (optional)`

仅用于`bar`图表。设置为`0`可防止组内的条形在初始时堆叠。

`disable_linking (optional)`

设置为`1`可防止将图表上的点击重定向到列表视图

`order (optional)`

如果设置，x轴值将默认根据其度量按给定顺序（`asc`或`desc`）排序。仅用于`bar`和`pie`图表。

`string (optional)`

在重定向到列表视图时显示在面包屑中的字符串。

`sample`

当前模型的记录均未找到时，视图是否应填充一组示例记录。

这些虚假记录针对特定字段名称／模型具有启发式规则。例如，模型`res.users`上的字段`display_name`将填充示例人名，而`email`字段将采用`firstname.lastname@sample.demo`形式。

用户无法与这些数据交互，一旦执行操作（创建记录、添加列等），它们将被丢弃。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认** — `False`

在图表视图中唯一允许的元素是`field`，其可具有以下属性：

`name (mandatory)`

要在视图中使用的字段的名称。如果用于分组（而非聚合）

`invisible (optional)`

如果为真，该字段既不会出现在活动度量中，也不会出现在可选度量中。

`type (optional)`

如果设置为`measure`，该字段将用作组内的聚合值，而非分组条件。它仅对具有该属性的最后一个字段有效，但对具有字符串属性的其他字段有用（见下文）。

`interval (optional)`

在日期和日期时间字段上，按指定间隔（`day`、`week`、`month`、`quarter`或`year`）分组，而非按特定日期时间（固定秒分辨率）或日期（固定天分辨率）分组。默认为`month`。

`string (optional)`

仅用于具有`type="measure"`的字段。将用于在图表视图中显示该字段的名称，覆盖该字段的默认Python字符串属性。

度量由模型字段自动生成；仅使用可聚合字段。这些度量还按字段的字符串按字母顺序排序。

> **警告**
> 图表视图聚合在数据库内容上执行，非存储函数字段不能在图表视图中使用

在图表视图中，`field`可具有`widget`属性以指定其格式。该微件应为字段格式化器，其中最有用的是`float_time`和`monetary`。

```xml
<field name="working_hours_close" widget="float_time"/>
```

<a id="pivot"></a>

## 透视表

透视表视图用于将聚合可视化为[透视表](https://en.wikipedia.org/wiki/Pivot_table)。其根元素为`<pivot>`，可采用以下属性：

`disable_linking (optional)`

设置为`1`可移除表格单元格到列表视图的链接。

`display_quantity (optional)`

设置为`1`可默认显示数量列。

`default_order (optional)`

要在视图中用作默认顺序的度量名称和顺序（asc或desc）。

```xml
<pivot default_order="foo asc">
   <field name="foo" type="measure"/>
</pivot>
```

在透视表视图中唯一允许的元素是`field`，其可具有以下属性：

`name (mandatory)`

要在视图中使用的字段的名称。如果用于分组（而非聚合）

`string (optional)`

将用于在透视表视图中显示该字段的名称，覆盖该字段的默认Python字符串属性。

`type (optional)`

指示该字段应用作分组条件还是用作组内的聚合值。可能的值有：

`row (default)`

按指定字段分组，每组各占一行。

`col`

创建按列分组

`measure`

要在组内聚合的字段

`interval`

在日期和日期时间字段上，按指定间隔（`day`、`week`、`month`、`quarter`或`year`）分组，而非按特定日期时间（固定秒分辨率）或日期（固定天分辨率）分组。

`invisible (optional)`

如果为真，该字段既不会出现在活动度量中，也不会出现在可选度量中（对于聚合没有意义的字段很有用，例如不同单位的字段，如€和$）。

`sample`

当前模型的记录均未找到时，视图是否应填充一组示例记录。

这些虚假记录针对特定字段名称／模型具有启发式规则。例如，模型`res.users`上的字段`display_name`将填充示例人名，而`email`字段将采用`firstname.lastname@sample.demo`形式。

用户无法与这些数据交互，一旦执行操作（创建记录、添加列等），它们将被丢弃。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认** — `False`

度量由模型字段自动生成；仅使用可聚合字段。这些度量还按字段的字符串按字母顺序排序。

> **警告**
> 与图表视图一样，透视表在数据库内容上聚合数据，这意味着非存储函数字段不能在透视表视图中使用

在透视表视图中，`field`可具有`widget`属性以指定其格式。该微件应为字段格式化器，其中最有用的是`date`、`datetime`、`float_time`和`monetary`。

例如，工时表透视表视图可定义为：

```
<pivot string="Timesheet">
    <field name="employee_id" type="row"/>
    <field name="date" interval="month" type="col"/>
    <field name="unit_amount" type="measure" widget="float_time"/>
</pivot>
```

<a id="calendar"></a>

## 日历

日历视图将记录显示为按日、按周、按月或按年日历中的事件。

> **注意**
> 默认情况下，日历视图将围绕当前日期（今天）居中。您可以向动作的上下文传递特定初始日期，以便将日历的初始焦点设置在此日期周围的期间（见`mode`）（要使用的上下文键为`initial_date`）

其根元素为`<calendar>`。根节点上的可用属性有：

`date_start`

保存事件开始日期的记录字段的名称。

- **要求** — 必填
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`date_stop`

保存事件结束日期的记录字段的名称。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`date_delay`

`date_stop`的替代项。提供事件的持续时间而非其结束日期（单位：小时）。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`scales`

可用刻度中以逗号分隔的列表，包括`day`、`week`、`month`、`year`。默认情况下，所有刻度均可用。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认** — `"day,week,month,year"`

`mode`

日历的默认刻度。

- **要求** — 可选
- **类型** — `"day"`、`"week"`、`"month"`或`"year"`
- **默认** — `"week"`

`color`

用作*颜色分段*的记录字段的名称。同一颜色分段中的记录在日历中分配相同的高亮颜色。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`all_day`

指示相应事件是否标记为全天的记录布尔字段的名称，在这种情况下持续时间无关。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`aggregate`

用于在筛选器侧面板中在筛选器旁显示聚合值的记录字段的名称。可明确给出聚合器（例如`aggregate="expected_revenue:sum"`）。如果未给出，则使用该字段的聚合器。支持的聚合器有`sum`、`avg`、`min`、`max`、`count`和`count_distinct`。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`event_limit`

限制在日历单元格中显示的事件数量，在`month`刻度中，以及在`week`和`day`刻度中的全天事件。如果事件多于限制，将添加“更多”按钮以在弹出框中显示其余事件。

- **要求** — 可选
- **类型** — [int](https://docs.python.org/3/library/functions.html#int)
- **默认** — 5

`show_unusual_days`

如果设置为真，周末和公共假日将具有灰色背景。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认** — `False`

`hide_date`

将其设置为真以在记录的弹出框中隐藏日期部分。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认** — `False`

`hide_time`

将其设置为真以在记录的弹出框中隐藏时间部分。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认** — False

`month_overflow`

默认情况下，在月份模式下，会显示上个月的最后几天和下个月的最初几天及其事件。此选项允许禁用此行为，使这些相邻日期灰显且不显示其事件。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认** — `True`

`show_date_picker`

默认情况下，在侧面板中主日历旁边显示迷你日历（月份模式）。此选项允许通过将其设置为`False`来移除它。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认** — `True`

`event_open_popup`

如果为真，在对话框中打开事件以进行编辑，否则，在经典表单视图中打开它们。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认** — `False`

`form_view_id`

用户创建或编辑事件时要打开的视图。默认情况下，使用当前动作的表单视图（如果有）。

- **要求** — 可选
- **类型** — [int](https://docs.python.org/3/library/functions.html#int)

`quick_create`

启用点击快速创建事件：仅要求用户提供`name`，并尝试仅使用该名称和点击的事件时间创建新事件。如果快速创建失败，则回退到完整表单视图。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认** — `True`

`create_name_field`

保存记录显示名称的记录字段的名称。此字段在通过“快速创建”机制创建记录时使用。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认** — `name`

`quick_create_view_id`

当设置属性`quick_create`且用户创建事件时要打开的表单视图的编号，而非仅允许指定名称的默认对话框。

- **要求** — 可选
- **类型** — [int](https://docs.python.org/3/library/functions.html#int)

`multi_create_view`

表单视图的引用。设置后，在**month**刻度中，允许通过点击日历单元格或选择日历单元格区域来批量创建（和删除）记录。然后为每个选定单元格和每个活动筛选器的值创建一条记录，使用显示在侧面板中的多重创建表单视图的值。在删除模式下，将删除显示在选定单元格中的所有记录。

注意：如果侧面板包含多个筛选器部分，仅使用第一个，以避免组合爆炸。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`create`

在视图上禁用／启用记录创建。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认** — `True`

`edit`

在视图上禁用／启用记录编辑。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认** — `True`

`delete`

在视图上禁用／启用记录删除。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认** — `True`

`string`

视图标题。仅当您打开没有名称且目标为`new`的动作（打开对话框）时才显示。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认** — `''`

### 组件

日历视图接受单一类型的子元素：`<field>`。这些字段按给定顺序显示在弹出框中，该弹出框在点击记录（日历事件）时打开。

> **注意**
> 弹出框中的字段为只读。如果`edit`动作可用，则在弹出框中显示`Edit`按钮，以打开可编辑字段的表单视图。

字段节点可具有以下属性：

`name`

要渲染的字段的名称。

- **要求** — 必填
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`widget`

用于表示该字段的微件。所选微件可更改该字段的渲染方式和／或编辑方式。它引用注册到`fields`注册表的Javascript实现（Owl组件）。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`invisible`

指示是否应显示该字段的Python表达式。只要表达式中使用的模型其他字段也在此处声明，就可在表达式中使用它们。

- **要求** — 可选
- **类型** — [Python表达式](#reference-view-architectures-python-expression)
- **默认** — `False`

`options`

为该字段编码选项对象的Python表达式。特别是选项`icon`，允许指定类名，以指定在弹出框中该字段前方显示哪个图标（例如，`fa fa-users`）。如果未给出图标，可设置选项`string`，其值随后用作标签，显示在该字段前方。

- **要求** — 可选
- **类型** — [Python表达式](#reference-view-architectures-python-expression)
- **默认** — `{}`

在日历架构中指定`<field>`还允许通过设置`filters`属性来自定义筛选器侧面板。为此，还提供额外属性：

`filters`

如果设置为真，该字段可用作筛选器，从日历的侧面板进行筛选。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认值** — `False`

`avatar_field`

仅用于关系字段。指定关联模型上字段的名称，以在侧面板过滤器中字段值的前方显示为头像。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`color`

指定使用哪个字段为侧面板过滤器中的复选框着色。默认情况下，使用日历视图的color属性将事件与过滤器中的值匹配。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`write_model`

允许即时创建新的过滤器值。给定的模型随后用作这些过滤器的模型。与`write_field`结合使用。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`write_field`

与`write_model`结合使用，指定给定模型中用于编码过滤器值的字段名称。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`filter_field`

与`write_model`结合使用，指定给定模型中用于编码过滤器状态（是否选中）的字段名称。

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

<a id="activity"></a>

## 活动

Activity视图用于显示与记录关联的活动。数据以图表形式显示，其中记录构成行，活动类型构成列。每行的第一个单元格显示一张代表相应记录的卡片（可自定义，参见`templates`，与[看板](#reference-view-architectures-kanban)十分相似）。点击其他单元格时，将显示该记录同类型所有活动的详细说明。

> **警告**
> Activity视图仅在安装了`mail`模块时可用，且仅适用于继承自`mail.activity.mixin`的模型。

Activity视图的根元素是`<activity>`，它接受以下属性：

`string (mandatory)`

标题，应描述该视图

视图元素可能的子元素包括：

`field`

声明要在活动*逻辑*中使用的字段。如果该字段仅显示在活动视图中，则无需预先声明。

可能的属性包括：

`name (required)`

要获取的字段的名称

`templates`

定义[QWeb模板](../frontend/qweb.md#reference-qweb)模板。为清晰起见，卡片定义可拆分为多个模板，但活动视图*必须*至少定义一个根模板`activity-box`，该模板将为每条记录渲染一次。

活动视图使用基本标准的[javascript qweb](../frontend/qweb.md#reference-qweb-javascript)，并提供以下上下文变量（更多详细信息，请参见[看板](#reference-view-architectures-kanban)）：

`widget`

当前的`ActivityRecord()`，可用于获取一些元信息。这些方法也可直接在模板上下文中使用，无需通过`widget`访问

`record`

一个以所有请求的字段作为其属性的对象。每个字段都有`value`和`raw_value`两个属性

<a id="cohort"></a>

## 同期群

企业版功能

同期群视图用于显示和理解某些数据在一段时间内的变化方式。例如，假设对于某项业务，客户可以订阅某项服务。同期群视图随后可以显示每月的订阅总数，并研究客户离开该服务的比率（流失）。点击单元格时，同期群视图会将您重定向到一个新的动作，在其中您将只能看到该单元格时间区间内包含的记录；此动作包含一个列表视图和一个表单视图。

> **注意**
> 默认情况下，同期群视图将使用与该动作上定义的列表视图和表单视图相同的视图。您可以将列表视图和表单视图传递到该动作的上下文中，以设置／覆盖将使用的视图（要使用的上下文键为`form_view_id`和`list_view_id`）

例如，以下是一个非常简单的同期群视图：

```xml
<cohort string="Subscription" date_start="date_start" date_stop="date" interval="month"/>
```

同期群视图的根元素是<cohort>，它接受以下属性：

`string (mandatory)`

标题，应描述该视图

`date_start (mandatory)`

有效的日期或日期时间字段。该视图将此字段理解为记录的开始日期

`date_stop (mandatory)`

有效的日期或日期时间字段。该视图将此字段理解为记录的结束日期。该字段将决定流失。

`disable_linking (optional)`

设置为`1`可防止将同期群单元格上的点击重定向到列表视图。

`mode (optional)`

描述模式的字符串。应为‘churn’或‘retention’（默认）之一。流失模式将从0%开始并随时间累积，而留存模式将从100%开始并随时间下降。

`timeline (optional)`

描述时间线的字符串。应为‘backward’或‘forward’（默认）之一。前向时间线将显示从date_start到date_stop的数据，而后向时间线将显示从date_stop到date_start的数据（当date_start在未来／大于date_stop时）。

`interval (optional)`

描述时间间隔的字符串。应为‘day’、‘week’、‘month’’（默认）或‘year’。

`measure (optional)`

可聚合的字段。该字段将用于计算每个单元格的值。如果未设置，同期群视图将计算出现次数。

`<field> (optional)`

允许指定特定字段，以便从可用度量中对其进行管理，其主要用途是从可选度量中隐藏字段：

`name (mandatory)`

要在视图中使用的字段的名称。

`string (optional)`

将在同期群视图中用于显示该字段的名称，覆盖该字段的默认python String属性。

`invisible (optional)`

如果为true，该字段既不会出现在活动度量中，也不会出现在可选度量中（对于聚合没有意义的字段很有用，例如不同单位的字段，如€和$字段）。如果该值为域，则在当前行记录的上下文中对该域求值，如果为`True`，则在单元格上设置相应的属性。

`widget (optional)`

字段显示的替代表示形式。

`sample`

如果当前模型未找到任何记录，视图是否应填充一组示例记录。

这些虚假记录对某些字段名称／模型具有启发式规则。例如，模型`res.users`上的字段`display_name`将填充示例人名，而`email`字段将采用`firstname.lastname@sample.demo`的形式。

用户无法与这些数据交互，一旦执行动作（创建记录、添加列等），它们将被丢弃。

- **要求** — 可选
- **类型** — [bool](https://docs.python.org/3/library/functions.html#bool)
- **默认值** — `False`

<a id="grid"></a>

## 网格

企业版功能

### 限制

此视图仍在开发中，可能需要扩展或修改。

- 仅测试了`date`列字段，`selection`和`many2one`名义上已实现并受支持，但尚未测试，`datetime`完全未实现。
- 列单元格几乎不可配置，且必须为数值
- 单元格调整默认处于禁用状态，必须经过配置才能启用
- 由于`fields_view_get`后处理中的限制，`create`、`edit`和`delete` ACL元数据不会自动设置在视图根元素上（获取这些属性的视图类型有一个固定的显式列表）

### 架构

网格视图在此模块中具有自己的架构和附加验证。视图架构如下：

`<grid> (1)`

架构根元素

- 必需的`string`属性
- 可选的`create`、`edit`和`delete`属性
- 可选的`adjustment`和`adjust_name`属性
  `adjustment`可以为`object`或`action`，以指示单元格的调整应通过方法调用还是通过动作执行来完成。`adjust_name`分别提供方法名称和动作ID。
  在这两种情况下，调整参数都作为`grid_adjust`上下文成员提供，在`object`情况下，这些参数还作为位置函数参数提供（连同一个空ID列表）：
  `row_domain`
  匹配已调整单元格整行的域
  `column_field`
  已调整单元格的列名称
  `column_value`
  已调整单元格的列值
  `cell_field`
  已调整单元格的度量字段
  `change`
  单元格旧值与调整后值之间的差值，可能为正或为负
- 可选的`hide_line_total`和`hide_column_total`属性
  `hide_line_total`
  设置为true以隐藏总计行（默认为false）
  `hide_column_total`
  设置为true以隐藏总计列（默认为false）
- 可选的`barchart_total`属性
  `barchart_total`
  设置为`true`以便基于各列总计在网格底部显示条形图（默认为false）。
- 可选的`create_inline`和`display_empty`属性
  `create_inline`
  设置为`true`以便在网格底部显示带有`Add a line`按钮的附加行（默认为false）。当此选项设置为`true`时，控制面板中的`Add a line`按钮将被隐藏。当没有可用数据且未设置`display_empty`时（即显示帮助内容时），将显示控制面板中的`Add a line`按钮，以便用户创建第一条记录。
  `display_empty`
  设置为`true`以便在没有数据时仍继续显示网格（默认为false）。当您希望用户能够持续跟踪当前期间时（因为日期显示在列标题中），这可能很有用。提醒一下，当不存在数据且未设置此属性时，将显示帮助内容而不是网格。

`<button> (0+)`

常规Odoo动作按钮，显示在视图标题中

- 必需的`string`属性（按钮标签）
- 必需的`type`属性，为`object`或`action`之一
  > **注意**
  > 工作流按钮不受支持
- 必需的`name`属性，为要调用的方法的名称，或要执行的动作的ID
- 可选的`context`

服务器回调将获得视图中显示的所有记录ID，或者作为传递给方法的ID（`object`按钮），或者作为上下文的`active_ids`（`action`按钮）

`<field type="row"> (1+)`

行分组字段，如果搜索视图中有分组依据过滤器，将被其替换。

`row`字段在视图中的顺序决定了它们的分组深度：如果第一个字段是`school`，第二个字段是`age`，则记录将首先按`school`分组，并在每个学校内按`age`分组。

`<field type="col"> (1)`

列分组字段。

col字段可包含0个或多个`<range>`元素，这些元素指定可自定义的列范围。`range`元素具有以下必需属性

`name`

可用于通过`grid_range`上下文值覆盖默认范围（默认情况下为第一个）

`string`

范围按钮的标签（用户可见）

`span`

视图中一次显示的所有列跨度的符号名称，可能会触发分页。

对于`date`字段，当前有效的跨度为`week`和`month`。

`step`

一列与上一列／下一列之间步长的符号名称

对于`date`字段，当前唯一有效的跨度为`day`。

`<field type="measure"> (1)`

单元格字段，由`read_group`自动累积。

度量字段可采用`widget`属性来自定义其显示。

### 服务器交互

除可选按钮外，网格视图当前调用两个方法：

- `read_grid`（由该模块在所有模型上提供）以字典形式返回几乎全部网格内容：
  - 行标题是由具有以下键的字典组成的列表：
    `values (required)`
    它映射到一个每个`row`字段都有一个键的字典，这些值*始终*采用`[value, label]`的形式。
    `domain (required)`
    此行源头处任何记录的域，以防在单元格调整期间需要复制记录
  - 列标题是由至少具有一个键的字典组成的列表：
    `values (required)`
    参见行标题值
    `domain (required)`
    参见列域值
    `current (optional)`
    布尔值，标记／高亮某一列
  - 网格数据为列表（行）中的列表（单元格）中的单元格字典列表，每个字典具有以下键：
    `value`
    与该单元格关联的数值
    `domain`
    匹配该单元格记录的域（应视为不透明）
    `size`
    在该单元格中分组的记录数量
    `readonly (optional)`
    一个布尔值，指示此特定单元格不应在客户端编辑
    `classes (optional)`
    要添加到单元格容器（位于单元格的TD与单元格的潜在可编辑元素之间）上的类（字符串形式）列表。
    如果此列表与基类（以`o_grid_cell_`为前缀）之间存在冲突，则忽略此列表中的类。
    请注意，网格数据是*密集*的，如果查询数据库未产生与单元格匹配的分组，单元格将生成一个具有必需键默认值的“空”单元格。
  - `prev`和`next`，可以为假值（无分页），也可以是合并到视图自身上下文中以`read_grid`上一页或下一页的上下文项，应将其视为不透明
- `read_grid_domain(field, range)`（由该模块在所有模型上提供）返回匹配网格当前配置的“跨度”的域。这也由`read_grid`在内部完成，但独立调用以与例如`search_count`或`read_group`分开使用可能有用或必要。
- `adjust_grid`，目前尚无通用实现，其语义可能会随着时间和用例而演变

### 服务器钩子

`read_grid`调用了许多钩子，允许从内部自定义其操作，而无需覆盖整个方法：

`_grid_format_cell(group, cell_field)`

将read_group的输出（逐组）转换为上述格式（作为“网格数据”的一部分）的单元格

`_grid_make_empty_cell(row_domain, column_domain, view_domain)`

生成单元格的空版本（如果没有相应的分组）

`_grid_column_info(name, range)`

基于列类型生成ColumnMetadata对象，存储直接返回的值（作为`read_grid`的一部分）或用于查询并将`read_group`重新格式化为`read_grid`的值：

`grouping`

列的实际分组字段／查询

`domain`

在列字段被分页的情况下应用于`read_group`的域，可以为空列表

`prev and next`

将发送至`read_grid`的上下文分段，用于当前页之前和之后的页面。如果为`False`，则禁用该方向上的分页

`values`

要在“当前页”上显示的列值，每个值都是一个包含以下键的字典：

`values`

将字段名称映射到整个列的值的字典，通常只是`name`->值

`domain`

匹配此特定列的域

`is_current`

`True`表示当前列应在网格中特别标出轮廓，否则为`False`

`format`

如何将该列／类型的格式从`read_group`格式设置为`read_grid`格式（与ColumnInfo中的`values`匹配）

### ACL

- 如果视图不可编辑，则单个单元格将不可编辑
- 如果视图不可创建，则不会显示`Add a Line`按钮（它当前会创建一个新的空记录）

### 上下文键

`grid_range`

如果视图具有多个范围，则选择默认应使用哪个范围

`grid_anchor`

如果适用，用作列范围的默认锚点，而不是`read_grid`定义的默认锚点。

对于日期字段，将围绕其计算初始跨度的参考日期。默认日期锚点为“今天”（采用用户时区）

<a id="gantt"></a>

## Gantt

企业版功能

Gantt视图用于恰当地显示Gantt图表（用于排期）。

gantt视图的根元素为`<gantt/>`，它没有子元素，但可以采用以下属性：

- **string**——字符串（默认值：`''`）仅当打开一个没有名称且目标为‘new’的动作（打开对话框）时，才会显示此视图标题
- **create**——布尔值（默认值：`True`）在视图上禁用／启用记录创建。
- **edit**——布尔值（默认值：`True`）在视图上禁用／启用记录编辑。
- **delete**——布尔值（默认值：`True`）通过**动作**下拉菜单在视图上禁用／启用记录删除。

`date_start (required)`

为每条记录提供事件开始日期时间的字段的名称。

`date_stop (required)`

为每条记录提供事件结束持续时间的字段的名称。

`dependency_field`

提供两条记录之间的依赖关系的`many2many`字段的名称。如果B依赖于A，则`dependency_field`是允许从B获取A的字段。该字段与`dependency_inverted_field`字段均用于在药丸之间绘制依赖箭头并重新排期。

`dependency_inverted_field (required if dependency_field is provided)`

提供与`dependency_field`相反的依赖关系的`many2many`字段的名称。如果B依赖于A，则`dependency_inverted_field`是允许从A获取B的字段。

`color`

用于根据其值对药丸着色的字段的名称

`decoration-{$name}`

[python表达式](https://docs.python.org/3/library/stdtypes.html#boolean-operations-and-or-not)，其求值结果为布尔值

允许根据相应记录的属性更改单元格文本的样式。

`{$name}`可以是以下[bootstrap上下文颜色](https://getbootstrap.com/docs/3.3/components/#available-variations)之一（`danger`、`info`、`secondary`、`success`或`warning`）。

根据相应记录的属性，以行文本样式定义记录的条件显示。

值均为Python表达式。对于每条记录，将以记录的属性作为上下文值对表达式求值，如果为`true`，则将相应样式应用于行。以下是上下文中可用的其他一些值：

- `uid`：当前用户的编号，
- `today`：形式为`YYYY-MM-DD`字符串的当前本地日期，
- `now`：与`today`相同，但附加了当前时间。此值的格式为`YYYY-MM-DD hh:mm:ss`。

```xml
<gantt decoration-info="state == 'draft'"
      decoration-danger="state == 'help_needed'"
      decoration-bf="state == 'busy'">
  ...
</gantt>
```

`default_group_by`

用于对任务分组的字段的名称

`disable_drag_drop`

如果设置为true，则gantt视图将没有任何拖放支持

`consolidation`

用于在记录单元格中显示合并值的字段名称

`consolidation_max`

以“分组依据”字段为键的字典，以及在将单元格显示为红色之前可达到的最大合并值（例如`{"user_id": 100}`）

`consolidation_exclude`

描述任务是否必须从合并中排除的字段的名称，如果设置为true，则会在合并行中显示条纹区域

`create, cell_create, edit, delete, plan`

允许通过将相应属性设置为`false`来*禁*用视图中的相应动作（默认值：`true`）。

- `create`：如果启用，控制面板中将提供`Add`按钮以创建记录。
- `cell_create`：如果启用且`create`已启用，在悬停于时间槽单元格上时将显示“**+**”按钮，以在该槽位上创建新记录。
- `edit`：如果启用，打开的记录将处于编辑模式（因此可编辑）。
- `plan`：如果启用且`edit`已启用，时间槽上将显示“放大镜”按钮，以将未分配的记录计划到该时间槽中。

> **示例**
> 当您不想在gantt视图上创建记录，且模型上要求开始日期和结束日期时，应禁用计划功能，因为将永远找不到任何记录。

`offset`

根据比例，为计算默认期间而添加到今天的单位数。例如：在default_scale为week时偏移量+1将打开下周的gantt视图，在default_scale为month时偏移量-2将打开2个月前的gantt视图。

`progress`

提供记录事件完成百分比的字段的名称，介于0和100之间

`string`

gantt视图的标题

`precision`

指定每个比例中药丸吸附精度的JSON对象。

比例`day`的可能值为（默认值：`hour`）：

- `hour`：记录时间吸附到整小时（例如：7:12变为8:00）
- `hour:half`：记录时间吸附到半小时（例如：7:12变为7:30）
- `hour:quarter`：记录时间吸附到半小时（例如：7:12变为7:15）

比例`week`的可能值为（默认值：`day:half`）：

- `day`：记录时间吸附到整天（例如：上午7:28变为前一天晚上11:59:59，下午10:32变为当天中午12:00）
- `day:half`：记录时间吸附到半小时（例如：上午7:28变为中午12:00）

比例`month`的可能值为（默认值：`day:half`）：

- `day`：记录时间吸附到整天（例如：上午7:28变为前一天晚上11:59:59，下午10:32变为当天中午12:00）
- `day:half`：记录时间吸附到半小时（例如：上午7:28变为中午12:00）

比例`year`始终吸附到整天。

precision属性示例：`{"day": "hour:quarter", "week": "day:half", "month": "day"}`

`total_row`

用于控制是否应显示包含记录总数的行的布尔值。（默认值：`false`）

`collapse_first_level`

用于控制如果按一个字段分组是否可以折叠每一行的布尔值。（默认值：`false`，按两个字段分组时开始折叠）

`display_unavailability`

用于将模型`gantt_unavailability`函数返回的日期在gantt视图内标记为可用的布尔值。记录仍可在其中排期，但其不可用性会在视觉上显示。（默认值：`false`）

`default_scale`

渲染视图时的默认比例。可能的值为（默认值：`month`）：

- `day`
- `week`
- `month`
- `year`

`scales`

此视图允许的比例的逗号分隔列表。默认情况下，允许所有比例。有关此列表中可使用的比例值，请参见`default_scale`。

`templates`

定义[QWeb模板](../frontend/qweb.md#reference-qweb)模板`gantt-popover`，当用户悬停于gantt视图中的某条记录上时使用该模板。

gantt视图使用基本标准的[javascript qweb](../frontend/qweb.md#reference-qweb-javascript)，并提供以下上下文变量：

`widget`

当前的`GanttRow()`，可用于获取一些元信息。无需使用`widget`，也可直接在模板上下文中使用将颜色转换为颜色整数的`getColor`方法。

`on_create`

如果在单击视图上的添加按钮时指定，则启动客户端动作，而不是打开通用对话框。这应包含动作的xmlid（例如：`on_create="%(my_module.my_wizard)d"`

`form_view_id`

当用户创建或编辑记录时要打开的视图。请注意，如果未设置此属性，gantt视图将回退到当前动作中表单视图的编号（如果有）。

`dynamic_range`

如果设置为true，gantt视图将从第一条记录开始，而不是从年／月／日的开头开始。

`pill_label`

如果设置为true，当比例设置为week或month时，时间会出现在药丸标签中。（例如`7:00 AM - 11:00 AM (4h) - DST Task 1`）

`thumbnails`

如果分组是关系字段，这允许在组名称旁边显示缩略图。这需要一个python字典，其键为活动模型上字段的名称。值为相关模型上保存缩略图的字段的名称。

示例：任务具有引用res.users的字段user_id。res.users模型具有保存头像的字段image，则：

```xml
<gantt
   date_start="date_start"
   date_stop="date_stop"
   thumbnails="{'user_id': 'image_128'}"
 >
 </gantt>
```

按user_id分组时，将在名称旁边显示用户头像。

`sample`

如果当前模型没有找到任何记录，视图是否应填充一组示例记录。

这些虚假记录对某些字段名称／模型具有启发式规则。例如，模型`res.users`上的字段`display_name`将填充示例人名，而`email`字段将采用`firstname.lastname@sample.demo`形式。

用户无法与这些数据交互，一旦执行动作（创建记录、添加列等），它们将被丢弃。

- **要求**——可选
- **类型**——[布尔值](https://docs.python.org/3/library/functions.html#bool)
- **默认值**——`False`

<a id="map"></a>

## 地图

企业版功能

此视图能够在地图上显示记录及其之间的路线。记录由图钉表示。它还允许在与记录图钉绑定的弹出窗口中可视化模型的字段。

> **注意**
> 应用视图的模型应包含`res.partner` many2one，因为视图依赖`res.partner`的地址和坐标字段来定位记录。

<a id="api"></a>

### API

该视图使用位置数据平台的API来获取瓦片（地图背景）、执行地理正向编码（将地址转换为一组坐标）并获取路线。该视图实现两种API，即OpenStreetMap和MapBox。默认使用OpenStreetMap，它能够获取[瓦片](https://wiki.openstreetmap.org/wiki/Tile_data_server)并执行[地理正向编码](https://nominatim.org/release-docs/develop/)。此API不需要令牌。一旦在常规设置中提供了有效的[MapBox](https://docs.mapbox.com/api/)令牌，视图就会切换到MapBox API。此API更快，并允许计算路线。可以通过向MapBox[注册](https://account.mapbox.com/auth/signup/)来获取令牌。

### 结构组件

视图的根元素为`<map>`。它可以具有以下属性：

`res_partner`

包含`res.partner` many2one。如果未提供，视图将转而创建空地图。

`default_order`

如果提供了字段，视图将覆盖模型的默认顺序。该字段必须是应用视图的模型的一部分，而不是来自`res.partner`。

`routing`

如果为`1`，则显示记录之间的路线。视图需要有效的MapBox令牌和至少两条已定位的记录（即记录具有`res.partner` many2one，且业务伙伴具有地址或有效坐标）。

`hide_name`

如果为`1`，则从图钉弹出窗口中隐藏名称（默认值：`0`）。

`hide_address`

如果为`1`，则从图钉弹出窗口中隐藏地址（默认值：`0`）。

`hide_title`

如果为`1`，则从图钉列表中隐藏标题（默认值：`0`）。

`panel_title`

用作图钉列表标题显示的字符串。如果未提供，标题为动作的名称，如果视图不在动作中，则为“Items”。

`limit`

要获取的最大记录数（默认值：`80`）。它必须是正整数。

`<map>`元素可以包含多个`<field>`元素。每个`<field>`元素都被解释为图钉弹出窗口中的一行。字段的属性如下：

`name`

要显示的字段。

`string`

要在字段内容之前显示的字符串。可用作描述。

`For example here is a map:`

```xml
<map res_partner="partner_id" default_order="date_begin" routing="1" hide_name="1">
    <field name="partner_id" string="Customer Name"/>
</map>
```

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/user_interface/view_architectures.html
