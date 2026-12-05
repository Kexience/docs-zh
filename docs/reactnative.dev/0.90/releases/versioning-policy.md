---
source_url: https://reactnative.dev/releases/versioning-policy
source_hash: sha256:2daa3b73e545584e7c5efde21b3774b9b9d4be9b6be55764ff6861cf48b283bf
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 版本策略

本页说明我们针对 `react-native` 以及 `@react-native` 作用域下各个包的版本策略。

`stable` 通道遵循下面描述的 0.x.y 发布策略，每个版本都会经过彻底测试——既有手动测试也有自动测试——以确保质量不倒退。我们还发布一个 `nightly` 通道，以鼓励大家对实验性特性提供早期反馈。

## 稳定版本

React Native 以固定节奏发布稳定版本。

我们遵循 0.x.y 版本号规范：

- 破坏性变更会在新的次要版本中发布，即递增 x 号（例如：0.78.0 → 0.79.0）。
- 新特性和 API 也会在新的次要版本中发布，即递增 x 号（例如：0.78.0 → 0.79.0）。
- 关键 bug 修复会在新的补丁版本中发布，即递增 y 号（例如：0.78.1 → 0.78.2）。

稳定版会定期发布，最新版本在 NPM 上标记为 `latest`。

同一组次要版本号下的一系列发布称为**次要系列（minor series）**（例如 0.76.x 是 0.76.0、0.76.1、0.76.2 等的次要系列）。

关于我们的**稳定性承诺**，可以在[发布总览](./overview.md#commitment-to-stability)中了解更多。

### 破坏性变更

破坏性变更对每个人来说都是麻烦，我们正努力把它们压到最低限度。每个稳定版中所带的所有破坏性变更都会在下面这些地方被突出标注：

- [React Native 变更日志](https://github.com/react/react-native/blob/main/CHANGELOG.md)中的 _Breaking_ 与 _Removed_ 部分
- 每篇发布博客中的 _Breaking Changes_ 部分

对于每一项破坏性变更，我们都致力于解释其背后的理由，在可能的情况下提供一个替代 API，并尽量减少对最终用户的影响。

### 什么算破坏性变更？

我们认为以下变更对 React Native 而言是破坏性变更：

- 不兼容的 API 变更（即某个 API 被修改或移除，导致你的代码因此无法编译/运行）。例如：
  - 任何 JS/Java/Kotlin/Obj-c/C++ API 的变更，会导致你的代码为了编译必须做出改动。
  - `@react-native/codegen` 内部不向后兼容的变更。
- 重大的行为/运行时变更。例如：
  - 某个 prop 的布局逻辑被大幅改变。
- 开发体验的重大变更。例如：
  - 某个调试功能被完全移除。
- 任何传递依赖的大版本升级。例如：
  - React 从 18.x 升到 19.x
  - Android 的 Target SDK 从 34 升到 35
- 任何受支持平台最低版本的提高。例如：
  - Android 的最低 SDK 从 21 升到 23
  - 最低 iOS 版本提高到 15.1。

以下变更我们**不**视为破坏性变更：

- 修改以 `unstable_` 前缀开头的 API：这些 API 暴露的是实验性功能，我们对它们的最终形态还没有把握。通过用 `unstable_` 前缀发布，我们可以更快迭代，并更快达到稳定 API。
- 私有或内部 API 的变更：这些 API 通常带有 `internal_`、`private_` 前缀，或者位于 `internal/` 或 `private/` 文件夹/包内。虽然其中一些 API 由于工具限制可能具有公开可见性，但我们不把它们视为公共 API 的一部分，因此会不经事先通知就修改它们。
  - 同样的，如果你访问 `__SECRET_INTERNALS_DO_NOT_USE_OR_YOU_WILL_BE_FIRED` 或 `__reactInternalInstance$uk43rzhitjg` 这样的内部属性名，没有任何保证，风险自负。
  - 标注了 `@FrameworkAPI` 的类同样视为内部。
- 工具/开发 API 的变更：React Native 的一些公共 API 是留给框架和其他工具集成用的。例如某些 Metro API 或 React Native DevTools API 只应被其他框架或工具使用。这些 API 的变更会与受影响的工具直接讨论，不视为破坏性变更（我们也不会在发布博客中广泛宣传）。
- 开发期警告：由于警告不影响运行时行为，我们可能在任何版本之间新增警告或修改现有警告。

如果我们预计某项变更会在社区中造成广泛问题，我们仍会尽力为生态提供一个渐进迁移路径。

### 弃用周期

随着我们持续开发和演进 React Native，我们会编写新的 API，有时也需要弃用现有的 API。这些 API 会经历一个弃用周期。

一个 API 一旦被弃用，它在**后续**的稳定版本中**仍然**可用。

例如：如果某个 API 在 React Native 0.76.x 中被弃用，它在 0.77.x 中仍然可用，且不会早于 React Native 0.78.x 被移除。

有时如果我们觉得生态需要更多时间迁移，会决定把某个已弃用的 API 保留更久。对于这类 API，我们通常会提供警告来帮助用户迁移。
