---
source_url: https://docs.expo.dev/versions/latest/sdk/barometer
source_hash: sha256:49e050b8282e5aae4d07a0047ef884c5e2757e1b6c75e3ac51f6dafca8560e23
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Barometer

提供访问设备气压计传感器的库。

Android、iOS（仅真机），已包含在 Expo Go 中

推荐版本：~58.0.5

`expo-sensors` 中的 `Barometer` 提供对设备气压计传感器的访问，用于响应气压变化，气压以百帕（`hPa`）计量。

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

如果你要在[现有 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 用法

```jsx Basic Barometer usage
import { useState } from 'react';
import { StyleSheet, Text, TouchableOpacity, View, Platform } from 'react-native';
import { Barometer } from 'expo-sensors';

export default function App() {
  const [{ pressure, relativeAltitude }, setData] = useState({ pressure: 0, relativeAltitude: 0 });
  const [subscription, setSubscription] = useState(null);

  const toggleListener = () => {
    subscription ? unsubscribe() : subscribe();
  };

  const subscribe = () => {
    setSubscription(Barometer.addListener(setData));
  };

  const unsubscribe = () => {
    subscription && subscription.remove();
    setSubscription(null);
  };

  return (
    <View style={styles.wrapper}>
      <Text>Barometer: Listener {subscription ? 'ACTIVE' : 'INACTIVE'}</Text>
      <Text>Pressure: {pressure} hPa</Text>
      <Text>
        Relative Altitude:{' '}
        {Platform.OS === 'ios' ? `${relativeAltitude} m` : `Only available on iOS`}
      </Text>
      <TouchableOpacity onPress={toggleListener} style={styles.button}>
        <Text>Toggle listener</Text>
      </TouchableOpacity>
    </View>
  );
}

const styles = StyleSheet.create({
  button: {
    justifyContent: 'center',
    alignItems: 'center',
    backgroundColor: '#eee',
    padding: 10,
    marginTop: 15,
  },
  wrapper: {
    flex: 1,
    alignItems: 'stretch',
    justifyContent: 'center',
    paddingHorizontal: 20,
  },
});
```

## API

```js
import { Barometer } from 'expo-sensors';
```

## 类

### `Barometer`

支持的平台：Android、iOS。

类型：Class，继承自 [DeviceSensor](./sensors.md)<[BarometerMeasurement](./barometer.md#barometermeasurement)\>

Barometer 方法

### `addListener(listener)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `listener` | Listener<[BarometerMeasurement](./barometer.md#barometermeasurement)\> | 当有气压计更新可用时调用的回调。回调被调用时会收到单个参数，即 `BarometerMeasurement`。 |

  

订阅气压计的更新。

返回：`EventSubscription`

一个订阅对象，当你想取消监听时可以调用它的 `remove()`。

示例

```ts
const subscription = Barometer.addListener(({ pressure, relativeAltitude }) => {
  console.log({ pressure, relativeAltitude });
});
```

### `getListenerCount()`

支持的平台：Android、iOS。

返回已注册的监听器数量。

返回：`number`

### `getPermissionsAsync()`

支持的平台：Android、iOS。

检查用户访问传感器的权限。

返回：`Promise<PermissionResponse>`

### `hasListeners()`

支持的平台：Android、iOS。

返回一个布尔值，表示传感器是否注册了任何监听器。

返回：`boolean`

### `isAvailableAsync()`

支持的平台：Android、iOS。

> 在尝试使用传感器之前，应始终检查其可用性。

检查设备气压计是否可用。至少需要 Android 2.3（API 级别 9）和 iOS 8。

返回：`Promise<boolean>`

一个 Promise，解析为一个表示传感器可用性的 `boolean`。

### `removeAllListeners()`

支持的平台：Android、iOS。

移除所有已注册的监听器。

返回：`void`

> **已废弃：** 请改用 subscription.remove()。

### `removeSubscription(subscription)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `subscription` | `EventSubscription` |

  

返回：`void`

### `requestPermissionsAsync()`

支持的平台：Android、iOS。

请求用户授予访问传感器的权限。

返回：`Promise<PermissionResponse>`

### `setUpdateInterval(intervalMs)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `intervalMs` | `number` | 传感器更新之间期望的间隔，以毫秒为单位。从 Android 12（API 级别 31）开始，系统对每个传感器更新的限制为 200Hz。如果你需要大于 200Hz 的更新间隔，应在 app.json 的 permissions 字段中添加 android.permission.HIGH_SAMPLING_RATE_SENSORS，或者如果你使用的是现有 React Native 项目，则在 AndroidManifest.xml 中添加 <uses-permission android:name="android.permission.HIGH_SAMPLING_RATE_SENSORS"/>。 |

  

设置传感器更新间隔。

返回：`void`

## 接口

### `Subscription`

支持的平台：Android、iOS。

一个订阅对象，可方便地从事件发射器中移除事件监听器。

Subscription 方法

### `remove()`

支持的平台：Android、iOS。

移除为该订阅创建的事件监听器。调用此函数后，监听器将不再从发射器接收任何事件。

返回：`void`

## 类型

### `BarometerMeasurement`

支持的平台：Android、iOS。

原生传感器返回的海拔数据。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| pressure | `number` | 以百帕（`hPa`）为单位的测量值。 |
| relativeAltitude(optional) | `number` | 支持的平台：iOS。以米（`m`）为单位的测量值。 |
| timestamp | `number` | 测量时间戳，以秒为单位。 |

### `PermissionExpiration`

支持的平台：Android、iOS。

字面量类型：`union`

权限过期时间。目前所有权限都是永久授予的。

可接受的值为：`'never'` | `number`

### `PermissionResponse`

支持的平台：Android、iOS。

通过权限 get 和 request 函数获得的对象。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| canAskAgain | `boolean` | 表示是否可以再次向用户请求该特定权限。如果不可以，应将用户引导到“设置”应用以启用或禁用该权限。 |
| expires | `PermissionExpiration` | 确定权限过期的时间。 |
| granted | `boolean` | 一个便捷布尔值，表示权限是否已授予。 |
| status | [PermissionStatus](./expo.md#permissionstatus) | 确定权限的状态。 |

## 枚举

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

## 单位与提供方

| 操作系统 | 单位 | 提供方 | 说明 |
| --- | --- | --- | --- |
| iOS | _`hPa`_ | [`CMAltimeter`](https://developer.apple.com/documentation/coremotion/cmaltimeter) | 海拔事件反映的是当前海拔的变化，而不是绝对海拔。 |
| Android | _`hPa`_ | [`Sensor.TYPE_PRESSURE`](https://developer.android.com/reference/android/hardware/Sensor#TYPE_PRESSURE) | 监测气压变化。 |
| Web | ✗ | ✗ | 此传感器在 web 上不可用，也无法访问。如果你尝试获取数据，将抛出 `UnavailabilityError`。 |
