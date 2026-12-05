---
source_url: https://reactnative.dev/docs/touchablewithoutfeedback
source_hash: sha256:5379f193b402bfe06ebc3036414f004e00a19b1df6eb0cf97de47150e8266de7
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# TouchableWithoutFeedback

:::tip
如果你在寻找更全面、更面向未来的触摸输入处理方式，请看 [Pressable](./pressable.md) API。
:::

除非你有非常充分的理由，否则不要使用它。所有响应按下的元素在触摸时都应有视觉反馈。

`TouchableWithoutFeedback` 只支持一个子节点。如果你希望有多个子组件，请把它们包在一个 View 中。重要的是，`TouchableWithoutFeedback` 的工作原理是克隆它的子节点并向其应用响应者 props。因此，任何中间组件都必须把这些 props 透传给底层的 React Native 组件。

## 使用模式

```tsx
function MyComponent(props: MyComponentProps) {
  return (
    <View {...props} style={{flex: 1, backgroundColor: '#fff'}}>
      <Text>My Component</Text>
    </View>
  );
}

<TouchableWithoutFeedback onPress={() => alert('Pressed!')}>
  <MyComponent />
</TouchableWithoutFeedback>;
```

## 示例

```tsx
import {useState} from 'react';
import {StyleSheet, TouchableWithoutFeedback, Text, View} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const TouchableWithoutFeedbackExample = () => {
  const [count, setCount] = useState(0);

  const onPress = () => {
    setCount(count + 1);
  };

  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.container}>
        <View style={styles.countContainer}>
          <Text style={styles.countText}>Count: {count}</Text>
        </View>
        <TouchableWithoutFeedback onPress={onPress}>
          <View style={styles.button}>
            <Text>Touch Here</Text>
          </View>
        </TouchableWithoutFeedback>
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    paddingHorizontal: 10,
  },
  button: {
    alignItems: 'center',
    backgroundColor: '#DDDDDD',
    padding: 10,
  },
  countContainer: {
    alignItems: 'center',
    padding: 10,
  },
  countText: {
    color: '#FF00FF',
  },
});

export default TouchableWithoutFeedbackExample;
```

# 参考

## Props

### `accessibilityIgnoresInvertColors` （iOS）

一个值，表示开启颜色反转时该视图是否应被反转。值为 `true` 会告诉视图即使开启了颜色反转也不要反转。

