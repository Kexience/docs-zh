---
source_url: https://reactnative.dev/contributing/labeling-github-issues
source_hash: sha256:a62430de45d3e5df33735f4e92b81bc2bcb4693faaf1e7c0118e7f1e16a5409e
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 给 GitHub issue 打标签

我们的[大部分标签](https://github.com/react/react-native/issues/labels)都有前缀，前缀提示了它们的用途。

你会立刻注意到，列表中有两类前缀占主导地位：[API:](https://github.com/react/react-native/labels?utf8=%E2%9C%93&q=API%3A) 和 [Component:](https://github.com/react/react-native/labels?utf8=%E2%9C%93&q=Component%3A)。

它们通常表示与核心 React Native 库中某个 API 或组件相关的 issue 和 pull request。这有助于我们一眼看出哪些组件亟需文档或支持。

这些标签会由我们的某个[机器人](./bots-reference.md)自动添加，但如果机器人把 issue 归错了类，你也可以随意调整。

- `p:` 类标签表示与我们保持某种[关系](https://github.com/react/react-native/blob/main/ECOSYSTEM.md)的公司，例如 Microsoft 和 Expo。这类标签同样由我们的工具根据 issue 作者自动添加。
- `DX:` 类标签表示与开发者体验（developer experience）相关的领域。遇到对 React Native 使用者造成负面影响的 issue 时使用这些标签。
- `Tool:` 类标签表示工具链。CocoaPods、Buck……
- `Resolution:` 标签帮助我们沟通 issue 的状态。它需要更多信息吗？在继续推进之前还需要做什么？
- `Type:` 标签由机器人根据 pull request 中的变更日志字段添加。它们也可能指代并非 bug 报告的 issue 类型。
- `Platform:` 标签帮助我们识别该 issue 影响的是哪个开发平台或目标操作系统。

拿不准某个标签的含义时，去 https://github.com/react/react-native/labels 看看描述字段。我们会尽力把这些标签记录好。

### 标签触发的操作

打上下面某个标签可能会引发机器人动作。其目的是在需要时给出预设回复，以协助 issue 分类。

- 指示机器人留下含后续步骤评论的标签：
  - `Needs: Issue Template`
  - `Needs: Environment Info`
  - `Needs: Verify on Latest Version`
  - `Needs: Repro`

- 指示机器人在留下说明性评论后关闭 issue 的标签：
  - `Resolution: For Stack Overflow`
  - `Type: Question`
  - `Type: Docs`

- 直接关闭 issue 且不留评论的标签：
  - `Type: Invalid`
