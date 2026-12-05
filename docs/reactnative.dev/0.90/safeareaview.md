---
source_url: https://reactnative.dev/docs/safeareaview
source_hash: sha256:105367027dade3c3dd68a3dd1a2353eebdf37a90a07b64cc75d01220b0c95133
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 🗑️ SafeAreaView

:::warning[已弃用]
请改用 [react-native-safe-area-context](https://github.com/AppAndFlow/react-native-safe-area-context)。
:::

`SafeAreaView` 的作用是在设备的安全区边界内渲染内容。它目前仅适用于 iOS 11 及更高版本的 iOS 设备。

`SafeAreaView` 会渲染嵌套内容，并自动应用内边距，以反映视图中未被导航栏、标签栏、工具栏及其他祖先视图覆盖的部分。此外，最重要的是，安全区的内边距会反映屏幕的物理限制，例如圆角或摄像头刘海（即 iPhone 13 上的传感器外壳区域）。

## 示例

使用时，用一个应用了 `flex: 1` 样式的 `SafeAreaView` 包裹你的顶层视图。你可能还想使用与应用设计相匹配的背景色。

```tsx
import {StyleSheet, Text, SafeAreaView} from 'react-native';

const App = () => {
  return (
    <SafeAreaView style={styles.container}>
      <Text style={styles.text}>Page content</Text>
    </SafeAreaView>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
  },
  text: {
    fontSize: 25,
    fontWeight: '500',
  },
});

export default App;
```

# 参考

## Props

### [View Props](./view.md#props)

继承 [View Props](./view.md#props)。

:::note
由于内边距被用来实现该组件的行为，应用于 `SafeAreaView` 的样式中的内边距规则会被忽略，并可能导致不同平台上结果不同。详情见 [#22211](https://github.com/react/react-native/issues/22211)。
:::
