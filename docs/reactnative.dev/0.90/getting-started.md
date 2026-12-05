---
source_url: https://reactnative.dev/docs/getting-started
source_hash: sha256:78bae96eb09a3845e598cfc570d25a09267f7dd4cbe91bdb9cf039e9236b7245
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 简介

欢迎来到 React Native 之旅的起点！如果你要找的是入门安装说明，它们已经搬到[独立的章节](./environment-setup.md)了。请继续阅读，了解这份文档、原生组件（Native Components）、React 以及更多内容。

![ ](https://reactnative.dev/docs/assets/p_android-ios-devices.svg)

使用 React Native 的人群非常多样：既有资深的 iOS 开发者，也有刚接触 React 的初学者，还有职业生涯中第一次学习编程的人。这份文档面向所有学习者，无论你的经验水平或背景如何。

## 如何使用这份文档

你可以从这里开始，像读书一样线性地把文档读完；也可以只挑选自己需要的章节。已经熟悉 React？那就可以跳过[那一章](./intro-react.md)——或者读一遍做个轻松的热身。

## 前置知识

要使用 React Native，你需要理解 JavaScript 的基础知识。如果你是 JavaScript 新手，或者需要复习，可以在 Mozilla Developer Network 上[深入学起](https://developer.mozilla.org/en-US/docs/Web/JavaScript)或[重新过一遍](https://developer.mozilla.org/en-US/docs/Web/JavaScript/A_re-introduction_to_JavaScript)。

:::info
我们尽力不预设你对 React、Android 或 iOS 开发有任何了解，但这些对有志向的 React Native 开发者来说是很有价值的学习主题。在合适的地方，我们给出了更深入的资源和文章链接。
:::

## 交互式示例

这一章让你可以在浏览器里直接用上交互式示例，马上动手：

```tsx
import {Text, View} from 'react-native';

const YourApp = () => {
  return (
    <View
      style={{
        flex: 1,
        justifyContent: 'center',
        alignItems: 'center',
      }}>
      <Text>Try editing me! 🎉</Text>
    </View>
  );
};

export default YourApp;
```

上面就是一个 Snack Player。它是 Expo 做的一个顺手的工具，用来嵌入并运行 React Native 项目，展示它们在 Android 和 iOS 等平台上的渲染效果。代码是实时、可编辑的，你可以直接在浏览器里玩一玩。不妨把上面那句 "Try editing me!" 改成 "Hello, world!" 试试。

:::tip
另外，如果你希望搭建本地开发环境，[可以按照我们的指南在本机配置环境](./set-up-your-environment.md)，把示例代码粘贴到项目里运行。（如果你是 Web 开发者，也许已经为移动浏览器测试准备好本地环境了！）
:::

## 开发者说明

学习 React Native 的人来自各种不同的开发背景。你可能对从 Web 到 Android 再到 iOS 等一系列技术都有经验。我们尽量为各种背景的开发者写文档。有时我们会针对特定平台给出说明，就像这样：

#### Android

:::info
Android 开发者可能对下面这个概念比较熟悉。
:::

#### iOS

:::info
iOS 开发者可能对下面这个概念比较熟悉。
:::

#### Web

:::info
Web 开发者可能对下面这个概念比较熟悉。
:::

## 排版约定

菜单路径用粗体书写，并用尖括号表示子菜单的层级。例如：**Android Studio > Preferences**

现在你了解了这份指南的组织方式，接下来该认识 React Native 的基石了：[原生组件](./intro-react-native-components.md)。
