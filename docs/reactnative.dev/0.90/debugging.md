---
source_url: https://reactnative.dev/docs/debugging
source_hash: sha256:fb2448c9cd141e3282a5a14a97ed7c4a03da6d803e022960ee7259073556db38
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 调试基础

:::note
调试功能，例如开发者菜单、LogBox 和 React Native DevTools，在 release（生产）构建中会被禁用。
:::

## 打开开发者菜单

React Native 提供了一个应用内开发者菜单，可访问各种调试功能。你可以摇一摇设备，或使用键盘快捷键打开开发者菜单：

- iOS 模拟器：`Ctrl` + `Cmd ⌘` + `Z`（或 Device > Shake）
- Android 模拟器：`Cmd ⌘` + `M`（macOS）或 `Ctrl` + `M`（Windows 和 Linux）

另一种方式（Android）：`adb shell input keyevent 82`。

![React Native 开发者菜单](https://reactnative.dev/docs/assets/debugging-dev-menu-083.jpg)

## 打开 DevTools

[React Native DevTools](./react-native-devtools.md) 是我们为 React Native 内置的调试器。它让你可以像在 Web 浏览器里一样，检视并理解 JavaScript 代码是如何运行的。

要打开 DevTools，可以：

- 在开发者菜单中选择 "Open DevTools"。
- 在 CLI 中按 `j`。

![React Native DevTools 打开到 "Welcome" 面板](https://reactnative.dev/docs/assets/debugging-rndt-welcome-083.jpg)

首次启动时，DevTools 会打开欢迎面板，并附带一个打开的控制台抽屉，你可以在其中查看日志并与 JavaScript 运行时交互。从窗口顶部可以切换到其他面板，包括集成的 React 组件检查器和性能分析器（Profiler）。

更多内容见我们的 [React Native DevTools 指南](./react-native-devtools.md)。

## LogBox

LogBox 是一个应用内工具，当应用记录警告或错误时会显示出来。

![LogBox 警告和展开的 LogBox 语法错误](https://reactnative.dev/docs/assets/debugging-logbox-076.jpg)

### 致命错误

当发生无法恢复的错误（例如 JavaScript 语法错误）时，LogBox 会打开并显示错误位置。在这种状态下，由于代码无法执行，LogBox 无法关闭。语法错误修复后——无论通过 Fast Refresh 还是手动重载——LogBox 会自动关闭。

### 控制台错误与警告

控制台错误与警告会以带红色或黄色徽标的屏上通知显示。

- **错误**会显示通知数量。点按通知可以查看展开视图，并翻页浏览其他日志。
- **警告**会显示不带详情的通知横幅，提示你打开 React Native DevTools。

当 React Native DevTools 打开时，除致命错误外的所有错误都不会再显示到 LogBox。我们建议把 React Native DevTools 中的 Console 面板作为判断依据，因为 LogBox 有多种选项可以隐藏或调整某些日志的级别。

#### 💡 忽略日志

LogBox 可以通过 `LogBox` API 配置。

```js
import {LogBox} from 'react-native';
```

#### 忽略所有日志

可以用 `LogBox.ignoreAllLogs()` 关闭 LogBox 通知。在产品演示等场景下这很有用。

```js
LogBox.ignoreAllLogs();
```

#### 忽略特定日志

可以通过 `LogBox.ignoreLogs()` 针对单条日志关闭通知。对于吵人的警告，或者无法修复的警告（例如来自第三方依赖的），这很有用。

```js
LogBox.ignoreLogs([
  // Exact message
  'Warning: componentWillReceiveProps has been renamed',

  // Substring or regex match
  /GraphQL error: .*/,
]);
```

:::note

LogBox 会把 React 的某些错误当作警告处理，这意味着它们不会以应用内错误通知的形式显示。高级用户可以通过 [`LogBoxData.setWarningFilter()`](https://github.com/react/react-native/blob/d334f4d77eea538dff87fdcf2ebc090246cfdbb0/packages/react-native/Libraries/LogBox/Data/LogBoxData.js#L338) 自定义 LogBox 的警告过滤器来改变这一行为。

:::

## 性能监视器

在 Android 和 iOS 上，开发期间可以在开发者菜单中选择 **"Perf Monitor"** 来开启应用内性能浮层。这一功能的更多内容见[这里](./performance.md)。

![iOS 与 Android 上的性能监视器浮层](https://reactnative.dev/docs/assets/debugging-performance-monitor.jpg)

:::info
性能监视器运行在应用内，只作为参考。要获得准确的性能测量，我们建议使用 Android Studio 和 Xcode 下的原生工具进行调查。
:::
