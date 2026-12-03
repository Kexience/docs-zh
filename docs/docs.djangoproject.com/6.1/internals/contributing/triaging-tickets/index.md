---
source_url: https://docs.djangoproject.com/en/6.1/internals/contributing/triaging-tickets/
source_hash: sha256:9665c0223857cdf3a949177ae585fa72d6689d854d57211c8fad9a0091e5aec7
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 分诊工单

Django 使用 [Trac](https://code.djangoproject.com/) 来管理代码库上的工作。Trac 是一座由社区照料的花园，里面是人们发现的 bug 和 Django 决定添加的特性。就像任何花园一样，有时有杂草要拔，有时有花朵和蔬菜要采。我们需要你来帮忙分辨两者，最终我们大家都会一起受益。

像所有花园一样，我们可以向往完美，但现实中并不存在完美。即使在最整洁的花园里，也仍然有蜗牛和昆虫。在社区花园里，还有一些好心人——怀着最好的意图——给杂草施肥、给玫瑰下毒。整个社区的工作就是自我管理、把问题维持在最低限度，并教育新加入社区的人，让他们成为有价值的贡献成员。

同样，虽然我们期望 Trac 完美地反映 Django 的进展状况，但我们承认这不会发生。通过把维护 Trac 的负担分摊给社区，我们接受会出现错误。Trac 是“大体准确”的，我们容许它有时会出错。这没关系。我们是带着截止期限的完美主义者。

我们依靠社区持续参与、尽可能让工单保持准确，并在出现困惑或分歧时把问题提到 [Django 论坛](https://forum.djangoproject.com/)上讨论。

Django 是一个社区项目，每一份贡献都有帮助。没有**你**，我们做不到！

## 分诊工作流

遗憾的是，并非工单跟踪器中的所有报告都提供了所有[必需的细节](../bugs-and-features/index.md#reporting-bugs)。有不少工单提出了解决方案，但那些方案未必满足[遵循贡献指南](../writing-code/submitting-patches/index.md#patch-style)的全部要求。

帮忙的一种方式是对其他用户创建的工单进行*分诊*。

工作流的大部分都建立在工单[分诊阶段](#triage-stages)这一概念之上。每个阶段描述了一个给定工单在其生命周期中任一时刻所处的位置。连同少量标志，这个属性可以轻松告诉我们每个工单在等什么、在等谁。

既然一图胜千言，我们就从图开始：

![Django 的工单分诊工作流](https://docs.djangoproject.com/en/6.1/_images/contribution_process.svg)

这张图里有四个角色。维护者（也称为 Fellow）通常参与所有角色，但 Django 社区中的任何人都可以参与除合并者之外的任何角色。[合并者角色](../../organization/index.md#mergers-team)由[指导委员会](../../organization/index.md#steering-council)投票授予。

- 分诊者：任何人都可以承担这个角色，方法是检查工单是否描述了一个真实的问题，并让跟踪器保持有条理。
- bug 修复者：任何人都可以做贡献，方法是打开一个拉取请求并为工单的解决方案工作。
- 审查者：任何人都可以[审查拉取请求](#reviewing-patches)并提出改进建议。
- 合并者：拥有提交权限、对是否合并某个改动做最终决定的人。

> **我们说“任何人”时，指的就是你！**
>
> 我们的 Trac 系统和 GitHub 仓库是有意对公众开放的。任何人都可以通过处理工单、分诊工单和审查改动来帮忙。Django 是一个社区项目，我们鼓励[社区进行分诊与协作](#how-can-i-help-with-triaging)。我们真心希望你来帮忙！

例如，下面是一个工单的典型生命周期：

- Alice 创建一个工单，并打开一个不完整的拉取请求（缺少测试、实现不正确）。
- Bob 审查该拉取请求，把工单标记为“Accepted”，设置“needs tests”和“patch needs improvement”标志，并留下一条评论说明 Alice 可以如何改进补丁。这会把工单自动放进“accepted”阶段内的“waiting on author”队列。
- Alice 更新拉取请求，添加测试（但还没有修正实现），并移除那两个标志。工单进入“needs PR review”队列。
- Charlie 审查该拉取请求，再次设置“patch needs improvement”标志，并留下另一条评论建议修改实现。工单退回“waiting on author”队列。
- Alice 再次更新拉取请求，这次修正了实现，并移除“patch needs improvement”标志。工单再次进入“needs PR review”队列。
- Daisy 审查该拉取请求，并把工单标记为“Ready for checkin”。
- Jacob 是一位[合并者](../../organization/index.md#mergers-team)，他审查并合并了该拉取请求。

有些工单很快走过这些步骤，而另一些则需要更多时间和讨论。每一份贡献都帮助 Django 变得更好。

## 分诊阶段

下面我们更详细地描述一个工单在其生命周期中可能流经的各个阶段。

### 未审查（Unreviewed）

该工单尚未被任何自认有资格判断该工单是否包含有效问题、或者是否因某种原因应当关闭的人审查过。未审查的工单会出现在“triage”队列中。

未审查的工单在被接受之前可能会得到进一步的细化。除非你既是工单的作者又打算提交补丁，否则不应[认领](../writing-code/submitting-patches/index.md#claiming-tickets)未审查的工单。

### 已接受（Accepted）

“已接受”的绝对含义是：工单中描述的问题是有效且可处理的。它被分成三个队列：

- **需要补丁**（Accepted + 无标志）

  工单是有效的，但还没有人为它提交补丁。这通常意味着你可以放心地开始为它编写修复。对于已被接受的 bug 而言，这一点比已被接受的特性更成立。一个 bug 的工单被接受，意味着该问题至少已被一位分诊者确认为合法 bug——并且如果可能的话大概应该修好。

  对于新特性，已接受的工单只应在该想法走完相应的[提出新特性的流程](../bugs-and-features/index.md#requesting-features)、获得社区和[指导委员会](../../organization/index.md#steering-council)的批准，或者在某份 DEP 中被接受之后存在。
- **需要 PR 审查**（Accepted + 有补丁）

  工单正在等待人们审查所提供的解决方案。这意味着下载补丁并试用它、确认它包含测试和文档、带上补丁运行测试套件，并在工单上留下反馈。
- **等待作者**（Accepted + 有补丁 + 需要修复）

  这意味着工单已被审查，并被发现还需要进一步的工作。“Needs tests”（需要测试）和“Needs documentation”（需要文档）不言自明。“Patch needs improvement”（补丁需要改进）通常会伴随工单上的一条评论，说明需要做什么来改进代码。

### 可签入（Ready For Checkin）

工单已由除提供补丁者之外的任何社区成员审查，并被发现满足可提交贡献的所有要求。现在需要一位[合并者](../../organization/index.md#mergers-team)在提交之前做最终审查。

拉取请求很多。你的补丁可能需要一段时间才能被审查。这方面的想法见[贡献代码常见问题](../../../faq/contributing/index.md#new-contributors-faq)。

### 某天/也许（Someday/Maybe）

这个阶段没有显示在图上。它被少量使用，用于跟踪长期改动。

这类工单不常见，总体上用处也较小，因为它们没有描述具体的可处理问题。

## 其他分诊属性

Trac 中有若干以复选框形式出现的标志可以设置在工单上：

### 有补丁（Has patch）

这意味着工单有一个关联的解决方案。这些方案会被审查，以确保它们遵循[文档化的指南](../writing-code/submitting-patches/index.md#patch-review-checklist)。

下面三个字段（Needs documentation、Needs tests、Patch needs improvement）仅在已经提供了补丁时才适用。

### 需要文档（Needs documentation）

这个标志用于有补丁、且需要相关文档的工单。特性的完整文档是我们能把它签入代码库的前提条件。

### 需要测试（Needs tests）

这个标志表示该补丁需要相关的单元测试。同样，这是有效贡献的必要组成部分。

### 补丁需要改进（Patch needs improvement）

这个标志意味着虽然工单*有*解决方案，但它还不太适合签入。这可能意味着补丁不再能干净地应用、实现中存在缺陷，或者代码不符合我们的标准。

### 容易上手的任务（Easy pickings）

需要小而容易改动的工单。

### 类型（Type）

工单应按*类型*归类为：

- **新特性（New Feature）**

  用于添加新东西。
- **Bug**

  用于已有东西坏了或者行为不符合预期的情况。
- **清理/优化（Cleanup/optimization）**

  用于没有坏掉、但可以让它更干净、更好、更快、更强壮的情况。

### 组件（Component）

工单应归类到*组件*中，表明它们属于 Django 代码库的哪个区域。这让工单组织得更好、更容易找到。

### 严重程度（Severity）

*严重程度*属性用于标识阻塞项，也就是应当在发布下一个 Django 版本之前修好的问题。通常这些问题是导致相对于早期版本的回归、或者可能导致严重数据丢失的 bug。这个属性很少使用，绝大多数工单的严重程度都是“Normal”（一般）。

### 版本（Version）

*版本*属性表示复现该 bug 的最早版本。在分诊过程中可以更新这个字段，但当该版本不再受支持时就不需要再做进一步更新。不应为了表明问题仍然存在而把该字段重置为“dev”：可以在评论中记下所测试的提交哈希。

### UI/UX

这个标志用于与用户界面和用户体验问题相关的工单。例如，它适用于表单或管理界面中面向用户的特性。

### Cc

你可以把你的用户名或邮箱地址添加到这个字段，以便在该工单有新贡献时收到通知。

### 关键词（Keywords）

用这个字段，你可以给工单打上多个关键词标签。这很有用，例如可以把同一主题的几个工单归到一起。关键词可以用逗号或空格分隔。关键词搜索会查找关键词字符串在关键词中出现的任何位置。例如，点击一个带“form”关键词的工单，会找出那些带有关键词包含“formset”、“modelformset”和“ManagementForm”之类字符串的同类工单。

## 关闭工单

当一个工单完成了它有用的生命周期，就该关闭它了。不过，关闭工单是一份重大责任。你必须确定问题真的被解决了，而且要记住工单的报告者可能并不乐意自己的工单被关闭（除非它被修好了！）。如果你不确定是否该关闭一个工单，改为留下一条带有你想法的评论。

如果你确实关闭了一个工单，你应当始终确保以下几点：

- 确定问题已被解决。
- 留下一条评论，解释关闭该工单的决定。
- 如果他们有什么办法改进工单以使其重新打开，就告诉他们。
- 如果该工单是重复的，引用原始工单。同时在原始工单中留下一条评论，交叉引用被关闭的工单——这样可以获取更多关于所报告 bug 或所请求特性的相关信息。
- **要有礼貌。** 没有人喜欢自己的工单被关闭。这会令人沮丧，甚至令人灰心。避免让人对向 Django 做贡献失去兴趣的最好办法，就是礼貌友善，并提供建议，说明他们将来可以如何改进这个工单和其他工单。

工单可以通过若干种方式解决：

- **fixed**（已修复）

  在补丁已被合并进 Django 且问题已修复时使用。
- **invalid**（无效）

  在发现工单不正确时使用。这意味着工单中的问题实际上是用户失误造成的，或者描述的是 Django 之外某个东西的问题，或者根本不是 bug 报告或特性请求（例如，一些新用户把支持性提问当作工单提交）。
- **wontfix**（不予修复）

  在有人判定该请求不适合在 Django 中考虑时使用。有时工单会以“wontfix”关闭，并请求报告者如果不同意关闭者给出的理由，就去 [Django 论坛](https://forum.djangoproject.com/)发起讨论。另一些时候，在决定关闭工单之前会先有一番讨论。在重新打开以“wontfix”关闭的工单之前，一定要先在论坛上取得共识。
- **needsnewfeatureprocess**（需要新特性流程）

  在工单值得做成新特性、而这需要获得社区的意见和支持时使用。参见[提出新特性的流程](../bugs-and-features/index.md#requesting-features)。
- **duplicate**（重复）

  在另一个工单涵盖了同一个问题时使用。通过关闭重复工单，我们把所有讨论都保持在一个地方，这对每个人都有帮助。
- **worksforme**（在我这里正常）

  在工单没有包含足够的细节来复现原始 bug 时使用。
- **needsinfo**（需要信息）

  在工单没有包含足够的信息来复现所报告的问题、但仍可能有效时使用。当提供了更多信息后，应当重新打开该工单。

如果你认为工单被错误地关闭了——因为你仍然有那个问题，或者它在别处冒出来了，或者分诊者犯了错——请重新打开该工单并提供更多信息。再次强调，请不要重新打开被标记为“wontfix”或“needsnewfeatureprocess”的工单。对于“wontfix”工单，请改为把问题带到 [Django 论坛](https://forum.djangoproject.com/)。对于“needsnewfeatureprocess”工单，请通过[新特性流程](../bugs-and-features/index.md#requesting-features)提出该特性。

## 我能如何帮助开发？

开发流程主要由社区成员推动。真的，**任何人**都能帮忙。

要参与进来，先[在 Trac 上创建一个账号](https://www.djangoproject.com/accounts/register/)。如果你已有账号但忘了 password，可以用[password 重置页面](https://www.djangoproject.com/accounts/password/reset/)重置它。

然后，你可以通过以下方式帮忙：

- 把“Unreviewed”（未审查）的工单以“invalid”、“worksforme”、“duplicate”、“wontfix”或“needsnewfeatureprocess”关闭。
- 当描述过于简略、无法处理时，把“Unreviewed”工单以“needsinfo”关闭。
- 纠正那些设置不正确的“Needs tests”、“Needs documentation”或“Has patch”标志。
- 为小而相对简单的工单设置“[容易上手的任务](https://code.djangoproject.com/query?status=!closed&easy=1)”标志。
- 为仍未分类的工单设置*类型*。
- 检查旧工单是否仍然有效。如果某个工单很长时间没有任何活动，问题可能已经被修复，而工单还没有关闭。
- 识别工单中的趋势和主题。如果关于 Django 某个特定部分的大量 bug 报告出现，这可能表明我们应当考虑重构那部分代码。如果出现了某种趋势，你应当把它提出来讨论（并引用相关工单），在 [Django 论坛](https://forum.djangoproject.com/)上进行。
- 核实别人提交的解决方案是否正确。如果它们正确，并且也包含恰当的文档和测试，就把它们推进到“Ready for Checkin”阶段。如果它们不正确，就留下一条评论解释原因，并设置相应的标志（“Patch needs improvement”、“Needs tests”等）。

> **注意**
>
> [报告页面](https://code.djangoproject.com/wiki/Reports)包含指向许多有用的 Trac 查询的链接，其中几个对上面建议的工单分诊和提案审查很有用。
>
> 你还可以找到更多[给新贡献者的建议](../new-contributors/index.md)。

不过，我们对所有在工单数据库中工作的一般社区成员有以下要求：

- 请**不要**把你自己的工单提升为“Accepted”。应当由另一位社区成员在复现并确认问题之后审查该报告并设置这个阶段。
- 请**不要**把你自己的工单提升为“Ready for checkin”。你可以把你审查过的别人的工单标记为“Ready for checkin”，但你至少应当找一位其他社区成员[审查你提交的补丁](#reviewing-patches)。
- 请**不要**在没有向 [Django 论坛](https://forum.djangoproject.com/)发消息以寻求共识的情况下推翻某个决定。
- 如果你不确定自己是否应该做某个改动，就不要做这个改动，改为在工单上留下一条带有你顾虑的评论，或者向 [Django 论坛](https://forum.djangoproject.com/)发消息。不确定没关系，你的意见仍然很有价值。

## 二分定位回归问题

回归是指在某些较新的 Django 版本中存在、而在较旧版本中不存在的 bug。一条极有帮助的信息是引入该回归的提交。知道导致行为变化的提交，有助于判断这个变化是有意为之，还是无意的副作用。下面说明你可以如何确定它。

先为 Django 的测试套件针对该问题写一个回归测试。例如，我们假设在调试一个迁移中的回归。写完测试并确认它在最新的 main 分支上失败之后，把它放在一个可以独立运行的文件里。在我们的例子中，我们假设创建了 `tests/migrations/test_regression.py`，它可以这样运行：

```bash
$ ./runtests.py migrations.test_regression
```

接下来，我们把历史上的当前点标记为“bad”，因为测试失败了：

```bash
$ git bisect bad
You need to start by "git bisect start"
Do you want me to do it for you [Y/n]? y
```

现在，我们需要找到引入该回归之前的历史点（即测试通过的点）。使用类似 `git checkout HEAD~100` 的方式检出一个较早的修订版（在这个例子里是 100 个提交之前）。检查测试是否失败。如果失败，就把那个点标记为“bad”（`git bisect bad`），然后再检出一个更早的修订版并重新检查。一旦你找到一个测试通过的修订版，就把它标记为“good”：

```bash
$ git bisect good
Bisecting: X revisions left to test after this (roughly Y steps)
...
```

现在我们准备好做有趣的部分了：用 `git bisect run` 把剩下的过程自动化：

```bash
$ git bisect run tests/runtests.py migrations.test_regression
```

你应该会看到 `git bisect` 使用二分查找，自动在 good 和 bad 提交之间检出修订版，直到找到第一个测试失败的“bad”提交。

然后，在 Trac 工单上报告你的结果，并请把回归测试作为附件附上。当有人为这个 bug 写修复时，他们就已经有你的测试作为起点了。

## 审查补丁

学习 Django 代码库的一个绝佳方式就是帮忙审查补丁。它让你能以一个特定的视角专注于 Django 中一个固定的范围。此外，Django 收到的补丁往往多于它能审查的数量，这导致[审查队列](https://code.djangoproject.com/query?has_patch=1&needs_better_patch=0&needs_docs=0&needs_tests=0&stage=Accepted&status=!closed&order=changetime&desc=1)不断积压。贡献者通过审查补丁能极大地帮助 Django。

[审查队列](https://code.djangoproject.com/query?has_patch=1&needs_better_patch=0&needs_docs=0&needs_tests=0&stage=Accepted&status=!closed&order=changetime&desc=1)由 [Trac](https://code.djangoproject.com/) 中处于“Accepted”状态、设置了“has patch”标志且未设置“patch needs improvement”、“needs tests”和“needs documentation”标志的工单构成。此外还有一组[带“no ticket”标签的 GitHub 拉取请求](https://github.com/django/django/pulls?q=is%3Aopen+is%3Apr+label%3A%22no+ticket%22)可以审查。

### 代码审查流程

为 Django 审查补丁的一般流程如下：

1. 挑一个补丁来审查。这可以来自[审查队列](https://code.djangoproject.com/query?has_patch=1&needs_better_patch=0&needs_docs=0&needs_tests=0&stage=Accepted&status=!closed&order=changetime&desc=1)，也可以来自[带“no ticket”标签的 GitHub 拉取请求](https://github.com/django/django/pulls?q=is%3Aopen+is%3Apr+label%3A%22no+ticket%22)。如果你是新手，就挑一个特定的组件坚持下去。Django 是一个庞大的代码库，所以最好以窄范围持续做贡献，然后慢慢扩大。
2. 拉取该分支。参见[处理拉取请求](../committing-code/index.md#handling-pull-requests)，其中包括让检出其他拉取请求更方便的 git 别名。
3. 检查测试。如果工单是关于一个 bug 的，就应当有一个回归测试。确认如果回退该改动，测试会失败。也要检查测试是否充分覆盖了代码和逻辑。参见[贡献检查清单](../writing-code/submitting-patches/index.md#patch-review-checklist)。
4. 在你自己的 Django 项目中测试。做法见[安装开发版](../../../topics/install/index.md#installing-development-version)。带上这个改动探索用户界面和用户体验。感觉对吗？你能把它弄坏吗？另一种方法是假定一切都是错的。你能向自己证明每一部分都是正确的吗？
5. 检查文档。文档能看懂吗？它是否为读者提供了那一刻需要的信息？读起来顺畅吗？它与前后文档一致吗？参见[在本地构建文档](../writing-documentation/index.md#build-documentation-locally)。
6. 你对补丁满意吗？这相当主观，但没关系。你应当问：这个做法对你来说讲得通吗，有没有更好的另一种做法？也问问自己：改动的范围合适吗？命名恰当吗？在 Django 中重命名东西既慢又有挑战性，所以我们应当尽量一开始就做对。有没有向后兼容方面的顾虑？最后，还有没有其他一般性顾虑，比如让你担心、或者应当深入调查的事情？
7. 审查你要给出的反馈。在提交反馈之前，考虑一下你想分享的反馈。打开一个拉取请求需要勇气，我们应当体谅作者付出的这一步。如果有吹毛求疵或者很小的建议，就用 GitHub 的建议功能。如果做法不是你预期的，考虑先问问作者为什么，而不是直接要求一堆改动。先努力理解他们的推理。
8. 在 GitHub 上提交反馈，并按需更新“patch needs improvement”、“needs tests”和“needs documentation”标志。这会把工单移到[“等待作者”队列](https://code.djangoproject.com/query?has_patch=1&needs_better_patch=1&stage=Accepted&status=assigned&status=new&or&has_patch=1&needs_docs=1&stage=Accepted&status=assigned&status=new&or&has_patch=1&needs_tests=1&stage=Accepted&status=assigned&status=new&order=changetime&desc=1)。如果你做了某种特定类型的代码审查，请在拉取请求上标明。

### 代码审查的类型

并不是每个人都会、也都应当给出同样类型的代码审查。拥有多样化的意见和经历有助于让 Django 更好。如果你提供的是某种特定的审查，请在 GitHub 的拉取请求上标明。下面是你可执行的几种代码审查类型：

- 无障碍审查。它符合我们的[无障碍标准](../accessibility/index.md#accessibility-standards)吗？
- [补丁风格](../writing-code/submitting-patches/index.md#patch-style)与贡献流程审查。
- 可用性与开发者体验审查。

  - 使用这个改动，并基于该体验提供反馈。
  - API 和文档是否易用且解释清楚？
- 领域专业知识审查。你是否有相关的个人专长，比如数据库、HTTP、安全等？
- 基准测试与性能审查。有基准测试，但有时改动需要额外的测试。

  - 利用 [django-asv 基准测试](../writing-code/submitting-patches/index.md#django-asv-benchmarks)检查随时间变化的性能。
  - 给拉取请求打上“benchmark”标签来运行基准测试。
