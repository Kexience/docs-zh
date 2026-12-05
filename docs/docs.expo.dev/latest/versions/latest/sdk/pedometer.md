---
source_url: https://docs.expo.dev/versions/latest/sdk/pedometer
source_hash: sha256:c45b4830e2e4e923988fd216aea5c4c56906104c3b3e0605014807c2b0b45083
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Pedometer

提供访问设备计步器传感器的库。

Android、iOS，已包含在 Expo Go 中

推荐版本：~58.0.5

`expo-sensors` 中的 `Pedometer` 在 Android 上使用系统的 `hardware.Sensor`、在 iOS 上使用 Core Motion 来获取用户的步数，还允许你订阅计步器更新。

> 计步器在 Android 版的 Expo Go 中不可用。Expo Go 不包含计步器所需的 `ACTIVITY_RECOGNITION` 权限。有了此权限，Google Play 可能把 Expo Go 归类为健康类应用。要在 Android 上使用计步器，请创建[开发构建](https://docs.expo.dev/develop/development-builds/introduction.md)。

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

```jsx Pedometer
import { useState, useEffect } from 'react';
import { StyleSheet, Text, View } from 'react-native';
import { Pedometer } from 'expo-sensors';

export default function App() {
  const [isPedometerAvailable, setIsPedometerAvailable] = useState('checking');
  const [pastStepCount, setPastStepCount] = useState(0);
  const [currentStepCount, setCurrentStepCount] = useState(0);

  const subscribe = async () => {
    const isAvailable = await Pedometer.isAvailableAsync();
    setIsPedometerAvailable(String(isAvailable));

    if (isAvailable) {
      const end = new Date();
      const start = new Date();
      start.setDate(end.getDate() - 1);

      const pastStepCountResult = await Pedometer.getStepCountAsync(start, end);
      if (pastStepCountResult) {
        setPastStepCount(pastStepCountResult.steps);
      }

      return Pedometer.watchStepCount(result => {
        setCurrentStepCount(result.steps);
      });
    }
  };

  useEffect(() => {
    const subscriptionPromise = subscribe();

    return () => {
      subscriptionPromise.then(subscription => subscription?.remove());
    };
  }, []);

  return (
    <View style={styles.container}>
      <Text>Pedometer.isAvailableAsync(): {isPedometerAvailable}</Text>
      <Text>Steps taken in the last 24 hours: {pastStepCount}</Text>
      <Text>Walk! And watch this go up: {currentStepCount}</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    marginTop: 15,
    alignItems: 'center',
    justifyContent: 'center',
  },
});
```

## API

```js
import { Pedometer } from 'expo-sensors';
```

## 方法

### `Pedometer.getPermissionsAsync()`

支持的平台：Android、iOS。

检查用户访问计步器的权限。

返回：`Promise<PermissionResponse>`

### `Pedometer.getStepCountAsync(start, end)`

支持的平台：iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `start` | [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) | 表示统计步数范围开始日期的日期。 |
| `end` | [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) | 表示统计步数范围结束日期的日期。 |

  

获取两个日期之间的步数。

返回：`Promise<PedometerResult>`

返回一个 Promise，其解析值为 [`PedometerResult`](./pedometer.md#pedometerresult)。

正如 [Apple 文档所述](https://developer.apple.com/documentation/coremotion/cmpedometer/1613946-querypedometerdatafromdate?language=objc)：

> 系统只存储过去七天的数据供你获取。指定的开始日期早于七天前时，只会返回可用的数据。

### `Pedometer.isAvailableAsync()`

支持的平台：Android、iOS。

返回计步器在设备上是否已启用。

返回：`Promise<boolean>`

返回一个 Promise，其解析值为 `boolean`，表示此设备上是否有可用的计步器。

### `Pedometer.requestPermissionsAsync()`

支持的平台：Android、iOS。

请求用户授予访问计步器的权限。

返回：`Promise<PermissionResponse>`

### `Pedometer.watchStepCount(callback)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `callback` | [PedometerUpdateCallback](./pedometer.md#pedometerupdatecallbackresult) | 当有新的步数数据可用时调用的回调。回调会收到单个参数，即 [`PedometerResult`](./pedometer.md#pedometerresult)。 |

  

订阅计步器更新。

返回：`EventSubscription`

返回一个 [`Subscription`](./pedometer.md#subscription)，让你可以在想取消监听时调用 `remove()`。

> 应用处于后台时不会收到计步器更新。作为替代方案，在 Android 上可以使用基于 [`Health Connect API`](https://developer.android.com/health-and-fitness/guides/health-connect) 的其他方案；在 iOS 上可以用 `getStepCountAsync` 方法获取两个日期之间的步数。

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

### `PedometerResult`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| steps | `number` | 在给定日期之间走过的步数。 |

### `PedometerUpdateCallback(result)`

支持的平台：Android、iOS。

以参数形式提供事件结果的回调函数。

| 参数 | 类型 |
| --- | --- |
| `result` | [PedometerResult](./pedometer.md#pedometerresult) |

返回：

`void`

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
