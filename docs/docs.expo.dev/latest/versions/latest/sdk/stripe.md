---
source_url: https://docs.expo.dev/versions/latest/sdk/stripe
source_hash: sha256:dc9f3d21f218d513c601cfeb247a50ed25b83b6365412160e0191ae982171adc
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# @stripe/stripe-react-native

一个提供原生 API 访问以集成 Stripe 支付的库。

Android、iOS，已包含在 Expo Go 中

推荐版本：0.81.0

Expo 支持 [`@stripe/stripe-react-native`](https://github.com/stripe/stripe-react-native)，它让你可以用 React Native 和 Expo 在原生 Android 和 iOS 应用中构建令人愉悦的支付体验。此库提供功能强大且可自定义的 UI 屏幕和元素，开箱即可用于收集用户的支付详情。

> 正在从 Expo 的 `expo-payments-stripe` 模块迁移？[了解如何过渡到新的 `@stripe/stripe-react-native` 库](https://github.com/expo/fyi/blob/main/payments-migration-guide.md#how-to-migrate-from-expo-payments-stripe-to-the-new-stripestripe-react-native-library)。

[观看：通用全栈 Expo Stripe 支付集成](https://www.youtube.com/watch?v=J0tyxUV_omY) — 在面向 Android、iOS 和 web 的通用 Expo 应用中集成 Stripe 支付的完整演示。

## 安装

每个 Expo SDK 版本都需要特定版本的 `@stripe/stripe-react-native`。版本对应关系见 [Stripe CHANGELOG](https://github.com/stripe/stripe-react-native/blob/master/CHANGELOG.md)。要为你的 Expo SDK 版本自动安装正确版本，请运行：

```sh
# npm
npx expo install @stripe/stripe-react-native

# yarn
yarn expo install @stripe/stripe-react-native

# pnpm
pnpm expo install @stripe/stripe-react-native

# bun
bun expo install @stripe/stripe-react-native
```

如果你要在[现有 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。然后按该库 README 或文档中提供的[安装说明](https://github.com/stripe/stripe-react-native)操作。

### 配置插件设置（可选）

如果你使用 Expo Build，大部分 Stripe 配置都可以通过 `@stripe/stripe-react-native` 的[配置插件](https://docs.expo.dev/config-plugins/introduction.md)完成。配置时，只需把配置插件加入 **app.json** 或 **app.config.js** 的 `plugins` 数组，如下所示，然后重新构建应用。

```json app.json
{
  "expo": {
    ... 
    "plugins": [
      [
        "@stripe/stripe-react-native",
        {
          "merchantIdentifier": string | string [],
          "enableGooglePay": boolean
        }
      ]
    ],
  }
}
```

-   **merchantIdentifier**：仅 iOS。这是[在这里获取的 Apple 商户 ID](https://docs.stripe.com/apple-pay?platform=react-native)。否则 Apple Pay 将无法按预期工作。如果你有多个 merchantIdentifier，可以把它们放在一个数组里设置。
-   **enableGooglePay**：仅 Android。布尔值，表示是否启用 Google Pay。默认为 `false`。

## 示例

试用 Stripe 只需几秒钟。在你的设备上连接[这个 Snack](https://snack.expo.dev/@charliecruzan/stripe-react-native-example?platform=mydevice) 即可。

在底层，该示例连接到一个 Glitch 服务器来处理支付。

## 用法

关于用法信息和详细文档，请见以下资源：

-   [Stripe 的 React Native SDK 参考](https://stripe.dev/stripe-react-native/api-reference/index.html)
-   [Stripe 的 React Native GitHub 仓库](https://github.com/stripe/stripe-react-native)
-   [Stripe 的 React Native 示例应用](https://github.com/stripe/stripe-react-native/tree/master/example)

### 常见问题

#### 浏览器弹窗没有重定向回我的应用

如果你依赖重定向，就需要给 `initStripe` 传入 `urlScheme`。为确保始终使用正确的 `urlScheme`，请传入：

```js
import * as Linking from 'expo-linking';
import Constants from 'expo-constants';

urlScheme:
  Constants.appOwnership === 'expo'
    ? Linking.createURL('/--/')
    : Linking.createURL(''),
```

[`Linking.createURL()`](./linking.md#createurloptions) 会确保你使用正确的 scheme，无论运行在 Expo Go 还是生产应用中。在 Expo Go 中 `'/--/'` 是必需的，因为它表示其后的子串对应深度链接路径，而不是应用本身路径的一部分。

#### iOS 上的 PaymentSheet 本地化

在 Android 上，`PaymentSheet` 的翻译会根据设备的语言设置自动检测。

在 iOS 上，你必须在应用配置的 [`ios.infoPlist`](../config/app.md#infoplist) 下启用 `CFBundleAllowMixedLocalizations`，并用 `CFBundleLocalizations` 添加首选语言：

```json app.json
{
  "expo": {
    "ios": {
      "infoPlist": {
        "CFBundleAllowMixedLocalizations": true,
        "CFBundleLocalizations": ["fr"]
        ... 
      }
      ... 
    }
  }
}
```

## 限制

### Google Pay

[Expo Go](https://expo.dev/go) **不**支持 Google Pay。要使用 Google Pay，你必须创建[开发构建](https://docs.expo.dev/develop/development-builds/introduction.md#how-would-you-like-to-build-your-development-build)。这可以用 [Expo Build](https://docs.expo.dev/build/introduction.md) 完成，也可以在本地运行 `npx expo run:android`。

### Apple Pay

[Expo Go](https://expo.dev/go) **不**支持 Apple Pay。要使用 Apple Pay，你必须创建[开发构建](https://docs.expo.dev/develop/development-builds/introduction.md#how-would-you-like-to-build-your-development-build)。这可以用 [Expo Build](https://docs.expo.dev/build/introduction.md) 完成，也可以在本地运行 `npx expo run:ios`。
