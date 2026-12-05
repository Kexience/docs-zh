---
source_url: https://reactnative.dev/docs/native-platform
source_hash: sha256:bb8e224b75431ccc9f55739630a847c22a52afa3a9034f31ee3fbd99709801ae
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 原生平台

你的应用可能需要访问 React Native 或社区维护的数百个[第三方库](https://reactnative.directory/)没有直接提供的平台特性。也许你想从 JavaScript 运行时中复用一些已有的 Objective-C、Swift、Java、Kotlin 或 C++ 代码。无论出于什么原因，React Native 都提供了一套强大的 API，把你的原生代码与 JavaScript 应用代码连接起来。

本指南介绍：

- **原生模块（Native Modules）：** 没有面向用户的用户界面（UI）的原生库。例如持久化存储、通知、网络事件。用户可以通过 JavaScript 函数和对象访问它们。
- **原生组件（Native Component）：** 原生平台的视图、控件和控制器，你的应用 JavaScript 代码可以通过 React 组件使用它们。

:::note
你以前可能熟悉：

- [旧版原生模块](legacy/native-modules-intro.md)；
- [旧版原生组件](legacy/native-components-android.md)；

这些是我们已弃用的原生模块与组件 API。借助互操作层，你仍然可以在新架构中使用其中许多旧版库。你可以考虑：

- 改用替代库，
- 升级到对新架构提供一等支持的较新库版本，或
- 自己把这些库移植为 Turbo 原生模块或 Fabric 原生组件。

:::

1. 原生模块
   - [Android 与 iOS](https://reactnative.dev/docs/turbo-native-modules)
   - [使用 C++ 的跨平台方案](the-new-architecture/pure-cxx-modules.md)
   - [进阶：自定义 C++ 类型](the-new-architecture/custom-cxx-types.md)
2. Fabric 原生组件
   - [Android 与 iOS](https://reactnative.dev/docs/fabric-native-components)
