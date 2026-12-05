---
source_url: https://docs.expo.dev/versions/latest/sdk/location
source_hash: sha256:5a3d5baa8b93c023332672138e36f983e9d15eaf929ccb581b506d56e6423d8d
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Location

一个提供读取地理位置信息、轮询当前位置或订阅设备位置更新事件能力的库。

Android、iOS、Web，已包含在 Expo Go 中

推荐版本：~58.0.24

`expo-location` 允许从设备读取地理位置信息。你的应用可以轮询当前位置，或订阅位置更新事件。

## 安装

```sh
# npm
npx expo install expo-location

# yarn
yarn expo install expo-location

# pnpm
pnpm expo install expo-location

# bun
bun expo install expo-location
```

如果你要在[现有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 在应用配置中配置

如果你的项目使用 config plugin（[持续原生生成（CNG）](../../../workflow/continuous-native-generation.md)），就可以通过 `expo-location` 内置的 [config plugin](https://docs.expo.dev/config-plugins/introduction.md) 来配置它。该插件允许你配置各种无法在运行时设置、需要重新构建应用二进制才能生效的属性。如果你的应用**不**使用 CNG，则需要手动配置这个库。

### 带 config plugin 的 app.json 示例

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-location",
        {
          "locationAlwaysAndWhenInUsePermission": "Allow $(PRODUCT_NAME) to use your location."
        }
      ]
    ]
  }
}
```

### 可配置属性

| Name | Default | Description |
| --- | --- | --- |
| `locationAlwaysAndWhenInUsePermission` | `"Allow $(PRODUCT_NAME) to use your location"` | 仅适用于：iOS。一个字符串，用于设置 [`NSLocationAlwaysAndWhenInUseUsageDescription`](./location.md#permission-nslocationalwaysandwheninuseusagedescription) 权限提示信息。 |
| `locationAlwaysPermission` | `"Allow $(PRODUCT_NAME) to use your location"` | 已废弃 • 仅适用于：iOS。一个字符串，用于设置 [`NSLocationAlwaysUsageDescription`](./location.md#permission-nslocationalwaysusagedescription) 权限提示信息。 |
| `locationWhenInUsePermission` | `"Allow $(PRODUCT_NAME) to use your location"` | 仅适用于：iOS。一个字符串，用于设置 [`NSLocationWhenInUseUsageDescription`](./location.md#permission-nslocationwheninuseusagedescription) 权限提示信息。 |
| `motionUsagePermission` | `"Allow $(PRODUCT_NAME) to detect your current motion activity"` | 仅适用于：iOS。一个字符串，用于设置 `NSMotionUsageDescription` 权限提示信息，在首次调用 `getMotionActivityAsync` 或 `watchMotionActivityAsync` 时显示。 |
| `isIosBackgroundLocationEnabled` | `false` | 仅适用于：iOS。一个布尔值，用于在 **Info.plist** 的 `UIBackgroundModes` 中启用 `location`。 |
| `isAndroidBackgroundLocationEnabled` | `false` | 仅适用于：Android。一个布尔值，用于启用 [`ACCESS_BACKGROUND_LOCATION`](./location.md#permission-access_background_location) 权限。 |
| `isAndroidForegroundServiceEnabled` | - | 仅适用于：Android。一个布尔值，用于启用 [`FOREGROUND_SERVICE`](./location.md#permission-foreground_service) 权限和 [`FOREGROUND_SERVICE_LOCATION`](./location.md#permission-foreground_service_location) 权限（在 Android 14 及更高版本上运行位置前台服务时需要）。如果 `isAndroidBackgroundLocationEnabled` 为 `true`，默认值为 `true`，否则为 `false`。 |
| `androidForegroundServiceIcon` | - | 仅适用于：Android。用于前台服务图标的图片本地路径，该前台服务由 `startLocationUpdatesAsync` 启动。要求 96x96 全白且带透明度的 png。如果未设置，则回退到 `notification_icon` drawable（如果已通过 `expo-notifications` config plugin 配置），再回退到应用启动器图标。启动器图标是全彩的，可能渲染成一个纯白色方块，因为 Android 要求通知图标是单色的。 |

#### 你是在现有的 React Native 应用中使用这个库吗？

如果你没有使用持续原生生成（[CNG](../../../workflow/continuous-native-generation.md)），或者你在手动使用原生 **ios** 项目，那么你需要把 `NSLocationAlwaysAndWhenInUseUsageDescription`、`NSLocationAlwaysUsageDescription` 和 `NSLocationWhenInUseUsageDescription` 这几个键添加到项目的 **ios/[app]/Info.plist** 中：

```xml
<key>NSLocationAlwaysAndWhenInUseUsageDescription</key>
<string>Allow $(PRODUCT_NAME) to use your location</string>
<key>NSLocationAlwaysUsageDescription</key>
<string>Allow $(PRODUCT_NAME) to use your location</string>
<key>NSLocationWhenInUseUsageDescription</key>
<string>Allow $(PRODUCT_NAME) to use your location</string>
```

### 后台位置

后台位置允许你的应用在后台运行时接收位置更新，既包括位置更新，也包括通过地理围栏实现的区域监控。该功能受平台 API 限制和系统约束：

-   如果用户终止应用，后台位置会停止。
-   如果用户重启应用，后台位置会恢复。
-   Android：由于平台限制，已终止的应用在发生位置或地理围栏事件时不会自动重启。
-   iOS：发生新的地理围栏事件时，系统会重启已终止的应用。

> 在 Android 上，把应用从最近任务列表中移除的结果因设备厂商而异。例如，某些实现会把从最近任务列表移除应用视为杀死它。在此处进一步了解这些差异：[https://dontkillmyapp.com](https://dontkillmyapp.com)。

### 后台位置配置

要在 iOS 上运行后台位置，你需要把 `location` 值添加到应用的 **Info.plist** 文件中的 `UIBackgroundModes` 数组里。

**如果你使用 [CNG](../../../workflow/continuous-native-generation.md)**，所需的 `UIBackgroundModes` 配置会由 prebuild 自动应用。

#### 在 iOS 上手动配置 UIBackgroundModes

如果你没有使用持续原生生成（[CNG](../../../workflow/continuous-native-generation.md)），或者你在使用原生 iOS 项目，那么你需要把以下内容添加到 **Expo.plist** 文件中：

```xml ios/project-name/Supporting/Expo.plist
<key>UIBackgroundModes</key>
  <array>
    <string>location</string>
  </array>
