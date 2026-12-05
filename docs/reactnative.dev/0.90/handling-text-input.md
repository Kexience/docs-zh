---
source_url: https://reactnative.dev/docs/handling-text-input
source_hash: sha256:ea7f59e5ba0e136355d8da411d26a1c79c281b16bf5daeaaeb006c5b70e268ad
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 处理文本输入

[`TextInput`](./textinput.md) 是一个[核心组件](./intro-react-native-components.md)，让用户能够输入文本。它有一个 `onChangeText` 属性，接受一个函数，在文本每次变化时被调用；还有一个 `onSubmitEditing` 属性，接受一个函数，在文本提交时被调用。

举个例子：假设用户每输入一些内容，你就把他们的词翻译成另一种语言。在这种新语言里，每个词都写成同样的样子：🍕。于是 "Hello there Bob" 这句话就会被翻译成 "🍕 🍕 🍕"。

```tsx
import {useState} from 'react';
import {Text, TextInput, View} from 'react-native';

const PizzaTranslator = () => {
  const [text, setText] = useState('');
  return (
    <View style={{flex: 1, justifyContent: 'center'}}>
      <TextInput
        placeholder="Type here to translate!"
        onChangeText={newText => setText(newText)}
        defaultValue={text}
        style={{
          height: 40,
          padding: 5,
          marginHorizontal: 8,
          borderWidth: 1,
        }}
      />
      <Text style={{padding: 10, fontSize: 42}}>
        {text
          .split(' ')
          .map(word => word && '🍕')
          .join(' ')}
      </Text>
    </View>
  );
};

export default PizzaTranslator;
```

在这个示例中，我们把 `text` 存放在 state 里，因为它会随时间变化。

文本输入还能做很多别的事情。例如，你可以在用户输入的同时校验其中的文本。更多示例见 [React 关于受控组件的文档](https://react.dev/reference/react-dom/components/input#controlling-an-input-with-a-state-variable)，或 [TextInput 的参考文档](./textinput.md)。

`TextInput` 只是用户与应用交互的众多方式之一。其他处理输入的方式，参见[如何处理触摸](./handling-touches.md)的文档。

接下来，让我们看看另一个核心组件 [ScrollView](./using-a-scrollview.md)。
