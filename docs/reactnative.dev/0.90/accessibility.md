---
source_url: https://reactnative.dev/docs/accessibility
source_hash: sha256:1b5ed0d3baee8337bb1848d5c4db28db3b7b96622730695df0005ad63ffb89b2
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 无障碍

Android 和 iOS 都提供了 API，用于让应用与辅助技术集成，例如系统自带的屏幕阅读器 VoiceOver（iOS）和 TalkBack（Android）。React Native 有相应的 API，让你的应用能照顾到所有用户。

:::info
Android 和 iOS 的实现方式略有不同，因此 React Native 的实现可能因平台而异。
:::

## 无障碍属性

### `accessible`

为 `true` 时，表示该视图能被屏幕阅读器和硬件键盘等辅助技术发现。注意这并不一定意味着该视图会被 VoiceOver 或 TalkBack 聚焦。原因有很多，例如 VoiceOver 不允许嵌套的无障碍元素，或者 TalkBack 选择聚焦某个父元素。

默认情况下，所有可触摸元素都是可访问的。

在 Android 上，`accessible` 会被转换为原生的 [`focusable`](https://reactnative.dev/docs/<https:/developer.android.com/reference/android/view/View#setFocusable(boolean)>)。在 iOS 上，它会被转换为原生的 [`isAccessibilityElement`](https://developer.apple.com/documentation/uikit/uiaccessibilityelement/isaccessibilityelement?language=objc)。

```tsx
<View>
  <View accessible={true} />
  <View />
</View>
```

在上面的示例中，只有第一个带有 `accessible` 属性的子视图可以获得无障碍焦点，而没有 `accessible` 的父视图或兄弟视图则不行。

### `accessibilityLabel`

当一个视图被标记为可访问时，良好的做法是在该视图上设置 `accessibilityLabel`，这样使用 VoiceOver 或 TalkBack 的人就知道他们选中了什么元素。屏幕阅读器会在相关元素被选中时朗读这个字符串。

要使用它，请在你的 View、Text 或 Touchable 上把 `accessibilityLabel` 属性设为一个自定义字符串：

```tsx
<TouchableOpacity
  accessible={true}
  accessibilityLabel="Tap me!"
  onPress={onPress}>
  <View style={styles.button}>
    <Text style={styles.buttonText}>Press me!</Text>
  </View>
</TouchableOpacity>
```

在上面的示例中，TouchableOpacity 元素上的 `accessibilityLabel` 会默认为 "Press me!"。该标签由所有 Text 子节点以空格连接而成。

### `accessibilityLabelledBy` （Android）

对另一个元素 [nativeID](./view.md#nativeid) 的引用，用于构建复杂表单。
`accessibilityLabelledBy` 的值应与相关元素的 `nativeID` 匹配：

```tsx
<View>
  <Text nativeID="formLabel">Label for Input Field</Text>
  <TextInput
    accessibilityLabel="input"
    accessibilityLabelledBy="formLabel"
  />
</View>
```

在上面的示例中，聚焦到 TextInput 时，屏幕阅读器会朗读 `Input, Edit Box for Label for Input Field`。

### `accessibilityHint`

无障碍提示可以用来在仅凭无障碍标签不足以说明结果时，为用户提供关于操作结果的额外上下文。

在你的 View、Text 或 Touchable 上为 `accessibilityHint` 属性提供一个自定义字符串：

```tsx
<TouchableOpacity
  accessible={true}
  accessibilityLabel="Go back"
  accessibilityHint="Navigates to the previous screen"
  onPress={onPress}>
  <View style={styles.button}>
    <Text style={styles.buttonText}>Back</Text>
  </View>
</TouchableOpacity>
```

iOS

在上面的示例中，如果用户在设备的 VoiceOver 设置中启用了提示，VoiceOver 会在标签之后朗读该提示。更多关于 `accessibilityHint` 的规范，见 [iOS 开发者文档](https://developer.apple.com/documentation/objectivec/nsobject-swift.class/accessibilityhint)

Android

在上面的示例中，TalkBack 会在标签之后朗读该提示。目前 Android 上无法关闭提示。

### `accessibilityLanguage` （iOS）

通过使用 `accessibilityLanguage` 属性，屏幕阅读器在朗读元素的**标签**、**值**和**提示**时会知道该使用哪种语言。所提供的字符串值必须遵循 [BCP 47 规范](https://www.rfc-editor.org/info/bcp47/)。

```tsx
<View
  accessible={true}
  accessibilityLabel="Pizza"
  accessibilityLanguage="it-IT">
  <Text>🍕</Text>
</View>
```

### `accessibilityIgnoresInvertColors` （iOS）

反转屏幕颜色是 iOS 和 iPadOS 中面向色盲、低视力或视力障碍人群的无障碍特性。如果有某个视图在此设置开启时你不想被反转（可能是一张照片），把该属性设为 `true`。

### `accessibilityLiveRegion` （Android）

当组件动态变化时，我们希望 TalkBack 提醒最终用户。这可以通过 `accessibilityLiveRegion` 属性实现。它可以设为 `none`、`polite` 和 `assertive`：

- **none** 无障碍服务不应宣布该视图的变化。
- **polite** 无障碍服务应宣布该视图的变化。
- **assertive** 无障碍服务应打断正在进行的语音，立即宣布该视图的变化。

```tsx
<TouchableWithoutFeedback onPress={addOne}>
  <View style={styles.embedded}>
    <Text>Click me</Text>
  </View>
</TouchableWithoutFeedback>
<Text accessibilityLiveRegion="polite">
  Clicked {count} times
</Text>
```

在上面的示例中，`addOne` 方法会改变 state 变量 `count`。当 TouchableWithoutFeedback 被触发时，由于 Text 视图带有 `accessibilityLiveRegion="polite"` 属性，TalkBack 会朗读该 Text 视图中的文本。

### `accessibilityRole`

`accessibilityRole` 向使用辅助技术的用户传达组件的用途。

`accessibilityRole` 可以是以下之一：

- **adjustable** 当元素可以被"调整"时使用（例如滑块）。
- **alert** 当元素包含需要呈现给用户的重要文本时使用。
- **button** 当元素应被视为按钮时使用。
- **checkbox** 当元素表示一个可以被勾选、取消勾选或处于混合勾选状态的复选框时使用。
- **combobox** 当元素表示一个组合框、允许用户在若干选项中选择时使用。
- **header** 当元素充当某个内容分节的头时使用（例如导航栏的标题）。
- **image** 当元素应被视为图片时使用。可以与 button 或 link 组合使用。
- **imagebutton** 当元素应被视为按钮、同时又是一张图片时使用。
- **keyboardkey** 当元素充当键盘按键时使用。
- **link** 当元素应被视为链接时使用，特指在浏览器中打开外部 URL 或网页的交互元素。对于应用内的页面导航或操作，请改用 `button`。
- **menu** 当组件是一个选项菜单时使用。
- **menubar** 当组件是多个菜单的容器时使用。
- **menuitem** 用于表示菜单中的某一项。
- **none** 当元素没有角色时使用。
- **progressbar** 用于表示指示任务进度的组件。
- **radio** 用于表示单选按钮。
- **radiogroup** 用于表示一组单选按钮。
- **scrollbar** 用于表示滚动条。
- **search** 当文本字段元素还应被视为搜索字段时使用。
- **spinbutton** 用于表示打开选项列表的按钮。
- **summary** 当元素可用于在应用首次启动时提供应用当前状况的快速摘要时使用。
- **switch** 用于表示可以打开和关闭的开关。
- **tab** 用于表示一个标签页。
- **tablist** 用于表示一组标签页。
- **text** 当元素应被视为不可更改的静态文本时使用。
- **timer** 用于表示计时器。
- **togglebutton** 用于表示切换按钮。应与 accessibilityState 的 checked 一起使用，以表示该按钮是否被切换为开启。
- **toolbar** 用于表示工具栏（操作按钮或组件的容器）。
- **grid** 与 ScrollView、VirtualizedList、FlatList 或 SectionList 一起用于表示网格。为 Android 的 GridView 添加进入/离开网格的宣布。

### `accessibilityShowsLargeContentViewer` （iOS）

一个布尔值，决定当用户对元素执行长按时是否显示大内容查看器。

在 iOS 13.0 及更高版本中可用。

### `accessibilityLargeContentTitle` （iOS）

一个字符串，将作为大内容查看器显示时的标题。

要求把 `accessibilityShowsLargeContentViewer` 设为 `true`。

```tsx
<View
  accessibilityShowsLargeContentViewer={true}
  accessibilityLargeContentTitle="Home Tab">
  <Text>Home</Text>
</View>
```

### `accessibilityState`

向使用辅助技术的用户描述组件的当前状态。

`accessibilityState` 是一个对象。它包含以下字段：

| 名称     | 说明                                                                                                                     | 类型               | 是否必填 |
| -------- | ------------------------------------------------------------------------------------------------------------------------ | ------------------ | -------- |
| disabled | 表示该元素是否已禁用。                                                                                                    | boolean            | 否       |
| selected | 表示某个可选元素当前是否被选中。                                                                                          | boolean            | 否       |
| checked  | 表示某个可勾选元素的状态。该字段可以取布尔值，或取 "mixed" 字符串来表示混合勾选状态。                                    | boolean 或 'mixed' | 否       |
| busy     | 表示某个元素当前是否繁忙。                                                                                                | boolean            | 否       |
| expanded | 表示某个可展开元素当前是展开还是折叠。                                                                                    | boolean            | 否       |

要使用它，把 `accessibilityState` 设为一个具有特定定义的对象。

### `accessibilityValue`

表示组件的当前值。它可以是组件值的文本描述；对于基于范围的组件（例如滑块和进度条），它包含范围信息（最小值、当前值和最大值）。

`accessibilityValue` 是一个对象。它包含以下字段：

| 名称 | 说明                                                                                       | 类型    | 是否必填                  |
| ---- | ------------------------------------------------------------------------------------------ | ------- | ------------------------- |
| min  | 该组件范围的最小值。                                                                       | integer | 设置了 `now` 时必填。     |
| max  | 该组件范围的最大值。                                                                       | integer | 设置了 `now` 时必填。     |
| now  | 该组件范围的当前值。                                                                       | integer | 否                        |
| text | 该组件值的文本描述。如果设置，会覆盖 `min`、`now` 和 `max`。                               | string  | 否                        |

### `accessibilityViewIsModal` （iOS）

一个布尔值，表示 VoiceOver 是否应忽略接收者视图的兄弟视图中的元素。

例如，在一个包含兄弟视图 `A` 和 `B` 的窗口中，把视图 `B` 上的 `accessibilityViewIsModal` 设为 `true` 会使 VoiceOver 忽略视图 `A` 中的元素。另一方面，如果视图 `B` 包含一个子视图 `C`，而你把视图 `C` 上的 `accessibilityViewIsModal` 设为 `true`，VoiceOver 不会忽略视图 `A` 中的元素。

### `accessibilityElementsHidden` （iOS）

一个布尔值，表示给定的无障碍元素及其包含的所有无障碍元素是否被隐藏。

例如，在一个包含兄弟视图 `A` 和 `B` 的窗口中，把视图 `B` 上的 `accessibilityElementsHidden` 设为 `true` 会使 VoiceOver 忽略 `B` 视图及其包含的任何元素。这类似于 Android 的 `importantForAccessibility="no-hide-descendants"` 属性。

### `aria-valuemax`

表示基于范围的组件（例如滑块和进度条）的最大值。

### `aria-valuemin`

表示基于范围的组件（例如滑块和进度条）的最小值。

### `aria-valuenow`

表示基于范围的组件（例如滑块和进度条）的当前值。

### `aria-valuetext`

表示组件的文本描述。

### `aria-busy`

表示某个元素正在被修改，辅助技术可能需要等到修改完成后再告知用户更新。

| 类型    | 默认值  |
| ------- | ------- |
| boolean | `false` |

### `aria-checked`

表示某个可勾选元素的状态。该字段可以取布尔值，或取 "mixed" 字符串来表示混合勾选状态。

| 类型             | 默认值  |
| ---------------- | ------- |
| boolean、'mixed' | `false` |

### `aria-disabled`

表示该元素可被感知但已禁用，因此不可编辑或无法以其他方式操作。

| 类型    | 默认值  |
| ------- | ------- |
| boolean | `false` |

### `aria-expanded`

表示某个可展开元素当前是展开还是折叠。

| 类型    | 默认值  |
| ------- | ------- |
| boolean | `false` |

### `aria-hidden`

表示该元素是否对辅助技术隐藏。

例如，在一个包含兄弟视图 `A` 和 `B` 的窗口中，把视图 `B` 上的 `aria-hidden` 设为 `true` 会使 VoiceOver 忽略 `B` 元素及其子元素。

| 类型    | 默认值  |
| ------- | ------- |
| boolean | `false` |

### `aria-label`

定义一个字符串值，可用于为元素命名。

| 类型   |
| ------ |
| string |

### `aria-labelledby` （Android）

标识为它所应用的元素提供标签的元素。`aria-labelledby` 的值应与相关元素的 [`nativeID`](./view.md#nativeid) 匹配：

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

表示某个元素将被更新，并描述用户代理、辅助技术和用户可以期望从该实时区域获得哪些类型的更新。

- **off** 无障碍服务不应宣布该视图的变化。
- **polite** 无障碍服务应宣布该视图的变化。
- **assertive** 无障碍服务应打断正在进行的语音，立即宣布该视图的变化。

| 类型                                     | 默认值  |
| ---------------------------------------- | ------- |
| enum(`'assertive'`, `'off'`, `'polite'`) | `'off'` |

### `aria-modal` （iOS）

布尔值，表示 VoiceOver 是否应忽略接收者视图的兄弟视图中的元素。

| 类型    | 默认值  |
| ------- | ------- |
| boolean | `false` |

### `aria-selected`

表示某个可选元素当前是否被选中。

| 类型    |
| ------- |
| boolean |

### `experimental_accessibilityOrder`

:::important[实验性 🧪]

**此 API 是实验性的。** 实验性 API 可能包含 bug，并且很可能在 React Native 的未来版本中发生变化。请勿在生产环境中使用。

:::

:::note
为简明起见，下面的示例中省略了布局，尽管布局决定了默认的焦点顺序。请假设文档顺序与布局顺序一致。
:::

`experimental_accessibilityOrder` 让你定义辅助技术聚焦后代组件的顺序。它是一个 [`nativeIDs`](./view.md#nativeid) 数组，这些 nativeID 设置在你要控制其顺序的组件上。例如：

```
<View experimental_accessibilityOrder={['B', 'C', 'A']}>
  <View accessible={true} nativeID="A"/>
  <View accessible={true} nativeID="B"/>
  <View accessible={true} nativeID="C"/>
</View>
```

辅助技术会依次聚焦 `nativeID` 为 `B`、`C`、`A` 的 `View`。

`experimental_accessibilityOrder` 不会为它引用的组件"开启"无障碍，那仍然需要单独做。所以如果我们像下面这样移除上面 `C` 上的 `accessible={true}`

```
<View experimental_accessibilityOrder={['B', 'C', 'A']}>
  <View accessible={true} nativeID="A"/>
  <View accessible={true} nativeID="B"/>
  <View nativeID="C"/>
</View>
```

那么新的顺序将是 `B` 然后 `A`，即使 `C` 仍然在 `experimental_accessibilityOrder` 中。

然而，`experimental_accessibilityOrder` 会为它未引用的组件"关闭"无障碍。

```
<View experimental_accessibilityOrder={['B', 'C', 'A']}>
  <View accessible={true} nativeID="A"/>
  <View accessible={true} nativeID="B"/>
  <View accessible={true} nativeID="C"/>
  <View accessible={true} nativeID="D"/>
</View>
```

上面这个示例的顺序将是 `B`、`C`、`A`。`D` 永远不会获得焦点。从这个意义上说，`experimental_accessibilityOrder` 是_穷尽式_的。

仍然有正当理由把一个不可访问的组件包含进 `experimental_accessibilityOrder`。考虑：

```
<View experimental_accessibilityOrder={['B', 'C', 'A']}>
  <View accessible={true} nativeID="A"/>
  <View accessible={true} nativeID="B"/>
  <View nativeID="C">
    <View accessible={true} nativeID="D"/>
    <View accessible={true} nativeID="E"/>
    <View accessible={true} nativeID="F"/>
  </View>
</View>
```

焦点顺序将是 `B`、`D`、`E`、`F`、`A`。尽管 `D`、`E` 和 `F` 没有在 `experimental_accessibilityOrder` 中被直接引用，但 `C` 被直接引用了。这种情况下 `C` 是一个_无障碍容器_ —— 它包含可访问元素，但它本身不可访问。如果某个无障碍容器在 `experimental_accessibilityOrder` 中被引用，那么它所包含元素的默认顺序会被应用。从这个意义上说，`experimental_accessibilityOrder` 是_可嵌套_的。

`experimental_accessibilityOrder` 也可以引用另一个带有 `experimental_accessibilityOrder` 的组件

```
<View experimental_accessibilityOrder={['B', 'C', 'A']}>
  <View accessible={true} nativeID="A"/>
  <View accessible={true} nativeID="B"/>
  <View nativeID="C" experimental_accessibilityOrder={['F', 'E', 'D']}>
    <View accessible={true} nativeID="D"/>
    <View accessible={true} nativeID="E"/>
    <View accessible={true} nativeID="F"/>
  </View>
</View>
```

焦点顺序将是 `B`、`F`、`E`、`D`、`A`。

一个组件不能既是无障碍容器又是无障碍元素（`accessible={true}`）。所以如果我们有

```
<View experimental_accessibilityOrder={['B', 'C', 'A']}>
  <View accessible={true} nativeID="A"/>
  <View accessible={true} nativeID="B"/>
  <View accessible={true} nativeID="C" experimental_accessibilityOrder={['F', 'E', 'D']}>
    <View accessible={true} nativeID="D"/>
    <View accessible={true} nativeID="E"/>
    <View accessible={true} nativeID="F"/>
  </View>
</View>
```

焦点顺序将是 `B`、`C`、`A`。`D`、`E` 和 `F` 不再位于容器中，因此 `experimental_accessibilityOrder` 的穷尽性意味着它们会被排除。

### `importantForAccessibility` （Android）

当两个具有相同父元素的重叠 UI 组件存在时，默认的无障碍焦点可能表现不可预测。`importantForAccessibility` 属性通过控制某个视图是否触发无障碍事件以及是否被报告给无障碍服务来解决这个问题。它可以设为 `auto`、`yes`、`no` 和 `no-hide-descendants`（最后一个值会强制无障碍服务忽略该组件及其所有子元素）。

```tsx
<View style={styles.container}>
  <View
    style={[styles.layout, {backgroundColor: 'green'}]}
    importantForAccessibility="yes">
    <Text>First layout</Text>
  </View>
  <View
    style={[styles.layout, {backgroundColor: 'yellow'}]}
    importantForAccessibility="no-hide-descendants">
    <Text>Second layout</Text>
  </View>
</View>
```

在上面的示例中，`yellow` 布局及其后代对 TalkBack 和所有其他无障碍服务完全不可见。因此我们可以在同一个父元素下使用重叠视图，而不会让 TalkBack 困惑。

### `onAccessibilityEscape` （iOS）

把该属性设为一个自定义函数，当有人执行"退出"手势（即两指 Z 形手势）时会调用它。退出函数应在用户界面中按层级往回移动。这可能意味着在导航层级中向上或后退，或关闭某个模态用户界面。如果选中的元素没有 `onAccessibilityEscape` 函数，系统会尝试向上遍历视图层级，直到找到具有该函数的视图，或者发出提示音表示找不到。

### `onAccessibilityTap` （iOS）

使用该属性指定一个自定义函数，当有人在选中某个可访问元素后双击它时会被调用。

### `onMagicTap` （iOS）

把该属性设为一个自定义函数，当有人执行"magic tap"手势（即两指双击）时会调用它。magic tap 函数应执行用户对某个组件最可能采取的相关操作。在 iPhone 的"电话"应用中，magic tap 会接听来电或结束当前通话。如果选中的元素没有 `onMagicTap` 函数，系统会向上遍历视图层级，直到找到具有该函数的视图。

### `role`

`role` 传达组件的用途，优先级高于 [`accessibilityRole`](./accessibility.md#accessibilityrole) prop。

`role` 可以是以下之一：

- **alert** 当元素包含需要呈现给用户的重要文本时使用。
- **button** 当元素应被视为按钮时使用。
- **checkbox** 当元素表示一个可以被勾选、取消勾选或处于混合勾选状态的复选框时使用。
- **combobox** 当元素表示一个组合框、允许用户在若干选项中选择时使用。
- **grid** 与 ScrollView、VirtualizedList、FlatList 或 SectionList 一起用于表示网格。为 Android 的 GridView 添加进入/离开网格的宣布。
- **heading** 当元素充当某个内容分节的头时使用（例如导航栏的标题）。
- **img** 当元素应被视为图片时使用。例如可以与 button 或 link 组合使用。
- **link** 当元素应被视为链接时使用，特指在浏览器中打开外部 URL 或网页的交互元素。对于应用内的页面导航或操作，请改用 `button`。
- **list** 用于标识一个项目列表。
- **listitem** 用于标识列表中的某一项。
- **menu** 当组件是一个选项菜单时使用。
- **menubar** 当组件是多个菜单的容器时使用。
- **menuitem** 用于表示菜单中的某一项。
- **none** 当元素没有角色时使用。
- **presentation** 当元素没有角色时使用。
- **progressbar** 用于表示指示任务进度的组件。
- **radio** 用于表示单选按钮。
- **radiogroup** 用于表示一组单选按钮。
- **scrollbar** 用于表示滚动条。
- **searchbox** 当文本字段元素还应被视为搜索字段时使用。
- **slider** 当元素可以被"调整"时使用（例如滑块）。
- **spinbutton** 用于表示打开选项列表的按钮。
- **summary** 当元素可用于在应用首次启动时提供应用当前状况的快速摘要时使用。
- **switch** 用于表示可以打开和关闭的开关。
- **tab** 用于表示一个标签页。
- **tablist** 用于表示一组标签页。
- **timer** 用于表示计时器。
- **toolbar** 用于表示工具栏（操作按钮或组件的容器）。

## 无障碍操作

无障碍操作允许辅助技术以编程方式调用组件的操作。要支持无障碍操作，组件必须做两件事：

- 通过 `accessibilityActions` 属性定义它支持的操作列表。
- 实现一个 `onAccessibilityAction` 函数来处理操作请求。

`accessibilityActions` 属性应包含一个操作对象列表。每个操作对象应包含以下字段：

| 名称  | 类型   | 是否必填 |
| ----- | ------ | -------- |
| name  | string | 是       |
| label | string | 否       |

操作要么代表标准操作，例如点击按钮或调整滑块，要么代表某个组件特有的自定义操作，例如删除一封邮件。`name` 字段对标准操作和自定义操作都是必填的，但 `label` 对标准操作是可选的。

在添加对标准操作的支持时，`name` 必须是以下之一：

- `'activate'` —— 激活该组件。无论有无辅助技术，它都应执行相同的操作。当屏幕阅读器用户双击该组件时触发。
- `'increment'` —— 增大一个可调整组件。在 iOS 上，当组件的角色为 `'adjustable'` 且用户把焦点放在它上面并向上滑动时，VoiceOver 会生成该操作。在 Android 上，在 TalkBack 8.1 及更早版本中，当用户聚焦该组件并按下音量加键时会生成该操作。在 TalkBack 9.1 及更高版本中，这被"调整阅读控件"手势（在聚焦的控件上向上滑动）取代。
- `'decrement'` —— 减小一个可调整组件。在 iOS 上，当组件的角色为 `'adjustable'` 且用户把焦点放在它上面并向下滑动时，VoiceOver 会生成该操作。在 Android 上，在 TalkBack 8.2 及更早版本中，当用户聚焦该组件并按下音量减键时会生成该操作。在 TalkBack 9.2 及更高版本中，这被"调整阅读控件"手势（在聚焦的控件上向下滑动）取代。
- `'magicTap'` iOS —— 当 VoiceOver 焦点在该组件上或内部时，用户用两指双击。
- `'escape'` iOS —— 当 VoiceOver 焦点在该组件上或内部时，用户执行两指擦除手势（左、右、左）。
- `'longpress'` Android —— 当用户把无障碍焦点放在该组件上，然后双击并保持一根手指在屏幕上时生成该操作。无论有无辅助技术，它都应执行相同的操作。
- `'expand'` Android —— 该操作"展开"该组件，使 TalkBack 宣布"已展开"提示。
- `'collapse'` Android —— 该操作"折叠"该组件，使 TalkBack 宣布"已折叠"提示。
- `'setProgress'` Android —— 把一个可调整组件设为特定值。当 Android 提供该值时，传给 `onAccessibilityAction` 的事件会在 `event.nativeEvent.value` 中包含它。

`label` 字段对标准操作是可选的，辅助技术用它来描述某个操作的具体结果。例如，TalkBack 用该字段把默认的"双击以激活"宣布替换为自定义描述，如"双击以打开聊天"。对于自定义操作，`label` 是一个本地化字符串，包含要呈现给用户的操作描述。

要处理操作请求，组件必须实现一个 `onAccessibilityAction` 函数。事件在 `event.nativeEvent.actionName` 中包含操作名称。对于 Android 的 `setProgress` 操作，`event.nativeEvent.value` 还可能包含所请求的数值。

```tsx
<View
  accessible={true}
  accessibilityActions={[
    {name: 'cut', label: 'cut'},
    {name: 'copy', label: 'copy'},
    {name: 'paste', label: 'paste'},
  ]}
  onAccessibilityAction={event => {
    switch (event.nativeEvent.actionName) {
      case 'cut':
        Alert.alert('Alert', 'cut action success');
        break;
      case 'copy':
        Alert.alert('Alert', 'copy action success');
        break;
      case 'paste':
        Alert.alert('Alert', 'paste action success');
        break;
    }
  }}
/>
```

## 检查屏幕阅读器是否已启用

`AccessibilityInfo` API 让你判断屏幕阅读器当前是否处于激活状态。详情见 [AccessibilityInfo 文档](./accessibilityinfo.md)。

## 发送无障碍事件（Android）

有时在 UI 组件上触发无障碍事件很有用（例如当某个自定义视图出现在屏幕上时，或给某个视图设置无障碍焦点时）。原生的 UIManager 模块为此暴露了 ‘sendAccessibilityEvent’ 方法。它接受两个参数：一个视图 tag 和一个事件类型。支持的事件类型有 `typeWindowStateChanged`、`typeViewFocused` 和 `typeViewClicked`。

```tsx
import {Platform, UIManager, findNodeHandle} from 'react-native';

if (Platform.OS === 'android') {
  UIManager.sendAccessibilityEvent(
    findNodeHandle(this),
    UIManager.AccessibilityEventTypes.typeViewFocused,
  );
}
```

## 测试 TalkBack 支持（Android）

要启用 TalkBack，请打开你的 Android 设备或模拟器上的"设置"应用。点按"无障碍"，再点按 TalkBack。切换"使用服务"开关来启用或禁用它。

Android 模拟器默认没有安装 TalkBack。你可以通过 Google Play 商店在模拟器上安装 TalkBack。请确保选择一个安装了 Google Play 商店的模拟器。这些在 Android Studio 中都有提供。

你可以用音量键快捷键来切换 TalkBack。要开启音量键快捷键，请打开"设置"应用，然后进入"无障碍"。在顶部开启音量键快捷键。

要使用音量键快捷键，同时按下两个音量键 3 秒即可启动某个无障碍工具。

此外，如果你愿意，也可以通过命令行切换 TalkBack：

```shell
# disable
adb shell settings put secure enabled_accessibility_services com.android.talkback/com.google.android.marvin.talkback.TalkBackService

# enable
adb shell settings put secure enabled_accessibility_services com.google.android.marvin.talkback/com.google.android.marvin.talkback.TalkBackService
```

## 测试 VoiceOver 支持（iOS）

要在 iOS 或 iPadOS 设备上启用 VoiceOver，请打开"设置"应用，点按"通用"，再点按"辅助功能"。在那里你会找到许多可用工具，帮助用户让设备更好用，其中包括 VoiceOver。要启用 VoiceOver，点按"视觉"下的 VoiceOver，然后切换顶部出现的开关。

在辅助功能设置的最底部有一个"辅助功能快捷键"。你可以用它通过三击主屏幕按钮来切换 VoiceOver。

VoiceOver 无法通过模拟器使用，但你可以用 Xcode 的 Accessibility Inspector 通过一个应用来使用 macOS 的 VoiceOver。注意最好始终用真机测试，因为 macOS 的 VoiceOver 可能带来不同的体验。

## 其他资源

- [让 React Native 应用具备无障碍能力](https://engineering.fb.com/2015/11/23/android/making-react-native-apps-accessible/)