```

### 后台位置方法

要使用后台位置方法，需要满足以下要求：

-   必须授予位置权限。
-   后台位置任务必须在顶层作用域中定义，使用 [`TaskManager.defineTask`](./task-manager.md#taskmanagerdefinetasktaskname-taskexecutor)。
-   iOS：必须在 **Info.plist** 文件中指定 `"location"` 后台模式。参见[后台位置配置](./location.md#background-location-configuration)。
-   iOS：必须使用[开发构建](https://docs.expo.dev/develop/development-builds/introduction.md)才能使用后台位置，因为 Expo Go 应用不支持它。

### 地理围栏方法

要使用地理围栏方法，需要满足以下要求：

-   必须授予位置权限。
-   地理围栏任务必须在顶层作用域中定义，使用 [`TaskManager.defineTask`](./task-manager.md#taskmanagerdefinetasktaskname-taskexecutor)。

使用地理围栏时，存在以下平台差异：

-   Android：每个应用最多允许 [100 个](https://developer.android.com/develop/sensors-and-location/location/geofencing)活动地理围栏。
-   iOS：Expo Location 会在应用启动时报告已注册地理围栏的初始状态。
-   iOS：同时监控的 `regions` 有 [20 个的限制](https://developer.apple.com/documentation/corelocation/monitoring_the_user_s_proximity_to_geographic_regions)。

### 后台权限

要在后台使用位置跟踪或地理围栏，你必须请求适当的权限：

-   在 Android 上，你必须同时请求前台和后台权限。
-   在 iOS 上，必须通过 [`requestBackgroundPermissionsAsync`](./location.md#locationrequestbackgroundpermissionsasync) 以 `Always` 选项授予。

#### Expo 与 iOS 权限

iOS 权限分为 `When In Use` 和 `Always` 两类，并映射到通过以下方法请求的 Expo 前台和后台位置权限：

-   [`requestForegroundPermissionsAsync`](./location.md#locationrequestforegroundpermissionsasync) 映射到 `When In Use`
-   [`requestBackgroundPermissionsAsync`](./location.md#locationrequestbackgroundpermissionsasync) 映射到 `Always`

> **注意：** 在请求 `When In Use` 授权时，用户可以在系统权限对话框中选择 `Allow Once` 来授予**临时访问权限**。该授权**仅在当前应用会话内**有效，应用关闭时会自动撤销。

**区分 "Allow Once" 与 "Allow While Using the App"**

遗憾的是，**iOS 无法检测用户选择的是 `Allow Once` 还是 `Allow While Using the App`**。这两种响应都会得到 `When In Use` 授权。

如果用户选择了 `Allow Once`，而你随后在同一会话中调用 [`requestBackgroundPermissionsAsync`](./location.md#locationrequestbackgroundpermissionsasync)，系统**不会再显示提示**。相反，该请求会**静默失败**，返回的后台权限状态会是 **denied**。

**处理 "Allow Once" 情况**

如果你怀疑用户选择了 `Allow Once`，而他又需要请求后台权限，那么用户必须在「设置」应用中**手动启用后台位置**。你可以在应用内使用 `Linking` 打开「设置」应用：

```js
import { Linking } from 'react-native';

function openSettings() {
  Linking.openURL('app-settings:');
}
```

**增量式权限请求**

可以先请求前台位置访问权限，之后再请求后台位置访问权限。这样只在必要时请求权限，可以改善用户体验。

**直接请求后台权限**

如果你在未先请求前台权限的情况下调用 [`requestBackgroundPermissionsAsync`](./location.md#locationrequestbackgroundpermissionsasync)，iOS 会把它视为同时请求 `When In Use` 和 `Always` 授权。系统随后会提示用户授予 `When In Use` 访问权限，而当系统判定需要 `Always` 授权时，会显示 `Always` 授权提示。

请记住，用户也可以选择只授予你的应用 `When In Use` 授权。你必须始终准备好以 `When In Use` 权限运行。

## 延迟位置更新

使用后台位置时，你可以把位置管理器配置为延迟更新。这通过降低更新频率来帮助节省电量。你可以把更新设置为仅在设备移动了一定距离后或经过指定时间间隔后才触发。

延迟更新通过 [`LocationTaskOptions`](./location.md#locationtaskoptions) 的 [`deferredUpdatesDistance`](./location.md#locationtaskoptions)、[`deferredUpdatesInterval`](./location.md#locationtaskoptions) 和 [`deferredTimeout`](./location.md#locationtaskoptions) 属性配置。

> 延迟位置仅在应用处于后台时适用。

## 用法

如果你在使用 Android 模拟器或 iOS 模拟器，请确保[已启用位置](./location.md#enable-emulator-location)。

```tsx Location
import { useState, useEffect } from 'react';
import { Platform, Text, View, StyleSheet } from 'react-native';

import * as Location from 'expo-location';

