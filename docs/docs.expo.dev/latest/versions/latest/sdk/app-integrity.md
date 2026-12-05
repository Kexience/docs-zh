---
source_url: https://docs.expo.dev/versions/latest/sdk/app-integrity
source_hash: sha256:a1dd7f651b9396306e0eec26ce11dde57bae4139f7bab75a7d4425778aa7f3b1
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# AppIntegrity

一个库，在 Android 上提供对 Google Play Integrity API、在 iOS 上提供对 Apple App Attest 服务的访问。

Android, iOS, Included in Expo Go

`@expo/app-integrity` 提供了一系列 API，帮助确保只有运行在正品设备上的合法应用安装才能访问你的后端资源。它在 Android 上使用 Google 的 [Play Integrity API](https://developer.android.com/google/play/integrity)，在 iOS 上使用 Apple 的 [App Attest 服务](https://developer.apple.com/documentation/devicecheck/establishing-your-app-s-integrity)来验证应用的真实性，帮助阻止未授权的客户端、被修改的应用或自动化脚本向你的服务器发起请求。

总的来说，`@expo/app-integrity` 能帮助你的服务器区分：

-   你的**真实应用**运行在**真实设备**上
-   其他任何情况（被修改的应用、脚本、模拟器）

它通过使用平台推荐的应用认证（attestation）服务来做到这一点。

## 安装

#### 安装该库

```sh
# npm
npx expo install @expo/app-integrity

# yarn
yarn expo install @expo/app-integrity

# pnpm
pnpm expo install @expo/app-integrity

# bun
bun expo install @expo/app-integrity
```

如果你要在[现有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保已在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

#### 从示例开始

[`with-app-integrity`](https://github.com/expo/examples/tree/master/with-app-integrity) 示例已安装并配置好 `@expo/app-integrity`：

```sh
# npm
npx create-expo-app --example with-app-integrity

# yarn
yarn create expo-app --example with-app-integrity

# pnpm
pnpm create expo-app --example with-app-integrity

# bun
bun create expo --example with-app-integrity
```

## 在 Android 上使用

`@expo/app-integrity` 使用 Play Integrity 的[标准请求流程](https://developer.android.com/google/play/integrity/standard)进行完整性检查。

### 配置

请参阅 [Play Integrity 设置指南](https://developer.android.com/google/play/integrity/setup#set-integrity-responses)，了解如何在你的应用中启用完整性 API。

### 准备完整性令牌提供器（一次性操作）

在发起完整性检查请求之前，你需要先准备好完整性令牌提供器。你可以在应用启动时做这件事，也可以在需要完整性检查之前在后台完成。

```js
import * as AppIntegrity from '@expo/app-integrity';

const cloudProjectNumber = 'your-cloud-project-number';
await AppIntegrity.prepareIntegrityTokenProviderAsync(cloudProjectNumber);
```

### 请求完整性令牌（按需）

每当你的应用发起希望验证真实性的服务器请求时，就请求一个完整性令牌，并将它发送到应用的后端服务器进行解密与校验。随后你的后端服务器就可以决定如何处理。

```js
const requestHash = '2cp24z...';
const result = await AppIntegrity.requestIntegrityCheckAsync(requestHash);
```

在调用 [`requestIntegrityCheckAsync`](./app-integrity.md#appintegrityrequestintegritycheckasyncrequesthash) 之前，请确保 [`prepareIntegrityTokenProviderAsync`](./app-integrity.md#appintegrityprepareintegritytokenproviderasynccloudprojectnumber) 已成功调用。

在这个示例中，`requestHash` 是用于待验证的特定用户操作的唯一哈希值。你可以针对不同的用户操作，用不同的哈希多次调用 [`requestIntegrityCheckAsync`](./app-integrity.md#appintegrityprepareintegritytokenproviderasynccloudprojectnumber)。

成功时，将结果发送到你的服务器进行校验。

> **Note**：如果你的应用使用同一个令牌提供器时间过长，该提供器可能会过期，导致下一次令牌请求返回 `ERR_APP_INTEGRITY_PROVIDER_INVALID` 错误。你应当处理该错误，再次调用 `prepareIntegrityTokenProviderAsync` 来请求一个新的提供器。

### 解密并校验完整性判定结果

请参考 [Play Integrity 指南](https://developer.android.com/google/play/integrity/standard#decrypt-and)在你的服务器上校验完整性令牌。

### 其他资源

-   [Google Pay Integrity 文档](https://developer.android.com/google/play/integrity/overview)：请参阅 Google 的官方指南，了解驱动 `@expo/app-integrity` 的 API 与校验流程。
    
-   [Play Integrity 标准请求流程](https://developer.android.com/google/play/integrity/standard)：本页面介绍如何发起用于获取完整性判定结果的标准 API 请求，Android 5.0（API 级别 21）及以上版本支持该能力。每当你的应用发起服务器调用、需要检查该交互是否真实时，都可以发起标准 API 请求来获取完整性判定结果。
    
-   [关于完整性判定结果](https://developer.android.com/google/play/integrity/verdicts)：完整性判定结果传达有关设备、应用和账号有效性的信息。你应用的服务器可以使用解密并校验后的判定结果载荷，来决定如何处理应用中的某个操作或请求。
    
-   [处理错误码](https://developer.android.com/google/play/integrity/reference/com/google/android/play/core/integrity/model/StandardIntegrityErrorCode)：如果你的应用发起 Play Integrity API 请求且调用失败，应用会收到错误码。这类错误可能由多种原因引起，例如网络连接较差等环境问题、API 集成问题，或恶意活动与主动攻击。
    

## 在 iOS 上使用

### 配置

在 Xcode 中打开 **Signing & Capabilities**，点击 **\+ Capability**，添加 **App Attest**。Xcode 会自动将所需的 entitlement 添加到你的应用。

> **Note**：要使用 App Attest 服务，你的应用必须拥有一个在 Apple Developer 网站上注册的 App ID。

服务器端的校验逻辑请参见[校验连接到你的服务器的应用](https://developer.apple.com/documentation/devicecheck/validating-apps-that-connect-to-your-server)。

### 检查设备是否支持应用认证

并非所有设备都能使用 App Attest 服务，因此让应用在访问该服务之前先执行兼容性检查很重要。如果用户的应用未通过兼容性检查，请优雅地绕过该服务。你可以通过读取 `isSupported` 属性来检查可用性。

```js
import * as AppIntegrity from '@expo/app-integrity';

if (AppIntegrity.isSupported) {
  // Perform key generation and attestation.
}
// Continue with your server API access.
```

> **Note**：iOS 模拟器不支持 App Attest。

> 大多数应用扩展都不支持 App Attest。一般来说，在这些扩展中执行代码时，即使 `isSupported` 方法属性为 `true`，也应跳过密钥生成与认证。唯一支持 App Attest 的应用扩展是 watchOS 9 及更高版本中的 watchOS 扩展。对于这些扩展，你可以用 `isSupported` 的结果来表示你的 WatchKit 扩展是否绕过认证。

### 创建密钥对

对于每台运行你应用的设备上的每个用户账号，调用 `generateKey` 方法生成一个唯一的、基于硬件的加密密钥对。

```js
const keyId = await AppIntegrity.generateKeyAsync();
```

成功时，该方法会返回一个密钥标识符（`keyId`），你之后用它来访问该密钥。请将该标识符记录到持久化存储中，因为没有这个标识符就无法使用该密钥，之后也无法再取回它。设备会自动把关联的私钥存入 Secure Enclave，App Attest 服务可以从那里使用它来创建签名，但任何进程都永远无法直接读取或修改它，从而确保其安全性。

> 如果你在 App Clip 中创建密钥对，请在对应的应用中使用同一个密钥对。为支持这一点，请务必将该标识符存储到可从完整应用访问的共享容器中。请参阅 Expo 关于使用 [expo-sqlite](./sqlite.md#sharing-a-database-between-appsextensions-ios) 在应用/扩展之间共享数据库的指南，或使用 React Native MMKV 的 [App Groups / extensions](https://github.com/mrousavy/react-native-mmkv?tab=readme-ov-file#app-groups-or-extensions) 共享存储，在两个 target 之间持久化该标识符。

不要在设备的多个用户之间复用同一个密钥，因为这会削弱安全防护。尤其是，当攻击者用单台被攻陷的设备为多个运行你应用被篡改版本的远程用户提供服务时，就很难被检测出来。更多信息请参见[评估欺诈风险](https://developer.apple.com/documentation/devicecheck/assessing-fraud-risk)。

### 从服务器获取 challenge

从你的服务器请求一个唯一的一次性 challenge。该 challenge 会嵌入到下面这一步认证操作中，确保攻击者无法重放。challenge 至少应有 16 字节长，以提供足够的熵，使猜测不可行。

### 认证密钥对有效

在 `attestKey` 方法中传入 `keyId` 以及上一步在你服务器上生成的 challenge，如下所示：

```js
const attestationObject = await AppIntegrity.attestKeyAsync(keyId, challenge);
```

成功时，将收到的 `attestationObject` 和 `keyId` 发送到你的服务器进行校验。

如果该方法返回 `ERR_APP_INTEGRITY_SERVER_UNAVAILABLE` 错误，请稍后用同一个密钥重试认证。对于其他任何错误，请丢弃该密钥标识符，并在你想重试时创建新的密钥。

> 如果你的应用已经拥有数百万日活用户，而你想开始调用 `attestKey` 方法在应用中发起认证，请查阅[准备使用 App Attest 服务](https://developer.apple.com/documentation/DeviceCheck/preparing-to-use-the-app-attest-service)，了解如何安全地逐步放量。

如果服务器能够成功校验认证对象，就会认为该应用实例是有效的。在这种情况下，请务必在你的应用中持久化存储密钥标识符（而不是认证对象），以便将来用它为服务器请求签名。

### 为敏感请求生成断言

在成功校验某个密钥的认证之后，你的服务器可以要求应用为将来任意或全部的服务器请求声明其合法性。应用通过为请求签名来实现这一点。在应用中，从服务器获取一个唯一的一次性 challenge。这里使用 challenge 与认证时一样，是为了避免重放攻击。

```js
const challenge = 'A string from your server';
const request = {
  action: 'getGameLevel',
  levelId: '1234',
  challenge: challenge,
};
const assertion = await AppIntegrity.generateAssertionAsync(keyId, JSON.stringify(request));
```

成功时，将断言对象连同客户端数据一起传给服务器。如果断言对象校验失败，如何处理该请求由你决定。

使用一个密钥可以生成的断言数量没有限制。不过，你通常只在应用生命周期的敏感时刻（例如应用下载付费内容时）发起的请求上使用断言。

### 重新安装后重新开始

你生成的密钥在常规应用更新中保持有效，但无法在应用重新安装、设备迁移或从备份恢复设备后存活。在这些情况下，你需要从头开始流程并生成新的密钥。请尽量只在上述事件或新增用户时才生成新密钥。让设备上的密钥数量保持较少，有助于检测某些类型的欺诈。

### 其他资源

-   [Apple 的 App Attest 文档](https://developer.apple.com/documentation/devicecheck/establishing-your-app-s-integrity)：请参阅 Apple 的官方指南，了解驱动 `@expo/app-integrity` 的 API 与校验流程。
    
-   [校验连接到你的服务器的应用](https://developer.apple.com/documentation/devicecheck/validating-apps-that-connect-to-your-server)：在你的服务器上校验应用认证与断言。
    
-   [评估欺诈风险](https://developer.apple.com/documentation/devicecheck/assessing-fraud-risk)：通过服务器到服务器的调用请求并分析风险数据。
    
-   [准备使用 App Attest 服务](https://developer.apple.com/documentation/devicecheck/preparing-to-use-the-app-attest-service)：在开发环境中测试你的实现，并逐步引入用户。
    

## API

```js
import * as AppIntegrity from '@expo/app-integrity';
```

## 常量

### `AppIntegrity.isSupported`

支持的平台：iOS。

类型：`boolean`

一个布尔值，表示某台设备是否提供 [App Attest](https://developer.apple.com/documentation/devicecheck/establishing-your-app-s-integrity) 服务。并非所有设备类型都支持 App Attest 服务，因此在使用该服务前请先检查是否支持。

## 方法

### `AppIntegrity.attestKeyAsync(keyId, challenge)`

支持的平台：iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `keyId` | `string` | 你通过调用 `generateKey` 函数收到的标识符。 |
| `challenge` | `string` | 来自你服务器的一个 challenge 字符串。 |

  

请求 Apple 对生成的加密密钥的有效性进行认证。

返回：`Promise<string>`

一个 Promise，会兑现为包含认证数据的字符串。这是 Apple 关于 keyId 所关联密钥有效性的声明。请将它发送到你的服务器进行处理。

### `AppIntegrity.generateAssertionAsync(keyId, challenge)`

支持的平台：iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `keyId` | `string` | 你通过调用 `generateKey` 函数收到的标识符。 |
| `challenge` | `string` | 一个要用已认证的私钥签名的字符串。 |

  

创建一块数据，用以证明运行在设备上的你的应用实例的合法性。

返回：`Promise<string>`

一个 Promise，会兑现为包含断言对象的字符串。断言对象是一个数据结构，你将它发送到服务器进行处理。

### `AppIntegrity.generateHardwareAttestedKeyAsync(keyAlias, challenge)`

支持的平台：Android。

| Parameter | Type | Description |
| --- | --- | --- |
| `keyAlias` | `string` | 该密钥的唯一标识符。 |
| `challenge` | `string` | 来自你服务器的一个 challenge 字符串。 |

  

在 Android Keystore 中生成一个经过硬件认证的密钥对。该密钥可用于在 GrapheneOS 以及其他安全的 Android 发行版上进行认证。

返回：`Promise<void>`

一个 Promise，在密钥成功生成时解析。

### `AppIntegrity.generateKeyAsync()`

支持的平台：iOS。

创建一个新的加密密钥，供 App Attest 服务使用。

返回：`Promise<string>`

一个 Promise，会兑现为包含密钥标识符的字符串。密钥本身会安全地存储在 Secure Enclave 中。

### `AppIntegrity.getAttestationCertificateChainAsync(keyAlias)`

支持的平台：Android。

| Parameter | Type | Description |
| --- | --- | --- |
| `keyAlias` | `string` | 要获取证书的密钥的标识符。 |

  

获取经过硬件认证的密钥的认证证书链。该证书链可以在你的服务器上校验，以核实设备完整性。

返回：`Promise<string[]>`

一个 Promise，会兑现为 base64 编码的 X.509 证书数组。

### `AppIntegrity.isHardwareAttestationSupportedAsync()`

支持的平台：Android。

检查此设备是否支持硬件认证。

返回：`Promise<boolean>`

一个 Promise，会兑现为一个表示是否支持的布尔值。

### `AppIntegrity.prepareIntegrityTokenProviderAsync(cloudProjectNumber)`

支持的平台：Android。

| Parameter | Type | Description |
| --- | --- | --- |
| `cloudProjectNumber` | `string` | 云项目编号。 |

  

为给定的云项目编号准备完整性令牌提供器。

返回：`Promise<void>`

一个 Promise，在完整性令牌提供器准备成功时兑现。

### `AppIntegrity.requestIntegrityCheckAsync(requestHash)`

支持的平台：Android。

| Parameter | Type | Description |
| --- | --- | --- |
| `requestHash` | `string` | 表示请求哈希的字符串。 |

  

向 Google Play 请求针对给定请求哈希的完整性判定结果。

返回：`Promise<string>`

一个 Promise，会兑现为包含完整性检查结果的字符串。
