---
source_url: https://docs.expo.dev/versions/latest/sdk/splash-screen
source_hash: sha256:841464685709e2aa781a1f695d8eb99b473f84b81a69760a978efc02894d968d
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo SplashScreen

一个提供原生启动屏可见性行为控制能力的库。

Android、iOS、tvOS

推荐版本：~58.0.15

`expo-splash-screen` 库中的 `SplashScreen` 模块提供了对原生启动屏行为的控制。默认情况下，启动屏会在应用就绪时自动隐藏，但你也可以为高级用例手动控制其可见性。

> 从 **SDK 52** 起，由于支持最新的 Android 启动屏 API 所带来的变化，Expo Go 和开发构建无法完全复现用户在[独立应用](https://docs.expo.dev/more/glossary-of-terms.md#standalone-app)中看到的启动屏体验。Expo Go 会显示你的应用图标而不是启动屏，开发构建中的启动屏也不会反映 config plugin 中设置的全部属性。**强烈建议你在发布构建上测试启动屏，以确保它看起来符合预期。**

另请参阅关于[制作启动屏图片](../../../develop/user-interface/splash-screen-and-app-icon.md#splash-screen)的指南。

## 安装

#### 安装该库

```sh
# npm
npx expo install expo-splash-screen

# yarn
yarn expo install expo-splash-screen

# pnpm
pnpm expo install expo-splash-screen

# bun
bun expo install expo-splash-screen
```

如果你是在[已有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保先在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

#### 从示例开始

[`with-splash-screen`](https://github.com/expo/examples/tree/master/with-splash-screen) 示例已经安装并配置好了 `expo-splash-screen`：

```sh
# npm
npx create-expo-app --example with-splash-screen

# yarn
yarn create expo-app --example with-splash-screen

# pnpm
pnpm create expo-app --example with-splash-screen

# bun
bun create expo --example with-splash-screen
```

## 用法

对大多数应用来说，你不需要对启动屏做任何特殊处理。它会在应用就绪时自动隐藏。你可以选择性地配置动画选项：

#### 使用 Expo Router

```tsx app/_layout.tsx
import { Stack } from 'expo-router';
import * as SplashScreen from 'expo-splash-screen';

// Set the animation options. This is optional.
SplashScreen.setOptions({
  duration: 1000,
  fade: true,
});

export default function RootLayout() {
  return <Stack />;
}
```

#### 不使用 Expo Router

```tsx App.tsx
import { Text, View } from 'react-native';
import Entypo from '@expo/vector-icons/Entypo';
import * as SplashScreen from 'expo-splash-screen';

// Set the animation options. This is optional.
SplashScreen.setOptions({
  duration: 1000,
  fade: true,
});

export default function App() {
  return (
    <View style={{ flex: 1, alignItems: 'center', justifyContent: 'center' }}>
      <Text>SplashScreen Demo! 👋</Text>
      <Entypo name="rocket" size={30} />
    </View>
  );
}
```

### 延迟隐藏启动屏

某些情况下，可能需要延迟隐藏启动屏，直到特定资源加载完成。例如，如果你需要在显示应用内容之前加载 API 数据，可以使用 `preventAutoHideAsync()` 手动控制启动屏何时隐藏。目标应当是尽快隐藏启动屏。

#### 使用 Expo Router

```tsx app/_layout.tsx
import { Stack } from 'expo-router';
import * as SplashScreen from 'expo-splash-screen';
import { useEffect, useState } from 'react';

// Keep the splash screen visible while we fetch resources
SplashScreen.preventAutoHideAsync();

export default function RootLayout() {
  const [isReady, setIsReady] = useState(false);

  useEffect(() => {
    async function doAsyncStuff() {
      try {
        // do something async here
      } catch (e) {
        console.warn(e);
      } finally {
        setIsReady(true);
      }
    }

    doAsyncStuff();
  }, []);

  useEffect(() => {
    if (isReady) {
      SplashScreen.hide();
    }
  }, [isReady]);

  if (!isReady) {
    return null;
  }

  return <Stack />;
}
```

#### 不使用 Expo Router

```tsx App.tsx
import { useCallback, useEffect, useState } from 'react';
import { Text, View } from 'react-native';
import Entypo from '@expo/vector-icons/Entypo';
import * as SplashScreen from 'expo-splash-screen';

// Keep the splash screen visible while we fetch resources
SplashScreen.preventAutoHideAsync();

export default function App() {
  const [isReady, setIsReady] = useState(false);

  useEffect(() => {
    async function doAsyncStuff() {
      try {
        // do something async here
      } catch (e) {
        console.warn(e);
      } finally {
        setIsReady(true);
      }
    }

    doAsyncStuff();
  }, []);

  useEffect(() => {
    if (isReady) {
      SplashScreen.hideAsync();
    }
  }, [isReady]);

  if (!isReady) {
    return null;
  }

  return (
    <View style={{ flex: 1, alignItems: 'center', justifyContent: 'center' }}>
      <Text>SplashScreen Demo! 👋</Text>
      <Entypo name="rocket" size={30} />
    </View>
  );
}
```

## 配置

如果你的项目使用了 config plugin（[连续原生生成（CNG）](../../../workflow/continuous-native-generation.md)），可以通过 `expo-splash-screen` 内置的 [config plugin](https://docs.expo.dev/config-plugins/introduction.md) 来配置它。该 plugin 允许你配置各种无法在运行时设置、且需要构建新的应用二进制才能生效的属性。如果你的应用**不**使用 CNG，则需要手动配置该库。

**如下所示使用 config plugin 是配置启动屏的推荐方式。** 其他方式现在被视为旧版做法，将在未来被移除。

### 带 config plugin 的 app.json 示例

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-splash-screen",
        {
          "backgroundColor": "#232323",
          "image": "./assets/splash-icon.png",
          "dark": {
            "image": "./assets/splash-icon-dark.png",
            "backgroundColor": "#000000"
          },
          "imageWidth": 200
        }
      ]
    ]
  }
}
```

### 可配置属性

| 名称 | 默认值 | 说明 |
| --- | --- | --- |
| `backgroundColor` | `#ffffff` | 表示启动屏背景色的十六进制颜色字符串。 |
| `image` | `undefined` | 将在启动屏上显示的图片文件的路径。这应该是你的应用图标或 logo。 |
| `enableFullScreenImage_legacy` | `false` | 仅适用于：iOS。启用该属性后可以使用全屏图片作为启动屏。这是为了帮助从旧版启动屏配置过渡，未来会被移除。 |
| `dark` | `undefined` | 一个对象，包含在设备处于深色模式时配置启动屏的属性。 |
| `imageWidth` | `100` | 图片的宽度。 |
| `android` | `undefined` | 一个对象，包含在 Android 上配置启动屏的属性。 |
| `ios` | `undefined` | 一个对象，包含在 iOS 上配置启动屏的属性。 |
| `resizeMode` | `undefined` | 决定图片如何缩放以适配 `imageWidth` 定义的容器。可能的值：`contain`、`cover` 或 `native`。 |

#### 你是在已有的 React Native 应用中使用该库吗？

参见 [`expo-splash-screen` 仓库中的安装说明](https://github.com/expo/expo/tree/main/packages/expo-splash-screen#-installation-in-bare-react-native-projects)了解如何配置原生工程。

### 为启动屏添加动画

`SplashScreen` 提供了开箱即用的淡出动画。可以使用 `setOptions` 方法进行配置。

```tsx
SplashScreen.setOptions({
  duration: 1000,
  fade: true,
});
```

如果你希望使用自定义动画，参见 [`with-splash-screen`](https://github.com/expo/examples/tree/master/with-splash-screen) 示例，了解如何为启动屏应用任意动画。你可以通过运行 `npx create-expo-app --example with-splash-screen` 从该示例初始化新项目。

## API

```tsx
import * as SplashScreen from 'expo-splash-screen';
```

## Props

### `android`

支持的平台：Android。

可选 • 类型：[Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<AndroidSplashConfig\>

用于在 Android 上配置启动屏的属性。

### `backgroundColor`

支持的平台：Android、iOS、tvOS。

可选 • 类型：`string` • 默认：`"#ffffff"`

启动屏背景的十六进制颜色。

### `dark`

支持的平台：Android、iOS、tvOS。

可选 • 类型：`{ backgroundColor: string, image: string }`

用于在深色模式下配置启动屏的属性。

### `enableFullScreenImage_legacy`

支持的平台：Android、iOS、tvOS。

可选 • 类型：`boolean` • 默认：`false`

是否使用全屏图片作为启动屏。旧版过渡辅助项，将被移除。

### `image`

支持的平台：Android、iOS、tvOS。

可选 • 类型：`string`

启动屏上显示的图片路径。

### `imageWidth`

支持的平台：Android、iOS、tvOS。

可选 • 类型：`number` • 默认：`100`

图片的宽度。

### `ios`

支持的平台：iOS。

可选 • 类型：[Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<IOSSplashConfig\>

用于在 iOS 上配置启动屏的属性。

### `resizeMode`

支持的平台：Android、iOS、tvOS。

可选 • 字面量类型：`string` • 默认：`"contain"`

图片如何缩放。接受 `contain`、`cover`、`native`。

可接受的值为：`'contain'` | `'cover'` | `'native'`

## 方法

### `SplashScreen.hide()`

支持的平台：Android、iOS、tvOS。

立即隐藏原生启动屏。请注意确保隐藏启动屏时应用已有内容可以显示，否则可能会短暂出现空白屏幕。示例参见["用法"](./splash-screen.md#usage)一节。

返回：`void`

### `SplashScreen.hideAsync()`

支持的平台：Android、iOS、tvOS。

立即隐藏原生启动屏。提供该方法是出于向后兼容。示例参见["用法"](./splash-screen.md#usage)一节。

返回：`Promise<void>`

### `SplashScreen.preventAutoHideAsync()`

支持的平台：Android、iOS、tvOS。

让原生启动屏（在 `app.json` 中配置）保持可见，直到调用 `hideAsync`。

> **重要提示**：建议在全局作用域中调用它且不要 await，而不要放在 React 组件或 hook 中，否则可能调用得太晚，此时启动屏已被隐藏。

返回：`Promise<boolean>`

示例

```ts
import * as SplashScreen from 'expo-splash-screen';

SplashScreen.preventAutoHideAsync();

export default function App() {
 // ...
}
```

### `SplashScreen.setOptions(options)`

支持的平台：Android、iOS、tvOS。

| 参数 | 类型 |
| --- | --- |
| `options` | [SplashScreenOptions](./splash-screen.md#splashscreenoptions) |

  

配置启动屏的默认动画行为。

返回：`void`

## 类型

### `SplashScreenOptions`

支持的平台：Android、iOS、tvOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| duration(optional) | `number` | 淡出动画的持续时间，单位为毫秒。默认：`400` |
| fade(optional) | `boolean` | 支持的平台：iOS。是否以淡出动画隐藏启动屏。默认：`false` |