export default function App() {
  const [location, setLocation] = useState<Location.LocationObject | null>(null);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);

  useEffect(() => {
    async function getCurrentLocation() {
      
      let { status } = await Location.requestForegroundPermissionsAsync();
      if (status !== 'granted') {
        setErrorMsg('Permission to access location was denied');
        return;
      }

      let location = await Location.getCurrentPositionAsync({});
      setLocation(location);
    }

    getCurrentLocation();
  }, []);

  let text = 'Waiting...';
  if (errorMsg) {
    text = errorMsg;
  } else if (location) {
    text = JSON.stringify(location);
  }

  return (
    <View style={styles.container}>
      <Text style={styles.paragraph}>{text}</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    alignItems: 'center',
    justifyContent: 'center',
    padding: 20,
  },
  paragraph: {
    fontSize: 18,
    textAlign: 'center',
  },
});
```

## 启用模拟器位置

### Android 模拟器

打开 Android Studio 并启动 Android 模拟器。在模拟器中进入 **Settings** > **Location**，启用 **Use location**。

图片：Android 模拟器（12 及以上版本）中的位置设置

如果你在模拟器中收不到位置，可能需要关闭 **Improve Location Accuracy** 设置。这会关闭 Wi-Fi 定位，只使用 GPS。然后你就可以通过模拟器用 GPS 数据来操控位置。

对于 Android 12 及更高版本，进入 **Settings** > **Location** > **Location Services** > **Google Location Accuracy**，关闭 **Improve Location Accuracy**。对于 Android 11 及更低版本，进入 **Settings** > **Location** > **Advanced** > **Google Location Accuracy**，关闭 **Google Location Accuracy**。

### iOS 模拟器

在 Device Hub 打开的情况下，进入 **Device** > **Location**，选择除 **None** 之外的任意选项。

图片：Device Hub 中已展开 Location 子菜单的 Device 菜单。

## API

```js
import * as Location from 'expo-location';
```

## Hooks

### `useBackgroundPermissions(options)`

支持平台：Android、iOS、Web。

| Parameter | Type |
| --- | --- |
| `options`(optional) | `PermissionHookOptions<object>` |

  

检查或请求后台位置权限。它同时使用 `requestBackgroundPermissionsAsync` 和 `getBackgroundPermissionsAsync` 来与权限系统交互。

返回：`[LocationPermissionResponse | null, RequestPermissionMethod<LocationPermissionResponse>, GetPermissionMethod<LocationPermissionResponse>]`

示例

```ts
const [status, requestPermission] = Location.useBackgroundPermissions();
```

### `useForegroundPermissions(options)`

支持平台：Android、iOS、Web。

| Parameter | Type |
| --- | --- |
| `options`(optional) | `PermissionHookOptions<object>` |

  

检查或请求前台位置权限。它同时使用 `requestForegroundPermissionsAsync` 和 `getForegroundPermissionsAsync` 来与权限系统交互。

返回：`[LocationPermissionResponse | null, RequestPermissionMethod<LocationPermissionResponse>, GetPermissionMethod<LocationPermissionResponse>]`

示例

```ts
const [status, requestPermission] = Location.useForegroundPermissions();
```

### `useMotionActivityPermissions(options)`

支持平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `options`(optional) | `PermissionHookOptions<object>` |

  

检查或请求运动活动检测权限。它同时使用 `requestMotionActivityPermissionsAsync` 和 `getMotionActivityPermissionsAsync` 来与权限系统交互。

返回：`[PermissionResponse | null, RequestPermissionMethod<PermissionResponse>, GetPermissionMethod<PermissionResponse>]`

示例

```ts
const [status, requestPermission] = Location.useMotionActivityPermissions();
```

## 方法

### `Location.enableNetworkProviderAsync()`

支持平台：Android。

请求用户开启高精度位置模式，该模式会启用使用 Google Play Services 的网络提供方，以提升位置精度和基于位置的服务。

返回：`Promise<void>`

一个在用户接受对话框后立即解析的 promise。如果被拒绝，则拒绝。

### `Location.geocodeAsync(address)`

支持平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `address` | `string` | 表示地址的字符串，例如 `"Baker Street London"`。 |

  

把地址字符串地理编码为经纬度位置。

在 Android 上，必须先通过 [`requestForegroundPermissionsAsync`](./location.md#locationrequestforegroundpermissionsasync) 请求位置权限，才能使用地理编码。

> **注意**：地理编码会消耗资源，必须合理使用。一次发起过多请求可能导致错误，因此必须妥善管理。也不建议在应用处于后台时使用地理编码，因为其结果无法立即展示给用户。

返回：`Promise<LocationGeocodedLocation[]>`

一个 promise，完成时返回 [`LocationGeocodedLocation`](./location.md#locationgeocodedlocation) 对象数组（大多数情况下长度为 1）。

### `Location.getBackgroundPermissionsAsync()`

支持平台：Android、iOS、Web。

检查用户在应用处于后台时访问位置的权限。

返回：`Promise<LocationPermissionResponse>`

一个完成时返回 [`LocationPermissionResponse`](./location.md#locationpermissionresponse) 类型对象的 promise。

### `Location.getCurrentPositionAsync(options)`

支持平台：Android、iOS、Web。

| Parameter | Type |
| --- | --- |
| `options`(optional) | [LocationOptions](./location.md#locationoptions) |

  

请求一次性交付用户当前的位置。根据给定的 `accuracy` 选项，它可能需要一些时间才能返回，尤其是在建筑物内部时。

> **注意：** 调用它会使位置管理器获取一次位置定位，这可能需要几秒钟。如果你希望快速得到响应且不需要高精度，可以考虑使用 [`getLastKnownPositionAsync`](./location.md#locationgetlastknownpositionasyncoptions)。

返回：`Promise<LocationObject>`

一个完成时返回 [`LocationObject`](./location.md#locationobject) 类型对象的 promise。

### `Location.getForegroundPermissionsAsync()`

支持平台：Android、iOS、Web。

检查用户在应用处于前台时访问位置的权限。

返回：`Promise<LocationPermissionResponse>`

一个完成时返回 [`LocationPermissionResponse`](./location.md#locationpermissionresponse) 类型对象的 promise。

### `Location.getHeadingAsync()`

支持平台：Android、iOS、Web。

从设备获取当前朝向信息。简单来说，它会调用 `watchHeadingAsync` 并等待几次更新，然后返回其中精度足够的那一次。

返回：`Promise<LocationHeadingObject>`

一个完成时返回 [`LocationHeadingObject`](./location.md#locationheadingobject) 类型对象的 promise。

### `Location.getLastKnownPositionAsync(options)`

支持平台：Android、iOS、Web。

| Parameter | Type |
| --- | --- |
| `options`(optional) | [LocationLastKnownOptions](./location.md#locationlastknownoptions) |

  

获取设备的最后已知位置；如果不可用，或不符合最大时长、所需精度等给定要求，则返回 `null`。它被认为比 `getCurrentPositionAsync` 更快，因为它不会请求当前位置，但请记住返回的位置可能不是最新的。

返回：`Promise<LocationObject | null>`

一个完成时返回 [`LocationObject`](./location.md#locationobject) 类型对象，或在其不可用、或不符合最大时长与所需精度等给定要求时返回 `null` 的 promise。

### `Location.getMotionActivityAsync(options)`

支持平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `options`(optional) | [MotionActivityOptions](./location.md#motionactivityoptions) | 调用的选项。参见 [`MotionActivityOptions`](./location.md#motionactivityoptions)。默认值：`{}` |

  

通过订阅第一个可用的活动更新并随后立即取消订阅，获取设备当前的运动活动状态。返回的 promise 完成时的对象结构与 `watchMotionActivityAsync` 回调的对象相同。

该方法使用 Google Play Services 的活动识别（Android）或平台的运动协处理器（iOS），且**不**需要位置权限。在 Android 10 及更高版本上，必须事先授予 `ACTIVITY_RECOGNITION` 运行时权限。在 iOS 上，首次调用该方法时系统会请求用户授予运动和健身数据访问权限。

返回：`Promise<MotionActivityObject>`

一个完成时返回 [`MotionActivityObject`](./location.md#motionactivityobject) 的 promise；如果 `timeout` 先到期，则以 `ERR_LOCATION_MOTION_ACTIVITY_TIMEOUT` 拒绝。

### `Location.getMotionActivityPermissionsAsync()`

支持平台：Android、iOS。

检查用户访问运动活动数据的权限。

返回：`Promise<PermissionResponse>`

一个完成时返回 [`PermissionResponse`](./location.md#permissionresponse) 类型对象的 promise。

### `Location.getProviderStatusAsync()`

支持平台：Android、iOS、Web。

检查位置提供方的状态。

返回：`Promise<LocationProviderStatus>`

一个完成时返回 [`LocationProviderStatus`](./location.md#locationproviderstatus) 类型对象的 promise。

### `Location.hasServicesEnabledAsync()`

支持平台：Android、iOS、Web。

检查用户是否启用了位置服务。

返回：`Promise<boolean>`

一个 promise，如果设备上已启用位置服务则完成为 `true`，否则完成为 `false`。

### `Location.hasStartedGeofencingAsync(taskName)`

支持平台：Android、iOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `taskName` | `string` | 要检查的地理围栏任务名称。 |

  

返回：`Promise<boolean>`

一个完成时返回布尔值的 promise，表示地理围栏任务是否已启动。

### `Location.hasStartedLocationUpdatesAsync(taskName)`

支持平台：Android、iOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `taskName` | `string` | 要检查的位置任务名称。 |

  

返回：`Promise<boolean>`

一个完成时返回布尔值的 promise，表示位置任务是否已启动。

### `Location.hasStartedMotionActivityUpdatesAsync(taskName)`

支持平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `taskName` | `string` | 要检查的运动活动任务名称。 |

  

返回：`Promise<boolean>`

一个完成时返回布尔值的 promise，表示运动活动任务是否已启动。

### `Location.installWebGeolocationPolyfill()`

支持平台：Android、iOS、Web。

为 `navigator.geolocation` 提供 polyfill，以便与 React Native 和 Web 核心 API 的地理定位用法互操作。

返回：`void`

### `Location.isBackgroundLocationAvailableAsync()`

支持平台：Android、iOS、Web。

返回：`Promise<boolean>`

### `Location.requestBackgroundPermissionsAsync()`

支持平台：Android、iOS、Web。

请求用户授予应用在后台时的位置权限。在 **Android 11 或更高版本**上：该方法会打开系统设置页面 —— 在打开之前，你应该向用户解释应用为什么需要后台位置权限。例如，你可以使用 `react-native` 的 `Modal` 组件来做这件事。

> **注意**：应先授予前台权限，再请求后台权限（没有前台权限，应用无法获得后台权限）。

返回：`Promise<LocationPermissionResponse>`

一个完成时返回 [`LocationPermissionResponse`](./location.md#locationpermissionresponse) 类型对象的 promise。

### `Location.requestForegroundPermissionsAsync()`

支持平台：Android、iOS、Web。

请求用户授予应用在前台时的位置权限。

返回：`Promise<LocationPermissionResponse>`

一个完成时返回 [`LocationPermissionResponse`](./location.md#locationpermissionresponse) 类型对象的 promise。

### `Location.requestMotionActivityPermissionsAsync()`

支持平台：Android、iOS。

请求用户授予运动活动检测权限。在 Android 10 及更高版本上，这会请求 `ACTIVITY_RECOGNITION` 运行时权限。在 iOS 上，首次调用时会触发系统请求运动和健身数据访问权限的提示。

返回：`Promise<PermissionResponse>`

一个完成时返回 [`PermissionResponse`](./location.md#permissionresponse) 类型对象的 promise。

### `Location.reverseGeocodeAsync(location)`

支持平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `location` | [Pick](https://www.typescriptlang.org/docs/handbook/utility-types.html#picktype-keys)<[LocationGeocodedLocation](./location.md#locationgeocodedlocation), 'latitude' \| 'longitude'\> | 表示一个位置的对象。 |

  

把位置反向地理编码为邮寄地址。

在 Android 上，必须先通过 [`requestForegroundPermissionsAsync`](./location.md#locationrequestforegroundpermissionsasync) 请求位置权限，才能使用地理编码。

> **注意**：地理编码会消耗资源，必须合理使用。一次发起过多请求可能导致错误，因此必须妥善管理。也不建议在应用处于后台时使用地理编码，因为其结果无法立即展示给用户。

返回：`Promise<LocationGeocodedAddress[]>`

一个 promise，完成时返回 [`LocationGeocodedAddress`](./location.md#locationgeocodedaddress) 对象数组（大多数情况下长度为 1）。

### `Location.startGeofencingAsync(taskName, regions)`

支持平台：Android、iOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `taskName` | `string` | 设备进入或离开指定区域时要调用的任务名称。 |
| `regions`(optional) | [LocationRegion[]](https://docs.expo.dev/versions/latest/sdk/location.md#locationregion) | 要被地理围栏的区域对象数组。默认值：`[]` |

  

为给定区域启动地理围栏。当新事件到来时，会用设备进入或离开的区域调用指定名称的任务。如果你想为已运行的地理围栏任务添加或移除区域，只需用新的区域数组再次调用 `startGeofencingAsync`。

#### 任务参数

地理围栏任务会接收以下数据：

-   `eventType` - 表示调用该任务的原因，可能由进入或离开区域触发。参见 [`GeofencingEventType`](./location.md#geofencingeventtype)。
-   `region` - 包含更新区域详细信息的对象。更多细节参见 [`LocationRegion`](./location.md#locationregion)。

返回：`Promise<void>`

一个在任务注册完成后立即解析的 promise。

示例

```ts
import { GeofencingEventType } from 'expo-location';
import * as TaskManager from 'expo-task-manager';

 TaskManager.defineTask(YOUR_TASK_NAME, ({ data: { eventType, region }, error }) => {
  if (error) {
    // check `error.message` for more details.
    return;
  }
  if (eventType === GeofencingEventType.Enter) {
    console.log("You've entered region:", region);
  } else if (eventType === GeofencingEventType.Exit) {
    console.log("You've left region:", region);
  }
});
```

### `Location.startLocationUpdatesAsync(taskName, options)`

支持平台：Android、iOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `taskName` | `string` | 接收位置更新的任务名称。 |
| `options`(optional) | [LocationTaskOptions](./location.md#locationtaskoptions) | 传给位置管理器的选项对象。 |

  

注册接收位置更新，这些更新在应用处于后台时也可能到来。

#### 任务参数

后台位置任务会接收以下数据：

-   `locations` - 新位置的数组。

返回：`Promise<void>`

一个在注册好接收位置更新的任务后解析的 promise。

示例

```ts
import * as TaskManager from 'expo-task-manager';

