---
source_url: https://docs.expo.dev/develop/tools
source_hash: sha256:3dd58107543069c56c1b60d998c096310546eb7390906e4bd4a257aef6b11dca
translated_at: 2026-12-05T10:28:55+08:00
translation_version: 1
---

# 开发工具

Expo 工具与网站概览，它们会在你构建项目的各个阶段提供帮助。

用 Expo 创建新项目之后，了解以下必备的工具和网站能在你的应用开发过程中帮上忙。本页概述了一组推荐工具。

## Expo CLI

Expo CLI 是一个开发工具，创建新项目时会随 `expo` 包自动安装。你可以借助 `npx`（Node.js 包运行器）来使用它。

它的目的是让你在应用开发阶段推进得更快。例如，你与 Expo CLI 的第一次交互，就是运行命令启动开发服务器：`npx expo start`。

下面是你开发应用时会用到的常见 Expo CLI 命令：

| 命令 | 说明 |
| --- | --- |
| `npx expo start` | 启动开发服务器（无论你使用开发构建还是 Expo Go）。 |
| `npx expo prebuild` | 使用 [Prebuild](../workflow/continuous-native-generation.md) 生成原生的 Android 和 iOS 目录。 |
| `npx expo run:android` | 在本地编译原生 Android 应用。 |
| `npx expo run:ios` | 在本地编译原生 iOS 应用。 |
| `npx expo install package-name` | 用于安装新库；给该命令加上 `--fix` 选项后，也可以用来校验并更新项目中的特定库。 |
| `npx expo lint` | [安装并配置](https://docs.expo.dev/guides/using-eslint.md) ESLint。如果已配置 ESLint，该命令会[对项目文件执行 lint](https://docs.expo.dev/guides/using-eslint.md#usage)。 |

简而言之，Expo CLI 让你可以开发、编译、启动应用等等。更多可用选项和操作见 [Expo CLI 参考](https://docs.expo.dev/more/expo-cli.md)。

## EAS CLI

EAS CLI 用于登录 Expo 账户，并使用 Build、Update、Submit 等不同的 Expo Services 编译应用。你也可以用它来：

-   把应用发布到应用商店
-   创建应用的开发、预览或生产构建
-   创建空中（OTA）更新
-   管理应用凭据
-   为 iOS 设备创建 ad hoc 描述文件

要使用 EAS CLI，需要在本地机器上全局安装它，运行以下命令：

```sh
# npm
npm install --global eas-cli

# yarn
yarn global add eas-cli

# pnpm
pnpm add --global eas-cli

# bun
bun add --global eas-cli
```

你可以在终端窗口中用 `eas --help` 了解可用命令的更多信息。完整参考见 [`eas-cli` npm 页面](https://www.npmjs.com/package/eas-cli)。

## Expo Doctor

Expo Doctor 是一个命令行工具，用于诊断 Expo 项目中的问题。在项目根目录运行以下命令即可使用：

```sh
# npm
npx expo-doctor

# yarn
yarn dlx expo-doctor

# pnpm
pnpm dlx expo-doctor

# bun
bunx expo-doctor
```

该命令会执行检查，分析项目代码库中 [应用配置](../workflow/configuration.md)和 **package.json** 文件的常见问题、依赖兼容性、配置文件，以及项目的整体健康状况。检查完成后，Expo Doctor 会输出结果。

如果发现问题，它会给出问题描述，以及修复建议或寻求帮助的途径。

默认情况下，Expo Doctor 会依据 [React Native directory](https://reactnative.directory/)校验项目中的包，并在存在原生目录时检查应用配置属性是否正确同步。你可以在项目的 **package.json** 文件中配置这些检查，详见 [`reactNativeDirectoryCheck`](https://docs.expo.dev/versions/latest/config/package-json.md#reactnativedirectorycheck) 和 [`appConfigFieldsNotSyncedCheck`](https://docs.expo.dev/versions/latest/config/package-json.md#appconfigfieldsnotsyncedcheck)。

你也可以用 `npx expo-doctor --help` 查看用法信息。

## Orbit

Orbit 是一款支持 macOS、Windows 和 Linux 的应用，可以：

-   在实体设备和模拟器上安装并启动 Expo Build 的构建。
-   在 Android Emulator 或 iOS Simulator 上安装并启动 Expo Update 的更新。
-   在 Android Emulator 或 iOS Simulator 上启动 snack 项目。
-   使用本地文件安装并启动应用。Orbit 支持任何 Android **.apk**、与 iOS Simulator 兼容的 **.app**，以及 ad hoc 签名的应用。
-   查看 Expo 面板中已固定的项目列表。

### 安装

#### macOS

你可以用 Homebrew 下载 macOS 版 Orbit，也可以直接从 [GitHub releases](https://github.com/expo/orbit/releases)下载。

```sh
brew install expo-orbit
```

如果你希望 Orbit 在登录时自动启动，点击菜单栏中的 Orbit 图标，进入 **Settings** 并选择 **Launch on Login** 选项。

#### Windows

Windows 版 Orbit 可以直接从 [GitHub releases](https://github.com/expo/orbit/releases)下载。

#### Linux

Linux 版 Orbit 可以直接从 [GitHub releases](https://github.com/expo/orbit/releases)下载，提供 `.deb`（Debian 和 Ubuntu）与 `.rpm`（Fedora 和 RHEL）两种包。

> Orbit 在 macOS、Windows 和 Linux 上依赖 Android SDK；设备管理仅在 macOS 上依赖 `xcrun`，因此需要同时配置好 [Android Studio](https://docs.expo.dev/workflow/android-studio-emulator.md)和 [Xcode](https://docs.expo.dev/workflow/ios-simulator.md)。

## VS Code 的 Expo Tools

Expo Tools 是一个 VS Code 扩展，用于改善你处理应用配置文件时的开发体验。它为应用配置、**eas.json**、store 配置和 Expo Module 配置文件等提供自动补全和智能提示。

[安装 Expo Tools VS Code 扩展](https://marketplace.visualstudio.com/items?itemName=expo.vscode-expo-tools) — 用这个链接安装扩展，或直接在 VS Code 编辑器中搜索 Expo Tools。

你还可以用它配合 VS Code 内置调试器调试应用：设置断点、查看变量、通过调试控制台执行代码等等。关于如何用该扩展调试，见[使用 VS Code 调试](../debugging/tools.md#debugging-with-vs-code)。

## 用 Snack 和 Expo Go 测试原型

### Snack

Snack 是一个浏览器内的开发环境，运作方式与 Expo Go 类似。它是分享代码片段、试验 React Native 的绝佳方式，无需在电脑上下载任何工具。

要使用它，请访问 [snack.expo.dev](https://snack.expo.dev/)，在 **App.js** 中修改 `<Text>` 组件，在右侧面板选择一个平台（Android、iOS 或 Web），即可实时看到改动。

### Expo Go

[Expo Go](https://expo.dev/go) 是免费、开源的演练场，供学生和初学者体验 React Native，支持 Android 和 iOS。

关于如何使用它：

-   点击[此链接](../get-started/set-up-your-environment.md)前往“配置你的环境”指南
-   在 **Where would you like to develop?** 下选择要开发的平台
-   在 **How would you like to develop?** 下选择 Expo Go
-   按照该指南中的说明操作

> **注意：** Expo Go 能力有限，不适合构建生产级项目。请改用[开发构建](../get-started/set-up-your-environment.md)。

#### `expo-go` CLI

[`expo-go` CLI](https://www.npmjs.com/package/expo-go) 是一个独立工具，可下载特定平台、特定 SDK 版本的 Expo Go 二进制文件，或打印其下载链接。传入 SDK 版本可以固定到某个具体发布，省略则使用最新版本；同时指定平台以下载正确的二进制文件。

```sh
# npm
# Download Expo Go for a platform
npx expo-go download android latest

# Print the download URL instead of downloading
npx expo-go url ios latest

# yarn
# Download Expo Go for a platform
yarn dlx expo-go download android latest

# Print the download URL instead of downloading
yarn dlx expo-go url ios latest

# pnpm
# Download Expo Go for a platform
pnpm dlx expo-go download android latest

# Print the download URL instead of downloading
pnpm dlx expo-go url ios latest

# bun
# Download Expo Go for a platform
bunx expo-go download android latest

# Print the download URL instead of downloading
bunx expo-go url ios latest
```

该命令会把 Expo Go 应用下载到当前目录，并缓存到 **~/.expo** 下。

> `expo-go` CLI 适用于 Android 设备、Android Emulator 和 iOS Simulator。由于 Apple 的政策，iPhone 设备一般不支持侧载旧版本应用，`expo-go` CLI 也不支持。

#### 用不受支持的 SDK 版本打开项目会怎样？

在 Expo Go 中运行一个为不受支持 SDK 版本创建的项目时，你会看到以下错误：

```text
"Project is incompatible with this version of Expo Go"
```

正确的修复方式取决于你使用的是 Android 设备、实体 iOS 设备还是模拟器。参见[排查 Expo Go 版本不匹配](https://docs.expo.dev/troubleshooting/expo-go-version-mismatch.md)，了解如何安装兼容版本或升级项目。

#### 如何把项目从不受支持的 SDK 版本升级上来？

升级到特定 SDK 版本的说明见 [Expo SDK 升级指南](../workflow/upgrading-expo-sdk-walkthrough.md)。

## React Native directory

当你用开发构建创建项目时，任何与 React Native 兼容的库都能在 Expo 项目中使用。

[reactnative.directory](https://reactnative.directory/) 是一个可搜索的 React Native 库数据库。如果你要找的库不在 Expo SDK 中，就用这个目录为项目找到兼容的库。

[使用库](../workflow/using-libraries.md) — 阅读本指南，进一步了解 React Native 核心库、Expo SDK 库和第三方库之间的区别；它也说明了如何判断第三方库的兼容性。
