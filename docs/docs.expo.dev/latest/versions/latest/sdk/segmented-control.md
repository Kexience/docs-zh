---
source_url: https://docs.expo.dev/versions/latest/sdk/segmented-control
source_hash: sha256:918516a1357acc92c54568df675aaeefaf62b48e7bc604e5caa57ed9660dbe22
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# @react-native-segmented-control/segmented-control

一个 React Native 库，提供用于渲染 iOS 的 UISegmentedControl 的组件。

Android、iOS、Web，包含在 Expo Go 中

推荐版本：2.5.7

> [`@expo/ui` 提供了可直接替换的实现](https://docs.expo.dev/versions/latest/sdk/ui/drop-in-replacements/segmentedcontrol.md)，在 Android 上由 Jetpack Compose 驱动，在 iOS 上由 SwiftUI 驱动，用于替代 `@react-native-segmented-control/segmented-control`。

它就像一个花哨的单选按钮，用 Apple 的话说："一个由多个分段组成的水平控件，每个分段都充当一个独立的按钮"（[来源](https://developer.apple.com/documentation/uikit/uisegmentedcontrol)）。该组件在 iOS 上渲染为 [`UISegmentedControl`](https://developer.apple.com/documentation/uikit/uisegmentedcontrol)，在 Android 和 Web 上则渲染为该控件的忠实复刻（因为这些平台的标准库中没有等价物）。

## 安装

```sh
# npm
npx expo install @react-native-segmented-control/segmented-control

# yarn
yarn expo install @react-native-segmented-control/segmented-control

# pnpm
pnpm expo install @react-native-segmented-control/segmented-control

# bun
bun expo install @react-native-segmented-control/segmented-control
```

如果要在[已有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。然后按照该库的 README 或文档中提供的[安装说明](https://github.com/react-native-segmented-control/segmented-control#getting-started)操作。

## 了解更多

[访问官方文档](https://github.com/react-native-community/segmented-control) — 获取 API 及其用法的完整信息。
