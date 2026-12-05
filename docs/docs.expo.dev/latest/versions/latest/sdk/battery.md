---
source_url: https://docs.expo.dev/versions/latest/sdk/battery
source_hash: sha256:d71c97fdced380f3dcee74259551352111e420f3f83fdfef17e6096bb59cfd87
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Battery

一个提供物理设备电池信息以及相应事件监听器的库。

Android、iOS（仅真机）、Web，已包含在 Expo Go 中

推荐版本：~58.0.4

`expo-battery` 提供物理设备的电池信息（例如电量、设备是否在充电等），以及相应的事件监听器。

> **注意：** 在 Web 上，`expo-battery` 依赖 [Battery Status API](https://developer.mozilla.org/en-US/docs/Web/API/Battery_Status_API)，而该 API 仅在基于 Chromium 的浏览器（Chrome、Edge、Opera）中实现。在不支持的浏览器上，[`getBatteryLevelAsync()`](./battery.md#getbatterylevelasync) 会返回 `-1`，[`getBatteryStateAsync()`](./battery.md#getbatterystateasync) 会返回 `BatteryState.UNKNOWN`。

## 安装

```sh
# npm
npx expo install expo-battery

# yarn
yarn expo install expo-battery

# pnpm
pnpm expo install expo-battery

# bun
bun expo install expo-battery
```

如果你要在[现有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 用法

```jsx Basic Battery usage
import { useBatteryLevel } from 'expo-battery';
import { StyleSheet, Text, View } from 'react-native';

export default function App() {
  const batteryLevel = useBatteryLevel();

  return (
    <View style={styles.container}>
      <Text>Current Battery Level: {batteryLevel}</Text>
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
import * as Battery from 'expo-battery';
```

## Hooks

### `useBatteryLevel()`

支持的平台：Android、iOS、Web。

获取设备的电池电量，行为同 [`getBatteryLevelAsync`](./battery.md#getbatterylevelasync)。

返回：`number`

设备的电池电量。

示例

```ts
const batteryLevel = useBatteryLevel();
```

### `useBatteryState()`

支持的平台：Android、iOS、Web。

获取设备的电池状态，行为同 [`getBatteryStateAsync`](./battery.md#getbatterystateasync)。

返回：`BatteryState`

设备的电池状态。

示例

```ts
const batteryState = useBatteryState();
```

### `useLowPowerMode()`

支持的平台：Android、iOS、Web。

布尔值，表示设备是否处于低电量模式或省电模式，行为同 [`isLowPowerModeEnabledAsync`](./battery.md#islowpowermodeenabledasync)。

返回：`boolean`

返回一个布尔值，表示设备是否处于低电量模式。

示例

```ts
const lowPowerMode = useLowPowerMode();
```

### `usePowerState()`

支持的平台：Android、iOS、Web。

获取设备的电源状态信息，行为同 [`getPowerStateAsync`](./battery.md#getpowerstateasync)。

返回：`PowerState`

返回电源状态信息。

示例

```ts
const { lowPowerMode, batteryLevel, batteryState } = usePowerState();
```

## 方法

### `getBatteryLevelAsync()`

支持的平台：Android、iOS、Web。

以 `0` 到 `1`（含两端）之间的数字获取设备的电池电量。如果设备不支持读取电量，此方法返回 `-1`。在 Web 上，此方法始终返回 `1`。

返回：`Promise<number>`

一个 `Promise`，完成时得到一个 `0` 到 `1` 之间的数字，表示电池电量；如果设备不提供该信息，则为 `-1`。

示例

```ts
await Battery.getBatteryLevelAsync();
// 0.759999
```

### `getBatteryStateAsync()`

支持的平台：Android、iOS、Web。

告知电池的当前状态。在 Web 上，该值始终为 `BatteryState.UNKNOWN`。

返回：`Promise<BatteryState>`

返回一个 `Promise`，完成时得到表示设备处于五种状态中哪一种的 [`Battery.BatteryState`](./battery.md#batterystate) 枚举值。

示例

```ts
await Battery.getBatteryStateAsync();
// BatteryState.CHARGING
```

### `getPowerStateAsync()`

支持的平台：Android、iOS、Web。

获取设备的电源状态，包括电池电量、是否接入电源，以及系统当前是否运行在省电模式（Android）或低电量模式（iOS）下。此方法会重新抛出在读取任一项电源状态信息时发生的错误。

返回：`Promise<PowerState>`

返回一个 `Promise`，完成时得到 [`PowerState`](./battery.md#powerstate) 对象。

示例

```ts
await Battery.getPowerStateAsync();
// {
//   batteryLevel: 0.759999,
//   batteryState: BatteryState.UNPLUGGED,
//   lowPowerMode: true,
// }
```

### `isAvailableAsync()`

支持的平台：Android、iOS、Web。

返回电池 API 在当前设备上是否可用。该值在 Android 和 iOS 真机上为 `true`，在 iOS 模拟器上为 `false`。在 Web 上，它取决于浏览器是否支持 Web 电池 API。

返回：`Promise<boolean>`

### `isBatteryOptimizationEnabledAsync()`

支持的平台：Android、iOS、Web。

检查你的应用是否启用了电池优化。如果你的应用启用了电池优化，当应用进入 doze 模式时后台任务可能会受影响。（仅限 Android 6.0 及以上）

返回：`Promise<boolean>`

返回一个 `Promise`，完成时得到一个 `boolean` 值，`true` 表示启用了电池优化，`false` 表示已禁用。（仅限 Android）

示例

```ts
await Battery.isBatteryOptimizationEnabledAsync();
// true
```

### `isLowPowerModeEnabledAsync()`

支持的平台：Android、iOS、Web。

获取 Android 上省电模式、iOS 上低电量模式的当前状态。如果平台不支持低电量模式上报（例如 Web、较旧的 Android 设备），上报的低电量状态始终为 `false`，即使设备实际处于低电量模式。

返回：`Promise<boolean>`

返回一个 `Promise`，完成时得到一个 `boolean` 值，`true` 表示启用了低电量模式，`false` 表示已禁用。

示例

省电模式（Android）或低电量模式（iOS）已启用。

```ts
await Battery.isLowPowerModeEnabledAsync();
// true
```

## 事件订阅

### `addBatteryLevelListener(listener)`

支持的平台：Android、iOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `listener` | (event: [BatteryLevelEvent](./battery.md#batterylevelevent)) => void | 电池电量变化时调用的回调。回调只接收一个参数，即带 `batteryLevel` 键的对象。 |

  

订阅电池电量变化更新。

在 Android 设备上，只有当发生显著变化时才会触发该事件，即电量低于 [`android.intent.action.BATTERY_LOW`](https://developer.android.com/reference/android/content/Intent#ACTION_BATTERY_LOW) 或从低电量回升到 [`android.intent.action.BATTERY_OKAY`](https://developer.android.com/reference/android/content/Intent#ACTION_BATTERY_OKAY) 以上。更多信息请参阅 Android 文档中的[监控电池电量与充电状态](https://developer.android.com/training/monitoring-device-state/battery-monitoring)。

在 iOS 设备上，电量下降 1% 或更多时会触发该事件，但每分钟最多触发一次。

在 Web 上，该事件永不触发。

返回：`EventSubscription`

一个 `Subscription` 对象，你可以调用其 `remove()` 来取消该监听。

### `addBatteryStateListener(listener)`

支持的平台：Android、iOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `listener` | (event: [BatteryStateEvent](./battery.md#batterystateevent)) => void | 电池状态变化时调用的回调。回调只接收一个参数，即带 `batteryState` 键的对象。 |

  

订阅电池状态变化更新，以接收表示设备处于五种状态中哪一种的 [`Battery.BatteryState`](./battery.md#batterystate) 枚举值的对象。

在 Web 上，该事件永不触发。

返回：`EventSubscription`

一个 `Subscription` 对象，你可以调用其 `remove()` 来取消该监听。

### `addLowPowerModeListener(listener)`

支持的平台：Android、iOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `listener` | (event: [PowerModeEvent](./battery.md#powermodeevent)) => void | 省电模式（Android）或低电量模式（iOS）变化时调用的回调。回调只接收一个参数，即带 `lowPowerMode` 键的对象。 |

  

订阅省电模式（Android）或低电量模式（iOS）的更新。每当电源模式切换时都会触发该事件。

在 Web 上，该事件永不触发。

返回：`EventSubscription`

一个 `Subscription` 对象，你可以调用其 `remove()` 来取消该监听。

## 接口

### `Subscription`

支持的平台：Android、iOS、Web。

一个订阅对象，便于从 emitter 上移除事件监听器。

Subscription 方法

### `remove()`

支持的平台：Android、iOS、Web。

移除已创建订阅的事件监听器。调用此函数后，该监听器将不再从 emitter 收到任何事件。

返回：`void`

## 类型

### `BatteryLevelEvent`

支持的平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| batteryLevel | `number` | `0` 到 `1`（含两端）之间的数字；如果电量未知，则为 `-1`。 |

### `BatteryStateEvent`

支持的平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| batteryState | [BatteryState](./battery.md#batterystate) | 表示电池状态的枚举值。 |

### `PowerModeEvent`

支持的平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| lowPowerMode | `boolean` | 一个布尔值，`true` 表示低电量模式已开启，`false` 表示已关闭。 |

### `PowerState`

支持的平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| batteryLevel | `number` | `0` 到 `1`（含两端）之间的数字；如果电量未知，则为 `-1`。 |
| batteryState | [BatteryState](./battery.md#batterystate) | 表示电池状态的枚举值。 |
| lowPowerMode | `boolean` | 一个布尔值，`true` 表示低电量模式已开启，`false` 表示已关闭。 |

## 枚举

### `BatteryState`

支持的平台：Android、iOS、Web。

#### `UNKNOWN`

`BatteryState.UNKNOWN = 0`

电池状态未知或无法读取时。

#### `UNPLUGGED`

`BatteryState.UNPLUGGED = 1`

电池正在放电（通常未连接电源）时。在 Android 上这对应 [`BATTERY_STATUS_DISCHARGING`](https://developer.android.com/reference/android/os/BatteryManager#BATTERY_STATUS_DISCHARGING)。

#### `CHARGING`

`BatteryState.CHARGING = 2`

电池正在充电时。

#### `FULL`

`BatteryState.FULL = 3`

电池电量已满时。

#### `NOT_CHARGING`

支持的平台：Android。

`BatteryState.NOT_CHARGING = 4`

连接电源（AC/USB/无线）但电池未在充电，例如电池保护将充电限制在 80%，或优化充电暂停时。这与 `UNPLUGGED`（依靠电池放电）不同。在 iOS 和 Web 上，永远不会返回该值。
