---
source_url: https://reactnative.dev/docs/legacy/native-modules-intro
source_hash: sha256:c67ae68b7406b6bdfb45d8edf7e3a0af691678bf27ee9578c70917de5716417b
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 原生模块简介

:::info
原生模块和原生组件是旧架构使用的稳定技术。
当新架构稳定后，它们将被弃用。新架构使用 [Turbo 原生模块](https://github.com/reactwg/react-native-new-architecture/blob/main/docs/turbo-modules.md) 和 [Fabric 原生组件](https://github.com/reactwg/react-native-new-architecture/blob/main/docs/fabric-native-components.md) 来达到类似的效果。
:::

有时 React Native 应用需要访问 JavaScript 中默认不可用的原生平台 API，例如访问 Apple Pay 或 Google Pay 的原生 API。也许你希望复用一些已有的 Objective-C、Swift、Java 或 C++ 库，而不必在 JavaScript 中重新实现它们，或者为图像处理之类的场景编写一些高性能的多线程代码。

NativeModule 系统把 Java/Objective-C/C++（原生）类的实例作为 JS 对象暴露给 JavaScript（JS），从而让你能在 JS 中执行任意原生代码。虽然我们并不期望这个特性成为常规开发流程的一部分，但它的存在至关重要。如果 React Native 没有导出你的 JS 应用需要的某个原生 API，你应该能够自己把它导出来！

## 原生模块的设置

为你的 React Native 应用编写原生模块有几种不同方式：

1. 创建一个可以在你的 React Native 应用中导入的本地库。阅读[创建本地库](./local-library-setup.md)指南了解更多。
2. 直接在你的 React Native 应用的 iOS/Android 项目中编写
3. 作为一个 NPM 包，可以被你或其他 React Native 应用作为依赖安装。

本指南首先会带你直接在 React Native 应用中实现一个原生模块。不过你在下面指南中构建的原生模块可以作为 NPM 包分发。如果你有兴趣这样做，请查看[把原生模块设置为 NPM 包](./native-modules-setup.md)指南。

## 开始上手

在接下来的章节中，我们会带你了解如何直接在 React Native 应用中构建一个原生模块。作为前提条件，你需要有一个可以操作的 React Native 应用。如果你还没有，可以按照[这里的步骤](../getting-started.md)设置一个 React Native 应用。

设想你想在 React Native 应用中从 JavaScript 访问 iOS/Android 原生日历 API，以便创建日历事件。React Native 没有暴露用于与原生日历库通信的 JavaScript API。不过，通过原生模块，你可以编写与原生日历 API 通信的原生代码。然后你就可以在 React Native 应用中通过 JavaScript 调用那段原生代码。

在接下来的章节中，你将分别为 [Android](./native-modules-android.md) 和 [iOS](./native-modules-ios.md) 创建这样一个 Calendar 原生模块。
