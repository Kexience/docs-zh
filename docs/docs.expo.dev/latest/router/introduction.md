---
source_url: https://docs.expo.dev/router/introduction
source_hash: sha256:cfa88d4f27a50c3fb3ca3f6b7c680e9d0a1364ca2f02a7bd4aceb6b7f82ffc95
translated_at: 2026-12-05T10:28:55+08:00
translation_version: 1
---

# Expo Router 简介

Expo Router 是一个开源路由库，用于构建用 Expo 打造的通用 React Native 应用。

Expo Router 是面向 React Native 与 Web 应用的基于文件的路由器。它让你管理应用内各屏幕之间的导航，使用户可以在应用 UI 的不同部分之间顺畅移动，同时在多个平台（Android、iOS 和 Web）上复用同一套组件。

Expo Router 把 Web 上最优秀的文件系统路由概念带到通用应用中——让你的路由在每一个平台上都能工作。某个文件被加入 **app** 目录后，它就会自动成为导航中的一个路由。

## 快速开始

我们建议用 `create-expo-app` 创建新的 Expo 应用，这样项目里已经安装并配置好了 Expo Router 库：

```sh
# npm
npx create-expo-app@latest

# yarn
yarn create expo-app

# pnpm
pnpm create expo-app

# bun
bun create expo
```

然后运行以下命令启动项目：

```sh
# npm
npx expo start

# yarn
yarn expo start

# pnpm
pnpm expo start

# bun
bun expo start
```

