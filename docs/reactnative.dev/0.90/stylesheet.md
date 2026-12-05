---
source_url: https://reactnative.dev/docs/stylesheet
source_hash: sha256:5a6eec554164fa1a4f9d6dee5b1a6f11559600659c0d483fd73a5c118dae861d
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# StyleSheet

StyleSheet 是一种类似 CSS 样式表的抽象。

```tsx
import {StyleSheet, Text} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const App = () => (
  <SafeAreaProvider>
    <SafeAreaView style={styles.container}>
      <Text style={styles.title}>React Native</Text>
    </SafeAreaView>
  </SafeAreaProvider>
);

const styles = StyleSheet.create({
  container: {
    flex: 1,
    padding: 24,
    backgroundColor: '#eaeaea',
  },
  title: {
    marginTop: 16,
    paddingVertical: 8,
    borderWidth: 4,
    borderColor: '#20232a',
    borderRadius: 6,
    backgroundColor: '#61dafb',
    color: '#20232a',
    textAlign: 'center',
    fontSize: 30,
    fontWeight: 'bold',
  },
});

export default App;
```

代码质量建议：

- 把样式从 render 函数中移出，能让代码更易理解。
- 为样式命名是一种为 render 函数中的低层组件赋予含义并鼓励复用的好方式。
- 在大多数 IDE 中，使用 `StyleSheet.create()` 会提供静态类型检查和提示，帮助你写出有效的样式。

# 参考

## 方法

### `compose()`

```tsx
static compose(style1: Object, style2: Object): Object | Object[];
```

合并两个样式，使 `style2` 覆盖 `style1` 中的任何样式。如果任一 style 为假值，则直接返回另一个，而不分配数组，从而节省分配并保持引用相等，以便 PureComponent 检查。

```tsx
import {StyleSheet, Text} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const App = () => (
  <SafeAreaProvider>
    <SafeAreaView style={container}>
      <Text style={text}>React Native</Text>
    </SafeAreaView>
  </SafeAreaProvider>
);

const page = StyleSheet.create({
  container: {
    flex: 1,
    padding: 24,
    backgroundColor: '#fff',
  },
  text: {
    fontSize: 30,
    color: '#000',
  },
});

const lists = StyleSheet.create({
  listContainer: {
    flex: 1,
    backgroundColor: '#61dafb',
  },
  listItem: {
    fontWeight: 'bold',
  },
});

const container = StyleSheet.compose(page.container, lists.listContainer);
const text = StyleSheet.compose(page.text, lists.listItem);

export default App;
```

### `create()`

```tsx
static create(styles: Object extends Record<string, ViewStyle | ImageStyle | TextStyle>): Object;
```

用于创建样式的恒等函数。在 `StyleSheet.create()` 中创建样式的主要实际好处是针对原生样式属性进行静态类型检查。

### `flatten()`

```tsx
static flatten(style: Array<Object extends Record<string, ViewStyle | ImageStyle | TextStyle>>): Object;
```

把一个样式对象数组展平为一个聚合的样式对象。

```tsx
import {StyleSheet, Text} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const App = () => (
  <SafeAreaProvider>
    <SafeAreaView style={page.container}>
      <Text style={flattenStyle}>React Native</Text>
      <Text>Flatten Style</Text>
      <Text style={page.code}>{JSON.stringify(flattenStyle, null, 2)}</Text>
    </SafeAreaView>
  </SafeAreaProvider>
);

const page = StyleSheet.create({
  container: {
    flex: 1,
    padding: 24,
    alignItems: 'center',
  },
  text: {
    color: '#000',
    fontSize: 14,
    fontWeight: 'bold',
  },
  code: {
    marginTop: 12,
    padding: 12,
    borderRadius: 8,
    color: '#666',
    backgroundColor: '#eaeaea',
  },
});

const typography = StyleSheet.create({
  header: {
    color: '#61dafb',
    fontSize: 30,
    marginBottom: 36,
  },
});

const flattenStyle = StyleSheet.flatten([page.text, typography.header]);

export default App;
```

### `setStyleAttributePreprocessor()`

:::warning[实验性]
很可能会经常发生破坏性变更，而且不会可靠地提前通知。整件事也许会被删除，谁知道呢？请自行承担风险。
:::

```tsx
static setStyleAttributePreprocessor(
  property: string,
  process: (propValue: any) => any,
);
```

设置一个用于预处理样式属性值的函数。它内部用于处理颜色和 transform 值。除非你确实清楚自己在做什么并且已经用尽了其他选项，否则不应使用它。

## 属性

### `absoluteFill`

一种非常常见的模式是用绝对定位和零定位（`position: 'absolute', left: 0, right: 0, top: 0, bottom: 0`）创建浮层，因此可以用 `absoluteFill` 来提供便利并减少这些重复样式的重复书写。如果需要，absoluteFill 可以用来创建 StyleSheet 中的自定义条目，例如：

```tsx
import {StyleSheet, Text, View} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const App = () => (
  <SafeAreaProvider>
    <SafeAreaView style={styles.container}>
      <View style={styles.box1}>
        <Text style={styles.text}>1</Text>
      </View>
      <View style={[styles.box2, StyleSheet.absoluteFill]}>
        <Text style={styles.text}>2</Text>
      </View>
      <View style={styles.box3}>
        <Text style={styles.text}>3</Text>
      </View>
    </SafeAreaView>
  </SafeAreaProvider>
);

const styles = StyleSheet.create({
  container: {
    flex: 1,
  },
  box1: {
    position: 'absolute',
    top: 40,
    left: 40,
    width: 100,
    height: 100,
    backgroundColor: 'red',
  },
  box2: {
    width: 100,
    height: 100,
    backgroundColor: 'blue',
  },
  box3: {
    position: 'absolute',
    top: 120,
    left: 120,
    width: 100,
    height: 100,
    backgroundColor: 'green',
  },
  text: {
    color: '#FFF',
    fontSize: 80,
  },
});

export default App;
```

### `hairlineWidth`

它被定义为平台上一根细线的宽度。可以用作边框的粗细或两个元素之间的分隔线。示例：

```tsx
import {StyleSheet, Text, View} from 'react-native';

const App = () => (
  <View style={styles.container}>
    <Text style={styles.row}>React</Text>
    <Text style={styles.row}>Native</Text>
  </View>
);

const styles = StyleSheet.create({
  container: {
    flex: 1,
    padding: 24,
  },
  row: {
    padding: 4,
    borderBottomColor: 'red',
    borderBottomWidth: StyleSheet.hairlineWidth,
  },
});

export default App;
```

这个常量始终是整数个像素（因此由它定义的线看起来很清晰），并会尽量匹配底层平台上细线的标准宽度。不过，你不应依赖它是固定尺寸，因为在不同的平台和屏幕密度下，它的值可能被计算得不同。

如果模拟器被缩小显示，hairline 宽度的线可能不可见。
