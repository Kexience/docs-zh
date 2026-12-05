---
source_url: https://docs.expo.dev/versions/latest/sdk/storereview
source_hash: sha256:af61efde08db2c6e8029d5031caab532bea0381b8d11d70390fb9c2226abeea9
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo StoreReview

一个提供用于应用内评价的原生 API 访问的库。

Android、iOS，包含在 Expo Go 中

推荐版本：~58.0.3

`expo-store-review` 是一个库，在 Android 5+ 上提供对 `ReviewManager` API 的访问，在 iOS 上提供对 `SKStoreReviewController` API 的访问。它让你可以在不离开应用的情况下请求用户为应用评分。

图片：商店评价 API 在 iOS 上运行时的截图

## 安装

```sh
# npm
npx expo install expo-store-review

# yarn
yarn expo install expo-store-review

# pnpm
pnpm expo install expo-store-review

# bun
bun expo install expo-store-review
```

如果要在[已有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 用法

使用该 API 时，请务必遵循 iOS 的[人机界面指南](https://developer.apple.com/design/human-interface-guidelines/ratings-and-reviews)和 Android 的[指南](https://developer.android.com/guide/playcore/in-app-review#when-to-request)。

**具体来说：**

-   不要从按钮中调用 `StoreReview.requestReview()`——而应尝试在用户完成应用中的某些标志性交互之后再调用它。
-   不要频繁打扰用户。
-   当用户正在做对时间敏感的事情（例如导航）时，不要请求评价。
-   在展示评分按钮或卡片之前或期间，不要向用户提出任何问题。

### 撰写评价

#### Android

Android 上没有等价的跳转方式，你仍然可以使用查询参数 `showAllReviews=true` 打开 Play 商店的评价区，如下所示：

```ts Android Play Store example
const androidPackageName = 'host.exp.exponent';
// Open the Android Play Store in the browser -> redirects to Play Store on Android
Linking.openURL(
  `https://play.google.com/store/apps/details?id=${androidPackageName}&showAllReviews=true`
);
// Open the Android Play Store directly
Linking.openURL(`market://details?id=${androidPackageName}&showAllReviews=true`);
```

#### iOS

通过使用查询参数 `action=write-review`，你可以把应用用户跳转到 iOS App Store 中某个应用的 **"Write a Review"** 界面。例如：

```ts iOS App Store example
const itunesItemId = 982107779;
// Open the iOS App Store in the browser -> redirects to App Store on iOS
Linking.openURL(`https://apps.apple.com/app/apple-store/id${itunesItemId}?action=write-review`);
// Open the iOS App Store directly
Linking.openURL(
  `itms-apps://itunes.apple.com/app/viewContentsUserReviews/id${itunesItemId}?action=write-review`
);
```

## API

```js
import * as StoreReview from 'expo-store-review';
```

## 方法

### `StoreReview.hasAction()`

支持的平台：Android、iOS。

返回：`Promise<boolean>`

如果 `StoreReview.requestReview()` 能够将用户引导至某种商店评价流程，该 Promise 兑现为 `true`。如果应用配置（`app.json`）中不包含商店 URL，且原生商店评价能力不可用，那么该 Promise 将兑现为 `false`。

示例

```ts
if (await StoreReview.hasAction()) {
  // you can call StoreReview.requestReview()
}
```

### `StoreReview.isAvailableAsync()`

支持的平台：Android、iOS。

判断该平台是否具备使用 `StoreReview.requestReview()` 的能力。

返回：`Promise<boolean>`

返回一个兑现值为 `boolean` 的 Promise，具体取决于平台：

-   在 iOS 上，除非应用通过 TestFlight 分发，否则会解析为 `true`。
-   在 Android 上，如果设备运行 Android 5.0+，则会解析为 `true`。
-   在 Web 上，会解析为 `false`。

### `StoreReview.requestReview()`

支持的平台：Android、iOS。

在理想情况下，这会打开一个原生模态框，让用户选择星级评分，然后该评分会应用到 App Store，而无需离开应用。如果设备运行的 Android 版本低于 5.0，则会尝试获取商店 URL 并将用户引导到该地址。

返回：`Promise<void>`

### `StoreReview.storeUrl()`

支持的平台：Android、iOS。

它使用 `Constants` API 在 iOS 上获取 `Constants.expoConfig.ios.appStoreUrl`，在 Android 上获取 `Constants.expoConfig.android.playStoreUrl`。

在 Web 上，这会返回 `null`。

返回：`string | null`

## 错误码

### `ERR_STORE_REVIEW_FAILED`

当商店评价请求未成功时会出现该错误。
