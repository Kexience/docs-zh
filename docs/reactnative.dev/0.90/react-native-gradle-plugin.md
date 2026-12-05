---
source_url: https://reactnative.dev/docs/react-native-gradle-plugin
source_hash: sha256:0ea7371dd8e461aab391a2b60a5ce433cf4e63071f0cba37d1cc6e19699aa175
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# React Native Gradle Plugin

本指南介绍在为 Android 构建 React Native 应用时，如何配置 **React Native Gradle Plugin**（通常简称 RNGP）。

## 使用该插件

React Native Gradle Plugin 作为独立的 NPM 包分发，会随 `react-native` 自动安装。

对于用 `npx react-native init` 创建的新项目，该插件**已经配置好了**。如果你用该命令创建了应用，就不需要执行任何额外步骤来安装它。

如果你要把 React Native 集成到既有项目中，请参考[对应页面](https://reactnative.dev/docs/next/integration-with-existing-apps#configuring-gradle)：其中包含关于如何安装该插件的具体说明。

## 配置该插件

默认情况下，插件会以合理的默认值**开箱即用**。你应当只在你需要时参考本指南来自定义行为。

要配置该插件，你可以修改 `android/app/build.gradle` 中的 `react` 块：

```groovy
apply plugin: "com.facebook.react"

/**
 * This is the configuration block to customize your React Native Android app.
 * By default you don't need to apply any configuration, just uncomment the lines you need.
 */
react {
  // Custom configuration goes here.
}
```

每个配置项的说明如下：

### `root`

这是你的 React Native 项目的根文件夹，也就是 `package.json` 文件所在的位置。默认是 `..`。你可以这样自定义：

```groovy
root = file("../")
```

### `reactNativeDir`

这是 `react-native` 包所在的文件夹。默认是 `../node_modules/react-native`。
如果你在 monorepo 中，或使用不同的包管理器，你可以根据你的设置调整 `reactNativeDir`。

你可以这样自定义：

```groovy
reactNativeDir = file("../node_modules/react-native")
```

### `codegenDir`

这是 `react-native-codegen` 包所在的文件夹。默认是 `../node_modules/react-native-codegen`。
如果你在 monorepo 中，或使用不同的包管理器，你可以根据你的设置调整 `codegenDir`。

你可以这样自定义：

```groovy
codegenDir = file("../node_modules/@react-native/codegen")
```

### `cliFile`

这是 React Native CLI 的入口文件。默认是 `../node_modules/react-native/cli.js`。
需要该入口文件，是因为插件需要调用 CLI 来打包并创建你的应用。

如果你在 monorepo 中，或使用不同的包管理器，你可以根据你的设置调整 `cliFile`。
你可以这样自定义：

```groovy
cliFile = file("../node_modules/react-native/cli.js")
```

### `debuggableVariants`

这是可调试变体的列表（关于变体的更多背景见[使用变体](#using-flavors--build-variants)）。

默认情况下，插件只把 `debug` 视为 `debuggableVariants`，而 `release` 不算在内。如果你有其他
变体（例如 `staging`、`lite` 等），你需要相应地调整。

被列为 `debuggableVariants` 的变体不会附带随包发布的 bundle，因此你需要运行 Metro 才能运行它们。

你可以这样自定义：

```groovy
debuggableVariants = ["liteDebug", "prodDebug"]
```

### `nodeExecutableAndArgs`

这是所有脚本都应调用的 node 命令及参数列表。默认是 `[node]`，但可以自定义以添加额外的标志，如下所示：

```groovy
nodeExecutableAndArgs = ["node"]
```

### `bundleCommand`

这是为你的应用创建 bundle 时要调用的 `bundle` 命令的名称。如果你使用 [RAM Bundles](https://reactnative.dev/docs/0.74/ram-bundles-inline-requires)，这会很有用。默认是 `bundle`，但可以自定义以添加额外的标志，如下所示：

```groovy
bundleCommand = "ram-bundle"
```

### `bundleConfig`

这是配置文件路径，如果提供，它会被传给 `bundle --config <file>`。默认是空（不会提供配置文件）。关于打包配置文件的更多信息见 [CLI 文档](https://github.com/react-native-community/cli/blob/main/docs/commands.md#bundle)。可以这样自定义：

```groovy
bundleConfig = file(../rn-cli.config.js)
```

### `bundleAssetName`

这是应生成的 bundle 文件的名称。默认是 `index.android.bundle`。可以这样自定义：

```groovy
bundleAssetName = "MyApplication.android.bundle"
```

### `entryFile`

用于生成 bundle 的入口文件。默认会查找 `index.android.js` 或 `index.js`。可以这样自定义：

```groovy
entryFile = file("../js/MyApplication.android.js")
```

### `extraPackagerArgs`

会被传给 `bundle` 命令的额外标志列表。可用的标志列表见 [CLI 文档](https://github.com/react-native-community/cli/blob/main/docs/commands.md#bundle)。默认是空。可以这样自定义：

```groovy
extraPackagerArgs = []
```

### `hermesCommand`

`hermesc` 命令（Hermes 编译器）的路径。React Native 自带一个随附的 Hermes 编译器版本，所以你通常不需要自定义这一项。插件默认会为你的系统使用正确的编译器。

### `hermesFlags`

传给 `hermesc` 的标志列表。默认是 `["-O", "-output-source-map"]`。你可以这样自定义

```groovy
hermesFlags = ["-O", "-output-source-map"]
```

### `enableBundleCompression`

Bundle Asset 在打包进 `.apk` 时是否应被压缩。

对 `.bundle` 禁用压缩可以让它直接内存映射到 RAM，从而缩短启动时间——代价是应用在磁盘上的体积更大。请注意，`.apk` 的下载体积基本不受影响，因为 `.apk` 文件在下载前会被压缩

默认情况下这是禁用的，除非你确实很在意应用的磁盘空间，否则不应启用它。

## 使用风味（Flavors）与构建变体

在构建 Android 应用时，你可能想使用[自定义风味](https://developer.android.com/studio/build/build-variants#product-flavors)，以便从同一个项目生成不同版本的应用。

请参考[Android 官方指南](https://developer.android.com/studio/build/build-variants)来配置自定义构建类型（例如 `staging`）或自定义风味（例如 `full`、`lite` 等）。
默认情况下，新应用会以两种构建类型（`debug` 和 `release`）创建，且没有自定义风味。

所有构建类型与所有风味的组合会生成一组**构建变体**。例如，对于 `debug`/`staging`/`release` 三种构建类型和 `full`/`lite` 两种风味，你会有 6 个构建变体：`fullDebug`、`fullStaging`、`fullRelease` 等等。

如果你使用了 `debug` 和 `release` 之外的自定义变体，你需要通过 [`debuggableVariants`](#debuggablevariants) 配置告知 React Native Gradle Plugin 你的哪些变体是**可调试的**，如下所示：

```diff
apply plugin: "com.facebook.react"

react {
+ debuggableVariants = ["fullStaging", "fullDebug"]
}
```

这是必要的，因为插件会跳过所有 `debuggableVariants` 的 JS 打包：你需要运行 Metro 才能运行它们。例如，如果你把 `fullStaging` 列在 `debuggableVariants` 中，你就无法把它发布到商店，因为它缺少 bundle。

## 该插件在底层做了什么？

React Native Gradle Plugin 负责配置你的应用构建，以便把 React Native 应用发布到生产环境。
该插件也被用在第三方库内部，用于运行新架构所用的 [Codegen](https://github.com/reactwg/react-native-new-architecture/blob/main/docs/codegen.md)。

下面是该插件职责的概要：

- 为每个不可调试的变体添加一个 `createBundle<Variant>JsAndAssets` 任务，负责调用 `bundle`、`hermesc` 和 `compose-source-map` 命令。
- 设置正确版本的 `com.facebook.react:react-android` 和 `com.facebook.react:hermes-android` 依赖，从 `react-native` 的 `package.json` 中读取 React Native 版本。
- 设置正确的 Maven 仓库（Maven Central、Google Maven Repo、JSC 本地 Maven 仓库等），以使用所有必需的 Maven 依赖。
- 设置 NDK，让你能够构建使用新架构的应用。
- 设置 `buildConfigFields`，以便你能在运行时知道 Hermes 或新架构是否已启用。
- 把 Metro DevServer 端口设置为 Android 资源，让应用知道应连接哪个端口。
- 如果某个库或应用为新架构使用了 Codegen，则调用 [React Native Codegen](https://github.com/reactwg/react-native-new-architecture/blob/main/docs/codegen.md)。
