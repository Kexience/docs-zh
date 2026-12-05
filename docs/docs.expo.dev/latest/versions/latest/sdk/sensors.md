---
source_url: https://docs.expo.dev/versions/latest/sdk/sensors
source_hash: sha256:01d38a97de470fd79ae935959d33f4780e554b1b58d1fd459294eebcd4c19a01
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Sensors

一个提供访问设备加速度计、气压计、运动传感器、陀螺仪、光线传感器、磁力计和计步器功能的库。

Android、iOS、Web，已包含在 Expo Go 中

推荐版本：~58.0.5

`expo-sensors` 提供了多种 API，用于访问设备传感器，以测量运动、方向、气压、磁场、环境光和步数。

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

如果你要在[现有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 在应用配置中配置

如果你的项目使用 config plugin（[持续原生生成（CNG）](../../../workflow/continuous-native-generation.md)），就可以通过 `expo-sensors` 内置的 [config plugin](https://docs.expo.dev/config-plugins/introduction.md) 来配置它。该插件允许你配置各种无法在运行时设置、需要重新构建应用二进制才能生效的属性。如果你的应用**不**使用 CNG，则需要手动配置这个库。

### 带 config plugin 的 app.json 示例

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-sensors",
        {
          "motionPermission": "Allow $(PRODUCT_NAME) to access your device motion"
        }
      ]
    ]
  }
}
```

### 可配置属性

| Name | Default | Description |
| --- | --- | --- |
| `motionPermission` | `"Allow $(PRODUCT_NAME) to access your device motion"` | 仅适用于：iOS。一个字符串，用于设置 [`NSMotionUsageDescription`](./sensors.md#permission-nsmotionusagedescription) 权限提示信息；设为 `false` 可禁用运动权限。 |

## API

```js
import * as Sensors from 'expo-sensors';
// OR
import {
  Accelerometer,
  Barometer,
  DeviceMotion,
  Gyroscope,
  LightSensor,
  Magnetometer,
  MagnetometerUncalibrated,
  Pedometer,
} from 'expo-sensors';
```

## 权限

### Android

从 Android 12（API 级别 31）开始，系统对每个传感器的更新频率限制为 200Hz。

如果你需要高于 200Hz 的更新间隔，必须在 **app.json** 中的 [`expo.android.permissions`](../config/app.md#permissions) 数组里添加以下权限。

| Android permission | Description |
| --- | --- |
| `HIGH_SAMPLING_RATE_SENSORS` | 允许应用以高于 200 Hz 的采样率访问传感器数据。 |

#### 你是在现有的 React Native 应用中使用这个库吗？

如果你没有使用持续原生生成（[CNG](../../../workflow/continuous-native-generation.md)），或者你在手动使用原生 **android** 项目，请把 `HIGH_SAMPLING_RATE_SENSORS` 权限添加到项目的 **android/app/src/main/AndroidManifest.xml** 中：

```xml
<uses-permission android:name="android.permission.HIGH_SAMPLING_RATE_SENSORS" />
```

### iOS

这个库会用到以下用途描述键：

| Info.plist key | Description |
| --- | --- |
| `NSMotionUsageDescription` | 一条告诉用户应用为何请求访问设备运动数据的说明信息。 |

## 可用的传感器

更多信息请参阅你感兴趣的传感器文档：

[Accelerometer](./accelerometer.md) — 在所有平台上测量设备加速度。

[Barometer](./barometer.md) — 在 Android 和 iOS 平台上测量气压。

[DeviceMotion](./devicemotion.md) — 在所有平台上测量设备运动。

[Gyroscope](./gyroscope.md) — 在所有平台上测量设备旋转。

[Magnetometer](./magnetometer.md) — 在 Android 和 iOS 平台上测量磁场。

[LightSensor](./light-sensor.md) — 在 Android 平台上测量环境光。

[Pedometer](./pedometer.md) — 在 Android 和 iOS 平台上测量步数。
