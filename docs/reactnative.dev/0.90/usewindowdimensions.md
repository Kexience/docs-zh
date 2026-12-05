---
source_url: https://reactnative.dev/docs/usewindowdimensions
source_hash: sha256:7772ff2be916818004695c365097814dc71150ae1092499bddc0760184f25505
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# useWindowDimensions

```tsx
import {useWindowDimensions} from 'react-native';
```

`useWindowDimensions` 会在屏幕尺寸或字体缩放比例变化时自动更新它的所有值。你可以这样获取应用窗口的宽度和高度：

```tsx
const {height, width} = useWindowDimensions();
```

## 示例

```tsx
import {StyleSheet, Text, View, useWindowDimensions} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const App = () => {
  const {height, width, scale, fontScale} = useWindowDimensions();
  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.container}>
        <Text style={styles.header}>Window Dimension Data</Text>
        <View>
          <Text>Height: {height}</Text>
          <Text>Width: {width}</Text>
          <Text>Font scale: {fontScale}</Text>
          <Text>Pixel ratio: {scale}</Text>
        </View>
        <View
          style={{
            width: 100 * fontScale,
            padding: 16 * fontScale,
            ...styles.box,
          }}>
          <Text style={{fontSize: 14 / fontScale}}>Dynamic Box</Text>
        </View>
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
    gap: 12,
  },
  header: {
    fontSize: 20,
  },
  box: {
    minWidth: 100,
    backgroundColor: '#06bcee',
  },
});

export default App;
```

## 属性

### `fontScale`

```tsx
useWindowDimensions().fontScale;
```

当前使用的字体缩放比例。某些操作系统允许用户为了阅读舒适把字体调大或调小。该属性会告诉你当前生效的值。

:::note
改变字体大小百分比可以用来动态调整 UI 元素的尺寸，例如内边距、外边距和容器高度，以确保一致且无障碍的用户体验。通过使用 fontScale 属性，开发者可以让应用更好地适应用户对更大或更小文本的偏好，从而提升可读性和可用性。
:::

### `height`

```tsx
useWindowDimensions().height;
```

你的应用所占据的窗口或屏幕的高度（像素）。

### `scale`

```tsx
useWindowDimensions().scale;
```

你的应用所运行设备的像素比。取值可能是：

- `1`，表示一个点等于一个像素（通常 PPI/DPI 为 96，某些平台上为 76）。
- `2` 或 `3`，表示 Retina 或高 DPI 显示屏。

### `width`

```tsx
useWindowDimensions().width;
```

你的应用所占据的窗口或屏幕的宽度（像素）。
