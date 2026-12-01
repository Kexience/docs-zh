---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/backend/testing.html
source_hash: sha256:937689fd793485e840481df370675f7fdbe612804d5b4261e8f668449e068cfe
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 测试Odoo

有许多方法可以测试应用程序。在Odoo中，我们有三种测试

- Python单元测试（参见[测试Python代码](#testing-python-code)）：用于测试模型业务逻辑
- JS单元测试（参见[测试JS代码](#testing-js-code)）：用于单独测试javascript代码
- 导览（参见[集成测试](#integration-testing)）：导览模拟真实情况。它们确保python部分和javascript部分能够正确地相互通信。

<a id="testing-python-code"></a>

## 测试Python代码

Odoo使用[Python的unittest库](https://docs.python.org/3/library/unittest.html)为测试模块提供支持。

要编写测试，只需在模块中定义`tests`子包，它将自动检查测试模块。测试模块的名称应以`test_`开头，并应从`tests/__init__.py`导入，例如

```text
your_module
├── ...
├── tests
|   ├── __init__.py
|   ├── test_bar.py
|   └── test_foo.py
```

和`__init__.py`包含：

```
from . import test_foo, test_bar
```

> **警告**
> 未从`tests/__init__.py`导入的测试模块将不会运行

测试运行器将简单地运行任何测试用例，如官方[unittest文档](https://docs.python.org/3/library/unittest.html)中所述，但Odoo提供了许多与测试Odoo内容（主要是模块）相关的实用程序和辅助工具：

`class odoo.tests.TransactionCase(methodName='runTest')`

测试类，其中所有测试方法都在单个事务中运行，但每个测试方法都在由保存点管理的子事务中运行。事务的游标始终在不提交的情况下关闭。

所有方法共用的数据设置应在类方法`setUpClass`中完成，以便对所有测试方法只执行一次。这对于包含快速测试但所有用例共用大量数据库设置（复杂的库内测试数据）的测试用例非常有用。

每个测试方法运行后，都会清理记录缓存和注册表缓存。但是，不会清理注册表模型和字段。如果测试修改了注册表（自定义模型和／或字段），则应准备必要的清理（`self.registry.reset_changes()`）。

`browse_ref(xid)`

为提供的[外部标识符](../../glossary.md#term-external-identifier)返回记录对象

- **参数** — **xid** – 完全限定的[外部标识符](../../glossary.md#term-external-identifier)，格式为{module}.{identifier}
- **抛出** — 如果未找到则抛出ValueError
- **返回** — [`BaseModel`](./orm.md#odoo.models.BaseModel)

`ref(xid)`

为提供的[外部标识符](../../glossary.md#term-external-identifier)返回数据库ID，是`_xmlid_lookup`的快捷方式

- **参数** — **xid** – 完全限定的[外部标识符](../../glossary.md#term-external-identifier)，格式为{module}.{identifier}
- **抛出** — 如果未找到则抛出ValueError
- **返回** — 已注册id

`class odoo.tests.SingleTransactionCase(methodName='runTest')`

测试用例，其中所有测试方法都在同一事务中运行，事务随第一个测试方法开始，并在最后一个测试方法结束时回滚。

`browse_ref(xid)`

为提供的[外部标识符](../../glossary.md#term-external-identifier)返回记录对象

- **参数** — **xid** – 完全限定的[外部标识符](../../glossary.md#term-external-identifier)，格式为{module}.{identifier}
- **抛出** — 如果未找到则抛出ValueError
- **返回** — [`BaseModel`](./orm.md#odoo.models.BaseModel)

`ref(xid)`

为提供的[外部标识符](../../glossary.md#term-external-identifier)返回数据库ID，是`_xmlid_lookup`的快捷方式

- **参数** — **xid** – 完全限定的[外部标识符](../../glossary.md#term-external-identifier)，格式为{module}.{identifier}
- **抛出** — 如果未找到则抛出ValueError
- **返回** — 已注册id

`class odoo.tests.HttpCase(methodName='runTest')`

具有url_open和Chrome无头助手的事务性HTTP测试用例。

`browser_js(url_path, code, ready='', login=None, timeout=60, cookies=None, error_checker=None, watch=False, success_signal='test successful', debug=False, cpu_throttling=None, **kw)`

测试在浏览器中运行的JavaScript代码。

要表示测试成功，请执行：使用预期的`success_signal`调用`console.log()`。默认值为“test successful”要表示测试失败，请抛出异常或使用消息调用`console.error`。如果未定义`error_checker`或它对此消息返回`True`，则测试将在发生失败时停止

- **参数** — - **url_path**（*string*）– 要加载浏览器页面的URL路径 - **code**（*string*）– 要执行的JavaScript代码 - **ready**（*string*）– 在继续测试之前要等待的JavaScript对象 - **login**（*string*）– 将执行测试的已登录用户。例如‘admin’、‘demo’ - **timeout**（[*int*](https://docs.python.org/3/library/functions.html#int)）– 等待测试完成的最长时间（以秒为单位）。默认为60秒 - **cookies**（[*dict*](https://docs.python.org/3/library/stdtypes.html#dict)）– 在加载页面之前要设置的Cookie字典 - **error_checker** – 用于过滤失败的函数。如果提供，将使用错误日志消息调用该函数，如果它返回`False`，则忽略该日志并继续测试如果未提供，每个错误日志都会触发失败 - **watch**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）– 打开新的浏览器窗口以观察测试执行 - **success_signal**（*string*）– 为视为测试成功而等待的字符串信号 - **debug**（[*bool*](https://docs.python.org/3/library/functions.html#bool)）– 自动打开带有已打开开发者工具的全屏Chrome窗口，并在导览开始处设置调试器断点。使用`debug=assets`查询参数运行导览。当抛出错误时，调试器将在异常处停止。 - **cpu_throttling**（[*int*](https://docs.python.org/3/library/functions.html#int)）– 作为减速因子的CPU节流率（1表示不节流，2表示2倍减速，等等）

`browse_ref(xid)`

为提供的[外部标识符](../../glossary.md#term-external-identifier)返回记录对象

- **参数** — **xid** – 完全限定的[外部标识符](../../glossary.md#term-external-identifier)，格式为{module}.{identifier}
- **抛出** — 如果未找到则抛出ValueError
- **返回** — [`BaseModel`](./orm.md#odoo.models.BaseModel)

`ref(xid)`

为提供的[外部标识符](../../glossary.md#term-external-identifier)返回数据库ID，是`_xmlid_lookup`的快捷方式

- **参数** — **xid** – 完全限定的[外部标识符](../../glossary.md#term-external-identifier)，格式为{module}.{identifier}
- **抛出** — 如果未找到则抛出ValueError
- **返回** — 已注册id

`odoo.tests.tagged(*tags)`

用于标记BaseCase对象的装饰器。

标签存储在集合中，可以通过‘test_tags’属性访问。

以‘-’为前缀的标签将移除该标签，例如用于移除‘standard’标签。

默认情况下，来自odoo.tests.common的所有测试类都具有test_tags属性，默认为‘standard’和‘at_install’。

使用类继承时，标签会被继承。

默认情况下，测试会在相应模块安装后立即运行一次。测试用例也可以配置为在所有模块安装后运行，而不在模块安装后立即运行：

```
# coding: utf-8
from odoo.tests import HttpCase, tagged

# This test should only be executed after all modules have been installed.
@tagged('-at_install', 'post_install')
class WebsiteVisitorTests(HttpCase):
  def test_create_visitor_on_tracked_page(self):
      Page = self.env['website.page']
```

最常见的情况是使用[`TransactionCase`](#odoo.tests.TransactionCase)并在每个方法中测试模型的属性：

```
class TestModelA(TransactionCase):
    def test_some_action(self):
        record = self.env['model.a'].create({'field': 'value'})
        record.some_action()
        self.assertEqual(
            record.field,
            expected_field_value)

    # other tests...
```

> **注意**
> 测试方法必须以`test_`开头

`class odoo.tests.Form(record: odoo.orm.models.BaseModel, view: None | int | str | odoo.orm.models.BaseModel = None)`

服务器端表单视图实现（部分）

实现了大部分“表单视图”操作流程，以便服务器端测试能够更恰当地反映在操作界面时会观察到的行为：

- 在“创建”时调用相关的onchange；
- 在设置字段时调用相关的onchange；
- 正确处理x2many字段周围的默认值和onchange。

保存表单将返回当前记录（在创建模式下即为创建的记录）。也可以作为`form.record`访问，但仅在表单没有待处理更改时才可以。

常规字段可以直接赋值给表单。对于[`Many2one`](./orm.md#odoo.fields.Many2one)字段，可以分配记录集：

```
# empty recordset => creation mode
f = Form(self.env['sale.order'])
f.partner_id = a_partner
so = f.save()
```

也可以将表单用作上下文管理器来创建或编辑记录。更改将在作用域结束时自动保存：

```
with Form(self.env['sale.order']) as f1:
    f1.partner_id = a_partner
    # f1 is saved here

# retrieve the created record
so = f1.record

# call Form on record => edition mode
with Form(so) as f2:
    f2.payment_term_id = env.ref('account.account_payment_term_15days')
    # f2 is saved here
```

对于[`Many2many`](./orm.md#odoo.fields.Many2many)字段，字段本身是`M2MProxy`，可以通过添加或删除记录来更改：

```
with Form(user) as u:
    u.group_ids.add(env.ref('account.group_account_manager'))
    u.group_ids.remove(id=env.ref('base.group_portal').id)
```

最后，[`One2many`](./orm.md#odoo.fields.One2many)被具体化为[`O2MProxy`](#odoo.tests.O2MProxy)。

由于[`One2many`](./orm.md#odoo.fields.One2many)仅通过其父级存在，因此通过使用[`new()`](#odoo.tests.O2MProxy.new)和[`edit()`](#odoo.tests.O2MProxy.edit)方法创建“子表单”来更直接地操作它。这些通常用作上下文管理器，因为它们会保存在父记录中：

```
with Form(so) as f3:
    f.partner_id = a_partner
    # add support
    with f3.order_line.new() as line:
        line.product_id = env.ref('product.product_product_2')
    # add a computer
    with f3.order_line.new() as line:
        line.product_id = env.ref('product.product_product_3')
    # we actually want 5 computers
    with f3.order_line.edit(1) as line:
        line.product_uom_qty = 5
    # remove support
    f3.order_line.remove(index=0)
    # SO is saved here
```

- **参数** — - **record** – 空的或单例的记录集。空记录集将根据默认值使视图进入“创建”模式，而单例将使其进入“编辑”模式并仅加载视图的数据。 - **view** – 用于onchange和视图约束的id、xmlid或实际视图对象。如果未提供，则仅加载模型的默认视图。

12.0版新增。

`save()`

保存表单（如有必要）并返回当前记录：

- 不保存`readonly`字段；
- 不保存未修改的字段（在编辑期间）—任何赋值或onchange返回都会将字段标记为已修改，即使设置为其当前值。

当无需保存任何内容时，它仅返回当前记录。

- **抛出** — [**AssertionError**](https://docs.python.org/3/library/exceptions.html#AssertionError) – 如果表单有任何未填写的必填字段

`property record`

返回表单正在编辑的记录。此属性为只读，仅在表单没有待处理更改时才能访问。

`class odoo.tests.M2MProxy(form, field_name)`

用于编辑many2many字段值的代理对象。

其行为类似于记录集的`Sequence`，可以通过索引或切片获取实际的基础记录集。

`add(record)`

将`record`添加到字段，记录必须已存在。

仅在保存父记录时才会最终确定该添加。

`remove(id=None, index=None)`

从字段中删除位于特定索引处或具有提供id的记录。

`clear()`

删除m2m中的所有现有记录

`class odoo.tests.O2MProxy(form, field_name)`

用于编辑one2many字段值的代理对象。

`new()`

为新的[`One2many`](./orm.md#odoo.fields.One2many)记录返回正确初始化的[`Form`](#odoo.tests.Form)。

如果可编辑，则根据列表视图创建表单，否则根据字段的表单视图创建。

- **抛出** — [**AssertionError**](https://docs.python.org/3/library/exceptions.html#AssertionError) – 如果字段不可编辑

`edit(index)`

返回用于编辑预先存在的[`One2many`](./orm.md#odoo.fields.One2many)记录的[`Form`](#odoo.tests.Form)。

如果可编辑，则根据列表视图创建表单，否则根据字段的表单视图创建。

- **抛出** — [**AssertionError**](https://docs.python.org/3/library/exceptions.html#AssertionError) – 如果字段不可编辑

`remove(index)`

从父表单中删除位于`index`处的记录。

- **抛出** — [**AssertionError**](https://docs.python.org/3/library/exceptions.html#AssertionError) – 如果字段不可编辑

<a id="running-tests"></a>

### 运行测试

如果在启动Odoo服务器时启用了[`--test-enable`](../cli.md#cmdoption-odoo-bin-test-enable)，则在安装或升级模块时会自动运行测试。

### 测试选择

在Odoo中，可以标记Python测试，以便在运行测试时方便选择测试。

`odoo.tests.BaseCase`的子类（通常通过[`TransactionCase`](#odoo.tests.TransactionCase)或[`HttpCase`](#odoo.tests.HttpCase)）默认会自动标记`standard`和`at_install`。

#### 调用

[`--test-tags`](../cli.md#cmdoption-odoo-bin-test-tags)可用于在命令行上选择／过滤要运行的测试。它意味着[`--test-enable`](../cli.md#cmdoption-odoo-bin-test-enable)，因此在使用[`--test-tags`](../cli.md#cmdoption-odoo-bin-test-tags)时无需指定[`--test-enable`](../cli.md#cmdoption-odoo-bin-test-enable)。

此选项默认为`+standard`，意味着使用[`--test-enable`](../cli.md#cmdoption-odoo-bin-test-enable)启动Odoo时，将默认运行标记为`standard`（显式或隐式）的测试。

在编写测试时，可以在**测试类**上使用[`tagged()`](#odoo.tests.tagged)装饰器来添加或删除标签。

该装饰器的参数是标签名称，为字符串。

> **危险**
> [`tagged()`](#odoo.tests.tagged)是类装饰器，对函数或方法没有作用

标签可以以前缀减号（`-`）开头，以*删除*它们而不是添加或选择它们，例如如果不希望测试默认执行，可以删除`standard`标签：

```python
from odoo.tests import TransactionCase, tagged

@tagged('-standard', 'nice')
class NiceTest(TransactionCase):
    ...
```

此测试默认不会被选中，要运行它，必须显式选择相关标签：

```bash
$ odoo-bin --test-tags nice
```

请注意，只会执行标记为`nice`的测试。要同时运行*nice*和*standard*测试，请向[`--test-tags`](../cli.md#cmdoption-odoo-bin-test-tags)提供多个值：在命令行上，值是*累加的*（您正在选择具有*任何*指定标签的所有测试）

```bash
$ odoo-bin --test-tags nice,standard
```

配置开关参数也接受`+`和`-`前缀。`+`前缀是隐含的，因此完全可选。`-`（减号）前缀用于取消选择带有带前缀标签的测试，即使它们被其他指定标签选中，例如如果有`standard`测试也被标记为`slow`，则可以运行除缓慢测试之外的所有标准测试：

```bash
$ odoo-bin --test-tags 'standard,-slow'
```

当编写不继承`BaseCase`的测试时，此测试将没有默认标签，必须显式添加它们才能使测试包含在默认测试套件中。这是使用简单的`unittest.TestCase`时的常见问题，因为它们将不会运行：

```python
import unittest
from odoo.tests import tagged

@tagged('standard', 'at_install')
class SmallTest(unittest.TestCase):
    ...
```

除了标签，还可以指定要测试的特定模块、类或函数。[`--test-tags`](../cli.md#cmdoption-odoo-bin-test-tags)接受的格式的完整语法为：

```text
[-][tag][/module][:class][.method]
```

因此，如果要测试`stock_account`模块，可以使用：

> ```bash
$ odoo-bin --test-tags /stock_account
```

如果要测试具有唯一名称的特定函数，可以直接指定它：

> ```bash
$ odoo-bin --test-tags .test_supplier_invoice_forwarded_by_internal_user_without_supplier
```

这等同于

> ```bash
$ odoo-bin --test-tags /account:TestAccountIncomingSupplierInvoice.test_supplier_invoice_forwarded_by_internal_user_without_supplier
```

如果测试的名称没有歧义。多个模块、类和函数可以像常规标签一样用`,`分隔一次性指定。

#### 特殊标签

- `standard`：所有继承自`BaseCase`的Odoo测试都被隐式标记为standard。[`--test-tags`](../cli.md#cmdoption-odoo-bin-test-tags)也默认为`standard`。
  这意味着在启用测试时，未标记的测试将默认执行。
- `at_install`：意味着测试将在模块安装后立即执行，并在其他模块安装之前执行。这是一个默认隐式标签。
- `post_install`：意味着测试将在所有模块安装完毕后执行。这在大多数情况下是您对HttpCase测试所期望的。
  请注意，这与`at_install`并非*非排他*，然而，由于您通常不希望同时使用两者，因此在标记测试类时`post_install`通常与`-at_install`配对使用。

<a id="examples"></a>

#### 示例

> **重要**
> 测试将仅在已安装的模块中执行。如果您从干净的数据库开始，您需要至少使用[`-i`](../cli.md#cmdoption-odoo-bin-i)开关安装一次模块。此后不再需要，除非您需要升级模块，在这种情况下可以使用[`-u`](../cli.md#cmdoption-odoo-bin-u)。为简单起见，以下示例中未指定这些开关。

仅运行sale模块中的测试：

```bash
$ odoo-bin --test-tags /sale
```

运行sale模块中的测试，但不运行标记为slow的测试：

```bash
$ odoo-bin --test-tags '/sale,-slow'
```

仅运行stock中的测试或标记为slow的测试：

```bash
$ odoo-bin --test-tags '-standard, slow, /stock'
```

> **注意**
> `-standard`是隐式的（不需要），在此仅为清晰起见而列出

<a id="testing-js-code"></a>

## 测试JS代码

测试复杂系统是防止回归并保证一些基本功能仍可正常工作的重要保障。由于Odoo在Javascript中有着不容忽视的代码库，因此有必要对其进行测试。

请参阅[单元测试](../frontend/unit_testing.md)以了解前端测试框架的各个方面，或直接跳转到其中一个小节：

- [Hoot](../frontend/unit_testing/hoot.md)
- [Web测试助手](../frontend/unit_testing/web_helpers.md)
- [模拟服务器](../frontend/unit_testing/mock_server.md)

<a id="integration-testing"></a>

## 集成测试

分别测试Python代码和JS代码非常有用，但这并不能证明Web客户端和服务器可以协同工作。为了做到这一点，我们可以编写另一种测试：导览。导览是某个有趣业务流程的微型场景。它解释了应遵循的一系列步骤。然后测试运行器将创建一个PhantomJs浏览器，将其指向正确的网址，并根据该场景模拟点击和输入。

### 编写测试导览

<a id="structure"></a>

#### 结构

要为`your_module`编写测试导览，请先创建所需文件：

```text
your_module
├── ...
├── static
|   └── tests
|       └── tours
|           └── your_tour.js
├── tests
|   ├── __init__.py
|   └── test_calling_the_tour.py
└── __manifest__.py
```

然后您可以：

- 更新`__manifest__.py`以在资源中添加`your_tour.js`。
  ```python
'assets': {
    'web.assets_tests': [
        'your_module/static/tests/tours/your_tour.js',
    ],
},
```
- 更新`tests`文件夹中的`__init__.py`以导入`test_calling_the_tour`。

> **另见**
> - [资源包](../frontend/assets.md#reference-assets-bundle)
> - [测试Python代码](#testing-python)

<a id="javascript"></a>

#### Javascript

1. 通过注册来设置您的导览。
   ```javascript
import tour from 'web_tour.tour';
tour.register('rental_product_configurator_tour', {
    url: '/web',  // Here, you can specify any other starting url
}, [
    // Your sequence of steps
]);
```
2. 添加您想要的任何步骤。

每个步骤至少包含一个触发器。您可以使用[预定义步骤](https://github.com/odoo/odoo/blob/19.0/addons/web_tour/static/src/tour_service/tour_utils.js#L426)，也可以编写自己的个性化步骤。

以下是一些步骤示例：

> **示例**
> ```javascript
// First step
tour.stepUtils.showAppsMenuItem(),
// Second step
{
   trigger: '.o_app[data-menu-xmlid="your_module.maybe_your_module_menu_root"]',
   isActive: ['community'],  // Optional
   run: "click",
}, {
    // Third step
},
```

> **示例**
> ```javascript
{
    trigger: '.js_product:has(strong:contains(Chair floor protection)) .js_add',
    run: "click",
},
```

> **示例**
> ```javascript
{
    isActive: ["mobile", "enterprise"],
    content: "Click on Add a product link",
    trigger: 'a:contains("Add a product")',
    tooltipPosition: "bottom",
    async run(helpers) { //Exactly the same as run: "click"
      helpers.click();
    }
},
```

以下是个性化步骤的一些可能参数：

- **trigger**：必需，要在其上`run`执行动作的选择器／元素。导览将等待，直到该元素存在且可见，然后再*在其上*`run`执行该动作。
- **run**：可选，要在*trigger*元素上执行的动作。如果没有`run`，则没有动作。
  该动作可以是：
  - 函数，异步，以触发器的`Tip`作为上下文（`this`）并以动作助手作为参数执行。
  - 其中一个动作助手的名称，它将在触发器元素上运行：
    `check`
    确保**trigger**元素处于选中状态。此助手仅适用于`<input[type=checkbox]>`元素。
    `clear`
    清除**trigger**元素的值。此助手仅适用于`<input>`或`<textarea>`元素。
    `click`
    点击**trigger**元素，并执行所有相关的中间事件。
    `dblclick,`
    与`click`相同，但重复两次。
    `drag_and_drop {target}`
    模拟将**trigger**元素拖动到`target`上。
    `edit {content}`
    `clear`该元素，然后`fill``content`。
    `editor {content}`
    聚焦**trigger**元素（wysiwyg），然后`press``content`。
    `fill {content}`
    聚焦**trigger**元素，然后`press``content`。此助手仅适用于`<input>`或`<textarea>`元素。
    `hover`
    在**trigger**元素上执行悬停序列。
    `press {content}`
    执行键盘事件序列。
    `range {content}`
    聚焦**trigger**元素并将`content`设为值。此助手仅适用于`<input[type=range]>`元素。
    `select {value}`
    在**trigger**元素上执行选择事件序列。通过其`value`选择选项。此助手仅适用于`<select>`元素。
    `selectByIndex {index}`
    与`select`相同，但通过其`index`选择选项。请注意，第一个选项的索引为0。
    `selectByLabel {label}`
    与`select`相同，但通过其`label`选择选项。
    `uncheck`
    确保**trigger**元素处于未选中状态。此助手仅适用于`<input[type=checkbox]>`元素。
- **isActive**：可选，仅当isActive数组的所有条件都满足时才激活该步骤。-浏览器处于**desktop**或**mobile**模式。-该导览涉及**community**或**enterprise**版本。-该导览在**auto**（runbot）或**manual**（onboarding）模式下运行。
- **tooltipPosition**：可选，`"top"`、`"right"`、`"bottom"`或`"left"`。在运行交互式导览时，相对于**target**定位工具提示的位置。
- **content**：可选但建议填写，交互式导览中工具提示的内容，同时也会记录到控制台，因此对跟踪和调试自动化导览非常有用。
- **timeout**：等待步骤可以`run`执行的时间，以毫秒为单位，10000（10秒）。

> **重要**
> 导览的最后步骤应始终使客户端返回到“稳定”状态（例如没有正在进行的编辑），并确保所有副作用（网络请求）已完成运行，以避免在拆解期间出现竞态条件或错误。

> **另见**
> - [关于find的jQuery文档](https://api.jquery.com/find/)

<a id="python"></a>

#### Python

要从python测试启动导览，请使该类继承自`HTTPCase`，并调用`start_tour`：

```python
def test_your_test(self):
    # Optional Setup
    self.start_tour("/web", "your_tour_name", login="admin")
    # Optional verifications
```

### 编写入门导览

<a id="id1"></a>

#### 结构

要为`your_module`编写入门导览，请先创建所需文件：

```text
your_module
├── ...
├── data
|   └── your_tour.xml
├── static/src/js/tours/your_tour.js
└── __manifest__.py
```

然后您可以更新`__manifest__.py`，以在资源中添加`your_tour.js`，并在数据中添加`your_tour.xml`。

> ```python
'data': [
   'data/your_tour.xml',
],
'assets': {
    'web.assets_backend': [
        'your_module/static/src/js/tours/your_tour.js',
    ],
},
```

<a id="id2"></a>

#### Javascript

javascript部分与:ref:`the test tour <testing/javascript/test>`相同。

#### XML

当您的导览已在javascript注册表中时，您可以在xml中创建一条`web_tour.tour`记录，如下所示：

> ```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <record id="your_tour" model="web_tour.tour">
        <field name="name">your_tour</field>
        <field name="sequence">10</field>
        <field name="rainbow_man_message">Congrats, that was a great tour</field>
    </record>
</odoo>
```

- `name`：必需，名称必须与javascript注册表中的名称相同。
- `sequence`：可选；决定执行入门导览的顺序。默认为1000。
- `url`：可选；开始导览的网址。如果`url`为`False`，则从注册表中获取网址。默认为“/odoo”。
- `rainbow_man_message`：可选；将在导览完成时的彩虹人效果中显示该消息。如果`rainbow_man_message`为`False`，则没有彩虹效果。默认为`<b>Good job!</b> You went through all steps of this tour.`

#### 运行入门导览

它们都可以通过切换用户菜单中的Onboarding选项按其顺序依次启动。您可以通过前往设置‣技术‣用户界面‣导览并点击Onboarding或Testing来运行特定的入门导览。

- **Onboarding**：将以交互模式执行导览。这意味着导览将显示要执行的操作并等待用户交互。
- **Testing**：将自动执行导览。这意味着导览将在用户面前执行所有步骤。

#### 导览录制器

您也可以使用导览录制器轻松创建导览。为此，请在入门导览视图上点击Record。启动后，该工具将记录您在Odoo中的所有交互。

创建的导览在入门导览视图中被标记为**Custom**。这些导览也可以导出为javascript文件，以便放入您的模块中。

### 调试技巧

#### 在浏览器中观察测试导览

有三种各有权衡的方法：

##### `watch=True`

在通过测试套件在本地运行导览时，可以将`watch=True`参数添加到`browser_js`或`start_tour`调用中：

```
self.start_tour("/web", "your_tour_name", watch=True)
```

这将自动打开一个Chrome窗口，并在其中运行导览。

`Advantages`

- 如果导览具有Python设置／周围代码或多个步骤，则始终有效
- 完全自动运行（只需选择启动该导览的测试）
- 事务性的（*应该*始终可以多次运行）

`Drawbacks`

- 仅在本地有效
- 仅当测试／导览可以在本地正确运行时才有效

##### `debug=True`

在通过测试套件在本地运行导览时，可以将`debug=True`参数添加到`browser_js`或`start_tour`调用中：

```
self.start_tour("/web", "your_tour_name", debug=True)
```

这将自动打开一个全屏Chrome窗口，其中打开了开发者工具，并在导览开始处设置了调试器断点。导览使用debug=assets查询参数运行。当抛出错误时，调试器将在异常处停止。

`Advantages`

- 与`watch=True`模式具有相同的优点
- 更易于调试步骤

`Drawbacks`

- 仅在本地有效
- 仅当测试／导览可以在本地正确运行时才有效

##### 通过浏览器运行

测试导览也可以通过调用以下内容经由浏览器界面启动

```javascript
odoo.startTour("tour_name");
```

在javascript控制台中，或通过在网址中设置`?debug=tests`来启用[测试模式](../frontend/framework_overview.md#frontend-framework-tests-debug-mode)。

`Advantages`

- 更易于运行
- 可用于生产或测试站点，而不仅是本地实例
- 允许在“Onboarding”模式下运行（手动步骤）

`Drawbacks`

- 较难用于涉及Python设置的测试导览
- 根据导览副作用，可能无法多次运行

可以使用此方法观察或交互需要Python设置的导览：

- 在相关导览启动之前添加*python*断点（`start_tour`或`browser_js`调用）
- 当命中该断点时，在浏览器中打开该实例
- 运行该导览

此时Python设置将对浏览器可见，导览将能够运行。

如果您还希望测试在之后继续，您可能需要注释掉`start_tour`或`browser_js`调用，具体取决于导览的副作用。

#### 在browser_js测试期间的屏幕截图和屏幕录像

从命令行运行使用`HttpCase.browser_js`的测试时，Chrome浏览器将以无头模式使用。默认情况下，如果测试失败，将在失败时截取PNG屏幕截图并写入

```bash
'/tmp/odoo_tests/{db_name}/screenshots/'
```

自Odoo13.0起新增了两个命令行参数来控制此行为：[`--screenshots`](../cli.md#cmdoption-odoo-bin-screenshots)和[`--screencasts`](../cli.md#cmdoption-odoo-bin-screencasts)

#### 检查／调试步骤

在尝试修复／调试导览时，屏幕截图（失败时）不一定足够。在这种情况下，查看在某个或每个步骤中发生的情况可能会很有用。

虽然在“onboarding”中这相当容易（因为它们大多由用户显式驱动），但在运行“test”导览或通过测试套件运行导览时则更为复杂。在这种情况下，有两个主要技巧：

- 处于调试模式（debug=True）下的步骤属性`break: true,`。
  这将在步骤开始处添加一个调试器断点。然后您可以在需要的任何位置添加自己的断点。
  `Advantages`
  - 非常简单
  - 一旦恢复执行，导览就会继续
  `Drawbacks`
  - 由于所有javascript都被阻止，页面交互受到限制
- 处于调试模式（debug=True）下的步骤属性`pause: true,`。
  导览将在该步骤结束时停止。这允许检查页面并与之交互，直到开发者准备好通过在浏览器控制台中输入**play();**来恢复。
  `Advantages`
  - 允许与页面交互
  - 没有无用的（对于这种情况）调试器界面
- 带有`run() { debugger; }`动作的步骤。
  这可以添加到现有步骤中，也可以是一个新的专用步骤。一旦步骤的**trigger**匹配，执行将停止所有javascript执行。
  `Advantages`
  - 简单
  - 一旦恢复执行，导览就会继续
  `Drawbacks`
  - 由于所有javascript都被阻止，页面交互受到限制
  - 在尝试查找步骤中定义的目标元素后触发调试器。

<a id="performance-testing"></a>

## 性能测试

### 查询计数

测试性能的方法之一是测量数据库查询。手动情况下，可以使用`--log-sql`CLI参数进行测试。如果要确定某操作的最大查询数，可以使用Odoo测试类中集成的`assertQueryCount()`方法。

```python
with self.assertQueryCount(11):
    do_something()
```

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/backend/testing.html
