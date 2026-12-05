---
source_url: https://docs.expo.dev/versions/latest/sdk/asset
source_hash: sha256:1627da87da99243d355a9490046d4518851189a660517829fb03ac1536d7ad90
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Asset

一个通用库，可用于下载资源并在其他库中使用这些资源。

Android、iOS、tvOS、Web，已包含在 Expo Go 中

推荐版本：~58.0.21

`expo-asset` 提供了访问 Expo 资源系统的接口。资源（asset）是指与应用源代码放在一起、应用在运行时需要用到的任何文件，例如图片、字体和声音。Expo 的资源系统与 React Native 的资源系统相集成，因此你可以用 `require('path/to/file')` 来引用文件。例如，在 React Native 中为 `Image` 组件引用静态图片文件时就是这样做的。更多信息参见 React Native 的[静态图片资源文档](https://reactnative.dev/docs/images#static-image-resources)。这种引用静态图片资源的方式在 Expo 中开箱即用。

## 安装

```sh
# npm
npx expo install expo-asset

# yarn
yarn expo install expo-asset

# pnpm
pnpm expo install expo-asset

# bun
bun expo install expo-asset
```

如果你是在[已有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保先在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 在应用配置中配置

如果你的项目使用了 config plugin（[连续原生生成（CNG）](../../../workflow/continuous-native-generation.md)），可以通过 `expo-asset` 内置的 [config plugin](https://docs.expo.dev/config-plugins/introduction.md) 来配置它。该 plugin 允许你配置各种无法在运行时设置、且需要构建新的应用二进制才能生效的属性。如果你的应用**不**使用 CNG，则需要手动配置该库。

### 带 config plugin 的 app.json 示例

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-asset",
        {
          "assets": ["path/to/file.png", "path/to/directory"]
        }
      ]
    ]
  }
}
```

### 可配置属性

| 名称 | 默认值 | 说明 |
| --- | --- | --- |
| `assets` | `[]` | 要链接到原生工程的资源文件或目录组成的数组。路径应相对于项目根目录，这样无论是直接指定文件还是指定目录，其中的文件名都会成为资源名。支持的文件类型：图片：`.png`、`.jpg`、`.gif`。媒体：`.mp4`、`.mp3`、`.lottie`、`.riv`。SQLite 数据库文件：`.db`。3D 模型：`.glb`。注意：要导入已有的数据库文件（.db），参见 SQLite API 参考中的说明。对于其他文件类型（如 .lottie 或 .riv），参见如何向 metro config 中的 assetExts 添加文件扩展名。 |

### 用法

在[在构建时加载资源](https://docs.expo.dev/develop/user-interface/assets.md#load-an-asset-at-build-time-with-expo-asset-config-plugin)中了解如何使用 `expo-asset` config plugin 把资源文件嵌入你的项目。

## API

```js
import { Asset } from 'expo-asset';
```

## Hooks

### `useAssets(moduleIds)`

支持的平台：Android、iOS、tvOS、Web。

| 参数 | 类型 |
| --- | --- |
| `moduleIds` | `number \| number[]` |

  

在本地下载并存储一个或多个资源。资源加载完成后，该 hook 返回资源实例列表。如果加载资源时出错，则返回一个错误。

> 注意，当你动态更改资源列表时，资源不会"重新加载"。

返回：`[Asset[] | undefined, Error | undefined]`

返回一个数组，其中包含：

-   第一个位置是所有已加载资源的列表。如果尚未加载，该值为 `undefined`。
-   第二个位置是加载资源时遇到的错误。如果没有错误，该值为 `undefined`。

示例

```tsx
const [assets, error] = useAssets([require('path/to/asset.jpg'), require('path/to/other.png')]);

return assets ? <Image source={assets[0]} /> : null;
```

## 类

### `Asset`

支持的平台：Android、iOS、tvOS、Web。

`Asset` 类表示应用中的一个资源。它提供有关该资源的元数据（例如名称和类型），并提供加载资源数据的能力。

Asset 属性

### `downloaded`

支持的平台：Android、iOS、tvOS、Web。

类型：`boolean` • 默认：`false`

该资源是否已通过调用 [`downloadAsync()`](./asset.md#downloadasync) 完成下载。

### `hash`

支持的平台：Android、iOS、tvOS、Web。

只读 • 字面量类型：`union` • 默认：`null`

该资源数据的 MD5 哈希。

可接受的值为：`string` | `null`

### `height`

支持的平台：Android、iOS、tvOS、Web。

字面量类型：`union` • 默认：`null`

如果该资源是图片，则为图片数据的高度除以缩放比例。缩放比例是文件名中 `@` 之后的数字，如果不存在则为 `1`。

可接受的值为：`number` | `null`

### `localUri`

支持的平台：Android、iOS、tvOS、Web。

字面量类型：`union` • 默认：`null`

如果该资源已下载（通过调用 [`downloadAsync()`](./asset.md#downloadasync)），则为指向设备上包含该资源数据的本地文件的 `file://` URI。

