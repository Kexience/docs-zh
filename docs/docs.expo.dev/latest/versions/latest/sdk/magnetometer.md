---
source_url: https://docs.expo.dev/versions/latest/sdk/magnetometer
source_hash: sha256:8c4d3d2d2a551c5addd37ccabee73994ed7400bd8712235ca74b3e3c0254c270
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Magnetometer

一个提供访问设备磁力计传感器的库。

Android、iOS，已包含在 Expo Go 中

推荐版本：~58.0.5

`expo-sensors` 提供的 `Magnetometer` 可访问设备的磁力计传感器，用于响应并测量以微特斯拉（`μT`）为单位的磁场变化。

你可以用 `Magnetometer` 获取校准后的值，用 `MagnetometerUncalibrated` 获取未校准的原始值。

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

## 用法

```jsx Magnetometer
import { useState, useEffect } from 'react';
import { StyleSheet, Text, TouchableOpacity, View } from 'react-native';
import { Magnetometer } from 'expo-sensors';

export default function Compass() {
  const [{ x, y, z }, setData] = useState({
    x: 0,
    y: 0,
    z: 0,
  });
  const [subscription, setSubscription] = useState(null);

  const _slow = () => Magnetometer.setUpdateInterval(1000);
  const _fast = () => Magnetometer.setUpdateInterval(16);

  const _subscribe = () => {
    setSubscription(
      Magnetometer.addListener(result => {
        setData(result);
      })
    );
  };

  const _unsubscribe = () => {
    subscription && subscription.remove();
    setSubscription(null);
  };

  useEffect(() => {
    _subscribe();
    return () => _unsubscribe();
  }, []);

  return (
    <View style={styles.container}>
      <Text style={styles.text}>Magnetometer:</Text>
      <Text style={styles.text}>x: {x}</Text>
      <Text style={styles.text}>y: {y}</Text>
      <Text style={styles.text}>z: {z}</Text>
      <View style={styles.buttonContainer}>
        <TouchableOpacity onPress={subscription ? _unsubscribe : _subscribe} style={styles.button}>
          <Text>{subscription ? 'On' : 'Off'}</Text>
        </TouchableOpacity>
        <TouchableOpacity onPress={_slow} style={[styles.button, styles.middleButton]}>
          <Text>Slow</Text>
        </TouchableOpacity>
        <TouchableOpacity onPress={_fast} style={styles.button}>
          <Text>Fast</Text>
        </TouchableOpacity>
      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    paddingHorizontal: 10,
  },
  text: {
    textAlign: 'center',
  },
  buttonContainer: {
    flexDirection: 'row',
    alignItems: 'stretch',
    marginTop: 15,
  },
  button: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
    backgroundColor: '#eee',
    padding: 10,
  },
  middleButton: {
    borderLeftWidth: 1,
    borderRightWidth: 1,
    borderColor: '#ccc',
  },
});
```

## API

```js
import { Magnetometer, MagnetometerUncalibrated } from 'expo-sensors';
```

## 类

### `Magnetometer`

支持平台：Android、iOS。

类型：Class extends [DeviceSensor](./sensors.md)<[MagnetometerMeasurement](./magnetometer.md#magnetometermeasurement)\>

Magnetometer 方法

### `addListener(listener)`

支持平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `listener` | Listener<[MagnetometerMeasurement](./magnetometer.md#magnetometermeasurement)\> | 当磁力计有更新时调用的回调。回调被调用时会收到一个参数，即 `MagnetometerMeasurement`。 |

  

订阅磁力计的更新。

返回：`EventSubscription`

一个订阅对象，当你想取消订阅该 listener 时可以调用其 `remove()`。

### `getListenerCount()`

支持平台：Android、iOS。

返回已注册的 listener 数量。

返回：`number`

### `getPermissionsAsync()`

支持平台：Android、iOS。

检查用户访问传感器的权限。

返回：`Promise<PermissionResponse>`

### `hasListeners()`

支持平台：Android、iOS。

返回一个布尔值，表示传感器是否注册了任何 listener。

返回：`boolean`

### `isAvailableAsync()`

支持平台：Android、iOS。

> 在尝试使用传感器之前，你应始终检查其可用性。

检查设备磁力计的可用性。至少需要 Android 2.3（API Level 9）和 iOS 8。

返回：`Promise<boolean>`

一个 Promise，解析为表示传感器是否可用的 `boolean`。

### `removeAllListeners()`

支持平台：Android、iOS。

移除所有已注册的 listener。

返回：`void`

> **已废弃：** 请改用 subscription.remove()。

### `removeSubscription(subscription)`

支持平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `subscription` | `EventSubscription` |

  

返回：`void`

### `requestPermissionsAsync()`

支持平台：Android、iOS。

请求用户授予访问传感器的权限。

返回：`Promise<PermissionResponse>`

### `setUpdateInterval(intervalMs)`

支持平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `intervalMs` | `number` | 传感器两次更新之间期望的间隔，单位为毫秒。从 Android 12（API level 31）开始，系统对每个传感器的更新有 200Hz 的限制。如果你需要大于 200Hz 的更新频率，应在 app.json 的 permissions 字段中加入 android.permission.HIGH_SAMPLING_RATE_SENSORS；如果你使用的是现有的 React Native 项目，则在 AndroidManifest.xml 中加入 <uses-permission android:name="android.permission.HIGH_SAMPLING_RATE_SENSORS"/>。 |

  

设置传感器更新的间隔。

返回：`void`

## 接口

### `Subscription`

支持平台：Android、iOS。

一个订阅对象，可以方便地从事件发射器中移除事件监听器。

Subscription 方法

### `remove()`

支持平台：Android、iOS。

移除创建该订阅时所对应的事件监听器。调用此函数后，该监听器将不再从发射器接收任何事件。

返回：`void`

## 类型

### `MagnetometerMeasurement`

支持平台：Android、iOS。

其中每个键表示沿对应轴测得的磁场强度，单位为微特斯拉（`μT`）。

| Property | Type | Description |
| --- | --- | --- |
| timestamp | `number` | 测量的时间戳，单位为秒。 |
| x | `number` | 表示在 X 轴上记录的磁场强度的值。 |
| y | `number` | 表示在 Y 轴上记录的磁场强度的值。 |
| z | `number` | 表示在 Z 轴上记录的磁场强度的值。 |

### `PermissionExpiration`

支持平台：Android、iOS。

字面量类型：`union`

权限过期时间。目前所有权限都是永久授予的。

可选值：`'never'` | `number`

### `PermissionResponse`

支持平台：Android、iOS。

由权限的 get 和 request 函数获得的对象。

| Property | Type | Description |
| --- | --- | --- |
| canAskAgain | `boolean` | 表示是否可以再次向用户请求该特定权限。如果不能，应将用户引导到 Settings 应用以启用或禁用该权限。 |
| expires | `PermissionExpiration` | 确定权限过期的时间。 |
| granted | `boolean` | 一个便捷的布尔值，表示该权限是否已授予。 |
| status | [PermissionStatus](./expo.md#permissionstatus) | 确定权限的状态。 |

## 枚举

### `PermissionStatus`

支持平台：Android、iOS。

#### `DENIED`

`PermissionStatus.DENIED = "denied"`

用户已拒绝该权限。

#### `GRANTED`

`PermissionStatus.GRANTED = "granted"`

用户已授予该权限。

#### `UNDETERMINED`

`PermissionStatus.UNDETERMINED = "undetermined"`

用户尚未授予或拒绝该权限。
