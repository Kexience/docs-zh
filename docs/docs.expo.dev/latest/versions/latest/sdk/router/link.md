---
source_url: https://docs.expo.dev/versions/latest/sdk/router/link
source_hash: sha256:98be9de4338b4f98a4692e95e6b1ea9269ccc1b66c5d7eb10ce9ddc28d13e522
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Router Link

一个 Expo Router API，提供 Link、Redirect、预览和缩放过渡组件。

Android、iOS、tvOS、Web，已包含在 Expo Go 中

推荐版本：~58.0.34

一个 Expo Router API，提供在路由之间导航的组件，包括链接、重定向、预览和缩放过渡。

> 安装与配置请参见 [Expo Router](../router.md) 参考文档。

## 用法

```tsx
import { Link } from 'expo-router';

export default function Page() {
  return <Link href="/about">About</Link>;
}
```

关于在路由之间导航的更多信息，请阅读导航指南：

[在页面之间导航](../../../../router/basics/navigation.md) — 了解如何在 Expo Router 中在页面之间导航。

## API

```js
import { Link, Redirect } from 'expo-router';
```

## 组件

### `Link`

支持平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[LinkProps](./link.md#linkprops)\>

使用 [`href`](./link.md#href) 渲染指向另一个路由的链接的组件。默认情况下，它接收 children 并把它们包裹在 `<Text>` 组件中。

在 Web 上使用锚点标签（`<a>`），并执行客户端导航，以保留网站状态并加快导航速度。Web 专属属性如 `target`、`rel` 和 `download` 都受支持，并会在 Web 上传给锚点标签。更多细节参见 [`WebAnchorProps`](./link.md#webanchorprops)。

> **注意**：客户端导航对单页应用和[静态渲染](https://docs.expo.dev/router/web/static-rendering.md)都有效。

示例

```tsx
import { Link } from 'expo-router';
import { View } from 'react-native';

export default function Route() {
 return (
  <View>
   <Link href="/about">About</Link>
  </View>
 );
}
```

LinkProps

### `asChild`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：`boolean`

用于自定义 `Link` 组件。它会把所有 props 转发给 `Link` 的第一个子元素。注意子组件必须接受 `onPress` 或 `onClick` props。`href` 和 `role` 也会传给子元素。

示例

```tsx
import { Link } from 'expo-router';
import { Pressable, Text } from 'react-native';

export default function Route() {
 return (
  <View>
   <Link href="/home" asChild>
     <Pressable>
      <Text>Home</Text>
     </Pressable>
   </Link>
  </View>
 );
}
```

### `className`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：`string`

在原生端，它可与 Nativewind 之类的 CSS 互操作工具配合使用。在 Web 上，它会直接设置 HTML 的 `class`。

### `dangerouslySingular`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：[SingularOptions](https://docs.expo.dev/versions/v58.0.0/sdk/router.md#singularoptions)

在 Stack 中导航时，如果目标有效，那么历史记录中符合唯一性约束的屏幕会被移除。

与 `push` 一起使用时，即使没有发生导航，历史记录也会被过滤。

### `dismissTo`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：`boolean`

在 stack 中时，它会一直关闭屏幕，直到到达提供的 `href`。如果找不到该 href，则会用提供的 `href` 替换当前屏幕。

示例

```tsx
import { Link } from 'expo-router';
import { View } from 'react-native';

export default function Route() {
 return (
  <View>
    <Link dismissTo href="/feed">Close modal</Link>
  </View>
 );
}
```

### `href`

支持平台：Android、iOS、tvOS、Web。

字面量类型：`union`

要导航到的路由路径。可以是：

-   **string**：完整路径，如 `/profile/settings`，或相对路径，如 `../settings`。
-   **object**：一个包含 `pathname` 和可选 `params` 的对象。`pathname` 可以是完整路径，如 `/profile/settings`，也可以是相对路径，如 `../settings`。params 可以是键值对组成的对象。

示例

```tsx Dynamic
import { Link } from 'expo-router';
import { View } from 'react-native';

export default function Route() {
 return (
  <View>
   <Link href="/about">About</Link>
   <Link
    href={{
      pathname: '/user/[id]',
      params: { id: 'bacon' }
    }}>
      View user
   </Link>
  </View>
 );
}
```

可接受的值为：`string` | [HrefObject](https://docs.expo.dev/versions/v58.0.0/sdk/router.md#hrefobject)

### `onPress`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：(event: [MouseEvent](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent)<[HTMLAnchorElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement), [MouseEvent](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent)\> | GestureResponderEvent) => void

按下时调用该函数。Text 本身支持带默认高亮状态的按下处理（可用 suppressHighlighting 禁用）。

### `prefetch`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：`boolean`

当组件在获得焦点的屏幕上渲染时，预取该路由。

### `push`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：`boolean`

始终推入新路由，绝不弹出或替换到已有路由。你可以多次推入当前路由，或使用新的参数推入。

示例

```tsx
import { Link } from 'expo-router';
import { View } from 'react-native';

export default function Route() {
 return (
  <View>
    <Link push href="/feed">Login</Link>
  </View>
 );
}
```

### `ref`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：Ref<[Text](https://reactnative.dev/docs/text)\>

### `relativeToDirectory`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：`boolean`

相对 URL 引用既可以相对于目录，也可以相对于文档。默认情况下，相对路径相对于文档。

> **另见：** [Mozilla 文档中关于解析相对引用的说明](https://developer.mozilla.org/en-US/docs/Web/API/URL_API/Resolving_relative_references)。

### `replace`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：`boolean`

从历史记录中移除当前路由，并用指定的 URL 替换它。这对于[重定向](https://docs.expo.dev/router/reference/redirects.md)很有用。

示例

```tsx
import { Link } from 'expo-router';
import { View } from 'react-native';

export default function Route() {
 return (
  <View>
    <Link replace href="/feed">Login</Link>
  </View>
 );
}
```

### `withAnchor`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：`boolean`

用当前路由替换初始屏幕。

#### 继承的属性

-   [Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<[TextProps](https://reactnative.dev/docs/text#props), 'href'\>
-   [WebAnchorProps](./link.md#webanchorprops)

### `Redirect`

支持平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[RedirectProps](./link.md#redirectprops)\>

组件挂载后立即重定向到 `href`。

示例

```tsx
import { View, Text } from 'react-native';
import { Redirect } from 'expo-router';

export default function Page() {
 const { user } = useAuth();

 if (!user) {
   return <Redirect href="/login" />;
 }

 return (
   <View>
     <Text>Welcome Back!</Text>
   </View>
 );
}
```

RedirectProps

### `href`

支持平台：Android、iOS、tvOS、Web。

类型：[Href](https://docs.expo.dev/versions/v58.0.0/sdk/router.md#hreft)

要导航到的路由路径。可以是：

-   **string**：完整路径，如 `/profile/settings`，或相对路径，如 `../settings`。
-   **object**：一个包含 `pathname` 和可选 `params` 的对象。`pathname` 可以是完整路径，如 `/profile/settings`，也可以是相对路径，如 `../settings`。params 可以是键值对组成的对象。

示例

```tsx Dynamic
import { Redirect } from 'expo-router';

export default function RedirectToAbout() {
 return (
   <Redirect href="/about" />
 );
}
```

### `relativeToDirectory`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：`boolean`

相对 URL 引用既可以相对于目录，也可以相对于文档。默认情况下，相对路径相对于文档。

> **另见：** [Mozilla 文档中关于解析相对引用的说明](https://developer.mozilla.org/en-US/docs/Web/API/URL_API/Resolving_relative_references)。

### `withAnchor`

支持平台：Android、iOS、tvOS、Web。

可选 • 类型：`boolean`

用当前路由替换初始屏幕。

### `Link.AppleZoom`

支持平台：iOS 18+。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[LinkAppleZoomProps](./link.md#linkapplezoomprops)\>

当该组件在 Link 内部使用时，导航到该链接的 href 时会使用[缩放过渡](https://developer.apple.com/documentation/uikit/enhancing-your-app-with-fluid-transitions?language=objc)。

LinkAppleZoomProps

### `alignmentRect`

支持平台：iOS 18+。

可选 • 类型：`{ height: number, width: number, x: number, y: number }`

定义用于缩放过渡对齐的矩形。该矩形在缩放后屏幕的坐标空间中指定。

#### 继承的属性

-   `PropsWithChildren`

### `Link.AppleZoomTarget`

支持平台：iOS 18+。

类型：React.Iterable<{ children: [ReactNode](https://reactnative.dev/docs/react-node) }\>

定义 Apple 缩放过渡的目标。

示例

```tsx
import { Link } from 'expo-router';

export default function Screen() {
 return (
  <View style={{ flex: 1, justifyContent: 'center', alignItems: 'center' }}>
   <Link.AppleZoomTarget>
     <Image source={require('../assets/image.png')} style={{ width: 200, height: 200 }} />
   </Link.AppleZoomTarget>
  </View>
 );
}
```

### `Link.Menu`

支持平台：iOS。

类型：React.Element<[LinkMenuProps](./link.md#linkmenuprops)\>

为链接把上下文菜单操作分组。

如果在单个 `Link` 中使用多个 `Link.Menu` 组件，只有第一个会被渲染。只有 `Link.MenuAction` 和 `Link.Menu` 组件可以作为子元素。

示例

```tsx
<Link.Menu>
  <Link.MenuAction title="Action 1" onPress={() => {}} />
  <Link.MenuAction title="Action 2" onPress={() => {}} />
</Link.Menu>
```

LinkMenuProps

### `children`

支持平台：iOS。

可选 • 类型：[ReactNode](https://reactnative.dev/docs/react-node)

### `destructive`

支持平台：iOS。

可选 • 类型：`boolean`

如果为 `true`，菜单项会以破坏性样式显示。

> **另见：** [Apple 文档](https://developer.apple.com/documentation/uikit/uimenu/options-swift.struct/destructive)，了解更多信息。

> **已弃用：** 请改用 `palette` prop。

### `displayAsPalette`

支持平台：iOS。

可选 • 类型：`boolean`

> **已弃用：** 请改用 `inline` prop。

### `displayInline`

支持平台：iOS。

可选 • 类型：`boolean`

### `elementSize`

支持平台：iOS 16.0+。

可选 • 字面量类型：`string`

菜单元素的首选大小。使用 `palette` 时 `elementSize` 属性会被忽略。

> **另见：** [Apple 文档](https://developer.apple.com/documentation/uikit/uimenu/preferredelementsize)，了解更多信息。

可接受的值为：`'auto'` | `'small'` | `'medium'` | `'large'`

### `icon`

支持平台：iOS。

可选 • 类型：[SFSymbols7_0](https://github.com/nandorojo/sf-symbols-typescript)

与菜单项一起显示的可选 SF Symbol。

### `image`

支持平台：iOS。

可选 • 字面量类型：`union`

使用 `expo-image` 的 `useImage()` hook 加载的自定义图片。两者都提供时，它优先于 `icon`（SF Symbol）。

示例

```tsx
import { useImage } from 'expo-image';
import { Link } from 'expo-router';

const customIcon = useImage('https://simpleicons.org/icons/expo.svg', {
  maxWidth: 24,
  maxHeight: 24,
});

<Link.Menu image={customIcon} title="Menu">
  <Link.MenuAction title="Action" onPress={() => {}} />
</Link.Menu>
```

可接受的值为：[SharedRef](https://docs.expo.dev/versions/v58.0.0/sdk/expo.md#sharedreftype)<'image', Record<never, never\>\> | `null`

### `inline`

支持平台：iOS。

可选 • 类型：`boolean`

如果为 `true`，菜单会以行内方式显示。这意味着菜单不会被折叠

> **另见：** [Apple 文档](https://developer.apple.com/documentation/uikit/uimenu/options-swift.struct/displayinline)，了解更多信息。

### `palette`

支持平台：iOS。

可选 • 类型：`boolean`

如果为 `true`，菜单会以调色板（palette）形式显示。这意味着菜单会显示为一行。使用 palette 时 `elementSize` 属性会被忽略，所有项都是 `elementSize="small"`。若要水平显示带标题的操作，请改用 `elementSize="medium"` 而不是 `palette`。

> **注意**：调色板菜单仅在子菜单中受支持。

> **另见：** [Apple 文档](https://developer.apple.com/documentation/uikit/uimenu/options-swift.struct/displayaspalette)，了解更多信息。

### `subtitle`

支持平台：iOS。

可选 • 类型：`string`

子菜单的可选副标题。不会显示在 `inline` 菜单上。

> **另见：** [Apple 文档](https://developer.apple.com/documentation/uikit/uimenuelement/subtitle)，了解更多信息。

### `title`

支持平台：iOS。

可选 • 类型：`string`

菜单项的标题

### `Link.MenuAction`

支持平台：iOS。

类型：React.Element<[LinkMenuActionProps](./link.md#linkmenuactionprops)\>

该组件为链接渲染上下文菜单操作。它只应作为 `Link.Menu` 或 `LinkMenu` 的子元素使用。

LinkMenuActionProps

### `children`

支持平台：iOS。

可选 • 类型：[ReactNode](https://reactnative.dev/docs/react-node)

菜单项的标题。

### `destructive`

支持平台：iOS。

可选 • 类型：`boolean`

如果为 `true`，菜单项会以破坏性样式显示。

> **另见：** [Apple 文档](https://developer.apple.com/documentation/uikit/uimenuelement/attributes/destructive)，了解更多信息。

### `disabled`

支持平台：iOS。

可选 • 类型：`boolean`

如果为 `true`，菜单项会被禁用且不可选中。

> **另见：** [Apple 文档](https://developer.apple.com/documentation/uikit/uimenuelement/attributes/disabled)，了解更多信息。

### `discoverabilityLabel`

支持平台：iOS。

可选 • 类型：`string`

解释该操作用途的详细标题。

### `hidden`

支持平台：iOS。

可选 • 类型：`boolean` • 默认值：`false`

菜单元素是否应隐藏。

> **另见：** [Apple 文档](https://developer.apple.com/documentation/uikit/uimenuelement/attributes/hidden)，了解更多信息。

### `icon`

支持平台：iOS。

可选 • 类型：[SFSymbols7_0](https://github.com/nandorojo/sf-symbols-typescript)

与菜单项一起显示的 SF Symbol。

### `image`

支持平台：iOS。

可选 • 字面量类型：`union`

使用 `expo-image` 的 `useImage()` hook 加载的自定义图片。两者都提供时，它优先于 `icon`（SF Symbol）。

示例

```tsx
import { useImage } from 'expo-image';
import { Link } from 'expo-router';

const customIcon = useImage('https://simpleicons.org/icons/expo.svg', {
  maxWidth: 24,
  maxHeight: 24,
});

<Link.Menu title="Menu">
  <Link.MenuAction image={customIcon} title="Action" onPress={() => {}} />
</Link.Menu>
```

可接受的值为：[SharedRef](https://docs.expo.dev/versions/v58.0.0/sdk/expo.md#sharedreftype)<'image', Record<never, never\>\> | `null`

### `imageRenderingMode`

支持平台：iOS。

可选 • 字面量类型：`string`

控制基于图片的图标在 iOS 上的渲染方式。

-   `'template'`：iOS 会把 tint color 应用到图标
-   `'original'`：保留图标原本的颜色

> **另见：** [Apple 文档](https://developer.apple.com/documentation/uikit/uiimage/renderingmode-swift.enum)，了解更多信息。

可接受的值为：`'template'` | `'original'`

### `isOn`

支持平台：iOS。

可选 • 类型：`boolean`

如果为 `true`，菜单项会以选中状态显示。

### `onPress`

支持平台：iOS。

可选 • 类型：`() => void`

### `subtitle`

支持平台：iOS。

可选 • 类型：`string`

菜单项的可选副标题。

> **另见：** [Apple 文档](https://developer.apple.com/documentation/uikit/uimenuelement/subtitle)，了解更多信息。

> **已弃用：** 请改用 `children` prop。

### `title`

支持平台：iOS。

可选 • 类型：`string`

菜单项的标题。

### `unstable_keepPresented`

支持平台：iOS。

可选 • 类型：`boolean`

如果为 `true`，选择操作后菜单会保持呈现状态。

它被标记为不稳定，因为选择操作时会重新创建菜单，这会关闭所有已打开的子菜单并重置滚动位置。

> **另见：** [Apple 文档](https://developer.apple.com/documentation/uikit/uimenuelement/attributes/keepsmenupresented)，了解更多信息。

### `Link.Preview`

支持平台：iOS。

类型：React.Element<[LinkPreviewProps](./link.md#linkpreviewprops)\>

用于渲染和自定义链接预览的组件。

如果 `Link.Preview` 不带任何 props 使用，它会渲染传给 `Link` 的 `href` 的预览。

如果在单个 `Link` 中使用多个 `Link.Preview` 组件，只有第一个会被渲染。

要自定义预览，你可以把自定义内容作为 children 传入。

示例

```tsx
<Link href="/about">
  <Link.Preview>
    <Text>Custom Preview Content</Text>
  </Link.Preview>
</Link>
```

示例

```tsx
<Link href="/about">
  <Link.Preview />
</Link>
```

LinkPreviewProps

### `children`

支持平台：iOS。

可选 • 类型：[ReactNode](https://reactnative.dev/docs/react-node)

### `style`

支持平台：iOS。

可选 • 类型：`LinkPreviewStyle`

预览容器的自定义样式。

注意有些样式可能不起作用，因为它们会被原生视图限制或重置

### `Link.Trigger`

支持平台：iOS。

类型：React.Iterable<[LinkTriggerProps](./link.md#linktriggerprops)\>

作为链接的触发器。该组件内部的内容会作为基础链接的一部分渲染。

如果在单个 `Link` 中使用多个 `Link.Trigger` 组件，只有第一个会被渲染。

示例

```tsx
<Link href="/about">
  <Link.Trigger>
    Trigger
  </Link.Trigger>
</Link>
```

LinkTriggerProps

### `withAppleZoom`

支持平台：iOS 18+。

可选 • 类型：`boolean`

为该链接触发器启用 Apple Zoom Transition 的简写。

设为 `true` 时，触发器会被 `Link.AppleZoom` 包裹。如果 `Link.Trigger` 内已使用了另一个 `Link.AppleZoom`，则会抛出错误。

#### 继承的属性

-   `PropsWithChildren`

## Hooks

### `useIsPreview()`

支持平台：Android、iOS、tvOS、Web。

用于判断当前路由是否在预览中渲染的 hook。

返回：`boolean`

-   如果当前路由在预览中渲染则为 true，否则为 false。

### `usePreventZoomTransitionDismissal(_options)`

支持平台：iOS。

| Parameter | Type |
| --- | --- |
| `_options`(optional) | [UsePreventZoomTransitionDismissalOptions](./link.md#usepreventzoomtransitiondismissaloptions) |

  

限制缩放过渡中允许进行交互式关闭手势的屏幕区域。

该 hook 必须从缩放过渡的目标屏幕（你导航到的屏幕，而不是来源屏幕）调用。它会限制应用用户可以从何处开始滑动手势来关闭屏幕并返回上一个屏幕。

当关闭手势从边界内开始时，屏幕可以被关闭；当关闭手势从边界外开始时，关闭会被完全阻止。未定义的坐标表示该维度不受限制。

> **注意**：每个屏幕只应使用一个该 hook 实例。如果存在多个实例，最后一个渲染的会生效。

返回：`void`

示例

```tsx
// In your destination screen (e.g., app/image.tsx)
import { usePreventZoomTransitionDismissal } from 'expo-router';
import { useWindowDimensions } from 'react-native';
import { Image } from 'expo-image';

export default function ImageScreen() {
  const dimensions = useWindowDimensions();
  // Only allow dismissal from the bottom 200px of the screen
  usePreventZoomTransitionDismissal({
    unstable_dismissalBoundsRect: {
      minY: dimensions.height - 200
    }
  });

  return <Image source={...} style={{ flex: 1 }} />;
}
```

## 接口

### `DismissalBoundsRect`

支持平台：iOS。

定义缩放过渡中允许交互式关闭手势的屏幕边界。

| Property | Type | Description |
| --- | --- | --- |
| maxX(optional) | `number` | 允许关闭手势的最大 X 坐标（右边缘）。 |
| maxY(optional) | `number` | 允许关闭手势的最大 Y 坐标（下边缘）。 |
| minX(optional) | `number` | 允许关闭手势的最小 X 坐标（左边缘）。 |
| minY(optional) | `number` | 允许关闭手势的最小 Y 坐标（上边缘）。 |

### `UsePreventZoomTransitionDismissalOptions`

支持平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| unstable_dismissalBoundsRect(optional) | [DismissalBoundsRect](./link.md#dismissalboundsrect) | 定义允许交互式关闭手势的屏幕边界。每个坐标都是可选的。未定义的坐标表示该维度不受限制。例如，如果只定义了 `minY` 和 `maxY`，则水平手势不受限制，而垂直手势必须位于 Y 边界内。参见：Apple 文档，了解更多信息。 |

## 类型

### `WebAnchorProps`

支持平台：Web。

| Property | Type | Description |
| --- | --- | --- |
| download(optional) | `string` | 指定用户点击链接时应下载 [`href`](./link.md#href)，而不是导航到它。它通常用于指向用户应下载的文件的链接，例如 PDF、图片、文档等。`download` 属性的值即下载文件的文件名。该属性会传给底层的锚点（`<a>`）标签。示例见表格下方的示例 1。 |
| rel(optional) | `string` | 指定 [`href`](./link.md#href) 与当前路由之间的关系。常见值：**nofollow**：告知搜索引擎不应跟随该 `href`。它常用于用户生成的内容或不应影响搜索引擎排名的链接。**noopener**：建议该 `href` 不应访问打开窗口的 `window.opener` 对象，这是一项安全措施，用于防止打开新标签页或窗口的链接可能带来的有害行为。**noreferrer**：请求浏览器在导航到该 `href` 时不发送 `Referer` HTTP 请求头。这可以增强用户隐私。`rel` 属性主要用于信息性和指导性目的，帮助浏览器和网络爬虫更好地决定如何处理和解释网页上的链接。使用合适的 `rel` 值很重要，这样才能确保链接按预期工作，并遵循 Web 开发与 SEO（搜索引擎优化）的最佳实践。该属性会传给底层的锚点（`<a>`）标签。示例见表格下方的示例 2。 |
| target(optional) | `'_self' \| '_blank' \| '_parent' \| '_top' \| string & object` | 指定在何处打开 [`href`](./link.md#href)。**_self**：当前标签页。**_blank**：在新标签页或窗口中打开。**_parent**：在父级浏览上下文中打开。如果没有父级，则默认为 **_self**。**_top**：在最高的浏览上下文祖先中打开。如果没有祖先，则默认为 **_self**。该属性会传给底层的锚点（`<a>`）标签。默认值：`'_self'`。示例见表格下方的示例 3。 |

`download(optional)` 的示例 1：

```jsx
<Link href="/image.jpg" download="my-image.jpg">Download image</Link>
```

`rel(optional)` 的示例 2：

```jsx
<Link href="https://expo.dev" rel="nofollow">Go to Expo</Link>
```

`target(optional)` 的示例 3：

```jsx
<Link href="https://expo.dev" target="_blank">Go to Expo in new tab</Link>
```
