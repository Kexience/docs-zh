---
source_url: https://docs.expo.dev/versions/latest/sdk/network
source_hash: sha256:450a9abceb8deaeaa98a88430ea7a384ddd54c5a26833378824b25919ae53181
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Network

一个提供设备网络信息（如 IP 地址、MAC 地址和飞行模式状态）的库。

Android、iOS、tvOS、Web，已包含在 Expo Go 中

推荐版本：~58.0.6

`expo-network` 提供有关设备网络的有用信息，例如 IP 地址、MAC 地址和飞行模式状态。

## 安装

```sh
# npm
npx expo install expo-network

# yarn
yarn expo install expo-network

# pnpm
pnpm expo install expo-network

# bun
bun expo install expo-network
```

如果你要在[现有 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 配置

在 Android 上，此模块需要访问网络和 Wi-Fi 状态的权限。`ACCESS_NETWORK_STATE` 和 `ACCESS_WIFI_STATE` 权限会自动添加。

## API

```js
import * as Network from 'expo-network';
```

## Hook

### `useNetworkState()`

支持的平台：Android、iOS、tvOS、Web。

返回设备当前的网络状态。此方法会启动网络状态变化的监听，并在卸载前清理。

返回：`NetworkState`

设备当前的网络状态，包括连接状态和类型。

示例

```ts
const networkState = useNetworkState();
console.log(`Current network type: ${networkState.type}`);
```

## 方法

### `Network.getIpAddressAsync()`

支持的平台：Android、iOS、tvOS、Web。

获取设备当前的 IPv4 地址。如果无法获取 IP 地址，则返回 `0.0.0.0`。

在 web 上，此方法使用第三方 [`ipify service`](https://www.ipify.org/) 获取当前设备的公网 IP 地址。

返回：`Promise<string>`

一个 `Promise`，解析为设备主网络接口当前 IP 地址的 `string`。只能是 IPv4 地址。

示例

```ts
await Network.getIpAddressAsync();
// "92.168.32.44"
```

### `Network.getNetworkStateAsync()`

支持的平台：Android、iOS、tvOS、Web。

获取设备当前的网络连接状态。

在 web 上，浏览器不提供 `navigator.connection.type`。因此如果存在活动的网络连接，`type` 字段返回 `NetworkStateType.UNKNOWN`，否则返回 `NetworkStateType.NONE`。

返回：`Promise<NetworkState>`

一个 `Promise`，解析为一个 `NetworkState` 对象。

示例

```ts
await Network.getNetworkStateAsync();
// {
//   type: NetworkStateType.CELLULAR,
//   isConnected: true,
//   isInternetReachable: true,
// }
```

### `Network.isAirplaneModeEnabledAsync()`

支持的平台：Android。

判断设备是否处于飞行模式。

返回：`Promise<boolean>`

返回一个 `Promise`，其中是表示设备是否处于飞行模式的 `boolean` 值。

示例

```ts
await Network.isAirplaneModeEnabledAsync();
// false
```

## 事件订阅

### `Network.addNetworkStateListener(listener)`

支持的平台：Android、iOS、tvOS、Web。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `listener` | (event: [NetworkState](./network.md#networkstate)) => void | 网络状态变化时执行的回调。回调会收到单个参数，即一个包含网络状态相关信息的对象。 |

  

添加一个在网络状态变化时触发的监听器。

返回：`EventSubscription`

一个订阅对象，带有 remove 函数用于取消注册该监听器。

示例

```ts
const subscription = addNetworkStateListener(({ type, isConnected, isInternetReachable }) => {
  console.log(`Network type: ${type}, Connected: ${isConnected}, Internet Reachable: ${isInternetReachable}`);
});
```

## 类型

### `NetworkState`

支持的平台：Android、iOS、tvOS、Web。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| isConnected(optional) | `boolean` | 是否存在活动的网络连接。注意这并不意味着可以访问互联网。如果类型是 `Network.NetworkStateType.NONE` 或 `Network.NetworkStateType.UNKNOWN`，该字段为 `false`，否则为 `true`。 |
| isInternetReachable(optional) | `boolean` | 通过当前活动的网络连接是否可以访问互联网。在 Android 上，这要求活动网络具备互联网能力（`NET_CAPABILITY_INTERNET`）、已验证的互联网访问（`NET_CAPABILITY_VALIDATED`）以及可用的连接状态。VPN 连接还要求下行带宽非零。在 iOS 上，该值始终与 `isConnected` 相同。 |
| type(optional) | [NetworkStateType](./network.md#networkstatetype) | 一个表示当前网络连接类型的 [`NetworkStateType`](./network.md#networkstatetype) 枚举值。 |

### `NetworkStateEvent`

支持的平台：Android、iOS、tvOS、Web。

类型：[NetworkState](./network.md#networkstate)

表示网络状态发生变化时提供更新后网络状态的事件。它作为参数传给用 [`addNetworkStateListener()`](./network.md#networkaddnetworkstatelistenerlistener) 注册的监听器。

## 枚举

### `NetworkStateType`

支持的平台：Android、iOS、tvOS、Web。

Expo 支持的不同设备类型的枚举。

#### `BLUETOOTH`

支持的平台：Android。

`NetworkStateType.BLUETOOTH = "BLUETOOTH"`

通过蓝牙的活动网络连接。

#### `CELLULAR`

支持的平台：Android、iOS。

`NetworkStateType.CELLULAR = "CELLULAR"`

通过移动数据的活动网络连接，或在为网络共享设置上行连接时通过 [`DUN-specific`](https://developer.android.com/reference/android/net/ConnectivityManager#TYPE_MOBILE_DUN) 移动连接的活动网络连接。

#### `ETHERNET`

支持的平台：Android、iOS。

`NetworkStateType.ETHERNET = "ETHERNET"`

通过以太网的活动网络连接。

#### `NONE`

`NetworkStateType.NONE = "NONE"`

未检测到活动的网络连接。

#### `OTHER`

支持的平台：Android。

`NetworkStateType.OTHER = "OTHER"`

通过其他网络连接类型的活动网络连接。

#### `UNKNOWN`

`NetworkStateType.UNKNOWN = "UNKNOWN"`

无法确定连接类型。

#### `VPN`

支持的平台：Android。

`NetworkStateType.VPN = "VPN"`

通过 VPN 的活动网络连接。

#### `WIFI`

支持的平台：Android、iOS。

`NetworkStateType.WIFI = "WIFI"`

通过 Wi-Fi 的活动网络连接。

#### `WIMAX`

支持的平台：Android。

`NetworkStateType.WIMAX = "WIMAX"`

通过 WiMAX 的活动网络连接。

## 错误码

| 错误码 | 说明 |
| --- | --- |
| ERR_NETWORK_IP_ADDRESS | 在 Android 上，`getIpAddressAsync` 中访问 `WifiManager` 时可能存在未知的 Wi-Fi 主机。在 iOS 上，无法获取任何网络接口。 |
| ERR_NETWORK_UNDEFINED_INTERFACE | 传给 `getMacAddressAsync` 的 `interfaceName` 参数未定义。 |
| ERR_NETWORK_SOCKET_EXCEPTION | `getMacAddressAsync` 中创建或访问 socket 时遇到错误。 |
| ERR_NETWORK_INVALID_PERMISSION_INTERNET | `getMacAddressAsync` 中 [`android.permission.ACCESS_WIFI_STATE`](https://developer.android.com/reference/android/Manifest.permission#ACCESS_WIFI_STATE) 的权限无效。 |
| ERR_NETWORK_NO_ACCESS_NETWORKINFO | 无法访问网络信息 |
