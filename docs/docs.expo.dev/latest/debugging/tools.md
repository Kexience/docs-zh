---
source_url: https://docs.expo.dev/debugging/tools
source_hash: sha256:089dccc06270073068183c330ab53cf2b42d77b3e4cef981c5cece125665fc30
translated_at: 2026-12-05T10:28:55+08:00
translation_version: 1
---

# 调试与性能分析工具

了解在运行时检查 Expo 项目的各种可用工具。

React Native 同时包含 JavaScript 代码和原生代码。调试时，区分这两者非常重要：如果错误是从 JavaScript 代码里抛出的，用原生代码的调试工具可能找不到它。本页列出一些能帮助你调试 Expo 项目的工具。

## 开发者菜单

**开发者菜单**提供了实用的调试功能。它内建于 dev client 和 Expo Go 中。如果你使用模拟器，或通过 USB 连接了设备，可以在 Expo CLI 启动开发服务器的终端中按 M 打开该菜单。

#### 打开开发者菜单的其他方式

-   Android 设备（未接 USB）：竖直摇动设备。
    
-   Android Emulator 或设备（接了 USB）：
    
    -   按 Cmd ⌘ + M 或 Ctrl + M。
    -   在终端里运行以下命令模拟按下菜单键：
        
        ```sh
        adb shell input keyevent 82
        ```
        
-   iOS 设备（未接 USB）：
    
    -   摇动设备。
    -   用三根手指触摸屏幕。
-   iOS Simulator 或设备（接了 USB）：
    
    -   按 Ctrl + Cmd ⌘ + Z 或 Cmd ⌘ + D

开发者菜单打开后，效果如下：

图片：Expo Go 的开发者菜单，展示可用的菜单项。

开发者菜单提供以下选项：

