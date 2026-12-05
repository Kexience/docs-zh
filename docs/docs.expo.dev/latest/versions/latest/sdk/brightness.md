---
source_url: https://docs.expo.dev/versions/latest/sdk/brightness
source_hash: sha256:f3d2d3e147cedc12d1e23fe9933da644efe77537954969949028ac679455e32b
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Brightness

一个提供用于获取和设置屏幕亮度的 API 的库。

Android、iOS，已包含在 Expo Go 中

推荐版本：~58.0.3

用于获取和设置屏幕亮度的 API。

在 Android 上存在一个全局的系统亮度设置，同时每个应用也有自己的亮度设置，可选择覆盖全局设置。使用此 API 可以设置这两个值中的任意一个。在 iOS 上，系统亮度设置无法通过编程方式更改；屏幕亮度的任何更改都会一直保持，直到设备被锁定或关机。

## 安装

```sh
# npm
npx expo install expo-brightness

# yarn
yarn expo install expo-brightness

# pnpm
pnpm expo install expo-brightness

# bun
bun expo install expo-brightness
```

如果你是在[已有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保先在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 配置

#### 你是在已有的 React Native 应用中使用该库吗？

如果你没有使用连续原生生成（[CNG](../../../workflow/continuous-native-generation.md)），或者你是在手动使用原生的 **android** 工程，那么你需要把 `android.permission.WRITE_SETTINGS` 权限添加到 **AndroidManifest.xml** 文件中：

```xml android/app/src/main/AndroidManifest.xml
<uses-permission android:name="android.permission.WRITE_SETTINGS" />
```

## 用法

```jsx Basic Brightness usage
import { useEffect } from 'react';
import { StyleSheet, View, Text } from 'react-native';
import * as Brightness from 'expo-brightness';

export default function App() {
  useEffect(() => {
    (async () => {
      const { status } = await Brightness.requestPermissionsAsync();
      if (status === 'granted') {
        Brightness.setSystemBrightnessAsync(1);
      }
    })();
  }, []);

  return (
    <View style={styles.container}>
      <Text>Brightness Module Example</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#fff',
    alignItems: 'center',
    justifyContent: 'center',
  },
});
```

## API

```js
import * as Brightness from 'expo-brightness';
```

## Hooks

### `usePermissions(options)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `options`(optional) | `PermissionHookOptions<object>` |

  

检查或请求修改系统亮度的权限。该方法同时使用 `requestPermissionAsync` 和 `getPermissionsAsync` 与权限系统交互。

返回：`[PermissionResponse | null, RequestPermissionMethod<PermissionResponse>, GetPermissionMethod<PermissionResponse>]`

示例

```ts
const [permissionResponse, requestPermission] = Brightness.usePermissions();
```

## 方法

### `Brightness.getBrightnessAsync()`

支持的平台：Android、iOS。

获取设备主屏幕当前的亮度级别。

返回：`Promise<number>`

一个 `Promise`，完成时给出 `0` 到 `1`（含两端）之间的数字，表示当前屏幕亮度。

### `Brightness.getPermissionsAsync()`

支持的平台：Android、iOS。

检查用户访问系统亮度的权限。

返回：`Promise<PermissionResponse>`

一个 promise，完成时给出类型为 [PermissionResponse](./brightness.md#permissionresponse) 的对象。

### `Brightness.getSystemBrightnessAsync()`

支持的平台：Android。

获取全局系统屏幕亮度。

返回：`Promise<number>`

一个 `Promise`，resolve 后给出 `0` 到 `1`（含两端）之间的数字，表示当前系统屏幕亮度。

### `Brightness.getSystemBrightnessModeAsync()`

支持的平台：Android。

获取系统亮度模式（例如操作系统是否会根据环境光自动调整屏幕亮度）。

返回：`Promise<BrightnessMode>`

一个 `Promise`，完成时给出 [`BrightnessMode`](./brightness.md#brightnessmode)。需要 `SYSTEM_BRIGHTNESS` 权限。

### `Brightness.isAvailableAsync()`

支持的平台：Android、iOS。

返回当前设备上是否启用了 Brightness API。该方法不检查应用权限。

返回：`Promise<boolean>`

异步的 `boolean`，表示当前设备上 Brightness API 是否可用。目前它只在 iOS 和 Android 上 resolve 为 `true`。

### `Brightness.isUsingSystemBrightnessAsync()`

支持的平台：Android。

返回一个 boolean，指定当前 activity 是否正在使用系统范围的亮度值。

返回：`Promise<boolean>`

一个 `Promise`，当前 activity 使用系统范围的亮度值时完成并给出 `true`，否则给出 `false`。

### `Brightness.requestPermissionsAsync()`

支持的平台：Android、iOS。

请求用户授予访问系统亮度的权限。

返回：`Promise<PermissionResponse>`

一个 promise，完成时给出类型为 [PermissionResponse](./brightness.md#permissionresponse) 的对象。

### `Brightness.restoreSystemBrightnessAsync()`

支持的平台：Android。

把当前 activity 的亮度设置重置为使用系统范围的亮度值，而不是覆盖它。

返回：`Promise<void>`

一个 `Promise`，设置成功更改后完成。

### `Brightness.setBrightnessAsync(brightnessValue)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `brightnessValue` | `number` | `0` 到 `1`（含两端）之间的数字，表示期望的屏幕亮度。 |

  

设置当前屏幕亮度。在 iOS 上，该设置会一直保持，直到设备被锁定，之后屏幕亮度会恢复为用户默认设置。在 Android 上，该设置只对当前 activity 生效；只要你的应用处于前台，它就会覆盖系统亮度值。

返回：`Promise<void>`

一个 `Promise`，亮度设置成功后完成。

### `Brightness.setSystemBrightnessAsync(brightnessValue)`

支持的平台：Android。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `brightnessValue` | `number` | `0` 到 `1`（含两端）之间的数字，表示期望的屏幕亮度。 |

  

设置全局系统屏幕亮度，并把亮度模式改为 `MANUAL`。需要 `SYSTEM_BRIGHTNESS` 权限。

返回：`Promise<void>`

一个 `Promise`，亮度设置成功后完成。

### `Brightness.setSystemBrightnessModeAsync(brightnessMode)`

支持的平台：Android。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `brightnessMode` | [BrightnessMode](./brightness.md#brightnessmode) | `BrightnessMode.MANUAL` 或 `BrightnessMode.AUTOMATIC` 之一。系统亮度模式不能设置为 `BrightnessMode.UNKNOWN`。 |

  

设置系统亮度模式。

返回：`Promise<void>`

## 事件订阅

### `Brightness.addBrightnessListener(listener)`

支持的平台：iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `listener` | (event: [BrightnessEvent](./brightness.md#brightnessevent)) => void | 亮度（iOS）发生变化时调用的回调。该回调接收一个参数，即带有 `brightness` 键的对象。 |

  

订阅亮度（iOS）更新。每当电源模式被切换时就会触发该事件。

在 web 和 android 上该事件永远不会触发。

返回：`EventSubscription`

一个 `Subscription` 对象，可以对其调用 `remove()` 来取消订阅该监听器。

## 类型

### `BrightnessEvent`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| brightness | `number` | `0` 到 `1`（含两端）之间的数字，表示当前屏幕亮度。 |

### `PermissionExpiration`

支持的平台：Android、iOS。

字面量类型：`union`

权限过期时间。目前所有权限都是永久授予的。

可接受的值为：`'never'` | `number`

### `PermissionHookOptions`

支持的平台：Android、iOS。

字面量类型：`union`

可接受的值为：`PermissionHookBehavior` | `Options`

### `PermissionResponse`

支持的平台：Android、iOS。

通过权限获取函数与请求函数得到的对象。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| canAskAgain | `boolean` | 表示是否还能再次向用户请求该特定权限。如果不能，则应引导用户前往"设置"应用来启用或禁用该权限。 |
| expires | `PermissionExpiration` | 确定权限过期的时间。 |
| granted | `boolean` | 一个便利的 boolean，表示权限是否已被授予。 |
| status | [PermissionStatus](./expo.md#permissionstatus) | 确定权限的状态。 |

## 枚举

### `BrightnessMode`

支持的平台：Android、iOS。

#### `UNKNOWN`

`BrightnessMode.UNKNOWN = 0`

表示无法确定当前亮度模式。

#### `AUTOMATIC`

`BrightnessMode.AUTOMATIC = 1`

设备操作系统会根据环境光自动调整屏幕亮度的模式。

#### `MANUAL`

`BrightnessMode.MANUAL = 2`

屏幕亮度保持不变、不会被操作系统调整的模式。

### `PermissionStatus`

支持的平台：Android、iOS。

#### `DENIED`

`PermissionStatus.DENIED = "denied"`

用户已拒绝该权限。

#### `GRANTED`

`PermissionStatus.GRANTED = "granted"`

用户已授予该权限。

#### `UNDETERMINED`

`PermissionStatus.UNDETERMINED = "undetermined"`

用户尚未授予或拒绝该权限。

## 错误码

### `ERR_BRIGHTNESS`

获取或设置应用亮度时发生错误。

### `ERR_BRIGHTNESS_MODE`

获取或设置系统亮度模式时发生错误。更多信息参见所抛出错误的 `nativeError` 属性。

### `ERR_BRIGHTNESS_PERMISSIONS_DENIED`

在用户未授予相应权限的情况下尝试设置系统亮度。用户没有授予 `SYSTEM_BRIGHTNESS` 权限。

### `ERR_BRIGHTNESS_SYSTEM`

获取或设置系统亮度时发生错误。

### `ERR_INVALID_ARGUMENT`

传入了无效参数。只允许 `BrightnessMode.MANUAL` 或 `BrightnessMode.AUTOMATIC`。

## 权限

### Android

你必须把以下权限添加到 **app.json** 中的 [`expo.android.permissions`](../config/app.md#permissions) 数组里。

| Android 权限 | 说明 |
| --- | --- |
| `WRITE_SETTINGS` | 允许应用读取或写入系统设置。 |

### iOS

_无需任何权限_。
