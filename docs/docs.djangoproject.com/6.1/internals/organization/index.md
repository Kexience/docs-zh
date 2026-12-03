---
source_url: https://docs.djangoproject.com/en/6.1/internals/organization/
source_hash: sha256:6f2f480e9d50478fa105e8b044cf79de0d9d43914d2d59315cf2e55e0490a482
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# Django 项目的组织

## 原则

Django 项目由一个志愿者团队管理，他们追求三个目标：

- 推动 Django Web 框架的开发，
- 培育与 Django 相关的软件生态系统，
- 按照 [Django 行为准则](https://www.djangoproject.com/conduct/)中所述的价值观引领 Django 社区。

Django 项目不是法人实体。[Django 软件基金会](https://www.djangoproject.com/foundation/)是一家非营利组织，负责处理与 Django 项目相关的财务和法律事务。除此之外，Django 软件基金会让 Django 项目自行管理 Django 框架、其生态系统及其社区的开发。

## 合并者

### 角色

[合并者](https://www.djangoproject.com/foundation/teams/#mergers-team)是一小部分人，负责把拉取请求合并进 [Django Git 仓库](https://github.com/django/django/)。

### 权限

合并者拥有以下权限：

- 合并任何构成[微小改动](https://github.com/django/deps/blob/main/final/0010-new-governance.rst#terminology)（小到无需使用 [DEP 流程](https://github.com/django/deps/blob/main/final/0001-dep-process.rst)）的拉取请求。合并者不得合并主要由该合并者本人撰写的改动，除非该拉取请求已获以下人员批准：

  - 另一位合并者，
  - 指导委员会成员，
  - [分诊与审查团队](https://www.djangoproject.com/foundation/teams/#triage-review-team)的成员，或
  - [安全团队](https://www.djangoproject.com/foundation/teams/#security-team)的成员。
- 在合适的场所发起对某微小改动的讨论，并请求其他合并者在讨论进行期间暂不合并该改动。
- 如果合并者认为讨论未能达成共识，可就任何微小改动请求指导委员会表决。
- 当某项[重大改动](https://github.com/django/deps/blob/main/final/0010-new-governance.rst#terminology)（重要到需要使用 [DEP 流程](https://github.com/django/deps/blob/main/final/0001-dep-process.rst)）达到其某个实施里程碑并打算合并时，请求指导委员会表决。

### 成员资格

[指导委员会](https://www.djangoproject.com/foundation/teams/#steering-council-team)按需挑选[合并者](https://www.djangoproject.com/foundation/teams/#mergers-team)，以使其人数保持在至少三人，从而分摊工作量，避免任何单个合并者负担过重或精疲力竭。合并者的人数没有上限。

并不要求合并者同时也是 Django Fellow，但 Django 软件基金会有权利用 Fellow 职位的资金来使合并者这一角色具有可持续性。

以下限制适用于合并者这一角色：

- 一个人不得同时担任指导委员会成员。如果某位合并者被选入指导委员会，那么其在就任指导委员会成员后应立即不再担任合并者。
- 一个人可以同时担任发布者和合并者。

当出现空缺，或指导委员会认为有必要为该角色挑选更多人员时，挑选流程如下：

- 合适讨论场所中的任何信誉良好的成员，或 Django 软件基金会董事会在征询 DSF 的 Fellowship 委员会意见后行事，都可以推荐人选供考虑。
- 指导委员会考虑所提出的推荐，随后由指导委员会的任何成员正式提名该角色的候选人。
- 指导委员会对提名人进行表决。

合并者可以随时辞去其角色，但应尽量提前通知，以便挑选接替人选。Django 软件基金会终止某位 Django Fellow 的合同，会暂时中止该人的合并者角色，直到指导委员会就其提名进行表决为止。

除此之外，合并者可能因以下原因被免职：

- 因被选入指导委员会而失去资格。
- 因 Django 软件基金会行为准则委员会采取的行动而失去资格。
- 指导委员会表决。

## 发布者

### 角色

[发布者](https://www.djangoproject.com/foundation/teams/#releasers-team)是一小部分人，他们有权把 Django 的打包发行版上传到 [Python 包索引](https://pypi.org/project/Django/)以及 [djangoproject.com](https://www.djangoproject.com/download/) 网站。

### 权限

[发布者](https://www.djangoproject.com/foundation/teams/#releasers-team)[构建 Django 发行版](../howto-release-django/index.md)，并将其上传到 [Python 包索引](https://pypi.org/project/Django/)和 [djangoproject.com](https://www.djangoproject.com/download/) 网站。

### 成员资格

[指导委员会](https://www.djangoproject.com/foundation/teams/#steering-council-team)按需挑选[发布者](https://www.djangoproject.com/foundation/teams/#releasers-team)，以使其人数保持在至少三人，从而分摊工作量，避免任何单个发布者负担过重或精疲力竭。发布者的人数没有上限。

并不要求发布者同时也是 Django Fellow，但 Django 软件基金会有权利用 Fellow 职位的资金来使发布者这一角色具有可持续性。

一个人可以同时担任发布者和合并者。

当出现空缺，或指导委员会认为有必要为该角色挑选更多人员时，挑选流程如下：

- 合适讨论场所中的任何信誉良好的成员，或 Django 软件基金会董事会在征询 DSF 的 Fellowship 委员会意见后行事，都可以推荐人选供考虑。
- 指导委员会考虑所提出的推荐，随后由指导委员会的任何成员正式提名该角色的候选人。
- 指导委员会对提名人进行表决。

发布者可以随时辞去其角色，但应尽量提前通知，以便挑选接替人选。Django 软件基金会终止某位 Django Fellow 的合同，会暂时中止该人的发布者角色，直到指导委员会就其提名进行表决为止。

除此之外，发布者可能因以下原因被免职：

- 因 Django 软件基金会行为准则委员会采取的行动而失去资格。
- 指导委员会表决。

## 指导委员会

### 角色

指导委员会由一群经验丰富的贡献者组成，他们：

- 监督 Django 的开发和发布流程，
- 协助确定功能开发和发布的方向，
- 挑选合并者和发布者，并且
- 在其他决策流程失败时拥有打破僵局的表决权。

他们的主要关切是维持 Django Web 框架的质量与稳定性。

### 权限

指导委员会拥有以下权限：

- 就任何有关 Django 技术改动的问题作出有约束力的决定。
- 否决把任何特定代码合并进 Django，或下令撤销任何特定的合并或提交。
- 宣布征集有关 Django 未来技术方向的提案和想法。
- 挑选和免去合并者与发布者。
- 在认为适当时，参与免去指导委员会成员。
- 在指导委员会认为举行选举是适当的时候，在自动触发的选举之外召集指导委员会选举。
- 参与修改 Django 的治理方式（见[修改组织结构](#organization-change)）。
- 对指导委员会认为尚不适合作出有约束力决定的事项，或指导委员会认为超出其权限范围的事项，拒绝表决。
- 掌管 Django 开源项目内其他技术团队的治理，并相应地管理这些团队。

### 成员资格

[指导委员会](https://www.djangoproject.com/foundation/teams/#steering-council-team)是一个由五名经验丰富的贡献者组成的经选举产生的团体，他们须展现出：

- 对 Django 或 Django 生态系统作出实质性贡献的经历。这段经历必须至少始于该个人成为指导委员会候选人的 18 个月之前，并包含以下要点中至少两个方面的实质性贡献：

  - 对 Django 项目或 Django 生态系统中主要第三方包的代码贡献
  - 审查拉取请求和/或分诊 Django 项目工单
  - 文档、教程或博客文章
  - 在 Django 论坛上关于 Django 的讨论
  - 组织与 Django 相关的活动或用户组
- 参与 Django 方向与未来的经历。这不必是近期的，但过去三年未参与过的候选人仍须展现出对这三年间 Django 变化与方向的理解。

每个 Django 发布周期之后都会选举新的委员会。选举流程如下：

1. 指导委员会指示其一名成员以书面形式通知 Django 软件基金会秘书长选举已触发，以及触发它的条件。秘书长在合适的场所发帖——[Django 论坛](https://forum.djangoproject.com/)——宣布选举及其时间安排。
2. 选举一经宣布，[DSF 董事会](https://www.djangoproject.com/foundation/#board)即开始选民登记期。所有 [DSF 个人成员](https://www.djangoproject.com/foundation/individual-members/)自动登记，无需明确登记。所有其他自认为有投票资格但尚未登记投票的人，可以向 DSF 董事会申请投票权。选民登记表和选民名册由 DSF 董事会维护。DSF 董事会可以质疑并拒绝其认为出于恶意而登记、或其认为伪造了资格、或在其他方面不合格的选民的登记。
3. 选民登记在选举宣布一周后截止。此时开始候选人登记。任何符合资格的人都可以登记为候选人。候选人登记表和候选人名册由 DSF 董事会维护，候选人必须在登记时提供其资格证明。DSF 董事会可以质疑并拒绝其认为不符合指导委员会成员资格、或其认为出于恶意而登记的候选人的登记。
4. 候选人登记在开放一周后截止。候选人登记截止一周后，DSF 秘书长向 [Django 论坛](https://forum.djangoproject.com/)公布候选人名册，选举随即开始。DSF 董事会提供已登记选民可访问的投票表，并保管选票。
5. 投票以无记名方式进行，选票上以随机顺序包含候选人名册以及关于候选人的任何相关材料。每位选民最多可在选票上为五名候选人投票。
6. 选举在开始一周后结束。随后 DSF 董事会统计选票并生成摘要，其中包括所投选票总数以及每位候选人获得的票数。该摘要经 DSF 董事会多数表决批准后，由 DSF 秘书长发布到 [Django 论坛](https://forum.djangoproject.com/)。得票总数最高的五名候选人立即成为新的指导委员会。

指导委员会成员可能因以下原因被免职：

- 因 Django 软件基金会行为准则委员会采取的行动而失去资格。
- 被认定不具备指导委员会成员的资格。该认定必须由指导委员会的其他成员与 [DSF 董事会](https://www.djangoproject.com/foundation/#board)共同作出。有效的失格认定要求指导委员会所有其他成员以及 DSF 董事会所有可就该问题投票的成员（受影响者若为 DSF 董事会成员则不得投票）对“该人无资格”的动议投“赞成”票。

## 修改组织结构

对本文件的修改需要使用 [DEP 流程](https://github.com/django/deps/blob/main/final/0001-dep-process.rst)，其中所述的修改方式见 [DEP 0010](https://github.com/django/deps/blob/main/final/0010-new-governance.rst#changing-this-governance-process)。
