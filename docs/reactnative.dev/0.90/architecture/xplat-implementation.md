---
source_url: https://reactnative.dev/architecture/xplat-implementation
source_hash: sha256:b14d7f83cefa6147bef30cd20e3c4f9759178e1e71ffb995eba21099f985d6b6
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 跨平台实现

:::caution

本文档介绍的是[新架构](./fabric-renderer.md)，它正在逐步推行中。

:::

#### React Native 渲染器使用一套核心渲染实现，在各平台之间共享

在 React Native 之前的渲染系统中，**[React 影子树](https://reactnative.dev/architecture/architecture-glossary#react-shadow-tree-and-react-shadow-node)**、布局逻辑和**[视图扁平化](./view-flattening.md)**算法都是为每个平台各实现一次。现在的渲染器在设计上就是一个跨平台方案，共享一套 C++ 核心实现。

React Native 团队打算把动画系统也纳入渲染系统，并把 React Native 渲染系统扩展到 Windows 等新平台，以及游戏主机、电视等操作系统。

把核心渲染系统建立在 C++ 之上带来了若干优势。单一实现降低了开发和维护成本。它提升了创建 React 影子树和布局计算的性能，因为在 Android 上渲染器与 [Yoga](https://reactnative.dev/architecture/architecture-glossary#yoga-tree-and-yoga-node) 集成的开销被降到了最低（即 Yoga 不再需要 [JNI](https://reactnative.dev/architecture/architecture-glossary#java-native-interface-jni)）。最后，每个 React 影子节点在 C++ 中占用的内存，比从 Kotlin 或 Swift 分配时更小。

团队还利用了 C++ 中强制不可变的特性，以确保共享但未受保护的资源不会出现并发访问相关的问题。

需要认识到的重要一点是：Android 上的渲染器用例仍会在两个主要场景中承担 [JNI](https://reactnative.dev/architecture/architecture-glossary#java-native-interface-jni) 的开销：

- 复杂视图（例如 `Text`、`TextInput` 等）的布局计算需要通过 JNI 传递 props。
- 挂载阶段需要通过 JNI 发送变更操作。

团队正在探索用基于 `ByteBuffer` 的新机制替换 `ReadableMap` 来序列化数据，以降低 JNI 开销。我们的目标是把 JNI 开销降低 35–50%。

渲染器提供两个方向的 C++ API：

- **(i)** 与 React 通信
- **(ii)** 与宿主平台通信

对于 **(i)**，React 与渲染器通信，以**渲染**一棵 React 树，并“监听”**事件**（例如 `onLayout`、`onKeyPress`、触摸等）。

对于 **(ii)**，React Native 渲染器与宿主平台通信，把宿主视图挂载到屏幕上（创建、插入、更新或删除宿主视图），并监听用户在宿主平台上产生的**事件**。

![跨平台实现示意图](https://reactnative.dev/docs/assets/Architecture/xplat-implementation/xplat-implementation-diagram.png)
