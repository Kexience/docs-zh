---
source_url: https://reactnative.dev/architecture/threading-model
source_hash: sha256:1c67c26f4a3276be76af86ef24a8923ba111ade10f857310a57e2775966997df
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 线程模型

:::caution

本文档介绍的是[新架构](./fabric-renderer.md)，它正在逐步推行中。

:::

#### React Native 渲染器把[渲染流水线](./render-pipeline.md)的工作分摊到多个线程上执行。

这里我们定义线程模型，并举一些例子来说明渲染流水线对线程的使用。

React Native 渲染器被设计为线程安全的。在较高层面上，线程安全是通过在框架内部使用不可变数据结构来保证的（由 C++ 的“const 正确性”特性强制保证）。这意味着 React 中的每次更新都会在渲染器中创建或克隆新对象，而不是就地修改数据结构。这让框架能够向 React 暴露线程安全且同步的 API。

渲染器使用两个不同的线程：

- **UI 线程**（常被称为主线程）：唯一可以操作宿主视图的线程。
- **JavaScript 线程**：React 的渲染阶段以及布局都在这里执行。

我们来逐一看看每个阶段支持的执行场景：

![线程模型符号](https://reactnative.dev/docs/assets/Architecture/threading-model/symbols.png)

## 渲染场景

### 在 JS 线程中渲染

这是最常见的情况，渲染流水线的大部分工作都发生在 JavaScript 线程上。

![线程模型用例一](https://reactnative.dev/docs/assets/Architecture/threading-model/case-1.jpg)

### 在 UI 线程中渲染

当 UI 线程上有高优先级事件时，渲染器能够在 UI 线程上同步执行整条渲染流水线。

![线程模型用例二](https://reactnative.dev/docs/assets/Architecture/threading-model/case-2.jpg)

### 默认事件或连续事件中断

这个场景展示了 UI 线程上的低优先级事件如何中断渲染阶段。React 和 React Native 渲染器能够中断渲染阶段，并把它的状态与在 UI 线程上执行的低优先级事件合并。这种情况下，渲染过程会在 JS 线程中继续执行。

![线程模型用例三](https://reactnative.dev/docs/assets/Architecture/threading-model/case-3.jpg)

### 离散事件中断

渲染阶段是可被中断的。这个场景展示了 UI 线程上的高优先级事件如何中断渲染阶段。React 和渲染器能够中断渲染阶段，并把它的状态与已在 UI 线程上执行的高优先级事件合并。渲染阶段会在 UI 线程上同步执行。

![线程模型用例四](https://reactnative.dev/docs/assets/Architecture/threading-model/case-4.jpg)

### C++ 状态更新

由 UI 线程发起更新，并跳过渲染阶段。更多细节见 [React Native 渲染器状态更新](./render-pipeline.md#react-native-renderer-state-updates)。

![线程模型用例六](https://reactnative.dev/docs/assets/Architecture/threading-model/case-6.jpg)
