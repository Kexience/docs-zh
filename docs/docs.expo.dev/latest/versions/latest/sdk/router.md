---
source_url: https://docs.expo.dev/versions/latest/sdk/router
source_hash: sha256:9155d4ee922a7d15cc9ba4b8c7f21eaa1a0b8abbe842a9b16e16237e1c7f424b
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Router

一个面向 React Native 与 Web 应用的文件式路由库。

Android、iOS、tvOS、Web，已包含在 Expo Go 中

推荐版本：~58.0.34

`expo-router` 是一个面向 React Native 与 Web 应用的路由库。它使用文件式路由系统来管理导航，并提供原生导航组件。

[Expo Router 指南](../../../router/introduction.md) — 了解 Expo Router 的基础知识、导航模式、核心概念等。

> 在 **SDK 56 及更高版本**中，Expo Router 不再支持在应用代码里从外部的 `@react-navigation/*` 包导入。请把这些导入改为对应的 `expo-router` 入口。运行 [codemod](https://docs.expo.dev/router/migrate/sdk-55-to-56.md#automated-migration)，或参考 [SDK 55 到 56 迁移指南](https://docs.expo.dev/router/migrate/sdk-55-to-56.md) 来更新你的项目。

## 安装

要在项目中使用 Expo Router，你需要先安装它。请遵循 Expo Router 安装指南中的说明：

[安装 Expo Router](../../../router/installation.md) — 了解如何在你的项目中安装 Expo Router。

## 在 app 配置中配置

如果你使用 [default](https://docs.expo.dev/more/create-expo.md#--template) 模板创建新项目，`expo-router` 的 [config plugin](https://docs.expo.dev/config-plugins/introduction.md) 已在 app 配置中配置好了。

### 带 config plugin 的 app.json 示例

```json app.json
{
  "expo": {
    "plugins": ["expo-router"]
  }
}
```

### 可配置属性

| Name | Default | Description |
| --- | --- | --- |
| `root` | `"app"` | 把路由目录从 `app` 改为其他值。除非有特定需求，否则避免使用此属性。 |
| `origin` | `undefined` | 生产环境 origin URL，用于托管 public 文件夹中的资源。fetch 函数已被 polyfill，以在生产环境中支持来自该 origin 的相对请求。开发环境 origin 由 Expo CLI 开发服务器推断。 |
| `headOrigin` | `undefined` | 在 `expo-router/head` 模块中用于 iOS handoff 的更具体的 origin URL。默认为 `origin`。 |
| `asyncRoutes` | `{ web: true }` | 启用异步路由（懒加载）。在 SDK 58 及更高版本的 Web 上已稳定并默认启用。在原生平台上属于实验性功能且默认禁用。可以是一个 [`AsyncRouteOption`](./router.md#asyncrouteoption)，或一个带各平台 [`AsyncRouteOption`](./router.md#asyncrouteoption) 值的对象（`{ android, ios, web, default }`）。显式的平台值优先于 `default`。生产环境的异步路由仅在 Web 上可用。 |
| `platformRoutes` | `true` | 启用或禁用平台特定路由（例如 **index.android.tsx** 和 **index.ios.tsx**）。 |
| `sitemap` | `true` | 启用或禁用自动生成的 sitemap（位于 **/_sitemap**）。 |
| `partialRouteTypes` | `true` | 启用部分类型化路由的生成。这让 TypeScript 无需静态已知所有路由即可对路由进行类型检查。 |
| `redirects` | `undefined` | 静态重定向规则数组。每条规则是一个 [`RedirectConfig`](./router.md#redirectconfig-1)，包含 `source`、`destination`，以及可选的 `permanent`（默认为 `false`）和 `methods`（要重定向的 HTTP 方法）。 |
| `rewrites` | `undefined` | 静态重写规则数组。每条规则是一个 [`RewriteConfig`](./router.md#rewriteconfig)，包含 `source`、`destination`，以及可选的 `methods`（要重写的 HTTP 方法）。 |
| `headers` | `undefined` | 服务器对每条路由响应所设置的 header 列表。值可以是字符串或字符串数组。 |
| `pageHeaders` | `undefined` | 针对特定页面响应所设置的 header 规则数组。每条规则是一个 [`PageHeadersConfig`](./router.md#pageheadersconfig)，包含 `source` 和 `headers`。规则匹配 HTML 页面路径，不适用于 API 路由。后匹配的规则会覆盖先匹配的规则。参见 [Server headers](https://docs.expo.dev/router/web/server-headers.md#path-specific-headers)。 |
| `disableSynchronousScreensUpdates` | `false` | 禁用原生屏幕的同步布局更新。在某些情况下有助于提升性能。 |
| `unstable_useServerMiddleware` | `false` | ，已废弃。自 SDK 58 起不再需要，且没有效果。请从 app 配置中移除此选项。 |
| `unstable_useServerDataLoaders` | `false` | ，已废弃。自 SDK 58 起不再需要，且没有效果。请从 app 配置中移除此选项。 |
| `unstable_useServerRendering` | `false` | ，已废弃。自 SDK 58 起不再需要，且没有效果。请从 app 配置中移除此选项。 |
| `apiRoutes` | `Depends on web.output` | 启用带静态或服务器输出的 API 路由。服务器输出时默认为 `true`，静态输出时默认为 `false`。 |

## 用法

关于核心概念、标记模式、导航布局和常见导航模式，请从 Router 101 一节开始：

[Router 101](../../../router/basics/core-concepts.md)

## 各 API

| API | Description |
| --- | --- |
| [Stack](router/stack.md) | Stack 导航器、工具栏和屏幕组件 |
| [Link](router/link.md) | Link 和 Redirect 组件 |
| [Color](router/color.md) | 平台颜色工具 |
| [Native Tabs](router/native-tabs.md) | 原生标签页导航 |
| [Split View](router/split-view.md) | 分栏视图布局 |
| [UI](router/ui.md) | 无头标签页组件 |

## API

```js
import { useRouter, Tabs, Navigator, Slot } from 'expo-router';
```

## 组件

### `Badge`

支持平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[BadgeProps](./router.md#badgeprops)\>

BadgeProps

#### 继承的属性

-   [NativeTabsTriggerBadgeProps](https://docs.expo.dev/versions/v58.0.0/sdk/router/native-tabs.md#nativetabstriggerbadgeprops)
-   [StackToolbarBadgeProps](https://docs.expo.dev/versions/v58.0.0/sdk/router/stack.md#stacktoolbarbadgeprops)

### `ErrorBoundary`

支持平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[ErrorBoundaryProps](https://docs.expo.dev/versions/v58.0.0/sdk/router.md#errorboundaryprops)\>

传给页面 `ErrorBoundary` 导出的 props。

ErrorBoundaryProps

### `error`

支持平台：Android、iOS、tvOS、Web。

类型：[Error](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error)

被抛出的错误。

### `retry`

支持平台：Android、iOS、tvOS、Web。

类型：() => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<void\>

一个通过清除 `error` 状态来重新渲染路由组件的函数。

### `ExperimentalStack`

支持平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<[Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<[StandardUseNavigationBuilderOptions](https://docs.expo.dev/versions/v58.0.0/sdk/router.md#standardusenavigationbuilderoptions)<[StackNavigationState](./router.md#stacknavigationstate)<ParamListBase\>, [ExperimentalStackNavigationOptions](./router.md#experimentalstacknavigationoptions), StandardExperimentalStackNavigationEventMap\>, 'initialRouteName'\> & [Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<object, 'initialRouteName'\> & { unstable_screenErrorBoundary: ComponentType<[ErrorBoundaryProps](https://docs.expo.dev/versions/v58.0.0/sdk/router.md#errorboundaryprops)\> }, 'children'\> & [Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<[Pick](https://www.typescriptlang.org/docs/handbook/utility-types.html#picktype-keys)<[Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<[StandardUseNavigationBuilderOptions](https://docs.expo.dev/versions/v58.0.0/sdk/router.md#standardusenavigationbuilderoptions)<[StackNavigationState](./router.md#stacknavigationstate)<ParamListBase\>, [ExperimentalStackNavigationOptions](./router.md#experimentalstacknavigationoptions), StandardExperimentalStackNavigationEventMap\>, 'initialRouteName'\> & [Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<object, 'initialRouteName'\> & { unstable_screenErrorBoundary: ComponentType<[ErrorBoundaryProps](https://docs.expo.dev/versions/v58.0.0/sdk/router.md#errorboundaryprops)\> }, 'children'\>\>\>

渲染新的 `react-native-screens/experimental` 原生 stack。

它是 `Stack` 的同类组件。仅用于原生平台 — 在 Web 上会回退到标准的 `Stack`。按 navigator 逐个启用：在你想迁移的那个布局中把 `<Stack />` 换成 `<ExperimentalStack />`。

### `Icon`

支持平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[IconProps](./router.md#iconprops)\>

IconProps

#### 继承的属性

-   [NativeTabsTriggerIconProps](https://docs.expo.dev/versions/v58.0.0/sdk/router/native-tabs.md#nativetabstriggericonprops)
-   [StackToolbarIconProps](https://docs.expo.dev/versions/v58.0.0/sdk/router/stack.md#stacktoolbariconprops)

### `Label`

支持平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[LabelProps](./router.md#labelprops)\>

LabelProps

#### 继承的属性

-   [NativeTabsTriggerLabelProps](https://docs.expo.dev/versions/v58.0.0/sdk/router/native-tabs.md#nativetabstriggerlabelprops)
-   [StackToolbarLabelProps](https://docs.expo.dev/versions/v58.0.0/sdk/router/stack.md#stacktoolbarlabelprops)

### `LocaleProvider`

支持平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[LocaleProviderProps](./router.md#localeproviderprops)\>

LocaleProviderProps

### `direction`

支持平台：Android、iOS、tvOS、Web。

类型：[LocaleDirection](./router.md#localedirection)

### `NativeStackView`

支持平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<Props\>

### `ScrollViewStyleReset`

支持平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<React.FC\>

带根 `<ScrollView />` 的全屏 React Native Web 应用应使用以下样式来做根样式重置，以确保与原生表现一致。参见 [React Native for Web 的根元素设置](https://necolas.github.io/react-native-web/docs/setup/#root-element)。

### `Sitemap`

支持平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<React.FC\>

### `Slot`

支持平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<NavigatorProps<any\>, 'children' | 'activityEnabled' | 'activityDefaultThreshold'\> & { activityEnabled: boolean }\>

渲染当前选中的内容。

`<Slot/>` 实际上有两种不同的实现：

-   在 `_layout` 中作为 `Navigator` 使用
-   在 `Navigator` 中作为内容使用

由于自定义 `Navigator` 会把 `NavigatorContext.contextKey` 设为当前的 `_layout`，你可以借此判断自己是否位于自定义 navigator 内部。

### `SuspenseFallback`

支持平台：Android、iOS、tvOS、Web。

类型：React.Element<[SuspenseFallbackProps](./router.md#suspensefallbackprops)\>

传给路由 `SuspenseFallback` 导出的 props。

SuspenseFallbackProps

### `params`

支持平台：Android、iOS、tvOS、Web。

类型：`Record<string, string | string[]>`

路由的 URL 参数。

示例

`` { id: "123" } // For a route `./profile/[id].tsx` navigated to as `/profile/123` ``

### `route`

支持平台：Android、iOS、tvOS、Web。

类型：`string`

路由模块的 `contextKey`。

示例

`./index.tsx` `./profile/[id].tsx`

### `ThemeProvider`

支持平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<Props\>

### `VectorIcon`

支持平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[VectorIconProps](https://docs.expo.dev/versions/v58.0.0/sdk/router.md#vectoriconprops)<NameT\>\>

用于加载矢量图标的辅助组件。

优先使用 `Icon` 上的 `md` 和 `sf` props，而不是直接使用此组件。只有在需要从某个矢量图标家族中加载特定图标时，才使用此组件。

示例

```tsx
import { Icon, VectorIcon } from 'expo-router';
import MaterialCommunityIcons from '@expo/vector-icons/MaterialCommunityIcons';

<Icon src={<VectorIcon family={MaterialCommunityIcons} name="home" />} />
```

VectorIconProps

### `family`

支持平台：Android、iOS、tvOS、Web。

类型：{ getImageSource: (name: NameT, size: number, color: [ColorValue](https://reactnative.dev/docs/colors)) => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[ImageSourcePropType](https://reactnative.dev/docs/image#imagesource) | null\> }

矢量图标的家族。

示例

```tsx
import MaterialCommunityIcons from '@expo/vector-icons/MaterialCommunityIcons';
```

### `name`

支持平台：Android、iOS、tvOS、Web。

类型：`NameT`

矢量图标的名称。

### `ExperimentalStack.Screen`

支持平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[StackScreenProps](router/stack.md#stackscreenprops)\>

### `ExperimentalStack.Screen.BackButton`

支持平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[StackScreenBackButtonProps](router/stack.md#stackscreenbackbuttonprops)\>

用于配置返回按钮的组件。

可以在布局中的 Stack.Screen 内部使用，也可以直接在屏幕组件内部使用。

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

> **Note:** 如果同一屏幕渲染了此组件的多个实例，以组件树中最后渲染的那个为准。

> **已废弃：** 请改用 `Stack.Title`。

### `ExperimentalStack.Screen.Title`

支持平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[StackTitleProps](router/stack.md#stacktitleprops)\>

## 常量

### `DarkTheme`

支持平台：Android、iOS、tvOS、Web。

类型：`Theme`

### `DefaultTheme`

支持平台：Android、iOS、tvOS、Web。

类型：`Theme`

### `IsWithinNativeNavigator`

支持平台：Android、iOS、tvOS、Web。

类型：`Context<boolean>`

表示后代是在原生 navigator 内部渲染的。原生 navigator 集成应提供 `true`，这样不兼容的嵌套 navigator 可以在到达原生视图层级之前就失败。

### `router`

支持平台：Android、iOS、tvOS、Web。

类型：[ImperativeRouter](./router.md#imperativerouter)

### `Tabs`

支持平台：Android、iOS、tvOS、Web。

渲染一个标签页导航器。

### `unstable_performance`

支持平台：Android、iOS、tvOS、Web。

类型：[Pick](https://www.typescriptlang.org/docs/handbook/utility-types.html#picktype-keys)<[Performance](https://developer.mozilla.org/en-US/docs/Web/API/Performance), 'getEntries' | 'getEntriesByName' | 'getEntriesByType' | 'clearMarks'\>

读取 Expo Router 在导航期间记录的性能标记。它具备全局 [`performance`](https://developer.mozilla.org/en-US/docs/Web/API/Performance) 对象上与标记相关的方法。在 Web 上它就是全局 `performance` 对象，因此 `getEntries()` 也会返回并非由 Expo Router 记录的条目。

在原生平台上，Expo Router 保留最新的 250 个标记。它还会把每个标记传给全局 `performance.mark()`，因此这些标记会显示在 React Native DevTools 的时间轴中。

## Hooks

### `useCanDismiss()`

支持平台：Android、iOS、tvOS、Web。

返回与 `router.canDismiss()` 相同的值，并在其变化时重新渲染。与 `router.canDismiss()` 不同，它在渲染期间调用是正确的。

返回：`boolean`

示例

```tsx
import { router, useCanDismiss } from 'expo-router';
import { Button } from 'react-native';

export default function CloseButton() {
  const canDismiss = useCanDismiss();
  return canDismiss ? <Button title="Close" onPress={() => router.dismiss()} /> : null;
}
```

### `useCanGoBack()`

支持平台：Android、iOS、tvOS、Web。

返回与 `router.canGoBack()` 相同的值，并在其变化时重新渲染。在使用标签页或抽屉时，该值可能在首次渲染后变化一次。

返回：`boolean`

示例

```tsx
import { router, useCanGoBack } from 'expo-router';
import { Button } from 'react-native';

export default function BackButton() {
  const canGoBack = useCanGoBack();
  return <Button title="Back" disabled={!canGoBack} onPress={() => router.back()} />;
}
```

### `useCurrentRouteInfo()`

支持平台：Android、iOS、tvOS、Web。

返回调用它的那个屏幕的路由信息。

返回：`UrlObject | undefined`

### `useFocusEffect(effect, do_not_pass_a_second_prop)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `effect` | [EffectCallback](./router.md#effectcallback) | 包含该 effect 的 memoized 回调，应可选地返回一个清理函数。 |
| `do_not_pass_a_second_prop`(optional) | `undefined` | - |

  

在路由处于 **focused**（聚焦）状态时运行 effect 的 hook。它类似 [`React.useEffect`](https://react.dev/reference/react/useEffect)，但每次屏幕获得焦点时都会重新运行该 effect，而可选的清理函数在屏幕失去焦点时运行 —— 不是在卸载时。这使它成为每次用户回到该路由时重新获取数据、重启订阅或重置临时屏幕状态的合适原语。

传入的回调应使用 [`React.useCallback`](https://react.dev/reference/react/useCallback) 包裹，以避免过于频繁地运行 effect。

返回：`void`

示例

```tsx
import { useFocusEffect } from 'expo-router';
import { useCallback } from 'react';

export default function Route() {
  useFocusEffect(
    // Callback should be wrapped in `React.useCallback` to avoid running the effect too often.
    useCallback(() => {
      // Invoked whenever the route is focused.
      console.log("Hello, I'm focused!");

      // Return function is invoked whenever the route gets out of focus.
      return () => {
        console.log('This route is now unfocused.');
      };
    }, []),
   );

 return </>;
}
```

### `useGlobalSearchParams()`

支持平台：Android、iOS、tvOS、Web。

返回全局选中路由的 URL 参数，包括动态路径段。即使路由未处于聚焦状态，该函数也会更新。适用于分析或其他不绘制到屏幕上的后台操作。

路由 URL 示例：`acme://profile/baconbrix?extra=info`。

在 stack 中查询搜索参数时，倾向于使用 [`useLocalSearchParams`](./router.md#uselocalsearchparams)，因为它只会在路由聚焦时更新。

> **Note:** 关于用法信息，参见 [本地与全局搜索参数](https://docs.expo.dev/router/reference/url-parameters.md#local-versus-global-url-parameters)。

返回：`RouteOutputParams<TRoute> & TParams`

示例

```tsx app/profile/[user].tsx
import { Text } from 'react-native';
import { useGlobalSearchParams } from 'expo-router';

export default function Route() {
  // user=baconbrix & extra=info
  const { user, extra } = useGlobalSearchParams();

  return <Text>User: {user}</Text>;
}
```

### `useIsFocused()`

支持平台：Android、iOS、tvOS、Web。

用于获取屏幕当前聚焦状态的 hook。屏幕聚焦时返回 `true`，否则返回 `false`。当组件需要根据聚焦状态渲染内容时可以使用它。

返回：`boolean`

### `useLoaderData()`

支持平台：Android、iOS、tvOS、Web。

返回调用方路由的 `loader` 函数的结果。

返回：`LoaderFunctionResult<T>`

示例

```tsx app/profile/[user].tsx
import { Text } from 'react-native';
import { useLoaderData } from 'expo-router';

export function loader() {
  return Promise.resolve({ foo: 'bar' }};
}

export default function Route() {
 const data = useLoaderData<typeof loader>(); // { foo: 'bar' }

 return <Text>Data: {JSON.stringify(data)}</Text>;
}
```

### `useLocalSearchParams()`

支持平台：Android、iOS、tvOS、Web。

返回上下文聚焦路由的 URL 参数。适用于你可能推入会改变查询参数的新屏幕的 stack。对于动态路由，路由参数和搜索参数都会返回。

路由 URL 示例：`acme://profile/baconbrix?extra=info`。

如果要在调用路由未聚焦时也观察更新，请使用 [`useGlobalSearchParams`](./router.md#useglobalsearchparams)。

> **Note:** 关于用法信息，参见 [本地与全局搜索参数](https://docs.expo.dev/router/reference/url-parameters.md#local-versus-global-url-parameters)。

返回：`RouteOutputParams<TRoute> & TParams`

示例

```tsx app/profile/[user].tsx
import { Text } from 'react-native';
import { useLocalSearchParams } from 'expo-router';

export default function Route() {
 // user=baconbrix & extra=info
 const { user, extra } = useLocalSearchParams();

 return <Text>User: {user}</Text>;
}
```

### `useNavigation(parent)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `parent`(optional) | string \| [HrefObject](https://docs.expo.dev/versions/v58.0.0/sdk/router.md#hrefobject) | 提供指向父路由的绝对路径（例如 `/(root)`）或相对路径（例如 `../../`）。 |

  

返回当前路由的 navigation 对象。可用它访问布局特定的功能，例如 [Drawer](https://docs.expo.dev/router/advanced/drawer.md) 布局中的 `navigation.openDrawer()`。

返回：`T`

当前路由的 navigation 对象。

> **参见：** [在页面之间导航](../../../router/basics/navigation.md) 了解 Router 导航，[Drawer](https://docs.expo.dev/router/advanced/drawer.md) 了解布局特定的导航方法。

示例

```tsx app/index.tsx
import { useNavigation } from 'expo-router';

export default function Route() {
  // Access the current navigation object for the current route.
  const navigation = useNavigation();

  return (
    <View>
      <Text onPress={() => {
        // Open the drawer view.
        navigation.openDrawer();
      }}>
        Open Drawer
      </Text>
    </View>
  );
}
```

在使用嵌套布局时，你可以通过传入表示布局路由的第二个参数来访问更高层级的布局。例如 `/menu/_layout.tsx` 嵌套在 `/app/orders/` 内，你可以使用 `useNavigation('/orders/menu/')`。

示例

```tsx app/orders/menu/index.tsx
import { useNavigation } from 'expo-router';

export default function MenuRoute() {
  const rootLayout = useNavigation('/');
  const ordersLayout = useNavigation('/orders');

  // Same as the default results of `useNavigation()` when invoked in this route.
  const parentLayout = useNavigation('/orders/menu');
}
```

如果你尝试访问不存在的布局，会抛出类似 `Could not find parent navigation with route "/non-existent"` 的错误。

### `useNavigationContainerRef()`

支持平台：Android、iOS、tvOS、Web。

返回：`NavigationContainerRefWithCurrent<RootParamList>`

应用的根 `<NavigationContainer />` ref。如果 `<NavigationContainer />` 尚未挂载，`ref.current` 可能为 `null`。

### `usePathname()`

支持平台：Android、iOS、tvOS、Web。

返回当前选中路由的位置，不含搜索参数。例如 `/acme?foo=bar` 返回 `/acme`。路径段会被规范化，例如 `/[id]?id=normal` 变成 `/normal`。

返回：`string`

示例

```tsx app/profile/[user].tsx
import { Text } from 'react-native';
import { usePathname } from 'expo-router';

export default function Route() {
  // pathname = "/profile/baconbrix"
  const pathname = usePathname();

  return <Text>Pathname: {pathname}</Text>;
}
```

### `usePreventRemove(preventRemove, callback, options)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `preventRemove` | `boolean` | 表示是否阻止移除该屏幕的布尔值。 |
| `callback`(optional) | `(options: { data: { action: NavigationAction }, repeat: () => void }) => void` | 当屏幕被阻止移除时调用的可选函数。 |
| `options`(optional) | [PreventRemoveOptions](./router.md#preventremoveoptions) | 配置移除阻止行为的选项。 |

  

在 `preventRemove` 为 `true` 时阻止移除该屏幕，并以被阻止的导航 action 调用 `callback`。

要接着执行被阻止的导航 action，请把 `preventRemove` 设为 `false` 并调用回调的 `repeat` 函数。要导航到其他地方，请把 `preventRemove` 设为 `false`，调用返回的 `disablePrevention` 函数，然后再导航。

在 Web 上，`preventRemove` 为 `true` 时该 hook 还会阻止浏览器卸载页面。

返回：`() => void`

示例

```tsx
const [hasUnsavedChanges, setHasUnsavedChanges] = useState(true);
usePreventRemove(hasUnsavedChanges, ({ repeat }) => {
  Alert.alert('Discard changes?', undefined, [
    { text: 'Cancel', style: 'cancel' },
    {
      text: 'Discard',
      style: 'destructive',
      onPress: () => {
        setHasUnsavedChanges(false);
        repeat();
      },
    },
  ]);
});
```

> **已废弃：** 请改用 [`useNavigationContainerRef`](./router.md#usenavigationcontainerref)，它返回一个 React `ref`。

### `useRootNavigation()`

支持平台：Android、iOS、tvOS、Web。

返回：`NavigationContainerRef<ParamListBase> | null`

### `useRootNavigationState()`

支持平台：Android、iOS、tvOS、Web。

返回根 navigator 的导航状态 —— 即包含当前屏幕的顶层 navigator。其结构遵循所安装 `expo-router` 版本的 `NavigationState` 类型。

返回：`NavigationState`

根 navigator 当前的 `NavigationState`。

示例

```tsx
import { useRootNavigationState } from 'expo-router';

export default function Route() {
 const { routes } = useRootNavigationState();

 return <Text>{routes[0].name}</Text>;
}
```

### `useRoute()`

支持平台：Android、iOS、tvOS、Web。

用于在任意位置访问父屏幕 route prop 的 hook。

返回：`T`

父屏幕的 route prop。

### `useRoutePath()`

支持平台：Android、iOS、tvOS、Web。

用于根据 linking 选项获取当前路由路径的 hook。

返回：`string`

当前路由的路径。

### `useRouter()`

支持平台：Android、iOS、tvOS、Web。

返回用于命令式导航的 [Router](./router.md#imperativerouter) 对象。

返回：`ImperativeRouter`

示例

```tsx
import { useRouter } from 'expo-router';
import { Text } from 'react-native';

export default function Route() {
 const router = useRouter();

 return (
  <Text onPress={() => router.push('/home')}>Go Home</Text>
 );
}
```

### `useScrollToTop(ref)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `ref` | [RefObject](https://react.dev/reference/react/useRef)<ScrollableWrapper\> |

  

返回：`void`

### `useSegments()`

支持平台：Android、iOS、tvOS、Web。

返回当前选中路由的文件段列表。路径段不会被规范化，因此它们与文件路径相同。例如 `/[id]?id=normal` 变成 `["[id]"]`。

返回：`RouteSegments<TSegments>`

示例

```tsx app/profile/[user].tsx
import { Text } from 'react-native';
import { useSegments } from 'expo-router';

export default function Route() {
  // segments = ["profile", "[user]"]
  const segments = useSegments();

  return <Text>Hello</Text>;
}
```

`useSegments` 可以通过抽象来指定类型。考虑以下文件结构：

```md
- app
  - [user]
    - index.tsx
    - followers.tsx
  - settings.tsx
```

可以用下面的抽象配合 `useSegments` hook 来做严格类型化：

```tsx
const [first, second] = useSegments<['settings'] | ['[user]'] | ['[user]', 'followers']>()
```

### `useServerDocumentContext()`

支持平台：Android、iOS、tvOS、Web。

返回用于服务端渲染的服务器文档数据，包括 `<html>`/`<body>` 属性，以及要为元数据和资源添加到 `<head>`/`<body>` 的额外节点。

返回：`ServerDocumentData`

示例

```tsx
import { useServerDocumentContext } from 'expo-router/html';

export default function Root({ children }) {
  const { htmlAttributes, bodyAttributes, headNodes, bodyNodes } = useServerDocumentContext();
  return (
    <html {...htmlAttributes}>
      <head>{headNodes}</head>
      <body {...bodyAttributes}>
        {children}
        {bodyNodes}
      </body>
    </html>
  );
}
```

### `useSitemap()`

支持平台：Android、iOS、tvOS、Web。

返回：`SitemapType | null`

### `useTheme()`

支持平台：Android、iOS、tvOS、Web。

返回：`Theme`

## 类

### `unstable_PerformanceObserver`

支持平台：Android、iOS、tvOS、Web。

类型：Class implements [PerformanceObserver](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserver)

观察 Expo Router 在导航期间记录的性能标记。在 Web 上它就是全局 [`PerformanceObserver`](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserver)。在原生平台上，它为 `mark` 条目实现了同一套 API。与 React Native 的 `PerformanceObserver` 不同，它会保留每个标记的 `detail`。

检查条目的 `name` 并将其强制转换为匹配的标记类型（例如 `RouterPageFocusedMark`）以读取其 `detail`。

示例

```ts app/_layout.tsx
import {
  unstable_enablePerformanceIntegration,
  unstable_PerformanceObserver,
  type RouterPageFocusedMark,
} from 'expo-router';

unstable_enablePerformanceIntegration();

new unstable_PerformanceObserver((list) => {
  for (const entry of list.getEntriesByName('expo-router:page-focused')) {
    const { detail } = entry as RouterPageFocusedMark;
    console.log(entry.startTime, detail.pathname);
  }
}).observe({ type: 'mark', buffered: true });
```

unstable_PerformanceObserver 属性

### `supportedEntryTypes`

支持平台：Android、iOS、tvOS、Web。

只读 • 类型：`readonly string[]`

PerformanceObserver 接口的静态只读属性 **`supportedEntryTypes`** 返回一个数组，包含用户代理支持的 entryType 值。

[MDN Reference](https://developer.mozilla.org/docs/Web/API/PerformanceObserver/supportedEntryTypes_static)

## 方法

### `attachRouteState(route, action)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `route` | `T` |
| `action` | `StateAction` |

  

把导航 action 中可信的嵌套状态附加到路由上，并移除 Expo Router 在每个嵌套层级上的内部状态标记。不带内部 `__internal__routerActionState` 标记的状态会被忽略，并在开发环境中触发警告。

返回：`T`

当 action 没有状态、状态缺少标记，或移除标记后的状态与路由现有状态深度相等时，返回原始路由对象。否则返回一个附加了嵌套状态的新路由对象，且不修改原始路由或 action。

示例

```ts
// Inside a custom router's action handler, preserve nested state from the incoming action.
const route = attachRouteState(
  {
    key: nextKey(action.payload.name),
    name: action.payload.name,
    params: action.payload.params,
  },
  action
);
```

### `createBaseStackProps(dependencies)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `dependencies` | StandardNavigatorCreatePropsFactoryDeps<[StackNavigationState](./router.md#stacknavigationstate)<ParamListBase\>\> | 传给 `createProps` 工厂的导航状态和 dispatch 函数。 |

  

创建用于把 stack navigator 集成到 Expo Router 的共享 props。

返回：`{ isPreloaded: (key: string) => boolean, isRemovalPrevented: (key: string) => boolean, pop: (count: number, sourceRouteKey: string) => void, subscribePopToTopOnParentTabPress: () => any }`

共享的 stack navigator props。

示例

```tsx
import { createBaseStackProps, StackRouter, integrateWithRouter } from 'expo-router';
import { navigator } from './navigator';

export const Stack = integrateWithRouter(navigator, StackRouter, {
  createProps: createBaseStackProps,
});
```

### `createBaseTabProps(dependencies)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `dependencies` | StandardNavigatorCreatePropsFactoryDeps<[TabNavigationState](https://reactnavigation.org/docs/custom-navigators/#type-checking-navigators)<ParamListBase\>\> | 传给 `createProps` 工厂的导航状态和 dispatch 函数。 |

  

创建用于把 tab navigator 集成到 Expo Router 的共享 props。

返回：`{ isPreloaded: (key: string) => boolean, isRemovalPrevented: (key: string) => boolean, preload: (name: string) => void, routeNames: string[] }`

共享的 tab navigator props。

示例

```tsx
import { createBaseTabProps, TabRouter, integrateWithRouter } from 'expo-router';
import { navigator } from './navigator';

export const Tabs = integrateWithRouter(navigator, TabRouter, {
  createProps: createBaseTabProps,
});
```

### `createNativeStackProps(args)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `args` | StandardNavigatorCreatePropsFactoryDeps<[StackNavigationState](./router.md#stacknavigationstate)<ParamListBase\>\> | 传给 `createProps` 工厂的导航状态和 dispatch 函数。 |

  

创建把 Expo Router 的原生 stack navigator 集成进来所需的 props。

返回：`NativeStackNavigatorCreateProps`

原生 stack navigator 的 props。

示例

```tsx
import {
  createNativeStackProps,
  StackRouter,
  integrateWithRouter,
} from 'expo-router';
import { navigator } from './navigator';

export const Stack = integrateWithRouter(navigator, StackRouter, {
  createProps: createNativeStackProps,
});
```

### `createStandardRouterNavigator(NavigatorContent, router, ...options)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `NavigatorContent` | `ComponentType<NavigatorContentProps<NavigatorOptions, EventMap, NavigatorProps, CreateProps>>` | 渲染 navigator UI；接收 standard-navigation 的 `state`、`descriptors`、`actions` 和 `emitter`。 |
| `router` | RouterFactory<State, [Readonly](https://www.typescriptlang.org/docs/handbook/utility-types.html#readonlytype)<{ payload: object, source: string, target: string, type: string }\>, RouterOptions\> | 要使用的 router 工厂。例如 `StackRouter` 或 `TabRouter`。 |
| `...options` | IntegrateWithRouterOptionsTuple<State, [NoInfer](https://www.typescriptlang.org/docs/handbook/utility-types.html#noinfertype)<CreateProps\>, NavigatorOptions, EventMap\> | 参见 `IntegrateWithRouterOptions`。 |

  

一步创建一个 [`standard-navigation`](https://www.npmjs.com/package/standard-navigation) navigator 并将其接入 Expo Router。如果你已经有来自 `createStandardNavigator` 的 navigator，请改用 `integrateWithRouter`。同时声明在 `NavigatorProps` 和 `CreateProps` 中的 props 会取交集，因此不兼容的类型会在此调用处产生 `never` 而不会报类型错误。

返回：`Component<PropsWithoutRef<PickPartial<Omit<StandardUseNavigationBuilderOptions<State, NavigatorOptions, EventMap>, 'initialRouteName'> & Omit<NavigatorProps, 'initialRouteName'> & Omit<RouterOptions, 'initialRouteName'> & { unstable_screenErrorBoundary: ComponentType<ErrorBoundaryProps> }, 'children'>>> & { Protected: FunctionComponent<ProtectedProps>, Screen: (props: ScreenProps<NavigatorOptions, State, EventMap>) => null }`

示例

```tsx
import { createStandardRouterNavigator, TabRouter } from 'expo-router';

export const Tabs = createStandardRouterNavigator(MyTabsContent, TabRouter);
```

> **已废弃：** 在未来的版本中，iOS 原生 header 外观将成为唯一行为，此函数将被移除。

### `enableLegacyHeaderAppearance()`

支持平台：iOS。

为所有原生 stack 屏幕恢复 iOS 26+ 上之前的 header 外观：使用主题字体的不透明 header，内容位于 header 下方。更早的 iOS 版本本就保持此外观。请在根布局渲染之前调用它，例如在根 `_layout` 文件的顶层。

> **Note:** Apple 的 [Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/toolbars) 建议应用减少自定义导航栏背景，因为它们可能干扰系统提供的背景效果。

返回：`void`

示例

```tsx app/_layout.tsx
import { enableLegacyHeaderAppearance, Stack } from 'expo-router';

enableLegacyHeaderAppearance();

export default function RootLayout() {
  return <Stack />;
}
```

### `extendRouter(base, extension, namedParameters)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `base` | `RouterFactory<BaseState, BaseAction, BaseOptions>` |
| `extension` | [RouterExtension](https://docs.expo.dev/versions/v58.0.0/sdk/router.md#routerextensioncontext)<State, Action, Options\> |
| `namedParameters`(optional) | [RouterExtensionOptions](./router.md#routerextensionoptions)<State\> |

  

创建一个 router 工厂，将 `extension` 返回的成员合并到 `base` 创建的 router 之上。

标注该 extension 的 context 或返回类型，即可改变 state、action 或 options 的类型。

返回：`(options: Options) => ExtendedRouter<State, Action>`

示例

```ts
const Router = extendRouter(StackRouter, ({ baseRouter }) => ({
  getStateForRouteFocus: (state, key) => { ... },
}));
```

### `extendRouterActions(base, reducer)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `base` | `RouterFactory<State, BaseAction, BaseOptions>` |
| `reducer` | [RouterActionReducer](https://docs.expo.dev/versions/v58.0.0/sdk/router.md#routeractionreducerstate-action-context)<State, Action, Options\> |

  

创建一个 router 工厂，其 `getStateForAction` 会在基础 router 之前运行 `reducer`。其他所有 router 成员（包括 `shouldActionChangeFocus`）均被继承；要改变它们请使用 `extendRouter`。

标注 reducer 的 `action` 或 `context` 参数，即可添加 action 类型或拓宽 router 选项。

返回：`(options: Options) => ExtendedRouter<State, Action>`

示例

```ts
const Router = extendRouterActions(StackRouter, (state, action: StackAction | ClearAction, { nextKey }) => {
  if (action.type !== 'CLEAR') {
    return RouterActionHandling.Delegate;
  }
  const route = { key: nextKey('index'), name: 'index' };
  return { state: { ...state, index: 0, routes: [route] }, affectedRouteKey: route.key };
});
```

### `integrateWithRouter(navigator, router, ...options)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `navigator` | `StandardNavigator<NavigatorOptions, EventMap, NavigatorProps & CreateProps>` | `createStandardNavigator(...)` 返回的对象。 |
| `router` | RouterFactory<State, [Readonly](https://www.typescriptlang.org/docs/handbook/utility-types.html#readonlytype)<{ payload: object, source: string, target: string, type: string }\>, RouterOptions\> | 要使用的 router 工厂。例如 `StackRouter` 或 `TabRouter`。 |
| `...options` | IntegrateWithRouterOptionsTuple<State, [NoInfer](https://www.typescriptlang.org/docs/handbook/utility-types.html#noinfertype)<CreateProps\>, NavigatorOptions, EventMap\> | 参见 `IntegrateWithRouterOptions`。 |

  

把现有的 [`standard-navigation`](https://www.npmjs.com/package/standard-navigation) navigator 接入 Expo Router，返回可用作布局的 navigator 组件（带 `.Screen` 子组件）。要一步完成创建与集成，请使用 `createStandardRouterNavigator`。

返回：`Component<PropsWithoutRef<PickPartial<Omit<StandardUseNavigationBuilderOptions<State, NavigatorOptions, EventMap>, 'initialRouteName'> & Omit<NavigatorProps, 'initialRouteName'> & Omit<RouterOptions, 'initialRouteName'> & { unstable_screenErrorBoundary: ComponentType<ErrorBoundaryProps> }, 'children'>>> & { Protected: FunctionComponent<ProtectedProps>, Screen: (props: ScreenProps<NavigatorOptions, State, EventMap>) => null }`

示例

```tsx
import { createStandardNavigator } from 'standard-navigation';
import { integrateWithRouter, TabRouter } from 'expo-router';

const navigator = createStandardNavigator(MyTabsContent);
export const Tabs = integrateWithRouter(navigator, TabRouter);
```

### `isActionHandled(result)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `result` | [Unhandled](./router.md#unhandled) \| [RouterActionResult](./router.md#routeractionresult)<State\> \| null |

  

检查 router 的 `getStateForAction` 是否处理了该 action。用它代替将结果与 `null` 比较，因为 router 可以用 `RouterActionHandling.Unhandled` 或已废弃的 `null` 表示 action 未被处理。

返回：`result`

示例

```ts
const result = baseRouter.getStateForAction(state, action);
if (!isActionHandled(result)) {
  return result;
}
```

### `NavigationAwareActivity(hideWhenNestedAtLevel)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `hideWhenNestedAtLevel` | { children: [ReactNode](https://reactnative.dev/docs/react-node), hideWhenNestedAtLevel: number } | 需要有多少屏幕处于它之上时它才隐藏。`1` 表示屏幕一失去焦点就隐藏，这在标签页和抽屉中同样有效。默认为 `2`。注意：此 API 不稳定，可能在任何发布中被更改或移除。 |

  

把屏幕内容包裹在一个 React `Activity` 中，当屏幕在 stack 中被埋得足够深时就隐藏。隐藏会运行 effect 清理并释放资源，但会保留 React 状态，因此用户导航回来时屏幕看起来没有变化。

必须在屏幕组件内部渲染。

返回：`Element`

### `StackRouter(options)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `options` | [StackRouterOptions](./router.md#stackrouteroptions) |

  

StackRouter 被视为内部实现，其行为可能在 expo-router 的版本之间改变而不另行通知

返回：`ExtendedRouter<StackNavigationState<ParamListBase>, CommonNavigationAction | StackActionType>`

### `TabRouter(options)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `options` | [TabRouterOptions](https://reactnavigation.org/docs/custom-navigators/#type-checking-navigators) |

  

TabRouter 被视为内部实现，其行为可能在 expo-router 的版本之间改变而不另行通知

返回：`ExtendedRouter<TabNavigationState<ParamListBase>, CommonNavigationAction | TabActionType>`

> **已废弃：** 请改用 `createStandardRouterNavigator`。

### `unstable_createStandardRouterNavigator(NavigatorContent, router, ...options)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `NavigatorContent` | `ComponentType<NavigatorContentProps<NavigatorOptions, EventMap, NavigatorProps, CreateProps>>` | 渲染 navigator UI；接收 standard-navigation 的 `state`、`descriptors`、`actions` 和 `emitter`。 |
| `router` | RouterFactory<State, [Readonly](https://www.typescriptlang.org/docs/handbook/utility-types.html#readonlytype)<{ payload: object, source: string, target: string, type: string }\>, RouterOptions\> | 要使用的 router 工厂。例如 `StackRouter` 或 `TabRouter`。 |
| `...options` | IntegrateWithRouterOptionsTuple<State, [NoInfer](https://www.typescriptlang.org/docs/handbook/utility-types.html#noinfertype)<CreateProps\>, NavigatorOptions, EventMap\> | 参见 `IntegrateWithRouterOptions`。 |

  

返回：`Component<PropsWithoutRef<PickPartial<Omit<StandardUseNavigationBuilderOptions<State, NavigatorOptions, EventMap>, 'initialRouteName'> & Omit<NavigatorProps, 'initialRouteName'> & Omit<RouterOptions, 'initialRouteName'> & { unstable_screenErrorBoundary: ComponentType<ErrorBoundaryProps> }, 'children'>>> & { Protected: FunctionComponent<ProtectedProps>, Screen: (props: ScreenProps<NavigatorOptions, State, EventMap>) => null }`

### `unstable_enablePerformanceIntegration()`

支持平台：Android、iOS、tvOS、Web。

开始记录 Expo Router 导航的性能标记。请在根布局挂载之前调用它，例如在根 `_layout` 文件的顶层。

返回：`void`

> **已废弃：** 请改用 `integrateWithRouter`。

### `unstable_integrateWithRouter(navigator, router, ...options)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `navigator` | `StandardNavigator<NavigatorOptions, EventMap, NavigatorProps & CreateProps>` | `createStandardNavigator(...)` 返回的对象。 |
| `router` | RouterFactory<State, [Readonly](https://www.typescriptlang.org/docs/handbook/utility-types.html#readonlytype)<{ payload: object, source: string, target: string, type: string }\>, RouterOptions\> | 要使用的 router 工厂。例如 `StackRouter` 或 `TabRouter`。 |
| `...options` | IntegrateWithRouterOptionsTuple<State, [NoInfer](https://www.typescriptlang.org/docs/handbook/utility-types.html#noinfertype)<CreateProps\>, NavigatorOptions, EventMap\> | 参见 `IntegrateWithRouterOptions`。 |

  

返回：`Component<PropsWithoutRef<PickPartial<Omit<StandardUseNavigationBuilderOptions<State, NavigatorOptions, EventMap>, 'initialRouteName'> & Omit<NavigatorProps, 'initialRouteName'> & Omit<RouterOptions, 'initialRouteName'> & { unstable_screenErrorBoundary: ComponentType<ErrorBoundaryProps> }, 'children'>>> & { Protected: FunctionComponent<ProtectedProps>, Screen: (props: ScreenProps<NavigatorOptions, State, EventMap>) => null }`

### `unstable_useIsNavigating()`

支持平台：Android、iOS、tvOS、Web。

返回是否有导航在排队或其状态更新尚未完成。

如果目标页面处于 suspend 状态，当前屏幕可能在此返回 `true` 时仍保持可见。`navigation.dispatchSync` 会绕过队列，原生返回手势从不进入该队列，因此此 hook 不会报告由这两者触发的导航。在 Expo Router root 之外调用时返回 `false`。

返回：`boolean`

### `unstable_useReconcileTabHistory(navigator)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `navigator`(optional) | { navigation: NavigationHelpers<ParamListBase\>, state: [NavigationState](https://reactnavigation.org/docs/navigation-state) } | navigator 的 `state` 和 `navigation`。如果该 hook 在 navigator 的 `NavigationContent` 之外运行，请传入它们。默认为最近的 navigator。 |

  

把 Back 将要返回的标签页保存到导航状态的 `history` 中，`useRootNavigationState` 和 `navigation.getState()` 会返回该状态。在使用 `TabRouter` 的自定义 navigator 的内容中调用它一次。内置的标签页和抽屉 navigator 已经调用了它。

返回：`void`

示例

```tsx
import { unstable_useReconcileTabHistory } from 'expo-router';

function MyTabsContent({ state, descriptors }) {
  unstable_useReconcileTabHistory();
  // ...
}
```

> **已废弃：** 请改用 `integrateWithRouter`。

### `withLayoutContext(Nav, processScreens)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `Nav` | `T` | 要包裹的 navigator 组件。 |
| `processScreens`(optional) | `(screens: undefined) => undefined` | 在把屏幕传给 navigator 之前对其进行处理的函数。它必须精确保留每个屏幕名称各一次，因为 guards 是与原始屏幕名称关联的。 |

  

返回一个 navigator，它会自动注入匹配的路由，且在没有子元素时不渲染任何内容。返回类型中 `children` prop 为可选。

这使得其他内置 React Navigation navigator 以及用 React Navigation 自定义 navigator API 构建的 navigator 也可使用。

返回：`Component<PropsWithoutRef<PickPartial<ComponentProps<T>, 'children'>>> & { Protected: FunctionComponent<ProtectedProps>, Screen: (props: ScreenProps<TOptions, TState, TEventMap>) => null }`

示例

```tsx app/_layout.tsx
import { ParamListBase, TabNavigationState } from "@react-navigation/native";
import {
  createMaterialTopTabNavigator,
  MaterialTopTabNavigationOptions,
  MaterialTopTabNavigationEventMap,
} from "@react-navigation/material-top-tabs";
import { withLayoutContext } from "expo-router";

const MaterialTopTabs = createMaterialTopTabNavigator();

const ExpoRouterMaterialTopTabs = withLayoutContext<
  MaterialTopTabNavigationOptions,
  typeof MaterialTopTabs.Navigator,
  TabNavigationState<ParamListBase>,
  MaterialTopTabNavigationEventMap
>(MaterialTopTabs.Navigator);

export default function TabLayout() {
  return <ExpoRouterMaterialTopTabs />;
}
```

## 接口

### `BaseRouterPerformanceMark`

支持平台：Android、iOS、tvOS、Web。

继承：[PerformanceMark](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceMark)

由 Expo Router 记录的性能标记。要读取 `detail`，请检查其 `name` 并强制转换为匹配的标记类型，例如 `RouterPageFocusedMark`。

| Property | Type | Description |
| --- | --- | --- |
| detail | `Detail` | 该标记的页面或 action 数据。 |
| entryType | `'mark'` | 只读的 **`entryType`** 属性返回一个字符串，表示此条目所代表的性能指标类型。[MDN Reference](https://developer.mozilla.org/docs/Web/API/PerformanceEntry/entryType) |
| name | [Name](./router.md#name) | 标记的名称，它也决定了 `detail` 的结构。 |

### `RouterActionMarkDetail`

支持平台：Android、iOS、tvOS、Web。

`expo-router:action-enqueued` 或 `expo-router:action-dispatched` 标记所描述的导航 action。

| Property | Type | Description |
| --- | --- | --- |
| actionId | `number` | 同一个 action 的 `expo-router:action-enqueued` 与 `expo-router:action-dispatched` 标记上的值相同。 |
| actionType | `string` | 被 dispatch 的导航 action 的类型，例如 `NAVIGATE`。 |

### `RouterPageMarkDetail`

支持平台：Android、iOS、tvOS、Web。

页面标记所描述的页面。

| Property | Type | Description |
| --- | --- | --- |
| params | `UnknownOutputParams` | 页面的路由参数和搜索参数。 |
| pathname | `string` | 页面的 pathname，例如 `/users/42`。 |
| screenId | `string` | 屏幕的导航路由键。它在屏幕挂载期间保持不变。 |
| segments | `string[]` | 页面的路由路径段，例如 `['users', '[id]']`。 |

### `StandardNavigatorDescriptor`

支持平台：Android、iOS、tvOS、Web。

继承：`NavigatorDescriptor<NavigatorOptions>`

扩展了 Expo Router 路由信息的 standard-navigation descriptor。

| Property | Type | Description |
| --- | --- | --- |
| routeSource(optional) | [RouteSource](./router.md#routesource) | 表示 Expo Router 是从布局声明中获得该路由，还是从文件系统推断出它。 |

## 类型

### `CommonNavigationAction`

支持平台：Android、iOS、tvOS、Web。

字面量类型：`union`

可选值：`CommonActions.Action` | `CommonActions.InternalRouteNamesChangedAction`

### `DefaultRouterOptions`

支持平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| initialRouteName(optional) | `RouteName` | 首次渲染时要聚焦的路由名称。如果未指定，通常使用第一个路由。 |

### `EffectCallback()`

支持平台：Android、iOS、tvOS、Web。

包含该 effect 的 memoized 回调，应可选地返回一个清理函数。

返回：

`undefined | void | () => void`

### `ExperimentalStackNavigationEventMap`

支持平台：Android、iOS、tvOS、Web。

由 `ExperimentalStack` 发出的 navigator 级事件。镜像了 `NativeStackNavigationEventMap` 中 gamma 阶段 `Stack.Screen` 生命周期回调能够驱动的子集。

| Property | Type | Description |
| --- | --- | --- |
| gestureCancel | `{ data: undefined }` | - |
| removePrevented | `{ data: { action: NavigationAction } }` | - |
| transitionEnd | `{ data: { closing: boolean } }` | - |
| transitionStart | `{ data: { closing: boolean } }` | - |

### `ExperimentalStackNavigationOptions`

支持平台：Android、iOS、tvOS、Web。

`ExperimentalStack` 屏幕接受的选项。镜像了 `react-native-screens/experimental` 中 gamma 阶段 `<Stack.HeaderConfig>` 组件有限的选项范围。此形状之外的任何内容都会在运行时被丢弃，并产生 `__DEV__` 警告。

| Property | Type | Description |
| --- | --- | --- |
| headerBackVisible(optional) | `boolean` | - |
| headerShown(optional) | `boolean` | - |
| headerTransparent(optional) | `boolean` | - |
| title(optional) | `string` | - |

### `ExperimentalStackNavigationProp`

支持平台：Android、iOS、tvOS、Web。

字面量类型：`union`

可选值：NavigationProp<ParamList, RouteName, [NavigatorID](https://reactnavigation.org/docs/custom-navigators/#type-checking-navigators), [StackNavigationState](./router.md#stacknavigationstate)<ParamList\>, [ExperimentalStackNavigationOptions](./router.md#experimentalstacknavigationoptions), [ExperimentalStackNavigationEventMap](./router.md#experimentalstacknavigationeventmap)\> | `StackActionHelpers<ParamList>`

### `ExtendedRouter`

支持平台：Android、iOS、tvOS、Web。

由 `extendRouter` 或 `extendRouterActions` 的工厂创建的 router。对于它不处理的 action，其 `getStateForAction` 返回 `RouterActionHandling.Unhandled`，而永不返回 `null`。

类型：[Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<[Router](https://reactnavigation.org/docs/custom-routers)<State, Action\>, 'getStateForAction'\> 扩展如下：

| Property | Type | Description |
| --- | --- | --- |
| getStateForAction | (state: State, action: Action, options: [RouterConfigOptions](./router.md#routerconfigoptions)) => [Unhandled](./router.md#unhandled) \| [RouterActionResult](./router.md#routeractionresult)<State\> | - |

### `ExternalPathString`

支持平台：Android、iOS、tvOS、Web。

字面量类型：`union`

可选值：`{string}:{string}` | `//{string}`

### `Href<T>`

支持平台：Android、iOS、tvOS、Web。

Expo Router 的主要路由类型。它包含所有可用的路由及其强类型参数。它可以是：

-   **string**：完整路径（如 `/profile/settings`）或相对路径（如 `../settings`）。
-   **object**：带 `pathname` 和可选 `params` 的对象。`pathname` 可以是完整路径（如 `/profile/settings`）或相对路径（如 `../settings`）。params 可以是键值对对象。

Href 可以是字符串或对象。

泛型：`T`

类型：T ? T[href] : string | [HrefObject](https://docs.expo.dev/versions/v58.0.0/sdk/router.md#hrefobject)

### `HrefObject`

支持平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| params(optional) | `UnknownInputParams` | 路由的可选参数。 |
| pathname | `string` | 路由的路径。 |

### `ImperativeRouter`

支持平台：Android、iOS、tvOS、Web。

返回用于命令式导航 API 的 `router` 对象。

示例

```tsx
import { router } from 'expo-router';
import { Text } from 'react-native';

export default function Route() {

 return (
  <Text onPress={() => router.push('/home')}>Go Home</Text>
 );
}
```

| Property | Type | Description |
| --- | --- | --- |
| back | `(options: TransitionOptions) => void` | 在导航历史中后退。 |
| canDismiss | `() => boolean` | 检查是否可以 dismiss 当前屏幕。如果 router 位于堆栈中且堆栈历史中有多个屏幕，则返回 `true`。 |
| canGoBack | `() => boolean` | 如果 navigator 的历史支持调用 `back` 函数，则导航到历史中的某个路由。 |
| dismiss | `(count: number, options: TransitionOptions) => void` | 在可能的情况下，按提供的 count 导航到比当前屏幕更低层级的堆栈，否则为 1。如果当前屏幕是唯一的路由，则会 dismiss 整个堆栈。 |
| dismissAll | `(options: TransitionOptions) => void` | 返回到最近堆栈的第一个屏幕，dismiss 其上的所有屏幕。 |
| dismissTo | (href: [Href](https://docs.expo.dev/versions/v58.0.0/sdk/router.md#hreft), options: [NavigationOptions](https://reactnavigation.org/docs/screen-options/)) => void | Dismiss 屏幕直到到达提供的 href。如果找不到该 href，则会用提供的 `href` 替换当前屏幕。 |
| navigate | (href: [Href](https://docs.expo.dev/versions/v58.0.0/sdk/router.md#hreft), options: [NavigationOptions](https://reactnavigation.org/docs/screen-options/)) => void | 导航到提供的 [`href`](./router.md#hreft)。 |
| prefetch | (href: [Href](https://docs.expo.dev/versions/v58.0.0/sdk/router.md#hreft), options: [NavigationOptions](https://reactnavigation.org/docs/screen-options/)) => void | 在导航到某个路由之前，先在后台预取它。 |
| push | (href: [Href](https://docs.expo.dev/versions/v58.0.0/sdk/router.md#hreft), options: [NavigationOptions](https://reactnavigation.org/docs/screen-options/)) => void | 如果可能，使用 push 操作导航到提供的 [`href`](./router.md#hreft)。 |
| replace | (href: [Href](https://docs.expo.dev/versions/v58.0.0/sdk/router.md#hreft), options: [NavigationOptions](https://reactnavigation.org/docs/screen-options/)) => void | 导航到路由且不追加到历史。可以与 [`useFocusEffect`](./router.md#usefocuseffecteffect-do_not_pass_a_second_prop) 一起使用，以命令式地重定向到新屏幕。参见：使用 useRouter() hook 重定向。 |
| setParams | (params: [Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<RouteInputParams<T\>\>) => void | 更新当前路由的查询参数。 |
| setTransitionMode | (mode: [NavigationTransitionMode](./router.md#navigationtransitionmode)) => void | 配置哪些排队的导航操作使用 React transitions。默认为 `preload-only`；`never` 不能被单个操作覆盖。 |

### `IntegrateWithRouterOptions`

支持平台：Android、iOS、tvOS、Web。

类型：`CreatePropsOption<State, CreateProps>` 扩展如下：

| Property | Type | Description |
| --- | --- | --- |
| activityDefaultThreshold(optional) | `number` | 当 `activityEnabled` 为 `true` 时，某个路由之上有多少个屏幕时会隐藏其内容。默认：`1` |
| processDescriptors(optional) | `(descriptors: PlaceholderDescriptorMap<NavigatorOptions>, state: State, describe: DescribePlaceholderRoute<NavigatorOptions>) => PlaceholderDescriptorMap<NavigatorOptions>` | 在 `processState` 和 navigator 渲染之前创建额外的 descriptors。 |
| processScreens(optional) | `(screens: undefined) => undefined` | 在渲染之前，转换被声明为 navigator 子元素的屏幕。示例见表格下方的示例 1。 |
| processState(optional) | `(state: State, descriptors: PlaceholderDescriptorMap<NavigatorOptions>, describe: DescribePlaceholderRoute<NavigatorOptions>) => State` | 在 builder 状态转换为 standard-navigation 状态之前对其进行预处理。示例见表格下方的示例 2。 |

`processScreens(optional)` 的示例 1：

```tsx
processScreens: (screens) =>
  screens.map((screen) => ({ ...screen, options: { ...screen.options, title: screen.name } })),
```

`processState(optional)` 的示例 2：

```tsx
processState: (state) => ({
  ...state,
  routes: state.routes.filter((route) => route.params?.hidden !== true),
})
```

> **已废弃：** 请使用 `react-native` 的 `I18nManager` API 读取区域方向。将在未来的 SDK 中移除。

### `LocaleDirection`

支持平台：Android、iOS、tvOS、Web。

字面量类型：`string`

可选值：`'ltr'` | `'rtl'`

### `NativeIntent`

支持平台：Android、iOS、tvOS、Web。

通过在项目 **app** 目录顶层放置一个名为 `+native-intent.tsx` 的特殊文件来创建。它导出 `redirectSystemPath` 或 `legacy_subscribe` 函数，这两个方法都用于处理 URL/路径。

当来自第三方提供方的唯一/被引用 URL 或来自旧版本的过期 URL 进入时，用于重写 URL 以正确指向某个路由。

> **参见：** 关于如何使用 `NativeIntent` 的更多信息，参见 [自定义链接](https://docs.expo.dev/router/advanced/native-intent.md)。

| Property | Type | Description |
| --- | --- | --- |
| legacy_subscribe(optional) | `(listener: (url: string) => void) => undefined \| void \| () => void` | 在 SDK 52 中实验性可用。当第三方提供方不支持 Expo Router，但现有项目已通过 `Linking.subscribe()` 支持 React Navigation 时，可作为替代 API 使用。不建议在新项目或新集成中使用此 API，因为它与 Server Side Routing 和 [Static Rendering](https://docs.expo.dev/router/web/static-rendering.md) 不兼容，并且在离线或网络环境较差时可能难以管理。 |
| redirectSystemPath(optional) | (event: { initial: boolean, path: string }) => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<string \| null\> \| string \| null | 一个用于处理原生应用中 URL 的特殊方法。调用时它会收到一个 `options` 对象，包含以下属性：**path**：表示正在处理的那个 URL 或路径。**initial**：一个布尔值，表示该路径是否为应用的初始 URL。其返回值应为 `string`、`Promise<string \| null>` 或 `null`。当返回假值（例如 `null`）时，不会发生重定向，应用停留在当前路径。请注意，在此方法中抛出错误可能导致应用崩溃。建议将代码包裹在 `try/catch` 块中，并在适当的时候使用 `.catch()`。参见：关于用法信息，参见重定向系统路径。 |

### `NativeStackDescriptorMap`

支持平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| key[(index signature)](https://www.typescriptlang.org/docs/handbook/2/objects.html#index-signatures) | `NativeStackDescriptor` | - |

### `NativeStackHeaderItem`

支持平台：Android、iOS、tvOS、Web。

字面量类型：`union`

可在 header 中显示的条目。它可以是按钮、菜单、间距或自定义元素。

在 iOS 26 上，当在 header 右侧显示条目时，如果条目无法容纳在可用空间中，它们会被自动折叠进一个菜单。带有 `type: 'custom'` 的条目不会被包含在这种自动折叠行为中。

可选值：[NativeStackHeaderItemButton](./router.md#nativestackheaderitembutton) | [NativeStackHeaderItemMenu](./router.md#nativestackheaderitemmenu) | [NativeStackHeaderItemSpacing](./router.md#nativestackheaderitemspacing) | [NativeStackHeaderItemCustom](./router.md#nativestackheaderitemcustom)

### `NativeStackHeaderItemButton`

支持平台：Android、iOS、tvOS、Web。

header 中的按钮条目。

类型：`SharedHeaderItem` 扩展如下：

| Property | Type | Description |
| --- | --- | --- |
| onPress | `() => void` | 条目被按下时要调用的函数。 |
| selected(optional) | `boolean` | 条目是否处于选中状态。了解更多：[https://developer.apple.com/documentation/uikit/uibarbuttonitem/isselected](https://developer.apple.com/documentation/uikit/uibarbuttonitem/isselected) |
| type | `'button'` | 条目的类型。 |

### `NativeStackHeaderItemCustom`

支持平台：Android、iOS、tvOS、Web。

用于在 header 中显示任意 React Element 的自定义条目。

| Property | Type | Description |
| --- | --- | --- |
| element | `React.ReactElement` | 作为条目显示的 React Element。 |
| hidesSharedBackground(optional) | `boolean` | 是否隐藏该条目可能与栏中其他条目共享的背景。仅 iOS 26.0 及更高版本可用。了解更多：[https://developer.apple.com/documentation/uikit/uibarbuttonitem/hidessharedbackground](https://developer.apple.com/documentation/uikit/uibarbuttonitem/hidessharedbackground) |
| type | `'custom'` | - |

### `NativeStackHeaderItemMenu`

支持平台：Android、iOS、tvOS、Web。

按下时显示菜单的条目。

类型：`SharedHeaderItem` 扩展如下：

| Property | Type | Description |
| --- | --- | --- |
| changesSelectionAsPrimaryAction(optional) | `boolean` | 该菜单是否为选择菜单。在选择菜单中点按某个条目会给选中项添加勾选标记。了解更多：[https://developer.apple.com/documentation/uikit/uibarbuttonitem/changesselectionasprimaryaction](https://developer.apple.com/documentation/uikit/uibarbuttonitem/changesselectionasprimaryaction) |
| menu | { items: ([NativeStackHeaderItemMenuAction](./router.md#nativestackheaderitemmenuaction) \| [NativeStackHeaderItemMenuSubmenu](./router.md#nativestackheaderitemmenusubmenu))[], layout: 'default' \| 'palette', multiselectable: boolean, title: string } | 该条目的菜单。 |
| type | `'menu'` | - |

### `NativeStackHeaderItemMenuAction`

支持平台：Android、iOS、tvOS、Web。

菜单中的 action 条目。

| Property | Type | Description |
| --- | --- | --- |
| description(optional) | `string` | 与菜单项 label 一同显示的辅助文本。 |
| destructive(optional) | `boolean` | 是否给该条目应用 destructive 样式。了解更多：[https://developer.apple.com/documentation/uikit/uimenuelement/attributes/destructive](https://developer.apple.com/documentation/uikit/uimenuelement/attributes/destructive) |
| disabled(optional) | `boolean` | 是否给该条目应用 disabled 样式。了解更多：[https://developer.apple.com/documentation/uikit/uimenuelement/attributes/disabled](https://developer.apple.com/documentation/uikit/uimenuelement/attributes/disabled) |
| discoverabilityLabel(optional) | `string` | 一个详细说明该 action 用途的标题。在 iOS 上，系统会在可发现性平视显示（HUD）中显示此标题。如果未设置，HUD 会显示 title 属性。了解更多：[https://developer.apple.com/documentation/uikit/uiaction/discoverabilitytitle](https://developer.apple.com/documentation/uikit/uiaction/discoverabilitytitle) |
| hidden(optional) | `boolean` | 是否给该条目应用 hidden 样式。了解更多：[https://developer.apple.com/documentation/uikit/uimenuelement/attributes/hidden](https://developer.apple.com/documentation/uikit/uimenuelement/attributes/hidden) |
| icon(optional) | `PlatformIconIOS` | 菜单项的图标。 |
| keepsMenuPresented(optional) | `boolean` | 在触发该元素的 action 后是否保持菜单呈现。了解更多：[https://developer.apple.com/documentation/uikit/uimenuelement/attributes/keepsmenupresented](https://developer.apple.com/documentation/uikit/uimenuelement/attributes/keepsmenupresented) |
| label | `string` | 菜单项的 label。 |
| onPress | `() => void` | 菜单项被按下时要调用的函数。 |
| state(optional) | `'on' \| 'off' \| 'mixed'` | 基于 action 或 command 的菜单项的状态。了解更多：[https://developer.apple.com/documentation/uikit/uimenuelement/state](https://developer.apple.com/documentation/uikit/uimenuelement/state) |
| type | `'action'` | - |

### `NativeStackHeaderItemMenuSubmenu`

支持平台：Android、iOS、tvOS、Web。

包含其他菜单项的子菜单条目。

| Property | Type | Description |
| --- | --- | --- |
| destructive(optional) | `boolean` | 是否给该菜单项应用 destructive 样式。了解更多：[https://developer.apple.com/documentation/uikit/uimenuelement/attributes/destructive](https://developer.apple.com/documentation/uikit/uimenuelement/attributes/destructive) |
| icon(optional) | `PlatformIconIOS` | 子菜单项的图标。 |
| inline(optional) | `boolean` | 菜单是否与父菜单内联显示。默认情况下，子菜单在展开父菜单项后显示。内联菜单作为父菜单的一部分以分区形式显示。默认为 `false`。了解更多：[https://developer.apple.com/documentation/uikit/uimenu/options-swift.struct/displayinline](https://developer.apple.com/documentation/uikit/uimenu/options-swift.struct/displayinline) |
| items | `[items]` | 菜单项数组（action 或子菜单）。 |
| label | `string` | 子菜单项的 label。 |
| layout(optional) | `'default' \| 'palette'` | 子菜单项的显示方式。`default`：菜单项正常显示。`palette`：菜单项以水平排列显示。默认为 `default`。了解更多：[https://developer.apple.com/documentation/uikit/uimenu/options-swift.struct/displayaspalette](https://developer.apple.com/documentation/uikit/uimenu/options-swift.struct/displayaspalette) |
| multiselectable(optional) | `boolean` | 子菜单中的多个条目是否可被选中，即处于 "on" 状态。默认为 `false`。了解更多：[https://developer.apple.com/documentation/uikit/uimenu/options-swift.struct/singleselection](https://developer.apple.com/documentation/uikit/uimenu/options-swift.struct/singleselection) |
| type | `'submenu'` | - |

### `NativeStackHeaderItemSpacing`

支持平台：Android、iOS、tvOS、Web。

用于在 header 中的其他条目之间添加间距的条目。

| Property | Type | Description |
| --- | --- | --- |
| spacing | `number` | 要添加的间距大小。 |
| type | `'spacing'` | - |

### `NativeStackNavigationEventMap`

支持平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| gestureCancel | `{ data: undefined }` | 在 iOS 上取消返回滑动时触发的事件。 |
| sheetDetentChange | `{ data: { index: number, stable: boolean } }` | 当屏幕以 sheet 形式呈现且其 detent 变化时触发的事件。在 payload 中它携带两个字段：`index` - 当前 detent 在 `sheetAllowedDetents` 数组中的索引，`stable` - 在 Android 上值为 `false` 表示用户正在拖动 sheet 或它正在归位；在 iOS 上它始终为 `true`。 |
| transitionEnd | `{ data: { closing: boolean } }` | 过渡动画结束时触发的事件。 |
| transitionStart | `{ data: { closing: boolean } }` | 过渡动画开始时触发的事件。 |

### `NativeStackNavigationOptions`

支持平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| animation(optional) | `ScreenProps[stackAnimation]` | 屏幕被 push 或 pop 时应如何动画。支持的值："default"：使用平台默认动画。"fade"：淡入或淡出屏幕。"fade_from_bottom" – 执行从底部淡入的动画。"flip"：翻转屏幕，需要 presentation: "modal"（仅 iOS）。"simple_push"：使用平台默认动画，但没有阴影和原生 header 过渡（仅 iOS）。"slide_from_bottom"：新屏幕从底部滑入。"slide_from_right"：新屏幕从右侧滑入（仅 Android，在 iOS 上使用默认动画）。"slide_from_left"：新屏幕从左侧滑入（仅 Android，在 iOS 上使用默认动画）。"ios_from_right" - 类似 iOS 的滑入动画。新屏幕从右向左推入（仅 Android，在 iOS 上解析为默认过渡）。"ios_from_left" - 类似 iOS 的滑入动画。新屏幕从左向右推入（仅 Android，在 iOS 上解析为默认过渡）。"none"：不对屏幕做动画。仅支持 iOS 和 Android。 |
| animationDuration(optional) | `number` | 支持平台：iOS。iOS 上以下过渡动画的时长（毫秒）：`slide_from_bottom`。`fade_from_bottom`。`fade`。`simple_push`。默认为 `500`。以下情况下时长不可自定义：使用 `default` 和 `flip` 动画的屏幕。`presentation` 被设为 `modal`、`formSheet`、`pageSheet` 的屏幕（无论动画如何）。 |
| animationMatchesGesture(optional) | `boolean` | 支持平台：iOS。用于 dismiss 的手势是否应使用传给 `animation` prop 的动画。默认为 `false`。不影响以模态方式呈现的屏幕的行为。 |
| animationTypeForReplace(optional) | `ScreenProps[replaceAnimation]` | 当此屏幕替换另一个屏幕时使用的动画类型。默认为 `pop`。支持的值："push"：新屏幕将执行 push 动画。"pop"：新屏幕将执行 pop 动画。仅支持 iOS 和 Android。 |
| autoHideHomeIndicator(optional) | `boolean` | 支持平台：iOS。该屏幕上 Home indicator 是否应优先保持隐藏。默认为 `false`。 |
| contentStyle(optional) | StyleProp<[ViewStyle](https://reactnative.dev/docs/view-style-props)\> | 场景内容的样式对象。 |
| freezeOnBlur(optional) | `boolean` | 已废弃：此选项在 Expo Router 中没有效果。 |
| fullScreenGestureEnabled(optional) | `boolean` | 支持平台：iOS。用于 dismiss 的手势是否应在整个屏幕上生效。行为取决于 iOS 版本。在 iOS 18 及更低版本：默认 `false`。如果启用，滑动默认会使用 `simple_push` 过渡动画。可以通过 `animation` 与 `animationMatchesGesture` props 更改，但无法实现 iOS 默认的滑动动画。在 iOS 26 及更高版本：默认 `true`，以匹配新的原生行为。你仍可以通过 `animation` 与 `animationMatchesGesture` props 自定义。不影响以模态方式呈现的屏幕的行为。 |
| fullScreenGestureShadowEnabled(optional) | `boolean` | 已废弃：自 iOS 26 起。支持平台：iOS。iOS 18 及更低版本。控制全屏 dismiss 手势在过渡期间视图下方是否有阴影。该手势使用自定义过渡，因此默认没有阴影。启用后，过渡期间会添加一个自定义阴影视图，尽力模拟 iOS 的默认阴影。默认为 `true`。这不影响不使用手势的过渡（由 `fullScreenGestureEnabled` prop 启用）。 |
| gestureDirection(optional) | `ScreenProps[swipeDirection]` | 支持平台：iOS。设置应以哪个方向滑动来 dismiss 屏幕。使用 `vertical` 选项时，`fullScreenGestureEnabled: true`、`animationMatchesGesture: true` 和 `animation: 'slide_from_bottom'` 会被默认设置。支持的值：`vertical` – 垂直 dismiss 屏幕。`horizontal` – 水平 dismiss 屏幕（默认） |
| gestureEnabled(optional) | `boolean` | 支持平台：iOS。是否可以使用手势 dismiss 该屏幕。默认为 `true`。仅支持 iOS。 |
| gestureResponseDistance(optional) | `ScreenProps[gestureResponseDistance]` | 支持平台：iOS。用它来限制从屏幕边缘多远范围内会识别该手势。需与 `fullScreenGestureEnabled` 配合使用。 |
| header(optional) | `(props: NativeStackHeaderProps) => React.ReactNode` | 给定 `HeaderProps` 返回一个 React Element 作为 header 显示的函数。 |
| headerBackButtonDisplayMode(optional) | `ScreenStackHeaderConfigProps[backButtonDisplayMode]` | 支持平台：iOS、web。返回按钮如何显示图标和标题。支持的值："default" - 根据可用空间显示以下之一：上一屏幕的标题、通用标题（例如 'Back'）或无标题（仅图标）。"generic" – 根据可用空间显示以下之一：通用标题（例如 'Back'）或无标题（仅图标）。"minimal" – 始终只显示图标而不显示标题。在以下情况下会禁用感知空间的行为：iOS 版本为 13 或更低。设置了自定义字体家族或大小（例如通过 `headerBackTitleStyle`）。返回按钮菜单被禁用（例如通过 `headerBackButtonMenuEnabled`）。这些情况下始终显示静态标题和图标。在 iOS 上默认为 "default"，在其他平台上默认为 "minimal"。仅支持 iOS 和 Web。 |
| headerBackButtonMenuEnabled(optional) | `boolean` | 支持平台：iOS。表示是否在 iOS >= 14 的返回按钮上长按（longPress）时显示菜单的布尔值。默认为 `true`。需要 `react-native-screens` 版本 >=3.3.0。仅支持 iOS。 |
| headerBackground(optional) | `() => React.ReactNode` | 返回一个 React Element 作为 header 背景渲染的函数。这适用于使用图片、渐变、模糊效果等背景。可以与 `headerTransparent` 一起使用，以在半透明 header 下方渲染内容。 |
| headerBackIcon(optional) | { source: [ImageSourcePropType](https://reactnative.dev/docs/image#imagesource), type: 'image' } | 在 header 中作为返回按钮图标显示的图标。默认为平台的返回图标图像。iOS 上为 chevron。Android 上为箭头。示例见表格下方的示例 1。 |
| headerBackImageSource(optional) | [ImageSourcePropType](https://reactnative.dev/docs/image#imagesource) | 已废弃：请改用 headerBackIcon。在 header 中作为返回按钮图标显示的图像。 |
| headerBackTitle(optional) | `string` | 支持平台：iOS、web。iOS 上返回按钮使用的标题字符串。默认为上一场景的标题。在 iOS 上，文本可能根据可用空间被缩短为 "Back" 或箭头图标，遵循 iOS 原生行为。参见 `headerBackButtonDisplayMode` 了解限制以及与其他 props 的交互。使用 `headerBackButtonDisplayMode: "minimal"` 可隐藏它。仅支持 iOS 和 Web。 |
| headerBackTitleStyle(optional) | `StyleProp<{ fontFamily: string, fontSize: number }>` | 支持平台：iOS、web。header 返回标题的样式对象。支持的属性：fontFamily。fontSize。仅支持 iOS 和 Web。 |
| headerBackVisible(optional) | `boolean` | 返回按钮是否在 header 中可见。如果你已指定 `headerLeft`，可用它来在左侧旁边显示返回按钮。这不会影响堆栈中的第一个屏幕。 |
| headerBlurEffect(optional) | `ScreenStackHeaderConfigProps[blurEffect]` | 支持平台：iOS。半透明 header 的模糊效果。需要把 `headerTransparent` 选项设为 `true` 才能生效。**Note:** 同时使用 `headerBlurEffect` 和 `scrollEdgeEffects`（>= iOS 26）可能导致效果重叠。仅支持 iOS。 |
| headerLargeStyle(optional) | StyleProp<{ backgroundColor: [ColorValue](https://reactnative.dev/docs/colors) }\> | 支持平台：iOS。显示大标题时 header 的样式。当 `headerLargeTitle` 为 `true` 且任一可滚动内容的边缘到达 header 的对应边缘时会显示大标题。支持的属性：backgroundColor。仅支持 iOS。 |
| headerLargeTitle(optional) | `boolean` | 已废弃：请改用 headerLargeTitleEnabled。是否启用大标题 header，它会在滚动时折叠为常规 header。 |
| headerLargeTitleEnabled(optional) | `boolean` | 支持平台：iOS。是否启用大标题 header，它会在滚动时折叠为常规 header。要使大标题在滚动时折叠，屏幕内容应包裹在 `ScrollView` 或 `FlatList` 等可滚动视图中。如果可滚动区域未填满屏幕，大标题不会在滚动时折叠。你还需要在 `ScrollView`、`FlatList` 等中指定 `contentInsetAdjustmentBehavior="automatic"`。仅支持 iOS。 |
| headerLargeTitleShadowVisible(optional) | `boolean` | 支持平台：iOS。显示大标题时 header 的投影是否可见。仅支持 iOS。 |
| headerLargeTitleStyle(optional) | StyleProp<{ color: [ColorValue](https://reactnative.dev/docs/colors), fontFamily: string, fontSize: number, fontWeight: string }\> | 支持平台：iOS。header 中大标题的样式对象。支持的属性：fontFamily。fontSize。fontWeight。color。仅支持 iOS。 |
| headerLeft(optional) | `(props: NativeStackHeaderBackProps) => React.ReactNode` | 返回一个 React Element 在 header 左侧显示的函函数。它会替换返回按钮。参见 `headerBackVisible` 以在左侧元素旁同时显示返回按钮。在 iOS 上会被 `headerLeftItems` 覆盖。 |
| headerRight(optional) | `(props: NativeStackHeaderItemProps) => React.ReactNode` | 返回一个 React Element 在 header 右侧显示的函函数。在 iOS 上会被 `headerRightItems` 覆盖。 |
| headerSearchBarOptions(optional) | `SearchBarProps` | 用于渲染原生搜索栏的选项。你还需要在 `ScrollView`、`FlatList` 等中指定 `contentInsetAdjustmentBehavior="automatic"`。如果没有 `ScrollView`，请指定 `headerTransparent: false`。 |
| headerShadowVisible(optional) | `boolean` | 是否隐藏 header 上的高度阴影（Android）或底部分割线（iOS）。 |
| headerShown(optional) | `boolean` | 是否显示 header。header 默认显示。将其设为 `false` 会隐藏 header。 |
| headerStyle(optional) | StyleProp<{ backgroundColor: [ColorValue](https://reactnative.dev/docs/colors) }\> | header 的样式对象。支持的属性：backgroundColor |
| headerTintColor(optional) | [ColorValue](https://reactnative.dev/docs/colors) | header 的着色颜色。会改变返回按钮和标题的颜色。 |
| headerTitle(optional) | string \| (props: { children: string, tintColor: [ColorValue](https://reactnative.dev/docs/colors) }) => React.ReactNode | 供 header 使用的字符串，或返回 React Element 的函数。默认为屏幕 `title` 或路由名称。传入函数时，它会在 options 对象中以参数形式接收 `tintColor` 和`children`。标题字符串通过 `children` 传入。注意，如果通过传入函数来渲染自定义元素，标题的动画将不会生效。 |
| headerTitleAlign(optional) | `'left' \| 'center'` | 如何对齐 header 标题。在 iOS 以外的平台上默认为 `left`。iOS 上不支持。在 iOS 上它始终为 `center` 且无法更改。 |
| headerTitleStyle(optional) | StyleProp<[Pick](https://www.typescriptlang.org/docs/handbook/utility-types.html#picktype-keys)<[TextStyle](https://reactnative.dev/docs/text-style-props), 'fontFamily' \| 'fontSize' \| 'fontWeight'\> & { color: [ColorValue](https://reactnative.dev/docs/colors) }\> | header 标题的样式对象。支持的属性：fontFamily。fontSize。fontWeight。color |
| headerTransparent(optional) | `boolean \| { android: boolean, ios: boolean, web: boolean }` | 表示导航栏是否为半透明的布尔值。将其设为 `true` 会使 header 绝对定位，并把背景色改为 `transparent`，除非在 `headerStyle` 中指定。传入对象可为每个平台设置不同的值。默认为 `{ ios: true, android: false, web: false }`。在 iOS 上，默认值仅在带 Liquid Glass 的 iOS 26+ 且未设置 header 背景时适用。 |
| headerUserInterfaceStyle(optional) | `'light' \| 'dark'` | 支持平台：iOS。原生 header 的界面样式。默认为导航主题的样式。屏幕可见时，原生 header 不支持更改此选项。仅支持 iOS。 |
| keyboardHandlingEnabled(optional) | `boolean` | 支持平台：iOS。滑动返回上一屏幕时键盘是否应隐藏。默认为 `false`。 |
| navigationBarColor(optional) | [ColorValue](https://reactnative.dev/docs/colors) | 已废弃：对于所有目标为 Android SDK 35 或更高的应用，默认启用 edge-to-edge。此 prop 将来可能被移除。参见：https://developer.android.com/about/versions/15/behavior-changes-15#ux。支持平台：Android。设置导航栏颜色。默认为初始导航栏颜色。 |
| navigationBarHidden(optional) | `boolean` | 支持平台：Android。设置导航栏的可见性。默认为 `false`。 |
| navigationBarTranslucent(optional) | `boolean` | 已废弃：对于所有目标为 Android SDK 35 或更高的应用，默认启用 edge-to-edge。此 prop 将来可能被移除。参见：https://developer.android.com/about/versions/15/behavior-changes-15#ux。支持平台：Android。表示内容是否应在导航栏后方可见的布尔值。默认为 `false`。 |
| orientation(optional) | `ScreenProps[screenOrientation]` | 屏幕使用的显示方向。支持的值："default" - 在 iOS 上解析为 "all" 但不包含 "portrait_down"。在 Android 上，这会让系统决定最佳方向。"all"：允许所有方向。"portrait"：允许竖向方向。"portrait_up"：允许正立竖向方向。"portrait_down"：允许倒立竖向方向。"landscape"：允许横向方向。"landscape_left"：允许左横向方向。"landscape_right"：允许右横向方向。仅支持 iOS 和 Android。 |
| presentation(optional) | [Exclude](https://www.typescriptlang.org/docs/handbook/utility-types.html#excludeuniontype-excludedmembers)<ScreenProps[stackPresentation], 'push'\> \| 'card' | 屏幕应如何呈现。支持的值："card"：新屏幕会被推入堆栈，这意味着 iOS 上默认动画为从侧面滑入，Android 上的动画会因 OS 版本和主题而异。"modal"：新屏幕会以模态方式呈现。这也允许在屏幕内渲染嵌套堆栈。"transparentModal"：新屏幕会以模态方式呈现，但另外，上一屏幕会保留，以便在屏幕有半透明背景时仍能看到下方内容。"containedModal"：在 iOS 上将使用 "UIModalPresentationCurrentContext" 模态样式，在 Android 上会回退到 "modal"。"containedTransparentModal"：在 iOS 上将使用 "UIModalPresentationOverCurrentContext" 模态样式，在 Android 上会回退到 "transparentModal"。"fullScreenModal"：在 iOS 上将使用 "UIModalPresentationFullScreen" 模态样式，在 Android 上会回退到 "modal"。"formSheet"：在 iOS 上将使用 "UIModalPresentationFormSheet" 模态样式，在 Android 上会回退到 "modal"。"pageSheet"：在 iOS 上将使用 "UIModalPresentationPageSheet" 模态样式，在 Android 上会回退到 "modal"。仅支持 iOS 和 Android。 |
| scrollEdgeEffects(optional) | `{ bottom: ScrollEdgeEffect, left: ScrollEdgeEffect, right: ScrollEdgeEffect, top: ScrollEdgeEffect }` | 支持平台：仅 iOS，仅支持 ios 26 及更高版本。为 _content ScrollView_（屏幕第一层后代链中存在的那个 ScrollView）配置滚动边缘效果。根据设置的值，它会在 ScrollView 的指定边缘模眯位于某些 UI 元素（header 条目、搜索栏）下方的滚动内容。在嵌套容器中设置时（即 Native Bottom Tabs 内的 Native Stack，或反之），ScrollView 只会使用最内层容器的配置。**Note:** 同时使用 `headerBlurEffect` 和 `scrollEdgeEffects`（>= iOS 26）可能导致效果重叠。可以为每个边缘单独配置边缘效果。目前支持以下值：`automatic` - 自动滚动边缘效果样式，`hard` - 带硬切分和分割线的滚动边缘效果，`soft` - 软边缘滚动边缘效果，`hidden` - 无滚动边缘效果。每个边缘默认为 `automatic`。 |
| sheetAllowedDetents(optional) | `number[] \| 'fitToContents'` | 描述 sheet 可以停留的高度。仅在 `presentation` 设为 `formSheet` 时生效。高度应描述为屏幕高度 / 最大 detent 高度的比例（`[0, 1]` 区间中的数字）。你可以传入一个升序的值数组，每个值定义一个允许的 sheet detent。iOS 接受任意数量的 detents，而 **Android 限制为三个**。也可以指定 `fitToContents` 字面量，意在把 sheet 高度设为其内容的高度。注意，数组 **必须** 按升序排列。此不变式只在开发模式下验证，违反时会报错。**Android 的数组中最多只能有 3 个值** —— 除前三个值之外的多余值会被忽略。默认为 `[1.0]`。 |
| sheetCornerRadius(optional) | `number` | sheet 将尝试使用的圆角半径。仅在 `presentation` 设为 `formSheet` 时生效。如果设为非负值，它会尝试用提供的半径渲染 sheet，否则应用系统默认值。如果未设置，则使用系统默认值。 |
| sheetElevation(optional) | `number` | 支持平台：Android。描述 sheet 高度（elevation）的整数值，影响 sheet 顶部边缘的阴影。不是动态的 —— 组件渲染后再更改不会有效果。默认为 `24`。 |
| sheetExpandsWhenScrolledToEdge(optional) | `boolean` | 支持平台：iOS。滑动时 sheet 是否应展开到更大的 detent。仅在 `presentation` 设为 `formSheet` 时生效。默认为 `true`。 |
| sheetGrabberVisible(optional) | `boolean` | 支持平台：iOS。表示 sheet 是否在顶部显示 grabber 的布尔值。仅在 `presentation` 设为 `formSheet` 时生效。默认为 `false`。 |
| sheetInitialDetentIndex(optional) | `number \| 'last'` | 打开后 sheet 应展开到的 detent 索引。仅在 `stackPresentation` 设为 `formSheet` 时生效。如果指定的索引超出 `sheetAllowedDetents` 数组范围，在开发环境中会抛出错误，在生产环境中该值会被重置为默认值。此外还提供 `last` 值，设置后 sheet 初始会展开到最后一个（最大）detent。默认为 `0` —— 表示 detents 数组中的第一个 detent。 |
| sheetLargestUndimmedDetentIndex(optional) | `number \| 'none' \| 'last'` | 其下方视图不会被变暗的最大 sheet detent。仅在 `presentation` 设为 `formSheet` 时生效。此 prop 可以设为数字，表示 `sheetAllowedDetents` 数组中不会在 sheet 下方显示变暗视图的 detent 索引。此外还提供以下选项：`none` - 所有 detent 层级都会有变暗视图，`last` - 任何 detent 层级都不会有变暗视图。在 iOS 上，原生实现可能会在不显式改变 detent 层级的情况下调整 sheet 大小，例如键盘出现时。如果调整后 sheet 超过通常情况会应用变暗视图的高度 —— 即使 detent 实际未改变，也会应用变暗视图。默认为 `none`，表示变暗视图应始终存在。 |
| sheetResizeAnimationEnabled(optional) | `boolean` | 支持平台：Android。当使用 `fitToContents` 的 sheet 内容尺寸变化时，是否应使用默认原生动画。设为 `true` 时，sheet 使用内部逻辑在进入、退出或内容更新期间同步尺寸更新和位移动画。这确保标准静态内容挂载/卸载时的平滑过渡。设为 `false` 时，内部的动画与位移逻辑会被忽略。这允许 sheet 根据开发者提供的内容当前尺寸动态调整其大小，从而实现自定义的 resizing 动画。默认为 `true`。 |
| sheetShouldOverflowTopInset(optional) | `boolean` | 支持平台：Android。sheet 内容是否应渲染在状态栏或显示屏开孔后方。设为 `true` 时，sheet 会延伸到 stack 的物理边缘，使内容可以在状态栏或显示屏开孔后方可见。sheetAllowedDetents 中的 detent 比例会相对整个 stack 高度测量。设为 `false` 时，sheet 的布局会受顶部 inset 限制，detent 比例则相对调整后的高度（不含顶部 inset）测量。这意味着 sheetAllowedDetents 的 sheet 高度会因这个 prop 而不同。默认为 `false`。 |
| statusBarAnimation(optional) | `ScreenProps[statusBarAnimation]` | 支持平台：android、iOS。设置状态栏动画（类似 `StatusBar` 组件）。在 Android 上，设置 `fade` 或 `slide` 会设置状态栏颜色的过渡。在 iOS 上，此选项适用于状态栏的外观动画。需要在 `Info.plist` 文件中设置 `View controller-based status bar appearance -> YES`（或移除该配置）。iOS 上默认为 `fade`，Android 上默认为 `none`。仅支持 Android 和 iOS。 |
| statusBarBackgroundColor(optional) | [ColorValue](https://reactnative.dev/docs/colors) | 已废弃：对于所有目标为 Android SDK 35 或更高的应用，默认启用 edge-to-edge。此 prop 将来可能被移除。参见：https://developer.android.com/about/versions/15/behavior-changes-15#ux。支持平台：Android。设置状态栏颜色（类似 `StatusBar` 组件）。默认为初始状态栏颜色。 |
| statusBarHidden(optional) | `boolean` | 支持平台：android、iOS。该屏幕上是否应隐藏状态栏。需要在 Info.plist 文件中设置 `View controller-based status bar appearance -> YES`。仅支持 Android 和 iOS。 |
| statusBarStyle(optional) | `ScreenProps[statusBarStyle]` | 支持平台：android、iOS。设置状态栏颜色（类似 `StatusBar` 组件）。需要在 `Info.plist` 文件中设置 `View controller-based status bar appearance -> YES`（或移除该配置）。`auto` 和 `inverted` 仅 iOS 支持。在 Android 上，它们会回退到 `light`。iOS 上默认为 `auto`，Android 上默认为 `light`。仅支持 Android 和 iOS。 |
| statusBarTranslucent(optional) | `boolean` | 已废弃：对于所有目标为 Android SDK 35 或更高的应用，默认启用 edge-to-edge。此 prop 将来可能被移除。参见：https://developer.android.com/about/versions/15/behavior-changes-15#ux。支持平台：Android。设置状态栏的半透明程度。默认为 `false`。 |
| title(optional) | `string` | 可在 header 中作为 `headerTitle` 回退值显示的字符串。 |
| unstable_headerLeftItems(optional) | (props: NativeStackHeaderItemProps) => [NativeStackHeaderItem[]](https://docs.expo.dev/versions/latest/sdk/router.md#nativestackheaderitem) | 支持平台：iOS。返回一个条目数组以在 header 左侧显示的函数。会覆盖 `headerLeft`。这是一个不稳定的 API，将来可能变化。 |
| unstable_headerRightItems(optional) | (props: NativeStackHeaderItemProps) => [NativeStackHeaderItem[]](https://docs.expo.dev/versions/latest/sdk/router.md#nativestackheaderitem) | 支持平台：iOS。返回一个条目数组以在 header 右侧显示的函数。会覆盖 `headerRight`。这是一个不稳定的 API，将来可能变化。 |
| unstable_nativeProps(optional) | `NativeStackNativeProps` | 支持平台：Android、iOS。传给 `react-native-screens` 中底层原生 stack 实现的 props。用它来配置 Expo Router 未直接暴露的 props。注意：这会覆盖 Expo Router 设置的任何其他 props，可能导致意外的行为。注意：这是一个不稳定的 API，可能在次要版本中变化或被移除。 |
| unstable_sheetFooter(optional) | `() => React.ReactNode` | 支持平台：Android。可与 formSheet stack 呈现样式一起使用的 footer 组件。提供此选项是因为受实现细节限制，仅用 JS 代码实现此类布局可能存在问题。注意，此 prop 被标记为不稳定，可能存在破坏性变更（包括移除），特别是在我们找到能直接以 JS 实现它的方案时。 |

`headerBackIcon(optional)` 的示例 1：

```js
headerBackIcon: {
  type: 'image',
  source: require('./back-icon.png'),
}
```

### `NativeStackNavigationProp`

支持平台：Android、iOS、tvOS、Web。

字面量类型：`union`

可选值：NavigationProp<ParamList, RouteName, [NavigatorID](https://reactnavigation.org/docs/custom-navigators/#type-checking-navigators), [StackNavigationState](./router.md#stacknavigationstate)<ParamList\>, [NativeStackNavigationOptions](https://reactnavigation.org/docs/native-stack-navigator#options), [NativeStackNavigationEventMap](./router.md#nativestacknavigationeventmap)\> | `StackActionHelpers<ParamList>`

### `NativeStackOptionsArgs`

支持平台：Android、iOS、tvOS、Web。

类型：[Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<NativeStackScreenProps<ParamList, RouteName, [NavigatorID](https://reactnavigation.org/docs/custom-navigators/#type-checking-navigators)\>, 'route'\> 扩展如下：

| Property | Type | Description |
| --- | --- | --- |
| route | `DescriptorRouteProp<ParamList, RouteName>` | - |
| theme | `Theme` | - |

### `NativeStackViewState`

支持平台：Android、iOS、tvOS、Web。

类型：[Pick](https://www.typescriptlang.org/docs/handbook/utility-types.html#picktype-keys)<[StackNavigationState](./router.md#stacknavigationstate)<ParamListBase\>, 'index' | 'routes'\>

`NativeStackView` 所消费的 navigator 级状态。

`index` 之后的路由是已预取的，并以原生分离的方式渲染。

### `NavigationAction`

支持平台：Android、iOS、tvOS、Web。

类型：[Readonly](https://www.typescriptlang.org/docs/handbook/utility-types.html#readonlytype)<{ payload: object, source: string, target: string, type: string }\>

### `NavigationState`

支持平台：Android、iOS、tvOS、Web。

类型：[Readonly](https://www.typescriptlang.org/docs/handbook/utility-types.html#readonlytype)<{ history: unknown[], index: number, key: string, routeKeySeq: number, routeNames: [Extract[]](https://www.typescriptlang.org/docs/handbook/utility-types.html#extracttype-union), routes: NavigationRoute[], stale: false, type: string }\>

### `NavigationTransitionMode`

支持平台：Android、iOS、tvOS、Web。

字面量类型：`string`

可选值：`'always'` | `'never'` | `'preload-only'`

### `PickPartial`

支持平台：Android、iOS、tvOS、Web。

字面量类型：`union`

输入键列表会变为可选，其他内容保持不变。

可选值：[Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<T, K\> | [Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<[Pick](https://www.typescriptlang.org/docs/handbook/utility-types.html#picktype-keys)<T, K\>\>

### `PreventRemoveOptions`

支持平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| preventInPreloadedRoutes(optional) | `boolean` | 屏幕处于预取状态时，移除阻止是否仍保持生效。默认：`false` |

### `RedirectConfig`

支持平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| destination | `string` | - |
| destinationContextKey | `string` | - |
| external(optional) | `boolean` | - |
| methods(optional) | `string[]` | - |
| permanent(optional) | `boolean` | - |
| source | `string` | - |

### `RelativePathString`

支持平台：Android、iOS、tvOS、Web。

字面量类型：`union`

可选值：`./{string}` | `../{string}` | `'..'`

### `ResultState`

支持平台：Android、iOS、tvOS、Web。

类型：PartialState<[NavigationState](https://reactnavigation.org/docs/navigation-state)\> 扩展如下：

| Property | Type | Description |
| --- | --- | --- |
| state(optional) | [ResultState](./router.md#resultstate) | - |

### `RoutePath`

支持平台：Android、iOS、tvOS、Web。

类型：[Exclude](https://www.typescriptlang.org/docs/handbook/utility-types.html#excludeuniontype-excludedmembers)<Extract[pathname], [RelativePathString](./router.md#relativepathstring) | [ExternalPathString](./router.md#externalpathstring)\>

### `Router`

支持平台：Android、iOS、tvOS、Web。

类型：`RouterType<State>` 扩展如下：

| Property | Type | Description |
| --- | --- | --- |
| actionCreators(optional) | `ActionCreators<Action>` | 该 router 的 action creators。 |
| getBrowserHistoryForAction(optional) | (previous: State, next: State, action: Action) => [RouterBrowserHistoryAction](./router.md#routerbrowserhistoryaction) \| undefined | 选择已接受的 action 如何改变浏览器历史。例如 Stack 的 PUSH 返回 `{ type: 'push' }`，因此浏览器 Back 可以回到上一屏幕。`extendRouter` 在 `normalizeState` 之后调用它。其返回值会替换基础 router 的任何指示；`undefined` 会更新当前浏览器条目而不新增条目。 |
| getBrowserHistoryForRouteFocus(optional) | (previous: State, next: State, childAction?: [RouterBrowserHistoryAction](./router.md#routerbrowserhistoryaction)) => [RouterBrowserHistoryAction](./router.md#routerbrowserhistoryaction) \| undefined | 当子级内部的导航也改变了其父级时，调整浏览器历史。例如，在打开的抽屉内 push Details 会关闭抽屉：返回 `replace` 以复用抽屉的浏览器条目来表示 Details。返回 `undefined` 则保留子级的选择。 |
| getStateForAction | (state: State, action: Action, options: [RouterConfigOptions](./router.md#routerconfigoptions)) => [RouterActionResult](./router.md#routeractionresult)<State\> \| [Unhandled](./router.md#unhandled) \| null | 接收当前 state 和 action，返回新的 state 和受影响的 route key。如果无法处理该 action，返回 `RouterActionHandling.Unhandled`。返回 `null` 已废弃。使用 `isActionHandled` 检查结果。自定义 router 必须显式处理 `ROUTE_NAMES_CHANGED`，以在其声明的路由变化时持久地调和状态。 |
| getStateForDeclaredRoutes | `(state: State, routeNames: string[]) => State` | 接收当前 state 和 navigator 声明的 route names，返回在 `ROUTE_NAMES_CHANGED` 被调和之前要渲染的 state。这是渲染阶段的回退，不是状态变更。未移除任何内容时返回 `state`；当没有可聚焦的声明路由时，将 `index` 设为 `-1`。此函数仅在开发环境中、路由文件被移除时被调用。 |
| getStateForRouteFocus | `(state: State, key: string) => State` | 接收当前 state 和路由的 key，返回该路由已聚焦的新 state |
| normalizeState(optional) | `(state: State) => State` | 在返回的 state 上恢复 router 的不变式（例如预取标记）。`extendRouter` 会将它应用于它创建的 router 返回的每个 state；`useNavigationBuilder` 不会调用它。它必须是幂等的，且不得改变 state 的 `type`。 |
| shouldActionChangeFocus | `(action: NavigationAction) => boolean` | 该 action 是否也应改变父 navigator 中的聚焦 |

### `RouterActionContext`

支持平台：Android、iOS、tvOS、Web。

字面量类型：`union`

可选值：[RouterConfigOptions](./router.md#routerconfigoptions) | [Pick](https://www.typescriptlang.org/docs/handbook/utility-types.html#picktype-keys)<[RouterExtensionContext](./router.md#routerextensioncontext)<State, Action, Options\>, 'baseRouter' | 'options' | 'nextKey'\>

### `RouterActionDispatchedMark`

支持平台：Android、iOS、tvOS、Web。

类型：[BaseRouterPerformanceMark](./router.md#baserouterperformancemark)<'expo-router:action-dispatched', [RouterActionMarkDetail](./router.md#routeractionmarkdetail)\>

一个导航 action 改变了导航状态。

### `RouterActionEnqueuedMark`

支持平台：Android、iOS、tvOS、Web。

类型：[BaseRouterPerformanceMark](./router.md#baserouterperformancemark)<'expo-router:action-enqueued', [Pick](https://www.typescriptlang.org/docs/handbook/utility-types.html#picktype-keys)<[RouterActionMarkDetail](./router.md#routeractionmarkdetail), 'actionId'\>\>

Expo Router 收到一个导航 action，尚未对其做 reduce。如果该 action 改变了导航状态，会随后出现具有相同 `actionId` 的 `expo-router:action-dispatched` 标记。

### `RouterActionReducer(state, action, context)`

支持平台：Android、iOS、tvOS、Web。

对单个 action 做 reduce。返回结果以处理该 action，返回 `RouterActionHandling.Delegate` 让基础 router 处理，或返回 `RouterActionHandling.Unhandled` 使其保持未处理。

| Parameter | Type |
| --- | --- |
| `state` | `State` |
| `action` | `Action` |
| `context` | [RouterActionContext](./router.md#routeractioncontext)<State, Action, Options\> |

返回：

[RouterActionResult](./router.md#routeractionresult)<State\> | [RouterActionHandling](./router.md#routeractionhandling) | null | undefined

### `RouterActionResult`

支持平台：Android、iOS、tvOS、Web。

减少一个导航 action 的结果。

| Property | Type | Description |
| --- | --- | --- |
| affectedRouteKey | `string \| undefined` | 受该 action 影响的路由的 key。 |
| browserHistory(optional) | [RouterBrowserHistoryAction](./router.md#routerbrowserhistoryaction) | 此 action 如何改变浏览器历史：`push` 新增一个条目，`pop` 后退，`replace`（或省略）更新当前条目。例如，push Details 返回 `{ type: 'push' }`；Back 返回 `{ type: 'pop', count: 1 }`。仅在导航成功时应用。恢复浏览器条目不会新增另一个条目。 |
| state | `State` | 该 action 产生的导航状态。 |

### `RouterBrowserHistoryAction`

支持平台：Android、iOS、tvOS、Web。

router 用于将已接受的 action 与浏览器历史同步的指示。

类型：形如下方的 `object`：

| Property | Type | Description |
| --- | --- | --- |
| type | `'push'` | - |

或形如下方的 `object`：

| Property | Type | Description |
| --- | --- | --- |
| type | `'replace'` | - |

或形如下方的 `object`：

| Property | Type | Description |
| --- | --- | --- |
| count | `number` | 对于没有已跟踪浏览器条目的目标（例如初始锚点）的回退计数。 |
| target(optional) | `{ navigatorKey: string, routeKey: string }` | 在已跟踪的条目中查找目标，包括嵌套 navigator 创建的条目。 |
| type | `'pop'` | - |

### `RouterConfigOptions`

支持平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| routeGetIdList | `Record<string, (options: { params: Record<string, any> }) => string \| undefined \| undefined>` | - |
| routeNames | `string[]` | - |

### `RouterExtension(context)`

支持平台：Android、iOS、tvOS、Web。

返回要合并到基础 router 之上的 router 成员。省略的成员从基础 router 继承，包括 `actionCreators`：返回一个合并后的对象以添加 action creators 而不是替换它们。被继承的 `normalizeState` 在扩展后的 state 类型上运行，因此如果基础的不适用，改变 state 类型的扩展应返回自己的。

| Parameter | Type |
| --- | --- |
| `context` | [RouterExtensionContext](./router.md#routerextensioncontext)<State, Action, Options\> |

返回：

[Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<[RouterExtensionMembers](./router.md#routerextensionmembers)<State, Action\>\>

### `RouterExtensionContext`

支持平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| baseRouter | [Router](https://reactnavigation.org/docs/custom-routers)<State, Action\> & { } | 被扩展的 router。把它委托给它，或为该扩展不处理的任何内容返回 `RouterActionHandling.Delegate`。它按扩展后的 state 和 actions 类型化；它无法识别的 action 会返回 `RouterActionHandling.Unhandled`。使用 `isActionHandled` 检测 router 是否处理了该 action。 |
| options | `Options` | navigator 传给 router 工厂的选项。 |
| nextKey | `(name: string) => string` | 为正在 reduce 或聚焦的 state 生成下一个 route key。`routeKeySeq` 会为你跟踪，并盖在返回的 state 上。 |

### `RouterExtensionMembers`

支持平台：Android、iOS、tvOS、Web。

`extendRouter` 扩展返回的 router 成员。其 `getStateForAction` 也可以返回 `RouterActionHandling.Delegate` 以让基础 router 处理该 action。

类型：[Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<[Router](https://reactnavigation.org/docs/custom-routers)<State, Action\>, 'getStateForAction'\> 扩展如下：

| Property | Type | Description |
| --- | --- | --- |
| getStateForAction | (state: State, action: Action, options: [RouterConfigOptions](./router.md#routerconfigoptions)) => [RouterActionHandling](./router.md#routeractionhandling) \| [RouterActionResult](./router.md#routeractionresult)<State\> \| null | - |

### `RouterExtensionOptions`

支持平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| type(optional) | `NonNullable<State[type]>` | router 的 `type`，也会盖在其聚焦或 reduce 的 state 上。默认为基础 router 的 type。 |

### `RouterFactory(options)`

支持平台：Android、iOS、tvOS、Web。

具有不同 `State` 类型的两个实例不能相互赋值，因为 `Router` 根据 `State` 有条件地要求 `type`。应将一个应接受任意 router 的工厂标注为函数类型，如 `extendRouter` 所做的那样。

| Parameter | Type |
| --- | --- |
| `options` | `RouterOptions` |

返回：

[Router](https://reactnavigation.org/docs/custom-routers)<State, Action\>

### `RouterPageBlurredMark`

支持平台：Android、iOS、tvOS、Web。

类型：[BaseRouterPerformanceMark](./router.md#baserouterperformancemark)<'expo-router:page-blurred', [RouterPageMarkDetail](./router.md#routerpagemarkdetail)\>

一个已聚焦的屏幕失去了焦点。

### `RouterPageFocusedMark`

支持平台：Android、iOS、tvOS、Web。

类型：[BaseRouterPerformanceMark](./router.md#baserouterperformancemark)<'expo-router:page-focused', [RouterPageMarkDetail](./router.md#routerpagemarkdetail)\>

一个屏幕在其内容提交后获得了焦点。

### `RouterPagePreloadedMark`

支持平台：Android、iOS、tvOS、Web。

类型：[BaseRouterPerformanceMark](./router.md#baserouterperformancemark)<'expo-router:page-preloaded', [RouterPageMarkDetail](./router.md#routerpagemarkdetail)\>

作为预取（例如 `router.prefetch()`）的一部分渲染且未聚焦的屏幕。如果用户随后导航到它，Expo Router 会记录 `expo-router:page-focused`。

### `RouterPageRemovedMark`

支持平台：Android、iOS、tvOS、Web。

类型：[BaseRouterPerformanceMark](./router.md#baserouterperformancemark)<'expo-router:page-removed', [RouterPageMarkDetail](./router.md#routerpagemarkdetail)\>

一个屏幕已卸载，或其路由信息发生变化。

### `RouterPerformanceMark`

支持平台：Android、iOS、tvOS、Web。

字面量类型：`union`

Expo Router 记录的任何性能标记。检查 `name` 以缩窄 `detail` 的类型。

可选值：[RouterPagePreloadedMark](./router.md#routerpagepreloadedmark) | [RouterPageFocusedMark](./router.md#routerpagefocusedmark) | [RouterPageBlurredMark](./router.md#routerpageblurredmark) | [RouterPageRemovedMark](./router.md#routerpageremovedmark) | [RouterActionEnqueuedMark](./router.md#routeractionenqueuedmark) | [RouterActionDispatchedMark](./router.md#routeractiondispatchedmark)

### `RouterPerformanceMarkByName`

支持平台：Android、iOS、tvOS、Web。

类型：[Extract](https://www.typescriptlang.org/docs/handbook/utility-types.html#extracttype-union)<[RouterPerformanceMark](./router.md#routerperformancemark), { name: [Name](./router.md#name) }\>

具有给定 `name` 的性能标记类型，例如 `RouterPerformanceMarkByName<'expo-router:page-focused'>`。

### `RouteSource`

支持平台：Android、iOS、tvOS、Web。

字面量类型：`string`

屏幕是在布局中声明的（`<Screen>`/`<NativeTabs.Trigger>`）还是从文件系统推断的。

可选值：`'layout'` | `'filesystem'`

### `ScreenProps`

支持平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| activityEnabled(optional) | `undefined` | 覆盖从 navigator 继承的 React Activity 行为。对于 stack navigator，数字指定在该路由之上需要有多少个屏幕后才隐藏其内容。 |
| dangerouslySingular(optional) | [SingularOptions](https://docs.expo.dev/versions/v58.0.0/sdk/router.md#singularoptions) | - |
| getId(optional) | `({ params }: { params: Record<string, any> }) => string \| undefined` | - |
| listeners(optional) | ScreenListeners<TState, TEventMap\> \| (prop: { navigation: any, route: [RouteProp](https://reactnavigation.org/docs/glossary-of-terms/#route-object)<ParamListBase, string\> }) => ScreenListeners<TState, TEventMap\> | - |
| name(optional) | `string` | 在 Layout 组件内部使用时，name 是必需的。 |
| options(optional) | `TOptions \| (prop: { navigation: any, route: DescriptorRouteProp<ParamListBase, string> }) => TOptions` | - |

### `SearchOrHash`

支持平台：Android、iOS、tvOS、Web。

字面量类型：`union`

可选值：`?{string}` | `#{string}`

### `SingularOptions`

支持平台：Android、iOS、tvOS、Web。

类型：`boolean` 或形如下方的 `object`：

#### `` (name, params) => `string | undefined` ``

| Parameter | Type | Description |
| --- | --- | --- |
| name[(index signature)](https://www.typescriptlang.org/docs/handbook/2/objects.html#index-signatures) | `string` | - |
| params[(index signature)](https://www.typescriptlang.org/docs/handbook/2/objects.html#index-signatures) | `UnknownOutputParams` | - |

### `SitemapType`

支持平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| children | [SitemapType[]](https://docs.expo.dev/versions/latest/sdk/router.md#sitemaptype) | - |
| contextKey | `string` | - |
| filename | `string` | - |
| href | string \| [Href](https://docs.expo.dev/versions/v58.0.0/sdk/router.md#hreft) | - |
| isGenerated | `boolean` | - |
| isInternal | `boolean` | - |

### `StackActionType`

支持平台：Android、iOS、tvOS、Web。

类型：形如下方的 `object`：

| Property | Type | Description |
| --- | --- | --- |
| payload | `{ name: string, params: object, state: RouteState }` | - |
| source(optional) | `string` | - |
| target(optional) | `string` | - |
| type | `'REPLACE'` | - |

或形如下方的 `object`：

| Property | Type | Description |
| --- | --- | --- |
| payload | `{ name: string, params: object, state: RouteState }` | - |
| source(optional) | `string` | - |
| target(optional) | `string` | - |
| type | `'PUSH'` | - |

或形如下方的 `object`：

| Property | Type | Description |
| --- | --- | --- |
| payload | `{ count: number }` | - |
| source(optional) | `string` | - |
| target(optional) | `string` | - |
| type | `'POP'` | - |

或形如下方的 `object`：

| Property | Type | Description |
| --- | --- | --- |
| source(optional) | `string` | - |
| target(optional) | `string` | - |
| type | `'POP_TO_TOP'` | - |

或形如下方的 `object`：

| Property | Type | Description |
| --- | --- | --- |
| payload | `{ merge: boolean, name: string, params: object, state: RouteState }` | - |
| source(optional) | `string` | - |
| target(optional) | `string` | - |
| type | `'POP_TO'` | - |

或形如下方的 `object`：

| Property | Type | Description |
| --- | --- | --- |
| payload | `{ routeNames: string[] }` | - |
| type | `'REMOVE_ROUTES'` | - |

### `StackNavigationState`

支持平台：Android、iOS、tvOS、Web。

类型：[NavigationState](https://reactnavigation.org/docs/navigation-state)<ParamList\> 扩展如下：

| Property | Type | Description |
| --- | --- | --- |
| type(optional) | `'stack'` | router 的类型，这里即 stack。 |

### `StackRouterOptions`

支持平台：Android、iOS、tvOS、Web。

类型：`DefaultRouterOptions`

### `StandardNavigatorEmit(event)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `event` | `[]` |

返回：

`void`

### `StandardNavigatorEventMapBase`

支持平台：Android、iOS、tvOS、Web。

类型：`Record<string, { canPreventDefault: boolean, data: object | undefined }>`

### `StandardUseNavigationBuilderOptions`

支持平台：Android、iOS、tvOS、Web。

类型：[DefaultNavigatorOptions](https://reactnavigation.org/docs/custom-navigators/#type-checking-navigators)<ParamListBase, string | undefined, State, NavigatorOptions, EventMap, any\>

### `TabActionType`

支持平台：Android、iOS、tvOS、Web。

类型：形如下方的 `object`：

| Property | Type | Description |
| --- | --- | --- |
| payload | `{ name: string, params: object, state: RouteState }` | - |
| source(optional) | `string` | - |
| target(optional) | `string` | - |
| type | `'JUMP_TO'` | - |

或形如下方的 `object`：

| Property | Type | Description |
| --- | --- | --- |
| payload | `{ name: string, params: object, state: RouteState }` | - |
| source(optional) | `string` | - |
| target(optional) | `string` | - |
| type | `'REPLACE'` | - |

或形如下方的 `object`：

| Property | Type | Description |
| --- | --- | --- |
| payload | `{ name: string, params: object, state: RouteState }` | - |
| source(optional) | `string` | - |
| target(optional) | `string` | - |
| type | `'PUSH'` | - |

### `TabNavigationState`

支持平台：Android、iOS、tvOS、Web。

类型：[Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<[NavigationState](https://reactnavigation.org/docs/navigation-state)<ParamList\>, 'history'\> 扩展如下：

| Property | Type | Description |
| --- | --- | --- |
| history(optional) | `undefinedarray` | 先前访问过的 route key 列表。 |
| type(optional) | `'tab'` | router 的类型，这里即 tab。 |

### `TabRouterOptions`

支持平台：Android、iOS、tvOS、Web。

类型：`DefaultRouterOptions` 扩展如下：

| Property | Type | Description |
| --- | --- | --- |
| backBehavior(optional) | [BackBehavior](router/native-tabs.md#backbehavior) | 控制返回行为。`firstRoute` - 返回第一个定义的路由。`initialRoute` - 返回到 `initialRouteName` 中的路由。`order` - 返回到聚焦路由之前定义的路由。`history` - 返回上次访问的路由；如果同一路由被访问多次，较早的条目会从历史中丢弃。`fullHistory` - 返回上次访问的路由；与 `history` 不同，不会丢弃重复条目 —— 与网页行为一致。`none` - 不处理返回 |

### `Theme`

支持平台：Android、iOS、tvOS、Web。

类型：`NativeTheme`

## Config plugin 类型

### `AsyncRouteOption`

支持平台：Android、iOS、tvOS、Web。

字面量类型：`union`

控制是否启用异步路由。`'development'` 和 `'production'` 仅在该环境下启用。生产环境的异步路由仅在 Web 上可用。

可选值：`'development'` | `'production'` | `boolean`

### `HttpMethod`

支持平台：Android、iOS、tvOS、Web。

字面量类型：`string`

重定向或重写规则可以匹配的 HTTP 方法。

可选值：`'GET'` | `'POST'` | `'PUT'` | `'DELETE'` | `'PATCH'` | `'OPTIONS'` | `'HEAD'`

### `PageHeadersConfig`

支持平台：Android、iOS、tvOS、Web。

应用于匹配某路径的路由的响应 header。

| Property | Type | Description |
| --- | --- | --- |
| headers | `Record<string, string \| string[]>` | 应用于匹配路径的响应 header。 |
| source | `string` | 用于匹配要使 header 生效的路径。 |

### `RedirectConfig`

支持平台：Android、iOS、tvOS、Web。

从一个路由到另一个路由的静态重定向。

| Property | Type | Description |
| --- | --- | --- |
| destination | `string` | 此路由应重定向到的目标文件路径。 |
| methods(optional) | [HttpMethod[]](https://docs.expo.dev/versions/latest/sdk/router.md#httpmethod) | 应该被重定向的 HTTP 方法。省略则重定向所有方法。 |
| permanent(optional) | `boolean` | 重定向是永久性的（301 或 308）还是临时的（302 或 307）。默认：`false` |
| source | `string` | 此路由应从中重定向的先前文件路径。 |

### `RewriteConfig`

支持平台：Android、iOS、tvOS、Web。

从一个路由到另一个路由的静态重写。

| Property | Type | Description |
| --- | --- | --- |
| destination | `string` | 此路由应重写到的目标文件路径。 |
| methods(optional) | [HttpMethod[]](https://docs.expo.dev/versions/latest/sdk/router.md#httpmethod) | 应该被重写的 HTTP 方法。省略则重写所有方法。 |
| source | `string` | 应该被重写的先前文件路径。 |

## 枚举

### `RouterActionHandling`

支持平台：Android、iOS、tvOS、Web。

router 的 `getStateForAction` 在它自己不产生结果时返回的内容。

#### `Delegate`

`RouterActionHandling.Delegate = "DELEGATE"`

让基础 router 处理该 action。只有 `extendRouter` 扩展或 `extendRouterActions` 的 reducer 可以返回它。

#### `Unhandled`

`RouterActionHandling.Unhandled = "UNHANDLED"`

使该 action 保持未处理，因此 navigator 会忽略它。
