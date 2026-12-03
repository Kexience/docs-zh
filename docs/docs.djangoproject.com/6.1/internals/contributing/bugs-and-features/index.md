---
source_url: https://docs.djangoproject.com/en/6.1/internals/contributing/bugs-and-features/
source_hash: sha256:8ec44bbdd0004ddc2170c4872fca3f19869e8ab41df1f719bf76302845610643
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 报告 bug 与请求新特性

> **重要**
>
> 请**只**把安全问题报告到 `security@djangoproject.com`。这是一个非公开的列表，只对长期且高度可信的 Django 开发者开放，其存档不对外公开。更多细节请见[我们的安全政策](../../security/index.md)。

## 报告 bug

在[工单跟踪器](https://code.djangoproject.com/)上报告 bug 之前，请考虑以下几点：

- 通过[搜索](https://code.djangoproject.com/search)或运行工单跟踪器中的[自定义查询](https://code.djangoproject.com/query)，确认是否已经有人提交了该 bug 报告。
- 不要用工单系统来问支持性问题。请使用 [Django 论坛](https://forum.djangoproject.com/)或 [Django Discord 服务器](https://chat.djangoproject.com)。
- 不要在未于 [Django 论坛](https://forum.djangoproject.com/)上达成共识的情况下，重新打开已被标记为“wontfix”（不予修复）的问题。
- 不要在未让某个问题走完[新特性想法](https://github.com/orgs/django/projects/24/) GitHub 项目流程的情况下，重新打开已被标记为“needsnewfeatureprocess”（需要新特性流程）的问题。
- 不要用工单跟踪器进行冗长的讨论，因为它们很可能会丢失。如果某个工单有争议，请把讨论移到 [Django 论坛](https://forum.djangoproject.com/)。

写得好的 bug 报告*极其*有帮助。不过，使用任何 bug 跟踪系统都有一定的额外开销，所以我们很感激你帮助让工单跟踪器尽可能有用。具体来说：

- **要**阅读[常见问题](../../../faq/index.md)，看看你的问题是不是一个众所周知的疑问。
- 如果你不确定看到的是不是 bug，**要***先*在 [Django 论坛](https://forum.djangoproject.com/)或 [Django Discord 服务器](https://chat.djangoproject.com)上提问。
- **要**写出完整、可复现、具体的 bug 报告。你必须包含清晰简洁的问题描述，以及一组复现步骤。尽可能多地添加调试信息：代码片段、测试用例、异常回溯、截图等。一个精巧的小测试用例是报告 bug 的最好方式，因为它给我们提供了一种快速确认该 bug 的有用途径。
- **不要**只是为了宣布你提交了 bug 报告就去 [Django 论坛](https://forum.djangoproject.com/)发帖。所有工单都会被邮寄到另一个列表 [django-updates](../../mailing-lists/index.md#django-updates-mailing-list)，由开发者和感兴趣的社区成员跟踪；工单提交时我们就看到了。

要了解工单创建之后的生命周期，参见[分诊工作流](../triaging-tickets/index.md#triage-workflow)。

### 报告用户界面 bug

如果你的 bug 涉及任何视觉方面的内容，还有几条额外的指南需要遵循：

- 在工单中附上截图，截图相当于最小测试用例的视觉形式。展示问题本身，而不是你对浏览器所做的古怪定制。
- 如果问题难以用静态图片展示，可以考虑录一段*简短的*屏幕录像。如果你的软件允许，只截取屏幕的相关区域。
- 如果你提供了一个改变 Django UI 外观或行为的补丁，你**必须**附上修改前*和*修改后的截图/屏幕录像。缺少这些的工单会让分诊者难以快速评估。
- 截图并不能免除你遵循其他良好报告实践的义务。请务必包含 URL、代码片段，以及复现截图中可见行为的逐步说明。
- 请务必在工单上设置 UI/UX 标记，以便感兴趣的人能找到你的工单。
- 如果问题与无障碍相关，请在适用时链接到相关的[无障碍标准](../accessibility/index.md#accessibility-standards)。

## 请求新特性

我们一直在努力让 Django 变得更好，而你的特性请求是其中的关键部分。以下是一些关于如何最有效地提出请求的提示：

- 评估这个特性想法是否需要在 Django 核心中做改动。如果你的想法可以作为独立的应用或模块来开发——例如，你想支持另一种数据库引擎——我们很可能会建议你独立开发它。然后，如果你的项目获得了足够的社区支持，我们可能会考虑把它纳入 Django。
- 在[新特性想法](https://github.com/orgs/django/projects/24/) GitHub 项目中（而不是在工单跟踪器中）通过在 **Idea** 列创建新条目来提出该特性。社区和[指导委员会](../../organization/index.md#steering-council)在这里评估 Django 生态系统的新想法。对于大型或复杂的提案，这一步尤其重要。我们倾向于在开始任何开发之前先讨论对 Django 核心的任何重大改动。在某些情况下，某个特性可能更适合作为第三方包，在那里它可以独立于 Django 的发布周期演进。
- 清楚简洁地描述缺失的特性是什么，以及你希望它如何实现。如果可能，包含示例代码（不要求能运行）。
- 解释你*为什么*想要这个特性。解释一个最小用例会帮助别人理解它适合放在哪里，以及是否已经有其他方式实现同样的目标。

另见：[记录新特性](../writing-documentation/index.md#documenting-new-features)。

## 请求性能优化

关于性能回归的报告，或对性能优化的建议，应当提供基准测试和命令，以便工单分诊者复现。

关于 Django 现有基准测试的更多细节，参见 [django-asv 基准测试](../writing-code/submitting-patches/index.md#django-asv-benchmarks)。

## 我们如何做决定

只要可能，我们的目标是达成大致共识。在[新特性想法](https://github.com/orgs/django/projects/24/) GitHub 项目的问题中，使用表情符号回应来跟踪社区反馈。每个回应被赋予以下含义：

- 👍：我支持这个特性，并且会使用它
- 👎：我反对这个特性，或者认为它会给我或 Django 带来问题
- 😕：我对这个特性没有强烈意见
- 🎉：这个特性看起来是一个直接且有益的补充

[指导委员会](../../organization/index.md#steering-council)会定期审查项目中的想法，把那些获得社区支持的想法推进到以下阶段：

- 想法（Idea）
- 已批准 - 想法细化 - 团队创建（Approved - Idea refinement - Team creation）
- 进行中（In progress）
- 可用方案 - 审查 - 反馈（Working solution - Review - Feedback）
- 需要维护者（仅限 Django）（Needs maintainer (Django only)）
- 完成（Done）

偶尔，关于特性想法或 Django 方向的讨论也会在 Django 论坛上进行。这些讨论可能包括非正式投票，采用由 Apache 发明、Python 自身也在使用的投票方式，投票值为 +1、+0、-0 或 -1。大致翻译过来，这些投票的含义是：

- +1：“我喜欢这个想法，并且我强烈支持它。”
- +0：“我觉得还行。”
- -0：“我不兴奋，但我不会挡路。”
- -1：“我强烈反对，看到这个想法变成现实会非常不高兴。”

虽然这些投票是非正式的，但会被非常认真地对待。经过一段合适的投票期后，如果出现了明显的共识，我们就会遵循投票结果。

## 如何测试 Django 的预发行版

测试预发行版是为 Django 做贡献的绝佳方式。早期测试者能在最终发布之前帮助发现 bug，从而确保每个人都能更顺利地升级。

### 前置条件

在测试预发行版之前，重要的是你的项目在最新的 Django 稳定发行版上运行顺畅。这样，任何回归都能归因于预发行版。关于如何更新到最新状态，参见[如何将 Django 升级到更新的版本](../../../howto/upgrade-version/index.md)指南。

为确保你的项目已准备就绪，你还应该：

- **阅读发行说明：** 查看即将发布的版本的[发行说明](https://docs.djangoproject.com/en/6.1/releases/)，了解已弃用特性的升级路径，或者较小的向后不兼容改动。
- **解决弃用警告：** 在启用弃用警告的情况下运行测试，以了解需要采取的后续操作：

  ```console
  $ python -Wa manage.py test
  ```

### 测试你的项目

你可以用 `pip` 安装最新的预发行版：

```console
$ python -m pip install --pre Django
```

安装之后，运行你项目的测试套件。不要只是检查测试是否通过，还应尝试以下做法：

- **检查依赖支持：** 通过查看 PyPI 上的 Django 版本分类器，判断主要依赖是否支持新版本。既然那些项目也重视早期 bug 报告，就不要因为缺少支持而阻止自己去测试。
- **监控性能：** 你可以带 [`test
  --durations`](../../../ref/django-admin/index.md#cmdoption-test-durations) 选项运行测试，以找出潜在的性能回归。
- **在 CI 中自动化测试：** 考虑用预发行版运行你的持续集成（CI）流水线。
- **手动测试：** 自动化测试固然很好，但手动测试应用的主要工作流是验证与新发行版兼容性的重要一环。

### 报告问题

如果你发现了 bug，请通过 [Django 问题跟踪器](https://code.djangoproject.com/)报告它，以便在最终发布前修复。创建工单时，务必把 Django 版本字段设为你正在测试的确切预发行版版本。

如果你怀疑存在回归，报告导致它的具体提交会很有帮助。说明见[二分定位回归问题](../triaging-tickets/index.md#bisecting-a-regression)。

你也可以在 [Django 论坛](https://forum.djangoproject.com/)的[预发行版](https://forum.djangoproject.com/c/announcements/prereleases/32)分类中讨论任何问题或分享反馈。
