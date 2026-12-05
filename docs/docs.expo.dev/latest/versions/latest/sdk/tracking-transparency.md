---
source_url: https://docs.expo.dev/versions/latest/sdk/tracking-transparency
source_hash: sha256:a8cf8dff6404a7dd0b2ef5e63dd5ae17c928e382227bddc60993b9f4c90ed0ae
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo TrackingTransparency

一个用于跟踪应用用户并管理跟踪权限的库。

Android、iOS、tvOS，已包含在 Expo Go 中

推荐版本：~58.1.0

一个用于跟踪应用用户并管理跟踪权限的库。它提供对广告标识符的访问，并管理跟踪所需的权限。用于跟踪的数据示例包括电子邮箱地址、设备 ID、广告 ID 等。如果设备级别的"允许 App 请求跟踪"设置为关闭，该权限将被拒绝。务必把 `NSUserTrackingUsageDescription` 添加到你的 [**Info.plist**](../config/app.md#infoplist) 中，以说明将如何跟踪用户，否则你的应用会被 Apple 拒绝。

关于 Apple 的 App Tracking Transparency 框架的更多信息，请参阅他们的[文档](https://developer.apple.com/app-store/user-privacy-and-data-use/)。

## 安装

```sh
# npm
npx expo install expo-tracking-transparency

# yarn
yarn expo install expo-tracking-transparency

# pnpm
pnpm expo install expo-tracking-transparency

# bun
bun expo install expo-tracking-transparency
```

如果你要在[现有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 在 app config 中配置

如果你的项目使用了 config plugin（[持续原生生成（CNG）](../../../workflow/continuous-native-generation.md)），你可以用 `expo-tracking-transparency` 内置的 [config plugin](https://docs.expo.dev/config-plugins/introduction.md) 来配置它。该插件允许你配置多种无法在运行时设置、且需要重新构建应用二进制包才能生效的属性。如果你的应用**没有**使用 CNG，那么你需要手动配置该库。

### 带 config plugin 的 app.json 示例

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-tracking-transparency",
        {
          "userTrackingPermission": "This identifier will be used to deliver personalized ads to you."
        }
      ]
    ]
  }
}
```

### 可配置属性

| Name | Default | Description |
| --- | --- | --- |
| `userTrackingPermission` | `"Allow this app to collect app-related data that can be used for tracking you or your device."` | 仅适用于：iOS。设置 **Info.plist** 中的 iOS `NSUserTrackingUsageDescription` 权限提示文案。 |

要本地化这条 iOS 权限提示，请保持 `userTrackingPermission` 为默认值，并在每个[语言文件](https://docs.expo.dev/guides/localization.md#translating-app-metadata)的 `ios` 对象中添加 `NSUserTrackingUsageDescription`。Expo 会在 prebuild 期间把本地化后的值写入 **InfoPlist.strings**。

#### 你是在现有 React Native 应用中使用该库吗？

如果你没有使用持续原生生成（Continuous Native Generation，[CNG](../../../workflow/continuous-native-generation.md)）（即在手动维护原生 **android** 和 **ios** 项目），那么你需要在原生项目中配置以下权限：

-   在 Android 上，为你的项目的 **android/app/src/main/AndroidManifest.xml** 添加 `com.google.android.gms.permission.AD_ID` 权限。
    
    ```xml
    <uses-permission android:name="com.google.android.gms.permission.AD_ID"/>
    ```
    
-   在 iOS 上，为你的项目的 **ios/[app]/Info.plist** 添加 `NSUserTrackingUsageDescription` 键：
    
    ```xml
    <key>NSUserTrackingUsageDescription</key>
    <string>Your custom usage description string here.</string>
    ```
    

## 用法

```jsx Basic tracking transparency usage
import { useEffect } from 'react';
import { Text, StyleSheet, View } from 'react-native';
import { requestTrackingPermissionsAsync } from 'expo-tracking-transparency';

