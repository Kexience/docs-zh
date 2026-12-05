---
source_url: https://reactnative.dev/architecture/bundled-hermes
source_hash: sha256:f5ad57802e965ad66980f808f0feee95ec13361c97b63825e31736f4d5b4fcf6
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 捆绑版 Hermes

本页概述 Hermes 与 React Native **是如何构建的**。

如果你想了解如何在应用中使用 Hermes，可以在另一页找到说明：[使用 Hermes](../hermes.md)

:::caution
请注意，本页是一次技术深潜，面向的是在 Hermes 或 React Native 之上构建扩展的用户。React Native 的普通用户无需深入了解 React Native 与 Hermes 如何交互。
:::

## 什么是“捆绑版 Hermes”

从 React Native 0.69.0 起，每个 React Native 版本都会**与**某个 Hermes 版本**一起构建**。我们把这个分发模式称为**捆绑版 Hermes（Bundled Hermes）**。

从 0.69 起，你总能拿到一个与所用 React Native 版本一同构建并测试过的 JavaScript 引擎。

## 为什么改为“捆绑版 Hermes”

历史上，React Native 和 Hermes 遵循两套**各自独立的发布流程**，版本号体系也不同。发布号和编号都不同，让开源生态产生了困惑：人们不清楚某个 Hermes 版本是否与某个 React Native 版本兼容（即你需要知道 Hermes 0.11.0 只与 React Native 0.68.0 兼容，等等）。

