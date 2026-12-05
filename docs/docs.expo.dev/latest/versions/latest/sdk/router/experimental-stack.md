---
source_url: https://docs.expo.dev/versions/latest/sdk/router/experimental-stack
source_hash: sha256:9fe177c9f2ed9f51154d410c42e995a9975173a3964916ae4b7c19a8bc06b78f
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Router 实验性 Stack

Stack 的可选替代版本，构建在 react-native-screens 实验性 gamma stack 之上。仅供测试使用。

Android、iOS

推荐版本：~58.0.34

> `ExperimentalStack` 是一个 [alpha](https://docs.expo.dev/more/release-statuses.md#alpha) API，在 **Expo SDK 56** 及更高版本中可用。它仅供测试——在可用于生产环境之前，其 API 和功能集可能会发生变化。

`ExperimentalStack` 是 [`Stack`](./stack.md) 的同类替代品，由新的 `react-native-screens/experimental` stack 驱动。它按 navigator 逐个选择启用：在你想要迁移的那个特定布局中把 `<Stack />` 替换为 `<ExperimentalStack />`，其他所有地方继续使用 `<Stack />`。

我们提前分享它，以便你在自己的应用中试用并告诉我们缺少什么。受支持的选项面有意保持很窄，未来会逐步扩展。

> 关于这个面向原生与 Web 应用的基于文件的路由库的更多信息，请参阅 [Expo Router](../router.md) 参考。

## 支持的功能

支持的屏幕选项：

-   `title`
-   `headerShown`
-   `headerTransparent`
-   `headerBackVisible`

在 Android 上，`ExperimentalStack` 内置了[预测性返回手势](https://developer.android.com/guide/navigation/custom-back/predictive-back-gesture)支持。你仍然需要在 [app config](../../../../workflow/configuration.md) 中把 [`android.predictiveBackGestureEnabled`](../../config/app.md#predictivebackgestureenabled) 设为 `true`，才能为你的应用启用它。

## 平台支持

`ExperimentalStack` 仅支持原生。在 Web 上它会回退到标准的 `Stack`，因此同一套布局无需条件代码即可跨平台工作。

## 基本用法

```tsx app/_layout.tsx
import { ExperimentalStack as Stack } from 'expo-router';

export default function Layout() {
  return (
    <Stack screenOptions={{ headerShown: true }}>
      <Stack.Screen name="index" options={{ title: 'Home' }} />
      <Stack.Screen name="details" options={{ title: 'Details' }} />
    </Stack>
  );
}
```

你可以像使用 `Stack` 那样组合 `ExperimentalStack.Screen` 和 `ExperimentalStack.Protected`。

## 已知限制

#### 屏幕选项有限

`ExperimentalStack` 仅支持 `title`、`headerShown`、`headerTransparent` 和 `headerBackVisible`。传入其他任何选项（例如 `headerLeft`、`headerRight`、`headerTitle`、`headerStyle`、`headerTintColor`、动画覆盖项、状态栏选项）只会输出一条开发环境警告并且不生效。需要这些选项的屏幕请继续使用 `<Stack />`。

#### 尚不支持展示模式

`ExperimentalStack` 目前不支持 `presentation: 'modal'` 或 `transparentModal`。屏幕始终以压栈方式呈现。

#### 尚不支持 sheet

`ExperimentalStack` 目前不支持 `formSheet` 以及相关的 sheet 尺寸/档位选项。

#### 尚不支持自定义 header

`ExperimentalStack` 目前不支持自定义 header 组件，也不支持 header 着色/样式。只有上面列出的四个 header 选项会生效。

#### 尚不支持动画或状态栏自定义

`ExperimentalStack` 目前不会应用按屏幕的动画覆盖项（`animation`、`animationDuration`），也不会应用状态栏选项。

#### 在 Android 上不能与 Stack 混用

在 Android 上，`ExperimentalStack` 和标准 `Stack` 不能在同一个应用中同时存在——请为你的原生 stack 选择一种 navigator 类型。我们希望在未来版本中取消这一限制，让你可以一次迁移一个 navigator。

#### Web 回退到标准 Stack

在 Web 上，`<ExperimentalStack />` 渲染的是 `expo-router` 中的标准 `Stack`。仅原生的选项在 Web 上不生效。

> 我们正在积极开发 `ExperimentalStack`，并期待你的反馈。你可以在 [Discord](https://chat.expo.dev) 上分享想法、[在 GitHub 上提 issue](https://github.com/expo/expo/issues)，或使用本页底部的**反馈**按钮。

## 安装

`ExperimentalStack` 随 `expo-router` 一起提供。如果你的项目中还没有它，请按 Expo Router 安装指南操作：

[安装 Expo Router](../../../../router/installation.md) — 了解如何在你的项目中安装 Expo Router。

## API

```js
import { ExperimentalStack } from 'expo-router';
```

## 组件

### `ExperimentalStack`

支持的平台：Android、iOS。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<[Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<[StandardUseNavigationBuilderOptions](https://docs.expo.dev/versions/v58.0.0/sdk/router.md#standardusenavigationbuilderoptions)<[StackNavigationState](../router.md#stacknavigationstate)<ParamListBase\>, [ExperimentalStackNavigationOptions](./experimental-stack.md#experimentalstacknavigationoptions), StandardExperimentalStackNavigationEventMap\>, 'initialRouteName'\> & [Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<object, 'initialRouteName'\> & { unstable_screenErrorBoundary: ComponentType<[ErrorBoundaryProps](https://docs.expo.dev/versions/v58.0.0/sdk/router.md#errorboundaryprops)\> }, 'children'\> & [Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<[Pick](https://www.typescriptlang.org/docs/handbook/utility-types.html#picktype-keys)<[Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<[StandardUseNavigationBuilderOptions](https://docs.expo.dev/versions/v58.0.0/sdk/router.md#standardusenavigationbuilderoptions)<[StackNavigationState](../router.md#stacknavigationstate)<ParamListBase\>, [ExperimentalStackNavigationOptions](./experimental-stack.md#experimentalstacknavigationoptions), StandardExperimentalStackNavigationEventMap\>, 'initialRouteName'\> & [Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<object, 'initialRouteName'\> & { unstable_screenErrorBoundary: ComponentType<[ErrorBoundaryProps](https://docs.expo.dev/versions/v58.0.0/sdk/router.md#errorboundaryprops)\> }, 'children'\>\>\>

渲染新的 `react-native-screens/experimental` 原生 stack。

它是 `Stack` 的同类替代品。仅支持原生——在 Web 上会回退到标准 `Stack`。按 navigator 逐个选择启用：在你想要迁移的那个特定布局中把 `<Stack />` 替换为 `<ExperimentalStack />`。

### `ExperimentalStack.Screen`

支持的平台：Android、iOS。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[StackScreenProps](./stack.md#stackscreenprops)\>

### `ExperimentalStack.Screen.BackButton`

支持的平台：Android、iOS。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[StackScreenBackButtonProps](./stack.md#stackscreenbackbuttonprops)\>

用于配置返回按钮的组件。

可以在布局中的 Stack.Screen 内使用，也可以直接在屏幕组件内使用。

示例

```tsx
import { Stack } from 'expo-router';

export default function Layout() {
  return (
    <Stack>
      <Stack.Screen name="detail">
        <Stack.Screen.BackButton displayMode="minimal">Back</Stack.Screen.BackButton>
      </Stack.Screen>
    </Stack>
  );
}
```

示例

```tsx
import { Stack } from 'expo-router';

export default function Page() {
  return (
    <>
      <Stack.Screen.BackButton hidden />
      <ScreenContent />
    </>
  );
}
```

> **注意：** 如果同一屏幕渲染了该组件的多个实例，组件树中最后渲染的那个会生效。

> **已废弃：** 请改用 `Stack.Title`。

### `ExperimentalStack.Screen.Title`

支持的平台：Android、iOS。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[StackTitleProps](./stack.md#stacktitleprops)\>

## Props

### `navigation`

支持的平台：Android、iOS。

类型：[ExperimentalStackNavigationProp](./experimental-stack.md#experimentalstacknavigationprop)<ParamList, RouteName, [NavigatorID](https://reactnavigation.org/docs/custom-navigators/#type-checking-navigators)\>

### `route`

支持的平台：Android、iOS。

类型：[RouteProp](https://reactnavigation.org/docs/glossary-of-terms/#route-object)<ParamList, RouteName\>

## 类型

### `ExperimentalStackNavigationEventMap`

支持的平台：Android、iOS。

由 `ExperimentalStack` 发出的 navigator 级别事件。它镜像了 `NativeStackNavigationEventMap` 中可由 gamma 版 `Stack.Screen` 生命周期回调驱动的那个子集。

| Property | Type | Description |
| --- | --- | --- |
| gestureCancel | `{ data: undefined }` | - |
| removePrevented | `{ data: { action: NavigationAction } }` | - |
| transitionEnd | `{ data: { closing: boolean } }` | - |
| transitionStart | `{ data: { closing: boolean } }` | - |

### `ExperimentalStackNavigationHelpers`

支持的平台：Android、iOS。

类型：NavigationHelpers<ParamListBase, [ExperimentalStackNavigationEventMap](./experimental-stack.md#experimentalstacknavigationeventmap)\>

### `ExperimentalStackNavigationOptions`

支持的平台：Android、iOS。

`ExperimentalStack` 屏幕接受的选项。它镜像了 `react-native-screens/experimental` 中 gamma 版 `<Stack.HeaderConfig>` 组件那套很窄的选项面。任何超出这一形状的内容都会在运行时被丢弃，并输出一条 `__DEV__` 警告。

| Property | Type | Description |
| --- | --- | --- |
| headerBackVisible(optional) | `boolean` | - |
| headerShown(optional) | `boolean` | - |
| headerTransparent(optional) | `boolean` | - |
| title(optional) | `string` | - |

### `ExperimentalStackNavigationProp`

支持的平台：Android、iOS。

字面量类型：`union`

可接受的值为：NavigationProp<ParamList, RouteName, [NavigatorID](https://reactnavigation.org/docs/custom-navigators/#type-checking-navigators), [StackNavigationState](../router.md#stacknavigationstate)<ParamList\>, [ExperimentalStackNavigationOptions](./experimental-stack.md#experimentalstacknavigationoptions), [ExperimentalStackNavigationEventMap](./experimental-stack.md#experimentalstacknavigationeventmap)\> | `StackActionHelpers<ParamList>`
