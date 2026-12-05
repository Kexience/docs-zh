---
source_url: https://reactnative.dev/docs/style
source_hash: sha256:1e0d6da5a34b3dd6c3be277a24500b96f30e8fc4cef3aecbe5db7684cb2a1af5
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 样式

使用 React Native，你用 JavaScript 为应用设置样式。所有核心组件都接受一个名为 `style` 的 prop。样式名和[取值](./colors.md)通常与 Web 上 CSS 的工作方式一致，只是名字采用驼峰写法，例如 `backgroundColor` 而不是 `background-color`。

`style` prop 可以是一个普通的 JavaScript 对象，示例代码里我们通常就这么写。你也可以传一个样式数组——数组中最后一项样式优先，因此可以用它来实现样式继承。

随着组件变得复杂，通常更清爽的做法是用 `StyleSheet.create` 在一处定义多个样式。举例如下：

```tsx
import {StyleSheet, Text, View} from 'react-native';

const LotsOfStyles = () => {
  return (
    <View style={styles.container}>
      <Text style={styles.red}>just red</Text>
      <Text style={styles.bigBlue}>just bigBlue</Text>
      <Text style={[styles.bigBlue, styles.red]}>bigBlue, then red</Text>
      <Text style={[styles.red, styles.bigBlue]}>red, then bigBlue</Text>
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    marginTop: 50,
  },
  bigBlue: {
    color: 'blue',
    fontWeight: 'bold',
    fontSize: 30,
  },
  red: {
    color: 'red',
  },
});

export default LotsOfStyles;
```

一个常见模式是让你的组件接受一个 `style` prop，再用它来给子组件设置样式。借此可以让样式像 CSS 那样“层叠”下去。

定制文字样式的方式还有很多。完整列表见 [Text 组件参考](./text.md)。

现在你已经可以美化文字了。成为样式专家的下一步，是[学习如何控制组件尺寸](./height-and-width.md)。

## 已知问题

- [react-native#29308](https://github.com/react/react-native/issues/29308#issuecomment-792864162)：某些情况下 React Native 与 Web 上 CSS 的行为并不一致，例如触摸区域永远不会超出父视图的边界，并且 Android 上不支持负的 margin。
