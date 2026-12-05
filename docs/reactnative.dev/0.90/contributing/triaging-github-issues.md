---
source_url: https://reactnative.dev/contributing/triaging-github-issues
source_hash: sha256:4179375fc5eec02ab06a2c2828f026f491831f019b9cf7d0d13ed7c876c64419
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 分类 GitHub Issue

首先看看需要分类的 issue，也就是被标注了 ["Needs: Triage" 标签](https://github.com/react/react-native/issues?q=is%3Aissue+is%3Aopen+label%3A%22Needs%3A+Triage+%3Amag%3A%22)的那些。

- 这是针对某个具体应用的代码求助吗？是否更适合发到 Stack Overflow？如果是，打上 "Resolution: For Stack Overflow" 标签。
- 这个 issue 是否正确使用了模板？如果没有，打上 "Needs: Template" 标签。
- 这个 issue 有没有提到所用的 React Native 版本？如果没有，打上 "Needs: Environment Info" 标签。
- 这个 issue 是否包含 Snack、代码示例，或者复现步骤列表？如果没有，打上 "Needs: Repro" 标签。

:::note
有时我们会收到完全不适合放到 GitHub issue 跟踪器里的 issue。打上 "Type: Invalid" 标签，机器人会自动关闭它。
:::

做到这一步之后，就可以转而分析 issue 的内容了。这个 issue 是否包含对问题的**清晰描述**？

如果没有，请**礼貌地**请 issue 作者补充必要信息，并打上 "Needs: Author Feedback" 标签。

我们力求始终友善、乐于助人，并期待社区中的每个人也如此。

## 改进 Issue

如果 issue 已包含全部必要信息，花点时间想想它是否还有可改进之处。格式是否妥帖？你可以视需要对 issue 做轻度编辑以提升可读性。

如果 issue 中包含未格式化的代码块，用三个反引号把它包起来（即围栏代码块），转换成 Markdown 代码块。

有没有可以添加的标签，帮助更好地归类？如果该 issue 只影响 Android 应用，你可以加上 "Platform: Android" 标签。也许该问题只在 Windows 上开发时出现，那就可以加上 "Platform: Windows" 标签。

我们有一长串[标签](https://github.com/react/react-native/issues/labels)，去看看有没有适用的！

## 处理重复 issue

处理这些 issue 的过程中，你会逐渐对常见的问题类型有更好的理解。你甚至可能开始注意到同一个问题被反复报告。

遇到这种情况，你可以关闭该 issue 并评论 "Duplicate of #issue"。遵循这一约定，GitHub 会自动把该 issue 标记为重复。

## 评估影响

接下来，我们需要判断问题的严重程度。

### 这是否是潜在的**发布阻塞项**？

这类 issue 应在接下来一两周内解决，因为它们可能会妨碍发布协调者切出一个干净的候选版本。

可能被打上该标签的，是那些破坏我们某个 pre-commit 测试的回归问题。不要把一个已经存在一段时间的 issue 标记为发布阻塞项（如果该 issue 已经存在于一个或多个发布版本中，按定义它就不可能是 RC 阻塞项）。

### 这会导致应用**崩溃**吗？

这类 issue 会导致 React Native 意外崩溃。如果不尽早发现，可能会带来糟糕的用户体验。

### 这是一个 **bug** 吗？

描述的是某些未按预期工作的东西。将来某个时候修好很不错，但还不够严重到阻塞发布列车。即使该 issue 导致崩溃，只要有合理的变通方案，也可以归类为普通 bug。

### 这是一个 **good first issue** 吗？

这类 issue 不需要对仓库有深入理解和熟悉。GitHub 会把这类 issue 呈现给有兴趣成为贡献者的人。请记住，被这样标注的 issue 未必会马上被修好。
