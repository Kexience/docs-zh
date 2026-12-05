---
source_url: https://docs.expo.dev/versions/latest/sdk/router/ui
source_hash: sha256:d39b2d79cafbd23b80fa526a2f7e68e22dc44aee54f9f33f61bcfe8bbadb9457
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Router UI

一个 Expo Router 子模块，提供无头（headless）标签组件，用于创建自定义标签布局。

Android、iOS、tvOS、Web，已包含在 Expo Go 中

推荐版本：~58.0.34

`expo-router/ui` 是 `expo-router` 的子模块，导出的无头组件和 hooks 可用于构建[自定义标签布局](https://docs.expo.dev/router/advanced/custom-tabs.md)。你可以用它替代 Expo Router 内置的导航器，例如 [JavaScript 标签](https://docs.expo.dev/router/advanced/tabs.md)和[原生标签](https://docs.expo.dev/router/advanced/native-tabs.md)。

> 关于面向原生与 Web 应用的文件路由库，更多信息参见 [Expo Router](../router.md) 参考文档。

## 安装

要在项目中使用 `expo-router/ui`，你需要先在项目中安装 `expo-router`。请按 Expo Router 安装指南中的说明操作：

[安装 Expo Router](../../../../router/installation.md) — 了解如何在项目中安装 Expo Router。

## 在 app 配置中配置

如果你使用[默认](https://docs.expo.dev/more/create-expo.md#--template)模板创建新项目，`expo-router` 的 [config plugin](https://docs.expo.dev/config-plugins/introduction.md) 已经在你的 app 配置中配置好了。

### 带 config plugin 的 app.json 示例

```json app.json
{
  "expo": {
    "plugins": ["expo-router"]
  }
}
```

## 用法

关于在自定义标签布局中使用 `expo-router/ui` 的信息，参见：

[自定义标签布局](https://docs.expo.dev/router/advanced/custom-tabs.md)

## API

```js
import { Tabs, TabList, TabTrigger, TabSlot } from 'expo-router/ui';
```

## 组件

### `TabContext`

支持平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<Context<[ExpoTabsNavigatorScreenOptions](./ui.md#expotabsnavigatorscreenoptions)\>\>

### `TabList`

支持平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[TabListProps](./ui.md#tablistprops)\>

`TabTriggers` 的包裹组件。`TabList` 内的 `TabTriggers` 定义各个标签。

除了自身的内边距之外，该列表还会按它所覆盖的左右安全区域内边距来留白，例如 iPhone Duo 上的摄像头侧栏。使用 `asChild` 时，由子组件负责安全区域。

示例

```tsx
<Tabs>
 <TabSlot />
 <TabList>
  <TabTrigger name="home" href="/" />
 </TabList>
</Tabs>
```

TabListProps

### `asChild`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：`boolean`

把 props 转发给子组件，并去掉额外的 `<View>`。适合自定义包裹组件。

#### 继承的属性

-   [ViewProps](https://reactnative.dev/docs/view#props)

### `Tabs`

支持平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[TabsProps](https://docs.expo.dev/versions/v58.0.0/sdk/router/ui.md#tabsprops)\>

无头标签的根组件。

> **另见：** [`useTabsWithChildren`](./ui.md#usetabswithchildrenoptions)，它是该组件的 hook 版本。

示例

```tsx
<Tabs>
 <TabSlot />
 <TabList>
  <TabTrigger name="home" href="/" />
 </TabList>
</Tabs>
```

TabsProps

### `activityEnabled`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：`boolean` • 默认值：`false`

为标签屏幕启用 React Activity。非活动标签会被隐藏，同时保留其状态。

### `asChild`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：`boolean`

把 props 转发给子组件，并去掉额外的 `<View>`。适合自定义包裹组件。

### `options`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：[UseTabsOptions](./ui.md#usetabsoptions)

#### 继承的属性

-   [ViewProps](https://reactnative.dev/docs/view#props)

### `TabSlot`

支持平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[TabSlotProps](./ui.md#tabslotprops)\>

渲染当前标签。

> **另见：** [`useTabSlot`](./ui.md#usetabslot)，它是该组件的 hook 版本。

示例

```tsx
<Tabs>
 <TabSlot />
 <TabList>
  <TabTrigger name="home" href="/" />
 </TabList>
</Tabs>
```

TabSlotProps

### `detachInactiveScreens`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：`boolean`

移除非活动屏幕。

### `renderFn`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：`defaultTabsSlotRender`

覆盖 `Screen` 组件的渲染方式。

#### 继承的属性

-   `ComponentProps<ScreenContainer>`

### `TabTrigger`

支持平台：Android、iOS、tvOS、Web。

类型：React.Element<[TabTriggerProps](https://docs.expo.dev/versions/v58.0.0/sdk/router/ui.md#tabtriggerprops)\>

创建一个导航到某个标签的触发器。当作为 `TabList` 的子元素使用时，它的行为会稍有变化：此时 `href` prop 是必需的，并且该触发器还定义了 `Tabs` 中存在哪些路由。

当在 `TabList` 之外使用时，该组件不再需要 `href`。

示例

```tsx
<Tabs>
 <TabSlot />
 <TabList>
  <TabTrigger name="home" href="/" />
 </TabList>
</Tabs>
```

TabTriggerProps

### `activityEnabled`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：`boolean`

在 `TabList` 中使用时，为该路由覆盖从 `Tabs` 继承的 React Activity 行为。

### `asChild`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：`boolean`

把 props 转发给子组件。适合自定义包裹组件。

### `href`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：[Href](https://docs.expo.dev/versions/v58.0.0/sdk/router.md#hreft)

标签的名称。在 `TabList` 内使用时是必需的。

### `name`

支持平台：Android、iOS、tvOS、Web。

类型：`string`

标签的名称。在 `TabList` 内使用时，它设置标签的名称；否则它引用的是该名称。

### `resetOnFocus`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：`boolean`

切换到某个标签时重置该路由。

#### 继承的属性

-   `PressablePropsWithoutFunctionChildren`

### `useTabSlot`

支持平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[TabSlotProps](./ui.md#tabslotprops)\>

返回当前标签的 `ReactElement`。

示例

```tsx
function MyTabSlot() {
  const slot = useTabSlot();

  return slot;
}
```

## Hooks

### `useTabSlot(namedParameters)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `namedParameters`(optional) | [TabSlotProps](./ui.md#tabslotprops) |

  

返回当前标签的 `ReactElement`。

返回：`Element`

示例

```tsx
function MyTabSlot() {
  const slot = useTabSlot();

  return slot;
}
```

### `useTabsWithChildren(options)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `options` | [UseTabsWithChildrenOptions](./ui.md#usetabswithchildrenoptions) |

  

`Tabs` 的 hook 版本。返回的 NavigationContent 组件应被渲染。使用该 hook 需要同时使用 Expo Router 导出的 `<TabList />` 和 `<TabTrigger />` 组件。

自定义组件可以使用 `useTabsWithTriggers()` hook。

返回：`{ describe: (route: DescriptorRouteProp<ParamListBase, string>, __namedParameters: { create: boolean }) => Descriptor<ExpoTabsNavigatorScreenOptions, Omit<NavigationHelpersCommon<ParamListBase, TabNavigationState<any>>, 'getParent'> & { } & NavigationHelpersRoute<ParamListBase, string> & EventConsumer<TabNavigationEventMap & EventMapCore<TabNavigationState<any>>> & PrivateValueStore<[ParamListBase, string, TabNavigationEventMap]> & TabActionHelpers<ParamListBase>, RouteProp<ParamListBase>>, descriptors: Record<string, Descriptor<ExpoTabsNavigatorScreenOptions, Omit<NavigationHelpersCommon<ParamListBase, TabNavigationState<any>>, 'getParent'> & { } & NavigationHelpersRoute<ParamListBase, string> & EventConsumer<TabNavigationEventMap & EventMapCore<TabNavigationState<any>>> & PrivateValueStore<[ParamListBase, string, TabNavigationEventMap]> & TabActionHelpers<ParamListBase>, RouteProp<ParamListBase>>>, navigation: { } & PrivateValueStore<[ParamListBase, unknown, unknown]> & EventEmitter<TabNavigationEventMap> & NavigationHelpersRoute<ParamListBase, string> & TabActionHelpers<ParamListBase>, NavigationContent: (__namedParameters: { children: ReactNode }) => Element, state: TabNavigationState<any> }`

> **另见：** [`Tabs`](./ui.md#tabs)，它是该 hook 的组件版本。

示例

```tsx
export function MyTabs({ children }) {
 const { NavigationContent } = useTabsWithChildren({ children })

 return <NavigationContent />
}
```

### `useTabsWithTriggers(options)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `options` | [UseTabsWithTriggersOptions](./ui.md#usetabswithtriggersoptions) |

  

`Tabs` 的另一种 hook 版本，使用显式触发器而不是 `children`。

返回：`{ describe: (route: DescriptorRouteProp<ParamListBase, string>, __namedParameters: { create: boolean }) => Descriptor<ExpoTabsNavigatorScreenOptions, Omit<NavigationHelpersCommon<ParamListBase, TabNavigationState<any>>, 'getParent'> & { } & NavigationHelpersRoute<ParamListBase, string> & EventConsumer<TabNavigationEventMap & EventMapCore<TabNavigationState<any>>> & PrivateValueStore<[ParamListBase, string, TabNavigationEventMap]> & TabActionHelpers<ParamListBase>, RouteProp<ParamListBase>>, descriptors: Record<string, Descriptor<ExpoTabsNavigatorScreenOptions, Omit<NavigationHelpersCommon<ParamListBase, TabNavigationState<any>>, 'getParent'> & { } & NavigationHelpersRoute<ParamListBase, string> & EventConsumer<TabNavigationEventMap & EventMapCore<TabNavigationState<any>>> & PrivateValueStore<[ParamListBase, string, TabNavigationEventMap]> & TabActionHelpers<ParamListBase>, RouteProp<ParamListBase>>>, navigation: { } & PrivateValueStore<[ParamListBase, unknown, unknown]> & EventEmitter<TabNavigationEventMap> & NavigationHelpersRoute<ParamListBase, string> & TabActionHelpers<ParamListBase>, NavigationContent: (__namedParameters: { children: ReactNode }) => Element, state: TabNavigationState<any> }`

> **另见：** [`Tabs`](./ui.md#tabs)，它是该 hook 的组件版本。

示例

```tsx
export function MyTabs({ children }) {
  const { NavigationContent } = useTabsWithChildren({ triggers: [] })

  return <NavigationContent />
}
```

### `useTabTrigger(options)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `options` | [TabTriggerProps](https://docs.expo.dev/versions/v58.0.0/sdk/router/ui.md#tabtriggerprops) |

  

创建自定义 `TabTrigger` 的工具 hook。

返回：`UseTabTriggerResult`

## 类型

### `ExpoTabsNavigationProp`

支持平台：Android、iOS、tvOS、Web。

类型：NavigationProp<ParamList, RouteName, [NavigatorID](https://reactnavigation.org/docs/custom-navigators/#type-checking-navigators), [TabNavigationState](https://reactnavigation.org/docs/custom-navigators/#type-checking-navigators)<ParamListBase\>, [ExpoTabsScreenOptions](./ui.md#expotabsscreenoptions), [TabNavigationEventMap](./ui.md#tabnavigationeventmap)\>

### `ExpoTabsNavigatorOptions`

支持平台：Android、iOS、tvOS、Web。

类型：[Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<[DefaultNavigatorOptions](https://reactnavigation.org/docs/custom-navigators/#type-checking-navigators)<ParamListBase, string | undefined, [TabNavigationState](https://reactnavigation.org/docs/custom-navigators/#type-checking-navigators)<ParamListBase\>, [ExpoTabsScreenOptions](./ui.md#expotabsscreenoptions), [TabNavigationEventMap](./ui.md#tabnavigationeventmap), [ExpoTabsNavigationProp](./ui.md#expotabsnavigationprop)<ParamListBase\>\> & [TabRouterOptions](https://reactnavigation.org/docs/custom-navigators/#type-checking-navigators) & [ExpoTabsNavigatorScreenOptions](./ui.md#expotabsnavigatorscreenoptions), 'initialRouteName'\>

### `ExpoTabsNavigatorScreenOptions`

支持平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| detachInactiveScreens(optional) | `boolean` | - |
| freezeOnBlur(optional) | `boolean` | 已弃用：该选项在 Expo Router 中没有效果。 |
| lazy(optional) | `boolean` | - |
| unmountOnBlur(optional) | `boolean` | - |

### `ExpoTabsScreenOptions`

支持平台：Android、iOS、tvOS、Web。

类型：[Pick](https://www.typescriptlang.org/docs/handbook/utility-types.html#picktype-keys)<BottomTabNavigationOptions, 'title' | 'lazy' | 'freezeOnBlur' | 'hidden'\> 扩展自：

| Property | Type | Description |
| --- | --- | --- |
| action | `NavigationAction` | - |
| params(optional) | `object` | - |
| title | `string` | - |

### `SwitchToOptions`

支持平台：Android、iOS、tvOS、Web。

`switchTab` 函数的选项。

| Property | Type | Description |
| --- | --- | --- |
| resetOnFocus(optional) | `boolean` | 路由获得焦点时进行导航并重置历史记录。 |

### `TabNavigationEventMap`

支持平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| tabLongPress | `{ data: undefined }` | 在标签栏中长按标签时触发的事件。 |
| tabPress | `{ canPreventDefault: true, data: undefined }` | 在标签栏中点击标签时触发的事件。 |

### `TabsContextValue`

支持平台：Android、iOS、tvOS、Web。

类型：`ReturnType<useNavigationBuilder>`

Expo Router 自定义标签所使用的标签导航构建器的结果。

> **另见：** [自定义标签](https://docs.expo.dev/router/advanced/custom-tabs.md)，了解如何构建标签栏；[自定义导航器](https://docs.expo.dev/router/advanced/custom-navigators.md)，了解如何集成导航器。

### `TabsSlotRenderOptions`

支持平台：Android、iOS、tvOS、Web。

提供给 `UseTabSlotOptions` 的选项。

| Property | Type | Description |
| --- | --- | --- |
| detachInactiveScreens | `boolean` | 屏幕在非活动时是否应被卸载。 |
| index | `number` | 屏幕的索引。 |
| isFocused | `boolean` | 屏幕是否获得焦点。 |
| loaded | `boolean` | 屏幕是否已加载。 |

### `TabTriggerOptions`

支持平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| href | [Href](https://docs.expo.dev/versions/v58.0.0/sdk/router.md#hreft) | - |
| name | `string` | - |

### `Trigger`

支持平台：Android、iOS、tvOS、Web。

类型：扩展自：

| Property | Type | Description |
| --- | --- | --- |
| hidden | `boolean` | - |
| isFocused | `boolean` | - |
| resolvedHref | `string` | - |
| route(optional) | `[number]` | - |

### `UseTabsOptions`

支持平台：Android、iOS、tvOS、Web。

提供给 Tab Router 的选项。

类型：[Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<[DefaultNavigatorOptions](https://reactnavigation.org/docs/custom-navigators/#type-checking-navigators)<ParamListBase, any, [TabNavigationState](https://reactnavigation.org/docs/custom-navigators/#type-checking-navigators)<any\>, [ExpoTabsScreenOptions](./ui.md#expotabsscreenoptions), [TabNavigationEventMap](./ui.md#tabnavigationeventmap), any\>, 'activityEnabled' | 'children' | 'initialRouteName'\> 扩展自：

| Property | Type | Description |
| --- | --- | --- |
| activityEnabled(optional) | `boolean` | - |
| backBehavior(optional) | `TabRouterOptions[backBehavior]` | - |

### `UseTabsWithChildrenOptions`

支持平台：Android、iOS、tvOS、Web。

类型：PropsWithChildren<[UseTabsOptions](./ui.md#usetabsoptions)\>

### `UseTabsWithTriggersOptions`

支持平台：Android、iOS、tvOS、Web。

类型：[UseTabsOptions](./ui.md#usetabsoptions) 扩展自：

| Property | Type | Description |
| --- | --- | --- |
| triggers | `ScreenTrigger[]` | - |

### `UseTabTriggerResult`

支持平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| getTrigger | (name: string) => [Trigger](./ui.md#trigger) \| undefined | - |
| switchTab | (name: string, options: [SwitchToOptions](./ui.md#switchtooptions)) => void | - |
| trigger(optional) | [Trigger](./ui.md#trigger) | - |
| triggerProps | `TriggerProps` | - |
