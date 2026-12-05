---
source_url: https://reactnative.dev/docs/legacy/native-modules-setup
source_hash: sha256:66923100fecf104d763ce857bb207ec5cb26f129be4c3f356c6bf0190815d0e3
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 原生模块 NPM 包配置

:::info
原生模块和原生组件是旧架构所使用的稳定技术。
当新架构稳定后，它们将被弃用。新架构使用 [Turbo 原生模块](https://github.com/reactwg/react-native-new-architecture/blob/main/docs/turbo-modules.md) 和 [Fabric 原生组件](https://github.com/reactwg/react-native-new-architecture/blob/main/docs/fabric-native-components.md) 来达到类似的效果。
:::

原生模块通常以 npm 包的形式分发，只是除了常规的 JavaScript 之外，它们还会按平台包含一些原生代码。要更多地了解 npm 包，你也许会发现[这份指南](https://docs.npmjs.com/packages-and-modules/contributing-packages-to-the-registry)很有用。

为了搭建原生模块的基础项目结构，我们将使用一个名为 [create-react-native-library](https://callstack.github.io/react-native-builder-bob/create) 的社区工具。你可以继续深入研究该库的工作原理，但对我们来说，只需执行这个基础脚本：

```shell
npx create-react-native-library@latest react-native-awesome-module
```

其中 `react-native-awesome-module` 是你想为新模块使用的名称。完成之后，进入 `react-native-awesome-module` 文件夹并运行以下命令来引导示例项目：

```shell
yarn
```

引导完成后，你就可以通过执行以下命令之一来启动示例应用：

```shell
# Android app
yarn example android
# iOS app
yarn example ios
```

完成上述所有步骤后，你就可以继续阅读 [Android 原生模块](./native-modules-android.md)或 [iOS 原生模块](./native-modules-ios.md)指南来添加一些代码了。
