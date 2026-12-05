---
source_url: https://reactnative.dev/docs/view
source_hash: sha256:af60ec91ddeba1d5b63276e094a7123684c7411a45ab131cf680bdc194f0f5c8
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# View

`View` 是构建 UI 最基础的组件，它是一个容器，支持使用 [Flexbox](./flexbox.md)、[样式](./style.md)、[一些触摸处理](./handling-touches.md)和[无障碍](./accessibility.md)控件进行布局。无论在 React Native 运行于哪个平台，`View` 都直接映射到该平台的原生视图等价物，无论是 `UIView`、`<div>`、`android.view` 等等。

`View` 被设计为可以嵌套在其他视图内部，并且可以有 0 到多个任意类型的子元素。

这个示例创建了一个 `View`，它在一行中包裹了两个带颜色的方块和一个文本组件，并带有内边距。

```tsx
import {View, Text} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const ViewBoxesWithColorAndText = () => {
  return (
    <SafeAreaProvider>
      <SafeAreaView style={{flexDirection: 'row'}}>
        <View style={{height: 100, backgroundColor: 'blue', flex: 0.2}} />
        <View style={{height: 100, backgroundColor: 'red', flex: 0.4}} />
        <Text>Hello World!</Text>
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

export default ViewBoxesWithColorAndText;
```

:::note
为了清晰和性能，`View` 被设计为与 [`StyleSheet`](./style.md) 配合使用，不过也支持内联样式。
:::

### 合成触摸事件

对于 `View` 的响应者 props（例如 `onResponderMove`），传给它们的合成触摸事件是 [PressEvent](./pressevent.md) 的形式。

# 参考

## Props

### `accessibilityActions`

无障碍操作允许辅助技术以编程方式调用组件的操作。`accessibilityActions` 属性应包含一组操作对象的列表。每个操作对象应包含 name 和 label 字段。

