---
source_url: https://docs.expo.dev/versions/latest/sdk/devicemotion
source_hash: sha256:cf9d884d250a13fe66d9a17247f670422a9a11ec7a14a8987ae4b5de0d729dde
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo DeviceMotion

一个提供设备运动与方向传感器访问能力的库。

Android、iOS、Web，已包含在 Expo Go 中

推荐版本：~58.0.5

`expo-sensors` 中的 `DeviceMotion` 提供对设备运动与方向传感器的访问。所有数据都以贯穿设备的三个轴来表示。以竖屏方向为基准：X 轴从左到右，Y 轴从下到上，Z 轴垂直于屏幕从后到前。

## 安装

```sh
# npm
npx expo install expo-sensors

# yarn
yarn expo install expo-sensors

# pnpm
pnpm expo install expo-sensors

# bun
bun expo install expo-sensors
```

如果你是在[已有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保先在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 在应用配置中配置

如果你的项目使用了 config plugin（[连续原生生成（CNG）](../../../workflow/continuous-native-generation.md)），可以通过 `expo-sensor` 中 `DeviceMotion` 的内置 [config plugin](https://docs.expo.dev/config-plugins/introduction.md) 来配置它。该 plugin 允许你配置各种无法在运行时设置、且需要构建新的应用二进制才能生效的属性。如果你的应用**不**使用 CNG，则需要手动配置该库。

### 带 config plugin 的 app.json 示例

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-sensors",
        {
          "motionPermission": "Allow $(PRODUCT_NAME) to access your device motion."
        }
      ]
    ]
  }
}
```

### 可配置属性

| 名称 | 默认值 | 说明 |
| --- | --- | --- |
| `motionPermission` | `"Allow $(PRODUCT_NAME) to access your device motion"` | 仅适用于：iOS。用于设置 [`NSMotionUsageDescription`](./devicemotion.md#ios) 权限提示信息的字符串。 |

#### 你是在已有的 React Native 应用中使用该库吗？

如果你没有使用连续原生生成（[CNG](../../../workflow/continuous-native-generation.md)），或者你是在手动使用原生的 **ios** 工程，那么你需要在原生工程中配置 `NSMotionUsageDescription` 键，以便访问 `DeviceMotion` 数据：

```xml ios/[app]/Info.plist
<key>NSMotionUsageDescription</key>
<string>Allow $(PRODUCT_NAME) to access your device motion</string>
```

## API

```js
import { DeviceMotion } from 'expo-sensors';
```

## 常量

### `Gravity`

支持的平台：Android、iOS、Web。

类型：`number`

表示地球标准重力加速度的常量值（`9.80665` m/s^2）。

## 类

### `DeviceMotion`

支持的平台：Android、iOS、Web。

类型：Class extends [DeviceSensor](./sensors.md)<[DeviceMotionMeasurement](./devicemotion.md#devicemotionmeasurement)\>

可订阅传感器的基类。该类发出的事件是由参数类型 `Measurement` 指定的测量值。

DeviceMotion 属性

### `Gravity`

支持的平台：Android、iOS、Web。

类型：`number` • 默认：`ExponentDeviceMotion.Gravity`

表示地球标准重力加速度的常量值（`9.80665` m/s^2）。

DeviceMotion 方法

### `addListener(listener)`

支持的平台：Android、iOS、Web。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `listener` | Listener<[DeviceMotionMeasurement](./devicemotion.md#devicemotionmeasurement)\> | 设备运动传感器有新的更新时调用的回调。调用时会向该监听器传入一个参数，即 `DeviceMotionMeasurement` 对象。 |

  

订阅设备运动传感器的更新。

返回：`EventSubscription`

一个订阅对象，在你想取消订阅该监听器时可以对其调用 `remove()`。

### `getListenerCount()`

支持的平台：Android、iOS、Web。

返回已注册监听器的数量。

返回：`number`

### `getPermissionsAsync()`

支持的平台：Android、iOS、Web。

检查用户访问传感器的权限。

返回：`Promise<PermissionResponse>`

### `hasListeners()`

支持的平台：Android、iOS、Web。

返回一个 boolean，表示该传感器是否有已注册的监听器。

返回：`boolean`

### `isAvailableAsync()`

支持的平台：Android、iOS、Web。

> 在使用传感器之前，你应始终检查其可用性。

返回设备上是否启用了加速度计。

在移动端 web 上，你必须先在用户交互（即触摸事件）中调用 `DeviceMotion.requestPermissionsAsync()`，然后才能使用该模块。如果 `status` 不等于 `granted`，则应告知最终用户他们可能需要打开设置。

在 **web** 上，该方法会启动一个计时器并等待是否触发事件。这可用于判断 iOS 设备是否在**设置 > Safari > 运动与方向访问**中禁用了 **device orientation** API。由于 `DeviceMotion` 现在被视为安全 API，某些设备在站点未通过 **HTTPS** 托管时也不会触发事件。没有用于检测 `DeviceMotion` 状态的正式 API，因此该 API 在 web 上有时可能不可靠。

返回：`Promise<boolean>`

一个 promise，resolve 后给出一个 `boolean`，表示设备运动传感器是否可用。

### `removeAllListeners()`

支持的平台：Android、iOS、Web。

移除所有已注册的监听器。

返回：`void`

> **已弃用：** 请改用 subscription.remove()。

### `removeSubscription(subscription)`

支持的平台：Android、iOS、Web。

| 参数 | 类型 |
| --- | --- |
| `subscription` | `EventSubscription` |

  

返回：`void`

### `requestPermissionsAsync()`

支持的平台：Android、iOS、Web。

请求用户授予访问传感器的权限。

返回：`Promise<PermissionResponse>`

### `setUpdateInterval(intervalMs)`

支持的平台：Android、iOS、Web。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `intervalMs` | `number` | 传感器更新之间期望的间隔，单位为毫秒。从 Android 12（API 级别 31）起，系统对每个传感器的更新有 200Hz 的限制。如果你需要大于 200Hz 的更新间隔，应在 app.json 的 permissions 字段中添加 android.permission.HIGH_SAMPLING_RATE_SENSORS；如果你使用的是已有的 React Native 工程，则在 AndroidManifest.xml 中添加 <uses-permission android:name="android.permission.HIGH_SAMPLING_RATE_SENSORS"/>。 |

  

设置传感器更新间隔。

返回：`void`

## 接口

### `Subscription`

支持的平台：Android、iOS、Web。

一个订阅对象，可方便地从 emitter 上移除事件监听器。

Subscription 方法

### `remove()`

支持的平台：Android、iOS、Web。

移除创建该订阅所对应的事件监听器。调用该函数后，监听器将不再从 emitter 接收任何事件。

返回：`void`

## 类型

### `DeviceMotionMeasurement`

支持的平台：Android、iOS、Web。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| acceleration | `null \| { timestamp: number, x: number, y: number, z: number }` | 设备在三个轴上的加速度，是一个带有 `x`、`y`、`z` 键的对象。单位为米每二次方秒（m/s^2）。 |
| accelerationIncludingGravity | `{ timestamp: number, x: number, y: number, z: number }` | 在三个轴上叠加了重力影响的设备加速度，是一个带有 `x`、`y`、`z` 键的对象。单位为米每二次方秒（m/s^2）。 |
| interval | `number` | 从原生平台获取数据的间隔。单位为**毫秒**（ms）。 |
| orientation | [DeviceMotionOrientation](./devicemotion.md#devicemotionorientation) | 基于屏幕旋转的设备方向。取值为以下之一：`0`（竖屏）、`90`（向右横屏）、`180`（上下颠倒）、`-90`（向左横屏）。 |
| rotation | `{ alpha: number, beta: number, gamma: number, timestamp: number }` | 设备在空间中的方向，是一个带有 alpha、beta、gamma 键的对象，其中 alpha 表示绕 Z 轴的旋转，beta 表示绕 X 轴的旋转，gamma 表示绕 Y 轴的旋转。 |
| rotationRate | `null \| { alpha: number, beta: number, gamma: number, timestamp: number }` | 设备在空间中的旋转速率，单位为度每秒（deg/s）。 |

### `PermissionExpiration`

支持的平台：Android、iOS、Web。

字面量类型：`union`

权限过期时间。目前所有权限都是永久授予的。

可接受的值为：`'never'` | `number`

### `PermissionResponse`

支持的平台：Android、iOS、Web。

通过权限获取函数与请求函数得到的对象。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| canAskAgain | `boolean` | 表示是否还能再次向用户请求该特定权限。如果不能，则应引导用户前往"设置"应用来启用或禁用该权限。 |
| expires | `PermissionExpiration` | 确定权限过期的时间。 |
| granted | `boolean` | 一个便利的 boolean，表示权限是否已被授予。 |
| status | [PermissionStatus](./expo.md#permissionstatus) | 确定权限的状态。 |

## 枚举

### `DeviceMotionOrientation`

支持的平台：Android、iOS、Web。

#### `LeftLandscape`

`DeviceMotionOrientation.LeftLandscape = -90`

#### `Portrait`

`DeviceMotionOrientation.Portrait = 0`

#### `RightLandscape`

`DeviceMotionOrientation.RightLandscape = 90`

#### `UpsideDown`

`DeviceMotionOrientation.UpsideDown = 180`

### `PermissionStatus`

支持的平台：Android、iOS、Web。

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

### iOS

该库使用以下用途说明键：

| Info.plist 键 | 说明 |
| --- | --- |
| `NSMotionUsageDescription` | 向用户说明应用为何请求访问设备运动数据的消息。 |