Hermes 和 React Native 共用 JSI 代码（[Hermes 这边](https://github.com/meta/hermes/tree/main/API/jsi/jsi)与 [React Native 这边](https://github.com/react/react-native/tree/main/packages/react-native/ReactCommon/jsi/jsi)）。如果两份 JSI 副本不同步，某个 Hermes 构建就不再与某个 React Native 构建兼容。你可以进一步阅读这个 [ABI 不兼容问题](https://github.com/react-native-community/discussions-and-proposals/issues/257)。

为解决这个问题，我们扩展了 React Native 的发布流程，让它下载并构建 Hermes，并确保构建 Hermes 时只使用一份 JSI 副本。

得益于此，我们可以在发布 React Native 版本时同时发布一个 Hermes 版本，并确保所构建的 Hermes 引擎与我们发布的 React Native 版本**完全兼容**。我们把这个 Hermes 版本与 React Native 版本一起分发，故名为*捆绑版 Hermes*。

## 这对应用开发者有什么影响

正如开头提到的，如果你是应用开发者，这项变更**不会**直接影响你。

为了透明起见，下面几段说明我们在底层做了哪些改动，并解释一些原因。

### iOS 用户

在 iOS 上，我们更换了你所使用的 `hermes-engine`。

在 React Native 0.69 之前，用户下载的是外部提供的 pod（[podspec 在这里](https://github.com/CocoaPods/Specs/blob/master/Specs/5/d/0/hermes-engine/0.11.0/hermes-engine.podspec.json)）。

在 React Native 0.69 中，用户改为使用定义在 `react-native` NPM 包内 `sdks/hermes-engine/hermes-engine.podspec` 文件中的 podspec。
该 podspec 依赖我们预先构建好的 Hermes tarball；作为 React Native 发布流程的一部分，我们会把它上传到 Maven 以及 React Native 的 GitHub Release（即[这次发布的附件](https://github.com/react/react-native/releases/tag/v0.70.4)）。

### Android 用户

在 Android 上，我们会按下面的方式更新默认模板中的 [`android/app/build.gradle`](https://github.com/react/react-native/blob/main/template/android/app/build.gradle) 文件：

```diff
dependencies {
    // ...

    if (enableHermes) {
+       implementation("com.facebook.react:hermes-engine:+") {
+           exclude group:'com.facebook.fbjni'
+       }
-       def hermesPath = "../../node_modules/hermes-engine/android/";
-       debugImplementation files(hermesPath + "hermes-debug.aar")
-       releaseImplementation files(hermesPath + "hermes-release.aar")
    } else {
        implementation jscFlavor
    }
}
```

在 React Native 0.69 之前，用户从 `hermes-engine` NPM 包中使用 `hermes-debug.aar` 和 `hermes-release.aar`。

在 React Native 0.69 中，用户改为使用 `react-native` NPM 包内 `android/com/facebook/react/hermes-engine/` 文件夹中提供的 Android 多变体（multi-variant）产物。
另外请注意，在未来的某个 React Native 版本中，我们将[完全移除](https://github.com/react/react-native/blob/c418bf4c8fe8bf97273e3a64211eaa38d836e0a0/package.json#L105)对 `hermes-engine` 的依赖。

#### 使用新架构的 Android 用户

由于我们原生代码构建方式的特点（即我们使用 NDK 的方式），使用新架构的用户会**从源码构建 Hermes**。

这使新架构用户在 React Native 与 Hermes 的构建机制上保持一致（两者都从源码构建框架）。
这也意味着这类 Android 用户在首次构建时可能会感到构建时间变长。

要优化构建时间、降低对构建的影响，可参阅这一页：[加快构建阶段](https://reactnative.dev/docs/next/build-speed)。

#### 在 Windows 上为新架构构建的 Android 用户

在 Windows 机器上构建使用新架构的 React Native 应用时，需要按以下额外步骤操作，构建才能正常工作：

- 确认[环境已正确配置](https://reactnative.dev/docs/environment-setup)，包含 Android SDK 与 node。
- 用 Chocolatey 安装 [cmake](https://community.chocolatey.org/packages/cmake)
- 安装以下之一：
  - [Build Tools for Visual Studio 2022](https://visualstudio.microsoft.com/downloads/#build-tools-for-visual-studio-2022)。
  - [Visual Studio 22 Community Edition](https://visualstudio.microsoft.com/vs/community/)——只勾选 C++ 桌面开发即可。
- 确认 [Visual Studio 命令提示符](https://docs.microsoft.com/en-us/visualstudio/ide/reference/command-prompt-powershell?view=vs-2022)配置正确。这一步是必需的，因为正确的 C++ 编译器环境变量是在这些命令提示符中设置的。
- 在 Visual Studio 命令提示符中运行 `npx react-native run-android` 启动应用。

### 用户还能使用别的引擎吗？

可以，用户仍可自由启用/禁用 Hermes（Android 上通过 `enableHermes` 变量，iOS 上通过 `hermes_enabled`）。
“捆绑版 Hermes”这项变更只影响**Hermes 如何为你构建和捆绑**。

从 React Native 0.70 起，`enableHermes`/`hermes_enabled` 的默认值为 `true`。

## 这对贡献者与扩展开发者有什么影响

如果你是 React Native 的贡献者，或者正在 React Native 或 Hermes 之上构建扩展，请继续往下读，我们会说明捆绑版 Hermes 是如何工作的。

### 捆绑版 Hermes 在底层如何工作？

这套机制依赖**下载一个包含 Hermes 源码的 tarball**——在 `react/react-native` 仓库内从 `facebook/hermes` 仓库获取。我们对其他原生依赖（Folly、Glog 等）也采用类似机制，并让 Hermes 沿用同样的设置。

从 `main` 构建 React Native 时，我们会拉取 facebook/hermes `main` 的 tarball，并在 React Native 的构建过程中构建它。

从发布分支（例如 `0.69-stable`）构建 React Native 时，我们会改用 Hermes 仓库上的一个 **tag** 来**同步两个仓库之间的代码**。所用的具体 tag 名会存放在发布分支中 React Native 内的 `sdks/.hermesversion` 文件里（例如 [0.69 发布分支上的这个文件](https://github.com/react/react-native/blob/0.69-stable/sdks/.hermesversion)）。

某种意义上，你可以把这种思路类比为 **git submodule**。

如果你在 Hermes 之上构建，可以依靠这些 tag 判断构建该版本 React Native 时用的是哪个 Hermes 版本，因为 React Native 的版本就写在 tag 名里（例如 `hermes-2022-05-20-RNv0.69.0-ee8941b8874132b8f83e4486b63ed5c19fc3f111`）。

#### Android 实现细节

为了在 Android 上实现这一点，我们在 React Native 的 `/ReactAndroid/hermes-engine` 中新增了一个构建，负责构建并打包 Hermes 以供使用（[更多背景见这里](https://github.com/react/react-native/pull/33396)）。

现在你可以这样触发 Hermes 引擎的构建：

```bash
# Build a debug version of Hermes
./gradlew :ReactAndroid:hermes-engine:assembleDebug
# Build a release version of Hermes
./gradlew :ReactAndroid:hermes-engine:assembleRelease
```

命令在 React Native 的 `main` 分支下执行。

你无需在机器上安装额外工具（例如 `cmake`、`ninja` 或 `python3`），因为我们已经把构建配置为使用这些工具的 NDK 版本。

在 Gradle 使用方这一侧，我们也做了一点小改进：从 `releaseImplementation` 与 `debugImplementation` 改为 `implementation`。之所以可行，是因为新的 `hermes-engine` Android 产物是**变体感知（variant aware）**的，会自动把引擎的 debug 构建与你应用的 debug 构建匹配。这里不需要任何自定义配置（即使你使用 `staging` 或其他构建类型/渠道也一样）。

不过，这也让模板中下面这行变得必要：

```groovy
exclude group:'com.facebook.fbjni'
```

这是必需的，因为 React Native 使用非 prefab 的方式使用 `fbjni`（即解压 `.aar` 并提取 `.so` 文件），而 hermes-engine 及其他库则使用 prefab 使用 fbjni。我们正在研究[解决这个问题](https://github.com/react/react-native/pull/33397)，将来 Hermes 的引入会简化成一行。

#### iOS 实现细节

iOS 的实现依赖一系列脚本，位于以下位置：

- [`/scripts/hermes`](https://github.com/react/react-native/tree/main/scripts/hermes)。这些脚本包含下载 Hermes tarball、解压并配置 iOS 构建的逻辑。当 `hermes_enabled` 字段为 `true` 时，它们会在 `pod install` 时被调用。
- [`/sdks/hermes-engine`](https://github.com/react/react-native/tree/main/sdks/hermes-engine)。这些脚本包含真正构建 Hermes 的逻辑。它们是从 `facebook/hermes` 仓库复制并改写过来的，以便在 React Native 中正常工作。具体来说，`utils` 文件夹内的脚本负责为所有 Mac 平台构建 Hermes。

Hermes 作为 CircleCI 上 `build_hermes_macos` 任务的一部分构建。该任务会产出一个 tarball 作为工件，在使用已发布的 React Native 版本时由 `hermes-engine` podspec 下载（[这里是 React Native 0.69 在 `build_hermes_macos` 中产出的工件示例](https://app.circleci.com/pipelines/github/react/react-native/13679/workflows/5172f8e4-6b02-4ccb-ab97-7cb954911fae/jobs/258701/artifacts)）。

##### 预构建的 Hermes

如果所用 React Native 版本没有预构建工件（例如你使用的是 `main` 分支上的 React Native），那么 Hermes 需要从源码构建。首先，Hermes 编译器 `hermesc` 会在 `pod install` 期间为 macOS 构建，然后 Hermes 本身会通过 `build-hermes-xcode.sh` 脚本，作为 Xcode 构建流水线的一部分构建。

##### 从源码构建 Hermes

使用 `main` 分支的 React Native 时，Hermes 始终从源码构建。如果你用的是稳定的 React Native 版本，可以通过在使用 CocoaPods 时把 `CI` 环境变量设为 `true`，强制 Hermes 从源码构建：`CI=true pod install`。

##### 调试符号

Hermes 的预构建工件默认不包含调试符号（dSYM）。我们计划将来为每个发布分发这些调试符号。在此之前，如果你需要 Hermes 的调试符号，就需要从源码构建 Hermes。构建目录中会随每个 Hermes framework 一起生成 `hermes.framework.dSYM`。

### 我担心这项变更会影响我

我们想强调，这本质上是一项组织层面的变更——改变的是 Hermes *在哪里*构建，以及两个仓库之间的代码*如何*同步。这项变更对用户应当完全透明。

历史上，我们会为某个特定的 React Native 版本单独切出一个 Hermes 发布（例如 [`v0.11.0 for RN0.68.x`](https://github.com/meta/hermes/releases/tag/v0.11.0)）。

有了“捆绑版 Hermes”，你改为依靠 tag 来表示切出某个特定 React Native 版本时所使用的版本。
