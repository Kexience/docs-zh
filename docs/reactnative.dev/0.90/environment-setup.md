---
source_url: https://reactnative.dev/docs/environment-setup
source_hash: sha256:1fc0fdd1d11ffcc2e4a11885a7268da99deb5ece78da60a075eae658d9ca30ae
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# React Native 快速上手

**React Native 让懂 React 的开发者可以构建原生应用。** 与此同时，原生开发者也能借助 React Native，把公共功能只写一次，从而让各原生平台的行为保持一致。

我们认为体验 React Native 的最佳方式是通过**框架（Framework）**——一个包含全部必要 API 的工具箱，让你能构建可直接上线的应用。

你也可以不用框架直接使用 React Native，不过我们发现大多数开发者都能从 [Expo](https://expo.dev) 这样的 React Native 框架中获益。Expo 提供基于文件的路由、高质量的跨平台库，以及编写插件来修改原生代码而无需管理原生文件的能力。

#### 我可以不用框架使用 React Native 吗？

可以。你可以不用框架使用 React Native。**不过，如果你要用 React Native 构建一个新应用，我们建议使用框架。**

简单来说，这样你就能把时间花在写应用上，而不是在写应用之外还得自己写一整套框架。

React Native 社区用了多年时间打磨导航、访问原生 API、处理原生依赖等方面的方案。大多数应用都需要这些核心能力，而 React Native 框架从项目一开始就把它们提供好了。

不用框架的话，你要么自己实现这些核心功能，要么把一堆现成的库拼起来凑出一个框架的骨架。这需要实实在在地投入精力——不仅启动应用时如此，之后维护时更是如此。

如果你的应用有特殊约束，框架并不适合，或者你更愿意自己解决这些问题，也可以用 Android Studio 和 Xcode 不借助框架构建 React Native 应用。如果你对这条路线感兴趣，请了解如何[配置环境](./set-up-your-environment.md)，以及如何[不用框架开始开发](./getting-started-without-a-framework.md)。

## 用 Expo 创建新的 React Native 项目

Expo 是一个可用于生产环境的 React Native 框架。Expo 提供了让开发更轻松的开发者工具，例如基于文件的路由、标准的原生模块库，以及更多能力。

Expo 的框架是免费开源的，在 [GitHub](https://github.com/expo) 和 [Discord](https://chat.expo.dev) 上有活跃的社区。Expo 团队与 Meta 的 React Native 团队紧密合作，把最新的 React Native 特性带到 Expo SDK 中。

Expo 团队还提供 Expo Application Services（EAS），这是一组可选服务，在开发流程的每个环节为 Expo 框架提供补充。

要创建新的 Expo 项目，在终端中运行：

```shell
npx create-expo-app@latest
```

创建好应用后，可以继续阅读 Expo 入门指南的其余部分，开始开发你的应用。

[继续使用 Expo](https://docs.expo.dev/get-started/set-up-your-environment)
