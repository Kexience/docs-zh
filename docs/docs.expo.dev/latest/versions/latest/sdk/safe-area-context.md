---
source_url: https://docs.expo.dev/versions/latest/sdk/safe-area-context
source_hash: sha256:b8a2272801ae824329a139cfdd2c2bc61232628e72466f7aa5e60800304a9e8f
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# react-native-safe-area-context

一个提供灵活 API 以访问设备安全区域内边距信息的库。

Android、iOS、tvOS、Web，已包含在 Expo Go 中

推荐版本：~5.11.1

`react-native-safe-area-context` 提供灵活的 API，用于访问设备安全区域内边距信息。这让你可以围绕刘海、状态栏、主屏幕指示条以及其他类似的设备和操作系统界面元素来合理放置内容。它还提供 `SafeAreaView` 组件，你可以用它替代 `View`，自动为视图添加内边距以避开安全区域。

## 安装

```sh
# npm
npx expo install react-native-safe-area-context

# yarn
yarn expo install react-native-safe-area-context

# pnpm
pnpm expo install react-native-safe-area-context

# bun
bun expo install react-native-safe-area-context
```

如果你要在[现有 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。然后按该库 README 或文档中提供的[安装说明](https://rnsac.appandflow.com/docs/)操作。

## API

```js
import {
  SafeAreaView,
  SafeAreaProvider,
  SafeAreaInsetsContext,
  useSafeAreaInsets,
} from 'react-native-safe-area-context';
```

## 组件

### `SafeAreaView`

`SafeAreaView` 是一个普通的 `View` 组件，只是把安全区域的各边作为内边距应用上去。

如果你自己给视图设置了内边距，它会与安全区域的内边距相加。

> 在 web 上，Expo Router 的行为和 provider 设置见 [Context](./safe-area-context.md#context) 一节。

```jsx
import { SafeAreaView } from 'react-native-safe-area-context';

function SomeComponent() {
  return (
    <SafeAreaView>
      <View />
    </SafeAreaView>
  );
}
```

SafeAreaView 属性

### `edges`

可选 • 类型：[`Edge[]`](https://docs.expo.dev/versions/latest/sdk/safe-area-context.md#edge) • 默认值：`["top", "right", "bottom", "left"]`

  

设置要应用安全区域内边距的各边。

### `emulateUnlessSupported`

可选 • 类型：`boolean` • 默认值：`true`

  

在 iOS 10 及更高版本上，用状态栏高度和主屏幕指示条尺寸来模拟安全区域。

## Hook

### `useSafeAreaInsets()`

此 Hook 让你直接访问安全区域内边距。这是更高级的用例，在旋转设备时性能可能不如 `SafeAreaView`。

示例

```jsx
import { useSafeAreaInsets } from 'react-native-safe-area-context';

function HookComponent() {
  const insets = useSafeAreaInsets();

  return <View style={{ paddingTop: insets.top }} />;
}
```

返回：`EdgeInsets`

## 类型

### `Edge`

可能各边的字符串联合类型。

可接受的值为：`'top'`、`'right'`、`'bottom'`、`'left'`。

### `EdgeInsets`

表示 hook 的返回值。

EdgeInsets 属性

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| `bottom` | `number` | 底部内边距的值。 |
| `left` | `number` | 左侧内边距的值。 |
| `right` | `number` | 右侧内边距的值。 |
| `top` | `number` | 顶部内边距的值。 |

## 指南

### Context

Expo Router 会自动设置安全区域上下文。在 web 上，使用 Expo Router 的 provider 时，`useSafeAreaInsets()` 和 `useSafeAreaFrame()` 返回零值，`SafeAreaView` 不会添加安全区域间距。这适用于所有 web 渲染模式。Android 和 iOS 的行为不变。

在 web 上请使用 [CSS 实现安全区域间距](../../../develop/user-interface/safe-areas.md#usage-with-web)。

不使用 Expo Router 时，如果要用该库的组件或 hook，请在应用根组件中添加 `SafeAreaProvider`。该 provider 支持 web 上的测量，但在 web 上仍推荐用 CSS 处理间距。

> 你可能还需要在其他位置添加它，包括使用 `react-native-screen` 时各路由的任何模态框的根部。

```jsx
import { SafeAreaProvider } from 'react-native-safe-area-context';

function App() {
  return <SafeAreaProvider>...</SafeAreaProvider>;
}
```

然后，你就可以用 [`useSafeAreaInsets()`](./safe-area-context.md#usesafeareainsets) hook 以及 consumer API 访问内边距数据：

```jsx
import { SafeAreaInsetsContext } from 'react-native-safe-area-context';

function Component() {
  return (
    <SafeAreaInsetsContext.Consumer>
      {insets => <View style={{ paddingTop: insets.top }} />}
    </SafeAreaInsetsContext.Consumer>
  );
}
```

### 优化

如果可能，请使用 `SafeAreaView`。它是原生实现的，所以旋转设备时不会有异步桥接带来的延迟。

要加快首次渲染，你可以从此包导入 `initialWindowMetrics`，并如下所示把它设为 provider 的 `initialMetrics` 属性。如果你的 provider 会重新挂载，或者你在使用 `react-native-navigation`，则不能这样做。

```jsx
import { SafeAreaProvider, initialWindowMetrics } from 'react-native-safe-area-context';

function App() {
  return <SafeAreaProvider initialMetrics={initialWindowMetrics}>...</SafeAreaProvider>;
}
```

### Web SSR

对于服务端渲染（SSR），请遵循 [web 样式表配置与水合指引](../../../develop/user-interface/safe-areas.md#usage-with-web)。

### 平台特定的安全区域间距

#### Android 和 iOS

原生安全区域间距请使用 `SafeAreaView` 或 `useSafeAreaInsets()` hook。该 hook 提供的内边距值可以应用到视图上：

```jsx App.js
import { useSafeAreaInsets } from 'react-native-safe-area-context';

function App() {
  const insets = useSafeAreaInsets();
  return (
    <View
      style={{
        paddingTop: insets.top,
        paddingLeft: insets.left,
        paddingBottom: insets.bottom,
        paddingRight: insets.right,
      }}
    />
  );
}
```

#### Web

web 安全区域间距请使用 CSS 环境变量，对于同时面向 Android 和 iOS 的应用也一样。参见 [CSS 示例](../../../develop/user-interface/safe-areas.md#usage-with-web)。
