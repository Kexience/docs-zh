---
source_url: https://docs.expo.dev/versions/latest/sdk/application
source_hash: sha256:ef1d648be559c6cefadcd9a78db71bd73cc91c4e333f0928c7698d1b09d48dea
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo 应用

一个通用库，在运行时提供原生应用的 ID、应用名称与构建版本信息。

Android、iOS、tvOS、Web，已包含在 Expo Go 中

推荐版本：~58.1.2

`expo-application` 在运行时提供原生应用的 ID、应用名称与构建版本等实用信息。

## 安装

```sh
# npm
npx expo install expo-application

# yarn
yarn expo install expo-application

# pnpm
pnpm expo install expo-application

# bun
bun expo install expo-application
```

如果你要在[现有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## API

```js
import * as Application from 'expo-application';
```

## 常量

### `Application.applicationId`

支持的平台：Android、iOS、tvOS、Web。

类型：`string | null`

应用的 ID。在 Android 上这是应用 ID，在 iOS 上这是 bundle ID，在 Web 上该值为 `null`。

示例

`"com.cocoacasts.scribbles"`, `"com.apple.Pages"`

### `Application.applicationName`

支持的平台：Android、iOS、tvOS、Web。

类型：`string | null`

展示给用户的应用名称，即在设备主屏幕或桌面上显示在应用图标旁边的名称。在 Android 和 iOS 上该值是 `string`，除非无法获取名称，此时该值为 `null`。在 Web 上该值为 `null`。

示例

`"Expo"`, `"Yelp"`, `"Instagram"`

### `Application.nativeApplicationVersion`

支持的平台：Android、iOS、tvOS、Web。

类型：`string | null`

原生应用的可读版本号，可显示在应用商店中。在构建原生应用时，Android 上该值是 app config 中 `version` 设定的版本名，iOS 上该值是 `Info.plist` 中 `CFBundleShortVersionString` 的值。在 Web 上该值为 `null`。

示例

`"2.11.0"`

### `Application.nativeBuildVersion`

支持的平台：Android、iOS、tvOS、Web。

类型：`string | null`

原生应用的内部构建版本号，应用商店可用它来区分不同的二进制包。在构建原生应用时，Android 上该值是 app config 中 `android.versionCode` 设定的版本代码，iOS 上该值是 `Info.plist` 中的 `CFBundleVersion`（独立应用中由 app config 的 `ios.buildNumber` 值设定）。在 Web 上该值为 `null`。在 Android 和 iOS 上返回类型为 `string`。

示例

`"114"`

## 方法

### `Application.getAndroidId()`

支持的平台：Android。

获取 [`Settings.Secure.ANDROID_ID`](https://developer.android.com/reference/android/provider/Settings.Secure.html#ANDROID_ID) 的值。这是一个十六进制 `string`，对每组应用签名密钥、用户与设备组合都是唯一的。如果设备被恢复出厂设置，或 APK 签名密钥发生变化，该值可能会改变。关于 Android 8.0（API level 26）及更高版本中平台如何处理 `ANDROID_ID` 的更多信息，请参阅 [Android 8.0 行为变更](https://developer.android.com/about/versions/oreo/android-8.0-changes.html#privacy-all)。在 iOS 和 Web 上，此函数不可用。

> 在低于 Android 8.0（API level 26）的平台版本中，该值在用户设备的整个生命周期内保持不变。更多信息请参阅 [ANDROID_ID](https://developer.android.com/reference/android/provider/Settings.Secure.html#ANDROID_ID) 官方文档。

返回：`string`

示例

```ts
Application.getAndroidId();
// "dd96dec43fb81c97"
```

### `Application.getAppleStoreEnvironmentAsync()`

支持的平台：iOS、tvOS。

获取当前运行构建所在的 App Store 环境。与 [`getIosApplicationReleaseTypeAsync`](./application.md#applicationgetiosapplicationreleasetypeasync) 不同（后者对 TestFlight 构建和 App Store 正式发布都报告 `APP_STORE`），此方法可以区分两者。在 Expo Go 中，它报告的是 Expo Go 自身所处的环境。

返回：`Promise<AppleAppStoreEnvironment>`

一个 `Promise`，完成时得到 [`AppleAppStoreEnvironment`](./application.md#appleappstoreenvironment)。

示例

```ts
if ((await Application.getAppleStoreEnvironmentAsync()) === 'sandbox') {
  // Show settings for TestFlight testers, App Review and development builds
}
```

### `Application.getInstallationTimeAsync()`

支持的平台：Android、iOS、tvOS、Web。

获取应用安装到设备上的时间，不计入后续更新。如果应用被卸载后重新安装，此方法返回重装的时间。

-   在 Android 上，此方法使用 [`PackageInfo.firstInstallTime`](https://developer.android.com/reference/android/content/pm/PackageInfo.html#firstInstallTime)。
-   在 iOS 上，此方法使用应用文档根目录的 [`NSFileCreationDate`](https://developer.apple.com/documentation/foundation/nsfilecreationdate?language=objc)。
-   在 Web 上，此方法返回 `null`。

返回：`Promise<Date>`

一个 `Promise`，完成时得到一个 `Date` 对象，表示应用安装到设备上的时间。

示例

```ts
await Application.getInstallationTimeAsync();
// 2019-07-18T18:08:26.121Z
```

### `Application.getInstallReferrerAsync()`

支持的平台：Android。

通过 Google Play 商店的 [`Install Referrer API`](https://developer.android.com/google/play/installreferrer) 获取已安装应用的来源方 URL。实际使用中，来源方 URL 可能并不是完整的绝对 URL。

返回：`Promise<string>`

一个 `Promise`，完成时得到一个 `string`，即已安装应用的来源方 URL。

示例

```ts
await Application.getInstallReferrerAsync();
// "utm_source=google-play&utm_medium=organic"
```

### `Application.getIosApplicationReleaseTypeAsync()`

支持的平台：iOS。

获取 iOS 应用的发布类型。

返回：`Promise<ApplicationReleaseType>`

一个 `Promise`，完成时得到 [`ApplicationReleaseType`](./application.md#applicationreleasetype)。

### `Application.getIosIdForVendorAsync()`

支持的平台：iOS。

获取 iOS 的 "identifier for vendor"（[IDFV](https://developer.apple.com/documentation/uikit/uidevice/1620059-identifierforvendor)）值，这是一个向应用厂商唯一标识设备的字符串 ID。此方法有时会返回 `nil`，此时应稍等片刻再调用一次。当设备在用户解锁之前被重启时，可能会出现这种情况。

如果当前应用厂商的所有应用都被卸载，操作系统会更改该厂商标识符。

返回：`Promise<string | null>`

一个 `Promise`，完成时得到一个 `string`，即应用的厂商 ID。同一厂商的应用会返回相同的 ID。关于厂商 ID 语义的更多信息，请参阅 Apple 的文档。

示例

```ts
await Application.getIosIdForVendorAsync();
// "68753A44-4D6F-1226-9C60-0050E4C00067"
```

### `Application.getIosPushNotificationServiceEnvironmentAsync()`

支持的平台：iOS。

获取当前的 [Apple 推送通知（APN）](https://developer.apple.com/documentation/bundleresources/entitlements/aps-environment?language=objc)服务环境。

返回：`Promise<PushNotificationServiceEnvironment>`

一个 `Promise`，完成时得到字符串 `'development'` 或 `'production'`，取决于当前 APN 环境；在模拟器上返回 `null`，因为模拟器不支持向 APNs 注册。

### `Application.getLastUpdateTimeAsync()`

支持的平台：Android。

获取应用最后一次从 Google Play 商店更新的时间。

返回：`Promise<Date>`

一个 `Promise`，完成时得到一个 `Date` 对象，表示应用最后一次通过 Google Play 商店更新的时间。

示例

```ts
await Application.getLastUpdateTimeAsync();
// 2019-07-18T21:20:16.887Z
```

## 类型

### `AppleAppStoreEnvironment`

支持的平台：iOS、tvOS。

字面量类型：`union`

对应 StoreKit 的 [`AppStore.Environment`](https://developer.apple.com/documentation/storekit/appstore/environment)，由应用的 [`AppTransaction.environment`](https://developer.apple.com/documentation/storekit/apptransaction/environment) 报告。

-   `'production'`：App Store 正式发布版本。
-   `'sandbox'`：TestFlight 构建、正在 App Store 审核中的构建，或开发、ad hoc、企业签名的构建。
-   `'xcode'`：在 Xcode 中使用 StoreKit 配置文件运行的应用。
-   `null`：StoreKit 未返回经过验证的应用交易，或返回此版本无法识别的环境。当模拟器没有 StoreKit 配置文件，或用户在 StoreKit 缓存交易数据之前处于离线状态或已退出 App Store 登录时，就会出现交易缺失的情况。

可接受的值为：`'production'` | `'sandbox'` | `'xcode'` | `null`

### `PushNotificationServiceEnvironment`

支持的平台：iOS。

字面量类型：`union`

对应原生 target 已注册 entitlements 中的 [`aps-environment`](https://developer.apple.com/documentation/bundleresources/entitlements/aps-environment) 键。

可接受的值为：`'development'` | `'production'` | `null`

## 枚举

### `ApplicationReleaseType`

支持的平台：iOS。

#### `UNKNOWN`

`ApplicationReleaseType.UNKNOWN = 0`

#### `SIMULATOR`

`ApplicationReleaseType.SIMULATOR = 1`

#### `ENTERPRISE`

`ApplicationReleaseType.ENTERPRISE = 2`

#### `DEVELOPMENT`

`ApplicationReleaseType.DEVELOPMENT = 3`

#### `AD_HOC`

`ApplicationReleaseType.AD_HOC = 4`

#### `APP_STORE`

`ApplicationReleaseType.APP_STORE = 5`

## 错误码

| Code | Description |
| --- | --- |
| `ERR_APPLICATION_PACKAGE_NAME_NOT_FOUND` | 由 `getInstallationTimeAsync` 和 `getLastUpdateTimeAsync` 抛出的错误码。当无法获取包信息或包名时可能会抛出。 |
| `ERR_APPLICATION_INSTALL_REFERRER_UNAVAILABLE` | 当前的 Play 商店应用不提供安装来源方 API，或者 Play 商店可能未安装。在未预装 Play 商店的 AVD 上测试时（例如 Google Pixel 3 和 Nexus 6），可能会出现此错误码。 |
| `ERR_APPLICATION_INSTALL_REFERRER_CONNECTION` | 无法建立到 Google Play 商店的连接。 |
| `ERR_APPLICATION_INSTALL_REFERRER_REMOTE_EXCEPTION` | 在与 Play 商店建立连接后抛出了 `RemoteException`。当托管远程对象的进程不再可用时（通常意味着进程崩溃）可能会发生这种情况。更多信息请参阅[关于 `RemoteException` 的 StackOverflow 回答](https://stackoverflow.com/questions/3156389/android-remoteexceptions-and-services)。 |
| `ERR_APPLICATION_INSTALL_REFERRER` | `getInstallReferrerAsync` 方法的通用默认错误码。当获取安装来源方时发生异常，而该异常不属于任何更具体的错误时，就会抛出此错误码。错误会同时附带 [`responseCode`](https://developer.android.com/reference/com/android/installreferrer/api/InstallReferrerClient.InstallReferrerResponse.html)。 |
| `ERR_APPLICATION_INSTALL_REFERRER_SERVICE_DISCONNECTED` | 与安装来源方服务的连接丢失。当尝试连接并设置安装来源方服务时连接断开，就会抛出此错误。更多信息请参阅 [Android 文档](https://developer.android.com/reference/com/android/installreferrer/api/InstallReferrerStateListener)。 |
