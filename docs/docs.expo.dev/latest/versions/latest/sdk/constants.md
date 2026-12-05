---
source_url: https://docs.expo.dev/versions/latest/sdk/constants
source_hash: sha256:444f0ccb3dbfec29306bf16fe99378d2de4a44d56dd8d87646c154cfa349dd8a
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Constants

一个 API，提供在应用安装的整个生命周期内保持不变的系统信息。

Android, iOS, tvOS, Web, Included in Expo Go

推荐版本：~58.0.16

`expo-constants` 提供在应用安装的整个生命周期内保持不变的系统信息。

你的应用可以读取这些值，但无法修改它们。其中一些值由设备与操作系统提供，例如 `Constants.deviceName` 和 `Constants.systemFonts`。`Constants.expoConfig` 包含你的[应用配置](../../../workflow/configuration.md#reading-configuration-values-in-your-app)的大部分内容。要把自己的值传给应用，请将它们添加到应用配置的 [`extra`](../../../workflow/configuration.md#extending-configuration) 字段，然后从 `Constants.expoConfig.extra` 读取。

与平台相关的值位于 `Constants.platform`。例如在 iOS 上，`Constants.platform.ios.buildNumber` 返回应用的构建号（在 Expo Go 中为 `null`）。其他设备与应用详情请使用 [`expo-device`](./device.md) 和 [`expo-application`](./application.md)。

## 安装

```sh
# npm
npx expo install expo-constants

# yarn
yarn expo install expo-constants

# pnpm
pnpm expo install expo-constants

# bun
bun expo install expo-constants
```

如果你要在[现有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保已在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## API

```js
import Constants from 'expo-constants';
```

## 类型

### `AndroidManifest`

支持的平台：Android。

类型：`Record<string, any>`，并扩展了：

| Property | Type | Description |
| --- | --- | --- |
| versionCode | `number` | 已废弃：请使用 expo-application 的 Application.nativeBuildVersion。由 app.json 中的 `android.versionCode` 设置的版本号。如果你在 Expo Go 中运行应用，该值为 `null`。 |

### `ClientScopingConfig`

支持的平台：Android、iOS、tvOS、Web。

类型：[ClientScopingConfig](./manifests.md#clientscopingconfig)

### `EASConfig`

支持的平台：Android、iOS、tvOS、Web。

类型：[EASConfig](./manifests.md#easconfig)

### `ExpoGoConfig`

支持的平台：Android、iOS、tvOS、Web。

类型：[ExpoGoConfig](./manifests.md#expogoconfig)

### `ExpoGoPackagerOpts`

支持的平台：Android、iOS、tvOS、Web。

类型：[ExpoGoPackagerOpts](./manifests.md#expogopackageropts)

### `IOSManifest`

支持的平台：iOS。

类型：`Record<string, any>`，并扩展了：

| Property | Type | Description |
| --- | --- | --- |
| buildNumber | `string \| null` | 此应用 **Info.plist** 中 `CFBundleVersion` 内嵌值所指定的构建号。在独立应用中，你可以通过 **app.json** 中的 `ios.buildNumber` 值设置它。这可能与 `Constants.expoConfig.ios.buildNumber` 中的值不同，因为 manifest 可以被更新，而该值对于某个给定的原生二进制永远不会改变。如果你在 Expo Go 中运行应用，该值为 `null`。 |
| model | `string \| null` | 已废弃：已移至 expo-device 的 Device.modelName。此设备的可读型号名称。例如，如果可以确定则为 `"iPhone 7 Plus"`，否则为 `null`。 |
| platform | `string` | 已废弃：请使用 expo-device 的 Device.modelId。此设备的 Apple 内部型号标识符。示例：`iPhone1,1` |
| systemVersion | `string` | 已废弃：请使用 expo-device 的 Device.osVersion。此设备上运行的 iOS 版本。示例：`10.3` |
| userInterfaceIdiom | [UserInterfaceIdiom](./constants.md#userinterfaceidiom) | 已废弃：请使用 expo-device 的 Device.getDeviceTypeAsync()。当前设备的用户界面惯用类型，例如应用是运行在 iPhone、iPad、Mac 还是 Apple TV 上。 |

### `Manifest`

支持的平台：Android、iOS、tvOS、Web。

类型：[ExpoUpdatesManifest](./manifests.md#expoupdatesmanifest)

### `ManifestAsset`

支持的平台：Android、iOS、tvOS、Web。

类型：[ManifestAsset](./manifests.md#manifestasset)

### `ManifestExtra`

支持的平台：Android、iOS、tvOS、Web。

类型：[ManifestExtra](./manifests.md#manifestextra)

### `NativeConstants`

支持的平台：Android、iOS、tvOS、Web。

类型：`Record<string, any>`，并扩展了：

| Property | Type | Description |
| --- | --- | --- |
| appOwnership | [AppOwnership](./constants.md#appownership) \| null | 已废弃：请改用 Constants.executionEnvironment。在 Expo Go 中运行时返回 `expo`，否则返回 `null`。 |
| debugMode | `boolean` | 当应用以 debug 模式（`__DEV__`）运行时返回 `true`，否则返回 `false`。 |
| deviceName(optional) | `string` | 设备类型的可读名称。 |
| deviceYearClass | `number \| null` | 已废弃：已移至 expo-device 的 Device.deviceYearClass。此设备的[设备年份分级](https://github.com/facebook/device-year-class)。 |
| easConfig | [EASConfig](./manifests.md#easconfig) \| null | 使用 Expo Services 时填充的标准 Expo Services 配置对象。 |
| executionEnvironment | [ExecutionEnvironment](./constants.md#executionenvironment) | 返回当前执行环境。 |
| experienceUrl | `string` | - |
| expoConfig | [ExpoConfig](https://github.com/expo/expo/blob/main/packages/%40expo/config-types/src/ExpoConfig.ts) & { hostUri: string } \| null | 解析后的[应用配置](../../../workflow/configuration.md#reading-configuration-values-in-your-app)，不包含 `android.config` 和 `ios.config` 这类被公共配置过滤掉的字段。在构建产物中，这是构建时内嵌的配置。当应用运行更新时，这是随该更新而来的配置。在开发期间，这是开发服务器提供的配置。要打印你项目的配置，请运行 `npx expo config --type public`。 |
| expoGoConfig | [ExpoGoConfig](./manifests.md#expogoconfig) \| null | 在 Expo Go 中运行时填充的标准 Expo Go 配置对象。 |
| expoRuntimeVersion | `string \| null` | 仅在 web 上可能为 null。 |
| expoVersion | `string \| null` | 当前运行的 Expo Go 应用的版本字符串。在现有 React Native 项目和 web 上返回 `null`。 |
| getWebViewUserAgentAsync | () => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<string \| null\> | 获取此设备上运行的 web view 在发送请求时使用的 user agent 字符串。它与你可能在 JS `fetch` 请求中提供的 user agent 很可能不同。 |
| intentUri(optional) | `string` | - |
| isDetached(optional) | `boolean` | - |
| isHeadless | `boolean` | 如果应用以 headless 模式运行则返回 `true`，否则返回 `false`。 |
| linkingUri | `string` | - |
| manifest2 | [ExpoUpdatesManifest](./manifests.md#expoupdatesmanifest) \| null | 使用来自远程源的现代 Expo Updates（例如使用 Expo Update 的应用）的 Expo 应用的 manifest。访问 Expo 配置对象应使用 `Constants.expoConfig`。 |
| platform(optional) | [PlatformManifest](./constants.md#platformmanifest) | 返回特定平台的 manifest 对象。注意：它与 manifest 和 manifest2 是不同的东西。 |
| sessionId | `string` | 一个在当前应用会话内唯一的字符串。不同应用之间以及同一应用的多次启动之间都不同。 |
| statusBarHeight | `number` | 设备的默认状态栏高度。不考虑使用位置跟踪或通话进行中的变化。 |
| systemFonts | `string[]` | 当前设备上可用系统字体名称的列表。 |
| systemVersion(optional) | `number` | - |

### `PlatformManifest`

支持的平台：Android、iOS、tvOS、Web。

类型：`Record<string, any>`，并扩展了：

| Property | Type | Description |
| --- | --- | --- |
| android(optional) | [AndroidManifest](./constants.md#androidmanifest) | - |
| detach(optional) | `{ scheme: string }` | - |
| developer(optional) | `string` | - |
| hostUri(optional) | `string` | - |
| ios(optional) | [IOSManifest](./constants.md#iosmanifest) | - |
| scheme(optional) | `string` | - |
| web(optional) | [WebManifest](./constants.md#webmanifest) | - |

### `WebManifest`

支持的平台：Web。

类型：`Record<string, any>`

## 枚举

### `AppOwnership`

支持的平台：Android、iOS、tvOS、Web。

> **已废弃：**请改用 [`Constants.executionEnvironment`](./constants.md#executionenvironment)。

#### `Expo`

`AppOwnership.Expo = "expo"`

体验正运行在 Expo Go 应用内。

### `ExecutionEnvironment`

支持的平台：Android、iOS、tvOS、Web。

标识应用的 JavaScript bundle 当前运行在哪里。

#### `Bare`

`ExecutionEnvironment.Bare = "bare"`

一个包含原生工程目录、并由你在[现有 React Native 项目](https://docs.expo.dev/bare/overview.md)中直接维护的项目。

#### `Standalone`

`ExecutionEnvironment.Standalone = "standalone"`

使用或不使用 Expo Build 创建的生产/发布构建。

#### `StoreClient`

`ExecutionEnvironment.StoreClient = "storeClient"`

Expo Go，或用 `expo-dev-client` 构建的开发构建。

### `UserInterfaceIdiom`

支持的平台：Android、iOS、tvOS、Web。

当前支持的值为 `handset`、`tablet`、`desktop` 和 `tv`。CarPlay 会显示为 `unsupported`。

#### `Desktop`

`UserInterfaceIdiom.Desktop = "desktop"`

#### `Handset`

`UserInterfaceIdiom.Handset = "handset"`

#### `Tablet`

`UserInterfaceIdiom.Tablet = "tablet"`

#### `TV`

`UserInterfaceIdiom.TV = "tv"`

#### `Unsupported`

`UserInterfaceIdiom.Unsupported = "unsupported"`
