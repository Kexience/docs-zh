---
source_url: https://reactnative.dev/docs/usecolorscheme
source_hash: sha256:538df844feb5a35b38c9659c8392d3e8a503723d98ceaea228fa79d71021076d
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# useColorScheme

```tsx
import {useColorScheme} from 'react-native';
```

`useColorScheme` 这个 React Hook 提供并订阅来自 [`Appearance`](./appearance.md) 模块的配色方案更新。返回值表示当前生效的配色方案。该值之后可能会更新，无论是通过用户的直接操作（例如在设备设置中选择主题，或通过 [`setColorScheme`](./appearance.md#setcolorscheme) 选择应用级的用户界面样式），还是按计划更新（例如跟随昼夜循环的浅色和深色主题）。

### 返回值

- `'light'`：应用了浅色配色方案。
- `'dark'`：应用了深色配色方案。
- `null`：如果原生 Appearance 模块不可用，可能会返回此值。

## 示例

```tsx
import {Text, StyleSheet, useColorScheme} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const App = () => {
  const colorScheme = useColorScheme();
  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.container}>
        <Text>useColorScheme(): {colorScheme}</Text>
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

你可以在 [`AppearanceExample.js`](https://github.com/react/react-native/blob/main/packages/rn-tester/js/examples/Appearance/AppearanceExample.js) 中找到一个完整示例，它演示了如何结合 React context 使用这个 Hook 来为你的应用添加浅色和深色主题支持。
