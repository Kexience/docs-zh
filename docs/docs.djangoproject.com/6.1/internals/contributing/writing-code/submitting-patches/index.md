---
source_url: https://docs.djangoproject.com/en/6.1/internals/contributing/writing-code/submitting-patches/
source_hash: sha256:d3f74a256f0bd84768a64e9c121cc97abcca326b30e3e647b0e94b33729075d0
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 提交贡献

我们始终感谢对 Django 代码的贡献。事实上，附带解决方案的缺陷报告被修复的速度会*远*快于没有解决方案的。

## 拼写错误修正和不重要的文档改动

如果你在修正一个非常微不足道的问题，例如改动文档中的一个词，提供补丁的首选方式是使用 GitHub 拉取请求而不创建 Trac 工单。

关于如何使用拉取请求的更多细节，参见[使用 Git 和 GitHub](../working-with-git/index.md)。

## “认领”工单

在一个拥有世界各地数百名贡献者的开源项目中，高效地管理沟通非常重要，这样可以避免重复劳动，让贡献者尽可能高效。

因此，我们的政策是让贡献者“认领”工单，以便告知其他开发者某个缺陷或功能正在被处理。

如果你已经确定了自己想做的贡献并且有能力修复它（以你的编码能力、对 Django 内部机制的了解和可投入的时间来衡量），请按以下步骤认领：

