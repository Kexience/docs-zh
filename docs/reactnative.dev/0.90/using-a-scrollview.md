---
source_url: https://reactnative.dev/docs/using-a-scrollview
source_hash: sha256:9fca5747d736318090a0fc84a509785127920a94ba5cbfd7ee66286ac2ac3f9d
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 使用 ScrollView

[ScrollView](./scrollview.md) 是一个通用滚动容器，可以包含多个组件和视图。可滚动的条目可以各不相同，你也可以（通过设置 `horizontal` 属性）同时横向和纵向滚动。

下面的示例创建了一个纵向的 `ScrollView`，把图片和文字混排在一起。

```tsx
import {Image, ScrollView, Text} from 'react-native';

const logo = {
  uri: 'https://reactnative.dev/img/tiny_logo.png',
  width: 64,
  height: 64,
};

const App = () => (
  <ScrollView>
    <Text style={{fontSize: 96}}>Scroll me plz</Text>
    <Image source={logo} />
    <Image source={logo} />
    <Image source={logo} />
    <Image source={logo} />
    <Image source={logo} />
    <Text style={{fontSize: 96}}>If you like</Text>
    <Image source={logo} />
    <Image source={logo} />
    <Image source={logo} />
    <Image source={logo} />
    <Image source={logo} />
    <Text style={{fontSize: 96}}>Scrolling down</Text>
    <Image source={logo} />
    <Image source={logo} />
    <Image source={logo} />
    <Image source={logo} />
    <Image source={logo} />
    <Text style={{fontSize: 96}}>What's the best</Text>
    <Image source={logo} />
    <Image source={logo} />
    <Image source={logo} />
    <Image source={logo} />
    <Image source={logo} />
    <Text style={{fontSize: 96}}>Framework around?</Text>
    <Image source={logo} />
    <Image source={logo} />
    <Image source={logo} />
    <Image source={logo} />
    <Image source={logo} />
    <Text style={{fontSize: 80}}>React Native</Text>
  </ScrollView>
);

export default App;
```

通过 `pagingEnabled` 属性，可以配置 ScrollView 以支持用滑动手势在多个视图间分页。在 Android 上，也可以用 [ViewPager](https://github.com/react-native-community/react-native-viewpager) 组件实现横向滑动切换视图。

在 iOS 上，只包含一个子项（item）的 ScrollView 可以用来让用户缩放内容。设置好 `maximumZoomScale` 和 `minimumZoomScale` 属性后，用户就能用捏合、张开的缩放手势来放大和缩小。

ScrollView 最适合用来展示数量不多、尺寸有限的少量内容。`ScrollView` 的所有元素和视图都会渲染，即使当前并未显示在屏幕上。如果你有一长串无法一屏放下的大量条目，就该改用 `FlatList`。所以接下来我们[了解列表视图](./using-a-listview.md)。