更多信息见[无障碍指南](./accessibility.md#accessibility-actions)。

| 类型  |
| ----- |
| array |

### `accessibilityElementsHidden` （iOS）

一个布尔值，表示给定的无障碍元素及其包含的所有无障碍元素是否被隐藏。默认值为 `false`。

更多信息见[无障碍指南](./accessibility.md#accessibilityelementshidden-ios)。

| 类型 |
| ---- |
| bool |

### `accessibilityHint`

无障碍提示帮助用户理解，当无障碍标签无法清楚表达某个无障碍元素上的操作会产生什么结果时，执行该操作会发生什么。

| 类型   |
| ------ |
| string |

### `accessibilityLanguage` （iOS）

一个值，表示当用户与该元素交互时屏幕阅读器应使用哪种语言。它应遵循 [BCP 47 规范](https://www.rfc-editor.org/info/bcp47/)。

更多信息见 [iOS `accessibilityLanguage` 文档](https://developer.apple.com/documentation/objectivec/nsobject/1615192-accessibilitylanguage)。

| 类型   |
| ------ |
| string |

### `accessibilityIgnoresInvertColors` （iOS）

一个值，表示当开启颜色反转时该视图是否应被反转。值为 `true` 会告诉视图即使开启了颜色反转也不要被反转。

更多信息见[无障碍指南](./accessibility.md#accessibilityignoresinvertcolors-ios)。

| 类型 |
| ---- |
| bool |

### `accessibilityLabel`

覆盖当用户与该元素交互时屏幕阅读器所朗读的文本。默认情况下，标签是通过遍历所有子节点并累积所有 `Text` 节点（以空格分隔）来构建的。

| 类型   |
| ------ |
| string |

### `accessibilityLiveRegion` （Android）

向无障碍服务指明当此视图发生变化时是否应通知用户。仅适用于 Android API >= 19。可选值：

- `'none'` - 无障碍服务不应播报此视图的变更。
- `'polite'`- 无障碍服务应播报此视图的变更。
- `'assertive'` - 无障碍服务应中断正在进行的朗读，立即播报此视图的变更。

参考 [Android `View` 文档](https://developer.android.com/reference/android/view/View.html#attr_android:accessibilityLiveRegion)。

| 类型                                |
| ----------------------------------- |
| enum('none', 'polite', 'assertive') |

### `accessibilityRole`

`accessibilityRole` 向辅助技术的用户传达组件的用途。

`accessibilityRole` 可以是以下之一：

- `'none'` - 当元素没有任何角色时使用。
- `'button'` - 当元素应被视为按钮时使用。
- `'link'` - 当元素应被视为链接时使用。
- `'search'` - 当文本输入元素还应被视为搜索字段时使用。
- `'image'` - 当元素应被视为图片时使用。例如，可以与 button 或 link 组合使用。
- `'keyboardkey'` - 当元素充当键盘按键时使用。
- `'text'` - 当元素应被视为不可更改的静态文本时使用。
- `'adjustable'` - 当元素可以“调整”时使用（例如滑块）。
- `'imagebutton'` - 当元素应被视为按钮且同时是图片时使用。
- `'header'` - 当元素充当某个内容分节的标题时使用（例如导航栏的标题）。
- `'summary'` - 当元素可用于在应用首次启动时提供应用当前状态的快速摘要时使用。
- `'alert'` - 当元素包含需要呈现给用户的重要文本时使用。
- `'checkbox'` - 当元素表示复选框时使用，该复选框可以处于选中、未选中或混合选中状态。
- `'combobox'` - 当元素表示组合框时使用，它允许用户在多个选项中进行选择。
- `'menu'` - 当组件是选项菜单时使用。
- `'menubar'` - 当组件是多个菜单的容器时使用。
- `'menuitem'` - 用于表示菜单中的某一项。
- `'progressbar'` - 用于表示指示任务进度的组件。
- `'radio'` - 用于表示单选按钮。
- `'radiogroup'` - 用于表示一组单选按钮。
- `'scrollbar'` - 用于表示滚动条。
- `'spinbutton'` - 用于表示打开选项列表的按钮。
- `'switch'` - 用于表示可以打开和关闭的开关。
- `'tab'` - 用于表示选项卡。
- `'tablist'` - 用于表示选项卡列表。
- `'timer'` - 用于表示计时器。
- `'toolbar'` - 用于表示工具栏（操作按钮或组件的容器）。
- `'grid'` - 与 ScrollView、VirtualizedList、FlatList 或 SectionList 配合使用以表示网格。会为 Android 的 GridView 添加进入/离开网格的播报。

| 类型   |
| ------ |
| string |

### `accessibilityState`

向辅助技术的用户描述组件的当前状态。

更多信息见[无障碍指南](./accessibility.md#accessibilitystate)。

| 类型                                                                                             |
| ------------------------------------------------------------------------------------------------ |
| object: `{disabled: bool, selected: bool, checked: bool or 'mixed', busy: bool, expanded: bool}` |

### `accessibilityValue`

表示组件的当前值。它可以是对组件值的文本描述；对于滑块和进度条这类基于范围的组件，它还包含范围信息（最小值、当前值和最大值）。

更多信息见[无障碍指南](./accessibility.md#accessibilityvalue)。

| 类型                                                            |
| --------------------------------------------------------------- |
| object: `{min: number, max: number, now: number, text: string}` |

### `accessibilityViewIsModal` （iOS）

一个值，表示 VoiceOver 是否应忽略接收者同级视图中的元素。默认值为 `false`。

更多信息见[无障碍指南](./accessibility.md#accessibilityviewismodal-ios)。

| 类型 |
| ---- |
| bool |

### `accessible`

当为 `true` 时，表示该视图是一个无障碍元素，可被屏幕阅读器和硬件键盘等辅助技术发现。默认情况下，所有可触摸元素都是可访问的。

更多信息见[无障碍指南](./accessibility.md#accessible)。

### `aria-busy`

表示某个元素正在被修改，辅助技术可能希望等到修改完成后再向用户通知该更新。

| 类型    | 默认值 |
| ------- | ------ |
| boolean | false  |

### `aria-checked`

表示可勾选元素的状态。该字段可以取布尔值，或取 "mixed" 字符串来表示混合状态的复选框。

| 类型             | 默认值 |
| ---------------- | ------ |
| boolean, 'mixed' | false  |

### `aria-disabled`

表示该元素可被感知但已禁用，因此不可编辑或以其他方式操作。

| 类型    | 默认值 |
| ------- | ------ |
| boolean | false  |

### `aria-expanded`

表示可展开元素当前是展开还是折叠状态。

| 类型    | 默认值 |
| ------- | ------ |
| boolean | false  |

### `aria-hidden`

表示该元素是否对辅助技术隐藏。

例如，在一个包含同级视图 `A` 和 `B` 的窗口中，把视图 `B` 上的 `aria-hidden` 设为 `true` 会使 VoiceOver 忽略 `B` 元素及其子元素。

| 类型    | 默认值 |
| ------- | ------ |
| boolean | false  |

### `aria-label`

定义一个字符串值，用于为交互元素提供标签。

| 类型   |
| ------ |
| string |

### `aria-labelledby` （Android）

标识为它所应用到的元素提供标签的那个元素。`aria-labelledby` 的值应与相关元素的 [`nativeID`](./view.md#nativeid) 匹配：

```tsx
<View>
  <Text nativeID="formLabel">Label for Input Field</Text>
  <TextInput aria-label="input" aria-labelledby="formLabel" />
</View>
```

| 类型   |
| ------ |
| string |

### `aria-live` （Android）

表示某个元素将被更新，并描述用户代理、辅助技术和用户可以期待的实时区域更新类型。

- **off** 无障碍服务不应播报此视图的变更。
- **polite** 无障碍服务应播报此视图的变更。
- **assertive** 无障碍服务应中断正在进行的朗读，立即播报此视图的变更。

| 类型                                     | 默认值 |
| ---------------------------------------- | ------ |
| enum(`'assertive'`, `'off'`, `'polite'`) | `'off'` |

### `aria-modal` （iOS）

布尔值，表示 VoiceOver 是否应忽略接收者同级视图中的元素。其优先级高于 [`accessibilityViewIsModal`](#accessibilityviewismodal-ios) 属性。

| 类型    | 默认值 |
| ------- | ------ |
| boolean | false  |

### `aria-selected`

表示可选元素当前是否被选中。

| 类型    |
| ------- |
| boolean |

### `aria-valuemax`

表示滑块和进度条这类基于范围的组件的最大值。其优先级高于 `accessibilityValue` 属性中的 `max` 值。

| 类型   |
| ------ |
| number |

### `aria-valuemin`

表示滑块和进度条这类基于范围的组件的最小值。其优先级高于 `accessibilityValue` 属性中的 `min` 值。

| 类型   |
| ------ |
| number |

### `aria-valuenow`

表示滑块和进度条这类基于范围的组件的当前值。其优先级高于 `accessibilityValue` 属性中的 `now` 值。

| 类型   |
| ------ |
| number |

### `aria-valuetext`

表示组件的文本描述。其优先级高于 `accessibilityValue` 属性中的 `text` 值。

| 类型   |
| ------ |
| string |

### `collapsable`

仅用于布局其子元素、或者不绘制任何内容的视图，可能会作为优化被自动从原生层级中移除。把该属性设为 `false` 可以禁用这一优化，确保该 `View` 存在于原生视图层级中。

| 类型    | 默认值 |
| ------- | ------ |
| boolean | true   |

### `collapsableChildren`

设为 false 可以阻止该视图的直接子节点被从原生视图层级中移除，效果类似于在每个子节点上设置 `collapsable={false}`。

| 类型    | 默认值 |
| ------- | ------ |
| boolean | true   |

### `experimental_accessibilityOrder`

:::important[实验性 🧪]

**该 API 是实验性的。** 实验性 API 可能存在 bug，并且很可能在未来的 React Native 版本中发生变化。不要在生产环境中使用它们。

:::

`experimental_accessibilityOrder` 表示辅助技术聚焦该 `View` 的后代时所遵循的顺序。该 prop 接受一个字符串数组，其中每个字符串都是某个后代的 [`nativeID`](./view.md#nativeid)，用于定义该后代的顺序。该 prop 本身并不会启用无障碍，每个被引用的组件仍需通过把 [`accessible`](./view.md#accessible) 设为 true 才可访问。该 prop 既可**嵌套**也是**穷尽式**的，这意味着

- 如果 `experimental_accessibilityOrder` 中包含对某个不可访问组件的引用，它将以默认顺序聚焦该组件的后代。此外，它也可以包含对其他同样拥有 `experimental_accessibilityOrder` 的组件的引用。
- 如果某个本来可访问的组件没有被直接引用在 `experimental_accessibilityOrder` 中，也没有嵌套在由 `experimental_accessibilityOrder` 直接引用的某个容器里，那么它将不可访问。

更多信息见[无障碍指南](./accessibility.md#experimental_accessibilityorder)。

| 类型         |
| ------------ |
| 字符串数组   |

### `focusable` （Android）

该 `View` 是否应可通过非触摸输入设备获得焦点，例如用硬件键盘获得焦点。

| 类型    |
| ------- |
| boolean |

### `hitSlop`

它定义触摸事件可以从距视图多远的位置开始。典型的界面指南建议触摸目标至少为 30 - 40 点/与密度无关的像素。

例如，如果一个可触摸视图的高度为 20，可以用 `hitSlop={{top: 10, bottom: 10, left: 0, right: 0}}` 把可触摸高度扩展到 40

:::note
触摸区域永远不会超出父视图的边界；如果一次触摸同时命中两个重叠的视图，同级视图的 Z-index 总是优先。
:::

| 类型                                                                 |
| -------------------------------------------------------------------- |
| object: `{top: number, left: number, bottom: number, right: number}` |

### `id`

用于从原生类中定位该视图。其优先级高于 `nativeID` 属性。

:::warning
这会为该视图禁用“仅用于布局的视图移除”优化！
:::

| 类型   |
| ------ |
| string |

### `importantForAccessibility` （Android）

控制视图对无障碍的重要程度，即它是否触发无障碍事件，以及是否被查询屏幕的无障碍服务所报告。仅适用于 Android。

可选值：

- `'auto'` - 由系统判断该视图对无障碍是否重要 - 默认（推荐）。
- `'yes'` - 该视图对无障碍重要。
- `'no'` - 该视图对无障碍不重要。
- `'no-hide-descendants'` - 该视图及其所有后代视图对无障碍都不重要。

参考 [Android `importantForAccessibility` 文档](https://developer.android.com/reference/android/R.attr.html#importantForAccessibility)。

| 类型                                             |
| ------------------------------------------------ |
| enum('auto', 'yes', 'no', 'no-hide-descendants') |

### `nativeID`

用于从原生类中定位该视图。

:::warning
这会为该视图禁用“仅用于布局的视图移除”优化！
:::

| 类型   |
| ------ |
| string |

### `needsOffscreenAlphaCompositing`

该 `View` 是否需要离屏渲染并与 alpha 合成，以保持 100% 正确的颜色和混合行为。默认值（`false`）会退化为绘制该组件及其子元素，并对绘制每个元素所用的涂料施加 alpha，而不是把整个组件离屏渲染后再以 alpha 值合成回来。当你设置不透明度的 `View` 含有多个重叠元素时（例如多个重叠的 `View`，或文本与背景），这种默认行为可能会很明显且不合预期。

为保持正确的 alpha 行为而进行离屏渲染的代价极高，而且对非原生开发者来说难以调试，这就是它默认没有开启的原因。如果你确实需要为某个动画启用该属性，并且视图**内容**是静态的（即不需要每帧重绘），可以考虑把它与 renderToHardwareTextureAndroid 结合使用。如果启用了那个属性，该 View 将只离屏渲染一次，保存到硬件纹理中，然后在每一帧中以 alpha 合成到屏幕上，而无需在 GPU 上切换渲染目标。

| 类型 |
| ---- |
| bool |

### `nextFocusDown` （Android）

指定当用户向下导航时下一个获得焦点的视图。见 [Android 文档](https://developer.android.com/reference/android/view/View.html#attr_android:nextFocusDown)。

| 类型   |
| ------ |
| number |

### `nextFocusForward` （Android）

指定当用户向前导航时下一个获得焦点的视图。见 [Android 文档](https://developer.android.com/reference/android/view/View.html#attr_android:nextFocusForward)。

| 类型   |
| ------ |
| number |

### `nextFocusLeft` （Android）

指定当用户向左导航时下一个获得焦点的视图。见 [Android 文档](https://developer.android.com/reference/android/view/View.html#attr_android:nextFocusLeft)。

| 类型   |
| ------ |
| number |

### `nextFocusRight` （Android）

指定当用户向右导航时下一个获得焦点的视图。见 [Android 文档](https://developer.android.com/reference/android/view/View.html#attr_android:nextFocusRight)。

| 类型   |
| ------ |
| number |

### `nextFocusUp` （Android）

指定当用户向上导航时下一个获得焦点的视图。见 [Android 文档](https://developer.android.com/reference/android/view/View.html#attr_android:nextFocusUp)。

| 类型   |
| ------ |
| number |

### `onAccessibilityAction`

当用户执行某个无障碍操作时调用。事件中包含操作名称。对于 Android 的 `setProgress` 操作，它还可能包含所请求的数值。

更多信息见[无障碍指南](./accessibility.md#accessibility-actions)。

| 类型     |
| -------- |
| function |

### `onAccessibilityEscape` （iOS）

当 `accessible` 为 `true` 时，系统会在用户执行逃逸手势时调用该函数。

| 类型     |
| -------- |
| function |

### `onAccessibilityTap` （iOS）

当 `accessible` 为 true 时，系统会在用户执行无障碍点按手势时尝试调用该函数。

| 类型     |
| -------- |
| function |

### `onLayout`

在挂载时和布局发生变化时调用。

该事件会在布局计算完成后立即触发，但在收到该事件时，新的布局可能还没有反映到屏幕上，尤其是在布局动画正在进行时。

| 类型                                                     |
| -------------------------------------------------------- |
| `md ({nativeEvent: [LayoutEvent](./layoutevent.md)}) => void` |

### `onMagicTap` （iOS）

当 `accessible` 为 `true` 时，系统会在用户执行 magic tap 手势时调用该函数。

| 类型     |
| -------- |
| function |

### `onMoveShouldSetResponder`

该视图是否想要“认领”触摸响应权？当该 `View` 不是响应者时，每次在它上面的触摸移动都会调用它。

| 类型                                                      |
| --------------------------------------------------------- |
| `md ({nativeEvent: [PressEvent](./pressevent.md)}) => boolean` |

### `onMoveShouldSetResponderCapture`

如果父 `View` 想阻止子 `View` 在移动时成为响应者，它应提供该处理函数并返回 `true`。

| 类型                                                      |
| --------------------------------------------------------- |
| `md ({nativeEvent: [PressEvent](./pressevent.md)}) => boolean` |

### `onResponderGrant`

该 View 现在正在响应触摸事件。此时适合做高亮，向用户展示正在发生什么。

在 Android 上，从该回调返回 true 可以阻止其他原生组件在此响应者终止之前成为响应者。

| 类型                                                              |
| ----------------------------------------------------------------- |
| `md ({nativeEvent: [PressEvent](./pressevent.md)}) => void ｜ boolean` |

### `onResponderMove`

用户正在移动手指。

| 类型                                                   |
| ------------------------------------------------------ |
| `md ({nativeEvent: [PressEvent](./pressevent.md)}) => void` |

### `onResponderReject`

另一个响应者已处于活动状态，并且不会把响应权释放给这个请求成为响应者的 `View`。

| 类型                                                   |
| ------------------------------------------------------ |
| `md ({nativeEvent: [PressEvent](./pressevent.md)}) => void` |

### `onResponderRelease`

在触摸结束时触发。

| 类型                                                   |
| ------------------------------------------------------ |
| `md ({nativeEvent: [PressEvent](./pressevent.md)}) => void` |

### `onResponderTerminate`

响应权已从该 `View` 处被取走。它可能在调用 `onResponderTerminationRequest` 之后被其他视图取走，也可能被操作系统直接取走而不询问（例如，iOS 上的控制中心/通知中心就是这种情况）

| 类型                                                   |
| ------------------------------------------------------ |
| `md ({nativeEvent: [PressEvent](./pressevent.md)}) => void` |

### `onResponderTerminationRequest`

另一个 `View` 想成为响应者，并请求该 `View` 释放它的响应权。返回 `true` 会允许释放。

| 类型                                                   |
| ------------------------------------------------------ |
| `md ({nativeEvent: [PressEvent](./pressevent.md)}) => void` |

### `onStartShouldSetResponder`

该视图是否想在触摸开始时成为响应者？

| 类型                                                      |
| --------------------------------------------------------- |
| `md ({nativeEvent: [PressEvent](./pressevent.md)}) => boolean` |

### `onStartShouldSetResponderCapture`

如果父 `View` 想阻止子 `View` 在触摸开始时成为响应者，它应提供该处理函数并返回 `true`。

| 类型                                                      |
| --------------------------------------------------------- |
| `md ({nativeEvent: [PressEvent](./pressevent.md)}) => boolean` |

### `pointerEvents`

控制该 `View` 是否可以成为触摸事件的目标。

- `'auto'`：该 View 可以成为触摸事件的目标。
- `'none'`：该 View 永远不会成为触摸事件的目标。
- `'box-none'`：该 View 永远不会成为触摸事件的目标，但它的子视图可以。其行为就像该视图在 CSS 中拥有以下类：

```css
.box-none {
  pointer-events: none;
}
.box-none * {
  pointer-events: auto;
}
```

- `'box-only'`：该视图可以成为触摸事件的目标，但它的子视图不能。其行为就像该视图在 CSS 中拥有以下类：

```css
.box-only {
  pointer-events: auto;
}
.box-only * {
  pointer-events: none;
}
```

| 类型                                         |
| -------------------------------------------- |
| enum('box-none', 'none', 'box-only', 'auto') |

### `ref`

一个 ref setter，在挂载时会被赋予一个[元素节点](./element-nodes.md)。

### `removeClippedSubviews`

这是一个由 `RCTView` 暴露的预留性能属性，当滚动内容包含许多子视图、且其中大部分位于屏幕外时很有用。要使该属性生效，必须把它应用到一个包含许多超出其边界的子视图的视图上。这些子视图还必须具有 `overflow: hidden`，包含它们的视图（或其某个上层视图）也应如此。

| 类型 |
| ---- |
| bool |

### `renderToHardwareTextureAndroid` （Android）

该 `View` 是否应把自身（及其所有子元素）渲染到 GPU 上的单个硬件纹理中。

在 Android 上，这对于只修改不透明度、旋转、平移和/或缩放的动画与交互很有用：在这些情况下，视图不必重绘，显示列表也不需要重新执行。纹理可以被复用，并以不同的参数重新合成。缺点是这样会占用有限的显存，因此应在交互/动画结束时把该 prop 设回 false。

| 类型 |
| ---- |
| bool |

### `role`

`role` 向辅助技术的用户传达组件的用途。其优先级高于 [`accessibilityRole`](./view.md#accessibilityrole) 属性。

| 类型                       |
| -------------------------- |
| [Role](./accessibility.md#role) |

### `shouldRasterizeIOS` （iOS）

该 `View` 是否应在合成前渲染为位图。

在 iOS 上，这对于不修改该组件尺寸及其子元素的动画与交互很有用；例如，在平移一个静态视图的位置时，光栅化让渲染器能够复用静态视图的缓存位图，并在每一帧中快速合成它。

光栅化会带来一次离屏绘制过程，而且位图会占用内存。使用该属性时请进行测试和测量。

| 类型 |
| ---- |
| bool |

### `style`

| 类型                           |
| ------------------------------ |
| [View 样式](./view-style-props.md) |

### `tabIndex` （Android）

该 `View` 是否应可通过非触摸输入设备获得焦点，例如用硬件键盘获得焦点。
支持以下值：

- `0` - View 可获得焦点
- `-1` - View 不可获得焦点

| 类型        |
| ----------- |
| enum(0, -1) |

### `testID`

用于在端到端测试中定位该视图。

:::warning
这会为该视图禁用“仅用于布局的视图移除”优化！
:::

| 类型   |
| ------ |
| string |
