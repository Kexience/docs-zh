---
source_url: https://docs.djangoproject.com/en/6.1/internals/contributing/new-contributors/
source_hash: sha256:611d93bb93397ae2b22f72c675941db22df876c5c25bcf87c80ad6870ab9077c
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 给新贡献者的建议

你是新贡献者，不确定该做什么？想帮忙但就是不知道从哪儿开始？这一节就是为你准备的。

> **动手跑起来！**
>
> 如果你是第一次为 Django 做贡献，[为 Django 编写你的第一个贡献](../../../intro/contributing/index.md)教程会向你介绍相关工具和工作流。

本页包含更一般性的建议，讲你可以用什么方式为 Django 做贡献，以及如何着手。

如果你想找关于做出代码贡献的详细参考，请见[贡献代码](../writing-code/index.md)文档。

## 第一步

从这些步骤开始，去了解 Django 的开发流程。

### 分诊工单

如果某个[未审查的工单](https://code.djangoproject.com/query?status=!closed&stage=Unreviewed)报告了一个 bug，试着复现它。如果你能复现并且它看起来有效，就注明你已确认该 bug 并接受这个工单。请确保该工单被归到正确的组件区域。考虑写一个补丁为该 bug 的行为添加测试，即使你不修复 bug 本身。更多内容见[我能如何帮助开发？](../triaging-tickets/index.md#how-can-i-help-with-triaging)。

### 审查已接受工单的补丁

这会帮助你熟悉代码库和流程。如果补丁需要文档或测试，就标记相应的标志。看一下补丁所做的改动，并留意与较旧但仍受支持的 Python 版本不兼容的语法。[运行测试](../writing-code/unit-tests/index.md)并确保它们通过。在可能且相关的情况下，试着在 SQLite 之外的数据库上运行它们。留下评论和反馈！

### 让旧补丁保持最新

很多时候，在补丁提交之后到它被审查之间的这段时间里，代码库会发生变化。请确保它仍然能干净地应用，并且按预期工作。更新补丁既有用又重要！更多内容见[贡献检查清单](../writing-code/submitting-patches/index.md#patch-review-checklist)。

### 写一些文档

Django 的文档很棒，但它总有改进的余地。你发现了错别字？你觉得某处应该说明得更清楚？那就去提出一个文档补丁吧！另见[编写文档](../writing-documentation/index.md)指南。

> **注意**
>
> [报告页面](https://code.djangoproject.com/wiki/Reports)包含指向许多有用的 Trac 查询的链接，其中几个对上面建议的工单分诊和补丁审查很有用。

### 签署贡献者许可协议

你写的代码属于你或你的雇主。如果你的贡献超过一两行代码，你可以选择签署 [CLA](https://www.djangoproject.com/foundation/cla/)。更详细的解释见[贡献者许可协议常见问题](https://www.djangoproject.com/foundation/cla/faq/)。

## 指南

作为一个大型项目的新人，很容易感到挫败。这里有一些建议，能让你的 Django 工作更有用、更有收获。

### 选一个主题领域

这应当是你关心的、你熟悉的或者你想了解的东西。你不必已经是想要工作的领域的专家；你通过对代码的持续贡献成为专家。

### 分析工单的上下文与历史

Trac 并不是绝对的；上下文和字面内容同样重要。阅读 Trac 时，你需要考虑是谁说的，以及是什么时候说的。两年前对某个想法的支持，并不一定意味着这个想法现在仍然有支持。你还需要注意谁*没有*发言——例如，如果一位有经验的贡献者近期没有参与某个讨论，那么这个工单可能不具备进入 Django 所需的支持。

### 从小处开始

小的议题比大的议题更容易获得反馈。看看[容易上手的任务](https://code.djangoproject.com/query?status=!closed&easy=1)。

### 在投入大任务之前先确认支持

这意味着在修复问题之前先让别人确认该 bug 确实存在，以及在开始实现之前确保对所提议的特性已经达成共识。

### 大胆一些！留下反馈！

有时候向全世界表达你的看法、说“这个工单是对的”或“这个补丁需要改进”会让人害怕，但这是项目向前推进的唯一途径。广大 Django 社区的贡献最终产生的影响远大于任何单个人。没有**你**，我们做不到！

### 把东西标记为“Ready For Check-in”时要谨慎

如果你真的不确定某个工单是否就绪，就不要那样标记它。改为留一条评论，让别人知道你的想法。如果你大部分确定但并不完全确定，你也可以试着在 [Django Discord 服务器](https://chat.djangoproject.com)的 `#contributing-getting-started` 频道上问一问，看看别人能否证实你的疑虑。

### 等待反馈，并回应你收到的反馈

专注于一两个工单，从头到尾把它们跟完，然后重复。那种同时接手大量工单、任其中一些半途而废的撒网式做法，最终弊大于利。

### 严格要求

当我们说“[**PEP 8**](https://peps.python.org/pep-0008/)，并且必须有文档和测试”时，我们是认真的。如果补丁没有文档和测试，那最好有充分的理由。像“我找不到这个特性的任何现有测试”这样的论据没有多少说服力。虽然这可能是事实，但那只意味着你有一项格外重要的工作——为那个特性编写第一批测试，而不是说你可以完全免于写测试。

### 有耐心

你的工单或补丁并不总能被快速审查。这不是针对个人。有大量工单和拉取请求需要处理。

让补丁保持最新很重要。在 Trac 上查看工单，确保在你处理完所有审查意见之后，*Needs tests*、*Needs documentation* 和 *Patch needs improvement* 这几个标志都被取消勾选。

请记住 Django 有八个月的发布周期，所以你的补丁有充足的时间被审查。

最后，一份时机恰当的提醒会有所帮助。关于这方面的想法，见[贡献代码常见问题](../../../faq/contributing/index.md#new-contributors-faq)。
