---
source_url: https://docs.expo.dev/versions/latest/sdk/router/stack
source_hash: sha256:c6adfdaecbbf66fad9659a32ad46df72eb1203b580416b1fab15f90245a841b5
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Router Stack

一个 Expo Router API，提供 Stack 导航器、工具栏和屏幕组件。

Android、iOS、tvOS、Web，已包含在 Expo Go 中

推荐版本：~58.0.34

一个 Expo Router API，提供 Stack 导航器、工具栏和屏幕组件。

> 安装与配置请参阅 [Expo Router](../router.md) 参考文档。

## 用法

```tsx
import { Stack } from 'expo-router';

export default function Layout() {
  return <Stack />;
}
```

有关使用 stack 导航器的更多信息，请阅读 stack 布局指南：

[Stack 布局](https://docs.expo.dev/router/advanced/stack.md) — 了解如何在 Expo Router 中使用 Stack 布局。

## API

```js
import { Stack } from 'expo-router';
```

## 组件

### `Stack`

支持的平台：Android、iOS、tvOS、Web。

渲染原生 stack 导航器。

### `Stack.Header`

支持的平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[StackHeaderProps](./stack.md#stackheaderprops)\>

用于为 stack 屏幕配置头部样式的组件。

使用该组件可以设置模糊效果、背景颜色、阴影可见性等头部外观属性。

示例

```tsx
import { Stack } from 'expo-router';

export default function Page() {
  return (
    <>
      <Stack.Header
        blurEffect="systemMaterial"
        style={{ backgroundColor: '#fff' }}
      />
      <ScreenContent />
    </>
  );
}
```

示例

在布局中与 Stack.Screen 一起使用时：

```tsx
import { Stack } from 'expo-router';

export default function Layout() {
  return (
    <Stack>
      <Stack.Screen name="index">
        <Stack.Header blurEffect="systemMaterial" />
      </Stack.Screen>
    </Stack>
  );
}
```

> **注意：** 如果同一屏幕渲染了该组件的多个实例，组件树中最后渲染的那个会生效。

StackHeaderProps

### `asChild`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`boolean` • 默认：`false`

当为 `true` 时，将子元素作为自定义头部组件渲染，完全替换默认头部。可用它实现完全自定义的头部布局。

### `blurEffect`

支持的平台：iOS。

可选 • 类型：[BlurEffect](./stack.md#blureffect)

应用在 iOS 上头部背景的模糊效果。常见取值包括 'regular'、'prominent'、'systemMaterial' 等。

### `children`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：[ReactNode](https://reactnative.dev/docs/react-node)

当 `asChild` 为 true 时用于自定义头部的子元素。

### `hidden`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`boolean` • 默认：`false`

是否完全隐藏头部。设为 `true` 时不会渲染头部。

### `largeStyle`

支持的平台：iOS。

可选 • 类型：StyleProp<{ backgroundColor: [ColorValue](https://reactnative.dev/docs/colors), shadowColor: 'transparent' }\>

大标题头部（iOS）的样式属性。

-   `backgroundColor`：大标题头部的背景颜色
-   `shadowColor`：设为 'transparent' 可隐藏大标题的阴影/边框

### `style`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：StyleProp<{ backgroundColor: [ColorValue](https://reactnative.dev/docs/colors), color: [ColorValue](https://reactnative.dev/docs/colors), shadowColor: 'transparent' }\>

标准尺寸头部的样式属性。

-   `color`：头部元素的着色颜色（类似于 React Navigation 中的 tintColor）
-   `backgroundColor`：头部的背景颜色
-   `shadowColor`：设为 'transparent' 可隐藏头部的阴影/边框

### `transparent`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`boolean`

头部是否应为透明。当为 `true` 时，头部采用绝对定位，内容在其下方滚动。

以下情况会自动启用：

-   `style.backgroundColor` 为 'transparent'
-   设置了 `blurEffect`（模糊效果生效所必需）

在 iOS 26+ 上使用 Liquid Glass 且未设置头部背景时默认为 `true`，其他情况默认为 `false`。在 iOS 上调用 `enableLegacyHeaderAppearance()` 可将其设为 `false`。

### `Stack.Screen`

支持的平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[StackScreenProps](./stack.md#stackscreenprops)\>

StackScreenProps

### `activityEnabled`

支持的平台：Android、iOS、tvOS、Web。

可选 • 字面量类型：`union`

覆盖从 stack 继承的 React Activity 行为。数字表示该路由上方必须存在多少个屏幕后，其内容才会被隐藏。

仅在布局组件内部使用时受支持。

可接受的值为：`number` | `boolean`

### `dangerouslySingular`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：[SingularOptions](https://docs.expo.dev/versions/v58.0.0/sdk/router.md#singularoptions)

启用后，导航器会复用已有的屏幕，而不是推入一个新屏幕。

仅在布局组件内部使用时受支持。

> **已废弃：** 请改用 `dangerouslySingular`。
> 
> 仅在布局组件内部使用时受支持。

### `getId`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`(__namedParameters: { params: Record<string, any> }) => string | undefined`

用于确定屏幕唯一 ID 的函数。

### `listeners`

支持的平台：Android、iOS、tvOS、Web。

可选 • 字面量类型：`union`

用于导航事件的监听器。

仅在布局组件内部使用时受支持。

可接受的值为：[Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<{ blur: EventListenerCallback<[NativeStackNavigationEventMap](../router.md#nativestacknavigationeventmap) & EventMapCore<[StackNavigationState](../router.md#stacknavigationstate)<ParamListBase\>\>, 'blur', unknown\>, focus: EventListenerCallback<[NativeStackNavigationEventMap](../router.md#nativestacknavigationeventmap) & EventMapCore<[StackNavigationState](../router.md#stacknavigationstate)<ParamListBase\>\>, 'focus', unknown\>, gestureCancel: EventListenerCallback<[NativeStackNavigationEventMap](../router.md#nativestacknavigationeventmap) & EventMapCore<[StackNavigationState](../router.md#stacknavigationstate)<ParamListBase\>\>, 'gestureCancel', unknown\>, removed: EventListenerCallback<[NativeStackNavigationEventMap](../router.md#nativestacknavigationeventmap) & EventMapCore<[StackNavigationState](../router.md#stacknavigationstate)<ParamListBase\>\>, 'removed', unknown\>, removePrevented: EventListenerCallback<[NativeStackNavigationEventMap](../router.md#nativestacknavigationeventmap) & EventMapCore<[StackNavigationState](../router.md#stacknavigationstate)<ParamListBase\>\>, 'removePrevented', unknown\>, sheetDetentChange: EventListenerCallback<[NativeStackNavigationEventMap](../router.md#nativestacknavigationeventmap) & EventMapCore<[StackNavigationState](../router.md#stacknavigationstate)<ParamListBase\>\>, 'sheetDetentChange', unknown\>, state: EventListenerCallback<[NativeStackNavigationEventMap](../router.md#nativestacknavigationeventmap) & EventMapCore<[StackNavigationState](../router.md#stacknavigationstate)<ParamListBase\>\>, 'state', unknown\>, transitionEnd: EventListenerCallback<[NativeStackNavigationEventMap](../router.md#nativestacknavigationeventmap) & EventMapCore<[StackNavigationState](../router.md#stacknavigationstate)<ParamListBase\>\>, 'transitionEnd', unknown\>, transitionStart: EventListenerCallback<[NativeStackNavigationEventMap](../router.md#nativestacknavigationeventmap) & EventMapCore<[StackNavigationState](../router.md#stacknavigationstate)<ParamListBase\>\>, 'transitionStart', unknown\> }\> | (prop: { navigation: any, route: [RouteProp](https://reactnavigation.org/docs/glossary-of-terms/#route-object)<ParamListBase, string\> }) => ScreenListeners<TState, TEventMap\>

### `name`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`string`

在布局组件内部使用时，name 为必填项。

### `options`

支持的平台：Android、iOS、tvOS、Web。

可选 • 字面量类型：`union`

用于配置屏幕的选项。

接受一个对象，或一个返回对象的函数。函数形式 `options={({ route }) => ({})}` 仅在布局组件内部使用时受支持。在页面组件内部使用时，直接传入选项对象。

可接受的值为：[NativeStackNavigationOptions](https://reactnavigation.org/docs/native-stack-navigator#options) | (prop: { navigation: any, route: DescriptorRouteProp<ParamListBase, string\> }) => [NativeStackNavigationOptions](https://reactnavigation.org/docs/native-stack-navigator#options)

### `unstable_requiredScreensBelow`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`(string | { name: string, params: UnknownInputParams })[]`

此导航器中必须位于该屏幕下方的屏幕名称。当深链接或导航打开该屏幕时，stack 会把缺少的屏幕直接添加到它下方。

示例

```tsx app/_layout.tsx
<Stack.Screen name="[id]/comments" unstable_requiredScreensBelow={['index', '[id]']} />
```

#### 继承的属性

-   `PropsWithChildren`

### `Stack.SearchBar`

支持的平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[StackSearchBarProps](./stack.md#stacksearchbarprops)\>

与原生 stack 头部集成的搜索栏组件。

> **注意：** 使用 `Stack.SearchBar` 会自动让头部可见（`headerShown: true`），因为搜索栏作为原生头部的一部分渲染。

要在 iOS 26+ 上把搜索栏显示在底部工具栏中，请在 `Stack.Toolbar` 内使用 `Stack.Toolbar.SearchBarSlot`。

示例

```tsx
import { Stack } from 'expo-router';

export default function Page() {
  return (
    <>
      <Stack.SearchBar
        placeholder="Search..."
        onChangeText={(event) => console.log(event.nativeEvent.text)}
      />
     <ScreenContent />
    </>
  );
}
```

StackSearchBarProps

#### 继承的属性

-   `SearchBarProps`

### `Stack.Title`

支持的平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[StackTitleProps](./stack.md#stacktitleprops)\>

用于设置屏幕标题的组件。

可以在布局中的 `Stack.Screen` 内部使用，也可以直接在屏幕组件内部使用。

示例

在布局中使用字符串标题：

```tsx
import { Stack } from 'expo-router';

export default function Layout() {
  return (
    <Stack>
      <Stack.Screen name="index">
        <Stack.Title large>Home</Stack.Title>
      </Stack.Screen>
    </Stack>
  );
}
```

示例

在屏幕内部使用字符串标题：

```tsx
import { Stack } from 'expo-router';

export default function Page() {
  return (
    <>
      <Stack.Title>My Page</Stack.Title>
      <ScreenContent />
    </>
  );
}
```

示例

使用 `asChild` 以自定义组件作为标题：

```tsx
import { Stack } from 'expo-router';

export default function Layout() {
  return (
    <Stack>
      <Stack.Screen name="index">
        <Stack.Title asChild>
          <MyCustomTitle />
        </Stack.Title>
      </Stack.Screen>
    </Stack>
  );
}
```

> **注意：** 如果同一屏幕渲染了该组件的多个实例，组件树中最后渲染的那个会生效。

StackTitleProps

### `asChild`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`boolean`

用它把自定义组件渲染为头部标题。

示例

```tsx
<Stack.Title asChild>
  <MyCustomTitle />
</Stack.Title>
```

### `children`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：[ReactNode](https://reactnative.dev/docs/react-node)

标题内容。传入字符串即为纯文本标题；启用 `asChild` 时也可传入自定义组件。

### `large`

支持的平台：iOS。

可选 • 类型：`boolean`

启用大标题模式。

### `largeStyle`

支持的平台：iOS。

可选 • 类型：StyleProp<{ color: [ColorValue](https://reactnative.dev/docs/colors), fontFamily: TextStyle[fontFamily], fontSize: TextStyle[fontSize], fontWeight: [Exclude](https://www.typescriptlang.org/docs/handbook/utility-types.html#excludeuniontype-excludedmembers)<TextStyle[fontWeight], number\> }\>

大标题头部的样式属性。

### `style`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：StyleProp<{ color: [ColorValue](https://reactnative.dev/docs/colors), fontFamily: TextStyle[fontFamily], fontSize: TextStyle[fontSize], fontWeight: [Exclude](https://www.typescriptlang.org/docs/handbook/utility-types.html#excludeuniontype-excludedmembers)<TextStyle[fontWeight], number\>, textAlign: 'left' | 'center' }\>

### `Stack.Toolbar`

支持的平台：Android、iOS。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[StackToolbarProps](./stack.md#stacktoolbarprops)\>

用于配置 stack 工具栏的组件。

-   使用 `placement="left"` 自定义头部的左侧。
-   使用 `placement="right"` 自定义头部的右侧。
-   使用 `placement="bottom"`（默认值）显示底部工具栏。

如果同一屏幕渲染了该组件的多个实例，组件树中最后渲染的那个会生效。

> **注意：** 将 `Stack.Toolbar` 与 `placement="left"` 或 `placement="right"` 一起使用会自动让头部可见（`headerShown: true`），因为工具栏作为原生头部的一部分渲染。

> **注意：** 使用 `placement="bottom"` 的 `Stack.Toolbar` 只能在 **页面** 组件内部使用，不能在布局组件中使用。

示例

```tsx
import { Stack } from 'expo-router';

export default function Layout() {
  return (
    <Stack>
      <Stack.Screen name="index">
        <Stack.Toolbar placement="left">
          <Stack.Toolbar.Button icon="sidebar.left" onPress={() => alert('Left button pressed!')} />
        </Stack.Toolbar>
        <Stack.Toolbar placement="right">
          <Stack.Toolbar.Button icon="ellipsis.circle" onPress={() => alert('Right button pressed!')} />
        </Stack.Toolbar>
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
      <Stack.Toolbar placement="left">
        <Stack.Toolbar.Button icon="sidebar.left" onPress={() => alert('Left button pressed!')} />
      </Stack.Toolbar>
      <Stack.Toolbar>
        <Stack.Toolbar.Spacer />
        <Stack.Toolbar.Button icon="magnifyingglass" onPress={() => {}} />
        <Stack.Toolbar.Spacer />
      </Stack.Toolbar>
      <ScreenContent />
    </>
  );
}
```

StackToolbarProps

### `asChild`

支持的平台：Android、iOS。

可选 • 类型：`boolean` • 默认：`false`

当为 `true` 时，将子元素作为自定义组件渲染在头部区域，替换默认的头部布局。

仅适用于 `placement="left"` 和 `placement="right"`。

### `backgroundColor`

支持的平台：Android。

可选 • 类型：[ColorValue](https://reactnative.dev/docs/colors)

工具栏及其菜单的背景颜色。

### `buttonContainerColor`

支持的平台：Android。

可选 • 类型：[ColorValue](https://reactnative.dev/docs/colors)

每个头部按钮和菜单按钮背后圆形容器的颜色。可用它让按钮在照片或地图等内容上保持可见。

### `children`

支持的平台：Android、iOS。

可选 • 类型：[ReactNode](https://reactnative.dev/docs/react-node)

用于组合工具栏的子元素。可以包含 Stack.Toolbar.Button、Stack.Toolbar.Menu、Stack.Toolbar.View、Stack.Toolbar.Spacer 以及 Stack.Toolbar.SearchBarSlot（底部位置，仅 iOS）组件。

### `disableImePadding`

支持的平台：Android。

可选 • 类型：`boolean` • 默认：`false`

当为 `true` 时，禁用底部工具栏上的自动键盘（IME）内边距。

仅适用于 Android 上的 `placement="bottom"`。

### `placement`

支持的平台：Android、iOS。

可选 • 类型：`ToolbarPlacement` • 默认：`'bottom'`

工具栏的位置。

-   `'left'`：在头部的左侧区域渲染内容。
-   `'right'`：在头部的右侧区域渲染内容。
-   `'bottom'`：在底部工具栏渲染内容。

### `tintColor`

支持的平台：Android。

可选 • 类型：[ColorValue](https://reactnative.dev/docs/colors)

应用到工具栏项目（按钮、菜单图标、文本）的着色颜色。单个项目可以用自己的 `tintColor` prop 覆盖它。

### `Stack.Screen.BackButton`

支持的平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[StackScreenBackButtonProps](./stack.md#stackscreenbackbuttonprops)\>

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

> **注意：** 如果同一屏幕渲染了该组件的多个实例，组件树中最后渲染的那个会生效。

StackScreenBackButtonProps

### `children`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`string`

返回按钮要显示的标题。

### `displayMode`

支持的平台：iOS。

可选 • 类型：`BackButtonDisplayMode`

返回按钮的显示模式。

### `hidden`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`boolean`

是否隐藏返回按钮。

### `src`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：[ImageSourcePropType](https://reactnative.dev/docs/image#imagesource)

返回按钮的自定义图片来源。

### `style`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`StyleProp<{ fontFamily: string, fontSize: number }>`

返回按钮标题的样式。

### `withMenu`

支持的平台：iOS。

可选 • 类型：`boolean`

长按返回按钮时是否显示上下文菜单。

### `Stack.Toolbar.Badge`

支持的平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<FC<[StackToolbarBadgeProps](https://docs.expo.dev/versions/v58.0.0/sdk/router/stack.md#stacktoolbarbadgeprops)\>\>

StackToolbarBadgeProps

### `children`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`string`

作为徽标显示的文本

### `style`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：StyleProp<[Pick](https://www.typescriptlang.org/docs/handbook/utility-types.html#picktype-keys)<[TextStyle](https://reactnative.dev/docs/text-style-props), 'color' | 'backgroundColor' | 'fontSize' | 'fontWeight' | 'fontFamily'\>\>
### `Stack.Toolbar.Button`

支持的平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<FC<[StackToolbarButtonProps](./stack.md#stacktoolbarbuttonprops)\>\>

StackToolbarButtonProps

### `accessibilityHint`

支持的平台：iOS。

可选 • 类型：`string`

### `accessibilityLabel`

支持的平台：Android、iOS。

可选 • 类型：`string`

由屏幕阅读器（TalkBack/VoiceOver）朗读的无障碍标签。

> **参见：** [Android —— Compose 图形元素的无障碍](https://developer.android.com/develop/ui/compose/accessibility/api-defaults#graphic-elements) 与 [Apple —— 在应用中支持 VoiceOver](https://developer.apple.com/documentation/uikit/supporting-voiceover-in-your-app#Update-your-apps-accessibility) 了解更多信息。

### `children`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：[ReactNode](https://reactnative.dev/docs/react-node)

指定按钮内容有两种方式：

示例

```tsx
import { Stack } from 'expo-router';

export default function Page() {
  return (
    <>
      <Stack.Toolbar placement="left">
        <Stack.Toolbar.Button icon="star.fill">As text passed as children</Stack.Toolbar.Button>
      </Stack.Toolbar>
      <ScreenContent />
    </>
  );
}
```

示例

```tsx
import { Stack } from 'expo-router';

export default function Page() {
  return (
    <>
      <Stack.Toolbar placement="left">
        <Stack.Toolbar.Button>
          <Stack.Toolbar.Icon sf="star.fill" />
          <Stack.Toolbar.Label>As components</Stack.Toolbar.Label>
          <Stack.Toolbar.Badge>3</Stack.Toolbar.Badge>
        </Stack.Toolbar.Button>
      </Stack.Toolbar>
      <ScreenContent />
    </>
  );
}
```

> **注意**：使用图标时，标签不会显示，仅用于无障碍目的。徽标仅在左侧/右侧位置受支持，底部位置不支持（iOS 工具栏限制）。

### `disabled`

支持的平台：Android、iOS。

可选 • 类型：`boolean`

### `hidden`

支持的平台：Android、iOS。

可选 • 类型：`boolean` • 默认：`false`

按钮是否应隐藏。

### `hidesSharedBackground`

支持的平台：iOS 26+。

可选 • 类型：`boolean`

是否隐藏共享背景。

### `icon`

支持的平台：Android、iOS。

可选 • 字面量类型：`union`

按钮中显示的图标。

在 Android 上仅支持图片源。

在 iOS 上，它可以是表示 SFSymbol 的字符串、图片源或 xcasset。

> **注意**：在 iOS 上用于 `placement="bottom"` 时，仅支持字符串形式的 SFSymbol。请使用 `image` prop 提供自定义图片。

可接受的值为：[ImageSourcePropType](https://reactnative.dev/docs/image#imagesource) | [SFSymbols7_0](https://github.com/nandorojo/sf-symbols-typescript)

### `iconRenderingMode`

支持的平台：Android、iOS。

可选 • 字面量类型：`string`

控制基于图片的图标如何渲染。

-   `'template'`：为图标应用着色颜色
-   `'original'`：保留图标原有颜色（适用于多色图标）

**iOS 上的默认行为：**

-   如果指定了 `tintColor`，默认为 `'template'`
-   如果没有 `tintColor`，默认为 `'original'`

**在 Android 上：** 默认为 `'template'`。

该 prop 只影响基于图片的图标（不影响 SF Symbols）。

> **参见：** [Apple 文档](https://developer.apple.com/documentation/uikit/uiimage/renderingmode-swift.enum) 了解更多信息。

可接受的值为：`'template'` | `'original'`

### `image`

支持的平台：iOS。

可选 • 字面量类型：`union`

按钮中显示的图片。

> **注意**：该 prop 仅在 `placement="bottom"` 的工具栏中受支持。

可接受的值为：[SharedRef](https://docs.expo.dev/versions/v58.0.0/sdk/expo.md#sharedreftype)<'image', Record<never, never\>\> | `null`

### `onPress`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`() => void`

### `selected`

支持的平台：iOS。

可选 • 类型：`boolean`

按钮是否处于选中状态

> **参见：** [Apple 文档](https://developer.apple.com/documentation/uikit/uibarbuttonitem/isselected) 了解更多信息

### `separateBackground`

支持的平台：iOS。

可选 • 类型：`boolean` • 默认：`false`

是否将该项目的背景与其他头部项目分开。

### `style`

支持的平台：Android、iOS。

可选 • 类型：StyleProp<[TextStyle](https://reactnative.dev/docs/text-style-props)\>

头部项目标签的样式。

### `tintColor`

支持的平台：Android、iOS。

可选 • 类型：[ColorValue](https://reactnative.dev/docs/colors)

应用到按钮项目的着色颜色。

> **参见：** - [Apple 文档](https://developer.apple.com/documentation/uikit/uibarbuttonitem/tintcolor) 了解更多信息。
> 
> -   [Android 文档](https://developer.android.com/develop/ui/compose/graphics/images/customize#tint-image) 了解更多信息。

### `variant`

支持的平台：iOS。

可选 • 字面量类型：`string` • 默认：`'plain'`

可接受的值为：`'done'` | `'plain'` | `'prominent'`

### `Stack.Toolbar.Icon`

支持的平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<FC<[StackToolbarIconProps](https://docs.expo.dev/versions/v58.0.0/sdk/router/stack.md#stacktoolbariconprops)\>\>

StackToolbarIconProps

### `renderingMode`

支持的平台：Android、iOS。

可选 • 字面量类型：`string`

控制图片图标如何渲染。

-   `'template'`：为图标应用着色颜色
-   `'original'`：保留图标原有颜色

**iOS 上的默认行为：**

-   父级有 `tintColor`：默认为 `'template'`
-   父级没有 `tintColor`：默认为 `'original'`

**在 Android 上：** 默认为 `'template'`。设置 `'original'` 会跳过着色，从而保留图标源颜色。

可接受的值为：`'template'` | `'original'`

### `src`

支持的平台：Android、iOS、tvOS、Web。

类型：[ImageSourcePropType](https://reactnative.dev/docs/image#imagesource)

### `sf`

支持的平台：iOS。

类型：[SFSymbol](https://github.com/nandorojo/sf-symbols-typescript)

要显示的 SF Symbol 名称。

### `xcasset`

支持的平台：iOS。

类型：`string`

Xcode 资源目录（`.xcassets`）中图片的名称。

### `Stack.Toolbar.Label`

支持的平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<FC<[StackToolbarLabelProps](https://docs.expo.dev/versions/v58.0.0/sdk/router/stack.md#stacktoolbarlabelprops)\>\>

StackToolbarLabelProps

### `children`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`string`

作为标签页标签显示的文本。

### `Stack.Toolbar.Menu`

支持的平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<FC<[StackToolbarMenuProps](./stack.md#stacktoolbarmenuprops)\>\>

StackToolbarMenuProps

### `accessibilityHint`

支持的平台：iOS。

可选 • 类型：`string`

### `accessibilityLabel`

支持的平台：Android、iOS。

可选 • 类型：`string`

由屏幕阅读器（TalkBack/VoiceOver）朗读的无障碍标签。

> **参见：** [Android —— Compose 图形元素的无障碍](https://developer.android.com/develop/ui/compose/accessibility/api-defaults#graphic-elements) 与 [Apple —— 在应用中支持 VoiceOver](https://developer.apple.com/documentation/uikit/supporting-voiceover-in-your-app#Update-your-apps-accessibility) 了解更多信息。

### `children`

支持的平台：Android、iOS。

可选 • 类型：[ReactNode](https://reactnative.dev/docs/react-node)

菜单内容——可以包含图标、标签、徽标和菜单操作。

示例

```tsx
<Stack.Toolbar.Menu>
  <Stack.Toolbar.Icon sfSymbol="ellipsis.circle" />
  <Stack.Toolbar.Label>Options</Stack.Toolbar.Label>
  <Stack.Toolbar.MenuAction onPress={() => {}}>Action 1</Stack.Toolbar.MenuAction>
</Stack.Toolbar.Menu>
```

> **已废弃：** 该 prop 无效。Material 3 Expressive 菜单会自行设置每个分组的圆角形状。

### `cornerRadius`

支持的平台：Android。

可选 • 类型：`number`

下拉菜单容器的圆角半径，单位为 dp。

### `destructive`

支持的平台：iOS。

可选 • 类型：`boolean`

如果为 `true`，菜单项将以破坏性样式显示。

> **参见：** [Apple 文档](https://developer.apple.com/documentation/uikit/uimenuelement/attributes/destructive) 了解更多信息。

### `disabled`

支持的平台：Android、iOS。

可选 • 类型：`boolean`

### `elementSize`

支持的平台：iOS 16.0+。

可选 • 字面量类型：`string`

菜单元素的首选尺寸。

> **注意**：该 prop 仅在 `Stack.Toolbar.Bottom` 中受支持。

> **参见：** [Apple 文档](https://developer.apple.com/documentation/uikit/uimenu/preferredelementsize) 了解更多信息。

可接受的值为：`'auto'` | `'small'` | `'medium'` | `'large'`

### `hidden`

支持的平台：Android、iOS。

可选 • 类型：`boolean` • 默认：`false`

菜单是否应隐藏。

### `hidesSharedBackground`

支持的平台：iOS 26+。

可选 • 类型：`boolean`

是否隐藏共享背景。

> **参见：** [Apple 官方文档](https://developer.apple.com/documentation/uikit/uibarbuttonitem/hidessharedbackground) 了解更多信息。

### `icon`

支持的平台：Android、iOS。

可选 • 字面量类型：`union`

菜单项的图标。

可以是 SF Symbol 名称或图片源。

> **注意**：在 iOS 上用于 `placement="bottom"` 时，仅支持字符串形式的 SFSymbol。请使用 `image` prop 提供自定义图片。

> **注意（Android）**：菜单根层只渲染 `ImageSourcePropType` 类型的图标。SF Symbols 和 `xcasset` 名称会被静默丢弃——请提供 `require()` 或 `{ uri }` 源。

可接受的值为：[ImageSourcePropType](https://reactnative.dev/docs/image#imagesource) | [SFSymbols7_0](https://github.com/nandorojo/sf-symbols-typescript)

### `iconRenderingMode`

支持的平台：Android、iOS。

可选 • 字面量类型：`string`

控制基于图片的图标如何渲染。

-   `'template'`：为图标应用着色颜色（适用于单色图标）
-   `'original'`：保留图标原有颜色（适用于多色图标）

**iOS 上的默认行为：**

-   如果指定了 `tintColor`，默认为 `'template'`
-   如果没有 `tintColor`，默认为 `'original'`

**在 Android 上：** 默认为 `'template'`。

该 prop 只影响基于图片的图标（不影响 SF Symbols）。

> **参见：** [Apple 文档](https://developer.apple.com/documentation/uikit/uiimage/renderingmode-swift.enum) 了解更多信息。

可接受的值为：`'template'` | `'original'`

### `image`

支持的平台：iOS。

可选 • 字面量类型：`union`

菜单项要显示的图片。

> **注意**：该 prop 仅在 `placement="bottom"` 的工具栏中受支持。

可接受的值为：[SharedRef](https://docs.expo.dev/versions/v58.0.0/sdk/expo.md#sharedreftype)<'image', Record<never, never\>\> | `null`

### `inline`

支持的平台：Android、iOS。

可选 • 类型：`boolean`

如果为 `true`，菜单将以行内方式显示。也就是说菜单不会折叠。

> **注意**：行内菜单仅在子菜单中受支持。

> **参见：** [Apple 文档](https://developer.apple.com/documentation/uikit/uimenu/options-swift.struct/displayinline) 了解更多信息。

### `palette`

支持的平台：iOS。

可选 • 类型：`boolean`

如果为 `true`，菜单将以调色板形式显示。也就是说菜单会以单行显示。

> **注意**：调色板菜单仅在子菜单中受支持。

> **参见：** [Apple 文档](https://developer.apple.com/documentation/uikit/uimenu/options-swift.struct/displayaspalette) 了解更多信息。

### `separateBackground`

支持的平台：iOS。

可选 • 类型：`boolean` • 默认：`false`

是否将该项目的背景与其他头部项目分开。

### `style`

支持的平台：Android、iOS。

可选 • 类型：`StyleProp<BasicTextStyle>`

头部项目标签的样式。

### `tintColor`

支持的平台：Android、iOS。

可选 • 类型：[ColorValue](https://reactnative.dev/docs/colors)

应用到按钮项目的着色颜色。

> **参见：** - [Apple 文档](https://developer.apple.com/documentation/uikit/uibarbuttonitem/tintcolor) 了解更多信息。
> 
> -   [Android 文档](https://developer.android.com/develop/ui/compose/graphics/images/customize#tint-image) 了解更多信息。

### `title`

支持的平台：Android、iOS。

可选 • 类型：`string`

可选的标题，显示在菜单顶部。

### `variant`

支持的平台：iOS。

可选 • 字面量类型：`string` • 默认：`'plain'`

可接受的值为：`'done'` | `'plain'` | `'prominent'`

### `Stack.Toolbar.MenuAction`

支持的平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<FC<[StackToolbarMenuActionProps](./stack.md#stacktoolbarmenuactionprops)\>\>

StackToolbarMenuActionProps

### `children`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：[ReactNode](https://reactnative.dev/docs/react-node)

可以是 Icon、Label 或字符串标题。

### `destructive`

支持的平台：Android、iOS。

可选 • 类型：`boolean`

如果为 `true`，菜单项将以破坏性样式显示。

> **参见：** [Apple 文档](https://developer.apple.com/documentation/uikit/uimenuelement/attributes/destructive) 了解更多信息。

### `disabled`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`boolean`

如果为 `true`，菜单项将被禁用且无法选择。

> **参见：** [Apple 文档](https://developer.apple.com/documentation/uikit/uimenuelement/attributes/disabled) 了解更多信息。

### `discoverabilityLabel`

支持的平台：iOS。

可选 • 类型：`string`

一个详尽的标题，用于说明该操作的用途。

### `hidden`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`boolean`

### `icon`

支持的平台：Android、iOS、tvOS、Web。

可选 • 字面量类型：`union`

菜单操作的图标。

可以是 SF Symbol 名称或图片源。

> **注意（Android）**：只渲染 `ImageSourcePropType` 类型的图标。SF Symbols 会被静默丢弃。请提供 `require()` 或 `{ uri }` 源。

可接受的值为：[ImageSourcePropType](https://reactnative.dev/docs/image#imagesource) | [SFSymbols7_0](https://github.com/nandorojo/sf-symbols-typescript)

### `iconRenderingMode`

支持的平台：iOS。

可选 • 字面量类型：`string`

控制 iOS 上基于图片的图标如何渲染。

-   `'template'`：iOS 为图标应用着色颜色（适用于单色图标）
-   `'original'`：保留图标原有颜色（适用于多色图标）

**默认行为：**

-   如果指定了 `tintColor`，默认为 `'template'`
-   如果没有 `tintColor`，默认为 `'original'`

该 prop 只影响基于图片的图标（不影响 SF Symbols）。

> **参见：** [Apple 文档](https://developer.apple.com/documentation/uikit/uiimage/renderingmode-swift.enum) 了解更多信息。

可接受的值为：`'template'` | `'original'`

### `image`

支持的平台：iOS。

可选 • 字面量类型：`union`

菜单操作要显示的图片。

> **注意**：该 prop 仅在 `Stack.Toolbar.Bottom` 中受支持。

可接受的值为：[SharedRef](https://docs.expo.dev/versions/v58.0.0/sdk/expo.md#sharedreftype)<'image', Record<never, never\>\> | `null`

### `isOn`

支持的平台：Android、iOS。

可选 • 类型：`boolean`

如果为 `true`，菜单项将以选中状态显示。

### `onPress`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`() => void`

### `subtitle`

支持的平台：iOS。

可选 • 类型：`string`

菜单项的可选副标题。

> **参见：** [Apple 文档](https://developer.apple.com/documentation/uikit/uimenuelement/subtitle) 了解更多信息。

### `unstable_keepPresented`

支持的平台：Android、iOS。

可选 • 类型：`boolean`

如果为 `true`，选中该操作后菜单将保持显示。

之所以标记为不稳定，是因为在 iOS 上选中操作时会重建菜单，这会关闭所有已打开的子菜单并重置滚动位置。

> **参见：** [Apple 文档](https://developer.apple.com/documentation/uikit/uimenuelement/attributes/keepsmenupresented) 了解更多信息。

### `Stack.Toolbar.SearchBarSlot`

支持的平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<FC<[StackToolbarSearchBarSlotProps](./stack.md#stacktoolbarsearchbarslotprops)\>\>

StackToolbarSearchBarSlotProps

### `hidden`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`boolean` • 默认：`false`

搜索栏槽位是否应隐藏。

### `hidesSharedBackground`

支持的平台：iOS 26+。

可选 • 类型：`boolean`

是否隐藏共享背景。

### `separateBackground`

支持的平台：iOS 26+。

可选 • 类型：`boolean`

该搜索栏槽位的背景是否与相邻项目分开。当该 prop 为 `true` 时，搜索栏将始终以 `integratedButton` 形式渲染。

为了以独立背景渲染搜索栏，请确保相邻工具栏项目的 `separateBackground` 设为 `true`，或使用 `Stack.Toolbar.Spacer` 创建间距。

示例

```tsx
<Stack.SearchBar onChangeText={()=>{}} />
<Stack.Toolbar placement="bottom">
  <Stack.Toolbar.SearchBarSlot />
  <Stack.Toolbar.Spacer />
  <Stack.Toolbar.Button icon="square.and.pencil" />
</Stack.Toolbar>
```

### `Stack.Toolbar.Spacer`

支持的平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<FC<[StackToolbarSpacerProps](./stack.md#stacktoolbarspacerprops)\>\>

StackToolbarSpacerProps

### `hidden`

支持的平台：Android、iOS。

可选 • 类型：`boolean` • 默认：`false`

该间隔件是否应隐藏。

### `sharesBackground`

支持的平台：iOS 26+。

可选 • 类型：`boolean`

该间隔件是否与相邻项目共享背景。

仅在底部位置可用。

### `width`

支持的平台：Android、iOS。

可选 • 类型：`number`

间隔元素的宽度。

在左侧/右侧位置，宽度为必填项。在底部位置，如果未提供宽度，间隔件将具有弹性并扩展以填满可用空间。

> **注意：** 在 Android 上，任何位置都要求提供 `width`。

### `Stack.Toolbar.View`

支持的平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<FC<[StackToolbarViewProps](./stack.md#stacktoolbarviewprops)\>\>

StackToolbarViewProps

### `asChild`

支持的平台：Android、iOS。

可选 • 类型：`boolean` • 默认：`false`

当为 `true` 时，将子元素作为自定义组件渲染在头部区域，替换默认的头部布局。

仅适用于 `placement="left"` 和 `placement="right"`。

### `backgroundColor`

支持的平台：Android。

可选 • 类型：[ColorValue](https://reactnative.dev/docs/colors)

工具栏及其菜单的背景颜色。

### `buttonContainerColor`

支持的平台：Android。

可选 • 类型：[ColorValue](https://reactnative.dev/docs/colors)

每个头部按钮和菜单按钮背后圆形容器的颜色。可用它让按钮在照片或地图等内容上保持可见。

### `children`

支持的平台：Android、iOS。

可选 • 类型：[ReactNode](https://reactnative.dev/docs/react-node)

用于组合工具栏的子元素。可以包含 Stack.Toolbar.Button、Stack.Toolbar.Menu、Stack.Toolbar.View、Stack.Toolbar.Spacer 以及 Stack.Toolbar.SearchBarSlot（底部位置，仅 iOS）组件。

### `disableImePadding`

支持的平台：Android。

可选 • 类型：`boolean` • 默认：`false`

当为 `true` 时，禁用底部工具栏上的自动键盘（IME）内边距。

仅适用于 Android 上的 `placement="bottom"`。

### `placement`

支持的平台：Android、iOS。

可选 • 类型：`ToolbarPlacement` • 默认：`'bottom'`

工具栏的位置。

-   `'left'`：在头部的左侧区域渲染内容。
-   `'right'`：在头部的右侧区域渲染内容。
-   `'bottom'`：在底部工具栏渲染内容。

### `tintColor`

支持的平台：Android。

可选 • 类型：[ColorValue](https://reactnative.dev/docs/colors)

应用到工具栏项目（按钮、菜单图标、文本）的着色颜色。单个项目可以用自己的 `tintColor` prop 覆盖它。

### `children`

支持的平台：Android、iOS。

可选 • 类型：`ReactElement<unknown, string | JSXElementConstructor<any>>`

可以是任意 React 节点。

### `hidden`

支持的平台：Android、iOS。

可选 • 类型：`boolean` • 默认：`false`

该视图是否应隐藏。

### `hidesSharedBackground`

支持的平台：iOS 26+。

可选 • 类型：`boolean`

是否隐藏共享背景。

> **参见：** [Apple 官方文档](https://developer.apple.com/documentation/uikit/uibarbuttonitem/hidessharedbackground) 了解更多信息。

### `separateBackground`

支持的平台：iOS。

可选 • 类型：`boolean` • 默认：`false`

是否将该项目的背景与其他项目分开。

仅在底部位置可用。

## 接口

### `StackHeaderItemSharedProps`

支持的平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| accessibilityHint(optional) | `string` | - |
| accessibilityLabel(optional) | `string` | - |
| children(optional) | [ReactNode](https://reactnative.dev/docs/react-node) | - |
| disabled(optional) | `boolean` | - |
| hidesSharedBackground(optional) | `boolean` | - |
| icon(optional) | [ImageSourcePropType](https://reactnative.dev/docs/image#imagesource) \| [SFSymbols7_0](https://github.com/nandorojo/sf-symbols-typescript) | - |
| iconRenderingMode(optional) | `'template' \| 'original'` | 支持的平台：Android、iOS。控制基于图片的图标如何渲染。`'template'`：为图标应用着色颜色。`'original'`：保留图标原有颜色（适用于多色图标）。**iOS 上的默认行为：**。如果指定了 `tintColor`，默认为 `'template'`。如果没有 `tintColor`，默认为 `'original'`。**在 Android 上：** 默认为 `'template'`。除非显式设置 `'original'`，否则图标始终通过 Compose 的 `Icon` 渲染并着色。该 prop 只影响基于图片的图标（不影响 SF Symbols）。参见：Apple 文档 了解更多信息。 |
| separateBackground(optional) | `boolean` | - |
| style(optional) | `StyleProp<BasicTextStyle>` | - |
| tintColor(optional) | [ColorValue](https://reactnative.dev/docs/colors) | - |
| variant(optional) | `'done' \| 'plain' \| 'prominent'` | 默认：`'plain'` |
