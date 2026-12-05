---
source_url: https://reactnative.dev/docs/platformcolor
source_hash: sha256:2ca7dc9760c6fa33ce3a305a7206c05cfe7208a1e03a06c6ac8f9c55c9295fa2
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# PlatformColor

```js
PlatformColor(color1, [color2, ...colorN]);
```

你可以使用 `PlatformColor` 函数，通过提供原生颜色对应的字符串值，来访问目标平台上的原生颜色。你向 `PlatformColor` 函数传入一个字符串，只要该平台存在这个颜色，它就会返回对应的原生颜色，你可以在应用的任何部分使用它。

如果你向 `PlatformColor` 函数传入多个字符串值，它会把第一个值当作默认值，其余作为回退。

```js
PlatformColor('bogusName', 'linkColor');
```

由于原生颜色可能会对主题和/或高对比度敏感，这种平台特定的逻辑在你组件内部也同样生效。

### 支持的颜色

系统支持的颜色类型的完整列表见：

- Android：
  - [R.attr](https://developer.android.com/reference/android/R.attr) - `?attr` 前缀
  - [R.color](https://developer.android.com/reference/android/R.color) - `@android:color` 前缀
- iOS（Objective-C 与 Swift 写法）：
  - [UIColor 标准颜色](https://developer.apple.com/documentation/uikit/uicolor/standard_colors)
  - [UIColor UI 元素颜色](https://developer.apple.com/documentation/uikit/uicolor/ui_element_colors)

#### 开发者笔记

#### Web

:::info
如果你熟悉设计系统，换一种理解方式：`PlatformColor` 让你能接入本地设计系统的颜色 token，从而让你的应用自然融入其中！
:::

## 示例

```tsx
import {Platform, PlatformColor, StyleSheet, Text} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const App = () => (
  <SafeAreaProvider>
    <SafeAreaView style={styles.container}>
      <Text style={styles.label}>I am a special label color!</Text>
    </SafeAreaView>
  </SafeAreaProvider>
);

const styles = StyleSheet.create({
  label: {
    padding: 16,
    fontWeight: '800',
    ...Platform.select({
      ios: {
        color: PlatformColor('label'),
        backgroundColor: PlatformColor('systemTealColor'),
      },
      android: {
        color: PlatformColor('?android:attr/textColor'),
        backgroundColor: PlatformColor('@android:color/holo_blue_bright'),
      },
      default: {color: 'black'},
    }),
  },
  container: {
    flex: 1,
    alignItems: 'center',
    justifyContent: 'center',
  },
});

export default App;
```

传给 `PlatformColor` 函数的字符串值必须与应用运行所在原生平台上的字符串一致。为了避免运行时错误，该函数应包在平台检查中，例如通过 `Platform.OS === 'platform'` 或 `Platform.select()`，如上面的示例所示。

:::note
你可以在 [PlatformColorExample.js](https://github.com/react/react-native/blob/main/packages/rn-tester/js/examples/PlatformColor/PlatformColorExample.js) 中找到一个完整示例，演示 `PlatformColor` 的正确预期用法。
:::
