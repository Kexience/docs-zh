---
source_url: https://reactnative.dev/docs/inputaccessoryview
source_hash: sha256:01bc772647a99ba487a96cdb500c016363ade92830374201dc464f36e938e096
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 🗑️ InputAccessoryView

:::warning[已弃用]
`InputAccessoryView` 已弃用，并将在未来的版本中移除。
:::

一个用于在 iOS 上自定义键盘输入辅助视图的组件。每当 `TextInput` 获得焦点时，输入辅助视图会显示在键盘上方。这个组件可以用来创建自定义工具栏。

要使用这个组件，请用 InputAccessoryView 组件包裹你的自定义工具栏，并设置一个 `nativeID`。然后把这个 `nativeID` 作为你想要的任何 `TextInput` 的 `inputAccessoryViewID` 传入。一个基本示例：

```tsx
import {useState} from 'react';
import {
  Button,
  InputAccessoryView,
  ScrollView,
  TextInput,
  StyleSheet,
} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const inputAccessoryViewID = 'uniqueID';
const initialText = '';

const App = () => {
  const [text, setText] = useState(initialText);

  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.container}>
        <ScrollView keyboardDismissMode="interactive">
          <TextInput
            style={styles.textInput}
            inputAccessoryViewID={inputAccessoryViewID}
            onChangeText={setText}
            value={text}
            placeholder={'Please type here…'}
          />
        </ScrollView>
      </SafeAreaView>
      <InputAccessoryView nativeID={inputAccessoryViewID}>
        <Button onPress={() => setText(initialText)} title="Clear text" />
      </InputAccessoryView>
    </SafeAreaProvider>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    paddingHorizontal: 20,
  },
  textInput: {
    padding: 16,
    borderColor: 'black',
    borderWidth: 1,
  },
});

export default App;
```

这个组件也可以用来创建吸顶文本输入（锚定在键盘顶部的文本输入）。要做到这一点，请用一个 `TextInput` 被 `InputAccessoryView` 组件包裹，并且不设置 `nativeID`。示例请参见 [InputAccessoryViewExample.js](https://github.com/react/react-native/blob/main/packages/rn-tester/js/examples/InputAccessoryView/InputAccessoryViewExample.js)。

# 参考

## Props

### `backgroundColor`

| 类型               |
| ------------------ |
| [color](./colors.md) |

### `nativeID`

一个 ID，用于把这个 `InputAccessoryView` 关联到指定的 TextInput。

| 类型   |
| ------ |
| string |

### `style`

| 类型                              |
| --------------------------------- |
| [View Style](./view-style-props.md) |

# 已知问题

- [react-native#18997](https://github.com/react/react-native/issues/18997)：不支持多行 `TextInput`
- [react-native#20157](https://github.com/react/react-native/issues/20157)：无法与底部标签栏一起使用
