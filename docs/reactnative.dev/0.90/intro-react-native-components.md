---
source_url: https://reactnative.dev/docs/intro-react-native-components
source_hash: sha256:e4ea9dfb434033bf03acd2442925bb59b8f931895c304af8d3ddbeb9a376f233
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 核心组件与原生组件

React Native 是一个开源框架，用 [React](https://react.dev/) 和平台自身的原生能力来构建 Android 与 iOS 应用。使用 React Native，你用 JavaScript 访问平台的 API，并通过 React 组件描述界面的外观与行为——组件就是可复用、可嵌套的代码块。下一节你会更深入地了解 React。不过在此之前，先来看看组件在 React Native 中是如何工作的。

## 视图与移动端开发

在 Android 和 iOS 开发中，**视图（view）**是界面的基本构成单元：屏幕上一小块矩形区域，可以用来显示文字、图片，或响应用户输入。应用中最小的视觉元素，比如一行文字或一个按钮，也都是某种视图。有些视图还能包含其他视图。一层套一层，全都是视图！

![Android 与 iOS 应用示意图，展示两者都构建在称为视图的原子元素之上。](https://reactnative.dev/docs/assets/diagram_ios-android-views.svg)
  Android 与 iOS 应用所用众多视图的一小部分示例。

## 原生组件

在 Android 开发中，你用 Kotlin 或 Java 编写视图；在 iOS 开发中，你用 Swift 或 Objective-C。使用 React Native，你可以通过 React 组件用 JavaScript 调用这些视图。运行时，React Native 会为这些组件创建对应的 Android 与 iOS 视图。因为 React Native 组件背后就是 Android 与 iOS 的原生视图，所以 React Native 应用的外观、手感和性能与其他应用别无二致。我们把这类由平台支撑的组件称为**原生组件（Native Components）**。

React Native 自带一组必备的、开箱即用的原生组件，你今天就能动手构建应用。它们就是 React Native 的**核心组件（Core Components）**。

:::caution
这份文档引用了一套旧版 API，需要更新以反映新架构
:::
React Native 还允许你为 [Android](legacy/native-components-android.md) 和 [iOS](legacy/native-components-ios.md) 构建自己的原生组件，以满足应用的独特需求。这类**社区贡献组件**也有繁荣的生态。可以到 [Native Directory](https://reactnative.directory) 看看社区都做了些什么。

## 核心组件

React Native 提供了许多核心组件，从各种控件到活动指示器应有尽有。它们都[记录在 API 章节](./components-and-apis.md)中。你日常打交道最多的会是下面这些核心组件：

| React Native UI 组件 | Android 视图   | iOS 视图         | Web 中的对应物          | 说明                                                                     |
| -------------------- | -------------- | ---------------- | ----------------------- | ------------------------------------------------------------------------ |
| `<View>`             | `<ViewGroup>`  | `<UIView>`       | 不可滚动的 `<div>`      | 支持 flexbox 布局、样式、部分触摸处理与无障碍控制的容器                  |
| `<Text>`             | `<TextView>`   | `<UITextView>`   | `<p>`                   | 显示、设置样式和嵌套文本字符串，甚至能处理触摸事件                       |
| `<Image>`            | `<ImageView>`  | `<UIImageView>`  | `<img>`                 | 显示各种类型的图片                                                       |
| `<ScrollView>`       | `<ScrollView>` | `<UIScrollView>` | `<div>`                 | 通用滚动容器，可以包含多个组件和视图                                     |
| `<TextInput>`        | `<EditText>`   | `<UITextField>`  | `<input type="text">`   | 让用户输入文本                                                           |

下一节，你会开始组合这些核心组件，并了解 React 是如何工作的。现在就先在这里玩一玩吧！

```tsx
import {View, Text, Image, ScrollView, TextInput} from 'react-native';

const App = () => {
  return (
    <ScrollView>
      <Text>Some text</Text>
      <View>
        <Text>Some more text</Text>
        <Image
          source={{
            uri: 'https://reactnative.dev/docs/assets/p_cat2.png',
          }}
          style={{width: 200, height: 200}}
        />
      </View>
      <TextInput
        style={{
          height: 40,
          borderColor: 'gray',
          borderWidth: 1,
        }}
        defaultValue="You can type in me"
      />
    </ScrollView>
  );
};

export default App;
```

由于 React Native 与 React 组件的 API 结构一致，上手前你需要理解 React 组件的 API。[下一节](./intro-react.md)是对该主题的快速入门或复习。不过，如果你已经熟悉 React，完全可以[跳到后面](./handling-text-input.md)。

![展示 React Native 的示意图](https://reactnative.dev/docs/assets/diagram_react-native-components.svg)
