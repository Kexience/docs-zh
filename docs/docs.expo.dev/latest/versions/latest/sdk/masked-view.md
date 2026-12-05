---
source_url: https://docs.expo.dev/versions/latest/sdk/masked-view
source_hash: sha256:eb5b458e63e4bbbe908c3954afad7ddfdada4c68ff67653d11546392c55973fe
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# @react-native-masked-view/masked-view

一个提供遮罩视图（masked view）的库。

Android、iOS、tvOS，包含在 Expo Go 中

推荐版本：0.3.2

> [`@expo/ui` 提供了可直接替换的实现](https://docs.expo.dev/versions/latest/sdk/ui/drop-in-replacements/maskedview.md)，在 Android 上由 Jetpack Compose 驱动，在 iOS 上由 SwiftUI 驱动，用于替代 `@react-native-masked-view/masked-view`。

`@react-native-masked-view/masked-view` 提供的遮罩视图只显示与其遮罩元素中渲染的视图相重叠的像素。

> 在任意时刻，你的项目中只能安装 `@react-native-community/masked-view`（已弃用）或 `@react-native-masked-view/masked-view` 中的一个。React Navigation v6 及更高版本要求使用 `@react-native-masked-view/masked-view`，因此如果你使用的是最新版本的 React Navigation，就应该改用这个包。

> 该库对 Android 的支持是[实验性的](https://docs.expo.dev/more/release-statuses.md#experimental)，你可能会遇到各平台行为不一致的情况。请将遇到的问题反馈到 [`react-native-masked-view` GitHub 仓库](https://github.com/react-native-masked-view/masked-view)。

## 安装

```sh
# npm
npx expo install @react-native-masked-view/masked-view

# yarn
yarn expo install @react-native-masked-view/masked-view

# pnpm
pnpm expo install @react-native-masked-view/masked-view

# bun
bun expo install @react-native-masked-view/masked-view
```

如果要在[已有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。然后按照该库的 README 或文档中提供的[安装说明](https://github.com/react-native-masked-view/masked-view#getting-started)操作。

## 了解更多

[访问官方文档](https://github.com/react-native-masked-view/masked-view) — 获取 API 及其用法的完整信息。
