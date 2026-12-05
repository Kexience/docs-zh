---
source_url: https://reactnative.dev/docs/the-new-architecture/direct-manipulation-new-architecture
source_hash: sha256:64b24f0f0becdd1abcbd81a801f2433fc9d409e73143ec6b1696a03aa4e6bcc6
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 直接操作

有时需要直接修改组件，而不通过 state/props 触发整个子树的重新渲染。例如在浏览器中使用 React 时，有时需要直接修改 DOM 节点，移动应用中的视图也是如此。`setNativeProps` 相当于 React Native 中直接在 DOM 节点上设置属性。

:::caution
只有在频繁重新渲染造成性能瓶颈时才使用 `setNativeProps`！

直接操作不会是你经常使用的工具。通常你只会在创建连续动画时用它，以避免渲染组件层级和协调大量视图的开销。
`setNativeProps` 是命令式的，它把 state 存储在原生层（DOM、UIView 等）而不是你的 React 组件内，这会让你的代码更难推理。

在使用它之前，请先尝试用 `setState` 和 [`shouldComponentUpdate`](https://react.dev/reference/react/Component#shouldcomponentupdate) 解决问题。
:::

## 用 setNativeProps 修改 TextInput 的值

`setNativeProps` 另一个非常常见的用例是修改 TextInput 的值。当 `bufferDelay` 较低且用户输入非常快时，TextInput 的 `controlled` prop 有时会丢失字符。有些开发者倾向于完全跳过这个 prop，改为在必要时用 `setNativeProps` 直接操作 TextInput 的值。

例如，下面的代码演示了在点按按钮时编辑输入框：

#### JavaScript

```tsx
import {useCallback, useRef} from 'react';
import {
  StyleSheet,
  TextInput,
  Text,
  TouchableOpacity,
  View,
} from 'react-native';

const App = () => {
  const inputRef = useRef(null);
  const editText = useCallback(() => {
    inputRef.current.setNativeProps({text: 'Edited Text'});
  }, []);

  return (
    <View style={styles.container}>
      <TextInput ref={inputRef} style={styles.input} />
      <TouchableOpacity onPress={editText}>
        <Text>Edit text</Text>
      </TouchableOpacity>
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    alignItems: 'center',
    justifyContent: 'center',
  },
  input: {
    height: 50,
    width: 200,
    marginHorizontal: 20,
    borderWidth: 1,
    borderColor: '#ccc',
  },
});

export default App;
```

#### TypeScript

```tsx
import {useCallback, useRef} from 'react';
import {
  StyleSheet,
  TextInput,
  Text,
  TouchableOpacity,
  View,
} from 'react-native';

type TextInputInstance = React.ComponentRef<typeof TextInput>;

const App = () => {
  const inputRef = useRef<TextInputInstance>(null);
  const editText = useCallback(() => {
    inputRef.current?.setNativeProps({text: 'Edited Text'});
  }, []);

  return (
    <View style={styles.container}>
      <TextInput ref={inputRef} style={styles.input} />
      <TouchableOpacity onPress={editText}>
        <Text>Edit text</Text>
      </TouchableOpacity>
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    alignItems: 'center',
    justifyContent: 'center',
  },
  input: {
    height: 50,
    width: 200,
    marginHorizontal: 20,
    borderWidth: 1,
    borderColor: '#ccc',
  },
});

export default App;
```

你可以使用 [`clear`](../textinput.md#clear) 方法清空 `TextInput`，它用相同的方式清空当前输入文本。

## 避免与渲染函数冲突

如果你更新的属性同时也由渲染函数管理，你可能会遇到一些难以预测、令人困惑的 bug，因为每当组件重新渲染且该属性变化时，之前通过 `setNativeProps` 设置的值都会被完全忽略并覆盖。
