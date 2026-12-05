---
source_url: https://docs.expo.dev/versions/latest/sdk/updates
source_hash: sha256:ca410d5938a3e775a143c2cf7ea76a46e6f6e4f9a1eb18c3d19e37caf4311ae8
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Updates

一个让你的应用能够管理对应用代码进行远程更新的库。

Android、iOS、tvOS，包含在 Expo Go 中

推荐版本：~58.0.23

`expo-updates` 是一个让你的应用能够管理对应用代码进行远程更新的库。它会与所配置的远程更新服务通信，以获取可用更新的信息。[Expo Update](https://docs.expo.dev/eas-update/introduction.md) 是 Expo 提供的托管更新服务，而 `expo-updates` 是你的应用用来从中或从其他更新服务获取更新的库。

## 安装

`expo-updates` 库可以通过 [Expo Update](https://docs.expo.dev/eas-update/introduction.md) 自动配置，后者是一个管理和分发应用更新的托管服务。要开始使用 Expo Update，请按照[入门](https://docs.expo.dev/eas-update/getting-started.md)指南中的说明操作。

此外，如果需要一个不同的远程更新服务，或者配置只能写在原生文件中，也可以手动配置 `expo-updates` 库。

#### 手动安装、配置以及自定义远程更新服务

```sh
# npm
npx expo install expo-updates

# yarn
yarn expo install expo-updates

# pnpm
pnpm expo install expo-updates

# bun
bun expo install expo-updates
```

如果你是在[现有的 React Native 项目](https://docs.expo.dev/bare/overview.md)或一个手动配置原生代码的通用应用中安装该库，请按照这些[安装说明](https://docs.expo.dev/bare/installing-updates.md)操作。

如果使用[应用配置](../../../workflow/configuration.md)进行配置，至少要设置以下应用配置属性才能配置该库：

-   [`updates.url`](../config/app.md#updates)：实现 [Expo Updates 协议](https://docs.expo.dev/technical-specs/expo-updates-1.md)的远程服务的 URL
-   [`runtimeVersion`](../config/app.md#runtimeversion)：一个[运行时版本](./updates.md#runtime-version)

远程服务必须实现 [Expo Updates 协议](https://docs.expo.dev/technical-specs/expo-updates-1.md)。[Expo Update](https://docs.expo.dev/eas-update/introduction.md) 就是这样一个服务，但你也可以把该库与自定义服务器一起使用。

[自定义 Expo Updates 服务器](https://github.com/expo/custom-expo-updates-server) — 一个自定义服务器以及使用该服务器的应用的示例实现。

## 配置

有一些构建时的配置选项可以控制该库的行为。对于大多数应用来说，这些配置值在[应用配置](../../../workflow/configuration.md)的 [`updates` 属性](../config/app.md#updates)下设置。

| [App config property](../config/app.md#updates) | Default | Required? | iOS plist/dictionary key | Android meta-data name | Android Map key |
| --- | --- | --- | --- | --- | --- |
| [`updates.enabled`](../config/app.md#enabled) | `true` | ✗ | `EXUpdatesEnabled` | `expo.modules.updates.ENABLED` | `enabled` |
| [`updates.url`](../config/app.md#url) | (none) | ✓ | `EXUpdatesURL` | `expo.modules.updates.EXPO_UPDATE_URL` | `updateUrl` |
| [`updates.requestHeaders`](../config/app.md#requestheaders) | (none) | ✗ | `EXUpdatesRequestHeaders` | `expo.modules.updates.UPDATES_CONFIGURATION_REQUEST_HEADERS_KEY` | `requestHeaders` |
| [`runtimeVersion`](../config/app.md#runtimeversion) | (none) | ✓ | `EXUpdatesRuntimeVersion` | `expo.modules.updates.EXPO_RUNTIME_VERSION` | `runtimeVersion` |
| [`updates.checkAutomatically`](../config/app.md#checkautomatically) | `ON_LOAD` | ✗ | `EXUpdatesCheckOnLaunch` | `expo.modules.updates.EXPO_UPDATES_CHECK_ON_LAUNCH` | `checkOnLaunch` |
| [`updates.fallbackToCacheTimeout`](../config/app.md#fallbacktocachetimeout) | `0` | ✗ | `EXUpdatesLaunchWaitMs` | `expo.modules.updates.EXPO_UPDATES_LAUNCH_WAIT_MS` | `launchWaitMs` |
| [`updates.useEmbeddedUpdate`](../config/app.md#useembeddedupdate) | `true` | ✗ | `EXUpdatesHasEmbeddedUpdate` | `expo.modules.updates.HAS_EMBEDDED_UPDATE` | `hasEmbeddedUpdate` |
| [`updates.codeSigningCertificate`](../config/app.md#codesigningcertificate) | (none) | ✗ | `EXUpdatesCodeSigningCertificate` | `expo.modules.updates.CODE_SIGNING_CERTIFICATE` | `codeSigningCertificate` |
| [`updates.codeSigningMetadata`](../config/app.md#codesigningmetadata) | (none) | ✗ | `EXUpdatesCodeSigningMetadata` | `expo.modules.updates.CODE_SIGNING_METADATA` | `codeSigningMetadata` |
| [`updates.assetPatternsToBeBundled`](../config/app.md#assetpatternstobebundled) | (none) | ✗ | N/A | N/A | N/A |
| [`updates.disableAntiBrickingMeasures`](../config/app.md#disableantibrickingmeasures) | `false` | ✗ | `EXUpdatesDisableAntiBrickingMeasures` | `expo.modules.updates.DISABLE_ANTI_BRICKING_MEASURES` | `disableAntiBrickingMeasures` |
| [`updates.enableBsdiffPatchSupport`](../config/app.md#enablebsdiffpatchsupport) | `true` | ✗ | `EXUpdatesEnableBsdiffPatchSupport` | `expo.modules.updates.ENABLE_BSDIFF_PATCH_SUPPORT` | `enableBsdiffPatchSupport` |
| [`updates.maxUpdatesToKeep`](../config/app.md#maxupdatestokeep) | `2` | ✗ | `EXUpdatesMaxUpdatesToKeep` | `expo.modules.updates.EXPO_UPDATES_MAX_UPDATES_TO_KEEP` | `maxUpdatesToKeep` |

`updates.maxUpdatesToKeep` 控制保留多少个更新，其中包括当前正在运行的那个。例如，把它设为 `3` 会保留正在运行的更新以及最多两个更旧的更新。与 manifest 筛选条件匹配的更新优先，最新的更新优先保留。

该值控制除正在运行的更新之外还保留多少个更旧的更新。清理时会保留其他作用域的更新，以及与正在运行的更新提交时间相同或更新的更新，因此缓存中可能包含比该值更多的更新。

两个核心的必需配置选项是：

-   [`updates.url`](../config/app.md#updates)：该库获取远程更新的 URL
-   [`runtimeVersion`](../config/app.md#runtimeversion)：一个[运行时版本](./updates.md#runtime-version)

如果按照 Expo Update 的[入门](https://docs.expo.dev/eas-update/getting-started.md)指南操作，这些会被自动配置。

### 运行时版本

每次为应用构建二进制文件时，它都会包含构建当时的原生代码和配置，以及原生配置，这个唯一的组合由一个称为运行时版本的字符串来表示。一个远程更新只针对一个运行时版本，意味着只有运行时版本匹配的二进制文件才能加载该远程更新。

#### 手动配置

可以通过在配置字段中设置字符串值来手动管理运行时版本。

```json
{
  "expo": {
    "runtimeVersion": "<runtime_version_string>"
  }
}
```

#### 使用运行时版本策略自动配置

运行时版本策略会从项目中已有的其他信息推导出运行时版本。它们可以在 [`runtimeVersion`](../config/app.md#runtimeversion) 配置字段中这样设置：

```json
{
  "expo": {
    "runtimeVersion": {
      "policy": "<policy_name>"
    }
  }
}
```

可用的策略类型：

#### appVersion

`"appVersion"` 策略适用于那些希望基于应用版本来定义运行时兼容性的项目。

例如，在一个应用配置如下所示的项目中：

```json
{
  "expo": {
    "runtimeVersion": {
      "policy": "appVersion"
    },
    "version": "1.0.0",
    "ios": {
      "buildNumber": "1"
    },
    "android": {
      "versionCode": 1
    }
  }
}
```

`"appVersion"` 策略会把运行时版本设置为项目当前的 `"version"` 属性。在这种情况下，Android 和 iOS 构建以及任何更新的运行时版本都会是 `"1.0.0"`。

该策略非常适合包含自定义原生代码、并且在每次公开发布后都会更新 `"version"` 字段的项目。要提交应用，应用商店要求每次提交的构建都有更新的原生版本号，因此如果你想确保用户设备上安装的每个版本都有不同的运行时版本，这个策略会很方便。

使用该策略时，你需要在每次公开发布时手动更新应用配置中的 `"version"` 字段；但对于 Play Store 的内部测试轨道和 App Store 的 TestFlight 上传，你可以依靠 **eas.json** 中的 `"autoIncrement"` 选项来[替你管理版本](https://docs.expo.dev/build-reference/app-versions.md#remote-version-source)。

#### nativeVersion

`"nativeVersion"` 策略适用于那些希望基于项目当前的 `"version"` 和 `"versionCode"`（Android）或 `"buildNumber"`（iOS）属性来定义运行时兼容性的项目。

例如，在一个应用配置如下所示的项目中：

```json
{
  "expo": {
    "runtimeVersion": {
      "policy": "nativeVersion"
    },
    "version": "1.0.0",
    "ios": {
      "buildNumber": "1"
    },
    "android": {
      "versionCode": 1
    }
  }
}
```

Android 和 iOS 构建以及任何更新的运行时版本都会是 `"[version]([buildNumber|versionCode])"` 的组合，在本例中即为 `"1.0.0(1)"`。

该策略非常适合包含自定义原生代码、并且为每次构建更新原生版本号（iOS 的 `"buildNumber"` 和 Android 的 `"versionCode"`）的项目。要提交应用，应用商店要求每次提交的构建都有更新的原生版本号，因此如果你想确保上传到 Play Store 内部测试轨道和 App Store TestFlight 分发工具的每个应用都有不同的 `runtimeVersion`，这个策略会很方便。

需要注意的是，该策略要求在每次构建之间手动管理原生版本号。

另外，如果你在 Android 和 iOS 之间选择了不同的原生版本，那么最终得到的构建和更新会具有不同的运行时版本。

#### fingerprint

`"fingerprint"` 运行时版本策略会为你自动计算运行时版本，包括在 SDK 升级或添加自定义原生代码等变更之后。

```json
{
  "expo": {
    "runtimeVersion": {
      "policy": "fingerprint"
    }
  }
}
```

该策略对包含和不包含自定义原生代码的项目都适用。它通过使用 [`@expo/fingerprint`](./fingerprint.md) 包在构建和更新期间计算项目的哈希，以确定构建与更新的兼容性（也就是运行时）。

### 原生配置与覆盖

如果你的项目没有使用 Continuous Native Generation，这些配置值也可以在应用的原生配置文件中设置，或在原生代码初始化期间被覆盖。

#### 原生配置说明

在 Android 上，这些选项被设置为 **AndroidManifest.xml** 文件中的 `meta-data` 标签（紧邻安装期间添加的标签，如果使用了自动配置）。你也可以在运行时使用 `UpdatesController.overrideConfiguration()` 设置或覆盖它们。

在 iOS 上，这些属性被设置为 **Expo.plist** 文件中的键。你也可以在运行时调用 `AppController.overrideConfiguration` 来设置或覆盖它们。

#### 为在 Objective-C++ 中使用而导入 Swift 生成的头部

如果你的 iOS 原生代码或 `AppDelegate.mm` 是用 Objective-C++ 编写的，则需要添加以下导入才能引用 `EXUpdatesAppController` 上的方法。这仅在运行时覆盖配置时才需要。

```objc
#import "ExpoModulesCore-Swift.h"
#import "EXUpdatesInterface-Swift.h"
#import "EXUpdates-Swift.h"
```

## 用法

默认情况下，`expo-updates` 会在应用启动时检查更新。如果有可用的更新，它会下载该更新，并在应用下次重启时应用它。你可以使用上面的 `checkAutomatically` 和 `fallbackToCacheTimeout` 配置选项来调整这一启动行为。

该库还提供了多种常量用于检查当前更新，以及一些函数用于从你的应用代码中（启动之后）自定义更新行为。例如，一种常见的替代用法是在应用启动后手动检查更新，而不是在启动时执行默认检查。

#### 示例：手动检查更新

你可以通过以下步骤把应用配置为手动检查更新：

1.  把 `checkAutomatically` 配置值设置为 `ON_ERROR_RECOVERY` 或 `NEVER`，以禁用该库的默认启动行为。
    
2.  添加以下代码来检查可用更新、下载它们并重新加载：
    
    ```jsx App.js
    import { View, Button } from 'react-native';
    import * as Updates from 'expo-updates';
    
    function App() {
      async function onFetchUpdateAsync() {
        try {
          const update = await Updates.checkForUpdateAsync();
    
          if (update.isAvailable) {
            await Updates.fetchUpdateAsync();
            await Updates.reloadAsync();
          }
        } catch (error) {
          // You can also add an alert() to see the error message in case of an error when fetching updates.
          alert(`Error fetching latest Expo update: ${error}`);
        }
      }
    
      return (
        <View>
          <Button title="Fetch update" onPress={onFetchUpdateAsync} />
        </View>
      );
    }
    ```
    

## 测试

该库中的大多数方法和常量只能在发布构建中使用或测试。在调试构建中，默认行为始终是从开发服务器加载最新的 JavaScript。可以[构建一个具有与发布构建相同更新行为的调试版本应用](https://docs.expo.dev/eas-update/debug.md#debugging-of-native-code-while-loading-the-app-through-expo-updates)。这样的应用不会从开发服务器打开最新的 JavaScript——它会像发布构建一样加载已发布的更新。这对于调试应用在未连接开发服务器时的行为可能很有用。

**要在开发构建中测试更新的内容**，请运行 [`eas update`](https://docs.expo.dev/eas-update/getting-started.md)，然后在开发构建中浏览到该更新。注意，这只模拟更新在应用中的样子，在开发构建中运行时大多数 [Updates API](./updates.md#api) 不可用。

**要在发布构建中测试更新**，你可以创建一个 [**.apk**](https://docs.expo.dev/build-reference/apk.md) 或一个[模拟器构建](https://docs.expo.dev/build-reference/simulators.md)，或用 `npx expo run:android --variant release` 和 `npx expo run:ios --configuration Release` 在本地进行发布构建（测试时不需要把该构建提交到应用商店）。完整的 [Updates API](./updates.md#api) 在发布构建中可用。

**要在 Expo Go 中测试更新的内容**，请运行 [`eas update`](https://docs.expo.dev/eas-update/getting-started.md)，然后在 Expo Go 中浏览到该更新。注意，这只模拟更新在应用中的样子，在 Expo Go 中运行时大多数 [Updates API](./updates.md#api) 不可用。另请注意，只支持使用[兼容 Expo Go 的库](../../../workflow/using-libraries.md#determining-third-party-library-compatibility)的更新。

## API

```js
import * as Updates from 'expo-updates';
```

## 常量

### `Updates.channel`

支持的平台：Android、iOS、tvOS。

类型：`string | null`

当前构建的 channel 名称（如果配置为与 Expo Update 一起使用）。否则为 `null`。

Expo Go 和开发构建没有设置为特定的 channel，可以运行与其原生运行时兼容的任何更新。因此，在 Expo Go 或开发构建上运行更新时，该值始终为 `null`。

### `Updates.checkAutomatically`

支持的平台：Android、iOS、tvOS。

类型：[UpdatesCheckAutomaticallyValue](./updates.md#updatescheckautomaticallyvalue) | null

决定 `expo-updates` 是否以及何时在启动时自动检查和下载更新。

### `Updates.createdAt`

支持的平台：Android、iOS、tvOS。

类型：[Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) | null

如果 `expo-updates` 已启用，这是一个 `Date` 对象，表示当前正在运行的更新的创建时间（无论它是内嵌的还是在运行时下载的）。

在开发模式下，或在 `expo-updates` 被禁用的任何其他环境中，该值为 null。

### `Updates.emergencyLaunchReason`

支持的平台：Android、iOS、tvOS。

类型：`string | null`

如果 `isEmergencyLaunch` 被设为 true，这里会包含一个字符串错误消息，描述初始化期间失败的原因。

### `Updates.isEmbeddedLaunch`

支持的平台：Android、iOS、tvOS。

类型：`boolean`

如果当前正在运行的更新是构建中内嵌的那个，而不是从更新服务器下载的，则为 true。

### `Updates.isEmergencyLaunch`

支持的平台：Android、iOS、tvOS。

类型：`boolean`

`expo-updates` 会尽最大努力始终启动单调更新的应用版本，这样你在发布更新时就不必担心向后兼容性。在极少数情况下，即使在下载并运行了更新的版本之后，`expo-updates` 也可能需要回退到内嵌在应用二进制文件中的更新（“紧急启动”）。如果应用正在这种回退机制下启动，该布尔值为 `true`，否则为 `false`。如果你担心应用未来更新的向后兼容性，可以使用该常量为这种罕见情况提供特殊行为。

### `Updates.isEnabled`

支持的平台：Android、iOS、tvOS。

类型：`boolean`

`expo-updates` 是否已启用。在多种情况下这可能为 false，包括：

-   配置中 enabled 被设为 false
-   配置中 URL 缺失或无效
-   配置中缺少运行时版本或 SDK 版本
-   初始化期间访问设备存储出错

当为 false 时，会加载内嵌的更新。

### `Updates.latestContext`

支持的平台：Android、iOS、tvOS。

类型：`UpdatesNativeStateMachineContext`

### `Updates.launchDuration`

支持的平台：Android、iOS、tvOS。

类型：`number | null`

启动所花费的毫秒数。

### `Updates.manifest`

支持的平台：Android、iOS、tvOS。

类型：[Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<[Manifest](./updates.md#manifest)\>

如果 `expo-updates` 已启用，这是当前正在运行的更新的 [manifest](./constants.md#manifest) 对象。

在开发模式下，或在 `expo-updates` 被禁用的任何其他环境中，该对象为空。

### `Updates.runtimeVersion`

支持的平台：Android、iOS、tvOS。

类型：`string | null`

当前构建的运行时版本。

### `Updates.updateId`

支持的平台：Android、iOS、tvOS。

类型：`string | null`

唯一标识当前正在运行的更新的 UUID。该 UUID 以其规范字符串形式表示，并始终使用小写字母。在本地开发环境中，或在 `expo-updates` 被禁用的任何其他环境中运行时，该值为 `null`。

示例

`"xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"`

## Hooks

### `useUpdates()`

支持的平台：Android、iOS、tvOS。

获取可用更新信息和当前正在运行的更新信息的 Hook。

返回：`UseUpdatesReturnType`

示例

```tsx UpdatesDemo.tsx
import { StatusBar } from 'expo-status-bar';
import * as Updates from 'expo-updates';
import { useEffect } from 'react';
import { Button, Text, View } from 'react-native';

export default function UpdatesDemo() {
  const {
    currentlyRunning,
    isUpdateAvailable,
    isUpdatePending
  } = Updates.useUpdates();

  useEffect(() => {
    if (isUpdatePending) {
      // Update has successfully downloaded; apply it now
      Updates.reloadAsync();
    }
  }, [isUpdatePending]);

  // If true, we show the button to download and run the update
  const showDownloadButton = isUpdateAvailable;

  // Show whether or not we are running embedded code or an update
  const runTypeMessage = currentlyRunning.isEmbeddedLaunch
    ? 'This app is running from built-in code'
    : 'This app is running an update';

  return (
    <View style={styles.container}>
      <Text style={styles.headerText}>Updates Demo</Text>
      <Text>{runTypeMessage}</Text>
      <Button onPress={() => Updates.checkForUpdateAsync()} title="Check manually for updates" />
      {showDownloadButton ? (
        <Button onPress={() => Updates.fetchUpdateAsync()} title="Download and run update" />
      ) : null}
      <StatusBar style="auto" />
    </View>
  );
}
```

## 类

### `ExpoUpdatesModule`

支持的平台：Android、iOS、tvOS。

类型：Class extends [NativeModule](https://docs.expo.dev/versions/v58.0.0/sdk/expo.md#nativemoduletype)<[UpdatesEvents](./updates.md#updatesevents)\> implements [UpdatesModuleInterface](./updates.md#updatesmoduleinterface)

ExpoUpdatesModule 属性

### `hideReloadScreen`

支持的平台：Android、iOS、tvOS。

类型：() => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<void\>

### `setUpdateRequestHeadersOverride`

支持的平台：Android、iOS、tvOS。

类型：`(requestHeaders: Record<string, string> | null) => void`

### `setUpdateURLAndRequestHeadersOverride`

支持的平台：Android、iOS、tvOS。

类型：`(configOverride: { requestHeaders: Record<string, string> | null, updateUrl: string } | null) => void`

### `showReloadScreen`

支持的平台：Android、iOS、tvOS。

类型：(options?: [ReloadScreenOptions](./updates.md#reloadscreenoptions) | null) => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<void\>

## 方法

### `Updates.checkForUpdateAsync()`

支持的平台：Android、iOS、tvOS。

检查服务器上是否有新部署的项目更新可用。它实际上不会下载更新。该方法不能在开发模式下使用，如果你尝试这样做，返回的 Promise 会被 reject。

检查更新与任何网络调用一样会消耗设备的带宽和电量。此外，由 Expo 分发的更新可能会受到速率限制。一个良好的经验法则是：在用户启动应用或把应用切换到前台时检查更新。避免在频繁的循环中轮询更新。

返回：`Promise<UpdateCheckResult>`

一个 fulfil 为 [`UpdateCheckResult`](./updates.md#updatecheckresult) 对象的 Promise。

在 Expo Go 中、应用处于开发模式时、与服务器通信出现意外错误或超时时，该 Promise 会被 reject。当 `expo-updates` 未启用时它也会 reject。

### `Updates.clearLogEntriesAsync()`

支持的平台：Android、iOS、tvOS。

清除现有的 `expo-updates` 日志条目。

> 目前，该操作在客户端上不做任何事情。一旦实现了日志持久化，该操作将真正移除现有日志。

返回：`Promise<void>`

一个在清除操作成功时 fulfil 的 Promise。

如果清除日志时出现意外错误，该 Promise 会 reject。

### `Updates.fetchUpdateAsync()`

支持的平台：Android、iOS、tvOS。

从服务器把项目最新部署的更新下载到设备的本地存储。该方法不能在开发模式下使用，如果你尝试这样做，返回的 Promise 会被 reject。

> **注意：** 可以在 Promise resolve 之后调用 [`reloadAsync()`](./updates.md#updatesreloadasyncoptions)，以使用最近下载的版本重新加载应用。否则，该更新会在应用下次冷启动时应用。

返回：`Promise<UpdateFetchResult>`

一个 fulfil 为 [`UpdateFetchResult`](./updates.md#updatefetchresult) 对象的 Promise。

在 Expo Go 中、应用处于开发模式时、与服务器通信出现意外错误或超时时，该 Promise 会被 reject。当 `expo-updates` 未启用时它也会 reject。

### `Updates.getExtraParamsAsync()`

支持的平台：Android、iOS、tvOS。

获取当前的 extra params。

该方法不能在 Expo Go 或开发模式下使用。当 `expo-updates` 未启用时它也会 reject。

返回：`Promise<Record<string, string>>`

### `Updates.readLogEntriesAsync(maxAge)`

支持的平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `maxAge`(optional) | `number` | 设置所获取日志条目的最大时长（毫秒）。默认 `3600000` 毫秒（1 小时）。默认：`3600000` |

  

获取最近的 `expo-updates` 日志条目。

返回：`Promise<UpdatesLogEntry[]>`

一个 fulfil 为 [`UpdatesLogEntry`](./updates.md#updateslogentry) 对象数组的 Promise；

如果获取日志时出现意外错误，该 Promise 会 reject。

### `Updates.reloadAsync(options)`

支持的平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `options`(optional) | { reloadScreenOptions: [ReloadScreenOptions](./updates.md#reloadscreenoptions) } |

  

指示应用使用最近下载的版本重新加载。这适用于触发新下载的更新启动，而无需用户手动重启应用。与 `expo` 包提供的 `Expo.reloadAppAsync()` 不同，该函数不仅会重新加载应用，还会把所加载的 JavaScript bundle 切换为最近下载的更新。

不建议在调用 `await Updates.reloadAsync()` 之后放置任何有意义的逻辑。这是因为该 Promise 在确认应用可以重新加载之后、且恰好在向主线程投递实际重新加载应用的异步任务之前就 resolve 了。对 `Updates.reloadAsync` 方法调用 resolve 之后是否还会执行更多 JS 代码做出任何假设都是不安全的，因为这取决于操作系统以及原生模块和主线程的状态。

该方法不能在 Expo Go 或开发模式下使用，如果你尝试这样做，返回的 Promise 会被 reject。当 `expo-updates` 未启用时它也会 reject。

返回：`Promise<void>`

一个在重新加载指令发送到 JS 运行时之前 fulfil 的 Promise；如果找不到对 JS 运行时的引用，则会 reject。如果在生产模式下该 Promise 被 reject，最可能的原因是模块安装有误。请再次确认你已按照安装说明操作。特别是在 iOS 上，请确保为 `EXUpdatesAppController` 设置了 `bridge` 属性，指向你想重新加载的 `RCTBridge`；在 Android 上请确保用你想重新加载的 `ReactApplication` 实例调用 `UpdatesController.initialize`，或用正确的 `ReactNativeHost` 实例调用 `UpdatesController.setReactNativeHost`。

### `Updates.setExtraParamAsync(key, value)`

支持的平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `key` | `string` |
| `value` | `string \| null \| undefined` |

  

如果值非 null 则设置一个 extra param，否则取消该 param。extra params 会以 [Expo 结构化字段值字典](https://docs.expo.dev/technical-specs/expo-sfv-0.md)的形式，放在更新请求的 `Expo-Extra-Params` 头部中发送。符合规范的更新服务器可以在选择要分发的更新时使用这些 params。

该方法不能在 Expo Go 或开发模式下使用。当 `expo-updates` 未启用时它也会 reject。

返回：`Promise<void>`

### `Updates.setUpdateRequestHeadersOverride(requestHeaders)`

支持的平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `requestHeaders` | `Record<string, string> \| null` |

  

在运行时覆盖构建时的更新请求头。该方法允许你使用自定义请求头加载特定的更新。请自行承担使用该方法的风险，因为它可能导致意外行为。[进一步了解使用场景和限制](https://docs.expo.dev/eas-update/override.md)。

返回：`void`

### `Updates.setUpdateURLAndRequestHeadersOverride(configOverride)`

支持的平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `configOverride` | `{ requestHeaders: Record<string, string>, updateUrl: string } \| null` |

  

在运行时覆盖构建时的更新 URL 和请求头。该方法允许你从自己提供的 URL 加载特定的更新。请自行承担使用该方法的风险，因为它可能导致意外行为。由于存在风险，该方法要求把 **app.json** 文件中的 `disableAntiBrickingMeasures` 设为 `true`。[进一步了解使用场景和限制](https://docs.expo.dev/eas-update/override.md)。

返回：`void`

## 接口

### `ReloadScreenImageSource`

支持的平台：Android、iOS、tvOS。

可用于重新加载屏幕的图片来源。

| Property | Type | Description |
| --- | --- | --- |
| height(optional) | `number` | 图片的高度（像素）。 |
| scale(optional) | `number` | 图片的缩放系数。 |
| url(optional) | `string` | 指向图片的 URL。 |
| width(optional) | `number` | 图片的宽度（像素）。 |

### `ReloadScreenOptions`

支持的平台：Android、iOS、tvOS。

用于自定义重新加载屏幕外观的配置选项。

| Property | Type | Description |
| --- | --- | --- |
| backgroundColor(optional) | `string` | 重新加载屏幕的背景色。默认：`'#ffffff'` |
| fade(optional) | `boolean` | 隐藏时是否让重新加载屏幕淡出。默认：`false` |
| image(optional) | string \| number \| [ReloadScreenImageSource](./updates.md#reloadscreenimagesource) | 要在重新加载屏幕上显示的自定义图片。 |
| imageFullScreen(optional) | `boolean` | 是否以全屏尺寸显示图片。默认：`false` |
| imageResizeMode(optional) | `'cover' \| 'contain' \| 'center' \| 'stretch'` | 如何调整自定义图片的尺寸以适应屏幕。默认：`'contain'` |
| spinner(optional) | `{ color: string, enabled: boolean, size: 'small' \| 'medium' \| 'large' }` | 加载指示器的配置。 |

### `UpdatesModuleInterface`

支持的平台：Android、iOS、tvOS。

所有原生模块实现（android、ios、web）的通用接口。

| Property | Type | Description |
| --- | --- | --- |
| channel | `string` | 可以为空字符串 |
| checkAutomatically | [UpdatesCheckAutomaticallyNativeValue](./updates.md#updatescheckautomaticallynativevalue) | - |
| checkForUpdateAsync | () => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[UpdateCheckResultRollBack](./updates.md#updatecheckresultrollback) \| [UpdateCheckResultNotAvailable](./updates.md#updatecheckresultnotavailable) \| Omit<UpdateCheckResultAvailable, "manifest"> & ({ manifestString: string; } \| { manifest: Manifest; })\> | - |
| clearLogEntriesAsync | () => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<void\> | - |
| commitTime(optional) | `string` | - |
| emergencyLaunchReason | `string \| null` | - |
| fetchUpdateAsync | () => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[UpdateFetchResultFailure](./updates.md#updatefetchresultfailure) \| [UpdateFetchResultRollBackToEmbedded](./updates.md#updatefetchresultrollbacktoembedded) \| Omit<UpdateFetchResultSuccess, "manifest"> & ({ manifestString: string; } \| { manifest: Manifest; })\> | - |
| getExtraParamsAsync | () => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<Record<string, string\>\> | - |
| initialContext | `UpdatesNativeStateMachineContext & { downloadedManifestString: string, lastCheckForUpdateTimeString: string, latestManifestString: string, rollbackString: string }` | - |
| isEmbeddedLaunch | `boolean` | - |
| isEmergencyLaunch | `boolean` | - |
| isEnabled | `boolean` | - |
| isUsingEmbeddedAssets(optional) | `boolean` | - |
| launchDuration | `number \| null` | - |
| localAssets(optional) | `Record<string, string>` | - |
| manifest(optional) | [Manifest](./updates.md#manifest) | 支持平台：iOS。 |
| manifestString(optional) | `string` | 支持平台：Android。 |
| readLogEntriesAsync | (maxAge: number) => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[UpdatesLogEntry[]](https://docs.expo.dev/versions/latest/sdk/updates.md#updateslogentry)\> | - |
| reload | () => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<void\> | - |
| runtimeVersion | `string` | 可以为空字符串 |
| setExtraParamAsync | (key: string, value: string \| null) => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<void\> | - |
| shouldDeferToNativeForAPIMethodAvailabilityInDevelopment | `boolean` | - |
| updateId(optional) | `string` | - |

## 类型

### `CurrentlyRunningInfo`

支持的平台：Android、iOS、tvOS。

封装当前正在运行的应用（内嵌 bundle 或已下载的更新）相关信息的结构。

| Property | Type | Description |
| --- | --- | --- |
| channel(optional) | `string` | 当前构建的 channel 名称（如果配置为与 Expo Update 一起使用），否则为 `undefined`。 |
| createdAt(optional) | [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) | 如果 `expo-updates` 已启用，这是一个 `Date` 对象，表示当前正在运行的更新的创建时间（无论它是内嵌的还是在运行时下载的）。在开发模式下，或在 `expo-updates` 被禁用的任何其他环境中，该值为 undefined。 |
| emergencyLaunchReason | `string \| null` | 如果 `isEmergencyLaunch` 被设为 true，这里会包含一个字符串错误消息，描述初始化期间失败的原因。 |
| isEmbeddedLaunch | `boolean` | 如果当前正在运行的更新是构建中内嵌的那个，而不是从更新服务器下载的，则为 true。 |
| isEmergencyLaunch | `boolean` | `expo-updates` 会尽最大努力始终启动单调更新的应用版本，这样你在发布更新时就不必担心向后兼容性。在极少数情况下，即使在下载并运行了更新的版本之后，`expo-updates` 也可能需要回退到内嵌在应用二进制文件中的更新（“紧急启动”）。如果应用正在这种回退机制下启动，该布尔值为 `true`，否则为 `false`。如果你担心应用未来更新的向后兼容性，可以使用该常量为这种罕见情况提供特殊行为。 |
| launchDuration(optional) | `number` | 启动所花费的毫秒数。 |
| manifest(optional) | [Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<[Manifest](./updates.md#manifest)\> | 如果 `expo-updates` 已启用，这是当前正在运行的更新的 [manifest](./updates.md#updatesmanifest) 对象。在开发模式下，或在 `expo-updates` 被禁用的任何其他环境中，该对象为空。 |
| runtimeVersion(optional) | `string` | 当前构建的运行时版本。 |
| updateId(optional) | `string` | 如果 `expo-updates` 已启用，这是唯一标识当前正在运行的更新的 UUID。该 UUID 以其规范字符串形式表示，并始终使用小写字母。在开发模式下，或在 `expo-updates` 被禁用的任何其他环境中，该值为 undefined。示例。`"xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"` |

### `Manifest`

支持的平台：Android、iOS、tvOS。

字面量类型：`union`

可接受的值为：[ExpoUpdatesManifest](./manifests.md#expoupdatesmanifest) | [EmbeddedManifest](./manifests.md#embeddedmanifest)

### `UpdateCheckResult`

支持的平台：Android、iOS、tvOS。

字面量类型：`union`

检查新更新的结果。

可接受的值为：[UpdateCheckResultRollBack](./updates.md#updatecheckresultrollback) | [UpdateCheckResultAvailable](./updates.md#updatecheckresultavailable) | [UpdateCheckResultNotAvailable](./updates.md#updatecheckresultnotavailable)

### `UpdateCheckResultAvailable`

支持的平台：Android、iOS、tvOS。

在服务器上发现新更新时的更新检查结果。

| Property | Type | Description |
| --- | --- | --- |
| isAvailable | `true` | 是否有可用的更新。对于回滚更新，该属性为 false。 |
| isRollBackToEmbedded | `false` | 是否有可用的回滚到内嵌更新的操作。 |
| manifest | [Manifest](./updates.md#manifest) | 可用时该更新的 manifest。 |
| reason | `undefined` | 如果没有发现新更新，这里包含若干枚举值之一，用于说明原因。 |

### `UpdateCheckResultNotAvailable`

支持的平台：Android、iOS、tvOS。

没有发现新更新时的更新检查结果。

| Property | Type | Description |
| --- | --- | --- |
| isAvailable | `false` | 是否有可用的更新。对于回滚更新，该属性为 false。 |
| isRollBackToEmbedded | `false` | 是否有可用的回滚到内嵌更新的操作。 |
| manifest | `undefined` | 可用时该更新的 manifest。 |
| reason | [UpdateCheckResultNotAvailableReason](./updates.md#updatecheckresultnotavailablereason) | 如果没有发现新更新，这里包含若干枚举值之一，用于说明原因。 |

### `UpdateCheckResultRollBack`

支持的平台：Android、iOS、tvOS。

收到回滚指令时的更新检查结果。

| Property | Type | Description |
| --- | --- | --- |
| isAvailable | `false` | 是否有可用的更新。对于回滚更新，该属性为 false。 |
| isRollBackToEmbedded | `true` | 是否有可用的回滚到内嵌更新的操作。 |
| manifest | `undefined` | 可用时该更新的 manifest。 |
| reason | `undefined` | 如果没有发现新更新，这里包含若干枚举值之一，用于说明原因。 |

### `UpdateFetchResult`

支持的平台：Android、iOS、tvOS。

字面量类型：`union`

获取新更新的结果。

可接受的值为：[UpdateFetchResultSuccess](./updates.md#updatefetchresultsuccess) | [UpdateFetchResultFailure](./updates.md#updatefetchresultfailure) | [UpdateFetchResultRollBackToEmbedded](./updates.md#updatefetchresultrollbacktoembedded)

### `UpdateFetchResultFailure`

支持的平台：Android、iOS、tvOS。

获取新更新失败的的结果。

| Property | Type | Description |
| --- | --- | --- |
| isNew | `false` | 所获取的更新是否为新更新（即与当前正在运行的版本不同）。当 `isRollBackToEmbedded` 为 `true` 时始终为 `false`。 |
| isRollBackToEmbedded | `false` | 所获取的更新是否为回滚到内嵌更新。 |
| manifest | `undefined` | 所获取更新的 manifest。 |

### `UpdateFetchResultRollBackToEmbedded`

支持的平台：Android、iOS、tvOS。

获取新更新时回滚到内嵌更新的结果。

| Property | Type | Description |
| --- | --- | --- |
| isNew | `false` | 所获取的更新是否为新更新（即与当前正在运行的版本不同）。当 `isRollBackToEmbedded` 为 `true` 时始终为 `false`。 |
| isRollBackToEmbedded | `true` | 所获取的更新是否为回滚到内嵌更新。 |
| manifest | `undefined` | 所获取更新的 manifest。 |

### `UpdateFetchResultSuccess`

支持的平台：Android、iOS、tvOS。

获取新更新成功的结果。

| Property | Type | Description |
| --- | --- | --- |
| isNew | `true` | 所获取的更新是否为新更新（即与当前正在运行的版本不同）。当 `isRollBackToEmbedded` 为 `false` 时始终为 `true`。 |
| isRollBackToEmbedded | `false` | 所获取的更新是否为回滚到内嵌更新。 |
| manifest | [Manifest](./updates.md#manifest) | 所获取更新的 manifest。 |

### `UpdateInfo`

支持的平台：Android、iOS、tvOS。

字面量类型：`union`

表示任意类型更新的组合结构。

可接受的值为：[UpdateInfoNew](./updates.md#updateinfonew) | [UpdateInfoRollback](./updates.md#updateinforollback)

### `UpdateInfoNew`

支持的平台：Android、iOS、tvOS。

表示一个新更新的结构。

| Property | Type | Description |
| --- | --- | --- |
| createdAt | [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) | 对于所有类型的更新，这是一个 `Date` 对象，表示该更新的创建时间或提交时间。 |
| manifest | [Manifest](./updates.md#manifest) | 对于类型为 `UpdateInfoType.NEW` 的更新，这是该更新的 [manifest](./constants.md#manifest)。 |
| type | `UpdateInfoType.NEW` | 更新的类型。 |
| updateId | `string` | 对于类型为 `UpdateInfoType.NEW` 的更新，这是一个唯一标识该更新的字符串。对于当前 Expo Updates 协议（包括 Expo Update）中使用的 manifest，这表示该更新的 UUID 的规范字符串形式，并始终使用小写字母。示例。`"xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"` |

### `UpdateInfoRollback`

支持的平台：Android、iOS、tvOS。

表示回滚指令的结构。

| Property | Type | Description |
| --- | --- | --- |
| createdAt | [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) | 对于所有类型的更新，这是一个 `Date` 对象，表示该更新的创建时间或提交时间。 |
| manifest | `undefined` | 对于类型为 `UpdateInfoType.ROLLBACK` 的更新，这始终被设置为 `undefined`。 |
| type | `UpdateInfoType.ROLLBACK` | 更新的类型。 |
| updateId | `undefined` | 对于类型为 `UpdateInfoType.ROLLBACK` 的更新，这始终被设置为 `undefined`。 |

### `UpdatesCheckAutomaticallyNativeValue`

支持的平台：Android、iOS、tvOS。

字面量类型：`string`

可接受的值为：`'ALWAYS'` | `'ERROR_RECOVERY_ONLY'` | `'NEVER'` | `'WIFI_ONLY'`

### `UpdatesEvents`

支持的平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| Expo.nativeUpdatesStateChangeEvent | `(params: any) => void` | - |

### `UpdatesLogEntry`

支持的平台：Android、iOS、tvOS。

表示客户端上 `expo-updates` 日志中单条日志条目的对象。

| Property | Type | Description |
| --- | --- | --- |
| assetId(optional) | `string` | 如果存在，表示与该日志条目关联的资源的唯一 ID 或哈希。 |
| code | [UpdatesLogEntryCode](./updates.md#updateslogentrycode) | `expo-updates` 日志条目已定义的 code 值之一。 |
| level | [UpdatesLogEntryLevel](./updates.md#updateslogentrylevel) | 已定义的日志级别或严重程度值之一。 |
| message | `string` | 日志条目消息。 |
| stacktrace(optional) | `string[]` | 如果存在，表示与该日志条目关联的 Android 或 iOS 原生堆栈跟踪。 |
| timestamp | `number` | 日志写入的时间，自 1970 年 1 月 1 日 UTC 起的毫秒数。 |
| updateId(optional) | `string` | 如果存在，表示与该日志条目关联的更新的唯一 ID。 |

### `UseUpdatesReturnType`

支持的平台：Android、iOS、tvOS。

[`useUpdates()`](./updates.md#useupdates) 返回的类型。

| Property | Type | Description |
| --- | --- | --- |
| availableUpdate(optional) | [UpdateInfo](./updates.md#updateinfo) | 如果发现了新的可用更新（无论是通过 [`checkForUpdateAsync()`](./updates.md#updatescheckforupdateasync) 还是通过 `useUpdates()` 中的 `UpdateEvent` 监听器），这里会包含该更新的信息。 |
| checkError(optional) | [Error](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error) | 如果启动时的更新检查或对 [`checkForUpdateAsync()`](./updates.md#updatescheckforupdateasync) 的调用返回了错误，错误描述会出现在这里。 |
| currentlyRunning | [CurrentlyRunningInfo](./updates.md#currentlyrunninginfo) | 当前正在运行的应用的信息。 |
| downloadedUpdate(optional) | [UpdateInfo](./updates.md#updateinfo) | 如果已下载一个可用更新，这里会包含该更新的信息。 |
| downloadError(optional) | [Error](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error) | 如果启动时的更新下载或对 [`fetchUpdateAsync()`](./updates.md#updatesfetchupdateasync) 的调用返回了错误，错误描述会出现在这里。 |
| downloadProgress(optional) | `number` | 如果 `isDownloading` 为 true，这将是一个 0 到 1 之间的数字，表示下载进度。值为 0 表示下载刚开始，值为 1 表示已完成。如果服务器为资源请求提供了 `Content-Length` 头部，该值会更连续地更新。 |
| isChecking | `boolean` | 如果应用当前正在向服务器检查是否有新的可用更新，则为 true。 |
| isDownloading | `boolean` | 如果应用当前正在从服务器下载更新，则为 true。 |
| isRestarting | `boolean` | 如果应用当前正在重启过程中，则为 true。 |
| isStartupProcedureRunning | `boolean` | 启动流程是否仍在运行。如果 fallbackToCacheTimeout 短于应用启动期间获取新更新所花的时间，就可能出现这种情况。 |
| isUpdateAvailable | `boolean` | 如果发现了新的可用更新则为 true，否则为 false。 |
| isUpdatePending | `boolean` | 如果有新的可用更新且已下载，则为 true。 |
| lastCheckForUpdateTimeSinceRestart(optional) | [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) | 一个 `Date` 对象，表示该客户端上次检查可用更新的时间；如果自从应用启动以来尚未进行任何检查，则为 `undefined`。它不会跨应用重新加载或重启而保留。 |
| restartCount | `number` | 自应用冷启动以来 JS 被重启的次数（例如通过调用 reloadAsync）。 |

## 枚举

### `UpdateCheckResultNotAvailableReason`

支持的平台：Android、iOS、tvOS。

#### `NO_UPDATE_AVAILABLE_ON_SERVER`

`UpdateCheckResultNotAvailableReason.NO_UPDATE_AVAILABLE_ON_SERVER = "noUpdateAvailableOnServer"`

没有从更新服务器收到更新 manifest 或回滚指令。

#### `ROLLBACK_NO_EMBEDDED`

`UpdateCheckResultNotAvailableReason.ROLLBACK_NO_EMBEDDED = "rollbackNoEmbeddedConfiguration"`

从更新服务器收到了回滚指令，但该应用没有内嵌更新。

#### `ROLLBACK_REJECTED_BY_SELECTION_POLICY`

`UpdateCheckResultNotAvailableReason.ROLLBACK_REJECTED_BY_SELECTION_POLICY = "rollbackRejectedBySelectionPolicy"`

从更新服务器收到了回滚指令，但该指令没有通过所配置的选择策略。

#### `UPDATE_PREVIOUSLY_FAILED`

`UpdateCheckResultNotAvailableReason.UPDATE_PREVIOUSLY_FAILED = "updatePreviouslyFailed"`

从更新服务器收到了更新 manifest，但该更新此前已在此设备上启动过且从未成功启动。

#### `UPDATE_REJECTED_BY_SELECTION_POLICY`

`UpdateCheckResultNotAvailableReason.UPDATE_REJECTED_BY_SELECTION_POLICY = "updateRejectedBySelectionPolicy"`

从更新服务器收到了更新 manifest，但该更新不可启动，或没有通过所配置的选择策略。

### `UpdateInfoType`

支持的平台：Android、iOS、tvOS。

更新可能的不同类型。目前唯一受支持的类型是 `UpdateInfoType.NEW`，表示可以在设备上下载并启动的新更新。将来可能会向此列表中添加其他类型的更新。

#### `NEW`

`UpdateInfoType.NEW = "new"`

这是在更新服务器上发现或从更新服务器下载的、可在设备上启动的新更新的类型。

#### `ROLLBACK`

`UpdateInfoType.ROLLBACK = "rollback"`

当某个更新是一条回滚到内嵌 bundle 的指令时，使用该类型。

### `UpdatesCheckAutomaticallyValue`

支持的平台：Android、iOS、tvOS。

决定 `expo-updates` 是否会在应用启动时检查更新的可能设置。默认情况下，Expo 会在每次应用加载时检查更新。把该项设为 `ON_ERROR_RECOVERY` 可禁用自动检查，除非从错误中恢复。把该项设为 `NEVER` 可完全禁用自动检查。

#### `NEVER`

`UpdatesCheckAutomaticallyValue.NEVER = "NEVER"`

自动更新检查已关闭，更新检查必须通过 JS API 进行。

#### `ON_ERROR_RECOVERY`

`UpdatesCheckAutomaticallyValue.ON_ERROR_RECOVERY = "ON_ERROR_RECOVERY"`

仅在应用从错误恢复后启动时检查更新。

#### `ON_LOAD`

`UpdatesCheckAutomaticallyValue.ON_LOAD = "ON_LOAD"`

每次应用加载时检查更新。这是默认设置。

#### `WIFI_ONLY`

`UpdatesCheckAutomaticallyValue.WIFI_ONLY = "WIFI_ONLY"`

仅在应用启动且连接 Wi-Fi 时检查更新。

### `UpdatesLogEntryCode`

支持的平台：Android、iOS、tvOS。

`expo-updates` 日志条目可能的 code 值

#### `ASSETS_FAILED_TO_LOAD`

`UpdatesLogEntryCode.ASSETS_FAILED_TO_LOAD = "AssetsFailedToLoad"`

#### `INITIALIZATION_ERROR`

`UpdatesLogEntryCode.INITIALIZATION_ERROR = "InitializationError"`

#### `JS_RUNTIME_ERROR`

`UpdatesLogEntryCode.JS_RUNTIME_ERROR = "JSRuntimeError"`

#### `NONE`

`UpdatesLogEntryCode.NONE = "None"`

#### `NO_UPDATES_AVAILABLE`

`UpdatesLogEntryCode.NO_UPDATES_AVAILABLE = "NoUpdatesAvailable"`

#### `UNKNOWN`

`UpdatesLogEntryCode.UNKNOWN = "Unknown"`

#### `UPDATE_ASSETS_NOT_AVAILABLE`

`UpdatesLogEntryCode.UPDATE_ASSETS_NOT_AVAILABLE = "UpdateAssetsNotAvailable"`

#### `UPDATE_CODE_SIGNING_ERROR`

`UpdatesLogEntryCode.UPDATE_CODE_SIGNING_ERROR = "UpdateCodeSigningError"`

#### `UPDATE_FAILED_TO_LOAD`

`UpdatesLogEntryCode.UPDATE_FAILED_TO_LOAD = "UpdateFailedToLoad"`

#### `UPDATE_HAS_INVALID_SIGNATURE`

`UpdatesLogEntryCode.UPDATE_HAS_INVALID_SIGNATURE = "UpdateHasInvalidSignature"`

#### `UPDATE_SERVER_UNREACHABLE`

`UpdatesLogEntryCode.UPDATE_SERVER_UNREACHABLE = "UpdateServerUnreachable"`

### `UpdatesLogEntryLevel`

支持的平台：Android、iOS、tvOS。

`expo-updates` 日志条目可能的日志级别

#### `DEBUG`

`UpdatesLogEntryLevel.DEBUG = "debug"`

#### `ERROR`

`UpdatesLogEntryLevel.ERROR = "error"`

#### `FATAL`

`UpdatesLogEntryLevel.FATAL = "fatal"`

#### `INFO`

`UpdatesLogEntryLevel.INFO = "info"`

#### `TRACE`

`UpdatesLogEntryLevel.TRACE = "trace"`

#### `WARN`

`UpdatesLogEntryLevel.WARN = "warn"`

## 错误代码

| Code | Description |
| --- | --- |
| `ERR_UPDATES_DISABLED` | 在 Updates 库被禁用或应用以开发模式运行时尝试调用方法 |
| `ERR_UPDATES_RELOAD` | 尝试重新加载应用时出错，无法重新加载。对于现有的 React Native 项目，请再次检查该库的设置步骤，确保它已正确安装并调用了正确的原生初始化方法。 |
| `ERR_UPDATES_CHECK` | 尝试检查新更新时出现意外错误。请查看错误消息以获取更多信息。 |
| `ERR_UPDATES_FETCH` | 尝试获取新更新时出现意外错误。请查看错误消息以获取更多信息。 |
| `ERR_UPDATES_READ_LOGS` | 尝试读取日志条目时出现意外错误。请查看错误消息以获取更多信息。 |
| `ERR_NOT_AVAILABLE_IN_DEV_CLIENT` | 在开发构建中运行时某个方法不可用。应使用发布构建来测试该方法。 |