-   **Copy link**：复制应用的开发服务器地址。
-   **Reload**：重新加载应用。因为默认启用了 Fast Refresh，通常不需要。
-   **Go Home**：退出应用并回到 dev client 或 Expo Go 应用的主屏幕。
-   **Toggle performance monitor**：查看应用的性能信息。
-   **Toggle element inspector**：启用或禁用元素检查器浮层。
-   **Open DevTools**（原名 **Open JS debugger**）：打开 React Native DevTools，使用 Hermes 的应用可以访问 Console、Sources、Network（**仅 Expo**）、Memory、Components 和 Profiler 标签页。更多信息见[使用 React Native DevTools 调试](./tools.md#debugging-with-react-native-devtools)一节。
-   **Fast Refresh**：切换是否在用文本编辑器修改项目文件时自动刷新 JS bundle。

下面我们详细看看其中几个选项。

### Toggle performance monitor

打开一个小浮层，提供以下应用性能信息：

-   项目的 RAM 使用量。
-   JavaScript 堆（这是了解应用是否存在内存泄漏的简便方式）。
-   两个 View 计数：上面表示屏幕的 view 数量，下面表示组件的 view 数量。
-   UI 线程与 JS 线程的每秒帧数。UI 线程用于原生的 Android 或 iOS UI 渲染；JS 线程运行你的大部分逻辑，包括 API 调用、触摸事件等。

### Toggle element inspector

打开元素检查器浮层：

图片：元素检查器浮层，检查某个元素后显示其详细信息。

该浮层具备以下能力：

-   Inspect：检查元素
-   Perf：显示性能浮层
-   Network：显示网络详情
-   Touchables：高亮可触摸元素

### 启动时保持开发者菜单关闭

对于 SDK 58 及以上的自动化或智能体驱动的运行，可以让开发者菜单不出现。运行以下命令，以菜单关闭、工具按钮隐藏、跳过引导的方式启动：

```sh
EXPO_NO_DEV_MENU=1 npx expo start
```

下次启动时不带该变量，菜单和工具按钮就会恢复，引导仍保持已关闭状态。各个查询参数的含义见[深度链接到更新的 URL](https://docs.expo.dev/develop/development-builds/development-workflows.md#deep-linking-to-an-updates-url)。

## 使用 React Native DevTools 调试

> **从 React Native 0.76 起**，React Native DevTools 已取代 Chrome DevTools。

**React Native DevTools** 是面向 Expo 和 React Native 应用的现代调试工具。它让你可以访问 [Console](./tools.md#interacting-with-the-console)、[Sources](./tools.md#pausing-on-breakpoints)、[Network](./tools.md#inspecting-network-requests-expo-only)（**仅 Expo**）和 [Memory](./tools.md#inspecting-memory) 标签页，从而深入了解应用的 JavaScript 代码。它还**内置支持 React DevTools**，例如 [Components](./tools.md#inspecting-components) 和 [Profiler](./tools.md#profiling-javascript-performance) 标签页。所有这些检查器都可以通过 [dev client](https://docs.expo.dev/more/glossary-of-terms.md#dev-clients) 或 Expo Go 使用。

你可以在任何使用 [Hermes](https://docs.expo.dev/guides/using-hermes.md) 的应用上使用 React Native DevTools。**要打开它，请启动应用，并在启动 Expo 的终端中按 J**。打开后效果如下：

图片：React Native DevTools 显示 Sources 标签页下的某个文件。

### 在断点处暂停

你可以让应用暂停在代码的特定位置。做法是在 Sources 标签页中点击行号设置断点，或在代码中加入 `debugger` 语句。

一旦应用执行到带断点的代码，就会完全暂停。这让你可以检查该作用域中的所有变量和函数。你也可以在 [Console](./tools.md#interacting-with-the-console) 标签页中把代码作为应用的一部分执行。

图片：React Native DevTools 显示 Sources 标签页下的某个文件。

### 在异常处暂停

如果应用抛出意料之外的错误，往往很难找到错误来源。你可以用 React Native DevTools 让应用在抛出错误的那一刻暂停，检查堆栈跟踪和变量。

图片：在 Sources 标签页右侧面板启用 Pause on exceptions。

> 有些错误可能被应用中的其他组件（例如 Expo Router）捕获。这种情况下，你可以打开 **Pause on caught exceptions**，这样即便错误被正确捕获，也能检查任何被抛出的错误。

### 与控制台交互

**Console** 标签页提供一个与应用直接连接的交互式终端。你可以在其中编写任何 JavaScript 来执行代码片段，就像它是应用的一部分。默认情况下代码在全局作用域中执行；但使用 [Sources](./tools.md#pausing-on-breakpoints) 标签页的断点时，它会在所到达断点的作用域中执行。这样你就能在应用各处调用方法、访问变量。

图片：结合断点使用控制台来检查变量并调用应用中的代码。

### 检查网络请求（仅 Expo）

> 只有在安装了 [`expo-dev-client`](https://docs.expo.dev/versions/latest/sdk/dev-client.md) 或使用 Expo Go 时，React Native DevTools 的 Network 标签页才可用。

**Network** 标签页让你深入了解应用发出的网络请求。点击每个请求即可检查它及其响应，包括 `fetch` 请求、外部加载的媒体，某些情况下甚至包括原生模块发出的请求。

图片：深入了解应用发出的网络请求。

> 其他检查网络请求的方式见[检查网络流量](./tools.md#inspecting-network-traffic)。

### 检查内存

**Memory** 标签页让你检查内存使用情况，并对应用 JavaScript 代码做堆快照。

图片：检查应用 JavaScript 代码的内存使用。

### 检查组件

**Components** 标签页让你检查应用中的 React 组件。在 React Native DevTools 中悬停某个组件，即可查看其 props 和样式。这是调试应用 UI、理解组件结构的好办法。

图片：在 React Native DevTools 中检查某个组件。

### 分析 JavaScript 性能

> Profile 尚未用 sourcemap 符号化，[且只能在调试构建中使用](https://github.com/facebook/hermes/issues/760)。这些限制会在后续版本中解决。

**Profiler** 标签页让你录制并分析应用 JavaScript 的性能：开始录制、与应用交互、停止录制，然后分析 profile。

图片：React Native DevTools 的 Profiler 标签页，展示应用 JavaScript 性能洞察。

> 要分析原生运行时，请使用 Android Studio 或 Xcode 中附带的工具。

### Rozenite

[**Rozenite**](https://www.rozenite.dev/) 是一个 React Native DevTools 插件框架。它让你可以安装即插即用的集成，这些集成会被自动发现，并以面板形式出现在 React Native DevTools 中。你也可以[编写自己的 Rozenite 插件](https://www.rozenite.dev/docs/plugin-development/plugin-development)，与自定义或第三方工具集成。

## 使用 VS Code 调试

> VS Code 调试器集成处于 [alpha](https://docs.expo.dev/more/release-statuses.md#alpha) 阶段。想要最稳定的调试体验，请[使用 React Native DevTools](./tools.md#debugging-with-react-native-devtools)。

VS Code 是流行的代码编辑器，内置调试器。该调试器使用与 React Native DevTools 相同的系统——inspector 协议。

你可以配合 [Expo Tools](https://github.com/expo/vscode-expo#readme) VS Code 扩展使用该调试器。它让你可以设置断点、检查变量，并通过调试控制台执行代码。

图片：边写代码边调试。

开始调试：

-   连接你的应用
-   打开 VS Code 命令面板（视你的系统而定，是 Ctrl + Shift + P 或 Cmd ⌘ + Shift + P）
-   运行 **Expo: Debug ...** VS Code 命令。

这会把 VS Code 附加到你正在运行的应用上。

另外，如果你想在 VS Code 中获得功能完备的 IDE 环境，可以看看 [Radon IDE](https://ide.swmansion.com/) 扩展（付费，提供 30 天免费试用）。它把编辑器变成专为 React Native 和 Expo 项目设计的环境，内置高级调试、网络检查器、路由器集成等工具。

图片：使用 Radon IDE 调试代码。

## React Native Debugger

> React Native Debugger 需要远程 JS 调试，而该功能自 [React Native 0.73](https://reactnative.dev/docs/other-debugging-methods#remote-javascript-debugging-deprecated) 起已被废弃。

React Native Debugger 是一个独立应用，封装了 React DevTools、Redux DevTools 和 React Native DevTools。可惜它依赖[已废弃的远程 JS 调试流程](https://github.com/jhen0409/react-native-debugger/discussions/774)，且与 Hermes 不兼容。

如果你使用 Expo **SDK 50 或更高版本**，可以使用 React Native Debugger 的对应替代品 [Expo 开发者工具插件](https://docs.expo.dev/debugging/devtools-plugins.md)：

-   [React Native DevTools](./tools.md#debugging-with-react-native-devtools)
-   [Redux DevTools](https://docs.expo.dev/debugging/devtools-plugins.md#redux)

如果你使用 Expo SDK 49 及更早版本，可以使用 React Native Debugger。本节提供快速上手指南，深入内容见其[文档](https://github.com/jhen0409/react-native-debugger#documentation)。

你可以通过[发布页](https://github.com/jhen0409/react-native-debugger/releases)安装，或者在 macOS 上运行：

```sh
brew install react-native-debugger
```

### 启动

启动 React Native Debugger 后，需要把端口（快捷键：macOS 上是 Cmd ⌘ + T，Linux/Windows 上是 Ctrl + T）设为 `8081`。然后用 `npx expo start` 运行项目，并在开发者菜单里选择 `Debug remote JS`。调试器应会自动连接。

在调试器控制台中，你可以看到元素树，以及所选元素的 props、state 和子元素。右侧还有 Chrome 控制台，在控制台里输入 `$r` 就能看到所选元素的详细信息。

在 React Native Debugger 中任意位置右键，会看到一些便捷快捷项：重新加载 JS、启用/禁用元素检查器、网络检查器，以及记录和清空 `AsyncStorage` 内容。

### 检查网络流量

用 React Native Debugger 调试网络请求很容易：在任意位置右键并选择 `Enable Network Inspect`。这会启用 Network 标签页，让你检查 `fetch` 和 `XMLHttpRequest` 的请求。

不过它存在[一些限制](https://github.com/jhen0409/react-native-debugger/blob/master/docs/network-inspect-of-chrome-devtools.md#limitations)，所以还有一些替代方案，它们都需要使用代理：

-   [Charles Proxy](https://www.charlesproxy.com/documentation/configuration/browser-and-system-configuration/)（约 50 美元，我们首选的工具）
-   [Proxyman](https://proxyman.io)（有免费版，付费版 49 至 59 美元）
-   [mitmproxy](https://medium.com/@rotxed/how-to-debug-http-s-traffic-on-android-7fbe5d2a34#.hnhanhyoz)
-   [Fiddler](https://www.telerik.com/fiddler)

## 调试生产应用

现实中，应用常常带着 bug 发布。接入崩溃与 bug 上报系统能帮助你实时了解生产应用的情况。更多细节见[使用错误上报服务](./runtime-issues.md#using-error-reporting-services)。
