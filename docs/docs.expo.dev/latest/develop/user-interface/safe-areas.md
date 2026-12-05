---
source_url: https://docs.expo.dev/develop/user-interface/safe-areas
source_hash: sha256:48dba616cd6c83ad72611b5d6184bd9244bf6fe1fe26584151e65aa8db1d9d9a
translated_at: 2026-12-05T10:28:55+08:00
translation_version: 1
---

# 安全区域

了解如何为 Expo 项目中的屏幕组件添加安全区域。

创建安全区域可以确保应用屏幕中的内容位置正确，不会被刘海、状态栏、Home 指示条等属于设备物理硬件或由操作系统控制的界面元素遮挡。一旦内容与这些元素重叠，就会被它们盖住。

下面是一个示例：Android 上应用屏幕的内容被状态栏遮挡；iOS 上同样的内容会被圆角、刘海和状态栏遮挡。

图片：不定义安全区域时，内容可能被设备的界面元素遮挡。

## 使用 `react-native-safe-area-context` 库

[`react-native-safe-area-context`](https://github.com/AppAndFlow/react-native-safe-area-context) 提供了处理 Android 和 iOS 设备安全区域 inset 的灵活 API。它还提供 `SafeAreaView` 组件，你可以在屏幕组件中用它替代 [`<View>`](https://reactnative.dev/docs/view)，从而自动处理安全区域。

使用该库后，前面示例的结果就会改变：内容会显示在安全区域之内，如下图所示：

图片：使用 react-native-safe-area-context 后，内容被放置在安全区域内。

### 安装

如果你用[默认模板](../../get-started/create-a-project.md)创建了项目，可以跳过安装 `react-native-safe-area-context`。该库作为 Expo Router 库的 peer 依赖已被安装。否则，运行以下命令安装：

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

### 用法

你可以直接用 [`SafeAreaView`](https://rnsac.appandflow.com/docs/api/safe-area-view) 包裹屏幕组件的内容。它就是一个普通的 `<View>`，只是把安全区域的 inset 作为额外的内边距或外边距应用上去。

```tsx src/app/index.tsx
import { Text } from 'react-native';
import { SafeAreaView } from 'react-native-safe-area-context';

export default function HomeScreen() {
  return (
    <SafeAreaView style={{ flex: 1 }}>
      <Text>Content is in safe area.</Text>
    </SafeAreaView>
  );
}
```

#### 使用其他 Expo 模板、没有安装 Expo Router？

在屏幕组件中使用 `SafeAreaView` 之前，先在根组件文件（例如 **App.tsx**）中导入并加入 [`SafeAreaProvider`](https://rnsac.appandflow.com/docs/api/safe-area-provider)。

```tsx App.tsx
import { SafeAreaProvider } from 'react-native-safe-area-context';

export default function App() {
  return (
    <SafeAreaProvider>
      {/* Your app content */}
    </SafeAreaProvider>
  );
}
```

## 替代方案：`useSafeAreaInsets` hook

除了 `SafeAreaView`，你还可以在屏幕组件中使用 [`useSafeAreaInsets`](https://rnsac.appandflow.com/docs/api/use-safe-area-insets) hook。它直接提供安全区域的 inset，让你可以用此 hook 返回的 inset 为 `<View>` 的每条边设置内边距。

下面的示例使用 `useSafeAreaInsets` hook，用 `insets.top` 为 `<View>` 设置顶部内边距。

```tsx src/app/index.tsx
import { Text, View } from 'react-native';
import { useSafeAreaInsets } from 'react-native-safe-area-context';

export default function HomeScreen() {
  const insets = useSafeAreaInsets();

  return (
    <View style={{ flex: 1, paddingTop: insets.top }}>
      <Text>Content is in safe area.</Text>
    </View>
  );
}
```

该 hook 以如下对象提供这些 inset：

```ts
{
  top: number,
  right: number,
  bottom: number,
  left: number
}
```

## 补充信息

### 最小示例

下面是一个可运行的最小示例，使用 `useSafeAreaInsets` hook 为视图设置顶部内边距。

```tsx Using react-native-safe-area-context
import { Text, View } from 'react-native';
import { SafeAreaProvider, useSafeAreaInsets } from 'react-native-safe-area-context';

function HomeScreen() {
  const insets = useSafeAreaInsets();
  return (
    <View style={{ flex: 1, paddingTop: insets.top }}>
      <Text style={{ fontSize: 28 }}>Content is in safe area.</Text>
    </View>
  );
}

export default function App() {
  return (
    <SafeAreaProvider>
      <HomeScreen />
    </SafeAreaProvider>
  );
}
```

### 与 React Navigation 配合使用

默认情况下，React Navigation 支持安全区域，并把 `react-native-safe-area-context` 作为 peer 依赖。更多信息见 [React Navigation 文档](https://reactnavigation.org/docs/handling-safe-area/)。

### 在 Web 上使用

在 Web 上，请使用 CSS 的 `env(safe-area-inset-*)` 值来处理安全区域间距。浏览器在客户端渲染、服务端渲染和静态生成中都会应用这些值。CSS 安全区域间距不需要 `react-native-safe-area-context` 库。

使用 Expo Router 时，创建 **src/safe-area.css**，并在现有的[根布局](../../router/basics/navigation-layouts.md#root-layout)中导入它：

```tsx src/app/_layout.tsx
import '../safe-area.css';
```

在 [Web 专用路由](https://docs.expo.dev/router/advanced/platform-specific-modules.md)中为元素添加类名：

```tsx src/app/index.web.tsx
export default function HomeScreen() {
  return <main className="safe-area-content">Content is in the safe area.</main>;
}
```

在 **src/safe-area.css** 中为 `safe-area-content` 类定义间距：

```css src/safe-area.css
.safe-area-content {
  padding-top: env(safe-area-inset-top, 0px);
  padding-right: env(safe-area-inset-right, 0px);
  padding-bottom: env(safe-area-inset-bottom, 0px);
  padding-left: env(safe-area-inset-left, 0px);
}
```

浏览器会提供 `safe-area-inset-*` 环境变量，这些值表示从视口对应边缘到安全区域的距离，从而让内容避开刘海和圆角。`env()` 函数用于读取这些值，详见 [CSS `env()` 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/env)。

浏览器更新这一间距时不需要 React 状态更新。请保留一个对应的 **src/app/index.tsx** 路由，对 Android 和 iOS 使用 `react-native-safe-area-context`。

静态导出和服务端导出会把该样式表包含在初始 HTML 中。

在开发环境中，[异步路由](https://docs.expo.dev/router/web/async-routes.md)可能在流式内容之后才加载布局 CSS，从而导致布局抖动。要规避这一开发期的限制，可以在[根 HTML 组件](https://docs.expo.dev/router/web/static-rendering.md#root-html)的 `<head>` 中用 `<style>` 元素内联这些规则。该组件使用 **src/app/+html.tsx**；**+html.tsx** 中不支持导入 CSS。

从 SDK 58 起，Expo Router 在 Web 上关闭了自动的安全区域测量，以便在水合过程中保留流式内容。不要额外添加 `SafeAreaProvider` 来恢复这些测量——即使提供了 `initialMetrics`，它的更新也可能打断水合、丢弃尚未输出的流式内容。

hook 与组件的行为见[安全区域 context 参考](https://docs.expo.dev/versions/latest/sdk/safe-area-context.md#context)。CSS 值不会改变这些 hook 返回的数字。

不使用 Expo Router 时，该库的 provider 仍支持 Web 测量。如果你使用它的组件或 hook，请按[用法](./safe-areas.md#usage)一节所述配置 `SafeAreaProvider`。在 Web 上，CSS 仍是处理间距的推荐做法。
