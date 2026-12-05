---
source_url: https://docs.expo.dev/versions/latest/sdk/cellular
source_hash: sha256:2b0692f64e1b69cd28ea784565372e6d7eb5073eceeeeae0eeefa62031680238
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Cellular

提供用户蜂窝网络服务提供方信息的 API。

Android、iOS、Web，已包含在 Expo Go 中

推荐版本：~58.0.4

`expo-cellular` 提供用户蜂窝网络服务提供方的信息，例如其唯一标识符和蜂窝连接类型。

## 安装

```sh
# npm
npx expo install expo-cellular

# yarn
yarn expo install expo-cellular

# pnpm
pnpm expo install expo-cellular

# bun
bun expo install expo-cellular
```

如果你要在[现有 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 配置

#### 你是否在现有 React Native 应用中使用此库？

如果你没有使用持续原生生成（[CNG](../../../workflow/continuous-native-generation.md)），或者你在手动使用原生 **android** 项目，那么需要把 `android.permission.READ_PHONE_STATE` 权限添加到项目的 **AndroidManifest.xml** 中。该权限供 `TelephonyManager` 使用。

```xml android/app/src/main/AndroidManifest.xml
<uses-permission android:name="android.permission.READ_PHONE_STATE" />
```

此库不需要风险更高的 `READ_PRIVILEGED_PHONE_STATE` 权限。

## API

```js
import * as Cellular from 'expo-cellular';
```

## Hook

### `usePermissions(options)`

支持的平台：Android、iOS、Web。

| 参数 | 类型 |
| --- | --- |
| `options`（可选） | `PermissionHookOptions<object>` |

  

检查或请求访问手机状态的权限。它同时使用 `Cellular.requestPermissionsAsync` 和 `Cellular.getPermissionsAsync` 与权限交互。

返回：`[PermissionResponse | null, RequestPermissionMethod<PermissionResponse>, GetPermissionMethod<PermissionResponse>]`

示例

```ts
const [status, requestPermission] = Cellular.usePermissions();
```

## 方法

### `Cellular.getCarrierNameAsync()`

支持的平台：Android。

返回：`Promise<string | null>`

返回用户归属的蜂窝网络服务提供方名称。如果设备是双卡，只返回当前处于活动状态的 SIM 卡对应的运营商。

在 Android 上，该值仅在 SIM 状态为 [`SIM_STATE_READY`](https://developer.android.com/reference/android/telephony/TelephonyManager.html#SIM_STATE_READY) 时可用，否则返回 `null`。

在 iOS 和 web 上，它返回 `null`。

示例

```ts
await Cellular.getCarrierNameAsync(); // "T-Mobile" or "Verizon"
```

### `Cellular.getCellularGenerationAsync()`

支持的平台：Android、iOS、Web。

返回：`Promise<CellularGeneration>`

返回一个 Promise，其解析值为表示当前蜂窝网络代际的 [`Cellular.CellularGeneration`](./cellular.md#cellulargeneration) 枚举值。

你需要先确认原生权限已被接受，才能获取代际。如果权限被拒绝，`getCellularGenerationAsync` 会解析为 `Cellular.CellularGeneration.UNKNOWN`。

在 web 上，此方法使用 [`navigator.connection.effectiveType`](https://developer.mozilla.org/en-US/docs/Web/API/NetworkInformation/effectiveType)，结合最近观察到的往返时间和下行带宽值来检测连接的有效类型。浏览器兼容性见 [Network Information API](https://developer.mozilla.org/en-US/docs/Web/API/Network_Information_API) 文档。

示例

```ts
await Cellular.getCellularGenerationAsync();
// CellularGeneration.CELLULAR_4G
```

### `Cellular.getIsoCountryCodeAsync()`

支持的平台：Android。

返回：`Promise<string | null>`

返回用户蜂窝网络服务提供方的 ISO 国家代码。

在 iOS 上，如果符合以下任一情况，该值为 `null`：

-   设备处于飞行模式。
-   设备中没有 SIM 卡。
-   设备不在蜂窝服务范围内。

在 iOS 和 web 上，它返回 `null`。

示例

```ts
await Cellular.getIsoCountryCodeAsync(); // "us" or "au"
```

### `Cellular.getMobileCountryCodeAsync()`

支持的平台：Android。

返回：`Promise<string | null>`

返回用户当前注册的蜂窝网络服务提供方的移动国家代码（MCC）。

在 Android 上，该值仅在 SIM 状态为 [`SIM_STATE_READY`](https://developer.android.com/reference/android/telephony/TelephonyManager.html#SIM_STATE_READY) 时可用，否则返回 `null`。在 iOS 上，在 iPhone 4S 之前的硬件上处于飞行模式时，该值可能为 null。此外，如果符合以下任一情况，该属性的值也为 `null`：

-   设备中没有 SIM 卡。
-   设备不在蜂窝服务范围内。

在 iOS 和 web 上，它返回 `null`。

示例

```ts
await Cellular.getMobileCountryCodeAsync(); // "310"
```

### `Cellular.getMobileNetworkCodeAsync()`

支持的平台：Android。

返回：`Promise<string | null>`

返回用户当前注册的蜂窝网络服务提供方的移动网络代码（MNC）。

在 Android 上，该值仅在 SIM 状态为 [`SIM_STATE_READY`](https://developer.android.com/reference/android/telephony/TelephonyManager.html#SIM_STATE_READY) 时可用，否则返回 `null`。在 iOS 上，在 iPhone 4S 之前的硬件上处于飞行模式时，该值可能为 null。此外，如果符合以下任一情况，该属性的值也为 `null`：

-   设备中没有 SIM 卡。
-   设备不在蜂窝服务范围内。

在 iOS 和 web 上，它返回 `null`。

示例

```ts
await Cellular.getMobileNetworkCodeAsync(); // "310"
```

### `Cellular.getPermissionsAsync()`

支持的平台：Android、iOS、Web。

检查用户访问手机状态的权限。

返回：`Promise<PermissionResponse>`

### `Cellular.requestPermissionsAsync()`

支持的平台：Android、iOS、Web。

请求用户授予访问手机状态的权限。

返回：`Promise<PermissionResponse>`

## 枚举

### `CellularGeneration`

支持的平台：Android、iOS、Web。

描述蜂窝连接的当前代际。它是一个枚举，可能取值如下：

#### `UNKNOWN`

`CellularGeneration.UNKNOWN = 0`

当前未连接到蜂窝网络，或无法确定类型。

#### `CELLULAR_2G`

`CellularGeneration.CELLULAR_2G = 1`

当前连接到 2G 蜂窝网络。包括 CDMA、EDGE、GPRS 和 IDEN 类型的连接。

#### `CELLULAR_3G`

`CellularGeneration.CELLULAR_3G = 2`

当前连接到 3G 蜂窝网络。包括 EHRPD、EVDO、HSPA、HSUPA、HSDPA、HSPAP 和 UTMS 类型的连接。

#### `CELLULAR_4G`

`CellularGeneration.CELLULAR_4G = 3`

当前连接到 4G 蜂窝网络。包括 LTE 类型的连接。

#### `CELLULAR_5G`

`CellularGeneration.CELLULAR_5G = 4`

当前连接到 5G 蜂窝网络。包括 NR 和 NRNSA 类型的连接。

## 错误码

| 错误码 | 说明 |
| --- | --- |
| ERR_CELLULAR_GENERATION_UNKNOWN_NETWORK_TYPE | 无法访问网络类型，或未连接到蜂窝网络 |

## 权限

### Android

你必须在 **app.json** 的 [`expo.android.permissions`](../config/app.md#permissions) 数组中添加以下权限。

| Android 权限 | 说明 |
| --- | --- |
| `READ_PHONE_STATE` | 允许对手机状态进行只读访问，包括当前蜂窝网络信息、正在进行通话的状态，以及设备上注册的所有 PhoneAccounts 列表。允许对手机状态进行只读访问，包括当前蜂窝网络信息、正在进行通话的状态，以及设备上注册的所有 PhoneAccounts 列表。 |

### iOS

_无需任何权限_。
