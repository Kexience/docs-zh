---
source_url: https://docs.expo.dev/workflow/overview
source_hash: sha256:6fd52b9e504bbec8167f860aa4d8eb2abe29e6f435531b74b4fde11864675059
translated_at: 2026-12-05T10:28:55+08:00
translation_version: 1
---

# 用 Expo 开发应用

构建 Expo 应用的开发流程概览，帮助你建立对核心开发循环的整体认识。

无论你是刚接触 Expo 和 React Native，还是已经在生态里摸爬滚打了一段时间，本文都能帮助你更好地理解构建 Expo 应用的开发流程；它会帮你建立对核心开发循环、以及 Expo 工具如何嵌入其中的整体认识。

## 关键概念

以下概念值得理解，建议你在阅读本指南后续内容以及使用 Expo 工具的过程中时常回顾这些定义。

#### 什么是“Expo 应用”？

这是我们用来指代*使用 Expo 工具的 React Native 应用*的简称。一个“Expo 应用”可以只用到 Expo SDK 中的一个包，也可以用到 Expo Router、Expo CLI 或 Continuous Native Generation，也可以是它们的组合，或者任何其他 Expo 工具。

我们之所以说“Expo 应用”，是因为*使用 Expo 工具的 React Native 应用*这句话写起来、说起来都太不方便了。

#### “Expo 应用”和“不使用 Expo 工具的 React Native 应用”开发流程不同吗？

Expo 提供各种各样的工具和服务，可以独立采用，因此答案取决于你选择使用哪些工具。Expo 提供的大部分能力，Meta 并没有提供可比的 React Native 工具。

#### “Expo”和“Expo Services”有什么区别？

Expo 是一个开源项目，为开发者在任何规模上构建和维护 React Native 应用提供强大的工具，例如 Expo CLI、Expo Router 和 Expo SDK 包。所有 Expo 开源工具都完全免费，并采用 MIT 许可。

Expo Services 是一套托管服务，可以配合 Expo 与 React Native 项目使用，用来：

-   构建、提交和更新你的应用
-   为上述所有流程建立自动化
-   与团队协作

