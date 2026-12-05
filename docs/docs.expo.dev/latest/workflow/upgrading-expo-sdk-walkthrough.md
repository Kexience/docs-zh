---
source_url: https://docs.expo.dev/workflow/upgrading-expo-sdk-walkthrough
source_hash: sha256:ef7f97a69905c34048862c01e17e1e0185340f905e42b85451f8b03b1daf9311
translated_at: 2026-12-05T10:28:55+08:00
translation_version: 1
---

# 升级 Expo SDK

了解如何逐步升级项目中的 Expo SDK 版本。

> 我们建议逐版本地升级 SDK，一次只升一个版本。这样有助于你精确定位升级过程中出现的破坏性变更和问题。

每发布一个新 SDK，最新版本即进入当前发布状态。这对 Expo Go 同样适用：它只支持最新的 SDK 版本，之前的版本不再受支持。对于生产应用，我们建议使用[开发构建](https://docs.expo.dev/develop/development-builds/introduction.md)，因为 Expo Services 对旧 SDK 版本的向后兼容支持往往长得多，但也不是永久的。

如果你想在 Android 设备、Android Emulator 或 iOS Simulator 上安装某个特定版本的 Expo Go，请访问 [expo.dev/go](https://expo.dev/go) 或使用 [`expo-go` CLI](../develop/tools.md#expo-go-cli)。更多信息见[排查 Expo Go 版本不匹配](https://docs.expo.dev/troubleshooting/expo-go-version-mismatch.md)。

## 如何升级到最新的 SDK 版本

### 借助 AI 编码智能体升级

如果你使用 AI 编码智能体，请安装 [Expo Skills](https://docs.expo.dev/skills.md) 并使用 [`expo-upgrade` 技能](https://docs.expo.dev/skills.md#available-expo-skills)。该技能提供了升级 Expo SDK 版本和修复依赖问题的准则。请审查它提出的任何改动，并查看 SDK 变更日志以获取特定版本的说明。

[expo-upgrade](https://github.com/expo/skills/blob/main/plugins/expo/skills/expo-upgrade/SKILL.md) — 升级 Expo SDK 版本和修复依赖问题的准则。

### 手动升级

#### 升级 Expo SDK

安装新版本的 Expo 包：

```sh
# npm
npm install expo@^58.0.0

# yarn
yarn add expo@^58.0.0

# pnpm
pnpm add expo@^58.0.0

# bun
bun install expo@^58.0.0
```

根据你要升级到的 SDK，把 `expo@^58.0.0` 替换为目标 Expo SDK 版本对应的版本范围。例如 `expo@^58.0.0` 代表 SDK 58。

#### 升级依赖

把所有依赖升级到与所安装的 SDK 版本匹配。然后运行 [`expo-doctor`](../develop/tools.md#expo-doctor) 命令检查常见问题。

```sh
npx expo install --fix

npx expo-doctor
```

#### 更新原生项目

-   **如果你使用 [Continuous Native Generation](./continuous-native-generation.md)**：如果你曾为之前的 SDK 版本在本地项目目录中生成了 **android** 和 **ios** 目录，请把它们删除。下次构建时会重新生成，无论是通过 `npx expo run:ios`、`npx expo prebuild` 还是 Expo Build。
-   **如果你不使用 [Continuous Native Generation](./continuous-native-generation.md)**：如果有 **ios** 目录，运行 `npx pod-install`。按[原生项目升级助手](https://docs.expo.dev/bare/upgrade.md)应用相关改动。或者，你也可以考虑[采用 prebuild](https://docs.expo.dev/guides/adopting-prebuild.md)，让将来的升级更轻松。

#### 按照发布说明完成其他步骤

阅读你要升级到的 SDK 版本的 [SDK 变更日志](./upgrading-expo-sdk-walkthrough.md#sdk-changelogs)。其中包含关于破坏性变更、废弃项以及其他可能影响应用的重要信息。发布说明页底部的“Upgrading your app”一节列出了额外的操作步骤。

## SDK 变更日志

每篇 SDK 发布公告都包含该版本特有的废弃项、破坏性变更等信息。升级时务必查看，以免遗漏。

-   **SDK 58**：[发布说明](https://expo.dev/changelog/sdk-58)
-   **SDK 57**：[发布说明](https://expo.dev/changelog/sdk-57)
-   **SDK 56**：[发布说明](https://expo.dev/changelog/sdk-56)
-   **SDK 55**：[发布说明](https://expo.dev/changelog/sdk-55)

### 已废弃 SDK 版本的变更日志

以下博客文章可能包含过时信息，但如果你在 SDK 升级上落后很多，它们仍有参考价值。

#### 查看已废弃 SDK 发布变更日志的完整列表

-   **SDK 54**：[发布说明](https://expo.dev/changelog/sdk-54)
-   **SDK 53**：[发布说明](https://expo.dev/changelog/sdk-53)
-   **SDK 52**：[发布说明](https://expo.dev/changelog/2024-11-12-sdk-52)
    -   **React Native 0.77 随 Expo SDK 52 提供**。升级方式见这些[发布说明](https://expo.dev/changelog/2025-01-21-react-native-0.77)。
-   **SDK 51**：[发布说明](https://expo.dev/changelog/2024-05-07-sdk-51)
-   **SDK 50**：[发布说明](https://expo.dev/changelog/2024-01-18-sdk-50)
-   **SDK 49**：[发布说明](https://blog.expo.dev/expo-sdk-49-c6d398cdf740)
-   **SDK 48**：[发布说明](https://blog.expo.dev/expo-sdk-48-ccb8302e231)
-   **SDK 47**：[发布说明](https://blog.expo.dev/expo-sdk-47-a0f6f5c038af)
-   **SDK 46**：[发布说明](https://blog.expo.dev/expo-sdk-46-c2a1655f63f7)
-   **SDK 45**：[发布说明](https://blog.expo.dev/expo-sdk-45-f4e332954a68)
-   **SDK 44**：[发布说明](https://blog.expo.dev/expo-sdk-44-4c4b8306584a)
-   **SDK 43**：[发布说明](https://blog.expo.dev/expo-sdk-43-aa9b3c7d5541)
-   **SDK 42**：[发布说明](https://blog.expo.dev/expo-sdk-42-579aee2348b6)
-   **SDK 41**：[发布说明](https://blog.expo.dev/expo-sdk-41-12cc5232f2ef)
-   **SDK 40**：[发布说明](https://dev.to/expo/expo-sdk-40-is-now-available-1in0)
-   **SDK 39**：[发布说明](https://dev.to/expo/expo-sdk-39-is-now-available-1lm8)
-   **SDK 38**：[发布说明](https://dev.to/expo/expo-sdk-38-is-now-available-5aa0)
-   **SDK 37**：[发布说明](https://dev.to/expo/expo-sdk-37-is-now-available-69g)
-   **SDK 36**：[发布说明](https://blog.expo.dev/expo-sdk-36-is-now-available-b91897b437fe)
-   **SDK 35**：[发布说明](https://blog.expo.dev/expo-sdk-35-is-now-available-beee0dfafbf4)