更多信息请参阅[无障碍指南](./accessibility.md#accessibilityignoresinvertcolors-ios)。

| 类型 |
| ------- |
| Boolean |

### `accessible`

为 `true` 时，表示该视图是一个无障碍元素。默认情况下，所有可触摸元素都是可访问的。

| 类型 |
| ---- |
| bool |

### `accessibilityLabel`

覆盖用户与该元素交互时屏幕阅读器朗读的文本。默认情况下，标签通过遍历所有子节点并累加所有以空格分隔的 `Text` 节点来构造。

| 类型 |
| ------ |
| string |

### `accessibilityLanguage` （iOS）

一个值，表示用户与该元素交互时屏幕阅读器应使用哪种语言。它应遵循 [BCP 47 规范](https://www.rfc-editor.org/info/bcp47/)。

更多信息请参阅 [iOS `accessibilityLanguage` 文档](https://developer.apple.com/documentation/objectivec/nsobject/1615192-accessibilitylanguage)。

| 类型 |
| ------ |
| string |

### `accessibilityHint`

无障碍提示帮助用户理解，当无障碍标签无法清楚说明时，对无障碍元素执行某个操作会发生什么。

| 类型 |
| ------ |
| string |

### `accessibilityRole`

`accessibilityRole` 向辅助技术的使用者传达组件的用途。

`accessibilityRole` 可以是以下之一：

- `'none'` - 元素没有角色时使用。
- `'button'` - 元素应被视为按钮时使用。
- `'link'` - 元素应被视为链接时使用。
- `'search'` - 文本字段元素同时也应被视为搜索字段时使用。
- `'image'` - 元素应被视为图片时使用。例如可以与 button 或 link 组合使用。
- `'keyboardkey'` - 元素充当键盘按键时使用。
- `'text'` - 元素应被视为不可更改的静态文本时使用。
- `'adjustable'` - 元素可以"调整"（例如滑块）时使用。
- `'imagebutton'` - 元素应被视为按钮且同时也是图片时使用。
- `'header'` - 元素充当内容分节的标题（例如导航栏的标题）时使用。
- `'summary'` - 元素可用于在应用首次启动时快速概括应用当前状况时使用。
- `'alert'` - 元素包含要向用户呈现的重要文本时使用。
- `'checkbox'` - 元素表示可勾选、未勾选或勾选状态为混合的复选框时使用。
- `'combobox'` - 元素表示组合框（允许用户从多个选项中选择）时使用。
- `'menu'` - 组件是选项菜单时使用。
- `'menubar'` - 组件是多个菜单的容器时使用。
- `'menuitem'` - 用于表示菜单中的条目。
- `'progressbar'` - 用于表示指示任务进度的组件。
- `'radio'` - 用于表示单选按钮。
- `'radiogroup'` - 用于表示一组单选按钮。
- `'scrollbar'` - 用于表示滚动条。
- `'spinbutton'` - 用于表示打开选项列表的按钮。
- `'switch'` - 用于表示可以开关的开关。
- `'tab'` - 用于表示标签页。
- `'tablist'` - 用于表示标签页列表。
- `'timer'` - 用于表示计时器。
- `'toolbar'` - 用于表示工具栏（操作按钮或组件的容器）。

| 类型 |
| ------ |
| string |

### `accessibilityState`

向辅助技术的使用者描述组件的当前 state。

更多信息请参阅[无障碍指南](./accessibility.md#accessibilitystate)。

| 类型 |
| ------------------------------------------------------------------------------------------------ |
| object: `{disabled: bool, selected: bool, checked: bool or 'mixed', busy: bool, expanded: bool}` |

### `accessibilityActions`

无障碍操作允许辅助技术以编程方式调用组件的操作。`accessibilityActions` 属性应包含一个操作对象列表。每个操作对象应包含字段名和标签。

更多信息请参阅[无障碍指南](./accessibility.md#accessibility-actions)。

| 类型 |
| ----- |
| array |

### `aria-busy`

表示元素正在被修改，并且辅助技术可能希望等到修改完成后再告知用户该更新。

| 类型 | 默认值 |
| ------- | ------- |
| boolean | false |

### `aria-checked`

表示可勾选元素的 state。该字段可以取布尔值，也可以取表示混合勾选状态的 "mixed" 字符串。

| 类型 | 默认值 |
| ---------------- | ------- |
| boolean, 'mixed' | false |

### `aria-disabled`

表示该元素可被感知但处于禁用状态，因此不可编辑或无法以其他方式操作。

| 类型 | 默认值 |
| ------- | ------- |
| boolean | false |

### `aria-expanded`

表示可展开元素当前是展开还是折叠状态。

| 类型 | 默认值 |
| ------- | ------- |
| boolean | false |

### `aria-hidden`

表示该元素是否对辅助技术隐藏。

例如，在一个包含兄弟视图 `A` 和 `B` 的窗口中，把视图 `B` 的 `aria-hidden` 设为 `true` 会让 VoiceOver 忽略 `B` 元素及其子元素。

| 类型 | 默认值 |
| ------- | ------- |
| boolean | false |

### `aria-label`

定义一个为交互式元素提供标签的字符串值。

| 类型 |
| ------ |
| string |

### `aria-live` （Android）

表示某个元素将被更新，并描述用户代理、辅助技术和用户可以从该实时区域预期的更新类型。

- **off** 无障碍服务不应播报该视图的变化。
- **polite** 无障碍服务应播报该视图的变化。
- **assertive** 无障碍服务应打断正在进行的语音，立即播报该视图的变化。

| 类型 | 默认值 |
| ---------------------------------------- | ------- |
| enum(`'assertive'`, `'off'`, `'polite'`) | `'off'` |

### `aria-modal` （iOS）

布尔值，表示 VoiceOver 是否应忽略接收者兄弟视图内的元素。优先于 [`accessibilityViewIsModal`](./accessibility.md#accessibilityviewismodal-ios) prop。

| 类型 | 默认值 |
| ------- | ------- |
| boolean | false |

### `aria-selected`

表示可选中元素当前是否被选中。

| 类型 |
| ------- |
| boolean |

### `onAccessibilityAction`

当用户执行无障碍操作时调用。事件包含操作名称。对于 Android 的 `setProgress` 操作，它还可能包含所请求的数值。

更多信息请参阅[无障碍指南](./accessibility.md#accessibility-actions)。

| 类型 |
| -------- |
| function |

### `accessibilityValue`

表示组件的当前值。它可以是组件值的文字描述，而对于滑块和进度条等基于范围的组件，它包含范围信息（最小值、当前值和最大值）。

更多信息请参阅[无障碍指南](./accessibility.md#accessibilityvalue)。

| 类型 |
| --------------------------------------------------------------- |
| object: `{min: number, max: number, now: number, text: string}` |

### `aria-valuemax`

表示滑块和进度条等基于范围的组件的最大值。优先于 `accessibilityValue` prop 中的 `max` 值。

| 类型 |
| ------ |
| number |

### `aria-valuemin`

表示滑块和进度条等基于范围的组件的最小值。优先于 `accessibilityValue` prop 中的 `min` 值。

| 类型 |
| ------ |
| number |

### `aria-valuenow`

表示滑块和进度条等基于范围的组件的当前值。优先于 `accessibilityValue` prop 中的 `now` 值。

| 类型 |
| ------ |
| number |

### `aria-valuetext`

表示组件的文字描述。优先于 `accessibilityValue` prop 中的 `text` 值。

| 类型 |
| ------ |
| string |

### `delayLongPress`

从 `onPressIn` 开始到调用 `onLongPress` 的时长（毫秒）。

| 类型 |
| ------ |
| number |

### `delayPressIn`

从触摸开始到调用 `onPressIn` 的时长（毫秒）。

| 类型 |
| ------ |
| number |

### `delayPressOut`

从触摸释放到调用 `onPressOut` 的时长（毫秒）。

| 类型 |
| ------ |
| number |

### `disabled`

若为 true，禁用该组件的所有交互。

| 类型 |
| ---- |
| bool |

### `hitSlop`

定义你的触摸可以从按钮外多远开始。当从按钮上移开时，它会加到 `pressRetentionOffset` 上。

:::note
触摸区域永远不会超出父视图的边界；如果一次触摸命中两个重叠的视图，兄弟视图的 Z-index 始终优先。
:::

| 类型 |
| ---------------------- |
| [Rect](./rect.md) or number |

### `id`

用于从原生代码定位该视图。优先于 `nativeID` prop。

| 类型 |
| ------ |
| string |

### `onBlur`

当该项失去焦点时调用。

| 类型 |
| -------------------------------------------------------- |
| `md ({nativeEvent: [TargetEvent](./targetevent.md)}) => void` |

### `onFocus`

当该项获得焦点时调用。

| 类型 |
| -------------------------------------------------------- |
| `md ({nativeEvent: [TargetEvent](./targetevent.md)}) => void` |

### `onLayout`

在挂载时和布局变化时调用。

| 类型 |
| -------------------------------------------------------- |
| `md ({nativeEvent: [LayoutEvent](./layoutevent.md)}) => void` |

### `onLongPress`

如果 `onPressIn` 之后持续的时间超过 370 毫秒则调用。该时间段可以用 [`delayLongPress`](#delaylongpress) 自定义。

| 类型 |
| -------- |
| function |

### `onPress`

触摸释放时调用，但若被取消（例如被抢占响应者锁的滚动操作取消）则不调用。第一个函数参数是形式为 [PressEvent](./pressevent.md) 的事件。

| 类型 |
| -------- |
| function |

### `onPressIn`

可触摸元素一被按下就调用，甚至早于 onPress。这在发起网络请求时可能很有用。第一个函数参数是形式为 [PressEvent](./pressevent.md) 的事件。

| 类型 |
| -------- |
| function |

### `onPressOut`

触摸一释放就调用，甚至早于 onPress。第一个函数参数是形式为 [PressEvent](./pressevent.md) 的事件。

| 类型 |
| -------- |
| function |

### `pressRetentionOffset`

当滚动视图被禁用时，它定义你的触摸可以移开按钮多远才开始停用按钮。一旦停用，试着移回去，你会看到按钮再次被激活！在滚动视图被禁用时可以来回移动几次。请确保传入常量以减少内存分配。

| 类型 |
| ---------------------- |
| [Rect](./rect.md) or number |

### `nativeID`

| 类型 |
| ------ |
| string |

### `testID`

用于在端到端测试中定位该视图。

| 类型 |
| ------ |
| string |

### `touchSoundDisabled` （Android）

若为 true，触摸时不播放系统声音。

| 类型 |
| ------- |
| Boolean |