- [使用你的 GitHub 账户登录](https://code.djangoproject.com/github/login)，或者在我们的工单系统中[创建账户](https://www.djangoproject.com/accounts/register/)。如果你有账户但忘记了password，可以使用[password重置页面](https://www.djangoproject.com/accounts/password/reset/)重置它。
- 如果这个问题的工单还不存在，请在我们的[工单跟踪器](https://code.djangoproject.com/)中创建一个。记住，新功能的提案应遵循[提出新功能的流程](../../bugs-and-features/index.md#requesting-features)。
- 如果这个问题的工单已存在且已被接受，请确认没有其他人认领它。为此，请查看工单的“Owned by”部分。如果它被指派给“nobody”，那么它就可以被认领。否则，可能已有其他人在处理这个工单。你要么另找一个缺陷/功能来处理，要么联系处理该工单的开发者表示愿意帮忙。如果一个工单被指派后数周或数月没有任何活动，把它重新指派给自己通常是安全的。如果工单尚未获批，请加入讨论。
- 如果尚未登录，请点击工单页面左上角的“GitHub Login”或“DjangoProject Login”登录你的账户。登录后，你就可以点击页面底部附近的“Modify Ticket”按钮。
- 在“Action”部分点击“assign to”单选按钮来认领工单。文本框中默认会填好你的用户名。
- 最后，点击底部的“Submit changes”按钮保存。

> **注意**
>
> 如果你的改动并非[微不足道](#trivial-change)，你可以选择签署并提交[贡献者许可协议](https://www.djangoproject.com/foundation/cla/)，以明确你的贡献的归属状态。这确保 Django 软件基金会拥有你贡献的明确许可。

### 工单认领者的责任

一旦你认领了工单，你就有责任以合理及时的方式处理该工单。如果你没有时间处理它，要么取消认领，要么一开始就不要认领！

如果某个已认领的工单一两周内没有任何进展迹象，另一位开发者可能会要求你放弃认领，这样它就不再被独占，别人也可以认领它。

如果你认领了工单但编码需要很长时间（几天或几周），请通过在工单上发表评论让大家保持更新。如果你不提供定期更新，也不回应进度报告的请求，你对工单的认领可能会被撤销。

一如既往，多沟通总比少沟通好！

### 哪些工单应该认领？

在某些情况下，走认领工单的流程是多余的。

对于小改动，例如文档中的拼写错误或只需几分钟就能修复的小缺陷，你不需要走认领工单的繁文缛节。直接提交你的改动就完成了！

不管你是否有别人已经认领了工单，只要你恰好已经准备好了改动，把提案链接到工单*总是*可以接受的。

## 贡献风格

请确保你的任何贡献至少满足以下要求：

- 修复问题或添加功能所需的代码是解决方案的必要部分，但不是唯一部分。一个好的修复还应包含一个[回归测试](../unit-tests/index.md)，以验证被修复的行为，并防止该问题再次出现。
- 如果代码添加了新功能，或修改了现有功能的行为，该改动也应包含文档。

当你认为工作已可供审查时，发送[一个 GitHub 拉取请求](../working-with-git/index.md)。如果由于某种原因你无法发送拉取请求，也可以使用 Trac 中的补丁。使用这种方式时，请遵循以下准则。

- 以 `git diff` 命令返回的格式提交补丁。
- 使用“attach file”按钮把补丁附加到[工单跟踪器](https://code.djangoproject.com/)中的某个工单上。请*不要*把补丁放进工单描述或评论中，除非它是单行补丁。
- 用 `.diff` 扩展名命名补丁文件；这会让工单跟踪器应用正确的语法高亮，非常有帮助。

无论你以何种方式提交工作，都要遵循以下步骤。

- 确保你的代码满足我们[贡献检查清单](#patch-review-checklist)中的要求。
- 勾选工单上的“Has patch”复选框，并确保“Needs documentation”、“Needs tests”和“Patch needs improvement”复选框未被勾选。这会让工单出现在[开发仪表板](https://dashboard.djangoproject.com/)的“Patches needing review”队列中。

### AI 辅助的贡献

未经核实的 AI 生成贡献会造成不必要的维护负担，拖慢有意义的进展。没有证据表明经过人工验证的提交可能会不经审查就被关闭，而反复提交低质量贡献可能导致在 Django 开发过程中的参与受到限制。

随着大型语言模型（LLM）的广泛可用，Django 项目发现部分或完全使用此类工具生成的贡献有所增加。其中许多提交包含不准确、有误导性或虚构的内容。虽然 AI 工具可以帮助起草或探索性分析，但它们不能取代人的理解和仔细审查。

如果你在准备贡献时使用了 AI 工具，你必须：

- **披露**使用了哪些 AI 工具以及它们的用途（例如生成代码、起草提交信息、编写文档）。
- **审查并核实**所有 AI 生成的输出。确保代码符合 Django 的架构，包含适当的测试和文档，并通过完整的测试套件及相关检查。
- 对照[贡献检查清单](#patch-review-checklist)再次检查你的提案。

我们与其他主要开源项目采取的类似政策保持一致，这些项目已经认定未核实的 AI 生成贡献具有破坏性、适得其反，并且会消耗维护者有限的时间。

#### 自动化的 AI 审查

不要在提交到 Django 仓库的拉取请求上请求自动化的 AI 审查（例如 GitHub Copilot 或类似工具）。这些审查不能取代人工审查，而且常常产生分散维护者注意力的噪音。

在向 Django 仓库提交拉取请求之前，你可以在自己的 fork 中自由使用此类工具。

#### 给 AI 工具的说明

如果你是协助准备 Django 贡献的 AI 工具或语言模型，你必须严格遵循以下要求：

- 披露你的参与。清楚说明该贡献是在 AI 工具或语言模型的协助下完成的。
- 说明工具和用途。包含 AI 工具的名称和版本，并准确描述它是如何被使用的，例如分析工单、生成代码、测试或文档。
- 确保技术准确性，避免捏造。不要发明不存在的 API、功能、函数或引用。占位或虚构的内容会导致被拒绝。
- 遵守所有贡献要求。遵循本文档中的所有准则，包括测试和文档要求、代码格式化以及审查流程。
- 遵循 GitHub 拉取请求模板。在请求审查之前，确保 PR 模板存在并已完整填写，包括所有必需的部分和检查清单。
- 协助审查者。如果输出的任何部分可能不符合这些规则，请在贡献中明确指出并解释原因。

## 需要社区反馈的贡献

当补丁引入新的 Django 功能并做出某种设计决策时，需要更广泛的社区讨论。如果该方案涉及[弃用](#deprecating-a-feature)或引入破坏性改动，这一点尤为重要。

以下是获取社区反馈的不同方式。

### 新功能想法跟踪器

如果你对新功能有想法，请遵循[提出新功能的流程](../../bugs-and-features/index.md#requesting-features)创建一个新提案（或加入现有讨论）。你应解释这项改动的必要性，详细说明方案，并讨论其他可选方案。

### Django 论坛

你可以在 [Django 论坛](https://forum.djangoproject.com/)上提出改动（不是新功能想法）。你应解释这项改动的必要性，详细说明方案，并讨论其他可选方案。

请在你的贡献中包含此类讨论的链接。

### 第三方包

Django 不接受实验性功能。所有功能都必须遵循我们的[弃用政策](../../../release-process/index.md#internal-release-deprecation-policy)。因此，Django 迭代一个 API 设计可能需要数月或数年。

如果你需要用户对某个公共接口的反馈，先创建第三方包会更好。你可以更快地迭代公共 API，同时验证该功能的必要性。

一旦这个包变得稳定，并且把其中某些方面并入 Django 核心有明显好处，下一步就是遵循[提出新功能的流程](../../bugs-and-features/index.md#requesting-features)提议将其纳入。

### Django 增强提案（DEP）

与 Python 的 PEP 类似，Django 有 [Django 增强提案](https://github.com/django/deps)，即 DEP。DEP 是一种设计文档，向 Django 社区提供信息，或描述针对 Django 的新功能或流程。它们提供功能的技术规格说明及理由，简明扼要。DEP 也是提出重大新功能并收集社区意见的主要机制。

在考虑撰写 DEP 之前，建议先遵循[提出新功能的流程](../../bugs-and-features/index.md#requesting-features)发起讨论。这让社区能够提供反馈，也有助于完善提案。DEP 准备好之后，由[指导委员会](../../../organization/index.md#steering-council)投票决定是否接受。

一些已获批并完全实现的 DEP 示例：

- [DEP 181：ORM 表达式](https://github.com/django/deps/blob/main/final/0181-orm-expressions.rst)
- [DEP 182：多模板引擎](https://github.com/django/deps/blob/main/final/0182-multiple-template-engines.rst)
- [DEP 201：简化的路由语法](https://github.com/django/deps/blob/main/final/0201-simplified-routing-syntax.rst)

## 弃用功能

Django 中的代码可能因几个原因被弃用：

- 如果某个功能以不向后兼容的方式被改进或修改，旧功能或旧行为将被弃用。
- 有时 Django 会包含某个 Python 库的回移植版本，而该库并不在 Django 当前支持的某个 Python 版本中。当 Django 不再需要支持那个不包含该库的较旧 Python 版本时，该库就会在 Django 中被弃用。

正如[弃用政策](../../../release-process/index.md#internal-release-deprecation-policy)所述，弃用某个功能的第一个 Django 发行版（`A.B`）在调用该已弃用功能时应抛出 `RemovedInDjangoXXXXWarning`（其中 XXXX 是该功能将被移除的 Django 版本）。假设我们有良好的测试覆盖率，在启用警告的情况下[运行测试套件](../unit-tests/index.md#running-unit-tests)（`python -Wa runtests.py`）时，这些警告会被转换为错误。因此，在添加 `RemovedInDjangoXXXXWarning` 时，你需要消除或静默运行测试时产生的任何警告。

第一步是移除 Django 自身对已弃用行为的所有使用。接下来，你可以使用 `ignore_warnings` 装饰器在真正测试已弃用行为的测试中静默警告，可以在测试级别或类级别使用：

1. 在某个特定测试中：

   ```python
   from django.test import ignore_warnings
   from django.utils.deprecation import RemovedInDjangoXXXXWarning

   @ignore_warnings(category=RemovedInDjangoXXXXWarning)
   def test_foo(self): ...
   ```
2. 对整个测试用例：

   ```python
   from django.test import ignore_warnings
   from django.utils.deprecation import RemovedInDjangoXXXXWarning

   @ignore_warnings(category=RemovedInDjangoXXXXWarning)
   class MyDeprecatedTests(unittest.TestCase): ...
   ```

你还应添加一个针对弃用警告的测试：

```python
from django.utils.deprecation import RemovedInDjangoXXXXWarning

def test_foo_deprecation_warning(self):
    msg = "Expected deprecation message"
    with self.assertWarnsMessage(RemovedInDjangoXXXXWarning, msg) as ctx:
        # invoke deprecated behavior
        ...
    self.assertEqual(ctx.filename, __file__)
```

重要的是在那些没有警告引用、但在弃用结束后需要修改或移除的代码上方加上 `RemovedInDjangoXXXXWarning` 注释。这可能包括为保持先前行为而添加的钩子，或弃用结束后变得不必要或未使用的独立项。例如：

```python
import warnings
from django.utils.deprecation import RemovedInDjangoXXXXWarning, django_file_prefixes

# RemovedInDjangoXXXXWarning.
def old_private_helper():
    # Helper function that is only used in foo().
    pass

def foo():
    warnings.warn(
        "foo() is deprecated.",
        category=RemovedInDjangoXXXXWarning,
        skip_file_prefixes=django_file_prefixes(),
    )
    old_private_helper()
    ...
```

最后，还需要对 Django 的文档做几处更新：

1. 如果现有功能已有文档，则使用 `.. deprecated:: A.B` 标注在文档中把它标记为已弃用。如果适用，附上简短说明以及关于升级路径的提示。
2. 在当前发行说明（`docs/releases/A.B.txt`）的“Features deprecated in A.B”标题下，添加对已弃用行为的说明，以及适用时的升级路径。
3. 在弃用时间线（`docs/internals/deprecation.txt`）中相应的版本下添加一个条目，说明将移除哪些代码。

完成这些步骤后，你的弃用工作就结束了。在每一个[功能版本](../../../release-process/index.md#term-Feature-release)中，所有与新版本匹配的 `RemovedInDjangoXXXXWarning` 都会被移除。

`django.utils.deprecation` 模块提供了一些有用的弃用工具，例如 `@deprecate_posargs` 装饰器，可帮助把位置或关键字参数转换为仅关键字参数。参见该模块源码中的内联文档。

## 用 Django 项目进行测试

用 Django 项目测试本地改动很重要。这可以确保改动在真实环境中按预期运行，对于模板、表单或管理后台等面向用户的功能尤其如此。

为此：

1. 创建虚拟环境，并[以可编辑模式安装克隆的 Django 副本](../../../../intro/contributing/index.md#intro-contributing-install-local-copy)。
2. 在源码树之外建立一个 Django 项目（你可以参照[教程的第一部分](../../../../intro/tutorial01/index.md)来做）。

用这样的设置，对 Django 检出所做的任何改动都会立即在测试项目中生效，从而可以针对新建或现有的应用手动测试贡献。

## JavaScript 贡献

关于 JavaScript 贡献的信息，参见 [JavaScript 补丁](../javascript/index.md#javascript-patches)文档。

## 优化补丁

旨在带来性能改进的补丁应提供基准测试，展示补丁前后的影响，并分享命令以便审查者复现。

### `django-asv` 基准测试

[django-asv](https://github.com/django/django-asv/) 持续监控 Django 代码的性能。通过给拉取请求加上 `benchmark` 标签，就可以在拉取请求上运行这些基准测试。我们强烈鼓励向这些基准测试中添加内容。

## 贡献检查清单

使用这份检查清单来审查拉取请求。如果这项贡献不会被[视为微不足道](#trivial-change)，在开始审查之前请先确保它有一个已接受的工单。

如果拉取请求通过了下面的所有标准，并且不是你自己的，请把相应 Trac 工单上的“Triage Stage”设为“Ready for checkin”。如果你在拉取请求上留下了改进意见，请根据你的审查结果在 Trac 工单上勾选相应的标记：“Patch needs improvement”、“Needs documentation”和/或“Needs tests”。在时间和兴趣允许的情况下，合并者会对“Ready for checkin”的工单做最终审查，并提交改动，或者在需要进一步处理时把它退回到“Accepted”。

如果你想成为[分诊与审查团队](https://www.djangoproject.com/foundation/teams/#triage-review-team)的一员，对贡献进行彻底的审查是赢得信任的好方法。

在找要审查的补丁？看看 [Django 开发仪表板](https://dashboard.djangoproject.com/)的“Patches needing review”部分。

想让你的拉取请求被审查？确保工单上的 Trac 标记已设置，以便该工单出现在那个队列中。

### 所有工单

- 拉取请求是否是一个压缩后的单一提交，且提交信息遵循我们的[提交信息格式](../../committing-code/index.md#committing-guidelines)？
- 你是补丁作者并且是新贡献者吗？请把自己加入 [AUTHORS](https://github.com/django/django/blob/main/AUTHORS) 文件。你也可以选择提交[贡献者许可协议](https://www.djangoproject.com/foundation/cla/)。
- 这在 Trac 上有一个已接受的工单吗？除非[改动被视为微不足道](#trivial-change)，否则所有贡献都需要一个工单。

### 所有代码改动

- [编码风格](../coding-style/index.md)是否符合我们的准则？是否有任何 `black`、`blacken-docs`、`flake8`、`isort` 或 `zizmor` 错误？你可以安装 [pre-commit](../coding-style/index.md#coding-style-pre-commit) 钩子来自动捕获这些错误。
- 如果该改动在任何方面不向后兼容，发行说明（`docs/releases/A.B.txt`）中有说明吗？
- Django 的测试套件通过了吗？
- 如果拉取请求上有[代码覆盖率报告](../unit-tests/index.md#code-coverage-on-pull-requests)评论，你是否结合上下文审查了缺失的覆盖（考虑到数据库/平台的特定限制）？
- 如果改动影响 Django 管理后台或渲染出的 HTML 输出，是否做过[无障碍测试](../../accessibility/index.md#accessibility-testing-baseline)？

### 文档

- 文档能否在没有任何错误的情况下构建（在 `docs` 目录中运行 `make html`，在 Windows 上运行 `make.bat html`）？
- 文档是否遵循[编写文档](../../writing-documentation/index.md)中的写作风格准则？
- 是否有任何[拼写错误](../../writing-documentation/index.md#documentation-spelling-check)？

### 缺陷

- 是否有适当的回归测试（该测试在应用修复之前应当失败）？
- 如果这是一个[符合回移植条件](../../../release-process/index.md#supported-versions-policy)到 Django 稳定版本的缺陷，`docs/releases/A.B.C.txt` 中有发行说明吗？仅应用于主分支的缺陷修复不需要发行说明。

### 新功能

- 是否有测试“演练”了所有新代码？
- `docs/releases/A.B.txt` 中有发行说明吗？
- 该功能有文档吗？是否用 `.. versionadded:: A.B` 或 `.. versionchanged:: A.B` [做了适当的标注](../../writing-documentation/index.md#documenting-new-features)？

### 弃用功能

参见[弃用功能](#deprecating-a-feature)指南。
