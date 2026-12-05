---
source_url: https://docs.expo.dev/workflow/customizing
source_hash: sha256:43edceef8bc2dea939289c7baad03afcd4842da9066b675fec53983caf75e3c0
translated_at: 2026-12-05T10:28:55+08:00
translation_version: 1
---

# 添加自定义原生代码

了解如何向你的 Expo 项目添加自定义原生代码。

你可以通过以下一种或两种方式添加自定义原生代码：

-   [使用包含原生代码的库](./customizing.md#using-libraries-that-include-native-code)
-   [编写原生代码](./customizing.md#writing-native-code)

## 使用包含原生代码的库

Expo 和 React Native 开发者绝大多数时间都花在编写 JavaScript 代码、以及使用通过库暴露出来的原生 API 与组件上，这些库包括 [`expo-camera`](https://docs.expo.dev/versions/latest/sdk/camera.md)、[`react-native-safe-area-context`](https://docs.expo.dev/versions/latest/sdk/safe-area-context.md) 以及 `react-native` 本身。这些库让开发者能在 JavaScript 代码中访问和使用设备功能，它们也可能提供对以原生代码实现的第三方服务 SDK 的访问（例如 [`@sentry/react-native`](https://docs.expo.dev/guides/using-sentry.md)，它为 Android 和 iOS 的 Sentry 原生 SDK 提供绑定）。

#### 你在用 Expo Go 吗？

如果你使用的是 [Expo Go](https://expo.dev/go)，[你只能访问 Expo SDK 中包含的原生库](https://docs.expo.dev/versions/latest/sdk/third-party-overview.md)，或者不包含任何自定义原生代码的库（[进一步了解第三方库](./using-libraries.md#third-party-libraries)）。[创建开发构建](https://docs.expo.dev/develop/development-builds/introduction.md)则可以让你像在其他原生应用里一样修改原生代码或配置。

### 在开发构建中安装带自定义原生代码的库

使用[开发构建](https://docs.expo.dev/develop/development-builds/introduction.md)时，使用带自定义原生代码的库非常简单：

-   用 npm 安装该库，例如：`npx expo install react-native-localize`
-   如果该库包含[配置插件](https://docs.expo.dev/config-plugins/introduction.md)，你可以在应用配置中指定所需的配置。
-   创建一个新的开发构建（[本地](https://docs.expo.dev/guides/local-app-development.md)或使用 [Expo Build](https://docs.expo.dev/develop/development-builds/introduction.md?buildenv=build-with-expo-services#how-would-you-like-to-build-your-development-build)）。

现在你就可以在应用代码中使用该库了。

#### 关键概念与开发流程

[开发概览](./overview.md)详细介绍了用 Expo 开发应用的关键概念，以及核心开发循环的流程。

## 编写原生代码

使用 [Expo Modules API](https://docs.expo.dev/modules/overview.md)编写 Swift 和 Kotlin 代码，通过原生模块和视图为应用增添新能力。虽然你也可以用其他工具构建原生模块，但我们认为使用 Expo Modules API 能让几乎所有类型的 React Native 模块的构建与维护都变得尽可能简单。我们认为，对于大多数为自己的应用编写原生模块的开发者来说，Expo Modules API 是最佳选择。

#### 什么时候该考虑编写原生代码？

经常会遇到某个库无法完全满足需求的情况。例如，该库可能没有提供对某个平台特性的访问，或者某个第三方服务没有提供 React Native 绑定。

#### 你在考虑主要用 C++ 编写模块吗？

如果你打算主要用 C++ 编写原生模块，可以了解一下 React Native 提供的 [Turbo Modules API](https://github.com/reactwg/react-native-new-architecture/blob/main/docs/turbo-modules.md)。

### 使用 Expo Modules API

[Expo Modules API：概览](https://docs.expo.dev/modules/overview.md) — Expo 为开发原生模块提供的 API 与工具概览。

[教程：创建原生模块](https://docs.expo.dev/modules/native-module-tutorial.md) — 使用 Expo Modules API 创建一个持久化设置的原生模块的教程。

[教程：创建原生视图](https://docs.expo.dev/modules/native-view-tutorial.md) — 使用 Expo Modules API 创建一个渲染原生 WebView 组件的原生视图的教程。

### 创建本地模块

如果你打算只在单个应用中使用原生模块（以后随时可以改变主意），我们建议[使用“本地”Expo 模块](https://docs.expo.dev/modules/get-started.md#create-the-local-expo-module)来编写自定义原生代码。本地 Expo 模块的运作方式与库作者、以及 Expo SDK 内部（例如 `expo-camera`）使用的 [Expo 模块](https://docs.expo.dev/modules/overview.md)类似，但它们不会发布到 npm，而是直接在你的项目内创建。

创建本地模块会在项目的 `modules` 目录中生成一个 Swift 模块和一个 Kotlin 模块，这些模块会自动链接到你的应用。

```sh
# npm
npx create-expo-module@latest --local
npx expo run

# yarn
yarn create expo-module --local
yarn expo run

# pnpm
pnpm create expo-module --local
pnpm expo run

# bun
bun create expo-module --local
bun expo run
```

### 在多个应用间共享模块

如果你打算在多个应用中使用原生模块，请使用 `npx create-expo-module@latest,`，去掉 `--local` 标志，并[创建一个独立模块](https://docs.expo.dev/modules/use-standalone-expo-module-in-your-project.md)。你可以把包发布到 npm，也可以把它放进 [monorepo](https://docs.expo.dev/guides/monorepos.md)（如果你有的话）的 packages 目录，从而[以类似本地模块的方式](https://docs.expo.dev/modules/use-standalone-expo-module-in-your-project.md)使用它。

## 使用 Continuous Native Generation（CNG）时的注意事项

以下建议在使用 [CNG](./continuous-native-generation.md) 时最为重要，但即便你不使用 CNG，它们也是很好的准则。

#### 本地构建，获得最佳调试体验和快速反馈

默认情况下，用 `create-expo-app` 创建的 Expo 项目使用 CNG，在项目中运行 `npx expo prebuild` 命令之前不包含 **android** 或 **ios** 原生目录。使用 CNG 时，开发者通常不会把 **android** 和 **ios** 目录提交到版本控制，也不会在本地生成它们，因为 Expo Build 会在构建过程中自动生成。话虽如此，在编写自定义原生代码时，为了获得快速反馈循环并完整使用 Android Studio / Xcode 中的原生调试工具，本地生成原生目录并用 `npx expo run` 构建是很常见的做法。

#### 用配置插件修改原生项目配置

如果你的原生代码需要修改项目配置，例如修改项目的 **AndroidManifest.xml** 或 **Info.plist**，[你应该通过配置插件来应用这些修改](https://docs.expo.dev/modules/config-plugin-and-native-module-tutorial.md)，而不是直接修改 **android** 和 **ios** 目录中的文件。请记住，在 CNG 下直接修改原生项目目录，下次运行 prebuild 时这些修改就会丢失。

#### 用事件订阅者接入应用生命周期事件

如果你需要接入 Android 生命周期事件或 `AppDelegate` 方法，请使用 Expo Modules 为 [Android](https://docs.expo.dev/modules/android-lifecycle-listeners.md) 和 [iOS](https://docs.expo.dev/modules/appdelegate-subscribers.md) 提供的 API 来完成，而不是直接修改原生项目目录中的源文件，或用配置插件插入代码——后者与其他插件组合时表现不佳。
