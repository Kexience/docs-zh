---
source_url: https://docs.expo.dev/versions/latest/sdk/manifests
source_hash: sha256:662277be9473ca1f3147c4cf3f571f722299d3467a990503ad004d941587c0da
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Manifests

一个提供 Expo Manifest 类型的库。

Android、iOS、tvOS，已包含在 Expo Go 中

推荐版本：~58.0.1

`expo-manifests` 提供 Expo manifest 的 TypeScript 类型。manifest 是一个描述更新的 JSON 对象。更新是你的应用 JavaScript bundle 和资源的一个版本。

该库包含两类 manifest 的类型：

-   `ExpoUpdatesManifest` 描述你的应用从更新服务器加载的更新。这类 manifest 遵循 [Expo Updates 协议](https://docs.expo.dev/technical-specs/expo-updates-1.md#manifest-body)。它包含更新 ID、运行时版本、资源，以及 `extra.expoClient` 中的[应用配置](../../../workflow/configuration.md)。
-   `EmbeddedManifest` 描述构建时嵌入到应用二进制文件中的更新。

`expo-updates` 和 `expo-constants` 使用这些类型。例如，[`Updates.manifest`](./updates.md#updatesmanifest) 包含正在运行的更新的 manifest。当你的代码需要读取 manifest 的字段时，使用这些类型。要读取应用配置，请改用 [`Constants.expoConfig`](./constants.md#nativeconstants)。

## 安装

```sh
# npm
npx expo install expo-manifests

# yarn
yarn expo install expo-manifests

# pnpm
pnpm expo install expo-manifests

# bun
bun expo install expo-manifests
```

如果你要在[现有 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## API

```js
import * as Manifests from 'expo-manifests';
```

## 类型

> **已废弃：** 已重命名为 `EmbeddedManifest`，将在若干版本后移除。

### `BareManifest`

支持的平台：Android、iOS、tvOS。

类型：[EmbeddedManifest](./manifests.md#embeddedmanifest)

### `ClientScopingConfig`

支持的平台：Android、iOS、tvOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| scopeKey(optional) | `string` | 一个不透明的唯一字符串，用于把客户端数据限定到本项目。当项目在账户之间转移或重命名时，该值不会改变。 |

### `EASConfig`

支持的平台：Android、iOS、tvOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| projectId(optional) | `string` | 若项目使用 Expo 服务，则为其 ID。UUID。当项目在账户之间转移或重命名时，该值不会改变。 |

### `EmbeddedManifest`

支持的平台：Android、iOS、tvOS。

内嵌的 manifest。

在构建期间由 **createManifest.js** 构建步骤脚本生成。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| assets | `any[]` | - |
| commitTime | `number` | - |
| id | `string` | - |

### `ExpoClientConfig`

支持的平台：Android、iOS、tvOS。

类型：[ExpoConfig](https://github.com/expo/expo/blob/main/packages/%40expo/config-types/src/ExpoConfig.ts) 扩展了：

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| hostUri(optional) | `string` | 仅在使用 `@expo/cli` 进行开发期间存在。 |

### `ExpoGoConfig`

支持的平台：Android、iOS、tvOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| debuggerHost(optional) | `string` | - |
| developer(optional) | `Record<string, any> & { tool: string }` | - |
| mainModuleName(optional) | `string` | - |
| packagerOpts(optional) | [ExpoGoPackagerOpts](./manifests.md#expogopackageropts) | - |

### `ExpoGoPackagerOpts`

支持的平台：Android、iOS、tvOS。

类型：`Record<string, any>` 扩展了：

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| dev(optional) | `boolean` | - |
| hostType(optional) | `string` | - |
| lanType(optional) | `string` | - |
| minify(optional) | `boolean` | - |
| strict(optional) | `boolean` | - |
| urlRandomness(optional) | `string` | - |
| urlType(optional) | `string` | - |

### `ExpoUpdatesManifest`

支持的平台：Android、iOS、tvOS。

一个 `expo-updates` manifest。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| assets | [ManifestAsset[]](https://docs.expo.dev/versions/latest/sdk/manifests.md#manifestasset) | - |
| createdAt | `string` | - |
| extra(optional) | [ManifestExtra](./manifests.md#manifestextra) | - |
| id | `string` | - |
| launchAsset | [ManifestAsset](./manifests.md#manifestasset) | - |
| metadata | `object` | - |
| runtimeVersion | `string` | - |

### `ManifestAsset`

支持的平台：Android、iOS、tvOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| url | `string` | - |

### `ManifestExtra`

支持的平台：Android、iOS、tvOS。

类型：[ClientScopingConfig](./manifests.md#clientscopingconfig) 扩展了：

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| eas(optional) | [EASConfig](./manifests.md#easconfig) | - |
| expoClient(optional) | [ExpoClientConfig](./manifests.md#expoclientconfig) | - |
| expoGo(optional) | [ExpoGoConfig](./manifests.md#expogoconfig) | - |

> **已废弃：** 已重命名为 `ExpoUpdatesManifest`，将在若干版本后移除。

### `NewManifest`

支持的平台：Android、iOS、tvOS。

类型：[ExpoUpdatesManifest](./manifests.md#expoupdatesmanifest)
