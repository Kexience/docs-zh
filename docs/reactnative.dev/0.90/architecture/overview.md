---
source_url: https://reactnative.dev/architecture/overview
source_hash: sha256:33cc78fcfc39fa062663c94e46c0ff2f0bfed04fcd32fcaebc9d290240bfb487
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 架构总览

:::info
欢迎阅读架构总览！如果你是刚开始使用 React Native，请先看[指南](../getting-started.md)一章。继续阅读，了解 React Native 内部是如何工作的！

这一章仍在完善中，将来会补充更多内容。请记得之后回来看看有没有新内容。
:::

架构总览旨在分享 React Native 内部工作原理的概念性介绍。目标读者包括库作者和核心贡献者。如果你是应用开发者，熟悉这些材料并不是有效使用 React Native 的前提。不过你仍能从中受益，因为它会让你深入了解 React Native 在底层是怎么运转的。欢迎在[工作组内的讨论](https://github.com/reactwg/react-native-new-architecture/discussions/9)中分享你对本章的反馈。

## 目录

- [关于新架构](./landing-page.md)
- 渲染
  - [Fabric](./fabric-renderer.md)
  - [渲染、提交与挂载](./render-pipeline.md)
  - [跨平台实现](./xplat-implementation.md)
  - [视图扁平化](./view-flattening.md)
  - [线程模型](./threading-model.md)
- 构建工具
  - [捆绑版 Hermes](./bundled-hermes.md)
- [术语表](./glossary.md)
