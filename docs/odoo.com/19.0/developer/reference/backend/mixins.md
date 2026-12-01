---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/backend/mixins.html
source_hash: sha256:a254560401abf9f07f0dd35ad2f13809b0e72bd52fd23bbb2a636b9d902e91fa
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# Mixin和有用的类

Odoo实现了一些有用的类和混合，让您可以轻松地在对象上添加常用行为。本指南将详细介绍其中大多数内容，并提供示例和用例。

<a id="messaging-features"></a>

## 消息传递功能

### 消息传递集成

#### 基础消息传递系统

将消息传递功能集成到您的模型非常容易。只需继承`mail.thread`混合并将消息栏`<chatter/>`元素添加到您的表单视图，即可立即开始运行。消息栏元素支持一些选项来控制表单行为：

- `open_attachments`：默认情况下展开显示附件部分
- `reload_on_attachment`：在添加／删除附件时重新加载表单视图
- `reload_on_follower`：在关注者更新时重新加载表单视图
- `reload_on_post`：在发布新消息时重新加载表单视图

> **示例**
> 让我们创建一个表示商务旅行的简单模型。由于组织这类旅行通常涉及很多人和大量讨论，让我们在该模型上添加对消息交换的支持。

```python
class BusinessTrip(models.Model):
    _name = 'business.trip'
    _inherit = ['mail.thread']
    _description = 'Business Trip'

    name = fields.Char()
    partner_id = fields.Many2one('res.partner', 'Responsible')
    guest_ids = fields.Many2many('res.partner', 'Participants')
```

> 在表单视图中：

```xml
<record id="business_trip_form" model="ir.ui.view">
    <field name="name">business.trip.form</field>
    <field name="model">business.trip</field>
    <field name="arch" type="xml">
        <form string="Business Trip">
            <!-- Your usual form view goes here
            ...
            Then comes chatter integration with options you might want to set -->
            <chatter open_attachments="True"/>
        </form>
    </field>
</record>
```

一旦您在模型上添加了消息栏支持，用户就可以轻松地在模型的任何记录上添加消息或内部备注；其中每一条都会发送通知（消息发送给所有关注者，内部备注发送给员工（*base.group_user*）用户）。如果您的邮件网关和综合地址已正确配置，这些通知将通过电子邮件发送，并且可以直接从您的邮件客户端回复；自动路由系统会将答复路由到正确的主题。

在服务器端，有一些辅助函数可以帮助您轻松地发送消息和管理记录上的关注者：

**发布消息**

`message_post(self, body='', subject=None, message_type='notification', subtype=None, parent_id=False, attachments=None, **kwargs)`

在现有主题中发布新消息，并返回新的mail.message编号。

