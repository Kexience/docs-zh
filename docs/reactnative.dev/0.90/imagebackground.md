---
source_url: https://reactnative.dev/docs/imagebackground
source_hash: sha256:355540e5f3b9d220ba977ce425d7bfa75404017a4cf6e50b3e8d3b5daff8c2c2
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 🗑️ ImageBackground

:::warning[已弃用]
请改用绝对定位 [`Image`](./image.md) 的 [`View`](./view.md)。
:::

熟悉 Web 的开发者常提的一个需求是 `background-image`。为了应对这种用例，你可以使用 `<ImageBackground>` 组件，它的 props 与 `<Image>` 相同，并可以往其中加入任意子元素，叠加在图片之上。

某些情况下你可能不想使用 `<ImageBackground>`，因为它的实现比较基础。更多细节可参阅 `<ImageBackground>` 的[源码](https://github.com/react/react-native/blob/main/packages/react-native/Libraries/Image/ImageBackground.js)，在需要时自己编写自定义组件。

注意，你必须指定一些宽高样式属性。

## 示例

```tsx
import {ImageBackground, StyleSheet, Text} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const image = {uri: 'https://legacy.reactjs.org/logo-og.png'};

const App = () => (
  <SafeAreaProvider>
    <SafeAreaView style={styles.container} edges={['left', 'right']}>
      <ImageBackground source={image} resizeMode="cover" style={styles.image}>
        <Text style={styles.text}>Inside</Text>
      </ImageBackground>
    </SafeAreaView>
  </SafeAreaProvider>
);

const styles = StyleSheet.create({
  container: {
    flex: 1,
  },
  image: {
    flex: 1,
    justifyContent: 'center',
  },
  text: {
    color: 'white',
    fontSize: 42,
    lineHeight: 84,
    fontWeight: 'bold',
    textAlign: 'center',
    backgroundColor: '#000000c0',
  },
});

export default App;
```

# 参考

## Props

### [Image 的 Props](./image.md#props)

继承 [Image 的 Props](./image.md#props)。

### `imageStyle`

| 类型                                |
| ----------------------------------- |
| [Image Style](./image-style-props.md) |

### `imageRef`

一个 ref 设置器，在挂载时会被赋予内部 `Image` 组件的[元素节点](./element-nodes.md)。

### `style`

| 类型                              |
| --------------------------------- |
| [View Style](./view-style-props.md) |
