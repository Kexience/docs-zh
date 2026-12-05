---
source_url: https://docs.expo.dev/versions/latest
source_hash: sha256:62f4dd1de1667c160f57dd206cba257ef7e19d9b39ae836aea098da7521f8441
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo SDK 参考

使用 Expo SDK 包即可在 Expo 和 React Native 应用中访问设备与系统功能。

Expo SDK 是一组包的集合，它们提供对设备和系统功能的访问，例如相机、通讯录、位置、传感器、触感反馈等。每个包针对一项具体功能，可以独立使用。只要应用安装了 `expo` 包，所有包都能在任何 React Native 应用中使用。

你可以用 [`npx expo install`](https://docs.expo.dev/more/expo-cli.md#install) 命令安装任意 Expo SDK 包。例如，下面的命令安装了三个不同的包：

```sh
# npm
npx expo install expo-camera expo-contacts expo-sensors

# yarn
yarn expo install expo-camera expo-contacts expo-sensors

# pnpm
pnpm expo install expo-camera expo-contacts expo-sensors

# bun
bun expo install expo-camera expo-contacts expo-sensors
```

安装好一个或多个包之后，就可以在 JavaScript 代码中导入它们：

```ts
import { CameraView } from 'expo-camera';
import { Contact } from 'expo-contacts';
import { Gyroscope } from 'expo-sensors';
```

这样你就可以调用 [`Contact.getAll()`](latest/sdk/contacts.md#getalloptions) 读取设备上的通讯录，读取陀螺仪传感器以检测设备移动，或者启动手机相机并拍照。

## 所有 Expo SDK 包都能在任何 React Native 应用中使用

Expo 应用本身就是 React Native 应用，因此只要安装并配置了 `expo` 包，所有 Expo SDK 包都能在任何 React Native 应用中使用。创建一个支持 Expo SDK 包的 React Native 应用，最简单的方式是使用 `create-expo-app`。不过，你也可以用 `npx install-expo-modules` 命令为现有 React Native 应用添加 Expo SDK 支持。

```sh
# npm
# Create a project named my-app
npx create-expo-app my-app --template bare-minimum

# yarn
# Create a project named my-app
yarn create expo-app my-app --template bare-minimum

# pnpm
# Create a project named my-app
pnpm create expo-app my-app --template bare-minimum

# bun
# Create a project named my-app
bun create expo my-app --template bare-minimum
```

[在现有 React Native 应用中安装 Expo SDK 包](https://docs.expo.dev/bare/installing-expo-modules.md) — 进一步了解如何为用 npx @react-native-community/cli@latest init 创建的项目配置 Expo SDK 包。 — npx @react-native-community/cli@latest init

[使用库](../workflow/using-libraries.md) — 了解如何在项目中安装 Expo SDK 包。

## 使用预发布版本

新的 Expo SDK 版本每年发布三次。在这些版本之间，我们会发布 `expo` 包和所有 Expo SDK 包的预发布版本。预发布版本不算稳定版本，只有在你能接受遇到 bug 或其他问题的风险时才应使用。

### Canary 版本

Canary 版本代表发布时 `main` 分支状态的一份快照。Canary 包版本号中带有 `-canary`，同时带日期和提交哈希，例如 `58.0.0-canary-20260909-ea7a89a`。要安装最新的 canary 版本：

```sh
# npm
# Install the alpha version of expo and its related packages
npm install expo@canary && npx expo install --fix

# yarn
# Install the alpha version of expo and its related packages
yarn add expo@canary && yarn expo install --fix

# pnpm
# Install the alpha version of expo and its related packages
pnpm add expo@canary && pnpm expo install --fix

# bun
# Install the alpha version of expo and its related packages
bun add expo@canary && bun expo install --fix
```

通常可以把单个包的预发布版本与稳定版 Expo SDK 搭配使用。canary 质量的版本有时会出现不兼容或其他问题。如果你选择使用 canary 包，并且已验证它在你的使用场景下运行良好，可能需要[关闭依赖校验警告](https://docs.expo.dev/more/expo-cli.md#configuring-dependency-validation)。

### Beta 版本

在每次 Expo SDK 发布之前，我们都会发布 `expo` 包和所有 Expo SDK 包的 beta 版本。Beta 版本比 canary 版本稳定得多，我们鼓励开发者在自己的应用中试用并提供反馈。Beta 版本在 npm 上使用 `beta` 标签，并遵循相关[更新日志](https://expo.dev/changelog)文章中的说明。

## 每个 Expo SDK 版本都对应一个 React Native 版本

| Expo SDK 版本 | React Native 版本 | React 版本 | React Native Web 版本 | React Native TV 版本 | 最低 Node.js 版本 |
| --- | --- | --- | --- | --- | --- |
| 58.0.0 | 0.88 | 19.3.0 | 0.21.0 | 0.87-stable | 22.13.x |
| 57.0.0 | 0.86 | 19.2.3 | 0.21.0 | 0.86-stable | 22.13.x |
| 56.0.0 | 0.85 | 19.2.3 | 0.21.0 | 0.85-stable | 20.19.x |

### 补充信息

#### Expo SDK 跟进 React Native 发布的策略

-   每个 Expo SDK 版本只针对一个 React Native 版本。这一般是该版本发布时的最新稳定版本。
-   React Native 目前每年发布六次，目标是每次发布都不包含破坏性变更。
-   Expo SDK 的发布节奏力求与之保持一致。
-   即将发布的 Expo SDK 的预发布版本会很快支持最新版本的 React Native，通常在其发布当天。每次发布都有一名 Expo SDK 团队成员在 React Native 发布团队中工作，负责持续更新 Expo 仓库中的 React Native 版本、验证兼容性，并把回归问题反馈给 React Native 团队。

#### 如果我需要最新 React Native 版本中的某个改动，而它还没有进入 Expo SDK 发布版本，该怎么办？

React Native 发布团队中的 Expo 工程师会确保任何紧急修复都包含在最新 Expo SDK 所使用的 React Native 版本中。如果你的特定修复不会被挑选进已有的发布版本——也许因为它不算关键问题，或者因为它涉及破坏性变更——那么你有两个选择：

1.  使用 [`patch-package`](https://github.com/ds300/patch-package) 引入该修复。
2.  使用 [Expo SDK 的预发布版本](./latest.md#using-pre-release-versions)。

#### 我可以在最新 Expo SDK 中使用旧版 React Native 吗？

Expo SDK 中的包旨在支持该 SDK 对应的目标 React Native 版本。通常它们不支持更旧的 React Native 版本，但有时也能用。当新的 React Native 版本发布时，最新版本的 Expo SDK 包通常也会更新以支持它。不过这可能要花数周甚至更久，取决于该版本改动的范围。

## 对 Android 和 iOS 版本的支持

每个版本的 Expo SDK 都支持最低的 Android 和 iOS 系统版本。对于 Android，会定义 `compileSdkVersion`，它告诉 [Gradle](https://developer.android.com/studio/build) 用哪个 Android SDK 版本来编译应用。这也意味着你可以使用该 SDK 版本以及更早版本中包含的 Android API 特性。对于 iOS，[Xcode](https://developer.apple.com/news/upcoming-requirements/) 决定编译应用所用的最低 Xcode SDK 版本。

| Expo SDK 版本 | Android 版本 | `compileSdkVersion` | `targetSdkVersion` | iOS 版本 | Xcode 版本 |
| --- | --- | --- | --- | --- | --- |
| 58.0.0 | 7+ | 37 | 36 | 16.4+ | 26.4+ |
| 57.0.0 | 7+ | 36 | 36 | 16.4+ | 26.4+ |
| 56.0.0 | 7+ | 36 | 36 | 16.4+ | 26.4+ |

在决定是否升级 Expo SDK 版本时，要同时考虑 Expo 的 SDK 版本和应用商店的提交要求，如上表所述。Google Play 商店和 Apple App Store 会定期提高提交新应用所要求的最低系统版本和 API 级别。Expo 无法控制应用商店的要求，你应向 [Google](https://developer.android.com/studio/build) 和 [Apple](https://developer.apple.com/news/upcoming-requirements/) 查询当前的应用商店提交要求。
