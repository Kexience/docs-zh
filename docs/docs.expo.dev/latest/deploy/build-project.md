---
source_url: https://docs.expo.dev/deploy/build-project
source_hash: sha256:8109b41fc1cfc6546d61593b98e50ca57859654b1de0f318c1e3e3fcff290170
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# 为应用商店构建项目

了解如何创建可用于提交到应用商店的生产构建：用 Expo Build 从命令行完成。

无论你是用 [Expo Build](https://docs.expo.dev/build/setup.md) 还是[在本地](https://docs.expo.dev/guides/local-app-development.md)构建了原生应用二进制文件，应用开发的下一步都是把应用提交到商店。为此，你需要创建一个**生产构建**。

生产构建会提交到应用商店，用于面向公众发布，或作为商店支持的测试流程（例如 TestFlight）的一部分。本指南说明如何用 [Expo Build](./build-project.md#production-builds-using-expo-build)以及[在本地](./build-project.md#release-builds-locally)创建生产构建。你也可以用任何能编译 Android 和 iOS 应用的 CI 服务，为 Expo 应用创建生产构建。

## 使用 Expo Build 创建生产构建

生产构建必须通过各自的应用商店安装，不能直接安装到 Android Emulator、iOS 模拟器或设备上。唯一的例外是在构建配置中显式把 Android 的 `"buildType": "apk"`。不过提交到商店时建议使用 **aab**，这也是默认配置。

### `eas.json` 配置

创建第一个构建时，**eas.json** 中用于生产构建的最小配置就已经生成好了：

```json eas.json
{
  "build": {
    ... 
    "production": {}
    ... 
  }
}
```

### 创建生产构建

要为某个平台创建生产构建，运行以下命令：

#### Android

```sh
eas build --platform android
```

#### iOS

```sh
eas build --platform ios
```

你可以给构建命令传 `--message` 来附加说明，例如 `eas build --platform ios --message "Some message"`。这条信息会显示在 Expo 面板上，在你需要向团队说明构建用途时很有用。

或者，你也可以用 `--platform all` 选项同时为 Android 和 iOS 构建：

```sh
eas build --platform all
```

## 开发者账户

你需要拥有目标应用商店的开发者账户。

#### 分发到 Google Play 商店需要 Google Play 开发者会员。

你可以用 Expo Build 构建并签名应用，但如果没有会员资格（一次性 25 美元），就无法把它上传到 Google Play 商店。

#### 为 Apple App Store 构建需要 Apple Developer Program 会员。

如果你打算用 Expo Build 为 Apple App Store 创建生产构建，则需要一个拥有 99 美元 [Apple Developer Program](https://developer.apple.com/programs) 会员资格的账户。

## 应用签名凭据

在面向应用商店的构建流程开始之前，你需要一个商店开发者账户，并生成或提供应用签名凭据。

无论你有没有生成应用签名凭据的经验，EAS CLI 都能承担大部分工作。你可以选择让 EAS CLI 处理应用签名凭据流程。

### Android 应用签名凭据

-   如果你还没有为应用生成 keystore，使用 EAS CLI 并选择 `Generate new keystore` 即可完成。keystore 会安全地存储在 Expo 服务器上。
-   如果你想手动生成 keystore，更多信息见[手动 Android 凭据指南](https://docs.expo.dev/app-signing/local-credentials.md#android-credentials)。

### iOS 应用签名凭据

-   如果你还没有生成描述文件和/或分发证书，登录你的 Apple Developer Program 账户并按提示操作，使用 EAS CLI 完成。
-   如果你想手动生成凭据，更多信息见[手动 iOS 凭据指南](https://docs.expo.dev/app-signing/local-credentials.md#ios-credentials)。

## 等待构建完成

默认情况下，`eas build` 命令会等待构建完成，但你也可以中断它以避免等待。此时可以用 EAS CLI 提示的构建详情页链接来监控构建进度并查看构建日志。你也可以访问[你的构建面板](https://expo.dev/builds)或运行以下命令找到该页面：

```sh
eas build:list
```

如果你是某个组织的成员，且构建是该组织名下的，你可以在[该账户的构建面板](https://expo.dev/accounts/%5Baccount%5D/builds)中找到构建详情。

## 自动创建构建

你可以用 [Expo Workflows](https://docs.expo.dev/eas/workflows/introduction.md)在特定分支的提交上自动创建构建。首先需要[配置项目](https://docs.expo.dev/eas/workflows/get-started.md)，在项目根目录添加名为 **.eas/workflows/create-builds.yml** 的文件，然后加入以下工作流配置：

```yaml .eas/workflows/create-builds.yml
name: Create builds

on:
  push:
    branches: ['main']

jobs:
  build_android:
    name: Build Android app
    type: build
    params:
      platform: android
      profile: production
  build_ios:
    name: Build iOS app
    type: build
    params:
      platform: ios
      profile: production
```

上面的工作流会在每次提交到项目的 `main` 分支时创建 Android 和 iOS 构建。你也可以用以下 EAS CLI 命令手动运行该工作流：

```sh
eas workflow:run create-builds.yml
```

更多常见模式见[工作流示例指南](https://docs.expo.dev/eas/workflows/examples/introduction.md)。

## 在本地创建发布构建

要在本地创建发布（也称生产）构建，请参阅以下 React Native 指南，了解 Android 和 iOS 各自所需的步骤。

这些指南假定你的项目中有包含相应原生项目的 **android** 和/或 **ios** 目录。如果你使用 [Continuous Native Generation](../workflow/continuous-native-generation.md)，则需要先运行 [prebuild](https://docs.expo.dev/more/glossary-of-terms.md#prebuild) 生成这些目录，再按指南操作。

> **注意**：按下文指南的第四步为 Android 构建发布版 **.aab** 时，请在 **android** 目录中运行 `./gradlew app:bundleRelease`，而不是 `npx react-native build-android --mode=release`。

[发布到 Google Play 商店](https://reactnative.dev/docs/signed-apk-android) — 了解如何手动完成必要步骤，把应用发布到 Google Play 商店。

[发布到 Apple App Store](https://reactnative.dev/docs/publishing-to-app-store) — 了解如何手动完成必要步骤，把应用发布到 Apple App Store。

## 下一步

[应用商店最佳实践](https://docs.expo.dev/distribution/app-stores.md) — 了解把应用提交到应用商店的最佳实践。
