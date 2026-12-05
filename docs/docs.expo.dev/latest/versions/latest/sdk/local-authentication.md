---
source_url: https://docs.expo.dev/versions/latest/sdk/local-authentication
source_hash: sha256:fb94dda2d1cd93684b3cc8e632a853bed258b701437af3c308a5a435e37f04a9
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo LocalAuthentication

一个提供功能的库，用于实现 Fingerprint API（Android）或 FaceID 与 TouchID（iOS），以通过面部或指纹扫描验证用户身份。

Android、iOS，已包含在 Expo Go 中

推荐版本：~58.0.3

`expo-local-authentication` 允许你使用 Biometric Prompt（Android）或 FaceID 与 TouchID（iOS），通过指纹或面部扫描验证用户身份。

## 已知限制

### iOS

iOS 的 FaceID 验证在 Expo Go 中不受支持。你需要创建[开发构建](https://docs.expo.dev/develop/development-builds/introduction.md)来测试 FaceID。

## 安装

```sh
# npm
npx expo install expo-local-authentication

# yarn
yarn expo install expo-local-authentication

# pnpm
pnpm expo install expo-local-authentication

# bun
bun expo install expo-local-authentication
```

如果你要在[现有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 在 app config 中配置

如果你的项目使用了 config plugin（[持续原生生成（CNG）](../../../workflow/continuous-native-generation.md)），你可以用 `expo-local-authentication` 内置的 [config plugin](https://docs.expo.dev/config-plugins/introduction.md) 来配置它。该插件允许你配置多种无法在运行时设置、且需要重新构建应用二进制包才能生效的属性。如果你的应用**没有**使用 CNG，那么你需要手动配置该库。

### 带 config plugin 的 app.json 示例

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-local-authentication",
        {
          "faceIDPermission": "Allow $(PRODUCT_NAME) to use Face ID."
        }
      ]
    ]
  }
}
```

### 可配置属性

| Name | Default | Description |
| --- | --- | --- |
| `faceIDPermission` | `"Allow $(PRODUCT_NAME) to use Face ID"` | 仅适用于：iOS。用于设置 [`NSFaceIDUsageDescription`](./local-authentication.md#permission-nsfaceidusagedescription) 权限提示文案的字符串。如果你的应用不使用 Face ID，可将其设为 `false`，从而在 **Info.plist** 中省略 `NSFaceIDUsageDescription`。 |

#### 你是在现有 React Native 应用中使用该库吗？

如果你没有使用持续原生生成（Continuous Native Generation，[CNG](../../../workflow/continuous-native-generation.md)），或者你在手动维护原生 **ios** 项目，那么你需要在 **ios/[app]/Info.plist** 中添加 `NSFaceIDUsageDescription` 键：

```xml Info.plist
<key>NSFaceIDUsageDescription</key>
<string>Allow $(PRODUCT_NAME) to use FaceID</string>
```

## API

```js
import * as LocalAuthentication from 'expo-local-authentication';
```

## 方法

### `LocalAuthentication.authenticateAsync(options)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `options`(optional) | [LocalAuthenticationOptions](./local-authentication.md#localauthenticationoptions) |

  

尝试通过指纹/TouchID（或设备上可用的 FaceID）进行验证。

> **注意：** Apple 要求使用 FaceID 的应用说明为何使用该 API。如果你在带 FaceID 的 iPhone 上尝试使用 FaceID，却没有在 `app.json` 中提供 `infoPlist.NSFaceIDUsageDescription`，该模块会改用设备锁屏密码进行验证。关于 iOS 上用途说明的更多信息，请参阅[权限指南](https://docs.expo.dev/guides/permissions.md#ios)。

返回：`Promise<LocalAuthenticationResult>`

返回一个 promise，其完成值为 [`LocalAuthenticationResult`](./local-authentication.md#localauthenticationresult)。

### `LocalAuthentication.cancelAuthenticate()`

支持的平台：Android。

取消验证流程。

返回：`Promise<void>`

### `LocalAuthentication.getEnrolledLevelAsync()`

支持的平台：Android、iOS。

确定设备上已注册的是哪种验证方式。

返回：`Promise<SecurityLevel>`

返回一个 promise，其完成值为 [`SecurityLevel`](./local-authentication.md#securitylevel)。

> **注意：** 在 M 之前的 Android 设备上，如果只注册了 SIM 卡锁，可能会返回 `SECRET`，而 [`authenticateAsync`](./local-authentication.md#localauthenticationauthenticateasyncoptions) 并不会提示这种方式。

### `LocalAuthentication.hasHardwareAsync()`

支持的平台：Android、iOS。

确定设备上是否有可用的面部或指纹扫描器。

返回：`Promise<boolean>`

返回一个 promise，其完成值为一个 `boolean`，表示该设备上是否有可用的面部或指纹扫描器。

### `LocalAuthentication.isEnrolledAsync()`

支持的平台：Android、iOS。

确定设备是否已保存可用于验证的指纹或面部数据。

返回：`Promise<boolean>`

返回一个 promise，其完成值为 `boolean`，表示设备是否已保存用于验证的指纹或面部数据。

### `LocalAuthentication.supportedAuthenticationTypesAsync()`

支持的平台：Android、iOS。

确定设备上有哪些可用的验证方式。

返回：`Promise<AuthenticationType[]>`

返回一个 promise，其完成值为一个包含若干 [`AuthenticationType`s](./local-authentication.md#authenticationtype) 的数组。

设备可以支持多种验证方式——即 `[1,2]` 表示设备同时支持指纹和人脸识别。如果都不支持，该方法返回空数组。

## 类型

### `BiometricsSecurityLevel`

支持的平台：Android。

字面量类型：`string`

允许使用的生物识别验证的安全等级。

可接受的值为：`'weak'` | `'strong'`

### `LocalAuthenticationError`

支持的平台：Android、iOS。

字面量类型：`string`

[`LocalAuthenticationResult`](./local-authentication.md#localauthenticationresult) 对象返回的错误值之一。

可接受的值为：`'not_enrolled'` | `'user_cancel'` | `'app_cancel'` | `'not_available'` | `'lockout'` | `'no_space'` | `'timeout'` | `'unable_to_process'` | `'unknown'` | `'system_cancel'` | `'user_fallback'` | `'invalid_context'` | `'passcode_not_set'` | `'authentication_failed'`

### `LocalAuthenticationOptions`

支持的平台：Android、iOS。

| Property | Type | Description |
| --- | --- | --- |
| biometricsSecurityLevel(optional) | [BiometricsSecurityLevel](./local-authentication.md#biometricssecuritylevel) | 支持的平台：Android。设置允许使用的生物识别验证的安全类别。`strong` 只允许 Android Class 3 生物识别，例如指纹或 3D 面部扫描。`weak` 同时允许 Android Class 3 和 Class 2 生物识别。Class 2 生物识别安全性低于 Class 3，例如基于摄像头的面部解锁。默认值：`'weak'` |
| cancelLabel(optional) | `string` | 允许自定义显示的默认 `Cancel` 文案。 |
| disableDeviceFallback(optional) | `boolean` | 在多次验证失败后，系统会回退到设备锁屏密码。此设置允许你禁用该回退，改为自行处理。在某些自定义验证流程中这可能更合适。该行为对应使用 iOS 的 [`LAPolicyDeviceOwnerAuthenticationWithBiometrics`](https://developer.apple.com/documentation/localauthentication/lapolicy/deviceownerauthenticationwithbiometrics) 策略，而不是 [`LAPolicyDeviceOwnerAuthentication`](https://developer.apple.com/documentation/localauthentication/lapolicy/deviceownerauthentication?language=objc) 策略。默认为 `false`。 |
| fallbackLabel(optional) | `string` | 支持的平台：iOS。允许自定义在多次验证失败后显示的默认 `Use Passcode` 文案。将该选项设为空字符串，可让该按钮不在提示中显示。 |
| promptDescription(optional) | `string` | 支持的平台：Android。显示在验证提示中间的说明文字。 |
| promptMessage(optional) | `string` | 与 TouchID 或 FaceID 提示一起显示的消息。 |
| promptSubtitle(optional) | `string` | 支持的平台：Android。在验证提示中显示于提示消息下方的副标题。 |
| requireConfirmation(optional) | `boolean` | 支持的平台：Android。向系统提示验证后是否需要用户确认。如果用户在设置中关闭了隐式验证，或该设置不适用于某种生物识别方式，系统可能会忽略此值。默认为 `true`。 |

### `LocalAuthenticationResult`

支持的平台：Android、iOS。

类型：形如下面的 `object`：

| Property | Type | Description |
| --- | --- | --- |
| success | `true` | - |

或者形如下面的 `object`：

| Property | Type | Description |
| --- | --- | --- |
| error | [LocalAuthenticationError](./local-authentication.md#localauthenticationerror) | - |
| success | `false` | - |
| warning(optional) | `string` | - |

## 枚举

### `AuthenticationType`

支持的平台：Android、iOS。

#### `FINGERPRINT`

`AuthenticationType.FINGERPRINT = 1`

表示支持指纹。

#### `FACIAL_RECOGNITION`

`AuthenticationType.FACIAL_RECOGNITION = 2`

表示支持人脸识别。

#### `IRIS`

支持的平台：Android。

`AuthenticationType.IRIS = 3`

表示支持虹膜识别。

### `SecurityLevel`

支持的平台：Android、iOS。

#### `NONE`

`SecurityLevel.NONE = 0`

表示未注册任何验证方式。

#### `SECRET`

`SecurityLevel.SECRET = 1`

表示非生物识别验证（例如 PIN、图案）。

#### `BIOMETRIC_WEAK`

`SecurityLevel.BIOMETRIC_WEAK = 2`

表示弱生物识别验证。例如基于 2D 图像的面部解锁。

> iOS 目前没有弱生物识别验证选项。

#### `BIOMETRIC_STRONG`

`SecurityLevel.BIOMETRIC_STRONG = 3`

表示强生物识别验证。例如指纹扫描或 3D 面部解锁。

## 权限

### Android

以下权限会通过该库的 **AndroidManifest.xml** 自动添加：

| Android permission | Description |
| --- | --- |
| `USE_BIOMETRIC` | 允许应用使用设备支持的生物识别方式。 |
| `USE_FINGERPRINT` | 该常量在 API level 28 中已废弃。应用应改为申请 USE_BIOMETRIC |

### iOS

该库使用以下用途说明键：

| Info.plist key | Description |
| --- | --- |
| `NSFaceIDUsageDescription` | 一条告知用户应用为何需要申请使用 Face ID 进行验证能力的消息。 |
