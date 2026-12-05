---
source_url: https://docs.expo.dev/workflow/using-libraries
source_hash: sha256:7ec15b0e319323ee0735aadf11d66e2d7e9bf67ee8f646c149bed10ef211bde2
translated_at: 2026-12-05T10:28:55+08:00
translation_version: 1
---

# 使用 Expo SDK、React Native 与第三方库

了解如何在项目中使用 Expo SDK、React Native 库以及其他第三方 npm 包。

任何应用都不可避免地会用到第三方库，因此理解如何判断某个库是否与你的项目兼容非常重要。

## React Native 核心库

React Native 提供了一组大多数开发者都会用到的内置基础组件，包括 `<ActivityIndicator>`、`<TextInput>`、`<Text>`、`<ScrollView>` 和 `<View>` 等。它们列在 React Native 文档的[核心组件与 API](https://reactnative.dev/docs/components-and-apis) 中。你还可以查看[与你的 Expo SDK 版本对应的 React Native 版本](https://docs.expo.dev/versions/latest.md)。

要在项目中使用某个 React Native 组件或 API，在代码中从 `react-native` 包导入它：

```tsx Example
import { Text, View } from 'react-native';

export default function App() {
  return (
    <View style={{ flex: 1, justifyContent: 'center', alignItems: 'center' }}>
      <Text>Hello, world!</Text>
    </View>
  );
}
```

## Expo SDK 库

Expo SDK 从 React Native 核心库止步之处接着往下做。它提供了对大量设备与系统功能的访问，例如音频、条码扫描、相机、日历、联系人、视频等等；还加入了其他强大的库，例如更新、地图、OAuth 认证工具等。更多信息见我们如何决定[哪些内容进入 Expo SDK](https://expo.fyi/whats-in-the-sdk)。

要使用 Expo SDK 中的某个库，在 [API 参考](https://docs.expo.dev/versions/latest.md)中找到它，或使用文档搜索。

#### 你是在现有 React Native 应用中使用这个库吗？

如果你的应用是用 `npx @react-native-community/cli@latest init` 初始化的，并且还没有安装 `expo` 包，请参阅[安装 Expo 模块指南](https://docs.expo.dev/bare/installing-expo-modules.md)了解更多信息。

每个 API 参考页顶部都有平台兼容性标签，告诉你该库兼容哪些平台和环境。例如 [`expo-device`](https://docs.expo.dev/versions/latest/sdk/device.md) 库的平台标签如下：

图片：expo-device 库在 API 参考页上的平台兼容性标签。

平台兼容性表格之后是库的说明，以及安装说明所在的小节。例如：

```sh
# npm
npx expo install expo-device

# yarn
yarn expo install expo-device

# pnpm
pnpm expo install expo-device

# bun
bun expo install expo-device
```

`npx expo install` 命令会挑选一个与项目兼容的库版本，然后用你的 JavaScript 包管理器（例如 npm）安装它。

接下来，典型的 API 参考页会包含：

-   库需要配置插件时的配置插件用法说明。
-   演示如何使用该库的代码示例。
-   API 小节，先说明如何导入该库，再列出该库提供的 hooks、props、类型、方法和类。

> **注意**：如果你使用 TypeScript，在支持 TypeScript 的代码编辑器（例如 VS Code）中，API 小节包含的信息会以自动补全的形式呈现。

## 第三方库

### 查找第三方库

[React Native Directory](https://reactnative.directory) 是一个专门收录 React Native 库的可搜索数据库。如果你要找的库既不由 React Native 提供，也不由 Expo SDK 提供，那么这里是为应用寻找库时首先应该查看的地方。

排在 React Native Directory 之后的是 [npm registry](https://www.npmjs.com/)。npm registry 是 JavaScript 库的权威来源，但它列出的库未必都与 React Native 兼容。React Native 只是众多 JavaScript 运行环境之一（还有 Node.js、浏览器、Electron 等），而 npm 收录的库覆盖所有这些环境。当你创建[开发构建](./overview.md#development-builds)时，任何与 React Native 兼容的库都与 Expo 项目兼容；但它可能与 [Expo Go](https://expo.dev/go) 应用不兼容。

### 判断第三方库的兼容性

构建生产质量的应用请使用 Expo [开发构建](./overview.md#development-builds)，它包含项目运行所需的全部原生代码。这是把应用发布到 App Store 或 Google Play 之前进行测试的好方法。你还可以在其中使用需要配置原生项目（**android** 和 **ios** 目录）的库。

Expo Go 是供学生和初学者快速体验 React Native 的演练场。它并不包含支持每个库所需的全部原生代码，因此能力有限，不适合构建生产级项目。你可以访问 **React Native Directory** 网站，确认某个库是否带有 “✔️ Expo Go” 标签，从而判断它是否与 Expo Go 兼容；也可以启用[按 Expo Go 筛选](https://reactnative.directory/?expoGo=true)。

要判断某个新依赖是否会改动原生项目目录，可以检查以下几点：

-   该库是否包含 **android** 或 **ios** 目录？
-   该库的 README 是否提到 linking？
-   该库是否要求你修改 **android/app/src/main/AndroidManifest.xml**、**ios/Podfile** 或 **ios/Info.plist** 来改变项目配置？
-   该库是否有[配置插件](https://docs.expo.dev/config-plugins/introduction.md)？

**如果以上任何一条的答案是肯定的，** 那么你应该[创建开发构建](https://docs.expo.dev/develop/development-builds/introduction.md)，以便在项目中使用该库。

**不在目录里？** 你可以去 GitHub 上找这个项目。一个简单的办法是用 `npx npm-home --github <package-name>`。例如，要打开 `react-native-localize` 的 GitHub 页面，运行：

```sh
# npm
npx npm-home --github react-native-localize

# yarn
yarn dlx npm-home --github react-native-localize

# pnpm
pnpm dlx npm-home --github react-native-localize

# bun
bunx npm-home --github react-native-localize
```

> 如果你在判断库兼容性时需要帮助，[在 React Native Directory 仓库上提一个 issue](https://github.com/react-native-community/directory/issues/new/choose) 告诉我们。这不仅帮到你自己，也能让其他开发者将来轻松得到答案！

### 安装第三方库

> 我们建议始终使用 `npx expo install`，而不是直接用 `npm install` 或 `yarn add`，因为前者能让 [Expo CLI](https://docs.expo.dev/more/expo-cli.md) 在可能的情况下挑选兼容的库版本，并提醒你已知的不兼容问题。

确定库与 React Native 兼容之后，用 [Expo CLI](https://docs.expo.dev/more/expo-cli.md) 安装该包：

```sh
# npm
npx expo install @react-navigation/native

# yarn
yarn expo install @react-navigation/native

# pnpm
pnpm expo install @react-navigation/native

# bun
bun expo install @react-navigation/native
```

请务必按照项目网站或 README 中的说明完成额外的配置和使用步骤。你可以用下面这条命令快速打开 README：

```sh
# npm
npx npm-home @react-navigation/native

# yarn
yarn dlx npm-home @react-navigation/native

# pnpm
pnpm dlx npm-home @react-navigation/native

# bun
bunx npm-home @react-navigation/native
```

如果该模块需要额外的原生配置，你可以通过[配置插件](https://docs.expo.dev/config-plugins/introduction.md)来完成。有些包需要配置插件但还没有提供，你可以参考[生态外的配置插件](https://github.com/expo/config-plugins/)列表。

#### 你是在现有 React Native 应用中使用这个库吗？

如果你的项目不支持 [Expo Prebuild](./continuous-native-generation.md)，就无法使用[配置插件](https://docs.expo.dev/config-plugins/introduction.md)。你可以[采用 Expo Prebuild](https://docs.expo.dev/guides/adopting-prebuild.md)，或者按照相应模块网站或 README 中的额外配置指南，逐个手动设置并配置每个库。

如果该模块在 [Expo Go](https://expo.dev/go) 中不受支持，你可以创建[开发构建](https://docs.expo.dev/develop/development-builds/introduction.md)：

[添加自定义原生代码](./customizing.md) — 了解如何向 Expo 项目添加自定义原生代码。

### 将第三方库排除在版本检查之外

如果你安装了第三方库的某个特定版本，并希望它不被 `npx expo install`、`npx expo-doctor` 或 `npx expo start` 执行的版本检查包含，可以在 **package.json** 文件中使用 [`expo.install.exclude`](https://docs.expo.dev/versions/latest/config/package-json.md#installexclude) 属性。
