---
source_url: https://docs.expo.dev/versions/latest/sdk/router/native-tabs
source_hash: sha256:f24a510c5fbab681bd1d9198ad7f1c7fd7b45c232d16ae855c66429d5e749cef
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Router Native tabs

一个提供原生 tabs 布局的 Expo Router 子模块。

Android、iOS、tvOS、Web，已包含在 Expo Go 中

推荐版本：~58.0.34

`expo-router/native-tabs` 是 `expo-router` 的子模块，导出的组件用于借助平台原生的系统标签栏构建 tabs 布局。

> 关于原生与 Web 应用的文件式路由库的更多信息，请参阅 [Expo Router](../router.md) 参考。

## 安装

要在项目中使用 `expo-router/native-tabs`，你需要在项目中安装 `expo-router`。请按照 Expo Router 安装指南中的步骤操作：

[安装 Expo Router](../../../../router/installation.md) — 了解如何在项目中安装 Expo Router。

## 在应用配置中配置

如果你使用[默认](https://docs.expo.dev/more/create-expo.md#--template)模板创建新项目，`expo-router` 的 [config plugin](https://docs.expo.dev/config-plugins/introduction.md)（配置插件）已在应用配置中配置好。

### 带 config plugin 的 app.json 示例

```json app.json
{
  "expo": {
    "plugins": ["expo-router"]
  }
}
```

## 用法

要了解如何在 Expo Router 中使用原生 tabs，请阅读原生 tabs 指南：

[Native tabs](https://docs.expo.dev/router/advanced/native-tabs.md) — 了解如何在 Expo Router 应用中使用原生 tabs。

## API

```js
import { NativeTabs } from 'expo-router/native-tabs';
```

## 组件

### `NativeTabs`

支持平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[NativeTabsProps](./native-tabs.md#nativetabsprops)\>

用于创建原生 tabs 布局的组件。

示例

```tsx app/_layout.tsx
import { NativeTabs } from 'expo-router/native-tabs';

export default function Layout() {
  return (
    <NativeTabs>
      <NativeTabs.Trigger name="home" />
      <NativeTabs.Trigger name="settings" />
    </NativeTabs>
  );
}
```

NativeTabsProps

### `activityEnabled`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：`boolean` • 默认值：`false`

为 tab 屏幕启用 React Activity。非活跃的 tab 会被隐藏，同时保留其状态。

### `backBehavior`

支持平台：Android。

可选 • 字面量类型：`string`

使用返回按钮返回时的行为。

可接受的值为：`'none'` | `'history'` | `'initialRoute'`

### `backgroundColor`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：[ColorValue](https://reactnative.dev/docs/colors)

标签栏的背景色。

在 iOS 26 及更高版本上，标签栏背景由系统绘制，该属性不起作用。

### `badgeBackgroundColor`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：[ColorValue](https://reactnative.dev/docs/colors)

标签栏中每个徽标的背景色。

### `badgeTextColor`

支持平台：Android、Web。

可选 • 类型：[ColorValue](https://reactnative.dev/docs/colors)

徽标文字的颜色。

### `blurEffect`

支持平台：iOS。

可选 • 字面量类型：`string`

应用到标签栏的模糊效果。

在 iOS 26 及更高版本上，标签栏背景由系统绘制，该属性不起作用。

可接受的值为：`'none'` | `'light'` | `'dark'` | `'regular'` | `'systemDefault'` | `'prominent'` | `'extraLight'` | `'systemUltraThinMaterial'` | `'systemThinMaterial'` | `'systemMaterial'` | `'systemThickMaterial'` | `'systemChromeMaterial'` | `'systemUltraThinMaterialLight'` | `'systemThinMaterialLight'` | `'systemMaterialLight'` | `'systemThickMaterialLight'` | `'systemChromeMaterialLight'` | `'systemUltraThinMaterialDark'` | `'systemThinMaterialDark'` | `'systemMaterialDark'` | `'systemThickMaterialDark'` | `'systemChromeMaterialDark'`

### `disableHiddenAnimation`

支持平台：iOS 18+。

可选 • 类型：`boolean` • 默认值：`false`

当设为 `true` 时，`hidden` 变化时标签栏会无动画地隐藏和显示。

### `disableIndicator`

支持平台：Android。

可选 • 类型：`boolean`

禁用标签栏的活跃指示器。

### `disableTransparentOnScrollEdge`

支持平台：iOS。

可选 • 类型：`boolean`

当设为 `true` 时，滚动到边缘时标签栏不会变为透明。

在 iOS 26 及更高版本上，标签栏背景由系统绘制，该属性不起作用。

### `hidden`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：`boolean` • 默认值：`false`

当设为 `true` 时，隐藏标签栏。

### `iconColor`

支持平台：Android、iOS、tvOS、Web。

可选 • 字面量类型：`union`

标签栏中每个 tab 图标的颜色。

可接受的值为：[ColorValue](https://reactnative.dev/docs/colors) | `{ default: ColorValue | undefined, selected: ColorValue | undefined }`

### `indicatorColor`

支持平台：Android、Web。

可选 • 类型：[ColorValue](https://reactnative.dev/docs/colors)

tab 指示器的颜色。

### `labelStyle`

支持平台：Android、iOS、tvOS、Web。

可选 • 字面量类型：`union`

标签栏中每个 tab 标签的样式。

可接受的值为：StyleProp<[NativeTabsLabelStyle](./native-tabs.md#nativetabslabelstyle)\> | { default: StyleProp<[NativeTabsLabelStyle](./native-tabs.md#nativetabslabelstyle)\>, selected: StyleProp<[NativeTabsLabelStyle](./native-tabs.md#nativetabslabelstyle)\> }

### `labelVisibilityMode`

支持平台：Android。

可选 • 字面量类型：`string`

tab 项标签的可见性模式。

> **参见：** [Material Components 文档](https://github.com/material-components/material-components-android/blob/master/docs/components/BottomNavigation.md#making-navigation-bar-accessible)

可接受的值为：`'auto'` | `'selected'` | `'labeled'` | `'unlabeled'`

### `minimizeBehavior`

支持平台：iOS 26+。

可选 • 字面量类型：`string` • 默认值：`automatic`

指定标签栏的最小化行为。

从 iOS 26 起可用。

目前支持以下值：

-   `automatic` - 解析为系统默认的最小化行为
-   `never` - 标签栏不最小化
-   `onScrollDown` - 向下滚动时标签栏最小化，向上滚回时展开
-   `onScrollUp` - 向上滚动时标签栏最小化，向下滚回时展开

> **参见：** 支持的值与官方 [Apple 文档](https://developer.apple.com/documentation/uikit/uitabbarcontroller/minimizebehavior)一致。

可接受的值为：`'never'` | `'automatic'` | `'onScrollDown'` | `'onScrollUp'`

### `preferredPlacement`

支持平台：iOS 27+。

可选 • 字面量类型：`string`

选择显示侧边栏还是标签栏。未设置 `sidebarAdaptable` 时，该属性也会启用它。

> **参见：** [Apple 文档](https://developer.apple.com/documentation/uikit/uitabbarcontroller/sidebar-swift.class/preferredplacement)

可接受的值为：`'automatic'` | `'sidebar'` | `'tabBar'`

### `rippleColor`

支持平台：Android。

可选 • 类型：[ColorValue](https://reactnative.dev/docs/colors)

按下 tab 时涟漪效果的颜色。

### `screenListeners`

支持平台：Android、iOS、tvOS、Web。

可选 • 字面量类型：`union`

所有 tab 上导航事件的监听器。

支持的事件：

-   `tabPress` - 按下 tab 时调用
-   `focus` - 屏幕获得焦点时调用
-   `blur` - 屏幕失去焦点时调用

示例

```tsx
<NativeTabs
  screenListeners={{
    tabPress: (e) => {
      console.log('Any tab pressed');
    },
  }}
>
  ...
</NativeTabs>
```

可接受的值为：[Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<{ blur: EventListenerCallback<NativeTabNavigationEventMap & EventMapCore<[TabNavigationState](https://reactnavigation.org/docs/custom-navigators/#type-checking-navigators)<ParamListBase\>\>, 'blur', unknown\>, focus: EventListenerCallback<NativeTabNavigationEventMap & EventMapCore<[TabNavigationState](https://reactnavigation.org/docs/custom-navigators/#type-checking-navigators)<ParamListBase\>\>, 'focus', unknown\>, removed: EventListenerCallback<NativeTabNavigationEventMap & EventMapCore<[TabNavigationState](https://reactnavigation.org/docs/custom-navigators/#type-checking-navigators)<ParamListBase\>\>, 'removed', unknown\>, removePrevented: EventListenerCallback<NativeTabNavigationEventMap & EventMapCore<[TabNavigationState](https://reactnavigation.org/docs/custom-navigators/#type-checking-navigators)<ParamListBase\>\>, 'removePrevented', unknown\>, state: EventListenerCallback<NativeTabNavigationEventMap & EventMapCore<[TabNavigationState](https://reactnavigation.org/docs/custom-navigators/#type-checking-navigators)<ParamListBase\>\>, 'state', unknown\>, tabPress: EventListenerCallback<NativeTabNavigationEventMap & EventMapCore<[TabNavigationState](https://reactnavigation.org/docs/custom-navigators/#type-checking-navigators)<ParamListBase\>\>, 'tabPress', false\> }\> | (props: { navigation: any, route: [RouteProp](https://reactnavigation.org/docs/glossary-of-terms/#route-object)<ParamListBase\> }) => ScreenListeners<State, EventMap\>

### `shadowColor`

支持平台：iOS。

可选 • 类型：[ColorValue](https://reactnative.dev/docs/colors)

阴影的颜色。

在 iOS 26 及更高版本上，标签栏背景由系统绘制，该属性不起作用。

> **参见：** [Apple 文档](https://developer.apple.com/documentation/uikit/uibarappearance/shadowcolor)

### `sidebarAdaptable`

支持平台：iOS 18+。

可选 • 类型：`boolean`

当设为 `true` 时，标签栏可以变成侧边栏。侧边栏只在 iPad 上显示，并且在 iOS 27 及更高版本上，会在横屏的大屏 iPhone 机型上显示。

### `tabBarRespectsIMEInsets`

支持平台：Android。

可选 • 类型：`boolean` • 默认值：`false`

当为 `true` 时，标签栏会抬高到键盘（输入法编辑器，即 IME）之上，而不是被键盘覆盖。默认情况下，键盘会覆盖标签栏。

需要 `windowSoftInputMode="adjustResize"`。在低于 30（Android 11）的 Android API 级别上不起作用。

### `tintColor`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：[ColorValue](https://reactnative.dev/docs/colors)

tab 图标的着色颜色。

可以被每个 tab 各自的图标颜色和标签颜色覆盖。

### `titlePositionAdjustment`

支持平台：iOS。

可选 • 类型：`{ horizontal: number, vertical: number }`

> **参见：** [Apple 文档](https://developer.apple.com/documentation/uikit/uitabbaritem/titlepositionadjustment)

### `unstable_nativeProps`

支持平台：Android、iOS。

可选 • 类型：[Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<[Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<TabsHostProps, 'children' | 'navStateRequest' | 'onTabSelected'\>\>

传递给 `react-native-screens` 中底层原生 tab host 实现的属性。用它来配置 Expo Router 未直接暴露的属性。

> **注意**：这是一个不稳定的 API，可能会在次要版本中变更或移除。

### `unstable_screenErrorBoundary`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：ComponentType<[ErrorBoundaryProps](https://docs.expo.dev/versions/v58.0.0/sdk/router.md#errorboundaryprops)\>

当单个 tab 屏幕抛出错误时渲染的组件。

#### 继承的属性

-   `PropsWithChildren`

### `NativeTabs.Trigger`

支持平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[NativeTabTriggerProps](./native-tabs.md#nativetabtriggerprops)\>

用于在 _layout 文件和 tab 屏幕中自定义原生 tab 选项的组件。

在 _layout 文件中使用时，你需要提供 `name` 属性。在 tab 屏幕中使用时，`name` 属性不起作用。

示例

```tsx app/_layout.tsx
import { NativeTabs } from 'expo-router/native-tabs';

export default function Layout() {
  return (
    <NativeTabs>
      <NativeTabs.Trigger name="home" />
      <NativeTabs.Trigger name="settings" />
    </NativeTabs>
  );
}
```

示例

```tsx app/home.tsx
import { NativeTabs } from 'expo-router/native-tabs';

export default function HomeScreen() {
  return (
    <View>
      <NativeTabs.Trigger>
        <NativeTabs.Trigger.Label>Home</NativeTabs.Trigger.Label>
      </NativeTabs.Trigger>
      <Text>This is home screen!</Text>
    </View>
  );
}
```

NativeTabTriggerProps

### `accessibilityLabel`

支持平台：Android、iOS。

可选 • 类型：`string`

标签栏项的无障碍标签，由屏幕阅读器播报。默认为可见的 tab 标签。

在 Android 上，它映射到该项的 `contentDescription`，并要求 API 26 或更高版本。

### `activityEnabled`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：`boolean`

在布局中声明时，覆盖该路由从 `NativeTabs` 继承的 React Activity 行为。

### `children`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：[ReactNode](https://reactnative.dev/docs/react-node)

trigger 的子元素。

使用 `Icon`、`Label` 和 `Badge` 组件来自定义 tab。

### `contentStyle`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：[Pick](https://www.typescriptlang.org/docs/handbook/utility-types.html#picktype-keys)<[ViewStyle](https://reactnative.dev/docs/view-style-props), 'experimental_backgroundImage' | 'backgroundColor' | 'alignContent' | 'alignItems' | 'flexDirection' | 'gap' | 'justifyContent' | 'padding' | 'paddingBottom' | 'paddingEnd' | 'paddingHorizontal' | 'paddingLeft' | 'paddingRight' | 'paddingStart' | 'paddingTop' | 'paddingVertical' | 'paddingBlock' | 'paddingBlockEnd' | 'paddingBlockStart' | 'paddingInline' | 'paddingInlineEnd' | 'paddingInlineStart'\>

应用到 tab 内容的样式

注意：只支持部分样式属性。

### `disableAutomaticContentInsets`

支持平台：Android、iOS。

可选 • 类型：`boolean`

默认行为在 iOS 和 Android 上不同。

在 **Android** 上，原生 tabs 屏幕的内容会自动包裹在 `SafeAreaView` 中，并应用**底部**内边距。其他内边距必须手动处理。

在 **iOS** 上，嵌套在原生 tabs 屏幕中的第一个滚动视图会启用[自动内容内边距调整](https://reactnative.dev/docs/scrollview#contentinsetadjustmentbehavior-ios)

当该属性设为 `true` 时，屏幕的自动内容内边距调整会被禁用，必须手动管理。你可以使用 `react-native-screens/experimental` 中的 `SafeAreaView` 来处理安全区域内边距。

### `disableAutomaticSearchActivation`

支持平台：iOS 26.1+。

可选 • 类型：`boolean` • 默认值：`false`

当设为 `true` 时，选中搜索 tab 不会激活其搜索框。

默认情况下，选中带有 `role="search"` 的 tab 会聚焦嵌套在该 tab 中的栈的头部搜索栏并打开键盘。

该属性仅在 `role` 为 `"search"` 时起作用。在 iOS 27 上，把该属性设为 `true` 还会移除搜索 tab 的独立位置。屏幕级别的 trigger 只会在屏幕首次渲染之后应用该属性。要影响首次选中，请在布局 trigger 上设置它。

### `disabled`

支持平台：Android、iOS。

可选 • 类型：`boolean` • 默认值：`false`

如果为 `true`，tab 仍然显示，但无法通过在标签栏中点击它来选中。

> **注意：** 这只会抑制原生的点击交互。诸如 `router.push()` 或 `<Link />` 这样的 JavaScript 导航仍然会导航到该 tab。这适用于应当保持可见但暂时不可交互的 tab；如果你需要完全阻止访问，请在你自己的代码中限制导航。

与 `hidden` 不同，tab 仍然可见于标签栏中。

### `disableIndicator`

支持平台：Android。

可选 • 类型：`boolean` • 默认值：`false`

当设为 `true` 时，禁用该 tab 的活跃指示器。

在 trigger 上设置时，它的优先级高于在 `NativeTabs` 上设置的值。

### `disablePopToTop`

支持平台：iOS。

可选 • 类型：`boolean` • 默认值：`false`

如果为 true，再次选中该 tab 时不会把栈弹出到根页面。

### `disableScrollToTop`

支持平台：iOS。

可选 • 类型：`boolean` • 默认值：`false`

如果为 true，再次选中该 tab 时不会滚动到顶部。

### `disableTransparentOnScrollEdge`

支持平台：iOS。

可选 • 类型：`boolean`

当设为 `true` 时，滚动到边缘时标签栏不会变为透明。

在 iOS 26 及更高版本上，标签栏背景由系统绘制，该属性不起作用。

在 trigger 上设置时，它的优先级高于在 `NativeTabs` 上设置的值。

### `hidden`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：`boolean`

如果为 true，该 tab 会从标签栏中隐藏。

> **注意**：把 tab 标记为 `hidden` 意味着无法以任何方式导航到它。

> **注意**：动态隐藏 tab 会重新挂载导航器并且状态会被重置。

### `indicatorColor`

支持平台：Android。

可选 • 类型：[ColorValue](https://reactnative.dev/docs/colors)

该 tab 活跃指示器的颜色。

在 trigger 上设置时，它的优先级高于在 `NativeTabs` 上设置的值。

### `labelVisibilityMode`

支持平台：Android。

可选 • 字面量类型：`string`

该 tab 的 tab 项标签可见性模式。

在 trigger 上设置时，它的优先级高于在 `NativeTabs` 上设置的值。

> **参见：** [Material Components 文档](https://github.com/material-components/material-components-android/blob/master/docs/components/BottomNavigation.md#making-navigation-bar-accessible)

可接受的值为：`'auto'` | `'selected'` | `'labeled'` | `'unlabeled'`

### `listeners`

支持平台：Android、iOS、tvOS、Web。

可选 • 字面量类型：`union`

该 tab 上导航事件的监听器。

支持的事件：

-   `tabPress` - 按下该 tab 时调用
-   `focus` - 该屏幕获得焦点时调用
-   `blur` - 该屏幕失去焦点时调用

示例

```tsx
<NativeTabs.Trigger
  name="home"
  listeners={{
    tabPress: (e) => {
      console.log('Home tab pressed');
    },
  }}
/>
```

可接受的值为：[Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<{ blur: EventListenerCallback<NativeTabNavigationEventMap & EventMapCore<[TabNavigationState](https://reactnavigation.org/docs/custom-navigators/#type-checking-navigators)<ParamListBase\>\>, 'blur', unknown\>, focus: EventListenerCallback<NativeTabNavigationEventMap & EventMapCore<[TabNavigationState](https://reactnavigation.org/docs/custom-navigators/#type-checking-navigators)<ParamListBase\>\>, 'focus', unknown\>, removed: EventListenerCallback<NativeTabNavigationEventMap & EventMapCore<[TabNavigationState](https://reactnavigation.org/docs/custom-navigators/#type-checking-navigators)<ParamListBase\>\>, 'removed', unknown\>, removePrevented: EventListenerCallback<NativeTabNavigationEventMap & EventMapCore<[TabNavigationState](https://reactnavigation.org/docs/custom-navigators/#type-checking-navigators)<ParamListBase\>\>, 'removePrevented', unknown\>, state: EventListenerCallback<NativeTabNavigationEventMap & EventMapCore<[TabNavigationState](https://reactnavigation.org/docs/custom-navigators/#type-checking-navigators)<ParamListBase\>\>, 'state', unknown\>, tabPress: EventListenerCallback<NativeTabNavigationEventMap & EventMapCore<[TabNavigationState](https://reactnavigation.org/docs/custom-navigators/#type-checking-navigators)<ParamListBase\>\>, 'tabPress', false\> }\> | (prop: { navigation: any, route: [RouteProp](https://reactnavigation.org/docs/glossary-of-terms/#route-object)<ParamListBase, string\> }) => ScreenListeners<TState, TEventMap\>

### `name`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：`string`

路由的名称。

在 Layout 组件内部使用时必须提供。

在路由中使用时不起作用。

### `prominent`

支持平台：iOS 27+。

可选 • 类型：`boolean` • 默认值：`false`

在标签栏中把该 tab 显示在独立表面上，标签栏最小化时它仍然可见。只能有一个 tab 是 prominent。仅在布局 trigger 上起作用。

> **参见：** 官方 [Apple 文档](https://developer.apple.com/documentation/uikit/uitabbarcontroller/prominenttabidentifier)。

### `rippleColor`

支持平台：Android。

可选 • 类型：[ColorValue](https://reactnative.dev/docs/colors)

选中该 tab 时涟漪效果的颜色 —— 在按下其他 tab 时可见。

在 trigger 上设置时，它的优先级高于在 `NativeTabs` 上设置的值。

### `role`

支持平台：iOS。

可选 • 字面量类型：`string`

带预定义图标和标题的系统提供的标签栏项

使用 Apple 内置的标签栏项（例如书签、联系人、下载），带有标准的 iOS 样式和本地化标题。自定义的 `icon` 或 `selectedIcon` 属性会覆盖系统图标，但系统定义的标题无法自定义。

`"search"` 角色会让该 tab 成为 iOS 26.1 及更高版本上的系统搜索 tab（[`UISearchTab`](https://developer.apple.com/documentation/uikit/uisearchtab)）。把 `role` 改为 `"search"` 或改为其他值会重新挂载该 tab 并重置其状态。

> **参见：** 支持的值与官方 [Apple 文档](https://developer.apple.com/documentation/uikit/uitabbaritem/systemitem)一致。

可接受的值为：`'search'` | `'history'` | `'bookmarks'` | `'contacts'` | `'more'` | `'downloads'` | `'favorites'` | `'featured'` | `'mostRecent'` | `'mostViewed'` | `'recents'` | `'topRated'`

### `testID`

支持平台：Android、iOS。

可选 • 类型：`string`

标签栏项的测试标识符。

在 iOS 上它映射到该项的无障碍标识符，XCUITest 和 Maestro 会用它匹配。在 Android 上它映射到该项的 view tag，Detox 之类基于 Espresso 的驱动会读取它，但 Maestro 和 Appium 不会。在这些场景下请使用 `accessibilityLabel` 按 id 匹配 tab。

### `unstable_nativeProps`

支持平台：Android、iOS。

可选 • 类型：[Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<[Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<TabsScreenProps, 'screenKey'\>\>

传递给底层原生 tab 屏幕实现的属性。用它来配置 Expo Router 未直接暴露、但在 `react-native-screens` 中可用的属性。

> **注意**：这会覆盖 Expo Router 设置的任何其他属性，并可能导致意外的行为。

> **注意**：这是一个不稳定的 API，可能会在次要版本中变更或移除。

### `NativeTabs.BottomAccessory`

支持平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<FC<[NativeTabsBottomAccessoryProps](./native-tabs.md#nativetabsbottomaccessoryprops)\> & { usePlacement: () => 'regular' | 'inline' }\>

NativeTabsBottomAccessoryProps

### `children`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：[ReactNode](https://reactnative.dev/docs/react-node)

### `NativeTabs.Trigger.Badge`

支持平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<FC<[NativeTabsTriggerBadgeProps](https://docs.expo.dev/versions/v58.0.0/sdk/router/native-tabs.md#nativetabstriggerbadgeprops)\>\>

NativeTabsTriggerBadgeProps

### `children`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：`string`

作为该 tab 徽标显示的文本。如果未提供，则不会显示徽标。

### `hidden`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：`boolean` • 默认值：`false`

如果为 true，徽标会被隐藏。

### `selectedBackgroundColor`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：[ColorValue](https://reactnative.dev/docs/colors)

### `NativeTabs.Trigger.Icon`

支持平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<FC<[NativeTabsTriggerIconProps](https://docs.expo.dev/versions/v58.0.0/sdk/router/native-tabs.md#nativetabstriggericonprops)\>\>

NativeTabsTriggerIconProps

### `selectedColor`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：[ColorValue](https://reactnative.dev/docs/colors)

### `NativeTabs.Trigger.Label`

支持平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<FC<[NativeTabsTriggerLabelProps](https://docs.expo.dev/versions/v58.0.0/sdk/router/native-tabs.md#nativetabstriggerlabelprops)\>\>

NativeTabsTriggerLabelProps

### `children`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：`string`

作为该 tab 标签显示的文本。

### `hidden`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：`boolean` • 默认值：`false`

如果为 true，标签会被隐藏。

### `selectedStyle`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：StyleProp<[NativeTabsLabelStyle](./native-tabs.md#nativetabslabelstyle)\>

### `NativeTabs.Trigger.VectorIcon`

支持平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[VectorIconProps](https://docs.expo.dev/versions/v58.0.0/sdk/router.md#vectoriconprops)<NameT\>\>

用于加载矢量图标的辅助组件。

优先使用 `Icon` 上的 `md` 和 `sf` 属性，而不是直接使用该组件。仅当你需要从某个矢量图标族中加载特定图标时才使用该组件。

示例

```tsx
import { Icon, VectorIcon } from 'expo-router';
import MaterialCommunityIcons from '@expo/vector-icons/MaterialCommunityIcons';

<Icon src={<VectorIcon family={MaterialCommunityIcons} name="home" />} />
```

## 方法

### `Native tabs.createNativeTabsProps(args)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `args` | StandardNavigatorCreatePropsFactoryDeps<[TabNavigationState](https://reactnavigation.org/docs/custom-navigators/#type-checking-navigators)<ParamListBase\>\> | 提供给 `createProps` 工厂的导航状态和 dispatch 函数。 |

  

创建集成 Expo Router 原生 tabs 导航器所需的属性。

返回：`NativeTabsNavigatorCreateProps`

原生 tabs 导航器的属性。

示例

```tsx
import { TabRouter, integrateWithRouter } from 'expo-router';
import { createNativeTabsProps } from 'expo-router/unstable-native-tabs';
import { navigator } from './navigator';

export const NativeTabs = integrateWithRouter(navigator, TabRouter, {
  createProps: createNativeTabsProps,
});
```

## 接口

### `DrawableIcon`

支持平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| drawable(optional) | `string \| { default: string, selected: string }` | 支持平台：Android。用作图标的 drawable 资源名称。该值可以用两种方式提供：以字符串形式给出 drawable 资源名称。以对象形式指定默认状态和选中状态。示例见表格下方的示例 1。示例见表格下方的示例 2。 |

`drawable(optional)` 的示例 1：

```tsx
<Icon drawable="ic_home" />
```

`drawable(optional)` 的示例 2：

```tsx
<Icon drawable={{ default: 'ic_home_outline', selected: 'ic_home_filled' }} />
```

### `MaterialIcon`

支持平台：Android。

Android 原生 tabs 的 Material 图标名称。

| Property | Type | Description |
| --- | --- | --- |
| md | `{ default: See description for available values., selected: See description for available values. } \| See description for available values.` | Material 图标字形名称。完整目录见 [Material icons](https://fonts.google.com/icons)。该值可以用两种方式提供：以字符串形式给出 Material 图标名称。以对象形式指定默认状态和选中状态。示例见表格下方的示例 1。示例见表格下方的示例 2。 |

`md` 的示例 1：

```tsx
<Icon md="home" />
```

`md` 的示例 2：

```tsx
<Icon md={{ default: 'home', selected: 'home_filled' }} />
```

### `SFSymbolIcon`

支持平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| sf(optional) | [SFSymbols7_0](https://github.com/nandorojo/sf-symbols-typescript) \| { default: SFSymbols7_0 \| undefined, selected: [SFSymbols7_0](https://github.com/nandorojo/sf-symbols-typescript) } | 支持平台：iOS。用作图标的 SF Symbol 名称。该值可以用两种方式提供：以字符串形式给出 SF Symbol 名称。以对象形式指定默认状态和选中状态。示例见表格下方的示例 1。示例见表格下方的示例 2。 |

`sf(optional)` 的示例 1：

```tsx
<Icon sf="magnifyingglass" />
```

`sf(optional)` 的示例 2：

```tsx
<Icon sf={{ default: "house", selected: "house.fill" }} />
```

### `SrcIcon`

支持平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| renderingMode(optional) | [IconRenderingMode](./native-tabs.md#iconrenderingmode) | 支持平台：iOS。控制图片图标在 iOS 上的渲染方式。`'template'`：iOS 会把 tint 颜色应用到图标（选中/未选中状态）。`'original'`：保留图标原有颜色。**默认行为：**如果配置了标签栏图标颜色，默认为 `'template'`。如果没有设置图标颜色，默认为 `'original'`。更多信息参见 Apple 文档。 |
| src(optional) | ReactElement<unknown, string \| JSXElementConstructor<any>\> \| [ImageSourcePropType](https://reactnative.dev/docs/image#imagesource) \| { default: ReactElement<unknown, string \| JSXElementConstructor<any>> \| ImageSourcePropType \| undefined, selected: ReactElement<unknown, string \| JSXElementConstructor<any>> \| ImageSourcePropType } | 支持平台：Android、iOS。用作图标的图片源。使用 `sf` 属性时，它会在 iOS 上覆盖该属性。使用 `drawable` 或 `material` 属性时，它会在 Android 上覆盖该属性。该值可以用两种方式提供：以图片源形式提供。以对象形式指定默认状态和选中状态。示例见表格下方的示例 1。示例见表格下方的示例 2。 |

`src(optional)` 的示例 1：

```tsx
<Icon src={require('./path/to/icon.png')} />
```

`src(optional)` 的示例 2：

```tsx
<Icon src={{ default: require('./path/to/icon.png'), selected: require('./path/to/icon-selected.png') }} />
```

### `XcassetIcon`

支持平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| xcasset(optional) | `string \| { default: string, selected: string }` | 支持平台：iOS。用作图标的 iOS 资源目录图片名称。Xcassets 通过 `[UIImage imageNamed:]` 提供自动的多分辨率（@1x/@2x/@3x）、深色模式变体和设备特定图片。图片集和符号集都受支持。注意：渲染模式来自资源目录中该资源的 Render As 设置，而不是 renderingMode 属性。把它设为 Template Image，图标才会用 iconColor 和 selectedIconColor 着色。该值可以用两种方式提供：以字符串形式给出资源目录图片名称。以对象形式指定默认状态和选中状态。示例见表格下方的示例 1。示例见表格下方的示例 2。 |

`xcasset(optional)` 的示例 1：

```tsx
<Icon xcasset="custom-icon" />
```

`xcasset(optional)` 的示例 2：

```tsx
<Icon xcasset={{ default: "home-outline", selected: "home-filled" }} />
```

## 类型

### `IconRenderingMode`

支持平台：iOS。

字面量类型：`string`

基于图片的图标在 iOS 上如何着色：`template` 允许标签栏重新给图标着色，`original` 保留图片自身的颜色。SF Symbols 始终由系统着色。

可接受的值为：`'template'` | `'original'`

### `NativeTabsLabelStyle`

支持平台：Android、iOS、tvOS、Web。

类型：[Pick](https://www.typescriptlang.org/docs/handbook/utility-types.html#picktype-keys)<[TextStyle](https://reactnative.dev/docs/text-style-props), 'fontFamily' | 'fontSize' | 'fontStyle' | 'fontWeight' | 'color'\>

### `SymbolOrImageSource`

支持平台：Android、iOS、tvOS、Web。

类型：`object`，结构如下：

| Property | Type | Description |
| --- | --- | --- |
| drawable(optional) | `string` | 支持平台：Android。用作图标的 drawable 资源名称。 |
| sf(optional) | [SFSymbol](https://github.com/nandorojo/sf-symbols-typescript) | 支持平台：iOS。用作图标的 SF Symbol 名称。 |
| xcasset(optional) | `string` | 支持平台：iOS。用作图标的 iOS 资源目录图片名称。 |

或 `object`，结构如下：

| Property | Type | Description |
| --- | --- | --- |
| renderingMode(optional) | [IconRenderingMode](./native-tabs.md#iconrenderingmode) | 支持平台：iOS。控制图标在 iOS 上的渲染方式。默认值：`'template'` |
| src(optional) | [ImageSourcePropType](https://reactnative.dev/docs/image#imagesource) \| [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[ImageSourcePropType](https://reactnative.dev/docs/image#imagesource) \| null\> | 用作图标的图片源。 |