- **参数** — - **body**([*str*](https://docs.python.org/3/library/stdtypes.html#str)*|**Markup*)–消息的正文。如果是`str`，将被转义。对HTML内容使用`Markup`对象。- **message_type**([*str*](https://docs.python.org/3/library/stdtypes.html#str))–请参阅mail_message.message_type字段- **parent_id**([*int*](https://docs.python.org/3/library/functions.html#int))–通过在私密讨论中将父消息的业务伙伴添加到消息中，来处理对先前消息的回复- **attachments**([*list*](https://docs.python.org/3/library/stdtypes.html#list)*(*[*tuple*](https://docs.python.org/3/library/stdtypes.html#tuple)*(*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*,*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*)**)*)–形如`(name,content)`的附件元组列表，其中内容未经base64编码- **body_is_html**([*bool*](https://docs.python.org/3/library/functions.html#bool))–指示是否应将`body`视为HTML，即使它是`str`。- ****kwargs**–额外的关键字参数将用作新mail.message记录的默认列值
- **返回值** —新创建的mail.message的编号
- **返回类型** —[int](https://docs.python.org/3/library/functions.html#int)

`message_post_with_view(views_or_xmlid, **kwargs):`

使用view_id进行渲染、通过ir.qweb引擎发送邮件／发布消息的辅助方法。此方法是独立的，因为模板和编辑器中没有任何内容允许批量处理视图。当模板处理ir ui视图时，此方法可能会消失。

- **参数** — **record**([*str*](https://docs.python.org/3/library/stdtypes.html#str)*或**ir.ui.view*)–应发送的视图的外部编号或记录

`message_post_with_template(template_id, **kwargs)`

使用模板发送邮件的辅助方法

- **参数** — - **template_id**–用于渲染以创建消息正文的模板的编号- ****kwargs**–用于创建mail.compose.message向导（继承自mail.message）的参数

**接收消息**

当邮件网关处理新电子邮件时，会调用这些方法。这些电子邮件可以是新主题（如果它们通过[别名](#reference-mixins-mail-alias)到达），也可以只是对现有主题的回复。重写它们允许您根据电子邮件本身的某些值在主题的记录上设置值（例如更新日期或电子邮件地址，将抄送地址添加为关注者，等等）。

`message_new(msg_dict, custom_values=None)`

当为给定主题模型接收到新消息时，如果该消息不属于现有主题，则由`message_process`调用。

默认行为是创建相应模型的新记录（基于从消息中提取的一些非常基本的信息）。可以通过重写此方法来实现其他行为。

- **参数** — - **msg_dict**([*dict*](https://docs.python.org/3/library/stdtypes.html#dict))–包含电子邮件详细信息和附件的映射。有关详细信息，请参阅`message_process`和`mail.message.parse`。- **custom_values**([*dict*](https://docs.python.org/3/library/stdtypes.html#dict))–在创建新主题记录时传递给create()的额外字段值的可选字典；请小心，这些值可能会覆盖来自消息的任何其他值
- **返回类型** —[int](https://docs.python.org/3/library/functions.html#int)
- **返回值** —新创建的主题对象的编号

`message_update(msg_dict, update_vals=None)`

当为现有主题接收到新消息时，由`message_process`调用。默认行为是使用从传入电子邮件中获取的`update_vals`更新记录。

可以通过重写此方法来实现其他行为。

- **参数** — - **msg_dict**([*dict*](https://docs.python.org/3/library/stdtypes.html#dict))–包含电子邮件详细信息和附件的映射；有关详细信息，请参阅`message_process`和`mail.message.parse()`。- **update_vals**([*dict*](https://docs.python.org/3/library/stdtypes.html#dict))–包含给定编号的记录要更新的值的字典；如果该字典为None或是空，则不执行写入操作。
- **返回值** —True

**关注者管理**

`message_subscribe(partner_ids=None, channel_ids=None, subtype_ids=None, force=True)`

将业务伙伴添加到记录的关注者。

- **参数** — - **partner_ids**([*list*](https://docs.python.org/3/library/stdtypes.html#list)*(*[*int*](https://docs.python.org/3/library/functions.html#int)*)*)–将订阅该记录的业务伙伴的编号- **channel_ids**([*list*](https://docs.python.org/3/library/stdtypes.html#list)*(*[*int*](https://docs.python.org/3/library/functions.html#int)*)*)–将订阅该记录的频道的编号- **subtype_ids**([*list*](https://docs.python.org/3/library/stdtypes.html#list)*(*[*int*](https://docs.python.org/3/library/functions.html#int)*)*)–频道／业务伙伴将订阅的子类型的编号（如果为`None`，则默认为默认子类型）- **force**–如果为True，则在使用参数中给定的子类型创建新的关注者之前删除现有关注者
- **返回值** —成功／失败
- **返回类型** —[bool](https://docs.python.org/3/library/functions.html#bool)

`message_unsubscribe(partner_ids=None, channel_ids=None)`

从记录的关注者中删除业务伙伴。

- **参数** — - **partner_ids**([*list*](https://docs.python.org/3/library/stdtypes.html#list)*(*[*int*](https://docs.python.org/3/library/functions.html#int)*)*)–将订阅该记录的业务伙伴的编号- **channel_ids**([*list*](https://docs.python.org/3/library/stdtypes.html#list)*(*[*int*](https://docs.python.org/3/library/functions.html#int)*)*)–将订阅该记录的频道的编号
- **返回值** —True
- **返回类型** —[bool](https://docs.python.org/3/library/functions.html#bool)

`message_unsubscribe_users(user_ids=None)`

使用用户的message_subscribe上的封装。

- **参数** —**user_ids**([*list*](https://docs.python.org/3/library/stdtypes.html#list)*(*[*int*](https://docs.python.org/3/library/functions.html#int)*)*)–将取消订阅该记录的用户的编号；如果为None，则改为取消订阅当前用户。
- **返回值** —True
- **返回类型** —[bool](https://docs.python.org/3/library/functions.html#bool)

#### 记录更改

`mail`模块在字段上添加了一个强大的跟踪系统，允许您在记录的消息栏中记录对特定字段的更改。要向字段添加跟踪，只需将tracking属性设置为True。

> **示例**
> 让我们跟踪商务旅行的名称和负责人的更改：

```python
class BusinessTrip(models.Model):
    _name = 'business.trip'
    _inherit = ['mail.thread']
    _description = 'Business Trip'

    name = fields.Char(tracking=True)
    partner_id = fields.Many2one('res.partner', 'Responsible',
                                 tracking=True)
    guest_ids = fields.Many2many('res.partner', 'Participants')
```

> 从现在开始，旅行名称或负责人的每次更改都会在记录上记录一条备注。`name`字段也将显示在通知中，以便为通知提供更多上下文（即使名称没有更改）。

#### 子类型

子类型让您可以对消息进行更精细的控制。子类型充当通知的分类系统，允许文档的订阅者自定义他们希望接收的通知的子类型。

子类型作为数据在您的模块中创建；该模型具有以下字段：

`name (mandatory) - Char`

子类型的名称，将显示在通知自定义弹出窗口中

`description - Char`

将添加到为此子类型发布的消息中的描述。如果为空，则将添加名称

`internal - Boolean`

具有内部子类型的消息将仅对员工可见，即`base.group_user`组的成员

`parent_id - Many2one`

用于自动订阅的链接子类型；例如项目子类型通过此链接与任务子类型链接。当有人订阅项目时，他将使用通过父子类型找到的子类型订阅该项目的所有任务

`relation_field - Char`

作为示例，在链接项目和任务子类型时，关系字段是任务的project_id字段

`res_model - Char`

子类型适用的模型；如果为False，则此子类型适用于所有模型

`default - Boolean`

订阅时是否默认激活子类型

`sequence - Integer`

用于在通知自定义弹出窗口中对子类型排序

`hidden - Boolean`

子类型是否在通知自定义弹出窗口中隐藏

将子类型与字段跟踪结合使用，可以根据用户可能感兴趣的内容订阅不同类型的通知。为此，您可以重写`_track_subtype()`函数：

`_track_subtype(init_values)`

根据已更新的值，给出由记录上的更改触发的子类型。

- **参数** —**init_values**([*dict*](https://docs.python.org/3/library/stdtypes.html#dict))–记录的原始值；字典中仅存在已修改的字段
- **返回值** —子类型的完整外部编号，如果未触发子类型则为False

> **示例**
> 让我们在示例类上添加一个`state`字段，并在该字段更改值时触发具有特定子类型的通知。
>
> 首先，让我们定义我们的子类型：

```xml
<record id="mt_state_change" model="mail.message.subtype">
    <field name="name">Trip confirmed</field>
    <field name="res_model">business.trip</field>
    <field name="default" eval="True"/>
    <field name="description">Business Trip confirmed!</field>
</record>
```

> 然后，我们需要重写`track_subtype()`函数。跟踪系统调用此函数，以根据当前应用的更改来了解应使用哪个子类型。在我们的示例中，当`state`字段从*draft*变为*confirmed*时，我们希望使用我们崭新的子类型：

```python
class BusinessTrip(models.Model):
    _name = 'business.trip'
    _inherit = ['mail.thread']
    _description = 'Business Trip'

    name = fields.Char(tracking=True)
    partner_id = fields.Many2one('res.partner', 'Responsible',
                                 tracking=True)
    guest_ids = fields.Many2many('res.partner', 'Participants')
    state = fields.Selection([('draft', 'New'), ('confirmed', 'Confirmed')],
                             tracking=True)

    def _track_subtype(self, init_values):
        # init_values contains the modified fields' values before the changes
        #
        # the applied values can be accessed on the record as they are already
        # in cache
        self.ensure_one()
        if 'state' in init_values and self.state == 'confirmed':
            return self.env.ref('my_module.mt_state_change')
        return super(BusinessTrip, self)._track_subtype(init_values)
```

#### 自定义通知

在向关注者发送通知时，在模板中添加按钮以允许直接从电子邮件进行快速操作会非常有用。即使是一个直接链接到记录的表单视图的简单按钮也可能有用；但在大多数情况下，您不希望向门户用户显示这些按钮。

通知系统允许通过以下方式自定义通知模板：

- 显示*访问按钮*：这些按钮在通知电子邮件顶部可见，并允许收件人直接访问记录的表单视图
- 显示*关注按钮*：这些按钮允许收件人直接从记录快速订阅
- 显示*取消关注按钮*：这些按钮允许收件人直接从记录快速取消订阅
- 显示*自定义动作按钮*：这些按钮是对特定路由的调用，允许您直接从电子邮件提供一些有用的动作（例如将潜在客户转换为商机，为费用经理验证费用表，等等）。

这些按钮设置可以应用于不同的组，您可以通过重写`_notify_get_groups`函数自行定义这些组。

`_notify_get_groups(message, groups)`

根据已更新的值，给出由记录上的更改触发的子类型。

- **参数** — - **message**(*记录*)–当前正在发送的`mail.message`记录- **groups**([*list*](https://docs.python.org/3/library/stdtypes.html#list)*(*[*tuple*](https://docs.python.org/3/library/stdtypes.html#tuple)*)*)–形如（group_name，group_func，group_data）的元组列表，其中：`group_name`是仅用于能够重写和操作组的标识符。默认组为`user`（与员工用户关联的收件人）、`portal`（与门户用户关联的收件人）和`customer`（与任何用户均无关联的收件人）。重写使用的一个示例是添加与res.groups关联的组，例如人事专员，以便为他们设置特定的动作按钮。`group_func`是接受业务伙伴记录作为参数的函数指针。此方法将应用于收件人，以了解他们是否属于给定组。仅保留第一个匹配的组。评估顺序为列表顺序。`group_data`是包含通知电子邮件参数的字典，具有以下可能的键值：-`has_button_access`是否在电子邮件中显示访问〈文档〉。新组默认为True，门户／客户为False。-`button_access`包含按钮网址和标题的字典-`has_button_follow`是否在电子邮件中显示关注（如果收件人当前未关注该主题）。新组默认为True，门户／客户为False。-`button_follow`包含按钮网址和标题的字典-`has_button_unfollow`是否在电子邮件中显示取消关注（如果收件人当前正在关注该主题）。新组默认为True，门户／客户为False。-`button_unfollow`包含按钮网址和标题的字典-`actions`要在通知电子邮件中显示的动作按钮列表。每个动作是包含按钮网址和标题的字典。
- **返回值** —子类型的完整外部编号，如果未触发子类型则为False

动作列表中的网址可以通过调用`_notify_get_action_link()`函数自动生成：

`_notify_get_action_link(self, link_type, **kwargs)`

在当前记录上为给定类型生成链接（或者，如果设置了kwargs `model`和`res_id`，则在特定记录上生成链接）。

- **参数** — **link_type**（[*str*](https://docs.python.org/3/library/stdtypes.html#str)）– 要生成的链接类型；可以是以下任一值：`view`到记录的表单视图的链接`assign`将已登录用户分配到记录的`user_id`字段（如果存在）`follow`顾名思义`unfollow`顾名思义`method`在记录上调用方法；方法的名称应作为kwarg `method`提供`new`为新记录打开空表单视图；您可以通过在kwarg `action_id`中提供其编号（数据库编号或完全解析的外部编号）来指定特定动作
- **返回** — 为该记录所选类型的链接
- **返回类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

> **示例**
> 让我们向Business Trip状态变更通知添加自定义按钮；此按钮将把状态重置为Draft，并且仅对（虚构的）组Travel Manager（`business.group_trip_manager`）的成员可见
>
> ```python
class BusinessTrip(models.Model):
    _name = 'business.trip'
    _inherit = ['mail.thread', 'mail.alias.mixin']
    _description = 'Business Trip'

    # Pevious code goes here

    def action_cancel(self):
        self.write({'state': 'draft'})

    def _notify_get_groups(self, message, groups):
        """ Handle Trip Manager recipients that can cancel the trip at the last
        minute and kill all the fun. """
        groups = super(BusinessTrip, self)._notify_get_groups(message, groups)

        self.ensure_one()
        if self.state == 'confirmed':
            app_action = self._notify_get_action_link('method',
                                method='action_cancel')
            trip_actions = [{'url': app_action, 'title': _('Cancel')}]

        new_group = (
            'group_trip_manager',
            lambda partner: any(
                user.sudo().has_group('business.group_trip_manager')
                for user in partner.user_ids
            ),
            {'actions': trip_actions},
        )

        return [new_group] + groups
```
>
> 请注意，我本可以在此方法之外定义我的求值函数，并定义全局函数来代替lambda，但为了在这些有时可能很枯燥的文档文件中更简洁、更少冗长，我选择前者而不是后者。

#### 覆盖默认值

有多种方法可以自定义`mail.thread`模型的行为，包括（但不限于）：

`_mail_post_access - Model attribute`

能够在模型上发布消息所需的访问权限；默认需要`write`访问权限，也可以设置为`read`

`Context keys:`

这些上下文键可用于在调用`create()`或`write()`（或任何其他可能有用的方法）期间，在一定程度上控制`mail.thread`功能，例如自动订阅或字段跟踪。

- `mail_create_nosubscribe`：在创建或message_post时，不要将当前用户订阅到记录主题
- `mail_create_nolog`：在创建时，不要记录自动的‘<Document> created’消息
- `mail_notrack`：在创建和写入时，不执行创建消息的值跟踪
- `tracking_disable`：在创建和写入时，不执行任何MailThread功能（自动订阅、跟踪、发布等）
- `mail_auto_delete`：自动删除邮件通知；默认为True
- `mail_notify_force_send`：如果要发送的电子邮件通知少于50封，则直接发送，而不是使用队列；默认为True
- `mail_notify_user_signature`：在电子邮件通知中添加当前用户签名；默认为True

### 邮件别名

别名是可配置的电子邮件地址，这些地址链接到特定记录（该记录通常继承`mail.alias.mixin`模型），在通过电子邮件联系时会创建新记录。它们是让系统从外部可访问的简便方法，允许用户或客户快速在数据库中创建记录，而无需直接连接到Odoo。

#### 别名与传入邮件网关

有些人出于同样的目的使用传入邮件网关。要使用别名，您仍然需要正确配置的邮件网关，然而单个通配域名就足够了，因为所有路由都将在Odoo内部完成。别名相比邮件网关有几个优势：

- `Easier to configure`
  - 单个传入网关可供多个别名使用；这避免了必须在您的域名上配置多个电子邮件（所有配置都在Odoo内部完成）
  - 配置别名无需System访问权限
- `More coherent`
  - 可在相关记录上配置，而不是在设置子菜单中
- `Easier to override server-side`
  - Mixin模型从一开始就构建为可扩展，允许您比使用邮件网关更轻松地从传入电子邮件中提取有用数据。

#### 别名支持集成

别名通常在父模型上配置，在通过电子邮件联系时将创建特定记录。例如，Project有用于创建任务或问题的别名，Sales Team有用于生成潜在客户的别名。

> **注意**
> 由别名创建的模型**必须**继承`mail_thread`模型。

通过继承`mail.alias.mixin`来添加别名支持；此mixin将为创建的父类的每条记录生成一条新的`mail.alias`记录（例如，每个`project.project`记录在创建时初始化其`mail.alias`记录）。

> **注意**
> 别名也可以手动创建，并由简单的[`Many2one`](./orm.md#odoo.fields.Many2one)字段支持。本指南假设您希望与别名的自动创建、特定于记录的默认值等进行更完整的集成。

与`mail.thread`继承不同，`mail.alias.mixin`**需要**一些特定的重写才能正常工作。这些重写将指定所创建别名的值，例如它必须创建的记录种类，以及这些记录根据父对象可能具有的一些默认值：

`_get_alias_model_name(vals)`

返回别名的模型名称。不是对现有记录回复的传入电子邮件将导致创建此别名模型的新记录。该值可能取决于`vals`，即在此模型的记录创建时传递给`create`的值字典。

- **参数** — **dict**（*vals*）– 将持有别名的新创建记录的值
- **返回** — 模型名称
- **返回类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`_get_alias_values()`

返回用于创建别名的值，或在其创建后写入别名的值。虽然并非完全强制，但通常需要通过在别名的`alias_defaults`字段中设置默认字典，以确保新创建的记录将链接到别名的父级（即在正确的项目中创建的任务）。

- **返回** — 将写入新别名的值字典
- **返回类型** — [dict](https://docs.python.org/3/library/stdtypes.html#dict)

`_get_alias_values()`重写特别有趣，因为它允许您轻松修改别名的行为。在可以在别名上设置的字段中，以下字段特别值得关注：

`alias_name - Char`

电子邮件别名的名称，例如，如果您想捕获发送到<[jobs@example.odoo.com](mailto:jobs%40example.odoo.com)>的电子邮件，则为‘jobs’

`alias_user_id - Many2one (res.users)`

在收到发送到此别名的电子邮件时创建的记录的所有者；如果未设置此字段，系统将尝试根据发件人（From）地址找到合适的所有者，或者如果没有为该地址找到系统用户，则将使用Administrator帐户

`alias_defaults - Text`

Python字典，将被求值以在为此别名创建新记录时提供默认值

`alias_force_thread_id - Integer`

线程（记录）的可选编号，所有传入消息都将附加到该线程，即使它们并未回复它；如果设置，这将完全禁用新记录的创建

`alias_contact - Selection`

使用mailgateway在文档上发布消息的策略

- *everyone*：每个人都可以发布
- *partners*：仅限经过身份验证的业务伙伴
- *followers*：仅限相关文档的关注者或所关注频道的成员

请注意，别名使用了[委托继承](./orm.md#reference-orm-inheritance)，这意味着虽然别名存储在另一个表中，但您可以直接从父对象访问所有这些字段。这允许您从记录的表单视图轻松配置别名。

> **示例**
> 让我们在商务差旅类上添加别名，以便通过电子邮件即时创建费用。
>
> ```python
class BusinessTrip(models.Model):
    _name = 'business.trip'
    _inherit = ['mail.thread', 'mail.alias.mixin']
    _description = 'Business Trip'

    name = fields.Char(tracking=True)
    partner_id = fields.Many2one('res.partner', 'Responsible',
                                 tracking=True)
    guest_ids = fields.Many2many('res.partner', 'Participants')
    state = fields.Selection([('draft', 'New'), ('confirmed', 'Confirmed')],
                             tracking=True)
    expense_ids = fields.One2many('business.expense', 'trip_id', 'Expenses')
    alias_id = fields.Many2one('mail.alias', string='Alias', ondelete="restrict",
                               required=True)

    def _get_alias_model_name(self, vals):
    """ Specify the model that will get created when the alias receives a message """
        return 'business.expense'

    def _get_alias_values(self):
    """ Specify some default values that will be set in the alias at its creation """
        values = super(BusinessTrip, self)._get_alias_values()
        # alias_defaults holds a dictionary that will be written
        # to all records created by this alias
        #
        # in this case, we want all expense records sent to a trip alias
        # to be linked to the corresponding business trip
        values['alias_defaults'] = {'trip_id': self.id}
        # we only want followers of the trip to be able to post expenses
        # by default
        values['alias_contact'] = 'followers'
        return values

class BusinessExpense(models.Model):
    _name = 'business.expense'
    _inherit = ['mail.thread']
    _description = 'Business Expense'

    name = fields.Char()
    amount = fields.Float('Amount')
    trip_id = fields.Many2one('business.trip', 'Business Trip')
    partner_id = fields.Many2one('res.partner', 'Created by')
```
>
> 我们希望我们的别名可以从商务差旅的表单视图轻松配置，因此让我们将以下内容添加到我们的表单视图中：
>
> ```xml
<page string="Emails">
    <group name="group_alias">
        <label for="alias_name" string="Email Alias"/>
        <div name="alias_def">
            <!-- display a link while in view mode and a configurable field
            while in edit mode -->
            <field name="alias_id" class="oe_read_only oe_inline"
                    string="Email Alias" required="0"/>
            <div class="oe_edit_only oe_inline" name="edit_alias"
                 style="display: inline;" >
                <field name="alias_name" class="oe_inline"/>
                @
                <field name="alias_domain" class="oe_inline" readonly="1"/>
            </div>
        </div>
        <field name="alias_contact" class="oe_inline"
                string="Accept Emails From"/>
    </group>
</page>
```
>
> 现在我们可以直接从表单视图更改别名地址，并更改谁可以向该别名发送电子邮件。
>
> 然后我们可以在费用模型上重写`message_new()`，以在创建费用时从我们的电子邮件中获取值：
>
> ```python
class BusinessExpense(models.Model):
    # Previous code goes here
    # ...

    def message_new(self, msg, custom_values=None):
        """ Override to set values according to the email.

        In this simple example, we simply use the email title as the name
        of the expense, try to find a partner with this email address and
        do a regex match to find the amount of the expense."""
        name = msg_dict.get('subject', 'New Expense')
        # Match the last occurrence of a float in the string
        # Example: '50.3 bar 34.5' becomes '34.5'. This is potentially the price
        # to encode on the expense. If not, take 1.0 instead
        amount_pattern = '(\d+(\.\d*)?|\.\d+)'
        expense_price = re.findall(amount_pattern, name)
        price = expense_price and float(expense_price[-1][0]) or 1.0
        # find the partner by looking for it's email
        partner = self.env['res.partner'].search([('email', 'ilike', email_address)],
                                                 limit=1)
        defaults = {
            'name': name,
            'amount': price,
            'partner_id': partner.id
        }
        defaults.update(custom_values or {})
        res = super(BusinessExpense, self).message_new(msg, custom_values=defaults)
        return res
```

### 活动跟踪

活动是用户必须在文档上采取的行动，例如拨打电话或组织会议。活动随mail模块提供，因为它们集成在消息栏中，但*不与mail.thread捆绑*。活动是`mail.activity`类的记录，具有类型（`mail.activity.type`）、名称、描述、计划时间（以及其他）。待处理活动在消息栏小部件的消息历史记录上方可见。

您可以使用对象上的`mail.activity.mixin`类来集成活动。消息栏随后将在表单视图中显示它们，而`kanban_activity`小部件可以通过字段`activity_ids`在记录的看板视图中显示它们。

> **示例**
> 组织商务差旅是一个繁琐的过程，跟踪所需的活动（如订购机票或前往机场的出租车）可能很有用。为此，我们将在模型上添加活动mixin，并在差旅的消息历史记录中显示下一个计划的活动。
>
> ```python
class BusinessTrip(models.Model):
    _name = 'business.trip'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'Business Trip'

    name = fields.Char()
    # [...]
```
>
> 我们修改差旅的表单视图以显示其下一个活动：
>
> ```xml
<record id="business_trip_form" model="ir.ui.view">
    <field name="name">business.trip.form</field>
    <field name="model">business.trip</field>
    <field name="arch" type="xml">
        <form string="Business Trip">
            <!-- Your usual form view goes here -->
            <chatter/>
        </form>
    </field>
</record>
```

您可以在以下模型中找到集成的具体示例：

- `crm.lead`，在CRM（*crm*）应用中
- `sale.order`，在销售（*sale*）应用中
- `project.task`，在项目（*project*）应用中

<a id="website-features"></a>

## 网站功能

### 访客跟踪

`utm.mixin`类可用于通过指向指定资源的链接中的参数来跟踪在线营销／传播活动。该mixin向您的模型添加3个字段：

- `campaign_id`：指向`utm.campaign`对象的[`Many2one`](./orm.md#odoo.fields.Many2one)字段（即Christmas_Special、Fall_Collection等）
- `source_id`：指向`utm.source`对象的[`Many2one`](./orm.md#odoo.fields.Many2one)字段（即Search Engine、mailing list等）
- `medium_id`：指向`utm.medium`对象的[`Many2one`](./orm.md#odoo.fields.Many2one)字段（即Snail Mail、e-Mail、social network update等）

这些模型只有一个字段`name`（即它们仅用于区分活动，但没有任何特定行为）。

一旦客户使用在网址中设置了这些参数（即[https://www.odoo.com/?campaign_id=mixin_talk&source_id=www.odoo.com&medium_id=website](https://www.odoo.com/?campaign_id=mixin_talk&source_id=www.odoo.com&medium_id=website)）访问您的网站，就会针对这些参数在访客的网站中设置三个Cookie。一旦从网站创建了继承utm.mixin的对象（即潜在客户表单、工作申请等），utm.mixin代码就会启动并从Cookie中获取值以将其设置到新记录中。完成此操作后，在定义报表和视图（分组等）时，您就可以像使用任何其他字段一样使用活动／来源／媒介字段。

要扩展此行为，只需向简单模型添加关系字段（该模型应支持*快速创建*（即使用单个`name`值调用`create()`）），并扩展函数`tracking_fields()`：

```python
class UtmMyTrack(models.Model):
    _name = 'my_module.my_track'
    _description = 'My Tracking Object'

    name = fields.Char(string='Name', required=True)


class MyModel(models.Models):
    _name = 'my_module.my_model'
    _inherit = ['utm.mixin']
    _description = 'My Tracked Object'

    my_field = fields.Many2one('my_module.my_track', 'My Field')

    @api.model
    def tracking_fields(self):
        result = super(MyModel, self).tracking_fields()
        result.append([
        # ("URL_PARAMETER", "FIELD_NAME_MIXIN", "NAME_IN_COOKIES")
            ('my_field', 'my_field', 'odoo_utm_my_field')
        ])
        return result
```

这将告诉系统创建名为*odoo_utm_my_field*的Cookie，其值为在网址参数`my_field`中找到的值；一旦通过网站表单的调用创建了此模型的新记录，`utm.mixin`的`create()`方法的通用重写将从Cookie中获取此字段的默认值（如果`my_module.my_track`记录尚不存在，将即时创建）。

您可以在以下模型中找到集成的具体示例：

- `crm.lead`，在CRM（*crm*）应用中
- `hr.applicant`，在招聘流程（*hr_recruitment*）应用中
- `helpdesk.ticket`，在帮助台（*helpdesk* - 仅Odoo企业版）应用中

### 网站可见性

您可以相当轻松地在任何记录上添加网站可见性切换。虽然此mixin手动实现起来相当容易，但它是继`mail.thread`继承之后最常用的；证明了它的有用性。此mixin的典型用例是任何具有前端页面的对象；能够控制页面的可见性允许您在编辑页面时从容操作，并且仅在满意时发布。

要包含该功能，您只需继承`website.published.mixin`：

```python
class BlogPost(models.Model):
    _name = "blog.post"
    _description = "Blog Post"
    _inherit = ['website.published.mixin']
```

此mixin在您的模型上添加2个字段：

- `website_published`：表示发布状态的[`Boolean`](./orm.md#odoo.fields.Boolean)字段
- `website_url`：表示访问对象的网址的[`Char`](./orm.md#odoo.fields.Char)字段

请注意，最后一个字段是计算字段，必须为您的类实现：

```python
def _compute_website_url(self):
    for blog_post in self:
        blog_post.website_url = "/blog/%s" % (log_post.blog_id)
```

一旦该机制就位，您只需调整前端和后端视图以使其可访问。在后端，在按钮框中添加按钮通常是可行的方法：

```xml
<button class="oe_stat_button" name="website_publish_button"
    type="object" icon="fa-globe">
    <field name="website_published" widget="website_button"/>
</button>
```

在前端，需要进行一些安全检查，以避免向网站访客显示‘Editing’按钮：

```xml
<div id="website_published_button" class="float-right"
     groups="base.group_website_publisher"> <!-- or any other meaningful group -->
    <t t-call="website.publish_management">
      <t t-set="object" t-value="blog_post"/>
      <t t-set="publish_edit" t-value="True"/>
      <t t-set="action" t-value="'blog.blog_post_action'"/>
    </t>
</div>
```

请注意，您必须将对象作为变量`object`传递给模板；在此示例中，`blog.post`记录作为`blog_post`变量传递给`qweb`渲染引擎，必须将此指定给发布管理模板。`publish_edit`变量允许前端按钮链接到后端（允许您轻松地从前端切换到后端，反之亦然）；如果设置，您必须在`action`变量中指定要在后端调用的动作的完整外部编号（请注意，该模型必须存在表单视图）。

动作`website_publish_button`在mixin中定义，并使其行为适应您的对象：如果该类具有有效的`website_url`计算函数，当用户点击按钮时，用户将被重定向到前端；用户随后可以直接从前端发布页面。这确保不会意外发生在线发布。如果没有计算函数，则仅触发布尔值`website_published`。

### 网站元数据

这个简单的mixin让您可以轻松地在前端页面中注入元数据。

```python
class BlogPost(models.Model):
    _name = "blog.post"
    _description = "Blog Post"
    _inherit = ['website.seo.metadata', 'website.published.mixin']
```

此mixin在您的模型上添加3个字段：

- `website_meta_title`：允许您为页面设置附加标题的[`Char`](./orm.md#odoo.fields.Char)字段
- `website_meta_description`：包含页面简短描述的[`Char`](./orm.md#odoo.fields.Char)字段（有时用于搜索引擎结果中）
- `website_meta_keywords`：包含一些关键字的[`Char`](./orm.md#odoo.fields.Char)字段，这些关键字有助于搜索引擎更精确地对您的页面进行分类；“Promote”工具将帮助您轻松选择词汇相关的关键字

这些字段可在前端使用编辑器工具栏中的“Promote”工具进行编辑。设置这些字段有助于搜索引擎更好地索引您的页面。请注意，搜索引擎并非仅根据这些元数据确定其结果；最佳的搜索引擎优化实践仍应是获得可靠来源的引用。

<a id="others"></a>

## 其他

### 客户评分

评分混合允许发送电子邮件以请求客户评分、在看板流程中自动转换以及汇总您的评分统计信息。

#### 在您的模型上添加评分

要添加评分支持，只需继承`rating.mixin`模型：

```python
class MyModel(models.Models):
    _name = 'my_module.my_model'
    _inherit = ['rating.mixin', 'mail.thread']

    user_id = fields.Many2one('res.users', 'Responsible')
    partner_id = fields.Many2one('res.partner', 'Customer')
```

该混合的行为会适应您的模型：

- `rating.rating`记录将链接到您的模型的`partner_id`字段（如果存在该字段）。
  - 如果您使用除`partner_id`之外的其他字段，可以使用函数`rating_get_partner_id()`覆盖此行为。
- `rating.rating`记录将链接到您的模型的`user_id`字段的业务伙伴（如果存在该字段）（即被评分的业务伙伴）。
  - 如果您使用除`user_id`之外的其他字段，可以使用函数`rating_get_rated_partner_id()`覆盖此行为（请注意，该函数必须返回`res.partner`，对于`user_id`，系统会自动获取用户的业务伙伴）。
- 消息栏历史记录将显示评分事件（如果您的模型继承自`mail.thread`）。

#### 通过电子邮件发送评分请求

如果您希望发送电子邮件以请求评分，只需生成一封包含指向评分对象的链接的电子邮件即可。一个非常基本的电子邮件模板可能如下所示：

```xml
<record id="rating_my_model_email_template" model="mail.template">
            <field name="name">My Model: Rating Request</field>
            <field name="email_from">${object.rating_get_rated_partner_id().email or '' | safe}</field>
            <field name="subject">Service Rating Request</field>
            <field name="model_id" ref="my_module.model_my_model"/>
            <field name="partner_to" >${object.rating_get_partner_id().id}</field>
            <field name="auto_delete" eval="True"/>
            <field name="body_html"><![CDATA[ % set access_token = object.rating_get_access_token() <p>Hi,</p> <p>How satsified are you?</p> <ul> <li><a href="/rate/${access_token}/5">Satisfied</a></li> <li><a href="/rate/${access_token}/3">Okay</a></li> <li><a href="/rate/${access_token}/1">Dissatisfied</a></li> </ul>]]></field>
</record>
```

您的客户随后将收到一封电子邮件，其中包含指向简单网页的链接，允许他们就与您的用户的互动提供反馈（包括自由文本反馈消息）。

然后，您可以通过为评分定义一个动作，相当轻松地将您的评分与您的表单视图集成：

```xml
<record id="rating_rating_action_my_model" model="ir.actions.act_window">
    <field name="name">Customer Ratings</field>
    <field name="res_model">rating.rating</field>
    <field name="view_mode">kanban,pivot,graph</field>
    <field name="domain">[('res_model', '=', 'my_module.my_model'), ('res_id', '=', active_id), ('consumed', '=', True)]</field>
</record>

<record id="my_module_my_model_view_form_inherit_rating" model="ir.ui.view">
    <field name="name">my_module.my_model.view.form.inherit.rating</field>
    <field name="model">my_module.my_model</field>
    <field name="inherit_id" ref="my_module.my_model_view_form"/>
    <field name="arch" type="xml">
        <xpath expr="//div[@name='button_box']" position="inside">
            <button name="%(rating_rating_action_my_model)d" type="action"
                    class="oe_stat_button" icon="fa-smile-o">
                <field name="rating_count" string="Rating" widget="statinfo"/>
            </button>
        </xpath>
    </field>
</record>
```

请注意，评分有默认视图（看板、透视表、图表），可让您快速总览您的客户评分。

您可以在以下模型中找到集成的具体示例：

- `project.task`在项目（*rating_project*）应用中
- `helpdesk.ticket`在帮助台（*helpdesk*——仅限Odoo企业版）应用中

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/backend/mixins.html
