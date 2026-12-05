---
source_url: https://docs.expo.dev/versions/latest/sdk/screens
source_hash: sha256:1358e8d19c0ffe463892eb4bccbe01c2f4dd45bb7731360848bbdd31ddd0e5e0
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# react-native-screens

一个提供原生原语来表示屏幕的库，以获得更好的操作系统行为和屏幕优化。

Android、iOS、tvOS、Web，包含在 Expo Go 中

推荐版本：~4.30.1

`react-native-screens` 提供原生原语来表示屏幕，而不是使用普通的 `<View>` 组件，从而更好地利用操作系统在屏幕方面的行为和优化。该能力主要供库作者使用，大多数应用开发者不太可能直接使用它。它还为 React Navigation 的 [`createNativeStackNavigator`](https://reactnavigation.org/docs/native-stack-navigator) 提供了所需的自定义原生组件。

## 安装

```sh
# npm
npx expo install react-native-screens

# yarn
yarn expo install react-native-screens

# pnpm
pnpm expo install react-native-screens

# bun
bun expo install react-native-screens
```

如果要在[已有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。然后按照该库的 README 或文档中提供的[安装说明](https://github.com/software-mansion/react-native-screens#installation)操作。

## 了解更多

[访问官方文档](https://docs.swmansion.com/react-native-screens/) — 获取 API 及其用法的完整信息。
