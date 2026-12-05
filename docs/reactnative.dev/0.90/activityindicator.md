---
source_url: https://reactnative.dev/docs/activityindicator
source_hash: sha256:ce471f9080fe33236e25e6bba2fc54f25d3e8296fa66e1f593277f8499ca1df2
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# ActivityIndicator

显示一个圆形的加载指示器。

## 示例

```tsx
import {ActivityIndicator, StyleSheet} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const App = () => (
  <SafeAreaProvider>
    <SafeAreaView style={[styles.container, styles.horizontal]}>
      <ActivityIndicator />
      <ActivityIndicator size="large" />
      <ActivityIndicator size="small" color="#0000ff" />
      <ActivityIndicator size="large" color="#00ff00" />
    </SafeAreaView>
  </SafeAreaProvider>
);

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
  },
  horizontal: {
    flexDirection: 'row',
    justifyContent: 'space-around',
    padding: 10,
  },
});

export default App;
```

# 参考

## Props

### [View 的 Props](./view.md#props)

继承 [View 的 Props](./view.md#props)。

### `animating`

是显示指示器（`true`）还是隐藏它（`false`）。

| 类型 | 默认值 |
| ---- | ------ |
| bool | `true` |

### `color`

加载圈的前景色。

| 类型            | 默认值                                                                                                                    |
| --------------- | ------------------------------------------------------------------------------------------------------------------------- |
| [color](./colors.md) | `null`（系统强调色为默认值）<br />Android：`'#999999'`<br />iOS：未指定                             |

### `hidesWhenStopped`（iOS）

不在播放动画时是否隐藏指示器。

| 类型 | 默认值 |
| ---- | ------ |
| bool | `true` |

### `ref`

一个 ref 设置器，在挂载时会被赋予一个[元素节点](./element-nodes.md)。

### `size`

指示器的大小。

| 类型                                                                                               | 默认值    |
| -------------------------------------------------------------------------------------------------- | --------- |
| enum(`'small'`, `'large'`)<br />number（Android）                                                  | `'small'` |
