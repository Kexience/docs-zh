---
source_url: https://reactnative.dev/docs/the-new-architecture/what-is-codegen
source_hash: sha256:dfef786b74d002e98d8bc209c31ef5b147daae911701222725f1478ec27cbfa0
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 什么是 Codegen？

**Codegen** 是一个用来免去大量重复代码编写的工具。使用 Codegen **并非强制**：你完全可以手写所有生成出来的代码。不过 Codegen 会生成脚手架代码，能帮你省下大量时间。

每次构建 iOS 或 Android 应用时，React Native 都会自动调用 Codegen。有时你会希望手动运行 Codegen 脚本，弄清到底生成了哪些类型和文件：在开发 [Turbo 原生模块](../turbo-native-modules-introduction.md)和 Fabric 原生组件时，这是很常见的场景。

## Codegen 如何工作

**Codegen** 是一个与 React Native 应用紧密耦合的流程。Codegen 脚本位于 `react-native` NPM 包内，应用在构建时调用这些脚本。

Codegen 会扫描你项目中的文件夹，从你在 `package.json` 中指定的目录开始，查找某些特定的 JS 文件，这些文件包含自定义模块和组件的规格（spec）。规格文件是用带类型的方言编写的 JS 文件：React Native 目前支持 Flow 和 TypeScript。

每当 Codegen 找到一个规格文件，它就会生成与之对应的样板代码。Codegen 会生成一些 C++ 胶水代码，然后生成平台特定的代码——Android 用 Java，iOS 用 Objective-C++。