TaskManager.defineTask(YOUR_TASK_NAME, ({ data: { locations }, error }) => {
 if (error) {
   // check `error.message` for more details.
   return;
 }
 console.log('Received new locations', locations);
});
```

### `Location.startMotionActivityUpdatesAsync(taskName, options)`

支持平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `taskName` | `string` | 接收运动活动更新的任务名称。 |
| `options`(optional) | [MotionActivityTaskOptions](./location.md#motionactivitytaskoptions) | 传给运动活动管理器的选项对象。在 Android 上，设置 `foregroundService` 可以让应用进程（以及该任务）在应用被杀后继续存活，效果与 `startLocationUpdatesAsync` 相同。默认值：`{}` |

  

注册接收运动活动更新，只要操作系统让应用进程保持存活，这些更新在应用处于后台或被杀时也可能到来。

在 Android 上，其投递方式与后台位置、地理围栏更新相同：即使应用被杀，操作系统也可以专门唤醒应用进程来投递活动变化。在 iOS 上，`CMMotionActivityManager` 没有等效的唤醒机制 —— 只有应用进程恰好在运行时（例如被其他后台模式保活）才会投递更新。如果你需要应用在前台时的更新，请把此 API 作为 `watchMotionActivityAsync` 的补充，而不是替代品。

#### 任务参数

后台运动活动任务会接收以下数据：

-   `activity` - 一个 [`MotionActivityObject`](./location.md#motionactivityobject) 类型的对象。

返回：`Promise<void>`

一个在注册好接收运动活动更新的任务后解析的 promise。

示例

```ts
import * as TaskManager from 'expo-task-manager';

