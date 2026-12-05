---
source_url: https://reactnative.dev/architecture/fabric-renderer
source_hash: sha256:e2d8be560911637627337726aecaa860f5974958a28786a39f05b3c6be9a8b7c
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# Fabric

Fabric 是 React Native 新的渲染系统，是旧渲染系统在概念上的演进。其核心原则是把更多渲染逻辑统一到 C++ 中、改善与[宿主平台](https://reactnative.dev/architecture/architecture-glossary#host-platform)的互操作性，并为 React Native 解锁新能力。开发始于 2018 年，到 2021 年，Facebook 应用中的 React Native 已由新渲染器支撑。

本文档概述[新渲染器](https://reactnative.dev/architecture/architecture-glossary#fabric-renderer)及其概念。它不涉及平台特有细节，也不包含代码片段或指针。文档覆盖关键概念、动机、收益，以及不同场景下渲染流水线的概要。

## 新渲染器的动机与收益

渲染架构的诞生是为了解锁旧架构无法实现的更好用户体验。一些例子包括：

- 借助[宿主视图](https://reactnative.dev/architecture/architecture-glossary#host-view-tree-and-host-view)与 React 视图之间更好的互操作性，渲染器能够同步地测量和渲染 React 界面。在旧架构中，React Native 的布局是异步的，把 React Native 渲染的视图嵌入*宿主视图*时会导致布局“跳动”问题。
- 借助对多优先级和同步事件的支持，渲染器可以给某些用户交互更高的优先级，确保它们被及时处理。
- [与 React Suspense 集成](https://reactjs.org/blog/2019/11/06/building-great-user-experiences-with-concurrent-mode-and-suspense.html)，让 React 应用中的数据获取设计更直观。
- 在 React Native 上启用 React 的[并发特性](https://github.com/reactwg/react-18/discussions/4)。
- 更容易为 React Native 实现服务端渲染。

新架构在代码质量、性能和可扩展性方面同样带来收益：

- **类型安全：** 通过代码生成保证 JS 与[宿主平台](https://reactnative.dev/architecture/architecture-glossary#host-platform)之间的类型安全。代码生成以 JavaScript 组件声明为唯一事实来源，生成用于承载 props 的 C++ 结构体。JavaScript 与宿主组件 props 之间的不匹配会触发构建错误。
- **共享 C++ 核心：** 渲染器用 C++ 实现，核心在各平台间共享。这提升了整体一致性，也让 React Native 更容易被新平台采用。
- **更好的宿主平台互操作性：** 同步且线程安全的布局计算改善了把宿主组件嵌入 React Native 时的用户体验，这意味着与要求同步 API 的宿主平台框架集成更容易。
- **性能提升：** 借助渲染系统的跨平台新实现，每个平台都能从原本可能因某个平台限制而做的性能优化中受益。例如，视图扁平化最初是 Android 的性能方案，如今在 Android 和 iOS 上默认都提供。
- **一致性：** 新的渲染系统是跨平台的，更容易在不同平台间保持一致。
- **更快的启动：** 宿主组件默认惰性初始化。
- **减少 JS 与宿主平台之间的数据序列化：** React 过去以序列化 JSON 的形式在 JavaScript 与*宿主平台*之间传输数据。新渲染器通过使用 [JavaScript 接口（JSI）](https://reactnative.dev/architecture/architecture-glossary#javascript-interfaces-jsi)直接访问 JavaScript 值，改进了数据传输。
