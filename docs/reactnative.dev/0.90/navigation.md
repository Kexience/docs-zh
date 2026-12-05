---
source_url: https://reactnative.dev/docs/navigation
source_hash: sha256:0c6ae0a5799be3de584a52f39b315df64293e985116da69d492973a502d754c1
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 在屏幕之间导航

移动应用很少只由一个屏幕构成。管理多个屏幕的呈现与切换，通常由所谓的导航器来处理。

本指南介绍 React Native 中可用的各种导航组件。如果你是刚开始做导航，很可能想使用 [React Navigation](./navigation.md#react-navigation)。React Navigation 提供了直观的导航方案，能够在 Android 和 iOS 上呈现常见的堆栈导航和标签页导航模式。

如果你要把 React Native 集成到一个已经由原生侧管理导航的应用中，或者在寻找 React Navigation 的替代方案，下面的库在两个平台上都提供原生导航：[react-native-navigation](https://github.com/wix/react-native-navigation)。

## React Navigation

社区给出的导航方案是一个独立的库，让开发者用几行代码就能配置好应用的各个屏幕。

### 起始模板

如果你在开始一个新项目，可以使用 React Navigation 模板通过 [Expo](https://expo.dev/) 快速搭建新项目：

```shell
npx create-expo-app@latest --template react-navigation/template
```

关于如何开始，详见该项目的 `README.md`。

### 安装与设置

首先，你需要在项目中安装它们：

```shell
npm install @react-navigation/native @react-navigation/native-stack
```

接下来，安装所需的 peer 依赖。根据你的项目是 Expo 托管项目还是纯 React Native 项目，需要运行不同的命令。

- 如果你有 Expo 托管项目，用 `expo` 安装依赖：

  ```shell
  npx expo install react-native-screens react-native-safe-area-context
  ```

- 如果你是纯 React Native 项目，用 `npm` 安装依赖：

  ```shell
  npm install react-native-screens react-native-safe-area-context
  ```

  对于纯 React Native 项目的 iOS，请确保已安装 [CocoaPods](https://cocoapods.org/)。然后安装 pod 以完成安装：

  ```shell
  cd ios
  pod install
  cd ..
  ```

安装并配置好依赖后，你就可以继续设置项目以使用 React Navigation 了。

使用 React Navigation 时，你在应用中配置[导航器](https://reactnavigation.org/docs/glossary-of-terms#navigator)。导航器负责处理应用中屏幕之间的切换，并提供诸如表头、标签栏等 UI。

现在你就可以在设备/模拟器上构建并运行应用了。

### 用法

现在你可以创建一个包含主页屏幕和个人资料屏幕的应用：

```tsx title="App.tsx"
import {createStaticNavigation} from '@react-navigation/native';
import {createNativeStackNavigator} from '@react-navigation/native-stack';

const RootStack = createNativeStackNavigator({
  screens: {
    Home: {
      screen: HomeScreen,
      options: {title: 'Welcome'},
    },
    Profile: {
      screen: ProfileScreen,
    },
  },
});

const Navigation = createStaticNavigation(RootStack);

export default function App() {
  return <Navigation />;
}
```

在这个示例中，`RootStack` 是一个包含 2 个屏幕（`Home` 和 `Profile`）的导航器，它们在 `createNativeStackNavigator` 的 `screens` 属性中定义。同样地，你可以定义任意多个屏幕。

你可以在每个屏幕的 `options` 属性中指定诸如屏幕标题之类的选项。每个屏幕定义还需要一个 `screen` 属性，它可以是 React 组件，也可以是另一个导航器。

在每个屏幕组件内部，你可以使用 `useNavigation` Hook 获取 `navigation` 对象，它带有各种跳转到其他屏幕的方法。例如，你可以用 `navigation.navigate` 前往 `Profile` 屏幕：

```tsx title="HomeScreen.tsx"
import {useNavigation} from '@react-navigation/native';

export default function HomeScreen() {
  const navigation = useNavigation();

  return (
    <Button
      title="Go to Jane's profile"
      onPress={() =>
        navigation.navigate('Profile', {name: 'Jane'})
      }
    />
  );
}
```

```tsx title="ProfileScreen.tsx"
export default function ProfileScreen({route}) {
  return <Text>This is {route.params.name}'s profile</Text>;
}
```

这个 `native-stack` 导航器使用原生 API：iOS 上的 `UINavigationController` 和 Android 上的 `Fragment`，因此用 `createNativeStackNavigator` 构建的导航行为一致，并具有与基于这些 API 原生构建的应用相似的性能特征。

React Navigation 也为不同类型的导航器提供了包，例如标签页和抽屉。你可以用它们在你的应用中实现各种模式。

关于 React Navigation 的完整入门，请参阅 [React Navigation 入门指南](https://reactnavigation.org/docs/getting-started)。
