---
source_url: https://docs.expo.dev/develop/user-interface/splash-screen-and-app-icon
source_hash: sha256:55e2988559d002ecf3d26c8065235bdd954b236871706232a3f74f3433967729
translated_at: 2026-12-05T10:28:55+08:00
translation_version: 1
---

# 启动画面与应用图标

了解如何为你的 Expo 项目添加启动画面和应用图标。

启动画面（splash screen）和应用图标是移动应用的基本元素，它们在应用的品牌形象和用户体验中起着重要作用。本指南介绍如何创建它们并添加到应用中。

## 启动画面

启动画面又称启动屏，是用户打开应用时看到的第一个屏幕，会一直显示到应用加载完成。你还可以用原生的 [SplashScreen API](https://docs.expo.dev/versions/latest/sdk/splash-screen.md) 控制启动画面何时消失。

[`expo-splash-screen`](https://docs.expo.dev/versions/latest/sdk/splash-screen.md) 内置了[配置插件](https://docs.expo.dev/config-plugins/introduction.md)，让你可以配置启动图标、背景色等属性。

> **不要用 Expo Go 或开发构建来测试启动画面**。Expo Go 会在启动画面显示期间渲染你的应用图标，从而干扰测试；开发构建包含 `expo-dev-client`，它有自己的启动画面，也可能造成冲突。**请改用[预览构建](https://docs.expo.dev/build/eas-json.md#preview-builds)或[生产构建](https://docs.expo.dev/build/eas-json.md#production-builds)**。

### 创建启动图标的图像

创建启动图标可以使用这个 [Figma 模板](https://www.figma.com/community/file/1637141012732584189)，它提供了 Android 和 iOS 图标与启动图像的最小设计方案。

**建议：**

-   使用 1024x1024 的图片。
-   使用 **.png** 文件。
-   使用透明背景。

### 将启动图标导出为 .png

创建好启动图标后，把它导出为 **.png** 并保存到 **assets/images** 目录。默认情况下 Expo 使用 **splash-icon.png** 作为文件名；如果你改动了启动画面文件名，下一步中也要相应修改。

> **注意：** **Expo 项目目前只支持 .png 图片**作为启动图标。如果使用其他图片格式，应用的生产构建会失败。

### 配置启动图标

打开应用配置文件，在 plugins 下设置以下属性：

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-splash-screen",
        {
          "backgroundColor": "#232323",
          "image": "./assets/images/splash-icon.png",
          "dark": {
            "image": "./assets/images/splash-icon-dark.png",
            "backgroundColor": "#000000"
          },
          "imageWidth": 200
        }
      ]
    ]
  }
}
```

要测试新的启动画面，可以构建应用用于[内部署分发](https://docs.expo.dev/tutorial/eas/internal-distribution-builds.md)或生产环境，参见 [Android](https://docs.expo.dev/tutorial/eas/android-production-build.md) 和 [iOS](https://docs.expo.dev/tutorial/eas/ios-production-build.md) 的指南。

[可配置的启动画面属性](https://docs.expo.dev/versions/latest/sdk/splash-screen.md#configurable-properties) — 了解 SplashScreen API 的可配置属性。

#### 为 Android 和 iOS 分别配置 expo-splash-screen 属性

[`expo-splash-screen`](https://docs.expo.dev/versions/latest/sdk/splash-screen.md) 还支持通过 `android` 和 `ios` 属性为特定平台配置启动画面。见下例：

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-splash-screen",
        {
          "ios": {
            "backgroundColor": "#ffffff",
            "image": "./assets/images/splash-icon.png",
            "resizeMode": "cover"
          },
          "android": {
            "backgroundColor": "#0c7cff",
            "image": "./assets/images/splash-android-icon.png",
            "imageWidth": 150
          }
        }
      ]
    ]
  }
}
```

#### 你没有使用 prebuild？

