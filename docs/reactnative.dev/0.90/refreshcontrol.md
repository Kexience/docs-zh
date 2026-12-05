---
source_url: https://reactnative.dev/docs/refreshcontrol
source_hash: sha256:197f982df200da9c5df8b99e9b76b6cfd6f20b2075ddb9dbfc1c2a478e630355
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# RefreshControl

该组件用于在 ScrollView 或 ListView 内部添加下拉刷新功能。当 ScrollView 处于 `scrollY: 0` 时，向下滑动会触发 `onRefresh` 事件。

## 示例

```tsx
import {useCallback, useState} from 'react';
import {RefreshControl, ScrollView, StyleSheet, Text} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const App = () => {
  const [refreshing, setRefreshing] = useState(false);

  const onRefresh = useCallback(() => {
    setRefreshing(true);
    setTimeout(() => {
      setRefreshing(false);
    }, 2000);
  }, []);

  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.container}>
        <ScrollView
          contentContainerStyle={styles.scrollView}
          refreshControl={
            <RefreshControl refreshing={refreshing} onRefresh={onRefresh} />
          }>
          <Text>Pull down to see RefreshControl indicator</Text>
        </ScrollView>
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
  },
  scrollView: {
    flex: 1,
    backgroundColor: 'pink',
    alignItems: 'center',
    justifyContent: 'center',
  },
});

export default App;
```

:::note
`refreshing` 是受控 prop，这就是为什么需要在 `onRefresh` 函数中把它设为 `true`，否则刷新指示器会立即停止。
:::

# 参考

## Props

### [View Props](./view.md#props)

继承 [View Props](./view.md#props)。

### （必填）**`refreshing`**

视图是否应表示正在刷新。

| 类型 |
| ------- |
| boolean |

### `colors` （Android）

用于绘制刷新指示器的颜色（至少一个）。

| 类型 |
| ---------------------------- |
| array of [colors](./colors.md) |

### `enabled` （Android）

是否启用下拉刷新功能。

| 类型 | 默认值 |
| ------- | ------- |
| boolean | `true` |

### `onRefresh`

当视图开始刷新时调用。

| 类型 |
| -------- |
| function |

### `progressBackgroundColor` （Android）

刷新指示器的背景色。

| 类型 |
| ------------------ |
| [color](./colors.md) |

### `progressViewOffset`

进度视图的顶部偏移量。

| 类型 | 默认值 |
| ------ | ------- |
| number | `0` |

### `size` （Android）

刷新指示器的尺寸。

| 类型 | 默认值 |
| ---------------------------- | ----------- |
| enum(`'default'`, `'large'`) | `'default'` |

### `tintColor` （iOS）

刷新指示器的颜色。

| 类型 |
| ------------------ |
| [color](./colors.md) |

### `title` （iOS）

显示在刷新指示器下方的标题。

| 类型 |
| ------ |
| string |

### `titleColor` （iOS）

刷新指示器标题的颜色。

| 类型 |
| ------------------ |
| [color](./colors.md) |
