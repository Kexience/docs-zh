---
source_url: https://docs.expo.dev/versions/latest/sdk/securestore
source_hash: sha256:b4382391a13d1bb077dfc98b4e263be7dbcf80cb15de8bed60d9132ce5361a7e
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo SecureStore

一个用于在设备本地加密并安全存储键值对的库。

Android、iOS、tvOS，包含在 Expo Go 中

推荐版本：~58.0.3

`expo-secure-store` 提供了在设备本地加密并安全存储键值对的方法。每个 Expo 项目都有独立的存储系统，无法访问其他 Expo 项目的存储。

**底层平台可能会拒绝过大的负载。历史上，某些 iOS 版本会拒绝超过约 2048 字节的值。Expo 不强制限制，因此如果你打算存储非常大的字符串，请务必处理原生错误。**

**当生物识别认证可用时，`requireAuthentication` 选项在 Expo Go 中不受支持，因为缺少 `NSFaceIDUsageDescription` 键。**

## 安装

```sh
# npm
npx expo install expo-secure-store

# yarn
yarn expo install expo-secure-store

# pnpm
pnpm expo install expo-secure-store

# bun
bun expo install expo-secure-store
```

如果你是在[现有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 在应用配置中配置

如果你的项目使用了 config plugin（[持续原生生成（CNG）](../../../workflow/continuous-native-generation.md)），可以通过 `expo-secure-store` 内置的 [config plugin](https://docs.expo.dev/config-plugins/introduction.md) 来配置它。该插件允许你配置各种无法在运行时设置、且需要重新构建应用二进制才能生效的属性。如果你的应用**不**使用 CNG，则需要手动配置该库。

### 带 config plugin 的 app.json 示例

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-secure-store",
        {
          "configureAndroidBackup": true,
          "faceIDPermission": "Allow $(PRODUCT_NAME) to access your Face ID biometric data."
        }
      ]
    ]
  }
}
```

### 可配置属性

| Name | Default | Description |
| --- | --- | --- |
| `configureAndroidBackup` | `true` | 仅限：Android 。一个布尔值，表示是否配置 Android 自动备份以便与 `expo-secure-store` 正确配合工作。[了解更多](./securestore.md#android-auto-backup)。 |
| `faceIDPermission` | `"Allow $(PRODUCT_NAME) to access your Face ID biometric data."` | 仅限：iOS 。用于设置 [`NSFaceIDUsageDescription`](./securestore.md#ios) 权限提示信息的字符串。 |

#### 你是否在现有的 React Native 应用中使用这个库？

将 `NSFaceIDUsageDescription` 键添加到 **Info.plist**：

```xml Info.plist
<key>NSFaceIDUsageDescription</key>
<string>Allow $(PRODUCT_NAME) to access your Face ID biometric data.</string>
```

## 各平台的值存储

### Android

在 Android 上，值存储在 [`SharedPreferences`](https://developer.android.com/training/data-storage/shared-preferences) 中，并使用 [Android 的 Keystore 系统](https://developer.android.com/training/articles/keystore.html)加密。

### iOS

在 iOS 上，值以 `kSecClassGenericPassword` 的形式通过[钥匙串服务](https://developer.apple.com/documentation/security/keychain_services)存储。**由于 iOS 钥匙串的底层特性，当应用以相同的 bundle ID 重新安装时，使用 `expo-secure-store` 存储的数据会在应用卸载后依然保留。** 这是 iOS 钥匙串系统的预期行为，在设计应用的数据处理方式时应予以考虑。iOS 还额外支持设置值的 `kSecAttrAccessible` 属性，用于控制该值何时可被读取。

## 数据持久化

`expo-secure-store` 旨在提供可跨应用重启和更新的持久化数据存储方案。不过，重要的是不要把它当作不可替代的关键数据的唯一数据源。

-   **在 Android 上：** 使用 `expo-secure-store` 保存的数据**在应用卸载时不会被保留**。
-   **在 iOS 上：** 如果应用以相同的 bundle ID 重新安装，使用 `expo-secure-store` 保存的数据**会在应用卸载后依然保留**。这源于 iOS 钥匙串管理已存储凭据的方式。请注意这并不是保证行为，你不应依赖这一实现细节。

此外，如果用户的生物识别设置发生变化（例如新增一枚指纹），任何设置了 `requireAuthentication` 选项为 `true` 的数据都将无法访问。

### 豁免加密提示

Apple App Store Connect 会提示你选择应用所实现的加密算法类型。这被称为**出口合规信息**（Export Compliance Information）。在发布应用或提交 TestFlight 时会询问该信息。

使用 `expo-secure-store` 时，你可以在应用配置中将 [`ios.config.usesNonExemptEncryption`](../config/app.md#usesnonexemptencryption) 属性设置为 `false`：

```json app.json
{
  "expo": {
    "ios": {
      "config": {
        "usesNonExemptEncryption": false
      }
      ... 
    }
  }
}
```

设置该属性会自动处理合规信息提示。

## Android 自动备份

[Android 自动备份（Android Auto Backup for Apps）](https://developer.android.com/identity/data/autobackup)会自动备份那些以 Android 6.0（API 级别 23）或更高版本为目标并运行其上的应用中的用户数据。

自动备份系统必须配置为排除 `expo-secure-store` 的 shared preferences 条目，因为在恢复备份后无法解密它们——应用卸载时其条目会从 Android Key Store 中删除。

如果你的应用没有任何自定义备份配置，`expo-secure-store` 会自动配置自动备份系统以忽略 `expo-secure-store` 的数据。

如果你使用自己的自动备份配置，则应在 `sharedpref` 域下排除 `SecureStore`，并在 [config plugin 配置](./securestore.md#example-appjson-with-config-plugin)中将 `configureAndroidBackup` 设置为 `false`。

```xml
<!--  Auto Backup configuration for Android 12 and higher -->
<data-extraction-rules>
  <cloud-backup>
    <include domain="sharedpref" path="."/>
    <exclude domain="sharedpref" path="SecureStore"/>
  </cloud-backup>
  <device-transfer>
    <include domain="sharedpref" path="."/>
    <exclude domain="sharedpref" path="SecureStore"/>
  </device-transfer>