export default function App() {
  useEffect(() => {
    (async () => {
      const { status } = await requestTrackingPermissionsAsync();
      if (status === 'granted') {
        console.log('Yay! I have user permission to track data');
      }
    })();
  }, []);

  return (
    <View style={styles.container}>
      <Text>Tracking Transparency Module Example</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    alignItems: 'center',
    justifyContent: 'center',
  },
});
```

## API

```ts
import * as ExpoTrackingTransparency from 'expo-tracking-transparency';
```

## Hooks

### `useTrackingPermissions(options)`

支持的平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `options`(optional) | `PermissionHookOptions<object>` |

  

检查权限，或请求用户授权或拒绝访问可用于跟踪该用户或设备的应用相关数据。用于跟踪的数据示例包括电子邮箱地址、设备 ID、广告 ID 等。在 iOS 上，如果用户拒绝该权限，任何尝试收集 IDFA 的操作都会返回一串 0。

系统会记住用户的选择，除非用户在设备上卸载并重新安装该应用，否则不会再次弹出提示。

在 Android 上，此方法始终返回权限已授予。

返回：`[PermissionResponse | null, RequestPermissionMethod<PermissionResponse>, GetPermissionMethod<PermissionResponse>]`

示例

```ts
const [status, requestPermission] = useTrackingPermissions();
```

## 方法

### `getAdvertisingId()`

支持的平台：Android、iOS、tvOS。

获取广告 ID，这是一个仅用于广告目的的 UUID 字符串。可将该字符串用于频次控制、归因、转化事件、估算独立用户数、广告欺诈检测和调试。

作为最佳实践，不要存储广告 ID。相反，每次应用需要使用广告 ID 时都调用此函数。用户随时可以在系统设置中更改是否允许应用跟踪，并重置其广告 ID。请使用 [`getTrackingPermissionsAsync()`](./tracking-transparency.md#gettrackingpermissionsasync) 检查你应用的授权情况，以判断用户的意图。

在 Android 上，此函数返回 "Android Advertising ID"（[AAID](https://developers.google.com/android/reference/com/google/android/gms/ads/identifier/AdvertisingIdClient.Info#public-string-getid)）。在支持多用户（包括访客用户）的 Android 设备上，你的应用在同一台设备上可能获得不同的广告 ID。这些不同的 ID 对应当前可能登录在该设备上的不同用户。更多信息请参阅 Google 的文档：[获取可由用户重置的广告 ID](https://developer.android.com/training/articles/ad-id)。

在 iOS 上，此函数返回 "Identifier for Advertisers"（[IDFA](https://developer.apple.com/documentation/adsupport/asidentifiermanager/advertisingidentifier)），即每台设备唯一的字符串。你的应用必须先使用 [`requestTrackingPermissionsAsync()`](./tracking-transparency.md#requesttrackingpermissionsasync) 请求跟踪授权，才能获取该广告标识符。

返回：`string | null`

返回一个 UUID `string` 或 `null`。在以下情况下会返回 null：

-   在 Android 上，当系统的[限制广告跟踪设置](https://support.google.com/googleplay/android-developer/answer/6048248)已启用（应用用户已选择退出广告个性化）
-   在 iOS 模拟器中，无论任何设置
-   在 iOS 上，如果你没有通过 [`requestTrackingPermissionsAsync()`](./tracking-transparency.md#requesttrackingpermissionsasync) 获得权限
-   在 iOS 上，如果你已请求权限但用户拒绝
-   在 iOS 上，当描述文件或配置限制了对广告标识符的访问，例如用户关闭了系统级的"允许 App 请求跟踪"设置

示例

```ts
ExpoTrackingTransparency.getAdvertisingId();
// "E9228286-4C4E-4789-9D95-15827DCB291B"
```

### `getTrackingPermissionsAsync()`

支持的平台：Android、iOS、tvOS。

检查用户是否已授权应用访问可用于跟踪该用户或设备的应用相关数据。更多细节参见 `requestTrackingPermissionsAsync`。

在 Android 上，此方法始终返回权限已授予。

返回：`Promise<PermissionResponse>`

示例

```typescript
const { granted } = await getTrackingPermissionsAsync();

if (granted) {
  // Your app is authorized to track the user or their device
}
```

### `isAvailable()`

支持的平台：Android、iOS、tvOS。

返回 TrackingTransparency API 在当前设备上是否可用。

返回：`boolean`

在 Tracking Transparency API 不可用的设备上，读取与申请权限的方法将始终解析为 `granted`。

### `requestTrackingPermissionsAsync()`

支持的平台：Android、iOS、tvOS。

请求用户授权或拒绝访问可用于跟踪该用户或设备的应用相关数据。用于跟踪的数据示例包括电子邮箱地址、设备 ID、广告 ID 等。在 iOS 上，如果用户拒绝该权限，任何尝试收集 IDFA 的操作都会返回一串 0。

系统会记住用户的选择，除非用户在设备上卸载并重新安装该应用，否则不会再次弹出提示。

在 Android 上，此方法始终返回权限已授予。

返回：`Promise<PermissionResponse>`

示例

```typescript
const { granted } = await requestTrackingPermissionsAsync();

if (granted) {
  // Your app is authorized to track the user or their device
}
```

## 类型

### `PermissionExpiration`

支持的平台：Android、iOS、tvOS。

字面量类型：`union`

权限过期时间。目前所有权限都是永久授予的。

可接受的值为：`'never'` | `number`

### `PermissionHookOptions`

支持的平台：Android、iOS、tvOS。

字面量类型：`union`

可接受的值为：`PermissionHookBehavior` | `Options`

### `PermissionResponse`

支持的平台：Android、iOS、tvOS。

通过权限读取与申请函数得到的对象。

| Property | Type | Description |
| --- | --- | --- |
| canAskAgain | `boolean` | 表示是否还能再次向用户申请该特定权限。如果不能，应引导用户前往设置应用以启用/禁用该权限。 |
| expires | `PermissionExpiration` | 决定权限何时过期。 |
| granted | `boolean` | 一个便利布尔值，表示权限是否已授予。 |
| status | [PermissionStatus](./expo.md#permissionstatus) | 决定权限的状态。 |

## 枚举

### `PermissionStatus`

支持的平台：Android、iOS、tvOS。

#### `DENIED`

`PermissionStatus.DENIED = "denied"`

用户已拒绝该权限。

#### `GRANTED`

`PermissionStatus.GRANTED = "granted"`

用户已授予该权限。

#### `UNDETERMINED`

`PermissionStatus.UNDETERMINED = "undetermined"`

用户尚未授予或拒绝该权限。

## 权限

### Android

以下权限会通过该库的 **AndroidManifest.xml** 自动添加。

| Android permission | Description |
| --- | --- |
| `com.google.android.gms.permission.AD_ID` | 允许为跟踪和分析目的访问 Advertising ID。对于面向 Android 13（API level 33）或更高版本、并使用 Google Play services 的 Advertising ID 的应用，此权限是必需的。 |

### iOS

该库使用以下用途说明键：

| Info.plist key | Description |
| --- | --- |
| `NSUserTrackingUsageDescription` | 一条告知用户应用为何申请使用数据来跟踪该用户或设备的权限的消息。 |
