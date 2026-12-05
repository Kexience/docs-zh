---
source_url: https://reactnative.dev/docs/switch
source_hash: sha256:be78b1d3f82e8ccd626e0513cb9ea1948387d41638590a1760db7a5d0967057e
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# Switch

渲染一个布尔输入控件。

这是一个受控组件，需要 `onValueChange` 回调来更新 `value` 属性，组件才能反映用户的操作。如果 `value` 属性没有被更新，组件会继续渲染传入的 `value`，而不是用户操作所期望的结果。

## 示例

```tsx
import {useState} from 'react';
import {Switch, StyleSheet} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const App = () => {
  const [isEnabled, setIsEnabled] = useState(false);
  const toggleSwitch = () => setIsEnabled(previousState => !previousState);

  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.container}>
        <Switch
          trackColor={{false: '#767577', true: '#81b0ff'}}
          thumbColor={isEnabled ? '#f5dd4b' : '#f4f3f4'}
          ios_backgroundColor="#3e3e3e"
          onValueChange={toggleSwitch}
          value={isEnabled}
        />
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    alignItems: 'center',
    justifyContent: 'center',
  },
});

export default App;
```

# 参考

## Props

### [View 的 Props](./view.md#props)

继承 [View 的 Props](./view.md#props)。

### `disabled`

若为 true，用户将无法切换开关。

| 类型 | 默认值  |
| ---- | ------- |
| bool | `false` |

### `ios_backgroundColor`（iOS）

在 iOS 上，自定义背景色。当开关值为 `false` 时，或当开关被禁用（且开关为半透明）时，可以看到这个背景色。

| 类型               |
| ------------------ |
| [color](./colors.md) |

### `onChange`

当用户尝试改变开关的值时调用。接收变更事件作为参数。如果你只想接收新值，请改用 `onValueChange`。

| 类型     |
| -------- |
| function |

### `onValueChange`

当用户尝试改变开关的值时调用。接收新值作为参数。如果你希望接收事件，请改用 `onChange`。

| 类型     |
| -------- |
| function |

### `ref`

一个 ref 设置器，在挂载时会被赋予一个[元素节点](./element-nodes.md)。

### `thumbColor`

前景开关滑块的颜色。如果在 iOS 上设置它，开关滑块会失去投影。

| 类型               |
| ------------------ |
| [color](./colors.md) |

### `trackColor`

开关轨道的自定义颜色。

**iOS**：当开关值为 `false` 时，轨道会收缩到边框内。如果你想改变轨道收缩后露出的背景颜色，请使用 [`ios_backgroundColor`](./switch.md#ios_backgroundcolor-ios)。

| 类型                                                         |
| ------------------------------------------------------------ |
| `md object: {false: [color](./colors.md), true: [color](./colors.md)}` |

### `value`

开关的值。若为 true，开关会被打开。默认值为 false。

| 类型 |
| ---- |
| bool |
