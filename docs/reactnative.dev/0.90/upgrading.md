---
source_url: https://reactnative.dev/docs/upgrading
source_hash: sha256:8c70d775e24727beab7b28566827ed830daef93ee6fa20eea1ebe295f9eacee5
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 升级到新版本

升级到新版本的 React Native 能让你用上更多 API、视图、开发者工具和其他好东西。升级需要一点精力，不过我们尽量让它简单直接。

## Expo 项目

要把 Expo 项目升级到新版本的 React Native，需要更新 `package.json` 文件中的 `react-native`、`react` 和 `expo` 包版本。Expo 建议逐个增量升级 SDK 版本。这样做有助于你定位升级过程中出现的故障和问题。关于升级项目的最新信息，请参阅 [Expo SDK 升级指引](https://docs.expo.dev/workflow/upgrading-expo-sdk-walkthrough/)。

## React Native 项目

由于典型的 React Native 项目本质上由 Android 工程、iOS 工程和一个 JavaScript 工程组成，升级可能相当棘手。[Upgrade Helper](https://react-native-community.github.io/upgrade-helper/) 是一个 Web 工具，提供任意两个版本之间发生的全部变更，帮你在升级应用时少走弯路。它还会在具体文件上给出注释，帮助你理解为什么需要这项改动。

### 1. 选择版本

首先你需要选择从哪个版本升级到哪个版本，默认选中的是最新的主要版本。选定之后，点击 "Show me how to upgrade" 按钮。

💡 大版本更新会在顶部显示一个 "useful content" 区块，其中的链接可以在升级时帮到你。

### 2. 升级依赖

显示的第一个文件是 `package.json`，更新其中出现的依赖是个好主意。例如，如果变更里出现 `react-native` 和 `react`，你可以通过运行下面的命令在项目中安装它们：

#### npm

```shell
# {{VERSION}} and {{REACT_VERSION}} are the release versions showing in the diff
npm install react-native@{{VERSION}}
npm install react@{{REACT_VERSION}}
```

#### Yarn

```shell
# {{VERSION}} and {{REACT_VERSION}} are the release versions showing in the diff
yarn add react-native@{{VERSION}}
yarn add react@{{REACT_VERSION}}
```

### 3. 升级项目文件

新版本可能包含对运行 `npx react-native init` 时生成的其他文件的更新，这些文件列在 [Upgrade Helper](https://react-native-community.github.io/upgrade-helper/) 页面中 `package.json` 之后。如果没有其他变更，你只需重新构建项目就能继续开发。如果有变更，你需要手动把它们应用到项目中。

### 故障排查

#### 我已经做完了所有改动，但应用还在用旧版本

这类错误通常与缓存有关，建议安装 [react-native-clean-project](https://github.com/pmadruga/react-native-clean-project) 清除项目的全部缓存，然后重新运行。