可接受的值为：`string` | `null`

### `name`

支持的平台：Android、iOS、tvOS、Web。

类型：`string`

资源文件的名称，不含扩展名。也不含文件名中 `@` 及其之后的部分（用于为图片指定缩放比例）。

### `type`

支持的平台：Android、iOS、tvOS、Web。

只读 • 类型：`string`

资源文件名的扩展名。

### `uri`

支持的平台：Android、iOS、tvOS、Web。

只读 • 类型：`string`

指向该资源数据在远程服务器上位置的 URI。运行应用的已发布版本时，这指向 Expo 存储你资源的资源服务器上的位置。开发期间通过 Expo CLI 运行应用时，该 URI 指向你电脑上运行的 Expo CLI 服务器，资源直接从你的电脑提供。如果你没有使用 Classic Updates（旧版），应忽略该字段，因为我们会确保在运行应用逻辑之前资源已经位于设备上。

### `width`

支持的平台：Android、iOS、tvOS、Web。

字面量类型：`union` • 默认：`null`

如果该资源是图片，则为图片数据的宽度除以缩放比例。缩放比例是文件名中 `@` 之后的数字，如果不存在则为 `1`。

可接受的值为：`number` | `null`

Asset 方法

### `downloadAsync()`

支持的平台：Android、iOS、tvOS、Web。

将资源数据下载到设备缓存目录中的本地文件。一旦返回的 promise 无错误地完成，该资源的 [`localUri`](./asset.md#localuri) 字段就指向包含该资源数据的本地文件。仅当此前下载产生的本地文件不是最新版本时，该资源才会被下载。promise 被 resolve 时会返回下载好的 `Asset`。

> **注意：** 无法保证通过 `downloadAsync` 下载的文件在应用会话之间保留。`downloadAsync` 把文件存储在缓存目录中，因此由操作系统自行决定何时清理该文件夹，或由用户在手动清除缓存目录时清理。下载的资源以 `ExponentAsset-{cacheFileId}.{extension}` 的形式存储在缓存目录中。要手动清除缓存的资源，可以使用 [`expo-file-system`](./filesystem.md) 删除缓存目录：`Paths.cache.delete()`，或使用旧版 API `deleteAsync(cacheDirectory)`。

返回：`Promise<Asset>`

返回一个 Promise，它完成时会给出 `Asset` 实例。

### `fromMetadata(meta)`

支持的平台：Android、iOS、tvOS、Web。

| 参数 | 类型 |
| --- | --- |
| `meta` | `AssetMetadata` |

  

返回：`Asset`

### `fromModule(assetModule)`

支持的平台：Android、iOS、tvOS、Web。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `assetModule` | string \| number \| [VirtualAssetModule](./asset.md#virtualassetmodule) | 该资源的 `require('path/to/file')` 值，或外部网络 URL |

  

给定资源的 module 或 URL，返回表示该资源的 [`Asset`](./asset.md#asset) 实例。

返回：`Asset`

该资源的 [`Asset`](./asset.md#asset) 实例。

### `fromURI(uri)`

支持的平台：Android、iOS、tvOS、Web。

| 参数 | 类型 |
| --- | --- |
| `uri` | `string` |

  

返回：`Asset`

### `loadAsync(moduleId)`

支持的平台：Android、iOS、tvOS、Web。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `moduleId` | `string \| number \| string[] \| number[]` | 由 `require('path/to/file')` 或外部网络 URL 组成的数组。也可以是不带数组的单个 module 或 URL。 |

  

为方便起见，对 `Asset.fromModule(module).downloadAsync` 的封装辅助方法。

返回：`Promise<Asset[]>`

返回一个 Promise，当资源被保存到磁盘后，它会给出由 `Asset` 组成的数组。

示例

```ts
const [{ localUri }] = await Asset.loadAsync(require('./assets/snack-icon.png'));
```

## 接口

### `VirtualAssetModule`

支持的平台：Android、iOS、tvOS、Web。

在 web 和服务器环境中，当 Metro 能读取图片尺寸时，图片的 `require('path/to/file')` 值。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| height | `number` | - |
| uri | `string` | - |
| width | `number` | - |

## 类型

### `AssetDescriptor`

支持的平台：Android、iOS、tvOS、Web。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| hash(optional) | `string \| null` | - |
| height(optional) | `number \| null` | - |
| name | `string` | - |
| type | `string` | - |
| uri | `string` | - |
| width(optional) | `number \| null` | - |

### `AssetMetadata`

支持的平台：Android、iOS、tvOS、Web。

类型：[Pick](https://www.typescriptlang.org/docs/handbook/utility-types.html#picktype-keys)<[PackagerAsset](https://github.com/facebook/react-native/blob/main/packages/assets/registry.js), 'httpServerLocation' | 'name' | 'hash' | 'type' | 'scales' | 'width' | 'height'\>，并扩展出：

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| fileHashes(optional) | `string[]` | - |
| fileUris(optional) | `string[]` | - |
| uri(optional) | `string` | - |