</data-extraction-rules>
```

```xml
<!--  Auto Backup configuration for Android 11 and lower -->
<full-backup-content>
  <include domain="sharedpref" path="."/>
  <exclude domain="sharedpref" path="SecureStore"/>
</full-backup-content>
```

## 用法

```jsx SecureStore
import { useState } from 'react';
import { Text, View, StyleSheet, TextInput, Button } from 'react-native';
import * as SecureStore from 'expo-secure-store';

async function save(key, value) {
  await SecureStore.setItemAsync(key, value);
}

async function getValueFor(key) {
  let result = await SecureStore.getItemAsync(key);
  if (result) {
    alert("🔐 Here's your value 🔐 \n" + result);
  } else {
    alert('No values stored under that key.');
  }
}

export default function App() {
  const [key, onChangeKey] = useState('Your key here');
  const [value, onChangeValue] = useState('Your value here');

  return (
    <View style={styles.container}>
      <Text style={styles.paragraph}>Save an item, and grab it later!</Text>
      {Add some TextInput components... }
      <Button
        title="Save this key/value pair"
        onPress={() => {
          save(key, value);
          onChangeKey('Your key here');
          onChangeValue('Your value here');
        }}
      />
      <Text style={styles.paragraph}>🔐 Enter your key 🔐</Text>
      <TextInput
        style={styles.textInput}
        onSubmitEditing={event => {
          getValueFor(event.nativeEvent.text);
        }}
        placeholder="Enter the key for the value you want to get"
      />
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    paddingTop: 10,
    backgroundColor: '#ecf0f1',
    padding: 8,
  },
  paragraph: {
    marginTop: 34,
    margin: 24,
    fontSize: 18,
    fontWeight: 'bold',
    textAlign: 'center',
  },
  textInput: {
    height: 35,
    borderColor: 'gray',
    borderWidth: 0.5,
    padding: 4,
  },
});
```

## API

```js
import * as SecureStore from 'expo-secure-store';
```

## 常量

### `SecureStore.AFTER_FIRST_UNLOCK`

支持平台：Android、iOS、tvOS。

类型：[KeychainAccessibilityConstant](./securestore.md#keychainaccessibilityconstant)

除非用户已将设备解锁过一次，否则重启后无法访问钥匙串条目中的数据。如果你需要在设备锁定时访问该条目，这可能会有用。

### `SecureStore.AFTER_FIRST_UNLOCK_THIS_DEVICE_ONLY`

支持平台：Android、iOS、tvOS。

类型：[KeychainAccessibilityConstant](./securestore.md#keychainaccessibilityconstant)

与 `AFTER_FIRST_UNLOCK` 类似，不同之处在于从备份恢复时该条目不会被迁移到新设备。

> **已废弃：** 请使用能提供一定用户保护的可访问性级别，例如 `AFTER_FIRST_UNLOCK`。

### `SecureStore.ALWAYS`

支持平台：Android、iOS、tvOS。

类型：[KeychainAccessibilityConstant](./securestore.md#keychainaccessibilityconstant)

无论设备是否锁定，始终可以访问钥匙串条目中的数据。这是安全性最低的选项。

> **已废弃：** 请使用能提供一定用户保护的可访问性级别，例如 `AFTER_FIRST_UNLOCK_THIS_DEVICE_ONLY`。

### `SecureStore.ALWAYS_THIS_DEVICE_ONLY`

支持平台：Android、iOS、tvOS。

类型：[KeychainAccessibilityConstant](./securestore.md#keychainaccessibilityconstant)

与 `ALWAYS` 类似，不同之处在于从备份恢复时该条目不会被迁移到新设备。

### `SecureStore.WHEN_PASSCODE_SET_THIS_DEVICE_ONLY`

支持平台：Android、iOS、tvOS。

类型：[KeychainAccessibilityConstant](./securestore.md#keychainaccessibilityconstant)

与 `WHEN_UNLOCKED_THIS_DEVICE_ONLY` 类似，不同之处在于用户必须已设置密码才能存储条目。如果用户移除了密码，该条目将被删除。

### `SecureStore.WHEN_UNLOCKED`

支持平台：Android、iOS、tvOS。

类型：[KeychainAccessibilityConstant](./securestore.md#keychainaccessibilityconstant)

只有在用户解锁设备时才能访问钥匙串条目中的数据。

### `SecureStore.WHEN_UNLOCKED_THIS_DEVICE_ONLY`

支持平台：Android、iOS、tvOS。

类型：[KeychainAccessibilityConstant](./securestore.md#keychainaccessibilityconstant)

与 `WHEN_UNLOCKED` 类似，不同之处在于从备份恢复时该条目不会被迁移到新设备。

## 方法

### `SecureStore.canUseBiometricAuthentication()`

支持平台：Android、iOS。

检查是否可以在启用 `requireAuthentication` 选项的情况下保存值。

返回：`boolean`

如果设备支持生物识别认证且已登记的方式足够安全，则为 `true`。否则返回 `false`。在 tvOS 上始终返回 false。

### `SecureStore.deleteItemAsync(key, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `key` | `string` | 用于存储关联值的键。 |
| `options`(optional) | [SecureStoreOptions](./securestore.md#securestoreoptions) | 一个 [`SecureStoreOptions`](./securestore.md#securestoreoptions) 对象。默认：`{}` |

  

删除与所提供键关联的值。

返回：`Promise<void>`

如果无法删除该值，则该 Promise 会 reject。

### `SecureStore.getItem(key, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `key` | `string` | 用于存储关联值的键。 |
| `options`(optional) | [SecureStoreOptions](./securestore.md#securestoreoptions) | 一个 [`SecureStoreOptions`](./securestore.md#securestoreoptions) 对象。默认：`{}` |

  

同步读取与所提供键关联的已存储值。

> **注意：** 该函数会阻塞 JavaScript 线程，因此在将 `requireAuthentication` 选项设置为 `true` 的情况下读取值时，应用可能在用户完成认证前无法交互。

返回：`string | null`

之前存储的值。如果给定键没有对应条目，或该键已失效，则返回 `null`。如果在读取值的过程中发生错误，则会抛出异常。

> **注意：** 当 `requireAuthentication` 为 `true` 时，生物识别弹窗本身可能独立于已存储的值而失败：应用用户取消或关闭了弹窗、未登记任何生物识别方式、硬件不可用、用户在多次失败尝试后被锁定，或弹窗超时。在这些情况下，函数会抛出错误，其 `message` 为原生字符串（例如 Android 上的 `"User canceled the authentication"`，或 iOS 上的 `"User canceled the operation."`）。请用 `try/catch` 包裹该调用，并把该错误视为认证流程的结果以便重试或退出，而不是数据损坏。

### `SecureStore.getItemAsync(key, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `key` | `string` | 用于存储关联值的键。 |
| `options`(optional) | [SecureStoreOptions](./securestore.md#securestoreoptions) | 一个 [`SecureStoreOptions`](./securestore.md#securestoreoptions) 对象。默认：`{}` |

  

读取与所提供键关联的已存储值。

返回：`Promise<string | null>`

一个 resolve 为之前存储值的 Promise。如果给定键没有对应条目，或该键已失效，则 resolve 为 `null`。如果在读取值的过程中发生错误，则会 reject。

> 当生物识别信息发生变化（例如新增指纹或更换用于面部识别的面部档案）时，系统会使键失效。键失效后，将无法再读取其值。这只适用于以 `requireAuthentication` 设置为 `true` 存储的值。

> **注意：** 当 `requireAuthentication` 为 `true` 时，生物识别弹窗本身可能独立于已存储的值而失败：应用用户取消或关闭了弹窗、未登记任何生物识别方式、硬件不可用、用户在多次失败尝试后被锁定，或弹窗超时。在这些情况下，Promise 会以错误 reject，其 `message` 为原生字符串（例如 Android 上的 `"User canceled the authentication"`，或 iOS 上的 `"User canceled the operation."`）。请用 `try/catch` 包裹该调用，并把 reject 视为认证流程的结果以便重试或退出，而不是数据损坏。

### `SecureStore.isAvailableAsync()`

支持平台：Android、iOS、tvOS。

返回 SecureStore API 在当前设备上是否启用。这不会检查应用权限。

返回：`Promise<boolean>`

一个以 `boolean` 完成的 Promise，表示 SecureStore API 在当前设备上是否可用。目前，它仅在 Android 和 iOS 上 resolve 为 `true`。

### `SecureStore.setItem(key, value, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `key` | `string` | 要与存储值关联的键。键可以包含字母数字字符、`.`、`-` 和 `_`。 |
| `value` | `string` | 要存储的值。 |
| `options`(optional) | [SecureStoreOptions](./securestore.md#securestoreoptions) | 一个 [`SecureStoreOptions`](./securestore.md#securestoreoptions) 对象。注意：当 requireAuthentication 为 true 时，生物识别弹窗本身可能独立于已存储的值而失败：应用用户取消或关闭了弹窗、未登记任何生物识别方式、硬件不可用、用户在多次失败尝试后被锁定，或弹窗超时。在这些情况下，函数会抛出错误，其 message 为原生字符串（例如 Android 上的 "User canceled the authentication"，或 iOS 上的 "User canceled the operation."）。请用 try/catch 包裹该调用，并把该错误视为认证流程的结果以便重试或退出，而不是数据损坏。默认：`{}` |

  

同步存储一个键值对。如果该值无法存储到设备上，则会抛出异常。

> **注意：** 该函数会阻塞 JavaScript 线程，因此在 `requireAuthentication` 选项设置为 `true` 时，应用可能在用户完成认证前无法交互。

返回：`void`

### `SecureStore.setItemAsync(key, value, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `key` | `string` | 要与存储值关联的键。键可以包含字母数字字符、`.`、`-` 和 `_`。 |
| `value` | `string` | 要存储的值。 |
| `options`(optional) | [SecureStoreOptions](./securestore.md#securestoreoptions) | 一个 [`SecureStoreOptions`](./securestore.md#securestoreoptions) 对象。默认：`{}` |

  

存储一个键值对。

返回：`Promise<void>`

如果该值无法存储到设备上，则该 Promise 会 reject。

> **注意：** 当 `requireAuthentication` 为 `true` 时，生物识别弹窗本身可能独立于已存储的值而失败：应用用户取消或关闭了弹窗、未登记任何生物识别方式、硬件不可用、用户在多次失败尝试后被锁定，或弹窗超时。在这些情况下，Promise 会以错误 reject，其 `message` 为原生字符串（例如 Android 上的 `"User canceled the authentication"`，或 iOS 上的 `"User canceled the operation."`）。请用 `try/catch` 包裹该调用，并把 reject 视为认证流程的结果以便重试或退出，而不是数据损坏。

## 类型

### `KeychainAccessibilityConstant`

支持平台：Android、iOS、tvOS。

类型：`number`

### `SecureStoreOptions`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| accessGroup(optional) | `string` | 支持平台：iOS。指定已存储条目所属的访问组。参见：Apple 关于在一组应用之间共享钥匙串条目访问权限的文档。 |
| authenticationPrompt(optional) | `string` | 当开启 `requireAuthentication` 选项时向用户显示的自定义消息。 |
| keychainAccessible(optional) | [KeychainAccessibilityConstant](./securestore.md#keychainaccessibilityconstant) | 支持平台：iOS。使用 iOS 的 `kSecAttrAccessible` 属性指定已存储条目何时可被访问。当覆盖已有条目时，传入该选项会更新条目的可访问性，省略它则保留该条目原先存储时的可访问性。默认：`SecureStore.WHEN_UNLOCKED`。参见：Apple 关于钥匙串条目可访问性的文档。 |
| keychainService(optional) | `string` | Android：等同于公钥/私钥对的 `Alias`。iOS：条目的 service，等同于 [`kSecAttrService`](https://developer.apple.com/documentation/security/ksecattrservice/)。如果条目在设置时使用了 keychainService 选项，之后读取该值时也必须提供它。 |
| requireAuthentication(optional) | `boolean` | 负责在访问 SecureStore 中存储的数据时启用设备上可用的用户认证方式的选项。Android：等同于 [`setUserAuthenticationRequired(true)`](https://developer.android.com/reference/android/security/keystore/KeyGenParameterSpec.Builder#setUserAuthenticationRequired\(boolean\))（需要 API 23）。iOS：等同于 [`biometryCurrentSet`](https://developer.apple.com/documentation/security/secaccesscontrolcreateflags/2937192-biometrycurrentset)。只有使用新生成的密钥才能启用完整功能——这与用于其他非认证操作中的 `keychainService` 值无法同时生效。该选项在各平台上的行为略有不同：在 Android 上，所有操作都需要用户认证。在 iOS 上，只有在读取或更新已有值（而非创建新值）时才会提示用户认证。警告：当生物识别认证可用时，该选项在 Expo Go 中不受支持，因为缺少 NSFaceIDUsageDescription。在发布构建中或使用持续原生生成时，请确保使用 `expo-secure-store` config plugin。注意：该库需要在真机上测试，因为模拟器在获取密钥时不像真实 iOS 设备那样需要生物识别认证。 |
| requireConfirmation(optional) | `boolean` | 支持平台：Android。向系统提示是否需要在认证后要求用户确认。如果用户在设置中禁用了隐式认证，或该设置不适用于某种特定的生物识别方式，系统可能会忽略此选项。默认值为 `true`。此选项仅在启用 `requireAuthentication` 时使用。 |
