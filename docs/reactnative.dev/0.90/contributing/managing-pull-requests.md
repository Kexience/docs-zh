---
source_url: https://reactnative.dev/contributing/managing-pull-requests
source_hash: sha256:bfb63497c0c676d8bd89531004b9d07c267642c4055c0247cc5864f6a44a82d6
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 管理 Pull Request

评审一个 pull request 可能相当耗时。有时评审所花的时间甚至比作者编写并提交改动还要多！因此，有必要先做一些前置工作，确保每个 pull request 都处于适合评审的良好状态。

一个 pull request 应当包含三个主要部分：

- 摘要。这有助于我们理解改动背后的动机。
- 变更日志。这有助于我们撰写发布说明，同时也充当你改动的简要总结。
- 测试计划。这可能是 pull request 中最重要的部分。测试计划应当是可按步骤复现的指南，让评审者能验证你的改动是否按预期工作。对于用户可见的改动，还建议附上截图或视频。

任何 pull request 都可能需要你对 React Native 某个你并不熟悉的领域有较深的理解。即使你觉得自己不是评审某个 pull request 的合适人选，你仍然可以通过添加标签或向作者索取更多信息来帮忙。

## 评审 PR

Pull Request 在被合并之前，需要使用 GitHub 的评审功能完成评审和批准。虽然任何人都有能力评审并批准一个 pull request，但我们通常只有在该批准来自某位[贡献者](https://github.com/react/react-native/blob/main/ECOSYSTEM.md)时，才认为它已准备好合并。

所以你找到了一个自己有信心评审的 pull request。请使用 GitHub 的 Review 功能，清晰、礼貌地表达任何建议的改动。

可以先从那些被标记为缺少变更日志或测试计划的 pull request 入手。

- [看起来缺少变更日志的 PR](https://github.com/react/react-native/pulls?utf8=%E2%9C%93&q=is%3Apr+is%3Aopen+label%3A%22Missing+Changelog%22+)——看一下，看看你能否通过编辑 PR 自己补上变更日志。补上之后，移除 "Missing Changelog" 标签。
- [缺少测试计划的 PR](https://github.com/react/react-native/pulls?q=is%3Apr+label%3A%22Missing+Test+Plan%22+is%3Aclosed)——打开该 pull request 找找测试计划。如果测试计划看起来足够充分，就移除 "Missing Test Plan" 标签。如果没有测试计划，或者看起来不完整，就留言礼貌地请作者考虑补一个测试计划。

pull request 必须先通过所有测试才能合并。这些测试会在 `main` 的每次提交以及每个 pull request 上运行。帮助我们让 pull request 尽快准备好评审的快捷方式，是[搜索那些 pre-commit 测试失败的 pull request](https://github.com/react/react-native/pulls?utf8=%E2%9C%93&q=is%3Apr+is%3Aopen+label%3A%22CLA+Signed%22+status%3Afailure+)，判断它们是否需要修改。失败的测试通常列在讨论串底部 "Some checks were not successful" 之下。

- 快速看一下 [main 上最近的测试运行](https://circleci.com/gh/react/react-native/tree/main)。`main` 是绿的（通过）吗？如果是，
  - 这个失败看起来是否与该 pull request 中的改动有关？请作者排查。
  - 即使 `main` 当前是绿的，也要考虑该 pull request 中的提交可能是基于 `main` 曾经损坏的某个时间点的提交。如果你认为可能是这种情况，请作者把改动 rebase 到 `main` 之上，以引入他们开始处理该 pull request 之后落地的任何修复。
- 如果 `main` 看起来是坏的，找找有没有[标注为 "CI Test Failure" 的 issue](https://github.com/react/react-native/issues?utf8=%E2%9C%93&q=is%3Aissue+is%3Aopen+label%3A%22%E2%9D%8CCI+Test+Failure%22+)。
  - 如果你找到一个似乎与 `main` 上的失败相关的 issue，就回到该 pull request，感谢作者提出这些改动，并告诉他们测试失败可能与他们的改动无关（别忘了链接回那个 CI Test Failure issue，这能帮助作者知道何时可以再次尝试运行测试）。
  - 如果你找不到能描述你在 `main` 上观察到的问题的现有 CI Test Failure issue，请提交一个新的 issue 并使用 "CI Test Failure" 标签，让别人知道 `main` 坏了（示例见[这个 issue](https://github.com/react/react-native/issues/23108)）。

## 我们如何给 PR 排优先级

Meta 的 React Native 团队成员力争快速评审 pull request，大多数 PR 会在一周内得到回应。

## PR 是如何被合并的？

React Native 的 GitHub 仓库实际上是 Meta 某个 monorepo 中一个子目录的镜像。因此 pull request 并不是以传统方式合并的，而是需要作为 ["diff"](https://www.phacility.com/phabricator/differential/) 导入 Meta 内部的代码评审系统。

导入之后，改动会经历一整套测试。其中一些测试是阻塞落地的（land-blocking），也就是说它们必须先成功，diff 的内容才能合并。Meta 始终从 `main` 运行 React Native，某些改动可能需要 Facebook 员工在 pull request 上附加内部改动才能合并。例如，如果你重命名了一个模块名，那么 Facebook 内部所有调用点都必须在同一次改动中更新才能合并。如果 diff 成功落地，改动最终会由 [ShipIt](https://github.com/facebook/fbshipit) 以单个提交的形式同步回 GitHub。

Meta 员工使用一个自定义的 GitHub 浏览器扩展，它可以用两种方式导入 pull request：pull request 可以“落地到 fbsource”，即被导入并且生成的 diff 会被自动批准，只要没有失败，改动最终会同步回 `main`。pull request 也可以“导入到 Phabricator”，即改动会被复制成一个内部 diff，需要进一步评审和批准才能落地。

## 机器人

在你评审和处理 pull request 时，可能会遇到几个 GitHub 机器人账号留下的评论。这些机器人是为了协助 pull request 评审流程而设置的。更多内容见[机器人参考](./bots-reference.md)。

## Pull Request 标签

- `Merged`：应用于已关闭的 PR，表示其改动已被纳入核心仓库。这个标签之所以必要，是因为 pull request 并不会直接在 GitHub 上合并。实际的流程是：包含该 PR 改动的补丁被导入并排队等待代码评审，批准之后，把这些改动应用到 Meta 内部 monorepo 上的结果会以新提交的形式同步到 GitHub。GitHub 不会把那笔提交归因到原来的 PR，因此需要一个标签来传达该 PR 的真实状态。
- `Blocked on FB`：PR 已被导入，但改动尚未被应用。
