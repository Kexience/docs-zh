---
source_url: https://docs.expo.dev/versions/latest/sdk/accelerometer
source_hash: sha256:a781b0703f003e3f7613dea82af356b7a48bc5cce26cdef7a68369706e68e253
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Accelerometer

提供访问设备加速度计传感器的库。

Android、iOS（仅真机）、Web，已包含在 Expo Go 中

推荐版本：~58.0.5

`expo-sensors` 中的 `Accelerometer` 提供对设备加速度计的访问，并附带相关监听器，用来响应三维空间中加速度的变化，也就是任何移动或振动。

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

```jsx Basic Accelerometer usage
import { useState, useEffect } from 'react';
import { StyleSheet, Text, TouchableOpacity, View } from 'react-native';
import { Accelerometer } from 'expo-sensors';

export default function App() {
  const [{ x, y, z }, setData] = useState({
    x: 0,
    y: 0,
    z: 0,
  });
  const [subscription, setSubscription] = useState(null);

  const _slow = () => Accelerometer.setUpdateInterval(1000);
  const _fast = () => Accelerometer.setUpdateInterval(16);

  const _subscribe = () => {
    setSubscription(Accelerometer.addListener(setData));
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
      <Text style={styles.text}>Accelerometer: (in gs where 1g = 9.81 m/s^2)</Text>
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
    paddingHorizontal: 20,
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
import { Accelerometer } from 'expo-sensors';
```

## 类

### `Accelerometer`

支持的平台：Android、iOS、Web。

类型：Class，继承自 [DeviceSensor](./sensors.md)<[AccelerometerMeasurement](./accelerometer.md#accelerometermeasurement)\>

可订阅传感器的基类。该类发出的事件是由参数类型 `Measurement` 指定的测量值。

Accelerometer 方法

### `addListener(listener)`

支持的平台：Android、iOS、Web。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `listener` | Listener<[AccelerometerMeasurement](./accelerometer.md#accelerometermeasurement)\> | 当有加速度计更新可用时调用的回调。回调被调用时会收到单个参数，即 `AccelerometerMeasurement` 对象。 |

  

订阅加速度计的更新。

返回：`EventSubscription`

一个订阅对象，当你想取消监听时可以调用它的 `remove()`。

### `getListenerCount()`

支持的平台：Android、iOS、Web。

返回已注册的监听器数量。

返回：`number`

### `getPermissionsAsync()`

支持的平台：Android、iOS、Web。

检查用户访问传感器的权限。

返回：`Promise<PermissionResponse>`

### `hasListeners()`

支持的平台：Android、iOS、Web。

返回一个布尔值，表示传感器是否注册了任何监听器。

返回：`boolean`

### `isAvailableAsync()`

支持的平台：Android、iOS、Web。

> 在尝试使用传感器之前，应始终检查其可用性。

返回加速度计在设备上是否已启用。

在移动端 web 上，你必须先在用户交互（即触摸事件）中调用 `Accelerometer.requestPermissionsAsync()`，然后才能使用此模块。如果 `status` 不等于 `granted`，则应告知最终用户可能需要打开设置。

在 **web** 上，这会启动一个计时器并等待看是否有事件被触发。这可以用来预测 iOS 设备是否在 **Settings > Safari > Motion & Orientation Access** 中禁用了 **设备方向** API。有些设备在站点未以 **HTTPS** 托管时也不会触发，因为 `DeviceMotion` 现在被视为安全 API。检测 `DeviceMotion` 状态没有正式 API，因此该 API 在 web 上有时并不可靠。

返回：`Promise<boolean>`

一个 Promise，解析为一个表示加速度计可用性的 `boolean`。

### `removeAllListeners()`

支持的平台：Android、iOS、Web。

移除所有已注册的监听器。

返回：`void`

> **已废弃：** 请改用 subscription.remove()。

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
| `intervalMs` | `number` | 传感器更新之间期望的间隔，以毫秒为单位。从 Android 12（API 级别 31）开始，系统对每个传感器更新的限制为 200Hz。如果你需要大于 200Hz 的更新间隔，应在 app.json 的 permissions 字段中添加 android.permission.HIGH_SAMPLING_RATE_SENSORS，或者如果你使用的是现有 React Native 项目，则在 AndroidManifest.xml 中添加 <uses-permission android:name="android.permission.HIGH_SAMPLING_RATE_SENSORS"/>。 |

  

设置传感器更新间隔。

返回：`void`

## 接口

### `Subscription`

支持的平台：Android、iOS、Web。

一个订阅对象，可方便地从事件发射器中移除事件监听器。

Subscription 方法

### `remove()`

支持的平台：Android、iOS、Web。

移除为该订阅创建的事件监听器。调用此函数后，监听器将不再从发射器接收任何事件。

返回：`void`

## 类型

### `AccelerometerMeasurement`

支持的平台：Android、iOS、Web。

其中每个键表示沿对应坐标轴的加速度，单位为 g-force（以 `g` 计量）。

`g` 是重力加速度单位，等于地球重力场产生的加速度（`9.81 m/s^2`）。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| timestamp | `number` | 测量时间戳，以秒为单位。 |
| x | `number` | 设备报告的 X 轴 `g` 值。 |
| y | `number` | 设备报告的 Y 轴 `g` 值。 |
| z | `number` | 设备报告的 Z 轴 `g` 值。 |

### `PermissionExpiration`

支持的平台：Android、iOS、Web。

字面量类型：`union`

权限过期时间。目前所有权限都是永久授予的。

可接受的值为：`'never'` | `number`

### `PermissionResponse`

支持的平台：Android、iOS、Web。

通过权限 get 和 request 函数获得的对象。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| canAskAgain | `boolean` | 表示是否可以再次向用户请求该特定权限。如果不可以，应将用户引导到“设置”应用以启用或禁用该权限。 |
| expires | `PermissionExpiration` | 确定权限过期的时间。 |
| granted | `boolean` | 一个便捷布尔值，表示权限是否已授予。 |
| status | [PermissionStatus](./expo.md#permissionstatus) | 确定权限的状态。 |

## 枚举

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
