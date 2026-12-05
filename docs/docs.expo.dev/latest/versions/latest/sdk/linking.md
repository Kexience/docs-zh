---
source_url: https://docs.expo.dev/versions/latest/sdk/linking
source_hash: sha256:01299083522d240af118d2c58987608f349225b7a2e507a6f138af996f7e5a52
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Linking

一个提供通用创建与打开深链方法的 API。

Android、iOS、tvOS、Web，已包含在 Expo Go 中

推荐版本：~58.0.17

`expo-linking` 为你的应用提供与其他已安装应用通过深链交互的工具。它还提供了构建与解析指向你应用的深链的辅助方法。该库是 React Native [`Linking`](https://reactnative.dev/docs/linking) 的扩展。

关于如何使用 `expo-linking` 的更全面说明，请参阅[链接到其他应用](https://docs.expo.dev/linking/into-other-apps.md)。

## 安装

```sh
# npm
npx expo install expo-linking

# yarn
yarn expo install expo-linking

# pnpm
pnpm expo install expo-linking

# bun
bun expo install expo-linking
```

如果你要在[现有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## API

```js
import * as Linking from 'expo-linking';
```

## Hooks

### `useLinkingURL()`

支持的平台：Android、iOS、tvOS、Web。

返回链接 URL 以及其后的任何 URL 变更。重新加载时总是立即返回初始 URL。

返回：`string | null`

返回初始 URL 或 `null`。

> **已废弃：** 请改用 `useLinkingURL` hook。

### `useURL()`

支持的平台：Android、iOS、tvOS、Web。

返回初始 URL 以及其后的任何 URL 变更。

返回：`string | null`

返回初始 URL 或 `null`。

## 方法

### `Linking.canOpenURL(url)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `url` | `string` | 你想测试能否被打开的 URL。 |

  

判断已安装的应用能否处理给定的 URL。在 Web 上该值始终为 `true`，因为没有用于检测哪些 URL 可以被打开的 API。

返回：`Promise<boolean>`

一个 `Promise` 对象，如果该 URL 可以被处理则以 `true` 兑现，否则以 `false` 兑现。在 Android 上如果无法检查该 URL 能否被打开，或在 iOS 上你没有[在 **Info.plist** 的 `LSApplicationQueriesSchemes` 键中添加该特定 scheme](https://docs.expo.dev/linking/into-other-apps.md#custom-url-schemes)，该 `Promise` 会被拒绝。

### `Linking.clearInitialURL()`

支持的平台：Android、iOS。

清除用于启动应用的已缓存初始 URL，后续对 [`getLinkingURL()`] 的调用会返回 `null`，直到收到新的深链。

在 Web 上此方法不执行任何操作。

返回：`void`

### `Linking.collectManifestSchemes()`

支持的平台：Android、iOS、tvOS、Web。

从 manifest 中收集平台 scheme 列表。

该方法基于 `@expo/config-plugins` 中的 `Scheme` 模块，这些模块用于在 prebuild 原生应用之前收集 scheme。

-   Android：`scheme` -> `android.scheme` -> `android.package`
-   iOS：`scheme` -> `ios.scheme` -> `ios.bundleIdentifier`

返回：`string[]`

### `Linking.createURL(path, namedParameters)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `path` | `string` | 要追加到基础 URL 之后的额外路径组成部分。 |
| `namedParameters`(optional) | [CreateURLOptions](./linking.md#createurloptions) | 额外的选项对象。默认值：`{}` |

  

辅助方法，用于在给定可选路径和一组查询参数的情况下，构建指向你应用的深链。默认创建带两个斜杠的 URI scheme。

该 scheme 必须在[app config](../config/app.md) 的 `expo.scheme` 或 `expo.{android,ios}.scheme` 下定义。定义在 `expo.{android,ios}.scheme` 下的平台专属 scheme 优先于定义在 `expo.scheme` 下的通用 scheme。

#### 示例

-   开发与生产构建：`<scheme>://path` —— 如果提供了可选的 `scheme` 属性则使用它，否则使用你的 app config 中定义的第一个 scheme
-   Web（开发）：`https://localhost:19006/path`
-   Web（生产）：`https://myapp.com/path`
-   Expo Go（开发）：`exp://128.0.0.1:8081/--/path`

此方法在 Expo Go 中对已发布更新的行为未定义，不应依赖。在这种情况下，所创建的 URL 在应用生命周期内既不稳定也不可预测。如果需要稳定的 URL（例如在授权回调中），应使用你的应用的构建（或开发构建），并提供 scheme。

返回：`string`

一个 URL 字符串，携带给定的深链信息并指向你的应用。

### `Linking.getInitialURL()`

支持的平台：Android、iOS、tvOS、Web。

如果应用是由链接启动的，则获取用于启动该应用的 URL。

返回：`Promise<string | null>`

启动你应用的 URL 字符串，或 `null`。

### `Linking.getLinkingURL()`

支持的平台：Android、iOS、tvOS、Web。

如果应用是由链接启动的，则获取用于启动该应用的 URL。

返回：`string | null`

启动你应用的 URL 字符串，或 `null`。

### `Linking.hasConstantsManifest()`

支持的平台：Android、iOS、tvOS、Web。

确保用户在现有 React Native 项目中已链接 expo-constants manifest。

返回：`boolean`

### `Linking.hasCustomScheme()`

支持的平台：Android、iOS、tvOS、Web。

返回：`boolean`

### `Linking.openSettings()`

支持的平台：Android、iOS、tvOS、Web。

打开操作系统的设置应用，并展示该应用的自定义设置（如果存在）。

返回：`Promise<void>`

### `Linking.openURL(url)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `url` | `string` | 交由操作系统打开的 URL。例如：`tel:5555555`、`exp://`。 |

  

尝试用已安装的应用打开给定的 URL。更多信息请参阅 [Linking 指南](https://docs.expo.dev/linking/overview.md)。

返回：`Promise<true>`

一个 `Promise`，如果链接由操作系统自动打开，或用户确认了打开链接的提示，则以 `true` 兑现。如果没有为应用注册该 URL 的处理程序，或用户取消了对话框，`Promise` 会被拒绝。

### `Linking.parse(url)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `url` | `string` | 指向当前正在运行的体验的 URL（例如 `Linking.createURL()` 的输出）。 |

  

辅助方法，用于从 URL 中解析出深链信息。

返回：`ParsedURL`

一个 `ParsedURL` 对象。

### `Linking.parseInitialURLAsync()`

支持的平台：Android、iOS、tvOS、Web。

辅助方法，它在 `Linking.parse()` 中封装了 React Native 的 `Linking.getInitialURL()`。它会从最初用于打开该体验的 URL 中解析出深链信息。如果没有链接打开过该应用，所有字段都会是 `null`。

> 在 Web 上它解析当前窗口的 URL。

返回：`Promise<ParsedURL>`

一个 promise，它会解析为 `ParsedURL` 对象。

### `Linking.resolveScheme(options)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `options` | `{ isSilent: boolean, scheme: string }` |

  

返回：`string`

### `Linking.sendIntent(action, extras)`

支持的平台：Android。

| Parameter | Type |
| --- | --- |
| `action` | `string` |
| `extras`(optional) | [SendIntentExtras[]](https://docs.expo.dev/versions/latest/sdk/linking.md#sendintentextras) |

  

启动带 extras 的 Android intent。

> 请改用 [`expo-intent-launcher`](./intent-launcher.md)。`sendIntent` 仅为了与 React Native 的 Linking API 保持 API 兼容才保留在 `Linking` 中。

返回：`Promise<void>`

### `Linking.unwrapDevLaunchURL(url)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `url` | `string` | 应用收到的 URL，例如来自 `Linking.getInitialURL()` 的 URL。 |

  

把启动 URL 解析为应用应当处理的 URL。

Expo Go 和开发构建接受[启动器命令](https://docs.expo.dev/develop/development-builds/development-workflows.md#deep-linking-to-an-updates-url)，形式是任意 URL 上的保留查询参数 `__expo_*`，或通过带有 `url` 参数的旧式 `expo-development-client` host。此函数返回 `__expo_url`（或旧式的 `url`）所指定的目标 URL，或返回去掉保留参数后的给定 URL。如果 URL 无效或不携带启动器命令，函数会原样返回它。

返回：`string`

应用应当处理的 URL；对于没有目标的旧式启动 URL，则返回空字符串。

示例

```ts
unwrapDevLaunchURL('myapp://expo-development-client/?url=http%3A%2F%2F10.0.0.5%3A8081%2F--%2Fprofile');
// 'http://10.0.0.5:8081/--/profile'
unwrapDevLaunchURL('myapp://login?__expo_disable_fab=1');
// 'myapp://login'
```

## 事件订阅

### `Linking.addEventListener(type, handler)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `type` | `'url'` | 唯一有效的类型是 `'url'`。 |
| `handler` | [URLListener](./linking.md#urllistenerevent) | 一个 [`URLListener`](./linking.md#urllistenerevent) 函数，接收类型为 [`EventType`](./linking.md#eventtype) 的 `event` 对象。 |

  

通过监听 `url` 事件类型并提供 handler，为 `Linking` 的变化添加处理程序。建议改用 [`useLinkingURL()`](./linking.md#uselinkingurl) hook。

返回：`EmitterSubscription`

一个 EmitterSubscription，带有 EventSubscription 的 remove 方法

> **参见：** [React Native 关于 Linking 的文档](https://reactnative.dev/docs/linking#addeventlistener)。

## 类型

### `CreateURLOptions`

支持的平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| isTripleSlashed(optional) | `boolean` | URI 应当是三斜杠的 `scheme:///path` 还是双斜杠的 `scheme://path`。 |
| queryParams(optional) | [QueryParams](./linking.md#queryparams) | 一个参数对象，会被转换为查询字符串。 |
| scheme(optional) | `string` | 必须构建进原生应用的 URI 协议 `<scheme>://`。 |

### `EventType`

支持的平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| nativeEvent(optional) | [MessageEvent](https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent) | - |
| url | `string` | - |

### `NativeURLListener(nativeEvent)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `nativeEvent` | [MessageEvent](https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent) |

返回：

`void`

### `ParsedURL`

支持的平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| hostname | `string \| null` | - |
| path | `string \| null` | URL 指定的、进入应用内部的路径。 |
| queryParams | [QueryParams](./linking.md#queryparams) \| null | 由用于打开应用的 URL 的查询字符串所指定的一组查询参数。 |
| scheme | `string \| null` | - |

### `QueryParams`

支持的平台：Android、iOS、tvOS、Web。

类型：`Record<string, undefined | string | string[]>`

### `SendIntentExtras`

支持的平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| key | `string` | - |
| value | `string \| number \| boolean` | - |

### `URLListener(event)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `event` | `EventType` |

返回：

`void`
