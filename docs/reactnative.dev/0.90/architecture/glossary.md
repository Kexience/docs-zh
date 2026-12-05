---
source_url: https://reactnative.dev/architecture/glossary
source_hash: sha256:ff938df5be49393d176d10e8a98311f9e8e09056cbef30f96b2de85583a5e7e6
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 术语表

## Dev Menu

应用内的开发者菜单（在开发构建中可用），提供对各类开发与调试操作的访问。[在文档中了解更多关于 Dev Menu 的内容](../debugging.md)。

## Fabric Renderer

React Native 执行的 React 框架代码与 Web 上的 React 相同。不过，React Native 渲染到的是通用的平台视图（宿主视图），而不是 DOM 节点（可以看作是 Web 的宿主视图）。渲染到宿主视图正是由 Fabric Renderer 实现的。Fabric 让 React 能够与各平台对话并管理其宿主视图实例。Fabric Renderer 存在于 JavaScript 中，面向由 C++ 代码提供的接口。[在这篇博客中进一步了解 React 渲染器。](https://overreacted.io/react-as-a-ui-runtime/#renderers)

## Host platform（宿主平台）

承载 React Native 的平台（例如 Android、iOS、macOS、Windows）。

## Host View Tree（宿主视图树）与 Host View（宿主视图）

宿主平台（例如 Android、iOS）中视图的树形表示。在 Android 上，宿主视图是 `android.view.ViewGroup`、`android.widget.TextView` 等的实例，它们是宿主视图树的构建单元。每个宿主视图的大小与位置基于用 Yoga 计算出的 `LayoutMetrics`，其样式与内容则基于 React 影子树中的信息。

## JavaScript Interfaces (JSI)

一套轻量的 API，用于在 C++ 应用中嵌入 JavaScript 引擎。Fabric 用它来完成 Fabric 的 C++ 核心与 React 之间的通信。

## Java Native Interface (JNI)

一套[编写 Java 原生方法](https://docs.oracle.com/javase/8/docs/technotes/guides/jni/)的 API，用于 Fabric 的 C++ 核心与用 Java 编写的 Android 之间的通信。

## React Component（React 组件）

一个 JavaScript 函数或类，它规定了如何创建 React 元素。[在这篇博客中进一步了解 React 组件与元素。](https://reactjs.org/blog/2015/12/18/react-components-elements-and-instances.html)

## React Composite Components（React 组合组件）

带有 `render` 实现的 React 组件，其渲染结果归约为其他 React 组合组件或 React 宿主组件。

## React Host Components 或 Host Components（React 宿主组件）

视图实现由宿主视图提供的 React 组件（例如 `<View>, <Text>`）。在 Web 上，ReactDOM 的宿主组件就是 `<p>`、`<div>` 这样的组件。

## React Element Tree（React 元素树）与 React Element（React 元素）

*React 元素树*由 React 在 JavaScript 中创建，由若干 React 元素构成。*React 元素*是一个普通的 JavaScript 对象，描述屏幕上应出现什么，包含 props、样式和子元素。React 元素只存在于 JavaScript 中，可以代表 React 组合组件或 React 宿主组件的实例化。[在这篇博客中进一步了解 React 组件与元素。](https://reactjs.org/blog/2015/12/18/react-components-elements-and-instances.html)

## React Native Framework（React Native 框架）

React Native 让开发者可以使用 [React 编程范式](https://react.dev/learn/thinking-in-react)把应用发布到原生目标平台。React Native 团队专注于打造符合原生应用开发最常见用例的**核心 API** 与**功能**。

把原生应用发布到生产环境，通常还需要一整套 React Native 默认不提供的工具与库，但它们对上线仍然至关重要。这类工具的例子包括：支持把应用发布到专门的应用商店，或支持路由与导航机制。

当这些工具和库被汇集起来，构成一个建立在 React Native 之上的连贯框架时，我们把它定义为 **React Native 框架**。

一个开源的 React Native 框架例子是 [Expo](https://expo.dev/)。

## React Shadow Tree（React 影子树）与 React Shadow Node（React 影子节点）

*React 影子树*由 Fabric Renderer 创建，由若干 React 影子节点构成。React 影子节点是一个对象，代表一个待挂载的 React 宿主组件，并包含来自 JavaScript 的 props。它们还包含布局信息（x、y、width、height）。在 Fabric 中，React 影子节点对象存在于 C++ 中。在 Fabric 之前，它们存在于移动端的运行时堆中（例如 Android JVM）。

## Yoga Tree（Yoga 树）与 Yoga Node（Yoga 节点）

*Yoga 树*由 [Yoga](https://www.yogalayout.dev/) 用来为 React 影子树计算布局信息。由于 React Native 使用 Yoga 计算布局，每个 React 影子节点通常会创建一个 *Yoga 节点*。不过这并不是硬性要求。Fabric 也可以创建不使用 Yoga 的 React 影子节点；每个 React Shadow Node 的实现决定如何计算布局。
