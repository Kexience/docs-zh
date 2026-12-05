---
source_url: https://reactnative.dev/docs/progressbarandroid
source_hash: sha256:3773a76c9ba60a758b33296ffdc4b6fc8354cf0ecf6c277ad96cbb98d3b0c456
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 🗑️ ProgressBarAndroid

:::warning[已弃用]
请改用某个[社区包](https://reactnative.directory/?search=progressbar)。
:::

仅限 Android 的 React 组件，用于表示应用正在加载，或应用中存在某种活动。

### 示例

```tsx
import {View, StyleSheet, ProgressBarAndroid, Text} from 'react-native';

const App = () => {
  return (
    <View style={styles.container}>
      <View style={styles.example}>
        <Text>Circle Progress Indicator</Text>
        <ProgressBarAndroid indeterminate styleAttr="Normal" />
      </View>
      <View style={styles.example}>
        <Text>Horizontal Progress Indicator</Text>
        <ProgressBarAndroid indeterminate styleAttr="Horizontal" />
      </View>
      <View style={styles.example}>
        <Text>Colored Progress Indicator</Text>
        <ProgressBarAndroid
          indeterminate
          styleAttr="Horizontal"
          color="#2196F3"
        />
      </View>
      <View style={styles.example}>
        <Text>Fixed Progress Value</Text>
        <ProgressBarAndroid
          styleAttr="Horizontal"
          indeterminate={false}
          progress={0.5}
        />
      </View>
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
  },
  example: {
    marginVertical: 24,
  },
});

export default App;
```

# 参考

## Props

继承 [View Props](./view.md#props)。

### `animating`

是显示进度条（true，默认值）还是隐藏它（false）。

| 类型 | 是否必填 |
| ---- | -------- |
| bool | 否       |

### `color`

进度条的颜色。

| 类型               | 是否必填 |
| ------------------ | -------- |
| [color](./colors.md) | 否       |

### `indeterminate`

进度条是否显示不确定进度的进度。注意，只有在 styleAttr 为 Horizontal 时它才能为 false，并且需要提供 `progress` 值。

| 类型              | 是否必填 |
| ----------------- | -------- |
| indeterminateType | 否       |

### `progress`

进度值（0 到 1 之间）。

| 类型   | 是否必填 |
| ------ | -------- |
| number | 否       |

### `styleAttr`

进度条的样式。取值为：

- Horizontal
- Normal（默认）
- Small
- Large
- Inverse
- SmallInverse
- LargeInverse

| 类型                                                                                      | 是否必填 |
| ----------------------------------------------------------------------------------------- | -------- |
| enum('Horizontal', 'Normal', 'Small', 'Large', 'Inverse', 'SmallInverse', 'LargeInverse') | 否       |

### `testID`

用于在端到端测试中定位此视图。

| 类型   | 是否必填 |
| ------ | -------- |
| string | 否       |
