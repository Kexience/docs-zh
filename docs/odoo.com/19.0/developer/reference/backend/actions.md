---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/backend/actions.html
source_hash: sha256:5042d787062f8489d77cee1f151173da2a6d25e3a6a093bad9cba0e5df555db6
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

<a id="actions"></a>

# 动作

动作定义系统响应用户操作的响应行为：登录、动作按钮、选择一张发票，……

动作可以存储在数据库中，也可以作为字典直接返回，例如在按钮方法中。所有动作共享两个必填属性：

`type`

当前动作的类别，决定可以使用哪些字段以及如何解释该动作

`name`

动作的简短用户可读描述，可能会显示在客户端界面中

客户端可以通过 4 种形式获取动作：

- `False`
  如果当前有任何动作对话框处于打开状态，则将其关闭
- `A string`
  如果有匹配的[客户端动作](#reference-actions-client)，则解释为客户端动作的标记，否则视为数字
- `A number`
  从数据库中读取相应的动作记录，可以是数据库标识符，也可以是[外部标识](../../glossary.md#term-external-id)
- `A dictionary`
  视为客户端动作描述符并执行

<a id="bindings"></a>

## 绑定

除两个必填属性外，所有动作还共享*可选*属性，用于在任意模型的上下文菜单中展示动作：

`binding_model_id`

指定该动作绑定的模型

> **注意**
> 对于服务器动作，请使用 `model_id`。

`binding_type`

指定绑定类型，主要决定该动作将出现在哪个上下文菜单下

`action (default)`

指定该动作将出现在绑定模型的动作上下文菜单中。

`report`

指定该动作将出现在绑定模型的打印上下文菜单中。

`binding_view_types`

以逗号分隔的视图类型列表，动作将在这些类型的上下文菜单中出现，主要为“list”与／或“form”。默认为 `list,form`（列表与表单）

<a id="window-actions-ir-actions-act-window"></a>

## 窗口动作（`ir.actions.act_window`）

最常见的动作类型，用于通过[视图](../user_interface/view_records.md)展示模型的可视化：窗口动作定义模型（以及可能该模型的特定记录）的一组视图类型（以及可能的特定视图）。

其字段如下：

`res_model`

要展示视图的模型

`views`

`(view_id, view_type)` 二元组列表。每对中的第二个元素是视图的类别（list、form、graph，……），第一个是可选的数据库标识（或 `False`）。如果未提供标识，客户端应为请求的模型获取指定类型的默认视图（`fields_view_get()` 会自动完成）。列表中的第一种类型是默认视图类型，执行动作时将默认打开。列表中每种视图类型最多应出现一次

`res_id (optional)`

如果默认视图为 `form`，指定要加载的记录（否则应创建新记录）

`search_view_id (optional)`

`(id, name)` 二元组，`id` 是要为该动作加载的特定搜索视图的数据库标识。默认为获取该模型的默认搜索视图

`target (optional)`

视图应在主内容区域（`current`）、全屏模式（`fullscreen`）还是对话框／弹出框（`new`）中打开。使用 `main` 代替 `current` 可清除面包屑导航。默认为 `current`。

`context (optional)`

要传递给视图的附加上下文数据

`domain (optional)`

要隐式添加到所有视图搜索查询的过滤域

`limit (optional)`

列表中默认显示的记录数量。网页客户端中默认为 80

例如，要以列表视图和表单视图打开客户（设置了 `customer` 标记的业务伙伴）：

```
{
    "type": "ir.actions.act_window",
    "res_model": "res.partner",
    "views": [[False, "list"], [False, "form"]],
    "domain": [["customer", "=", true]],
}
```

或在新对话框中打开特定产品（另行获取）的表单视图：

```
{
    "type": "ir.actions.act_window",
    "res_model": "product.product",
    "views": [[False, "form"]],
    "res_id": a_product_id,
    "target": "new",
}
```

数据库中的窗口动作有一些不同的字段，客户端应忽略，主要用于组合 `views` 列表：

`view_mode (default= list,form )`

以逗号分隔的视图类型列表字符串（／！＼ 无空格 ／！＼）。所有这些类型都将出现在生成的 `views` 列表中（至少带有 `False` view_id）

`view_ids`

到视图对象的 M2M[1](#notquitem2m)，定义 `views` 的初始内容

> **注意**
> 窗口动作视图也可以通过 `ir.actions.act_window.view` 清晰地定义。
>
> 如果计划为模型允许多个视图，请使用 ir.actions.act_window.view，而不要使用动作的 `view_ids`
>
> ```xml
<record model="ir.actions.act_window.view" id="test_action_tree">
   <field name="sequence" eval="1"/>
   <field name="view_mode">list</field>
   <field name="view_id" ref="view_test_tree"/>
   <field name="act_window_id" ref="test_action"/>
</record>
```

`view_id`

在特定视图类型属于 `view_mode` 列表且尚未被 `view_ids` 中的视图填充时，添加到 `views` 列表中的特定视图

这些主要用于从[数据文件](./data.md#reference-data)定义动作时：

```xml
<record model="ir.actions.act_window" id="test_action">
    <field name="name">A Test Action</field>
    <field name="res_model">some.model</field>
    <field name="view_mode">graph</field>
    <field name="view_id" ref="my_specific_view"/>
</record>
```

即使“my_specific_view”不是该模型的默认视图，也会使用该视图。

服务端组合 `views` 序列的顺序如下：

- 从 `view_ids` 获取每个 `(id, type)`（按 `sequence` 排序）
- 如果定义了 `view_id` 且其类型尚未被填充，追加其 `(id, type)`
- 对于 `view_mode` 中每个未填充的类型，追加 `(False, type)`

[1] 从技术上讲不是 M2M：增加了一个 sequence 字段，可以仅由视图类型组成，而不带视图标识。

<a id="url-actions-ir-actions-act-url"></a>

## 网址动作（`ir.actions.act_url`）

允许通过 Odoo 动作打开网址（网站／网页）。可通过两个字段自定义：

`url`

激活动作时要打开的地址

`target (default= new)`

可用值如下：

- `new`：在新窗口／页面中打开网址
- `self`：在当前窗口／页面中打开网址（替换实际内容）
- `download`：重定向到下载网址

示例：

```
{
    "type": "ir.actions.act_url",
    "url": "https://odoo.com",
    "target": "self",
}
```

这会将当前内容区域替换为 Odoo 首页。

<a id="server-actions-ir-actions-server"></a>

## 服务器动作（`ir.actions.server`）

`class odoo.addons.base.models.ir_actions.IrActionsServer(env: Environment, ids: tuple[IdType, ...], prefetch_ids: Reversible[IdType])`

服务器动作模型。服务器动作作用于基础模型，提供多种可自动执行的动作类型，例如使用基础动作规则，或手动执行，将动作添加到“更多”上下文菜单即可。

自 Odoo 8.0 起，动作表单视图上提供“创建菜单动作”按钮。它会在基础模型的更多菜单中创建条目。这便于通过界面创建服务器动作，并以批量模式运行。

可用动作如下：

- “执行 Python 代码”：将执行一段 Python 代码块
- “创建新记录”：用新值创建一条新记录
- “写入记录”：更新记录的值
- “执行多个动作”：定义触发其他多个服务器动作的动作

允许从任何有效的动作位置触发复杂的服务端代码。只有两个字段与客户端相关：

`id`

要运行的服务器动作的数据库内标识符

`context (optional)`

运行服务器动作时使用的上下文数据

数据库中的记录要丰富得多，可根据其 `state` 执行多种特定或通用动作。不同状态之间共享部分字段（及相应行为）：

`model_id`

与动作关联的 Odoo 模型。

`state`

- `code`：执行通过 `code` 参数给定的 Python 代码。
- `object_create`：按照 `fields_lines` 规范创建 `crud_model_id` 模型的新记录。
- `object_write`：按照 `fields_lines` 规范更新当前记录
- `multi`：执行通过 `child_ids` 参数给定的多个动作。

### 状态字段

根据其状态，行为通过不同字段定义。每个字段后给出相关状态。

`code (code)`

指定调用动作时要执行的一段 Python 代码

```xml
<record model="ir.actions.server" id="print_instance">
    <field name="name">Res Partner Server Action</field>
    <field name="model_id" ref="model_res_partner"/>
    <field name="state">code</field>
    <field name="code">
        raise Warning(record.name)
    </field>
</record>
```

> **注意**
> 代码段可以定义名为 `action` 的变量，该变量将作为下一个要执行的动作返回给客户端：
>
> ```xml
<record model="ir.actions.server" id="print_instance">
    <field name="name">Res Partner Server Action</field>
    <field name="model_id" ref="model_res_partner"/>
    <field name="state">code</field>
    <field name="code">
        if record.some_condition():
            action = {
                "type": "ir.actions.act_window",
                "view_mode": "form",
                "res_model": record._name,
                "res_id": record.id,
            }
    </field>
</record>
```
>
> 如果记录满足某种条件，将要求客户端为其打开表单

`crud_model_id (create)(required)`

要在其中创建新记录的模型

`link_field_id (create)`

到 `ir.model.fields` 的 many2one，指定应设置新建记录的当前记录的 m2o 字段（模型应匹配）

`fields_lines (create/write)`

创建或复制记录时要覆盖的字段。与以下字段的 [`One2many`](./orm.md#odoo.fields.One2many)：

`col1`

要在相关模型中设置的 `ir.model.fields`（创建时为 `crud_model_id`，更新时为 `model_id`）

`value`

字段的值，通过 `type` 解释

`type (value|reference|equation)`

如果为 `value`，则 `value` 字段解释为字面值（可能经过转换）；如果为 `equation`，则 `value` 字段解释为 Python 表达式并求值

`child_ids (multi)`

指定在 multi 状态下要执行的多个子动作（`ir.actions.server`）。如果子动作本身返回动作，则最后一个将作为 multi 自己的下一个动作返回给客户端

### 求值上下文

在服务器动作的求值上下文中或其周围，有多个可用键：

- `model` 通过 `model_id` 与动作关联的模型对象
- `record`／`records` 触发动作的记录／记录集，可以为空。
- `env` Odoo 环境
- `datetime`、`dateutil`、`time`、`timezone` 相应的 Python 模块
- `log: log(message, level='info')` 在 ir.logging 表中记录调试信息的日志函数
- `UserError` `UserError` 异常的构造函数

<a id="report-actions-ir-actions-report"></a>

## 报表动作（`ir.actions.report`）

触发报表的打印。

如果通过 `<record>` 而非 `<report>` 标记定义报表，并希望该动作出现在模型视图的打印菜单中，还需要从[绑定](#reference-bindings)指定 `binding_model_id`。无需将 `binding_type` 设为 `report`，因为 `ir.actions.report` 会隐式默认为该值。

`name (mandatory)`

如果未指定 `print_report_name`，则用作文件名。否则，仅在某种列表中查找报表时用作报表的助记／描述

`model (mandatory)`

报表所针对的模型

`report_type (default=qweb-pdf)`

`qweb-pdf` 表示 PDF 报表，`qweb-html` 表示 HTML

`report_name (mandatory)`

用于渲染报表的 qweb 模板的名称（[外部标识](../../glossary.md#term-external-id)）

`print_report_name`

定义报表名称的 Python 表达式。

`groups_id`

到允许查看／使用当前报表的组的 [`Many2many`](./orm.md#odoo.fields.Many2many) 字段

`multi`

如果设为 `True`，该动作将不显示在表单视图上。

`paperformat_id`

到希望用于此报表的纸张格式的 [`Many2one`](./orm.md#odoo.fields.Many2one) 字段（若未指定，将使用公司格式）

`attachment_use`

如果设为 `True`，报表仅在首次请求时生成一次，之后从存储的报表重新打印，而非每次重新生成。

可用于仅允许生成一次的报表（例如出于法律原因）

`attachment`

定义报表名称的 Python 表达式；记录可作为变量 `object` 访问

<a id="client-actions-ir-actions-client"></a>

## 客户端动作（`ir.actions.client`）

触发完全在客户端中实现的动作。

`tag`

动作的客户端标识符，客户端应知道如何响应的任意字符串

`params (optional)`

要随客户端动作标记一起发送给客户端的附加数据的 Python 字典

`target (optional)`

客户端动作应在主内容区域（`current`）、全屏模式（`fullscreen`）还是对话框／弹出框（`new`）中打开。使用 `main` 代替 `current` 可清除面包屑导航。默认为 `current`。

```
{
    "type": "ir.actions.client",
    "tag": "pos.ui"
}
```

告诉客户端启动销售点界面，服务器不知道销售点界面的工作方式。

> **另见**
> - [教程：客户端动作](../../tutorials/web.md#howtos-web-client-actions)

<a id="module-odoo.addons.base.models.ir_cron"></a>

## 计划动作（`ir.cron`）

按预定频率自动触发的动作。

`name`

计划动作的名称（主要用于日志显示）

`interval_number`

动作两次执行之间相隔的 *interval_type* 计量单位数量

`interval_type`

频率间隔的计量单位（`minutes`、`hours`、`days`、`weeks`、`months`）

`model_id`

将调用此动作的模型

`code`

动作的代码内容。可以是对模型方法的简单调用：

```python
model.<method_name>()
```

`nextcall`

此动作下一次计划执行的日期（日期／时间格式）

`priority`

在同一时间执行多个动作时该动作的优先级

### 编写定时函数

运行计划动作时，建议尽量分批推进，以避免长时间阻塞工作进程，并可能遇到超时异常。因此，应拆分处理，使每次调用推进部分待完成工作。

编写此类函数时，应专注于处理单个批次。一批应处理一条或多条记录，一般不应超过*几秒钟*。

框架会在每批之后提交工作。框架将根据需要多次调用函数，以处理剩余工作。不要自行重新调度任务。

`IrCron._commit_progress(processed: int = 0, *, remaining: int | None = None, deactivate: bool = False) → float`

从定时函数提交并记录批次进度。

已处理的项目数会累加到当前已完成计数。如果未指定剩余计数，则从现有剩余计数中减去已处理的项目数。

如果在定时任务之外调用，进度函数调用将仅提交。

- **Parameters** — - **processed** – 本步骤中已处理的项目数 - **remaining** – 将剩余计数设为给定计数 - **deactivate** – 运行后停用定时任务
- **Returns** — 定时运行的剩余时间（秒）

```python
def _cron_do_something(self, *, limit=300):  # limit: allows for tweaking
    domain = [('state', '=', 'ready')]
    records = self.search(domain, limit=limit)
    records.do_something()
    # notify progression
    remaining = 0 if len(records) == limit else self.search_count(domain)
    self.env['ir.cron']._commit_progress(len(records), remaining=remaining)
```

在某些情况下，你可能希望在多个批次之间共享资源，或自行管理循环以处理异常。此时，应通过调用 [`IrCron._commit_progress()`](#odoo.addons.base.models.ir_cron.IrCron._commit_progress) 向调度器报告工作进度，并检查结果。进度函数返回调用剩余的秒数；如果为 0，必须尽快返回。

以下是保持连接打开，同时在处理每条记录后提交的示例。

```python
def _cron_do_something(self):
    assert self.env.context.get('cron_id'), "Run only inside cron jobs"
    domain = [('state', '=', 'ready')]
    records = self.search(domain)
    self.env['ir.cron']._commit_progress(remaining=len(records))

    with open_some_connection() as conn:
        for record in records:
            # You may have other needs; we do some common stuff here:
            # - lock record (also checks existence)
            # - prefetch: break prefetch in this case, we process one record
            # - filtered_domain: record may have changed
            record = record.try_lock_for_update().filtered_domain(domain)
            if not record:
                continue
            # Processing the batch here...
            try
                record.do_something(conn)
                if not self.env['ir.cron']._commit_progress(1):
                    break
            except Exception:
                # if you handle exceptions, the default stategy is to
                # rollback first the error
                self.env.cr.rollback()
                _logger.warning(...)
                # you may commit some status using _commit_progress
```

### 运行定时函数

不应直接调用定时函数。有两种运行函数的方式：

`IrCron.method_direct_trigger()`

在当前（HTTP）线程中运行定时任务。

该作业仍会像由调度程序运行时一样运行：执行该作业时会使用新的游标。

- **引发** — [**UserError**](./orm.md#odoo.exceptions.UserError) – 当该作业已在运行时

`IrCron._trigger(at: datetime | Iterable[datetime] | None = None)`

安排cron作业以便尽快执行，不受其`nextcall`字段值的影响。

默认情况下，该cron将在cron工作进程下次唤醒时安排执行，但可以给出可选的`at`参数以将执行推迟到稍后，精度可达1分钟。

可以使用日期时间或日期时间的可迭代对象调用该方法。实际实现位于`_trigger_list()`中，该方法是建议用于重写的方法。

- **参数** — **at** – 何时执行该cron，在一个或多个时间点执行，而不是尽快执行。
- **返回** — 所创建的触发器记录

应通过在注册表测试模式下调用[`IrCron.method_direct_trigger()`](#odoo.addons.base.models.ir_cron.IrCron.method_direct_trigger)来测试cron函数。

<a id="security"></a>

### 安全

为了保持计划动作之间资源的公平使用，一些安全措施可确保您的计划动作的正常运行。

- 如果计划动作连续三次遇到错误或超时，它将跳过当前执行并被视为失败。
- 如果计划动作在至少七天的时间内连续五次执行失败，它将被停用，并将通知数据库管理员。
- 在数据库级别存在针对cron执行的硬限制，超过该限制后，执行cron作业的进程将被终止。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/backend/actions.html