如果你的应用不使用 [Expo Prebuild](https://docs.expo.dev/more/glossary-of-terms.md#prebuild) 生成原生 **android** 和 **ios** 目录，那么应用配置中的改动不会生效。更多信息见[如何手动自定义配置](https://github.com/expo/expo/tree/main/packages/expo-splash-screen#-installation-in-bare-react-native-projects)。

#### 排查：iOS 上新的启动画面没有出现

在 SDK 52 及更早版本中，iOS 开发构建的启动屏有时会在多次构建之间保留缓存，导致难以测试新图片。Apple 建议在重新构建前清除 _derived data_ 目录，可以用 Expo CLI 运行：

```sh
# npm
npx expo run:ios --no-build-cache

# yarn
yarn expo run:ios --no-build-cache

# pnpm
pnpm expo run:ios --no-build-cache

# bun
bun expo run:ios --no-build-cache
```

更多信息见 [Apple 关于测试启动屏的指南](https://developer.apple.com/documentation/technotes/tn3118-debugging-your-apps-launch-screen)。

## 应用图标

应用图标是用户在设备主屏幕和应用商店中看到的应用标识。Android 和 iOS 各有不同且严格的要求。

### 创建应用图标

创建应用图标可以使用这个 [Figma 模板](https://www.figma.com/community/file/1637141012732584189)，它提供了 Android 和 iOS 图标与启动图像的最小设计方案。

### 将图标图片导出为 .png

创建好应用图标后，把它导出为 **.png** 并保存到 **assets/images** 目录。默认情况下 Expo 使用 **icon.png** 作为文件名；如果你使用了其他文件名，下一步中也要相应修改。

### 在应用配置中添加图标

打开应用配置，把本地路径作为 [`icon`](https://docs.expo.dev/versions/latest/config/app.md#icon) 属性的值，指向新的应用图标：

```json app.json
{
  "icon": "./assets/images/icon.png"
}
```

#### Android 与 iOS 的自定义配置技巧

#### Android

通过 [`android.adaptiveIcon`](https://docs.expo.dev/versions/latest/config/app.md#adaptiveicon) 属性可以进一步自定义 Android 图标，它会覆盖前面提到的两项设置。

Android 自适应图标由两个独立的图层组成——前景图像，以及背景色或背景图像。这让系统可以把图标裁剪成不同形状，并支持视觉效果。在 Android 13 及更高版本上，系统支持主题化应用图标，它会根据壁纸和主题来确定由设备主题设定的配色。

你提供的设计应遵循启动器图标的 [Android 自适应图标指南](https://developer.android.com/develop/ui/compose/system/icon_design_adaptive)。同时你还应该：

-   使用 **.png** 文件。
-   用 `android.adaptiveIcon.foregroundImage` 属性指定前景图像的路径。
-   用 `android.adaptiveIcon.monochromeImage` 属性指定单色图像的路径。
-   默认背景色为白色；要指定其他背景色，使用 `android.adaptiveIcon.backgroundColor` 属性；也可以用 `android.adaptiveIcon.backgroundImage` 属性指定背景图像。请确保背景图像与前景图像尺寸相同。

你可能还想为不支持自适应图标的旧 Android 设备提供单独的图标，这可以通过 `android.icon` 属性完成。这个单独的图标由前景层和背景层组合而成。

> 请参阅 [Apple 最佳实践](https://developer.apple.com/design/human-interface-guidelines/app-icons/#Best-practices)，确保图标看起来专业，例如在不同壁纸上测试图标、避免在产品字标旁放文字。请提供至少 512x512 像素的图标。

#### iOS

[Icon Composer](https://www.youtube.com/watch?v=RZ_QMym3adw) — 了解如何使用新的 Icon Composer 为 Expo 项目创建应用图标。

在 iOS 上，应用图标应遵循 [Apple 人机界面指南](https://developer.apple.com/design/human-interface-guidelines/app-icons/)。你可以用 [Icon Composer](https://developer.apple.com/icon-composer/) 应用创建应用图标，它会输出一个 **.icon** 目录，你可以把它放进项目的 **assets** 目录，然后在应用配置中提供该目录的路径。深色模式支持在 Icon Composer 中处理，因此用这种方式时无需另外提供变体。

> **注意：** 通过 `ios.icon` 提供 Icon Composer 的 **.icon** 目录**从 SDK 54 起**受支持。

```json app.json
{
  "expo": {
    "ios": {
      "icon": "./assets/app.icon"
    }
  }
}
```

另一种方式是仍然提供图片，这种老做法依旧受支持。此时你应该：

-   使用 **.png** 文件。
-   1024x1024 是不错的尺寸。如果你的 Expo 项目是用 `npx create-expo-app` 创建的，[Expo Build](https://docs.expo.dev/build/setup.md) 会为你生成其他尺寸；如果是[现有 React Native 项目](https://docs.expo.dev/bare/overview.md)，则需要自行生成各尺寸图标。Expo Build 生成的最大尺寸为 1024x1024。
-   图标必须是严格的正方形，例如 1023x1024 的图标是不合法的。
-   确保图标填满整个正方形，没有圆角或其他透明像素，系统会在合适的时候对图标做遮罩。
-   可以用 `ios.icon` 为各种系统外观（例如深色、着色）指定不同的图标。一旦指定，它会覆盖应用配置文件顶层的 icon 键。见下例：

```json app.json
{
  "expo": {
    "ios": {
      "icon": {
        "dark": "./assets/images/ios-dark.png",
        "light": "./assets/images/ios-light.png",
        "tinted": "./assets/images/ios-tinted.png"
      }
    }
  }
}
```