Expo Services 解决的是一类需要物理资源的问题，例如用于分发空中更新的应用服务器和 CDN，以及用于执行构建的物理服务器。Expo Services 提供额度充足的[免费方案](https://expo.dev/pricing#get-started)，足以支撑许多学生和业余项目。

用 git 不一定非要用 GitHub，但在许多场景下它确实有帮助。Expo Services 与 Expo 的关系也是如此。

#### 使用 Expo 开源工具就必须使用 Expo Services 吗？

并不需要！你的 Expo 项目就是一个 React Native 应用，也就是一个原生应用。你可以使用 Fastlane，或任何你喜欢的原生构建、更新等工具。

大多数 Expo Services 还允许你运行在自己的基础设施上，我们也提供了相应的操作说明。例如[自托管更新](https://docs.expo.dev/versions/latest/sdk/updates.md)（而不使用 Expo Update），或者在[本地](https://docs.expo.dev/guides/local-app-development.md)或[你自己的 CI](https://docs.expo.dev/build/building-on-ci.md) 上构建（而不使用我们的 Expo Build 构建集群）。

对大多数团队来说，使用 Expo Services 比自己投入工程时间和资源去获取、搭建和维护其他基础设施上的服务更划算。此外，Expo Services 在各服务之间提供深度集成，例如用于监控应用版本采用情况的 channel 页面、把更新分配给特定构建、以及逐步灰度发布这些更新——这些又能与 [Expo Insights](https://docs.expo.dev/eas-insights/introduction.md) 的监控串起来。

#### 不使用任何 Expo 开源工具，也能使用 Expo Services 吗？

可以！我们认为 Expo Services 非常适合任何 React Native 项目。

#### Expo Go：面向学生和初学者的演练场

[Expo Go](https://expo.dev/go) 是上手 React Native 最快的途径，尤其是配合 [Snack](https://snack.expo.dev/) 使用的时候。它非常适合学生和初学者了解基础知识。

不过，**Expo Go 只是一个受限的演练场，并不适合构建生产级项目**。**如果你打算把应用发布到应用商店，那么[开发构建（development build）](./overview.md#development-builds)会提供更灵活、更可靠、更完整的开发环境。** 本指南不会深入介绍 Expo Go，这也是唯一提到它的地方。

#### 开发构建

开发构建是包含 `expo-dev-client` 库的调试版本应用。它能帮助你尽可能快地迭代，并提供比 Expo Go 更灵活、更可靠、更完整的开发环境。你可以安装任何原生库，并通过[应用配置](./configuration.md)或编写[配置插件](https://docs.expo.dev/config-plugins/introduction.md)来配置或修改[原生项目](./overview.md#android-and-ios-native-projects)。你可以在[本地](https://docs.expo.dev/guides/local-app-development.md#local-builds-with-expo-dev-client)创建开发构建，也可以使用 [Expo Build](https://docs.expo.dev/develop/development-builds/introduction.md?buildenv=build-with-expo-services#how-would-you-like-to-build-your-development-build)在云端创建。

#### Android 和 iOS 原生项目

面向移动平台的 React Native 应用由两个相互关联的部分组成：

#### 1\. 应用 JavaScript

这里包含你的 React 组件，以及（几乎）全部应用逻辑。它的作用与 React 网站上的应用 JavaScript 大致相同。

#### 2\. 原生项目

打包 JavaScript 应用的 Android 和 Xcode 项目是 JavaScript 应用在各平台上的启动载体。它们还负责渲染原生组件，并提供访问平台专属功能、与已安装的原生库集成的途径。应用配置，例如名称（显示在主屏幕上的名字）、图标、所需权限、关联域、支持的方向等等，都在原生项目中配置。

和任何移动应用一样，分发给用户的应用是通过编译（“构建”）Android Studio 或 Xcode 项目生成的。

用 `npx create-expo-app` 初始化新应用时，你看不到任何 **android** 或 **ios** 目录。你可以[运行 `npx expo prebuild` 生成原生项目](./continuous-native-generation.md)，它会初始化原生项目，然后把 Expo 应用配置（**app.json/app.config.js**）应用到其中。

如果你使用基于云的开发流程，你可能永远不需要在自己的机器上运行 prebuild，也不必安装 Android Studio 或 Xcode（尽管你可能会觉得这样做很方便）。下文[本地与云端开发流程](./overview.md#cloud-based-and-local-development-workflows)会进一步说明。

#### 为什么用 create-expo-app 初始化项目时默认不创建原生项目？

默认行为是在鼓励使用 [Continuous Native Generation](./continuous-native-generation.md)（CNG）按需生成原生项目，这可以显著简化升级和项目维护。下面三条命令得到的项目大致相同：

```sh
# npm
npx create-expo-app@latest MyApp && cd MyApp && npx expo prebuild

npx create-expo-app --template bare-minimum

npx @react-native-community/cli@latest init MyApp && cd MyApp && npx install-expo-modules

# yarn
yarn create expo-app MyApp && cd MyApp && yarn expo prebuild

yarn create expo-app --template bare-minimum

yarn dlx @react-native-community/cli@latest init MyApp && cd MyApp && yarn dlx install-expo-modules

# pnpm
pnpm create expo-app MyApp && cd MyApp && pnpm expo prebuild

pnpm create expo-app --template bare-minimum

pnpm dlx @react-native-community/cli@latest init MyApp && cd MyApp && pnpm dlx install-expo-modules

# bun
bun create expo MyApp && cd MyApp && bun expo prebuild

bun create expo --template bare-minimum

bunx @react-native-community/cli@latest init MyApp && cd MyApp && bunx install-expo-modules
```

#### Continuous Native Generation（CNG）

Continuous Native Generation（CNG）是一种构建 Expo 应用的流程：你的[原生项目](./overview.md#android-and-ios-native-projects)按需从 **app.json** 和 **package.json** 生成，就像 **node_modules** 是从 **package.json** 生成的一样。

创建新项目时，[原生项目](./overview.md#android-and-ios-native-projects)目录（**android** 和 **ios**）会被自动加入 **.gitignore**，你可以随时删除它们，需要时再用 `npx expo prebuild` 从 Expo 应用配置重新生成。如果你使用基于云的开发流程，甚至可能永远不需要在自己的开发机上运行 prebuild。

使用 CNG 能让升级到新的 React Native 版本容易得多。它可以简化项目维护，也便于实现 [App Clips](https://github.com/bndkt/react-native-app-clip)、[分享扩展](https://github.com/timedtext/expo-config-plugin-ios-share-extension)和[错误上报](https://github.com/getsentry/sentry-react-native)等复杂功能，而这一切都借助[配置插件](https://docs.expo.dev/config-plugins/introduction.md)实现。进一步了解 [CNG](./continuous-native-generation.md)。

#### 如果我想在 Android Studio 或 Xcode 中修改原生项目配置，而不是用 prebuild 生成项目呢？

CNG 已被证明对许多团队很有帮助，但它未必最适合你的项目，而在原生工具里直接修改在许多情况下也是使用 Expo 工具的完全合理的方式。

你可以在项目中运行 `npx expo prebuild`，然后直接修改 **android** 和 **ios** 目录，而不是使用 Expo 应用配置。如果决定这样做，请记住你将无法再用 prebuild 重新生成项目——直接修改原生代码之后再运行 prebuild 会覆盖掉所有这些改动。

请注意，你可以在不直接修改原生项目的前提下，用[配置插件](https://docs.expo.dev/config-plugins/introduction.md)修改原生项目配置；并且如果将来想回到 CNG，也可以这样做。

#### 我怎么知道什么时候需要再次运行 prebuild？

如果你给项目添加了新的原生依赖，或者修改了 Expo 应用配置（**app.json/app.config.js**）中的项目配置，就可以运行 `npx expo prebuild --clean` 重新生成原生项目目录。

关于如何判断某个新依赖是否需要对原生代码做改动，请参阅[判断第三方库的兼容性](./using-libraries.md#determining-third-party-library-compatibility)。

#### 云端与本地开发流程

选择云端还是本地，并不会显著改变你的开发循环。它关乎你如何产出和分发 JavaScript 代码运行的二进制文件。每次做新的原生构建时，你都可以重新选择用云端还是本地开发。

用 Expo Build 在云端编译应用简单到只需一条命令，无需安装 Android Studio 或 Xcode。云构建还让与队友或其他相关方分享应用变得更容易（[还有其他好处](https://docs.expo.dev/build/introduction.md)）。

要在本地编译应用，你需要在机器上安装 Android Studio 和 Xcode，然后可以用这些工具执行构建，也可以运行 `npx expo run:[android|ios]`。当你想用原生调试工具在实体设备或模拟器上调试应用时，这种方式最有用。

进一步了解[使用 Expo Build 的云端流程](https://docs.expo.dev/build/introduction.md)与[本地开发](https://docs.expo.dev/guides/local-app-development.md)。

## 初始化并运行项目

[创建新项目最简单的方式是使用 `create-expo-app`](../get-started/create-a-project.md)。创建项目之后，如果你想试验或快速做个原型，可以立即在实体设备的 Expo Go 中启动，或在模拟器中启动。

大多数情况下，你会创建并使用项目的开发构建。你需要安装 [`expo-dev-client`](https://docs.expo.dev/develop/development-builds/introduction.md) 库。开发构建可以用 Expo Build 创建，也可以在你的机器上本地创建：

[用 Expo Build 创建开发构建](https://docs.expo.dev/develop/development-builds/introduction.md?buildenv=build-with-expo-services#how-would-you-like-to-build-your-development-build) — 了解如何用 Expo Build 为项目创建开发构建。

[在本地创建开发构建](https://docs.expo.dev/guides/local-app-development.md#local-builds-with-expo-dev-client) — 了解如何使用你自己的机器、Android Studio 和 Xcode 在本地编译应用。

## 核心开发循环

图片：核心开发循环示意图

上图描述的核心开发循环，是开发应用时通常经历的四个主要活动的循环。

-   #### 编写并运行 JavaScript 代码
    
    包括创建组件、编写业务逻辑，或安装不需要修改原生代码的 npm 库。你在这里做的修改会反映到应用中，无需与原生部分交互。
    
-   #### 更新应用配置
    
    包括使用应用配置文件（**app.json** 或 **app.config.js**）修改应用配置。这涵盖更新应用名称、图标、启动画面以及其他属性。这些修改并不都直接影响原生项目；但如果你做的修改会影响原生项目，可以用[应用配置](./configuration.md)修改原生项目配置，或者创建、使用[配置插件](https://docs.expo.dev/config-plugins/introduction.md)。应用配置文件中所有可用属性的完整列表见[应用配置参考](https://docs.expo.dev/versions/latest/config/app.md)。
    
-   #### 编写原生代码或修改原生项目配置
    
    包括直接编写原生代码，或修改原生代码配置。要完成这些修改，你需要能访问原生代码项目目录，或者用[本地 Expo Module](https://docs.expo.dev/modules/get-started.md#add-a-new-module-to-an-existing-application)编写原生代码。
    
-   #### 安装需要修改原生代码的库
    
    包括某个库要求修改原生代码项目配置的情况。要么该库提供了配置插件，要么提供了更新应用配置的步骤。与上一项活动一样，这同样要求你创建开发构建。
    

创建[开发构建](./overview.md#development-builds)时，你有两个选择：用 [Expo Build](https://docs.expo.dev/build/setup.md) 创建云端构建，或者在本地构建。如果选择本地构建，你可以使用 [CNG](./overview.md#continuous-native-generation-cng) 再执行 [`npx expo prebuild --clean`](./overview.md#how-do-i-know-when)，也可以用 [`npx expo run android|ios` 或 Android Studio、Xcode](https://docs.expo.dev/guides/local-app-development.md#local-app-compilation) 创建开发构建。

> **注意**：在本地创建开发构建时，`npx expo run` 命令会先构建应用、再生成原生目录。如果你在首次构建之后修改了项目配置或原生代码，就必须重新构建项目。再次运行 `npx expo prebuild` 会把改动叠加到已有文件之上，构建后还可能产生不同的结果。为避免这种情况，请把原生目录加入项目的 **.gitignore**，并使用 `npx expo prebuild --clean` 命令。

在应用的开发循环中，你还可以在同一台设备上[安装不同的变体（开发、预览或生产）](https://docs.expo.dev/build-reference/variants.md)。

开发循环的另一个关键部分是调试。关于调试应用的更多信息，请参阅[调试运行时问题](../debugging/runtime-issues.md)；关于可用的各种[调试工具](../debugging/tools.md)，也请一并了解。

## 与测试者分享应用

开发应用的下一步，是把应用分享给团队、给 beta 测试者，或者在多台测试设备上运行。传统做法是把应用的二进制文件上传到 Google Play Beta（Android）或 TestFlight（iOS）。这可能很耗时，而且（例如 TestFlight）一次只支持一个活动的构建。

如果你使用 Expo Build，我们建议阅读[内部署分发](https://docs.expo.dev/build/internal-distribution.md)，了解如何分享应用用于测试。

如果你在本地编译应用，可以[在本地创建生产构建](https://docs.expo.dev/guides/local-app-production.md)。

## 发布应用到商店

要发布应用到应用商店，可以使用 [Expo Submit](../deploy/submit-to-app-stores.md)。关于使用 Expo Submit 的更多信息，请参阅[提交到 Google Play 商店](https://docs.expo.dev/submit/android.md)和[提交到 Apple App Store](https://docs.expo.dev/submit/ios.md)。

要在本地创建生产构建，请参阅相应[指南](https://docs.expo.dev/guides/local-app-production.md)，然后按应用商店指南提交应用。

## 在生产环境监控应用

监控生产环境应用有两种方式：崩溃报告和分析。崩溃报告帮助你了解用户在使用应用时遇到的异常或错误。你可以使用 [Sentry](https://docs.expo.dev/guides/using-sentry.md) 或 [BugSnag](https://docs.bugsnag.com/platforms/react-native/expo/) 启用崩溃报告。

分析让你可以跟踪用户如何与应用交互。请参阅[分析概览](https://docs.expo.dev/guides/using-analytics.md)，了解 Expo 与 React Native 生态中可用的服务。

## 更新应用

`expo-updates` 库让你能够以编程方式把应用的 JavaScript 即时更新推送到生产应用。

你可以使用 [Expo Update](https://docs.expo.dev/eas-update/introduction.md)，它为 React Native 应用的即时更新提供了一流支持。它从全球 CDN 的边缘节点分发更新，并对支持的客户端使用 HTTP/3 等现代网络协议。它还[专门针对](https://docs.expo.dev/eas-update/preview.md)使用 Expo Build 的开发者做了优化。你也可以把它用于[本地](https://docs.expo.dev/eas-update/standalone-service.md)创建的构建。
