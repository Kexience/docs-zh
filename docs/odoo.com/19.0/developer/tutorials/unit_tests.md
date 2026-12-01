---
source_url: https://www.odoo.com/documentation/19.0/developer/tutorials/unit_tests.html
source_hash: sha256:f66fccdbf7079bf6f18009a3c3fe2deef9bc744fe0d84d700e23b0b0f2f65bba
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 使用单元测试保护你的代码

> **重要**
> 本教程是[服务器框架101](./server_framework_101.md)教程的扩展。请确保你已完成该教程，并使用你已构建的`estate`模块作为本教程中练习的基础。

**参考**：[Odoo测试框架：学习最佳实践](https://www.youtube.com/watch?v=JEIscps0OOQ)（Odoo Experience 2020），发布于YouTube。

编写测试因多种原因是必要的。以下是一个非详尽的列表：

- 确保代码将来不会被破坏
- 定义代码的范围
- 给出用例示例
- 这是从技术上记录代码的一种方式
- 通过在着手工作之前定义目标来帮助你编码

<a id="running-tests"></a>

## 运行测试

在了解如何编写测试之前，我们需要知道如何运行它们。

```bash
$ odoo-bin -h
Usage: odoo-bin [options]

Options:
--version             show program's version number and exit
-h, --help            show this help message and exit

[...]

Testing Configuration:
  --test-file=TEST_FILE
                      Launch a python test file.
  --test-enable       Enable unit tests.
  --test-tags=TEST_TAGS
                      Comma-separated list of specs to filter which tests to
                      execute. Enable unit tests if set. A filter spec has
                      the format: [-][tag][/module][:class][.method] The '-'
                      specifies if we want to include or exclude tests
                      matching this spec. The tag will match tags added on a
                      class with a @tagged decorator (all Test classes have
                      'standard' and 'at_install' tags until explicitly
                      removed, see the decorator documentation). '*' will
                      match all tags. If tag is omitted on include mode, its
                      value is 'standard'. If tag is omitted on exclude
                      mode, its value is '*'. The module, class, and method
                      will respectively match the module name, test class
                      name and test method name. Example: --test-tags
                      :TestClass.test_func,/test_module,external  Filtering
                      and executing the tests happens twice: right after
                      each module installation/update and at the end of the
                      modules loading. At each stage tests are filtered by
                      --test-tags specs and additionally by dynamic specs
                      'at_install' and 'post_install' correspondingly.
  --screencasts=DIR   Screencasts will go in DIR/{db_name}/screencasts.
  --screenshots=DIR   Screenshots will go in DIR/{db_name}/screenshots.
                      Defaults to /tmp/odoo_tests.

$ # run all the tests of account, and modules installed by account
$ # the dependencies already installed are not tested
$ # this takes some time because you need to install the modules, but at_install
$ # and post_install are respected
$ odoo-bin -i account --test-enable
$ # run all the tests in this file
$ odoo-bin --test-file=addons/account/tests/test_account_move_entry.py
$ # test tags can help you filter quite easily
$ odoo-bin --test-tags=/account:TestAccountMove.test_custom_currency_on_account_1
```

## 集成机器人

> **注意**
> 本节仅适用于Odoo员工以及为`github.com/odoo`做出贡献的人员。否则，我们强烈建议拥有你自己的CI。

当编写了一个测试时，确保在对源代码应用修改时它始终通过是很重要的。为了自动执行此任务，我们使用一种称为持续集成（CI）的开发实践。这就是为什么我们在不同时刻运行所有测试的一些机器人。无论你是否在Odoo工作，如果你试图将某些内容合并到`odoo/odoo`、`odoo/enterprise`、`odoo/upgrade`中或odoo.sh上，你都必须经过CI。如果你正在从事另一个项目，你应该考虑添加你自己的CI。

<a id="runbot"></a>

### Runbot

**参考**：与本主题相关的文档可以在[Runbot常见问题](https://runbot.odoo.com/doc)中找到。

大多数测试在每次向GitHub推送提交时都会在[Runbot](https://runbot.odoo.com)上运行。

你可以通过在runbot仪表板上筛选来查看提交／分支的状态。

为每个分支创建一个**bundle**。bundle由一个配置和多个batch组成。

**batch**是一组build，具体取决于bundle的参数。如果所有build都是绿色的（即通过测试），则batch为绿色。

**build**是指我们启动一个服务器时。它可以分为sub-build。通常有针对社区版的build、企业版的build（仅在有企业分支时才有，但你可以强制构建）以及分支的迁移的build。如果每个sub-build都是绿色的，则build为绿色。

**sub-build**仅执行完整build所做工作的一部分。它用于加快CI流程。通常，它用于将post install测试拆分到4个并行实例中。如果所有测试都通过并且没有记录错误／警告，则sub-build为绿色。

> **注意**
> - 所有测试都会运行，而不考虑所做的修改。更正错误消息中的拼写错误或重构整个模块会触发相同的测试。所有模块也都会被安装。这意味着即使Runbot是绿色的，某些功能也可能无法正常工作，即你的更改依赖于更改所在模块并不依赖的模块。
> - 本地化模块（即特定国家的模块）不会安装在Runbot上（通用的除外）。一些具有外部依赖的模块也可能被排除。
> - 有一个夜间build在运行额外的测试：模块操作、本地化、单个模块安装、针对非确定性错误的多build等。为了缩短执行时间，这些测试不保留在标准CI中。

你还可以登录由Runbot构建的build。有3个可用用户：`admin`、`demo`和`portal`。密码与登录名相同。这对于在不同版本上快速测试而无需在本地构建很有用。完整日志也可获取；这些日志用于监控。

<a id="robodoo"></a>

### Robodoo

在获得召唤robodoo的权限之前，你很可能还需要积累更多一点经验，但无论如何，这里有一些说明。

Robodoo是那个将CI状态作为标签刷在你的PR上的家伙，但他也是那个将你的提交友好地集成到主仓库中的家伙。

当最后一个batch为绿色时，审阅者可以要求robodoo合并你的PR（它更像是`rebase`而不是`merge`）。然后它将进入mergebot。

<a id="mergebot"></a>

### Mergebot

[Mergebot](https://mergebot.odoo.com)是合并PR之前的最后一个测试阶段。

它将获取你分支中尚未出现在目标上的提交，将其暂存并再重新运行一次测试，包括企业版，即使你只更改了社区版中的内容。

此步骤可能会失败并显示`Staging failed`错误消息。这可能是由于

- 目标上已存在的非确定性错误。如果你是Odoo员工，你可以在此处查看这些错误：[https://runbot.odoo.com/runbot/errors](https://runbot.odoo.com/runbot/errors)
- 你引入的但之前在CI中未检测到的非确定性错误
- 与紧接之前合并的另一个提交和你正试图合并的内容之间的不兼容
- 如果你只在社区仓库中做了更改，则与企业仓库的不兼容

在要求merge bot重试之前，请始终检查问题不是由你引起的：将你的分支在目标上变基并在本地重新运行测试。

<a id="modules"></a>

## 模块

因为Odoo是模块化的，测试也需要是模块化的。这意味着测试是在添加你所添加功能的模块中定义的，并且测试不能依赖于你的模块所不依赖的模块中的功能。

**参考**：与本主题相关的文档可以在[特殊标签](../reference/backend/testing.md#reference-testing-tags)中找到。

```python
from odoo.tests.common import TransactionCase
from odoo.tests import tagged

# The CI will run these tests after all the modules are installed,
# not right after installing the one defining it.
@tagged('post_install', '-at_install')  # add `post_install` and remove `at_install`
class PostInstallTestCase(TransactionCase):
    def test_01(self):
        ...

@tagged('at_install')  # this is the default
class AtInstallTestCase(TransactionCase):
    def test_01(self):
        ...
```

如果要测试的行为可能因安装另一个模块而改变，你需要确保设置了标签`at_install`；否则，你可以使用标签`post_install`来加快CI并确保它在不应改变时不被改变。

<a id="writing-a-test"></a>

## 编写测试

**参考**：与本主题相关的文档可以在[Python unittest](https://docs.python.org/3/library/unittest.html)和[测试Odoo](../reference/backend/testing.md#reference-testing)中找到。

在编写测试之前，有几件事需要考虑

- 测试应独立于数据库中当前的数据（包括演示数据）
- 测试不应通过留下／更改残留数据来影响数据库。这通常由测试框架通过回滚来完成。因此，你绝不能在测试中调用`cr.commit`（在业务代码的其他任何地方也不能）。
- 对于错误修复，测试应在应用修复之前失败，在应用之后通过。
- 不要测试已在其他地方测试过的内容；你可以信任ORM。业务模块中的大多数测试应仅测试业务流程。
- 你应该不需要将数据刷新到数据库中。

> **注意**
> 记住`onchange`仅适用于表单视图，而不适用于在python中更改属性。这同样适用于测试。如果你想模拟表单视图，可以使用`odoo.tests.Form`。

测试应位于模块根目录下的`tests`文件夹中。每个测试文件名应以`test_`开头，并导入到测试文件夹的`__init__.py`中。你不应在模块的`__init__.py`中导入测试文件夹／模块。

```bash
estate
├── models
│   ├── *.py
│   └── __init__.py
├── tests
│   ├── test_*.py
│   └── __init__.py
├── __init__.py
└── __manifest__.py
```

所有测试都应扩展`odoo.tests.common.TransactionCase`。你通常定义一个`setUpClass`和测试。在编写`setUpClass`之后，你在类中有一个可用的`env`，可以开始与ORM交互。

这些测试类构建在python模块`unittest`之上。

```python
from odoo.tests.common import TransactionCase
from odoo.exceptions import UserError
from odoo.tests import tagged

# The CI will run these tests after all the modules are installed,
# not right after installing the one defining it.
@tagged('post_install', '-at_install')
class EstateTestCase(TransactionCase):

    @classmethod
    def setUpClass(cls):
        # add env on cls and many other things
        super(EstateTestCase, cls).setUpClass()

        # create the data for each tests. By doing it in the setUpClass instead
        # of in a setUp or in each test case, we reduce the testing time and
        # the duplication of code.
        cls.properties = cls.env['estate.property'].create([...])

    def test_creation_area(self):
        """Test that the total_area is computed like it should."""
        self.properties.living_area = 20
        self.assertRecordValues(self.properties, [
           {'name': ..., 'total_area': ...},
           {'name': ..., 'total_area': ...},
        ])


    def test_action_sell(self):
        """Test that everything behaves like it should when selling a property."""
        self.properties.action_sold()
        self.assertRecordValues(self.properties, [
           {'name': ..., 'state': ...},
           {'name': ..., 'state': ...},
        ])

        with self.assertRaises(UserError):
            self.properties.forbidden_action_on_sold_property()
```

> **注意**
> 为了更好的可读性，请根据测试范围将测试拆分到多个文件中。你还可以拥有一个大多数测试都应继承的Common类；此common类可以定义模块的整个设置。例如，在[account](https://github.com/odoo/odoo/blob/19.0/addons/account/tests/common.py)中。

> **练习**
> 更新代码，使任何人都不能：
>
> - 为已售房产创建报价
> - 出售没有任何已接受报价的房产
>
> 并为这两种情况创建测试。此外，检查可出售房产在出售后是否被正确标记为已售。

> **练习**
> 有人总是在你取消勾选Garden复选框时破坏Garden Area和Orientation的重置。确保这种情况不再发生。
>
> 提示：记住上面一点关于`Form`的说明。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/tutorials/unit_tests.html
