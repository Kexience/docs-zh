---
source_url: https://reactnative.dev/docs/react-native-devtools
source_hash: sha256:fa472761a52355660083bd72717696d39224576da994755965198815d03c15fb
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# React Native DevTools

React Native DevTools 是我们为 React Native 提供的现代调试体验。它从零开始专门构建，目标是比以往的调试方式从根本上更加集成、正确和可靠。

![React Native DevTools 打开到“Welcome”面板](https://reactnative.dev/docs/assets/debugging-rndt-welcome-083.jpg)

React Native DevTools 旨在调试 React 应用相关的问题，而不是取代原生工具。如果你想检查 React Native 底层的平台层（例如在开发原生模块时），请使用 Android Studio 和 Xcode 中提供的调试工具（参见[调试原生代码](./debugging-native-code.md)）。

## 核心功能

React Native DevTools 基于 Chrome DevTools 前端。如果你有 Web 开发背景，它的功能应该会让你感到熟悉。作为起点，我们建议浏览 [Chrome DevTools 文档](https://developer.chrome.com/docs/devtools)，其中包含完整指南以及视频资源。

### 控制台

![React Native DevTools 的 Sources 视图中显示了一系列日志，旁边是一台设备](https://reactnative.dev/docs/assets/debugging-rndt-console.jpg)

Console 面板让你可以查看和过滤消息、执行 JavaScript、检查对象属性等等。

[Console 功能参考 | Chrome DevTools](https://developer.chrome.com/docs/devtools/console/reference)

#### 实用技巧

- 如果你的应用有大量日志，请使用过滤框或更改显示的日志级别。
- 使用[实时表达式（Live Expressions）](https://developer.chrome.com/docs/devtools/console/live-expressions)随时间观察值的变化。
- 使用[保留日志（Preserve Logs）](https://developer.chrome.com/docs/devtools/console/reference#persist)让消息在重新加载后依然保留。
- 使用 `Ctrl` + `L` 清空控制台视图。

### 源码与断点

![React Native DevTools 的 Sources 视图中一个暂停的断点，旁边是一台设备](https://reactnative.dev/docs/assets/debugging-rndt-sources-paused-with-device.jpg)

Sources 面板让你可以查看应用中的源文件并注册断点。使用断点定义应用应暂停的代码行——这样你就能检查程序的实时状态，并逐步执行代码。

[用断点暂停你的代码 | Chrome DevTools](https://developer.chrome.com/docs/devtools/javascript/breakpoints)

:::tip

#### 迷你指南

断点是你调试工具箱中的基础工具！

1. 使用侧边栏或 `Cmd ⌘`+`P` / `Ctrl`+`P` 导航到某个源文件。
2. 点击代码行旁边行号列即可添加断点。
3. 暂停时使用右上角的导航控件[逐步执行代码](https://developer.chrome.com/docs/devtools/javascript/reference#stepping)。

:::

#### 实用技巧

- 当应用暂停时，会出现一个“Paused in Debugger”浮层。点按它可以继续运行。
- 停在断点时要留意右侧面板，它让你可以检查当前作用域和调用栈，并设置监视表达式。
- 在文本编辑器中使用 `debugger;` 语句可以快速设置断点。它会通过 Fast Refresh 立即传到设备。
- 断点有多种类型！例如[条件断点和日志点](https://developer.chrome.com/docs/devtools/javascript/breakpoints#overview)。

### 网络（自 0.83 起）

![React Native DevTools 的 Network 面板中的一次网络请求](https://reactnative.dev/docs/assets/debugging-rndt-network.jpg)

Network 面板让你可以查看和检查应用发出的网络请求。记录的请求会提供详细的元数据，例如时间信息和收发的请求头，以及响应预览。

DevTools 打开时，网络请求会被自动记录。我们支持 Chrome 的大多数功能，但有一些例外。更多内容见下文。

#### **💡 网络事件覆盖范围、Expo 支持**

**捕获哪些网络事件？**

目前，我们会记录所有通过 `fetch()`、`XMLHttpRequest` 和 `<Image>` 发起的网络调用——对自定义网络库（例如 Expo Fetch）的支持将在之后提供。

**Expo 网络的差异**

因此，使用 Expo 的应用仍会看到“Expo Network”面板——这是 Expo 框架的独立实现，它会记录这些额外的请求来源，但功能略有减少。

- 覆盖 Expo 特有的网络事件。
- 不支持请求发起方（initiator）。
- 没有 Performance 面板集成。

我们正在与 Expo 合作，在未来的版本中把 Expo Fetch 和第三方网络库接入我们新的网络检查流水线。

**尚未实现的功能**

在发布时，这些是我们在 React Native 中尚不支持的功能：

- WebSocket 事件
- 网络响应 mock
- 模拟网络限速

#### **💡 响应预览缓冲区大小**

如果你正在检查大量响应数据，请注意响应预览会缓存在设备端缓冲区中，最大为 100MB。这意味着如果缓存过大，我们可能会逐出响应预览（但不会逐出元数据），且优先逐出最旧的请求。

#### 实用技巧

- 使用 Initiator 标签页查看网络请求在应用中发起位置的调用栈。
- 网络事件也会显示在 Performance 面板的 Network 轨道中。

### 性能（自 0.83 起）

![React Native DevTools 的 Performance 面板中的一次性能跟踪](https://reactnative.dev/docs/assets/debugging-rndt-performance.jpg)

性能跟踪让你可以在应用中录制一段性能会话，以了解你的 JavaScript 代码如何运行，以及哪些操作耗时最多。在 React Native 中，我们会把 JavaScript 执行、React Performance 轨道、网络事件以及自定义[用户计时（User Timings）](https://developer.mozilla.org/en-US/docs/Web/API/Performance_API/User_timing)显示在同一条性能时间线上。

#### 实用技巧

- 使用[标注（Annotations）](https://developer.chrome.com/docs/devtools/performance/annotations)（按住 shift 拖拽）为性能跟踪添加标签和标记——在[下载并与](https://developer.chrome.com/docs/devtools/performance/save-trace)同事分享之前很有用。标注还提供了一种以**秒**为单位快速衡量时间跨度的方式。
- 在应用中使用 [`PerformanceObserver` API](./global-PerformanceObserver.md) 在运行时观察性能事件——如果你想采集性能遥测数据，这会很有用。

#### 了解更多

- [React Performance 轨道](https://react.dev/reference/dev-tools/react-performance-tracks)
- [Performance API > 用户计时 | MDN](https://developer.mozilla.org/en-US/docs/Web/API/Performance_API/User_timing)
- [“像资深工程师一样调试 —— React Native Performance 面板” | Software Mansion](https://blog.swmansion.com/react-native-debugging-new-performance-panel-in-react-native-0-83-21ca90871f6d)

### 内存

![在 Memory 面板中检查堆快照](https://reactnative.dev/docs/assets/debugging-rndt-memory.jpg)

Memory 面板让你可以拍摄堆快照，并查看 JavaScript 代码随时间变化的内存占用。

[录制堆快照 | Chrome DevTools](https://developer.chrome.com/docs/devtools/memory-problems/heap-snapshots)

#### 实用技巧

- 使用 `Cmd ⌘`+`F` / `Ctrl`+`F` 在堆中过滤特定对象。
- 生成[内存分配时间线报告](https://developer.chrome.com/docs/devtools/memory-problems/allocation-profiler)有助于以图表形式查看随时间变化的内存占用，从而识别潜在的内存泄漏。

## React DevTools 功能

在集成的 Components、Profiler 和 Suspense 面板中，你会找到 [React DevTools](https://react.dev/learn/react-developer-tools) 浏览器扩展的全部功能。这些功能在 React Native DevTools 中可以无缝使用。

### React 组件

![使用 React Components 面板选择和定位元素](https://reactnative.dev/docs/assets/debugging-rndt-react-components.gif)

React Components 面板让你可以检查和更新已渲染的 React 组件树。

- 在 DevTools 中悬停或选择某个元素，即可在设备上高亮它。
- 要在 DevTools 中定位某个元素，点击左上角的“Select element”按钮，然后点按应用中的任意元素。

#### 实用技巧

- 组件上的 props 和 state 可以在运行时通过右侧面板查看和修改。
- 用 [React Compiler](https://react.dev/learn/react-compiler) 优化过的组件会带有“Memo ✨”徽标。

:::tip

#### 专业提示：高亮重新渲染

重新渲染可能是 React 应用性能问题的重要成因。DevTools 可以在组件重新渲染发生时高亮它们。

- 要启用，点击视图设置（`⚙︎`）图标并勾选“Highlight updates when components render”。

![“highlight updates”设置的位置，旁边是一段实时渲染浮层的录制](https://reactnative.dev/docs/assets/debugging-rndt-highlight-renders.gif)

:::

### React Profiler

![以火焰图形式呈现的性能分析结果](https://reactnative.dev/docs/assets/debugging-rndt-react-profiler.jpg)

React Profiler 面板让你可以录制性能分析，以了解组件渲染和 React 提交的耗时情况。

更多信息请参见[2018 年的原始指南](https://legacy.reactjs.org/blog/2018/09/10/introducing-the-react-profiler.html#reading-performance-data)（请注意其中部分内容可能已经过时）。

### React Suspense（自 0.90 起）

![在 React Suspense 面板中选择一个 Suspense 边界，旁边是一台设备](https://reactnative.dev/docs/assets/debugging-rndt-react-suspense.jpg)

React Suspense 面板让你可以检查应用中的 [`<Suspense>`](https://react.dev/reference/react/Suspense) 边界，并查看每个边界挂起的原因。

- 边界图会按每个边界在屏幕上的位置排列它们，下方的时线则按它们显示内容的顺序逐步展示。
- 选择某个边界即可查看是什么导致它挂起，例如某个 `React.lazy()` 组件，或用 `use()` 读取的 promise。

## 重新连接 DevTools

有时 DevTools 可能会与目标设备断开连接。这可能发生在以下情况：

- 应用被关闭。
- 应用被重新构建（安装了新的原生构建）。
- 应用在原生侧崩溃。
- 开发服务器（Metro）被退出。
- 物理设备被断开。

断开连接时，会显示一个对话框，消息为“Debugging connection was closed”。

![设备断开连接时显示的重新连接对话框](https://reactnative.dev/docs/assets/debugging-reconnect-menu.jpg)

在这里，你可以选择：

- **Dismiss**：选择关闭（`×`）图标或点击对话框外部，回到断开前最后状态的 DevTools UI。
- **Reconnect**：在解决了断开原因后，选择“Reconnect DevTools”。
