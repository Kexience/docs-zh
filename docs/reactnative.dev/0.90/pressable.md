---
source_url: https://reactnative.dev/docs/pressable
source_hash: sha256:3de0276cca8afa89c79ffd683f377a78ec43f634ea3eb89b3c212bfeb143a926
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# Pressable

Pressable 是一个核心组件包装器，能够检测其任意已定义子节点上按下交互的各个阶段。

```tsx
<Pressable onPress={onPressFunction}>
  <Text>I'm pressable!</Text>
</Pressable>
```

## 工作原理

在被 `Pressable` 包裹的元素上：

- 按下被激活时调用 [`onPressIn`](#onpressin)。
- 按下手势被停用时调用 [`onPressOut`](#onpressout)。

按下 [`onPressIn`](#onpressin) 之后，会发生以下两种情况之一：

1. 用户移开手指，触发 [`onPressOut`](#onpressout)，随后触发 [`onPress`](#onpress)。
2. 如果用户在移开前按住超过 500 毫秒，则会触发 [`onLongPress`](#onlongpress)。（用户移开手指时 [`onPressOut`](#onpressout) 仍会触发。）

![onPress 事件按顺序触发的示意图。](https://reactnative.dev/docs/assets/d_pressable_pressing.svg)

手指并不是最精确的工具，用户误激活了错误的元素或错过激活区域是很常见的。为帮助解决这个问题，`Pressable` 提供了一个可选的 `HitRect`，你可以用它在被包裹元素之外多远定义触摸仍能注册。按下可以从 `HitRect` 内的任意位置开始。

`PressRect` 允许按下在移出元素及其 `HitRect` 之后仍保持激活并有资格构成一次"按下"——想象你正在按下一个按钮，然后手指慢慢滑开。

:::note
触摸区域永远不会超出父视图的边界；如果一次触摸命中两个重叠的视图，兄弟视图的 Z-index 始终优先。
:::

![HitRect 和 PressRect 及其工作方式的示意图。](https://reactnative.dev/docs/assets/d_pressable_anatomy.svg)

    你可以用 `hitSlop` 设置 `HitRect`，用 `pressRetentionOffset` 设置 `PressRect`。

:::info
`Pressable` 使用 React Native 的 `Pressability` API。关于 Pressability 状态机流程及其工作方式的更多信息，请查看 [Pressability](https://github.com/react/react-native/blob/main/packages/react-native/Libraries/Pressability/Pressability.js#L350) 的实现。
:::

## 示例

```tsx
import {useState} from 'react';
import {Pressable, StyleSheet, Text, View} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const App = () => {
  const [timesPressed, setTimesPressed] = useState(0);

  let textLog = '';
  if (timesPressed > 1) {
    textLog = timesPressed + 'x onPress';
  } else if (timesPressed > 0) {
    textLog = 'onPress';
  }

  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.container}>
        <Pressable
          onPress={() => {
            setTimesPressed(current => current + 1);
          }}
          style={({pressed}) => [
            {
              backgroundColor: pressed ? 'rgb(210, 230, 255)' : 'white',
            },
            styles.wrapperCustom,
          ]}>
          {({pressed}) => (
            <Text style={styles.text}>{pressed ? 'Pressed!' : 'Press Me'}</Text>
          )}
        </Pressable>
        <View style={styles.logBox}>
          <Text testID="pressable_press_console">{textLog}</Text>
        </View>
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
  },
  text: {
    fontSize: 16,
  },
  wrapperCustom: {
    borderRadius: 8,
    padding: 6,
  },
  logBox: {
    padding: 20,
    margin: 10,
    borderWidth: StyleSheet.hairlineWidth,
    borderColor: '#f0f0f0',
    backgroundColor: '#f9f9f9',
  },
});

export default App;
```

## Props

### `android_disableSound` （Android）

若为 true，按下时不播放 Android 系统声音。

| 类型 | 默认值 |
| ------- | ------- |
| boolean | `false` |

### `android_ripple` （Android）

启用 Android 涟漪效果并配置其属性。`color` 字段同时接受纯色和 [`PlatformColor`](./platformcolor.md) 值，因此你可以引用 `?attr/colorAccent` 之类的主题属性。使用 `PlatformColor` 时，涟漪会在系统配置变化（例如在浅色与深色模式之间切换）时自动更新。

| 类型 |
| -------------------------------------- |
| [RippleConfig](./pressable.md#rippleconfig) |

### `children`

可以是子节点，也可以是一个函数，该函数接收一个布尔值，表示组件当前是否被按下。

| 类型 |
| ------------------------ |
| [React Node](./react-node.md) |

### `unstable_pressDelay`

按下之后到调用 `onPressIn` 之前等待的时长（毫秒）。

| 类型 |
| ------ |
| number |

### `delayLongPress`

从 `onPressIn` 开始到调用 `onLongPress` 的时长（毫秒）。

| 类型 | 默认值 |
| ------ | ------- |
| number | `500` |

### `disabled`

是否禁用按下行为。

| 类型 | 默认值 |
| ------- | ------- |
| boolean | `false` |

### `hitSlop`

设置元素之外可以检测到按下的额外距离。

| 类型 |
| ---------------------- |
| [Rect](./rect.md) or number |

### `onHoverIn`

悬停被激活时调用，用于提供视觉反馈。

| 类型 |
| --------------------------------------------------------------------------------------------------------- |
| `md ({ nativeEvent: [MouseEvent](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent) }) => void` |

### `onHoverOut`

悬停被停用时调用，用于撤销视觉反馈。

| 类型 |
| --------------------------------------------------------------------------------------------------------- |
| `md ({ nativeEvent: [MouseEvent](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent) }) => void` |

### `onLongPress`

如果 `onPressIn` 之后持续的时间超过 500 毫秒则调用。该时间段可以用 [`delayLongPress`](#delaylongpress) 自定义。

| 类型 |
| ------------------------------------------------------ |
| `md ({nativeEvent: [PressEvent](./pressevent.md)}) => void` |

### `onPress`

在 `onPressOut` 之后调用。

| 类型 |
| ------------------------------------------------------ |
| `md ({nativeEvent: [PressEvent](./pressevent.md)}) => void` |

### `onPressIn`

触摸开始时立即调用，早于 `onPressOut` 和 `onPress`。

| 类型 |
| ------------------------------------------------------ |
| `md ({nativeEvent: [PressEvent](./pressevent.md)}) => void` |

### `onPressMove`

按下位置移动时调用。

| 类型 |
| ------------------------------------------------------ |
| `md ({nativeEvent: [PressEvent](./pressevent.md)}) => void` |

### `onPressOut`

触摸释放时调用。

| 类型 |
| ------------------------------------------------------ |
| `md ({nativeEvent: [PressEvent](./pressevent.md)}) => void` |

### `pressRetentionOffset`

在该视图之外的额外距离，触摸在该范围内仍被视为按下，直到触发 `onPressOut`。

| 类型 | 默认值 |
| ---------------------- | -------------------------------------------- |
| [Rect](./rect.md) or number | `{bottom: 30, left: 20, right: 20, top: 20}` |

### `style`

可以是视图样式，也可以是一个函数，该函数接收一个布尔值（表示组件当前是否被按下）并返回视图样式。

| 类型 |
| ----------------------------------------------------------------------------------------------- |
| [View Style](./view-style-props.md) or `md ({ pressed: boolean }) => [View Style](./view-style-props.md)` |

### `testOnly_pressed`

仅用于文档或测试（例如快照测试）。

| 类型 | 默认值 |
| ------- | ------- |
| boolean | `false` |

## 类型定义

### RippleConfig

`android_ripple` 属性的涟漪效果配置。

| 类型 |
| ------ |
| object |

**属性：**

| 名称 | 类型 | 必填 | 描述 |
| ---------- | ------------------------------------------------- | -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| color | [color](./colors.md) or [PlatformColor](./platformcolor.md) | 否 | 定义涟漪效果的颜色。 |
| borderless | boolean | 否 | 定义涟漪效果是否不应包含边框。 |
| radius | number | 否 | 定义涟漪效果的半径。 |
| foreground | boolean | 否 | 设为 true 可把涟漪效果添加到视图的前景而非背景。当你的某个子视图有自己的背景，或者你正在显示图片且不希望涟漪被它们遮挡时，这很有用。 |
| alpha | number | 否 | 控制涟漪的不透明度。接受 `0.0`（完全透明）到 `1.0`（完全不透明）之间的值。该值会叠加在颜色本身已带的不透明度之上。 |
