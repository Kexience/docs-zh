---
source_url: https://reactnative.dev/docs/touchablehighlight
source_hash: sha256:fc297c761ef7f4941ff5a7fa78ff0aa91b284a389482927cf2788e6ed499ca76
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# TouchableHighlight

:::tip
如果你在寻找更全面、更具前瞻性的触摸输入处理方式，请查看 [Pressable](./pressable.md) API。
:::

一个用于让视图正确响应触摸的包装器。按下时，被包装视图的不透明度会降低，从而让底色透出来，使视图变暗或着色。

底色来自把子元素包装在一个新的 View 中，这会影响布局，如果使用不当有时还会造成不想要的视觉瑕疵，例如被包装视图的 backgroundColor 没有明确设为不透明颜色时。

TouchableHighlight 必须有一个子元素（不能为零个或多个）。如果你想要多个子组件，请把它们包装在一个 View 中。

```tsx
function MyComponent(props: MyComponentProps) {
  return (
    <View {...props} style={{flex: 1, backgroundColor: '#fff'}}>
      <Text>My Component</Text>
    </View>
  );
}

<TouchableHighlight
  activeOpacity={0.6}
  underlayColor="#DDDDDD"
  onPress={() => alert('Pressed!')}>
  <MyComponent />
</TouchableHighlight>;
```

## 示例

```tsx
import {useState} from 'react';
import {StyleSheet, Text, TouchableHighlight, View} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const TouchableHighlightExample = () => {
  const [count, setCount] = useState(0);
  const onPress = () => setCount(count + 1);

  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.container}>
        <TouchableHighlight onPress={onPress}>
          <View style={styles.button}>
            <Text>Touch Here</Text>
          </View>
        </TouchableHighlight>
        <View style={styles.countContainer}>
          <Text style={styles.countText}>{count || null}</Text>
        </View>
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    paddingHorizontal: 10,
  },
  button: {
    alignItems: 'center',
    backgroundColor: '#DDDDDD',
    padding: 10,
  },
  countContainer: {
    alignItems: 'center',
    padding: 10,
  },
  countText: {
    color: '#FF00FF',
  },
});

export default TouchableHighlightExample;
```

# 参考

## Props

### [TouchableWithoutFeedback Props](./touchablewithoutfeedback.md#props)

继承 [TouchableWithoutFeedback Props](./touchablewithoutfeedback.md#props)。

### `activeOpacity`

确定触摸激活时被包装视图的不透明度应该是多少。该值应在 0 到 1 之间。默认为 0.85。需要设置 `underlayColor`。

| 类型   |
| ------ |
| number |

### `onHideUnderlay`

在底色被隐藏后立即调用。

| 类型     |
| -------- |
| function |

### `onShowUnderlay`

在底色被显示后立即调用。

| 类型     |
| -------- |
| function |

### `ref`

一个 ref setter，在挂载时会被赋予一个[元素节点](./element-nodes.md)。

### `style`

| 类型       |
| ---------- |
| View.style |

### `underlayColor`

触摸激活时会透出来的底色颜色。

| 类型               |
| ------------------ |
| [color](./colors.md) |

### `nextFocusDown` （Android）

TV 下一个向下焦点（参见 View 组件的文档）。

| 类型   |
| ------ |
| number |

### `nextFocusForward` （Android）

TV 下一个向前焦点（参见 View 组件的文档）。

| 类型   |
| ------ |
| number |

### `nextFocusLeft` （Android）

TV 下一个向左焦点（参见 View 组件的文档）。

| 类型   |
| ------ |
| number |

### `nextFocusRight` （Android）

TV 下一个向右焦点（参见 View 组件的文档）。

| 类型   |
| ------ |
| number |

### `nextFocusUp` （Android）

TV 下一个向上焦点（参见 View 组件的文档）。

| 类型   |
| ------ |
| number |

### `testOnly_pressed`

对快照测试很有用。

| 类型 |
| ---- |
| bool |