TaskManager.defineTask(YOUR_TASK_NAME, ({ data: { activity }, error }) => {
  if (error) {
    // check `error.message` for more details.
    return;
  }
  console.log('Received motion activity update', activity);
});
```

### `Location.stopGeofencingAsync(taskName)`

支持平台：Android、iOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `taskName` | `string` | 要注销的任务名称。 |

  

为指定任务停止地理围栏。它会注销后台任务，因此应用将不再接收任何更新，尤其是在后台时。

返回：`Promise<void>`

一个在任务注销后立即解析的 promise。

### `Location.stopLocationUpdatesAsync(taskName)`

支持平台：Android、iOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `taskName` | `string` | 要停止的后台位置任务名称。 |

  

为指定任务停止位置更新。

返回：`Promise<void>`

一个在任务注销后立即解析的 promise。

### `Location.stopMotionActivityUpdatesAsync(taskName)`

支持平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `taskName` | `string` | 要停止的后台运动活动任务名称。 |

  

为指定任务停止运动活动更新。

返回：`Promise<void>`

一个在任务注销后立即解析的 promise。

### `Location.watchHeadingAsync(callback, errorHandler, options)`

支持平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `callback` | [LocationHeadingCallback](./location.md#locationheadingcallbacklocation) | 每次指南针更新时调用该函数。它的第一个参数是 [LocationHeadingObject](./location.md#locationheadingobject) 类型的对象。 |
| `errorHandler`(optional) | [LocationErrorCallback](./location.md#locationerrorcallbackreason) | 发生错误时调用该函数。它的第一个参数是包含错误消息的字符串。 |
| `options`(optional) | [LocationHeadingOptions](./location.md#locationheadingoptions) | 一个 [LocationHeadingOptions](./location.md#locationheadingoptions) 类型的对象，用于配置朝向更新。 |

  

订阅设备的指南针更新。

返回：`Promise<LocationSubscription>`

一个完成时返回 [`LocationSubscription`](./location.md#locationsubscription) 对象的 promise。

### `Location.watchMotionActivityAsync(callback, errorHandler)`

支持平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `callback` | [MotionActivityCallback](./location.md#motionactivitycallbackactivity) | 每次运动活动更新时调用该函数。它的第一个参数是 [`MotionActivityObject`](./location.md#motionactivityobject) 类型的对象。 |
| `errorHandler`(optional) | [LocationErrorCallback](./location.md#locationerrorcallbackreason) | 平台报告错误时调用该函数（例如活动识别权限被拒绝时）。它的第一个参数是字符串消息。 |

  

订阅设备的运动活动更新。每当平台的运动协处理器检测到用户活动变化时，回调就会触发。仅支持前台使用 —— 应用进入后台时更新会暂停，回到前台时恢复。

返回：`Promise<LocationSubscription>`

一个完成时返回 [`LocationSubscription`](./location.md#locationsubscription) 对象的 promise。

### `Location.watchPositionAsync(options, callback, errorHandler)`

支持平台：Android、iOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `options` | [LocationOptions](./location.md#locationoptions) | - |
| `callback` | [LocationCallback](./location.md#locationcallbacklocation) | 每次位置更新时调用该函数。它的第一个参数是 [`LocationObject`](./location.md#locationobject) 类型的对象。 |
| `errorHandler`(optional) | [LocationErrorCallback](./location.md#locationerrorcallbackreason) | 发生错误时调用该函数。它的第一个参数是包含错误消息的字符串。 |

  

订阅设备的位置更新。更新只会在应用处于前台时发生。要在后台获取位置更新，你需要使用 [`startLocationUpdatesAsync`](./location.md#locationstartlocationupdatesasynctaskname-options)。

返回：`Promise<LocationSubscription>`

一个完成时返回 [`LocationSubscription`](./location.md#locationsubscription) 对象的 promise。

## 类型

### `LocationCallback(location)`

支持平台：Android、iOS、Web。

表示 `watchPositionAsync` 的回调。

| Parameter | Type |
| --- | --- |
| `location` | [LocationObject](./location.md#locationobject) |

返回：

`any`

### `LocationErrorCallback(reason)`

支持平台：Android、iOS、Web。

位置方法的错误回调。

| Parameter | Type |
| --- | --- |
| `reason` | `string` |

返回：

`void`

### `LocationGeocodedAddress`

支持平台：Android、iOS、Web。

表示 `reverseGeocodeAsync` 结果的类型。

| Property | Type | Description |
| --- | --- | --- |
| city | `string \| null` | 地址所在城市名称。 |
| country | `string \| null` | 地址所在国家的本地化名称。 |
| district | `string \| null` | 城市级别的附加信息，例如区名。 |
| formattedAddress | `string \| null` | 支持平台：Android。由地址各部分组合而成的字符串，例如 "111 8th Avenue, New York, NY"。 |
| isoCountryCode | `string \| null` | 地址所在国家的本地化（ISO）代码（如果可用）。 |
| name | `string \| null` | 地标的名称，例如 "Tower Bridge"。 |
| postalCode | `string \| null` | 地址的邮政编码。 |
| region | `string \| null` | 与地址关联的州或省。 |
| street | `string \| null` | 地址的街道名称。 |
| streetNumber | `string \| null` | 地址的门牌号。 |
| subregion | `string \| null` | 关于行政区域的附加信息。 |
| timezone | `string \| null` | 支持平台：iOS。与地址关联的时区标识符。 |

### `LocationGeocodedLocation`

支持平台：Android、iOS、Web。

表示 `geocodeAsync` 结果的类型。

| Property | Type | Description |
| --- | --- | --- |
| accuracy(optional) | `number` | 位置的定位不确定半径，以米为单位。 |
| altitude(optional) | `number` | 高于 WGS 84 参考椭球面的海拔高度，以米为单位。 |
| latitude | `number` | 纬度，以度为单位。 |
| longitude | `number` | 经度，以度为单位。 |

### `LocationHeadingCallback(location)`

支持平台：Android、iOS、Web。

表示 `watchHeadingAsync` 的回调。

| Parameter | Type |
| --- | --- |
| `location` | [LocationHeadingObject](./location.md#locationheadingobject) |

返回：

`any`

### `LocationHeadingObject`

支持平台：Android、iOS、Web。

`watchHeadingAsync` 回调提供的、包含朝向详细信息的对象类型。

| Property | Type | Description |
| --- | --- | --- |
| accuracy | `number` | 指南针的校准级别：`3`：高精度。`2`：中等精度。`1`：低精度。`0`：无。iOS 参考：`3`：不确定度 < 20 度。`2`：< 35 度。`1`：< 50 度。`0`：> 50 度 |
| headingAccuracy(optional) | `number \| null` | 支持平台：iOS。朝向精度，以度为单位；读数无效时为 `null`。 |
| magHeading | `number` | 磁北方向的度量值，以度为单位。 |
| trueHeading | `number` | 真北方向的度量值，以度为单位（需要位置权限，未授予时返回 `-1`）。 |

### `LocationHeadingOptions`

支持平台：Android、iOS、Web。

表示可传给 `watchHeadingAsync` 的选项对象的类型。

| Property | Type | Description |
| --- | --- | --- |
| headingFilter(optional) | `number` | 两次更新之间最小的朝向变化，以度为单位。传 `0` 可接收每次读数。默认值：`` `1` on iOS, about `2` on Android `` |

### `LocationLastKnownOptions`

支持平台：Android、iOS、Web。

表示可传给 `getLastKnownPositionAsync` 的选项对象的类型。

| Property | Type | Description |
| --- | --- | --- |
| maxAge(optional) | `number` | 一个毫秒数，超过之后最后已知位置开始失效，并因此返回 `null`。 |
| requiredAccuracy(optional) | `number` | 位置的最大不确定半径，以米为单位。如果最后已知位置的精度半径更大（精度更低），则返回 `null`。 |

### `LocationObject`

支持平台：Android、iOS、Web。

表示位置对象的类型。

| Property | Type | Description |
| --- | --- | --- |
| coords | [LocationObjectCoords](./location.md#locationobjectcoords) | 该位置的坐标。 |
| mocked(optional) | `boolean` | 支持平台：Android、iOS。位置坐标是否为模拟的。在 Android 上，当位置来自模拟提供方时为 `true`。在 iOS 上，当位置由软件模拟（例如由 Xcode 或位置伪造工具）时为 `true`。 |
| timestamp | `number` | 获取该位置信息的时间，为自 epoch 起的毫秒数。 |

### `LocationObjectCoords`

支持平台：Android、iOS、Web。

表示位置 GPS 相关数据的类型。

| Property | Type | Description |
| --- | --- | --- |
| accuracy | `number \| null` | 位置的定位不确定半径，以米为单位。在 Web 上如果不可用则为 `null`。 |
| altitude | `number \| null` | 高于 WGS 84 参考椭球面的海拔高度，以米为单位。当该位置定位没有有效海拔时 为 `null`。 |
| altitudeAccuracy | `number \| null` | `altitude` 的精度，以米为单位。在 iOS 上，它也适用于 `mslAltitude`。当该位置定位没有有效海拔时为 `null`。 |
| heading | `number \| null` | 该设备的水平行进方向，从正北开始顺时针绕指南针方向以度为单位度量。因此，正北为 0 度，正东为 90 度，正南为 180 度，依此类推。在 Web 上如果不可用则为 `null`。 |
| latitude | `number` | 纬度，以度为单位。 |
| longitude | `number` | 经度，以度为单位。 |
| mslAltitude | `number \| null` | 支持平台：Android 14+、iOS。高于平均海平面的海拔高度，以米为单位。当该位置定位没有有效海拔时为 `null`，在 Web 上以及 Android 13 及更低版本上始终为 `null`。 |
| speed | `number \| null` | 设备的瞬时速度，以米每秒为单位。在 Web 上如果不可用则为 `null`。 |

### `LocationOptions`

支持平台：Android、iOS、Web。

表示 `getCurrentPositionAsync` 中选项参数的类型。

| Property | Type | Description |
| --- | --- | --- |
| accuracy(optional) | [Accuracy](./location.md#accuracy) | 位置管理器精度。传 `Accuracy` 枚举值之一。对于低精度场景，实现可以避开消耗大量电量的地理定位提供方（例如 GPS）。默认值：`LocationAccuracy.Balanced` |
| distanceInterval(optional) | `number` | 仅当位置变化至少达到这个距离（以米为单位）时才接收更新。默认值可能取决于 `accuracy` 选项。 |
| mayShowUserSettingsDialog(optional) | `boolean` | 支持平台：Android。指定是否请求用户开启使用 Wi-Fi、蜂窝网络和 GPS 传感器的改进精度位置模式。默认值：`true` |
| timeInterval(optional) | `number` | 支持平台：Android。两次更新之间等待的最短时间，以毫秒为单位。默认值可能取决于 `accuracy` 选项。 |

### `LocationPermissionResponse`

支持平台：Android、iOS、Web。

`LocationPermissionResponse` 扩展了由 `expo-modules-core` 导出的 [`PermissionResponse`](./location.md#permissionresponse) 类型，并包含额外的平台特定字段。

类型：`PermissionResponse`，并扩展了：

| Property | Type | Description |
| --- | --- | --- |
| android(optional) | [PermissionDetailsLocationAndroid](./location.md#permissiondetailslocationandroid) | - |
| ios(optional) | [PermissionDetailsLocationIOS](./location.md#permissiondetailslocationios) | - |

### `LocationProviderStatus`

支持平台：Android、iOS、Web。

表示包含位置提供方详细信息的对象。

| Property | Type | Description |
| --- | --- | --- |
| backgroundModeEnabled | `boolean` | - |
| gpsAvailable(optional) | `boolean` | 支持平台：Android。GPS 提供方是否可用。如果为 `true`，位置数据将来自 GPS，尤其是在高精度请求时。 |
| locationServicesEnabled | `boolean` | 位置服务是否已启用。关于获取该值的更便捷方案，参见 [Location.hasServicesEnabledAsync](./location.md#locationhasservicesenabledasync)。 |
| networkAvailable(optional) | `boolean` | 支持平台：Android。网络提供方是否可用。如果为 `true`，位置数据将来自蜂窝网络，尤其是在低精度请求时。 |
| passiveAvailable(optional) | `boolean` | 支持平台：Android。被动提供方是否可用。如果为 `true`，位置数据将被被动确定。 |

### `LocationRegion`

支持平台：Android、iOS、Web。

表示地理围栏区域对象的类型。

| Property | Type | Description |
| --- | --- | --- |
| identifier(optional) | `string` | 区域对象的标识符。默认值为自动生成的 UUID 哈希。 |
| latitude | `number` | 区域中心点的纬度，以度为单位。 |
| longitude | `number` | 区域中心点的经度，以度为单位。 |
| notifyOnEnter(optional) | `boolean` | 布尔值，表示设备进入该区域时是否调用任务。默认值：`true` |
| notifyOnExit(optional) | `boolean` | 布尔值，表示设备离开该区域时是否调用任务。默认值：`true` |
| radius | `number` | 以米为单位度量的半径，定义区域的外边界。 |
| state(optional) | [GeofencingRegionState](./location.md#geofencingregionstate) | [GeofencingRegionState](./location.md#geofencingregionstate) 区域状态之一。决定设备位于区域内部还是外部。 |

### `LocationSubscription`

支持平台：Android、iOS、Web。

表示监听新位置或朝向的方法返回的订阅对象。

| Property | Type | Description |
| --- | --- | --- |
| remove | `() => void` | 调用该函数（不带参数）以移除该订阅。之后位置更新将不再调用回调。 |

### `LocationTaskOptions`

支持平台：Android、iOS、Web。

表示后台位置任务选项的类型。

类型：[LocationOptions](./location.md#locationoptions)，并扩展了：

| Property | Type | Description |
| --- | --- | --- |
| activityType(optional) | [ActivityType](./location.md#activitytype) | 支持平台：iOS。与位置更新关联的用户活动类型。默认值：`ActivityType.Other`。参见：更多细节参见 Apple 文档。 |
| deferredUpdatesDistance(optional) | `number` | 在报告延迟位置之前，上次报告位置与当前位置之间必须发生的距离（以米为单位）。默认值：`0` |
| deferredUpdatesInterval(optional) | `number` | 自上次报告位置起必须经过的最短时间间隔（以毫秒为单位），之后所有后续位置会合并为一次批量更新报告。默认值：`0` |
| deferredUpdatesTimeout(optional) | `number` | - |
| foregroundService(optional) | [LocationTaskServiceOptions](./location.md#locationtaskserviceoptions) | - |
| pausesUpdatesAutomatically(optional) | `boolean` | 支持平台：iOS。一个布尔值，表示位置管理器是否可以在不牺牲位置数据的前提下暂停位置更新以改善电池续航。当该选项设为 `true` 时，位置管理器会在位置数据不太可能变化的时候暂停更新（并关闭相应硬件电源）。你可以通过给 `activityType` 属性赋值来帮助判断何时暂停位置更新。默认值：`false` |
| showsBackgroundLocationIndicator(optional) | `boolean` | 支持平台：iOS。一个布尔值，表示在后台使用位置服务时状态栏是否改变外观。默认值：`false` |

### `LocationTaskServiceOptions`

支持平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| killServiceOnDestroy(optional) | `boolean` | 布尔值，表示应用被杀时是否销毁前台服务。 |
| notificationBody | `string` | 前台服务通知的副标题。 |
| notificationColor(optional) | `string` | 前台服务通知的颜色。接受 `#RRGGBB` 和 `#AARRGGBB` 十六进制格式。 |
| notificationTitle | `string` | 前台服务通知的标题。 |

