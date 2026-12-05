---
source_url: https://reactnative.dev/contributing/how-to-report-a-bug
source_hash: sha256:481b2d808938354f4411fc5b98e6135f50ab6c7edc6cc115a357a1bf30522443
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 如何报告 bug

为 React Native 报告 bug 是开始参与项目贡献的最好方式之一。我们用 [GitHub issue](https://github.com/react/react-native/issues)作为处理新 bug 报告的主要渠道。

在提交新 bug 之前，请先在 issue 跟踪器中[搜索该 bug 是否已经存在](https://github.com/react/react-native/issues?q=sort%3Aupdated-desc%20is%3Aissue)。通常这是最快的途径，因为很可能别人已经遇到并处理过同样的问题。

如果你在 issue 跟踪器中找不到你的 bug，可以新开一个。创建新 issue 后，请确保：

- 加上对问题的描述。
- 按 [issue 模板](https://github.com/react/react-native/issues/new?template=bug_report.yml)的说明填写。
- 加上你所使用的 React Native 版本。
- 加上 `npx @react-native-community/cli info` 命令的输出。
- 在适用时加上问题的截图和视频。

所有 bug 报告都应包含一个**复现示例（reproducer）**：就是我们理解问题、协助调试所需的代码。

:::warning

由于我们收到的 issue 数量庞大，复现示例是**强制要求**。没有复现示例的 issue 无法调查，很可能会被关闭。

:::

## 提供复现示例

复现示例的目标是提供一种**复现**你那个 bug 的方式。没有它，我们既无法理解 bug，也无法修复它。

复现示例应当**最小化**：依赖尽可能少（最好除 `react-native` 之外没有其他依赖），这有助于我们更好地隔离 bug。
当 GitHub 上有人要求复现示例时，他们**不是**要你的全部源代码。

你需要做的是创建一个**最小**项目，复现你所报告的同一个崩溃/bug/问题。

这个过程很关键，因为很多 issue 实际上就是在制作复现示例的过程中被解决的。有了复现示例，就更容易判断问题是由你的特定环境引起，还是 React Native 内部的 bug。

由于 React Native 的流量很大，我们只接受以下三种之一作为有效的复现示例：

1. 对大多数 bug：给我们发一个 Pull Request，内容是把 [RNTesterPlayground.js](https://github.com/react/react-native/blob/main/packages/rn-tester/js/examples/Playground/RNTesterPlayground.js) 改成能复现你的 bug。
2. 如果 bug 与 UI 有关：一个 [Snack](https://snack.expo.dev)。
3. 如果 bug 与构建/升级有关：一个使用我们[复现模板](https://github.com/react-native-community/reproducer-react-native/generate)的项目。

### RNTesterPlayground.js

提供复现示例的最好方式，是向 React Native 提交一个 Pull Request，修改 [`RNTesterPlayground.js`](https://github.com/react/react-native/blob/main/packages/rn-tester/js/examples/Playground/RNTesterPlayground.js) 文件。

:::tip

这种复现示例会让你的代码运行在 `react-native` 的 `main` 上，是我们调查和修复 bug 的**最快**途径。

:::

`RNTesterPlayground.js` 文件位于我们的参考应用 RN-Tester 中。关于它的工作原理以及如何构建，可以在其[专门的 README 文件](https://github.com/react/react-native/blob/main/packages/rn-tester/README.md)中了解更多。

这类复现示例的一个例子见：[复现模态框布局问题 #50704](https://github.com/react/react-native/pull/50704/)。

修改 `RNTesterPlayground.js` 后，你就能在 RNTester 的 **Playground** 标签页里看到自己的代码运行：

![步骤一](https://reactnative.dev/docs/assets/RNTesterPlayground.png)

### Expo Snack

对于大多数与 UI 相关的 bug，你可以用 [Expo Snack](https://snack.expo.dev/) 来复现。

用 Expo Snack，你可以在浏览器里运行 React Native 代码，并立刻看到渲染结果。

一旦你能在 Expo Snack 中复现问题，点击 **Save** 按钮就能得到一个可分享的链接，附在你的 issue 报告里。

### 复现模板

而对于大多数与构建相关的 bug，你应当使用[社区复现模板](https://github.com/react-native-community/reproducer-react-native)来复现。

该模板会创建一个由 React Native Community CLI 运行的小项目，可用来展示构建问题。

模板还自带已经用 GitHub Actions 配置好的 CI，这有助于发现你可能遇到的构建问题。

使用该模板的步骤：

1. 在 GitHub 上点击 [Use this template](https://github.com/new?template_name=reproducer-react-native&template_owner=react-native-community) 按钮，从模板创建新项目。
2. 把新建的仓库克隆到本地。
3. 施加能复现你问题的改动。
4. 把你的仓库链接附在新建的 bug 报告中。
