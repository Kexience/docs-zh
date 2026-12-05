---
source_url: https://reactnative.dev/docs/touchableopacity
source_hash: sha256:3f515bba6f81c4a47352d0faa2d7deaa45b9de007e0c09a8888ec316e6e40faa
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# TouchableOpacity

:::tip
如果你在寻找一种更全面、更具前瞻性的触摸输入处理方式，请看看 [Pressable](./pressable.md) API。
:::

一个用来让视图正确响应触摸的包装器。按下时，被包裹视图的不透明度会降低，从而变暗。

不透明度是通过把子元素包进一个 `Animated.View`（会被加入视图层级）来控制的。请注意这可能会影响布局。

## 示例

```tsx
import {useState} from 'react';
import {StyleSheet, Text, TouchableOpacity, View} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const App = () => {
  const [count, setCount] = useState(0);
  const onPress = () => setCount(prevCount => prevCount + 1);

  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.container}>
        <View style={styles.countContainer}>
          <Text>Count: {count}</Text>
        </View>
        <TouchableOpacity style={styles.button} onPress={onPress}>
          <Text>Press Here</Text>
        </TouchableOpacity>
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
});

export default App;
```

# 参考

## Props

### [TouchableWithoutFeedback 的 Props](./touchablewithoutfeedback.md#props)

继承 [TouchableWithoutFeedback 的 Props](./touchablewithoutfeedback.md#props)。

### `style`

| 类型                           |
| ------------------------------ |
| [View.style](./view-style-props.md) |

### `activeOpacity`

决定触摸处于活动状态时，被包裹视图的不透明度。默认为 `0.2`。

| 类型   |
| ------ |
| number |

### `nextFocusDown`（Android）

TV 上向下一个焦点的跳转（参见 View 组件的文档）。

| 类型   |
| ------ |
| number |

### `nextFocusForward`（Android）

TV 上向前一个焦点的跳转（参见 View 组件的文档）。

| 类型   |
| ------ |
| number |

### `nextFocusLeft`（Android）

TV 上向左一个焦点的跳转（参见 View 组件的文档）。

| 类型   |
| ------ |
| number |

### `nextFocusRight`（Android）

TV 上向右一个焦点的跳转（参见 View 组件的文档）。

| 类型   |
| ------ |
| number |

### `nextFocusUp`（Android）

TV 上向上一个焦点的跳转（参见 View 组件的文档）。

| 类型   |
| ------ |
| number |

### `ref`

一个 ref 设置器，在挂载时会被赋予一个[元素节点](./element-nodes.md)。