### `MotionActivityCallback(activity)`

支持平台：Android、iOS、Web。

表示 `watchMotionActivityAsync` 的回调。

| Parameter | Type |
| --- | --- |
| `activity` | [MotionActivityObject](./location.md#motionactivityobject) |

返回：

`any`

### `MotionActivityObject`

支持平台：Android、iOS、Web。

由 `getMotionActivityAsync` 和 `watchMotionActivityAsync` 回调返回的类型。每个 `MotionActivityType` 包含一个条目，因此调用方可以独立检查每种活动，而无需遍历数组。

示例

```ts
const { activities } = await Location.getMotionActivityAsync();
if (activities.automotive.detected) {
  console.log('driving, confidence:', activities.automotive.confidence);
}
```

| Property | Type | Description |
| --- | --- | --- |
| activities | Record<[MotionActivityType](./location.md#motionactivitytype), [MotionActivityState](./location.md#motionactivitystate)\> | 一个以 `MotionActivityType` 为键的对象，每个值为一个 `MotionActivityState`。 |
| timestamp | `number` | 获取该活动快照的时间，为自 Unix epoch 起的毫秒数。 |

### `MotionActivityOptions`

支持平台：Android、iOS、Web。

`getMotionActivityAsync` 的选项。

| Property | Type | Description |
| --- | --- | --- |
| timeout(optional) | `number` | 等待活动更新的最长时间，以毫秒为单位。超过后，promise 会以 `code` 为 `ERR_LOCATION_MOTION_ACTIVITY_TIMEOUT` 的错误拒绝。不设置它时，promise 会一直等待下一次活动更新。如果设备静止或应用处于后台，这可能要等很久。 |

### `MotionActivityState`

支持平台：Android、iOS、Web。

单个活动类型的检测状态。当 `detected` 为 `false` 时，`confidence` 始终为 `Low`。

| Property | Type | Description |
| --- | --- | --- |
| confidence | [MotionActivityConfidence](./location.md#motionactivityconfidence) | 检测的置信度。在 Android 上，每种活动类型都有由 `DetectedActivity` 概率值派生的各自置信度。在 iOS 上，这是来自 `CMMotionActivityConfidence` 的整体读数置信度，为所有已检测到的活动共享。 |
| detected | `boolean` | 是否检测到该活动。 |

### `MotionActivityTaskOptions`

支持平台：Android、iOS、Web。

表示后台运动活动任务选项的类型。

| Property | Type | Description |
| --- | --- | --- |
| foregroundService(optional) | [LocationTaskServiceOptions](./location.md#locationtaskserviceoptions) | 支持平台：Android。通过前台服务运行运动活动更新的配置，效果与 `LocationTaskOptions.foregroundService` 让后台位置更新持续运行相同。省略时，只有在操作系统恰好让应用进程保持存活期间才能保证投递更新。 |

### `PermissionDetailsLocationAndroid`

支持平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| accuracy | `'fine' \| 'coarse' \| 'none'` | 表示位置提供方的类型。 |

### `PermissionDetailsLocationIOS`

支持平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| accuracy | `'full' \| 'reduced'` | 支持平台：iOS 14+。用户授予的精度授权。`'full'` 表示用户授予了精确定位访问权限，`'reduced'` 表示应用只能访问大致位置。在 iOS 14 以下始终返回 `'full'`。 |
| scope | `'whenInUse' \| 'always' \| 'none'` | 已授予权限的范围。表示何时可以使用位置。 |

### `PermissionExpiration`

支持平台：Android、iOS、Web。

字面量类型：`union`

权限过期时间。目前所有权限都是永久授予的。

可接受的值：`'never'` | `number`

### `PermissionHookOptions`

支持平台：Android、iOS、Web。

字面量类型：`union`

可接受的值：`PermissionHookBehavior` | `Options`

### `PermissionResponse`

支持平台：Android、iOS、Web。

权限获取和请求函数返回的对象。

| Property | Type | Description |
| --- | --- | --- |
| canAskAgain | `boolean` | 表示是否可以向用户再次请求特定权限。如果不可以，应引导用户到「设置」应用来启用或禁用该权限。 |
| expires | `PermissionExpiration` | 决定权限何时过期。 |
| granted | `boolean` | 一个便捷的布尔值，表示权限是否已授予。 |
| status | [PermissionStatus](./expo.md#permissionstatus) | 决定权限的状态。 |

## 枚举

### `Accuracy`

支持平台：Android、iOS、Web。

可用位置精度的枚举。

#### `Lowest`

`Accuracy.Lowest = 1`

精确到最近的 3 公里。

#### `Low`

`Accuracy.Low = 2`

精确到最近的 1 公里。

#### `Balanced`

`Accuracy.Balanced = 3`

精确到 100 米以内。

#### `High`

`Accuracy.High = 4`

精确到目标位置 10 米以内。

#### `Highest`

`Accuracy.Highest = 5`

可用的最高精度级别。

#### `BestForNavigation`

`Accuracy.BestForNavigation = 6`

可用的最高精度，会使用额外的传感器数据来辅助导航类应用。

### `ActivityType`

支持平台：Android、iOS、Web。

后台位置跟踪的可用活动类型枚举。

#### `Other`

`ActivityType.Other = 1`

默认活动类型。如果没有其他类型与你要跟踪的活动匹配，就使用它。

#### `AutomotiveNavigation`

`ActivityType.AutomotiveNavigation = 2`

位置更新专门用于机动车导航，以跟踪汽车的位置变化。

#### `Fitness`

`ActivityType.Fitness = 3`

如果你跟踪健身活动，例如步行、跑步、骑行等，请使用该活动类型。

#### `OtherNavigation`

`ActivityType.OtherNavigation = 4`

用于非机动车相关的其他车辆导航运动的类型。

#### `Airborne`

支持平台：iOS。

`ActivityType.Airborne = 5`

用于空中活动。不支持时回退到 `ActivityType.Other`。

### `GeofencingEventType`

支持平台：Android、iOS、Web。

地理围栏任务可以接收的事件类型。

#### `Enter`

`GeofencingEventType.Enter = 1`

设备进入被观察区域时发出。

#### `Exit`

`GeofencingEventType.Exit = 2`

设备一离开被观察区域就发生

### `GeofencingRegionState`

支持平台：Android、iOS、Web。

通过地理围栏任务收到的地理围栏区域状态。

#### `Unknown`

`GeofencingRegionState.Unknown = 0`

表示设备相对于该区域的位置未知。

#### `Inside`

`GeofencingRegionState.Inside = 1`

表示设备位于该区域内部。

#### `Outside`

`GeofencingRegionState.Outside = 2`

内部状态的相反情况。

### `MotionActivityConfidence`

支持平台：Android、iOS、Web。

运动活动检测的置信度级别。在 Android 上，原始的 `DetectedActivity` 置信度（0- 100）会被分桶到这三个级别。在 iOS 上，直接映射到 `CMMotionActivityConfidence`。

#### `Low`

`MotionActivityConfidence.Low = 0`

活动判定的置信度低。

#### `Medium`

`MotionActivityConfidence.Medium = 1`

活动判定的置信度为中等。

#### `High`

`MotionActivityConfidence.High = 2`

活动判定的置信度高。

### `MotionActivityType`

支持平台：Android、iOS、Web。

用户当前正在进行的身体活动类型。

在 Android 上，它映射到 Google Play Services 的 `DetectedActivity` 常量。在 iOS 上，它映射到 `CMMotionActivity` 的布尔属性（优先级最高的真值属性胜出）。

#### `Automotive`

`MotionActivityType.Automotive = "automotive"`

设备处于机动车辆中（汽车、公交车、火车等）。

#### `Cycling`

`MotionActivityType.Cycling = "cycling"`

用户正在骑自行车。

#### `Running`

`MotionActivityType.Running = "running"`

用户正在跑步。

#### `Stationary`

`MotionActivityType.Stationary = "stationary"`

设备未移动。

#### `Unknown`

`MotionActivityType.Unknown = "unknown"`

无法判定该活动。

#### `Walking`

`MotionActivityType.Walking = "walking"`

用户正在步行。

### `PermissionStatus`

支持平台：Android、iOS、Web。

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

> 在 Android 上，Expo Go 不提供前台和后台服务。我们建议改用[开发构建](https://docs.expo.dev/develop/development-builds/introduction.md)以避免这些限制。

安装 `expo-location` 模块时，它会自动添加以下权限：

-   `ACCESS_COARSE_LOCATION`：用于获取大致设备位置
-   `ACCESS_FINE_LOCATION`：用于获取精确设备位置

以下权限是可选的：

-   `FOREGROUND_SERVICE` 和 `FOREGROUND_SERVICE_LOCATION`：用于在应用已打开但处于后台时访问位置。从 Android 14 起才需要 `FOREGROUND_SERVICE_LOCATION`。在新的构建中启用它时，你需要[提交应用以供审核并申请使用前台服务权限](https://support.google.com/googleplay/android-developer/answer/13392821?hl=en)。
-   `ACCESS_BACKGROUND_LOCATION`：用于在应用处于后台或已关闭时访问位置。在新的构建中启用它时，你需要[提交应用以供审核并申请使用后台位置权限](https://support.google.com/googleplay/android-developer/answer/9799150?hl=en)。

| Android permission | Description |
| --- | --- |
| `ACCESS_COARSE_LOCATION` | 允许应用访问大致位置。作为替代，你也可以使用 ACCESS_FINE_LOCATION。 |
| `ACCESS_FINE_LOCATION` | 允许应用访问精确位置。作为替代，你也可以使用 ACCESS_COARSE_LOCATION。 |
| `FOREGROUND_SERVICE` | 允许普通应用使用 Service.startForeground。允许普通应用使用 Service.startForeground。 |
| `FOREGROUND_SERVICE_LOCATION` | 允许普通应用使用类型为 "location" 的 Service.startForeground。允许普通应用使用类型为 "location" 的 Service.startForeground。 |
| `ACCESS_BACKGROUND_LOCATION` | 允许应用在后台访问位置。如果你请求该权限，还必须同时请求 ACCESS_COARSE_LOCATION 或 ACCESS_FINE_LOCATION。单独请求该权限不会给你位置访问权限。 |

#### 排除某个权限

> **注意**：从应用中的某个模块排除**必需权限**可能会破坏与该权限对应的功能。务必确保包含模块所依赖的所有权限。

当你的 Expo 项目不会因为包含某个特定权限而受益时，你可以省略它。例如，如果你的应用不需要访问精确位置，就可以排除 `ACCESS_FINE_LOCATION` 权限。

另一个例子可以用[可用的位置精度](./location.md#accuracy)来说明。Android 定义的大致位置精度估计为约 3 平方公里以内，精确位置精度估计为约 50 米以内。例如，如果位置精度值为 [Low](./location.md#low)，你就可以排除 `ACCESS_FINE_LOCATION` 权限。要进一步了解位置精度级别，参见 [Android 文档](https://developer.android.com/training/location/permissions#accuracy)。

要进一步了解如何排除权限，参见[排除 Android 权限](https://docs.expo.dev/guides/permissions.md#android)。

### iOS

这个库会用到以下用途描述键：

| Info.plist key | Description |
| --- | --- |
| `NSLocationAlwaysAndWhenInUseUsageDescription` | 一条告诉用户应用为何请求始终访问用户位置信息的说明信息。 |
| `NSLocationAlwaysUsageDescription` | 一条告诉用户应用为何请求始终访问用户位置的说明信息。已废弃对于部署到 iOS 11 及更高版本目标的应用，请改用 NSLocationAlwaysAndWhenInUseUsageDescription。 |
| `NSLocationWhenInUseUsageDescription` | 一条告诉用户应用为何在应用于前台运行时请求访问用户位置信息的说明信息。 |

从 iOS 11 起，`NSLocationAlwaysUsageDescription` 已被弃用，请改用 `NSLocationAlwaysAndWhenInUseUsageDescription`。