-   要在移动设备上查看应用，我们建议先用 [Expo Go](../get-started/set-up-your-environment.md#how-would-you-like-to-develop)。随着应用复杂度提升、需要更多控制时，你可以创建[开发构建](https://docs.expo.dev/develop/development-builds/introduction.md)。
-   在终端 UI 中按 W 可在浏览器中打开项目。按 A 打开 Android（需要 Android Studio），按 I 打开 iOS（需要 macOS 上的 Xcode）。

## 资源

[Expo 教程](https://docs.expo.dev/tutorial/introduction.md) — 分步指导你构建一个在 Android、iOS 和 Web 上运行的 Expo 应用。

[Expo Router API 参考](https://docs.expo.dev/versions/latest/sdk/router.md) — API 组件、hooks、方法和配置选项。

[Expo Router 视频播放列表](https://www.youtube.com/playlist?list=PLsXDmrmFV_AT17JDf-otXSNE_eH7s0uDD) — 从核心概念到更复杂导航流程的系列教程。

### 面向 AI 智能体的 Expo Skills

如果你使用 AI 智能体，请安装 [Expo Skills](https://docs.expo.dev/skills.md)，教会它基于文件的导航模式：

[expo-router](https://github.com/expo/skills/blob/main/plugins/expo/skills/expo-router/SKILL.md) — Expo Router 的导航与路由。

## 核心特性

-   **原生**：Expo Router 的导航构建在 [React Native Screens](https://github.com/software-mansion/react-native-screens) 之上，默认就是真正的原生导航并针对平台优化。
-   **可分享**：应用中的每个屏幕都自动支持[深度链接](https://docs.expo.dev/linking/overview.md)，因此应用中的任何路由都可以通过链接分享。
-   **离线优先**：应用会被缓存并以离线优先方式运行，发布新版本时会自动更新。即使没有网络连接或服务器，也能处理所有流入的原生 URL。
-   **已优化**：路由会自动优化，包括[生产环境中的惰性求值](https://docs.expo.dev/router/web/async-routes.md)以及开发环境中的延迟打包。
-   **快速迭代**：Android、iOS 和 Web 都支持通用 Fast Refresh，打包器还会做产物记忆化，让你在规模扩大时依然保持高速。
-   **通用**：Android、iOS 和 Web 共享统一的导航结构，并可以在路由级别下探使用平台专用 API。
-   **可被发现**：Expo Router 支持在 Web 上构建期[静态渲染](https://docs.expo.dev/router/web/static-rendering.md)，以及对原生的[通用链接](https://docs.expo.dev/linking/overview.md)。这意味着你的应用内容可以被搜索引擎索引。

## 使用其他导航库

你可以在 Expo 项目中使用任何其他导航库，例如 [React Navigation](https://reactnavigation.org/docs/getting-started#installation)。不过如果你在构建新应用，**我们建议使用 Expo Router，以获得上文描述的全部特性**。使用其他导航库时，其中某些特性（例如可分享链接，或在同一项目中同时处理 Web 与原生导航）可能需要你自己实现。

如果你想使用 [Wix 的 React Native Navigation](https://github.com/wix/react-native-navigation)，它在 Expo Go 中不可用，且尚未与 `expo-dev-client` 兼容。我们建议使用 React Navigation 的 [`createNativeStackNavigator`](https://reactnavigation.org/docs/native-stack-navigator) 来使用 Android 和 iOS 的原生导航 API。

## 常见问题

#### Expo Router 与 Expo、React Native CLI 的关系

历史上，React Native 对应用应该如何构建并不做规定，这类似于不使用现代 Web 框架来用 React。Expo Router 是一个有明确主张的 React Native 框架，就像 Remix 和 Next.js 之于仅面向 Web 的 React。

Expo Router 旨在把最好的架构模式带给所有人，确保 React Native 的能力被充分发挥。例如，Expo Router 的[异步路由](https://docs.expo.dev/router/web/async-routes.md)特性让每个人都能用上惰性打包。此前，惰性打包只在 Meta 内部用于构建 Facebook 应用。

#### 我可以在现有 React Native 应用中使用 Expo Router 吗？

可以，Expo Router 就是面向通用 React Native 应用的框架。由于路由器与打包器之间深度耦合，Expo Router 只在使用 Metro 的 Expo CLI 项目中可用。好在你可以[在任何 React Native 项目中使用 Expo CLI](https://docs.expo.dev/bare/using-expo-cli.md)！

#### 基于文件的路由有什么好处？

-   文件系统是一个众所周知、易于理解的概念。更简单的心智模型让你的团队新人更容易上手，也更容易扩展应用。
-   引导新用户最快的方式，是让他们打开一个通用链接：若已安装应用则打开应用内的对应屏幕，否则打开网站上的对应页面。这项技术相当高级，通常只有能负担多平台对齐维护成本的大公司才能实现；而借助 Expo 基于文件的路由，你开箱即可拥有该特性！
-   重构更容易，因为你可以移动文件，而无需更新任何 import 或路由组件。
-   Expo Router 能自动为路由提供静态类型。这确保你只能链接到合法的路由，无法链接到不存在的路由。类型化路由也改善了重构，因为一旦链接失效就会报类型错误。
-   异步路由（bundle 拆分）提升开发速度，在较大的项目中尤其明显。它还让升级更容易：错误被隔离在单个路由内，你可以逐个页面地增量更新或重构应用，而不是（传统 React Native 那样）一次性全做。
-   每个页面的深度链接始终有效。这让分享应用中任何内容的链接成为可能，对推广应用、收集 bug 报告、E2E 测试、自动化截图等都很有帮助。
-   Expo Head 使用自动链接实现与原生系统的深度集成。快速备忘录、Handoff、Siri 上下文和通用链接等功能只需配置，无需改代码。这让你的应用能与用户拥有的整个智能设备生态完美纵向集成，带来只有通用应用（Web ⇄ 原生）才能实现的用户体验。
-   Expo Router 能自动在 Web 上静态渲染每个页面，实现真正的 SEO 和完整的内容可发现性。这只有在基于文件的约定下才可能做到。
-   当应用遵循已知约定时，**Expo CLI** 能推断出大量信息。例如，我们可以实现按路由自动拆分 bundle，或自动为网站生成 sitemap。如果你的应用只有一个入口，这些都无法做到。
-   通知、主屏幕小组件之类的再营销功能更容易集成，因为你可以拦截启动与带查询参数的深度链接，在应用中任意位置处理。
-   和在 Web 上一样，分析和错误上报可以轻松配置为自动包含路由名，这对调试和理解用户行为很有帮助。

#### 为什么应该用 Expo Router 而不是 React Navigation？

Expo Router 采用基于文件的方式，路由由 **app** 目录下的文件结构推导得出，并且内置对类型化路由、自动深度链接和 Web 静态渲染的支持。React Navigation 则让你在代码中手动定义导航器与路由。两者选哪个，取决于哪种模式更契合你的项目。

#### 如何使用服务端渲染我的 Expo Router 网站？

Expo Router 支持基础的静态渲染（SSG）。服务端渲染目前需要自建基础设施。

## 后续步骤

[手动安装](./installation.md) — 详细介绍如何上手并把 Expo Router 加入现有应用。

[Router 101](basics/core-concepts.md) — 核心概念、记法约定、导航布局和常见导航模式，请从 Router 101 一节开始。

[示例应用](https://github.com/expo/expo/tree/main/templates/expo-template-tabs) — 在 GitHub 上查看示例应用的源码。
