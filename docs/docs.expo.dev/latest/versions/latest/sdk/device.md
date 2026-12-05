---
source_url: https://docs.expo.dev/versions/latest/sdk/device
source_hash: sha256:633e765fc884a8d1aa773385decd2fb109b67c5c2eeccaabc91314340de3b115
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Device

一个通用库，提供对物理设备系统信息的访问。

Android、iOS、tvOS、Web，已包含在 Expo Go 中

推荐版本：~58.0.5

`expo-device` 提供对物理设备系统信息的访问，例如设备的制造商和型号。

## 安装

```sh
# npm
npx expo install expo-device

# yarn
yarn expo install expo-device

# pnpm
pnpm expo install expo-device

# bun
bun expo install expo-device
```

如果你要在[现有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 用法

```jsx Basic Device usage
import { Text, View } from 'react-native';
import * as Device from 'expo-device';

export default function App() {
  return (
    <View style={{ flex: 1, justifyContent: 'center', alignItems: 'center' }}>
      <Text>
        {Device.manufacturer}: {Device.modelName}
      </Text>
    </View>
  );
}
```

## API

```js
import * as Device from 'expo-device';
```

## 常量

### `Device.brand`

支持的平台：Android、iOS。

类型：`string | null`

设备品牌，即产品/硬件面向消费者可见的品牌。在 Web 上，该值始终为 `null`。

示例

```js
Device.brand; // Android: "google", "xiaomi"; iOS: "Apple"; web: null
```

### `Device.designName`

支持的平台：Android。

类型：`string | null`

工业设计的特定配置或名称。它表示设备在制造阶段为量产而设计时的名称。在 Android 上它对应 [`Build.DEVICE`](https://developer.android.com/reference/android/os/Build#DEVICE)。在 Web 和 iOS 上，该值始终为 `null`。

示例

```js
Device.designName; // Android: "kminilte"; iOS: null; web: null
```

### `Device.deviceName`

支持的平台：Android、iOS、tvOS、Web。

类型：`string | null`

设备面向用户的可读名称，可由设备的用户设置。如果设备名称不可用（特别是在 Web 上），该值为 `null`。

> 在 iOS 16 及更高版本上，在你添加正确的 entitlement 之前，该值会被设为通用的 "iPhone"。关于如何添加，请参阅 [iOS 能力页面](https://docs.expo.dev/build-reference/ios-capabilities.md)，关于这一变更的更多细节请查看 [Apple 文档](https://developer.apple.com/documentation/uikit/uidevice/1620015-name#discussion)。

示例

```js
Device.deviceName; // "Vivian's iPhone XS"
```

### `Device.deviceType`

支持的平台：Android、iOS、tvOS、Web。

类型：[DeviceType](./device.md#devicetype) | null

设备的类型，取值为 [`DeviceType`](./device.md#devicetype) 枚举值。

在 Android 上，对于电视以外的设备，设备类型由屏幕分辨率（屏幕对角线尺寸）决定，因此结果可能不完全准确。如果屏幕对角线长度在 3" 到 6.9" 之间，该方法返回 `DeviceType.PHONE`。长度在 7" 到 18" 之间时，该方法返回 `DeviceType.TABLET`。其他情况下，该方法返回 `DeviceType.UNKNOWN`。

示例

```js
Device.deviceType; // UNKNOWN, PHONE, TABLET, TV, DESKTOP
```

### `Device.deviceYearClass`

支持的平台：Android、iOS、tvOS、Web。

类型：`number | null`

该设备的[设备年代等级](https://github.com/facebook/device-year-class)。在 Web 上，该值始终为 `null`。

### `Device.isDevice`

支持的平台：Android、iOS、tvOS、Web。

类型：`boolean`

如果应用运行在真机上则为 `true`，如果运行在模拟器中则为 `false`。在 Web 上，该值始终为 `true`。

### `Device.manufacturer`

支持的平台：Android、iOS、tvOS、Web。

类型：`string | null`

产品/硬件的实际设备制造商。如果无法确定，该字段的值可能为 `null`。

要了解 Android 上 `brand` 与 `manufacturer` 的区别，请参阅[官方文档](https://developer.android.com/reference/android/os/Build)。

示例

```js
Device.manufacturer; // Android: "Google", "xiaomi"; iOS: "Apple"; web: "Google", null
```

### `Device.modelId`

支持的平台：iOS。

类型：`string | null`

设备的内部型号 ID。它适用于以编程方式识别设备类型，并不是人类友好的字符串。在 Web 和 Android 上，该值始终为 `null`。

示例

```js
Device.modelId; // iOS: "iPhone7,2"; Android: null; web: null
```

### `Device.modelName`

支持的平台：Android、iOS、tvOS、Web。

类型：`string | null`

设备型号的人类友好名称。这是人们通常用来指代该设备的名称，而不是编程用的型号标识符。如果无法确定，该字段的值可能为 `null`。

示例

```js
Device.modelName; // Android: "Pixel 2"; iOS: "iPhone XS Max"; web: "iPhone", null
```

### `Device.osBuildFingerprint`

支持的平台：Android。

类型：`string | null`

一个唯一标识当前运行的系统 OS 构建的字符串。在 Android 上它遵循以下模板：

-   `$(BRAND)/$(PRODUCT)/$(DEVICE)/$(BOARD):$(VERSION.RELEASE)/$(ID)/$(VERSION.INCREMENTAL):$(TYPE)/\$(TAGS)` 在 Web 和 iOS 上，该值始终为 `null`。

示例

```js
Device.osBuildFingerprint;
// Android: "google/sdk_gphone_x86/generic_x86:9/PSR1.180720.075/5124027:user/release-keys";
// iOS: null; web: null
```

### `Device.osBuildId`

支持的平台：Android、iOS、tvOS、Web。

类型：`string | null`

OS 的构建 ID，能更精确地标识 OS 版本。在 Android 上它对应 `Build.DISPLAY`（而不是 `Build.ID`），目前是一个如 [Android 构建号文档](https://source.android.com/setup/start/build-numbers)所述的字符串。在 iOS 上它对应 `kern.osversion`，是详细的操作系统版本号，有时会显示在更易读的版本号旁边。在 Web 上，该值始终为 `null`。

示例

```js
Device.osBuildId; // Android: "PSR1.180720.075"; iOS: "16F203"; web: null
```

### `Device.osInternalBuildId`

支持的平台：Android、iOS、tvOS、Web。

类型：`string | null`

设备上运行的 OS 的内部构建 ID。在 Android 上它对应 `Build.ID`。在 iOS 上它与 [`Device.osBuildId`](./device.md#deviceosbuildid) 相同。在 Web 上，该值始终为 `null`。

示例

```js
Device.osInternalBuildId; // Android: "MMB29K"; iOS: "16F203"; web: null,
```

### `Device.osName`

支持的平台：Android、iOS、tvOS、Web。

类型：`string | null`

设备上运行的 OS 名称。

示例

```js
Device.osName; // Android: "Android" or fingerprint string; iOS: "iOS" or "iPadOS"; web: "iOS", "Android", "Windows"
```

在 Android 上，该选项直接映射到 [`android.os.Build.VERSION.BASE_OS`](https://developer.android.com/reference/android/os/Build.VERSION#BASE_OS)，该值在某些设备上为 "Android"，在另一些设备上则是一个构建指纹。

例如在 Xiaomi Poco X3 Pro 上，`Device.osName` 的值为 `POCO/vayu_eea/vayu:11/RKQ1.200826.002/V12.5.4.0.RJUEUXM:user/release-keys`

如果你想区分 Android 和 iOS，可以考虑使用 `react-native` 中的 [`Platform.OS`](https://reactnative.dev/docs/platform#os)。

### `Device.osVersion`

支持的平台：Android、iOS、tvOS、Web。

类型：`string | null`

人类可读的操作系统版本字符串。注意版本字符串不一定总是包含三个用点分隔的数字。

示例

```js
Device.osVersion; // Android: "4.0.3"; iOS: "12.3.1"; web: "11.0", "8.1.0"
```

### `Device.platformApiLevel`

支持的平台：Android。

类型：`number | null`

当前在此硬件设备上运行的软件的 Android SDK 版本。设备启动期间该值不会变化，但当硬件厂商提供系统更新时它可能会提高。所有可能的版本代码及对应版本见 [`Build.VERSION_CODES`](https://developer.android.com/reference/android/os/Build.VERSION_CODES.html)。在 iOS 和 Web 上，该值始终为 `null`。

示例

```js
Device.platformApiLevel; // Android: 19; iOS: null; web: null
```

### `Device.productName`

支持的平台：Android。

类型：`string | null`

由设备实现方选择的设备整体产品名称，包含设备的开发名或代号。对应 [`Build.PRODUCT`](https://developer.android.com/reference/android/os/Build#PRODUCT)。在 Web 和 iOS 上，该值始终为 `null`。

示例

```js
Device.productName; // Android: "kminiltexx"; iOS: null; web: null
```

### `Device.supportedCpuArchitectures`

支持的平台：Android、iOS、tvOS、Web。

类型：`string[] | null`

支持的处理器架构版本列表。设备期望它运行的二进制包是为这些架构之一编译的。如果无法确定支持的架构（特别是在 Web 上），该值为 `null`。

示例

```js
Device.supportedCpuArchitectures; // ['arm64 v8', 'Intel x86-64h Haswell', 'arm64-v8a', 'armeabi-v7a", 'armeabi']
```

### `Device.totalMemory`

支持的平台：Android、iOS、tvOS、Web。

类型：`number | null`

设备的总内存，单位为字节。这是内核可访问的总内存，但不一定是单个应用可用的内存。这基本上就是设备拥有的 RAM 容量，不包括内核之下的固定分配，例如 DMA 缓冲区、基带 CPU 的 RAM 等。在 Web 上，该值始终为 `null`。

示例

```js
Device.totalMemory; // 17179869184
```

## 方法

### `Device.getDeviceTypeAsync()`

支持的平台：Android、iOS、tvOS、Web。

以 [`DeviceType`](./device.md#devicetype) 枚举值检查设备类型。

在 Android 上，对于电视以外的设备，设备类型由屏幕分辨率（屏幕对角线尺寸）决定，因此结果可能不完全准确。如果屏幕对角线长度在 3" 到 6.9" 之间，该方法返回 `DeviceType.PHONE`。长度在 7" 到 18" 之间时，该方法返回 `DeviceType.TABLET`。其他情况下，该方法返回 `DeviceType.UNKNOWN`。

返回：`Promise<DeviceType>`

返回一个 promise，它会解析为 [`DeviceType`](./device.md#devicetype) 枚举值。

示例

```js
await Device.getDeviceTypeAsync();
// DeviceType.PHONE
```

### `Device.getMaxMemoryAsync()`

支持的平台：Android。

返回 Java VM 尝试使用的最大内存量。如果没有固有上限，则返回 `Number.MAX_SAFE_INTEGER`。

返回：`Promise<number>`

返回一个 promise，它会解析为 Java VM 可使用的最大内存量，单位为字节。

示例

```js
await Device.getMaxMemoryAsync();
// 402653184
```

### `Device.getPlatformFeaturesAsync()`

支持的平台：Android。

获取系统上可用功能的列表。功能名称是平台特定的。要了解此实现的更多信息，请参阅 [Android 文档](https://developer.android.com/reference/android/content/pm/PackageManager#getSystemAvailableFeatures\(\))。

返回：`Promise<string[]>`

返回一个 promise，它会解析为一个字符串数组，其中每个字符串都是当前设备上可用的某项功能的平台特定名称。在 iOS 和 Web 上，该 promise 始终解析为空数组。

示例

```js
await Device.getPlatformFeaturesAsync();
// [
//   'android.software.adoptable_storage',
//   'android.software.backup',
//   'android.hardware.sensor.accelerometer',
//   'android.hardware.touchscreen',
// ]
```

### `Device.getUptimeAsync()`

支持的平台：Android、iOS。

获取设备自上次重启以来的运行时间，单位为毫秒。Android 设备不计入深度休眠所花费的时间。

返回：`Promise<number>`

返回一个 promise，它会解析为一个 `number`，表示自上次重启以来的毫秒数。

示例

```js
await Device.getUptimeAsync();
// 4371054
```

### `Device.hasPlatformFeatureAsync(feature)`

支持的平台：Android。

| Parameter | Type | Description |
| --- | --- | --- |
| `feature` | `string` | 要在设备上检查的功能的平台特定名称。你可以用 `Device.getSystemFeatureAsync()` 获取所有可用的系统功能。可接受的功能字符串见 [Android 文档](https://developer.android.com/reference/android/content/pm/PackageManager#hasSystemFeature\(java.lang.String\))。 |

  

告知设备是否具备某个特定的系统功能。

返回：`Promise<boolean>`

返回一个 promise，它会解析为一个布尔值，表示设备是否具备指定的系统功能。在 iOS 和 Web 上，该 promise 始终解析为 `false`。

示例

```js
await Device.hasPlatformFeatureAsync('amazon.hardware.fire_tv');
// true or false
```

### `Device.isRootedExperimentalAsync()`

支持的平台：Android、iOS、tvOS、Web。

> 此方法为实验性方法，并不完全可靠。参见下面的说明。

检查设备是否已被 root（Android）或越狱（iOS）。这并不完全可靠，因为在 [iOS](https://www.theiphonewiki.com/wiki/XCon) 和 [Android](https://tweakerlinks.com/how-to-bypass-apps-root-detection-in-android-device/) 上都存在绕过 root 检测的方案。此外，许多 root 检测检查都可以通过逆向工程绕过。

-   在 Android 上，其实现方式是查找所有可能包含 `"su"` 可执行文件的路径，但一些未 root 的设备也可能存在该可执行文件。因此无法保证此方法总是返回正确结果。
-   在 iOS 上，使用[这些越狱检查](https://www.theiphonewiki.com/wiki/Bypassing_Jailbreak_Detection)来检测设备是否被 root/越狱。然而，由于存在诸如 [xCon](https://www.theiphonewiki.com/wiki/XCon) 这类闭源方案，它们旨在 hook 所有已知的、负责告知应用设备已越狱的方法和函数，因此该方法可能无法可靠地检测出安装了 xCon 或类似包的程序。
-   在 Web 上，即使设备被 root，该值也始终解析为 `false`。

返回：`Promise<boolean>`

返回一个 promise，它会解析为一个 `boolean`，表示此设备是否被 root。

示例

```js
await Device.isRootedExperimentalAsync();
// true or false
```

### `Device.isSideLoadingEnabledAsync()`

支持的平台：Android。

**使用此方法需要你[添加 `REQUEST_INSTALL_PACKAGES` 权限](../config/app.md#permissions)。** 返回该用户是否可以通过系统的 [`ACTION_INSTALL_PACKAGE`](https://developer.android.com/reference/android/content/Intent.html#ACTION_INSTALL_PACKAGE) 机制（而不是通过系统的默认应用商店，如 Google Play）安装应用。

返回：`Promise<boolean>`

返回一个 promise，它会解析为一个 `boolean`，表示调用方包是否被允许请求安装软件包。

示例

```js
await Device.isSideLoadingEnabledAsync();
// true or false
```

## 枚举

### `DeviceType`

支持的平台：Android、iOS、tvOS、Web。

一个表示 Expo 支持的不同设备类型的枚举。

#### `UNKNOWN`

`DeviceType.UNKNOWN = 0`

无法识别的设备类型。

#### `PHONE`

`DeviceType.PHONE = 1`

手机，通常带有触摸屏并且可以用单手握住。

#### `TABLET`

`DeviceType.TABLET = 2`

平板电脑，通常带有比普通手机更大的触摸屏。

#### `DESKTOP`

`DeviceType.DESKTOP = 3`

台式机或笔记本电脑，通常配有键盘和鼠标。

#### `TV`

`DeviceType.TV = 4`

带电视类界面的设备。

## 错误码

| Code | Description |
| --- | --- |
| ERR_DEVICE_ROOT_DETECTION | `isRootedExperimentalAsync` 抛出的错误码。当对某些系统文件没有读取权限时可能会抛出。 |
