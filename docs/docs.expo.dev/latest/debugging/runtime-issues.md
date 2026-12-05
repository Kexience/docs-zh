---
source_url: https://docs.expo.dev/debugging/runtime-issues
source_hash: sha256:260ae57d31b6d541a6b4789a77a30d442743a33dae5a5eb4868b442098a73501
translated_at: 2026-12-05T10:28:55+08:00
translation_version: 1
---

# 调试运行时问题

了解可用于调试 Expo 项目的各种技巧。

无论你是在本地开发应用、发给部分 beta 测试者，还是把应用正式发布到应用商店，你总会遇到需要调试的问题。把错误分成两类会很有帮助：

-   你在开发阶段遇到的错误
-   你（或你的用户）在生产环境中遇到的错误

下面我们逐一看处理上述每种情况时的推荐做法。

> 已经熟悉 React Native 调试？请参阅[调试工具](./tools.md)，了解 React Native DevTools 和内置 profiler 等 Expo 专用工具。

## 开发阶段的错误

这些是你开发应用时常见的错误，调试起来并不总是直截了当。通常用 [Expo CLI](https://docs.expo.dev/more/expo-cli.md) 运行应用就足以调试。

调试这些问题的一种方式是查看[堆栈跟踪](./errors-and-warnings.md#stack-traces)。不过在有些场景下，只看堆栈跟踪还不够，因为跟踪到的错误信息可能相当晦涩。对于这类错误，请按以下步骤操作：

-   在 Google 和 [Stack Overflow](https://stackoverflow.com/questions) 上搜索该错误信息，很可能你不是第一个遇到的人。
-   **隔离出抛出错误的代码**。这一步对于修复难以理解的错误*至关重要*。具体做法：
    -   回退到可正常工作的代码版本，甚至可以是完全空白的 `npx create-expo-app` 项目。
    -   把最近的改动一点一点地加回去，直到它出问题。
    -   如果你每次加入的“部分”比较复杂，可以考虑简化它。例如，如果你使用了 Redux 之类的状态管理库，可以尝试完全把它去掉，看看问题是否出在状态管理上（这在 React 应用中很常见）。
    -   这样可以缩小错误的可能来源，也为你上网查找遇到同样问题的人提供更多线索。
-   用断点（或 `console.log`）确认某段代码确实被执行，或某个变量的值符合预期。用 `console.log` 调试不算最佳实践，但它快速、简单，而且常常能给出一些很有启发性的信息。

尽可能简化代码以定位错误来源，是调试应用的好办法，而且会越来越容易。这也是为什么许多开源仓库要求你在提 issue 时提供[最小可复现示例](https://stackoverflow.com/help/minimal-reproducible-example)——它能确保你已经隔离问题并精确定位了出错位置。如果你的应用太大太复杂、无法这样做，可以试着把你要添加的功能抽到一个空白的 `npx create-expo-app` 项目里，再从那里入手。

### 原生调试

你可以在本地生成源码并基于该源码构建，从而用 Android Studio 和 Xcode 做完整的原生调试。

#### Android Studio

运行以下命令为项目生成原生代码：

```sh
# npm
npx expo prebuild -p android

# yarn
yarn expo prebuild -p android

# pnpm
pnpm expo prebuild -p android

# bun
bun expo prebuild -p android
```

这会在项目根目录添加一个 **android** 目录。

运行以下命令在 Android Studio 中打开项目：

```sh
open -a "/Applications/Android Studio.app" ./android
```

在 Android Studio 中构建应用并连接调试器。更多信息见 [Google 的文档](https://developer.android.com/studio/debug#startdebug)。

> 这一过程结束后你可以删除 **android** 目录。这样能确保项目仍由 Expo CLI 管理。保留该目录并在 `npx expo prebuild` 之外手动修改它，意味着你需要自己手动升级和配置原生库。

#### Xcode

> 仅适用于 macOS 用户，并且需要安装 Xcode。

运行以下命令为项目生成原生代码：

```sh
# npm
npx expo prebuild -p ios

# yarn
yarn expo prebuild -p ios

# pnpm
pnpm expo prebuild -p ios

# bun
bun expo prebuild -p ios
```

这会在项目根目录添加一个 **ios** 目录。

运行以下命令在 Xcode 中打开项目，它会直接在 Xcode 中打开项目 **ios** 目录下的 `.xcworkspace` 文件（这是一个快捷方式）。

```sh
xed ios
```

按 Cmd ⌘ + R 或点击 Xcode 左上角的播放按钮构建应用。

现在你就可以使用[**底层调试器（LLDB）**](https://developer.apple.com/library/archive/documentation/IDEs/Conceptual/gdb_to_lldb_transition_guide/document/Introduction.html) 以及其他所有 [Xcode 调试工具](https://developer.apple.com/documentation/metal/debugging_tools)来检查原生运行时。

> 这一过程结束后你可以删除 **ios** 目录或把它加入 gitignore。这样能确保项目仍由 Expo CLI 管理。保留该目录并在 `npx expo prebuild` 之外手动修改它，意味着你需要自己手动升级和配置原生库。

## 查看原生日志

当应用崩溃或行为异常时，JavaScript 的错误输出并不总能说明全部情况。来自 Android 和 iOS 的原生日志可以揭示崩溃原因、原生模块错误，以及不会出现在 Metro bundler 或 React Native DevTools 中的系统级警告。

[如何使用 ADB Logcat 与 macOS Console 调试](https://www.youtube.com/watch?v=LvCci4Bwmpc) — 本教程介绍如何使用 ADB Logcat 和 macOS Console 等原生设备日志功能来找出代码中的 bug 并快速修复。

### Android：adb logcat

连接 Android 设备（或使用模拟器），运行以下命令：

```sh
adb logcat
```

Android Debug Bridge（`adb`）程序是 Android SDK 的一部分，可以让你查看流式日志。如果不想安装 Android SDK，另一个选择是在 Chrome 中使用 [WebADB](https://webadb.com/)。

### iOS：Console 应用

你可以用 Mac 上的 **Console**（控制台）应用读取已连接的 iOS 设备或正在运行的 iOS Simulator 的日志。按以下步骤打开 Console 应用：

从 **Applications** > **Utilities** 打开 **Console** 应用。

在侧栏的 **Devices** 下选择已连接的设备或模拟器。

图片：macOS 上 Console 应用，在 Devices 下选中了某个 iOS Simulator。

点击 **Start streaming** 读取设备或模拟器的日志。

## 生产环境的错误

生产应用中的错误或 bug 往往更难解决，主要因为你对错误所处的上下文掌握得更少（也就是：在哪里、如何、为什么会发生这个错误？）。

**处理生产错误最好的第一步是在本地复现它。** 一旦在本地复现，你就可以按[开发阶段的调试流程](./runtime-issues.md#development-errors)隔离并解决根因。

### 生产应用正在崩溃

生产应用崩溃时，可用的信息比开发环境少得多。先尝试在本地复现崩溃，然后按以下步骤逐步缩小原因：

-   **检查平台专属的崩溃报告。**
    -   对于 Google Play 商店上的 Android 应用，见 [Google Play Console](https://play.google.com/console/about/)的崩溃部分。
    -   对于 TestFlight 或 App Store 上的 iOS 应用，使用 Xcode 中的 [Crashes Organizer](https://developer.apple.com/news/?id=nra79npr)。另见 Apple 的[使用崩溃报告与设备日志诊断问题](https://developer.apple.com/documentation/xcode/diagnosing-issues-using-crash-reports-and-device-logs)指南。
-   **使用原生日志工具。** 连接一台能复现崩溃的设备，用 [`adb logcat` 或 Console 应用](./runtime-issues.md#viewing-native-logs)捕获原生日志输出。当 JavaScript 错误边界捕获不到问题时，原生日志往往能揭示根因。
-   **在本地试生产模式。** 在本地以**生产模式**运行应用会显示出平时不会抛出的错误。做法是运行 `npx expo start --no-dev --minify`。`--no-dev` 标志告诉服务器以生产模式运行，`--minify` 用于按生产 JavaScript bundle 的方式压缩代码。
-   **检查你的崩溃上报面板。** 如果你使用 [Sentry](https://docs.expo.dev/guides/using-sentry.md)、[BugSnag](https://docs.expo.dev/guides/using-bugsnag.md) 或类似服务，先在那些服务里查崩溃。这些服务提供堆栈跟踪、设备信息和复现上下文。

### 应用在特定（较旧）设备上崩溃

这可能说明存在性能问题。你很可能需要用 profiler 运行应用，才能更好地了解哪些进程把应用拖垮了，[React Native 在这方面提供了很好的文档](https://reactnative.dev/docs/profiling)。我们也推荐使用 [React Native DevTools](./tools.md#debugging-with-react-native-devtools) 及其内置的 [profiler](./tools.md#profiling-javascript-performance)，它可以非常轻松地找出应用中的 JavaScript 性能瓶颈。

### 使用错误上报服务

在生产应用中接入崩溃与 bug 上报服务有几项好处，例如：

-   实时了解生产部署情况，并获得可用于复现崩溃与 bug 的信息。
-   建立告警系统，在出现致命 JavaScript 错误或你配置的任何其他事件时收到通知。
-   通过 Web 面板查看异常的详细信息，例如堆栈跟踪、设备信息等。

使用 Expo 时，你可以接入 [Sentry](https://docs.expo.dev/guides/using-sentry.md) 或 [BugSnag](https://docs.expo.dev/guides/using-bugsnag.md) 之类的上报服务，实时获得更多洞察。

## 卡住了？

Expo 社区以及 React 与 React Native 社区都是遇到困难时极好的求助资源。很可能已经有人遇到了和你一样的错误，因此务必阅读文档，并在[论坛](https://chat.expo.dev/)、[GitHub issues](https://github.com/expo/expo/issues/) 和 [Stack Overflow](https://stackoverflow.com/) 上搜索。
