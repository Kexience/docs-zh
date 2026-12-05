---
source_url: https://reactnative.dev/docs/keyboardavoidingview
source_hash: sha256:ca523f599c40f29ddde2e10877dd0f9b34df6973dace69d787a78bf9392127c7
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# KeyboardAvoidingView

该组件会根据键盘高度自动调整其高度、位置或底部内边距，以便在虚拟键盘显示期间保持可见。

## 示例

```tsx
import {
  View,
  KeyboardAvoidingView,
  TextInput,
  StyleSheet,
  Text,
  Platform,
  TouchableWithoutFeedback,
  Button,
  Keyboard,
} from 'react-native';

const KeyboardAvoidingComponent = () => {
  return (
    <KeyboardAvoidingView
      behavior={Platform.OS === 'ios' ? 'padding' : 'height'}
      style={styles.container}>
      <TouchableWithoutFeedback onPress={Keyboard.dismiss}>
        <View style={styles.inner}>
          <Text style={styles.header}>Header</Text>
          <TextInput placeholder="Username" style={styles.textInput} />
          <View style={styles.btnContainer}>
            <Button title="Submit" onPress={() => null} />
          </View>
        </View>
      </TouchableWithoutFeedback>
    </KeyboardAvoidingView>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
  },
  inner: {
    padding: 24,
    flex: 1,
    justifyContent: 'space-around',
  },
  header: {
    fontSize: 36,
    marginBottom: 48,
  },
  textInput: {
    height: 40,
    borderColor: '#000000',
    borderBottomWidth: 1,
    marginBottom: 36,
  },
  btnContainer: {
    backgroundColor: 'white',
    marginTop: 12,
  },
});

export default KeyboardAvoidingComponent;
```

# 参考

## Props

### [View Props](./view.md#props)

继承 [View Props](./view.md#props)。

### `behavior`

指定如何响应键盘的出现。

:::note
Android 和 iOS 对该 prop 的响应方式不同。在 iOS 和 Android 上都建议设置 `behavior`。
:::

| 类型                                        |
| ------------------------------------------- |
| enum(`'height'`, `'position'`, `'padding'`) |

### `contentContainerStyle`

当 behavior 为 `'position'` 时内容容器（View）的样式。

| 类型                              |
| --------------------------------- |
| [View Style](./view-style-props.md) |

### `enabled`

启用或禁用 KeyboardAvoidingView。

| 类型    | 默认值 |
| ------- | ------ |
| boolean | `true` |

### `keyboardVerticalOffset`

这是用户屏幕顶部与 react native 视图之间的距离，在某些用例中可能不为零。

| 类型   | 默认值 |
| ------ | ------ |
| number | `0`    |
