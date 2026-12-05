---
source_url: https://reactnative.dev/contributing/overview
source_hash: sha256:c369416234c2fd0a80e0229a6514c7e799ca625ec59816db7a2c1035c59367f9
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 参与贡献总览

感谢你对参与 React Native 贡献的兴趣！从评论和分类 issue，到评审和提交 Pull Request，所有形式的贡献都受欢迎。
我们的目标是建立超越 React Native 主 GitHub 仓库的、充满活力且包容的[由合作伙伴、核心贡献者与社区组成的生态](https://github.com/react/react-native/blob/main/ECOSYSTEM.md)。

[Open Source Guides](https://opensource.guide/) 网站为个人、社区和公司收集了一批资源，介绍如何运营和参与开源项目。

无论是贡献者还是刚接触开源的人，都会觉得下面这些指南特别有用：

- [如何为开源做贡献](https://opensource.guide/how-to-contribute/)
- [建设友好的社区](https://opensource.guide/building-community/)

### 行为准则

再次提醒，所有贡献者都应遵守[行为准则](https://github.com/react/react-native/blob/HEAD/CODE_OF_CONDUCT.md)。

## 版本策略

为了完整理解 React Native 的版本管理，我们建议你阅读[版本策略](https://reactnative.dev/docs/releases/versioning-policy)页面。
那一页说明了哪些 React Native 版本受支持、发布频率如何，以及根据你的情况该用哪个版本。

## 参与贡献的方式

如果你迫不及待想马上写代码，我们准备了一份 [good first issue 清单](https://github.com/react/react-native/labels/good%20first%20issue)，其中的 bug 范围相对有限。
随着你积累更多经验并展现出对 React Native 演进的投入，你可能会被授予仓库中的 issue 管理权限。

也有其他不需要写任何代码的参与方式。你可以做这些事来帮忙：

1. **回复和处理未关闭的 issue。**

   我们每天会收到大量 issue，其中一些可能缺少必要信息。你可以引导他人按模板填写 issue、索要澄清信息，或者把他们指向与问题描述相符的已有 issue，来帮上忙。
   关于这一流程的更多内容，见[分类 GitHub Issue](./triaging-github-issues.md) 页面。

2. **评审文档相关的 pull request。**

   评审[文档更新](https://github.com/react/react-native-website/pulls)可以简单到检查拼写和语法。
   如果你发现某些情况在文档里可以解释得更好，点击大多数文档页顶部的 **Edit** 就能开始你自己的贡献。

3. **帮助他人编写测试计划。**

   提交到主仓库的某些 pull request 可能缺少合适的测试计划。测试计划有助于评审者理解改动是如何测试的，也能加快贡献被接受的速度。

每一项任务都影响深远，维护者们会非常感激你的帮助。

### 我们的开发流程

我们用 GitHub issue 和 pull request 跟踪来自社区的 bug 报告与贡献。来自 Meta 工程师的所有改动都会通过与 Meta 内部源码管理之间的桥接同步到 [GitHub](https://github.com/react/react-native)。来自社区的改动则通过 GitHub pull request 处理。

在 GitHub 上的改动被批准后，它首先会被导入 Facebook 的内部源码管理，并针对 Facebook 的代码库进行测试。在 Facebook 合并之后，一旦通过 Facebook 的内部测试，改动最终会以单个提交的形式同步回 GitHub。

你可以在下面的文档中进一步了解贡献流程：

- [分类 GitHub Issue](./triaging-github-issues.md)
- [管理 Pull Request](./managing-pull-requests.md)

我们还有一个活跃的贡献者社区，很乐意帮你完成环境搭建。你可以通过 [@ReactNative](https://twitter.com/reactnative) 联系 React Native 团队。

### 代码仓库

主仓库包含 React Native 框架本身，我们就在这里跟踪 bug 报告并管理 pull request。

另外还有几个仓库你也许想熟悉一下：

- **React Native 网站**，包含网站的源代码（包括文档），位于[这个仓库](https://github.com/react/react-native-website)。
- 关于**发布**的对话在[这个讨论仓库](https://github.com/reactwg/react-native-releases/discussions)中进行。
- 各版本的**变更日志**可以在[这里](https://github.com/react/react-native/blob/main/CHANGELOG.md)找到。
- 关于 React Native 的**讨论**在[讨论与提案](https://github.com/react-native-community/discussions-and-proposals)仓库中进行。
- 关于 React Native 新架构的**讨论**在 [React Native 新架构工作组](https://github.com/reactwg/react-native-new-architecture)仓库中进行。
- 适用于 React Native 的**高质量插件**可以在 [React Native Directory](https://reactnative.directory) 网站上找到。

浏览这些仓库，应该能让你对 React Native 开源项目的管理方式有所了解。

## GitHub Issue

我们只用 GitHub issue 跟踪 bug。我们已在[分类 Issue 页面](./triaging-github-issues.md)中记录了 issue 处理流程。

### 安全类 bug

Meta 有一个[漏洞赏金计划](https://www.facebook.com/whitehat/)，用于安全 bug 的安全披露。遇到这类情况，请按该页面所述的流程处理，不要提交公开 issue。

## 帮助完善文档

React Native 文档托管在 React Native 网站仓库中。该网站用 [Docusaurus](https://docusaurus.io/) 构建。如果你想在文档中改动什么，可以点击网站上大多数页面右上角的 "Edit" 按钮开始。

如果你新增了功能或引入了行为变更，我们会请你更新文档以反映这些改动。

### 为博客做贡献

React Native 博客是[由博客的 Markdown 源文件](https://github.com/react/react-native-website/tree/HEAD/website/blog)生成的。

如果你想写一篇投给 React Native 博客的文章，请先在 React Native 网站仓库开一个 issue，或在 [Twitter 上的 @ReactNative](https://twitter.com/reactnative) 找我们，并取得维护者的许可。
大多数情况下，你可能更愿意把文章发在自己的博客或写作平台上。不过还是值得问一下，万一我们觉得你的文章很适合这个博客呢。

我们建议参考 `react-native-website` 仓库的 [Readme 文件](https://github.com/react/react-native-website#-contributing)，以进一步了解如何为网站做贡献。

## 贡献代码

对 React Native 的代码级贡献通常以 [pull request](https://help.github.com/en/articles/about-pull-requests) 的形式出现。做法是 fork 仓库并在本地做出改动。

### 分步指南

当你准备好贡献代码时，请查看我们的[提交第一个 pull request 的分步指南](./how-to-open-a-pull-request.md)，或阅读[如何贡献代码](./how-to-contribute-code.md)页面了解更多细节。

### 测试

测试帮助我们防止回归问题被引入代码库。GitHub 仓库通过 CircleCI 持续测试，其结果可以在[提交](https://github.com/react/react-native/commits/HEAD)和 pull request 的 Checks 功能中查看。

你可以在[如何运行和编写测试](./how-to-run-and-write-tests.md)页面进一步了解运行与编写测试。

## 社区贡献

对 React Native 的贡献并不局限于 GitHub。你可以通过分享自己使用 React Native 的经验来帮助他人，无论是写博客、在会议上演讲，还是只在 Twitter 上分享想法并 @[ReactNative](https://twitter.com/reactnative)。
