---
source_url: https://docs.expo.dev/versions/latest/sdk/media-library-legacy
source_hash: sha256:a310d0c0e9b7822311984d04466af21096b51e0e98cdef17c41e0082299b7126
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo MediaLibrary（legacy）

一个提供访问设备媒体库能力的库。

Android、iOS、tvOS，已包含在 Expo Go 中

推荐版本：~58.0.14

> MediaLibrary API 的 legacy 版本包含在 `expo-media-library` 库中。它可以与从根导入暴露的、基于类的 `expo-media-library` API 一起使用。要使用 legacy API，请从 `expo-media-library/legacy` 导入它。

`expo-media-library` 提供对用户媒体库的访问，让用户可以在你的应用中访问已有的图片和视频，也能保存新的图片和视频。你还可以订阅用户媒体库发生的任何更新。

> Android 只向需要广泛访问照片的应用开放对媒体库的完整访问（这正是本包的目的）。参见 [Google Play 照片和视频权限政策详情](https://support.google.com/googleplay/android-developer/answer/14115180)。

## 安装

```sh
# npm
npx expo install expo-media-library

# yarn
yarn expo install expo-media-library

# pnpm
pnpm expo install expo-media-library

# bun
bun expo install expo-media-library
```

如果你要在[现有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 在应用配置中配置

如果你的项目使用 config plugin（[持续原生生成（CNG）](../../../workflow/continuous-native-generation.md)），就可以通过 `expo-media-library` 内置的 [config plugin](https://docs.expo.dev/config-plugins/introduction.md) 来配置它。该插件允许你配置各种无法在运行时设置、需要重新构建应用二进制才能生效的属性。如果你的应用**不**使用 CNG，则需要手动配置这个库。

### 带 config plugin 的 app.json 示例

```json
{
  "expo": {
    "plugins": [
      [
        "expo-media-library",
        {
          "photosPermission": "Allow $(PRODUCT_NAME) to access your photos.",
          "savePhotosPermission": "Allow $(PRODUCT_NAME) to save photos.",
          "isAccessMediaLocationEnabled": true,
          "granularPermissions": ["audio", "photo"]
        }
      ]
    ]
  }
}
```

### 可配置属性

| Name | Default | Description |
| --- | --- | --- |
| `photosPermission` | `"Allow $(PRODUCT_NAME) to access your photos."` | 仅适用于：iOS。在 **Info.plist** 中设置 iOS 的 `NSPhotoLibraryUsageDescription` 权限提示信息。 |
| `savePhotosPermission` | `"Allow $(PRODUCT_NAME) to save photos."` | 仅适用于：iOS。在 **Info.plist** 中设置 iOS 的 `NSPhotoLibraryAddUsageDescription` 权限提示信息。 |
| `preventAutomaticLimitedAccessAlert` | `false` | 仅适用于：iOS。防止在用户对照片库只有受限访问权限时显示自动的受限访问提示。适用于只想访问受限照片库、不希望 iOS 强制显示该提示的应用。 |
| `isAccessMediaLocationEnabled` | `false` | 仅适用于：Android。设置是否在 Android 上请求 `ACCESS_MEDIA_LOCATION` 权限。 |
| `granularPermissions` | `["photo", "video", "audio"]` | 仅适用于：Android。设置要包含哪些 [`GranularPermission`](./media-library-legacy.md#granularpermission) 值，从而决定哪些媒体权限（`READ_MEDIA_IMAGES`、`READ_MEDIA_VIDEO`、`READ_MEDIA_AUDIO`）会被添加到 Android 清单中。与运行时 API 的行为一致。 |

#### 你是在现有的 React Native 应用中使用这个库吗？

如果你没有使用持续原生生成（[CNG](../../../workflow/continuous-native-generation.md)），或者你在手动使用原生 **android** 和 **ios** 项目，那么你需要把以下权限和配置添加到原生项目中：

**Android**

-   要访问资源位置（纬度和经度 EXIF 标签），请把 `ACCESS_MEDIA_LOCATION` 权限添加到项目的 **android/app/src/main/AndroidManifest.xml** 中：
    
    ```xml
    <uses-permission android:name="android.permission.ACCESS_MEDIA_LOCATION" />
    ```
    
-   [分区存储（Scoped storage）](https://developer.android.com/training/data-storage#scoped-storage)从 Android 10 开始可用。要在 Android 10 上[让应用退出分区存储](https://developer.android.com/training/data-storage/use-cases#opt-out-in-production-app)，请把以下配置添加到 **android/app/src/main/AndroidManifest.xml** 中：
    
    ```xml
    <manifest ... >
      <application android:requestLegacyExternalStorage="true" ...>
    </manifest>
    ```
    
    当你的应用以 Android 11（API 级别 30）或更高版本为目标时，Android 11 及更高版本会忽略 `requestLegacyExternalStorage`。
    

**iOS**

-   把 `NSPhotoLibraryUsageDescription` 和 `NSPhotoLibraryAddUsageDescription` 键添加到项目的 **ios/[app]/Info.plist** 中：
    
    ```xml
    <key>NSPhotoLibraryUsageDescription</key>
    <string>Give $(PRODUCT_NAME) permission to access your photos</string>
    <key>NSPhotoLibraryAddUsageDescription</key>
    <string>Give $(PRODUCT_NAME) permission to save photos</string>
    ```
    

## 用法

```jsx Fetching albums and displaying assets
import { useState, useEffect } from 'react';
import { Button, Text, ScrollView, StyleSheet, Image, View, Platform } from 'react-native';
import * as MediaLibrary from 'expo-media-library/legacy';

export default function App() {
  const [albums, setAlbums] = useState(null);
  const [permissionResponse, requestPermission] = MediaLibrary.usePermissions();

  async function getAlbums() {
    if (permissionResponse.status !== 'granted') {
      await requestPermission();
    }
    const fetchedAlbums = await MediaLibrary.getAlbumsAsync({
      includeSmartAlbums: true,
    });
    setAlbums(fetchedAlbums);
  }

  return (
    <View style={styles.container}>
      <Button onPress={getAlbums} title="Get albums" />
      <ScrollView>
        {albums && albums.map((album) => <AlbumEntry album={album} />)}
      </ScrollView>
    </View>
  );
}

function AlbumEntry({ album }) {
  const [assets, setAssets] = useState([]);

  useEffect(() => {
    async function getAlbumAssets() {
      const albumAssets = await MediaLibrary.getAssetsAsync({ album });
      setAssets(albumAssets.assets);
    }
    getAlbumAssets();
  }, [album]);

  return (
    <View key={album.id} style={styles.albumContainer}>
      <Text>
        {album.title} - {album.assetCount ?? 'no'} assets
      </Text>
      <View style={styles.albumAssetsContainer}>
        {assets && assets.map((asset) => (
          <Image source={{ uri: asset.uri }} width={50} height={50} />
        ))}
      </View>
    </View>
  );
}

const styles = StyleSheet.create({ ... });
```

## 已知限制

### 空相册

由于 Android 的系统限制，无法创建空相册。你必须传入一个要添加到相册的现有资源，或传入一个本地资源的 URI，用它在该相册内创建一个新资源。

### 在相册之间移动资源

Android 11 引入了权限变更，使得在相册之间移动资源的操作每次都需要用户确认。因此，在创建新资源时，建议不要先创建资源再把它移到相册，而是把 `album` 参数传给 [`createAssetAsync`](./media-library-legacy.md#medialibrarycreateassetasynclocaluri-album) 方法，它会自动把资源添加到相册，无需用户确认。

### 图片方向错误

在 Android 上，当使用 `getAssetsAsync` 而没有设置 `resolveWithFullInfo: true` 时，图片方向可能不正确，因为只有启用该选项时才会读取 EXIF 数据（其中包含方向信息）。

### `resolveWithFullInfo` 的性能影响

在 Android 上，在 `getAssetsAsync` 中启用 `resolveWithFullInfo: true` 会显著增加请求时间（约 5 倍），因为该库会为每张图片获取 EXIF 和位置数据。该库只为图片资源解析位置和 EXIF 数据。iOS 会在批量结果中包含所有资源类型的 GPS 位置，因此这个选项不起作用。

## API

```js
import * as MediaLibrary from 'expo-media-library/legacy';
```

## 组件

### `getAlbumsAsync`

支持平台：Android、iOS、tvOS。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[AlbumsOptions](./media-library-legacy.md#albumsoptions)\>

查询媒体库中用户创建的相册。

## 常量

### `MediaLibrary.MediaType`

支持平台：Android、iOS、tvOS。

类型：[MediaTypeObject](./media-library-legacy.md#mediatypeobject)

可能的媒体类型。

### `MediaLibrary.SortBy`

支持平台：Android、iOS、tvOS。

类型：[SortByObject](./media-library-legacy.md#sortbyobject)

可用于对 `getAssetsAsync` 结果排序的受支持键。

## Hooks

### `usePermissions(options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `options`(optional) | PermissionHookOptions<{ granularPermissions: [GranularPermission[]](https://docs.expo.dev/versions/latest/sdk/media-library-legacy.md#granularpermission), writeOnly: boolean }\> |

  

检查或请求访问媒体库的权限。它同时使用 `requestPermissionsAsync` 和 `getPermissionsAsync` 来与权限系统交互。

返回：`[PermissionResponse | null, RequestPermissionMethod<PermissionResponse>, GetPermissionMethod<PermissionResponse>]`

示例

```ts
const [permissionResponse, requestPermission] = MediaLibrary.usePermissions();
```

## 方法

### `MediaLibrary.addAssetsToAlbumAsync(assets, album, copy)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `assets` | [AssetRef](./media-library.md#asset) \| [AssetRef[]](https://docs.expo.dev/versions/latest/sdk/media-library.md#asset) | 一个由 [Asset](./media-library-legacy.md#asset) 或其 ID 组成的数组。 |
| `album` | [AlbumRef](./media-library.md#album) | 一个 [Album](./media-library-legacy.md#album) 或其 ID。 |
| `copy`(optional) | `boolean` | **仅 Android。** 是把资源复制到新相册而不是移动到新相册。默认为 `true`。默认值：`true` |

  

把一组资源添加到相册中。

在 Android 上，默认会把资源从当前相册复制到指定的相册，不过也可以通过把 `copyAssets` 参数传为 `false` 来移动它们。如果采用复制，请留意 `getAssetsAsync` 会返回重复的资源。

返回：`Promise<boolean>`

返回一个 Promise，如果资源成功添加到相册则解析为 `true`。

### `MediaLibrary.albumNeedsMigrationAsync(album)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `album` | [AlbumRef](./media-library.md#album) | 一个 [Album](./media-library-legacy.md#album) 或其 ID。 |

  

检查相册是否应迁移到其他位置。换言之，它检查应用是否有对该相册文件夹的写入权限。如果没有，它返回 `true`，否则返回 `false`。

> 注意：对于 **R 以下的 Android**、**Web** 或 **iOS**，此函数始终返回 `false`。

返回：`Promise<boolean>`

返回一个 Promise，如果相册应迁移则解析为 `true`。

### `MediaLibrary.createAlbumAsync(albumName, asset, copyAsset, initialAssetLocalUri)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `albumName` | `string` | 要创建的相册名。 |
| `asset`(optional) | [AssetRef](./media-library.md#asset) | 一个 [Asset](./media-library-legacy.md#asset) 或其 ID。在 Android 上，你需要提供资源或 localUri 之一。 |
| `copyAsset`(optional) | `boolean` | **仅 Android。** 是把资源复制到新相册而不是移动到新相册。如果没有提供 `asset`，此参数会被忽略。默认为 `true`。默认值：`true` |
| `initialAssetLocalUri`(optional) | `string` | 本地媒体文件的 URI，将用于在相册内创建初始资源。它必须包含扩展名。在 Android 上它必须是本地路径，因此必须以 `file:///` 开头。如果提供了 `asset`，此参数会被忽略。 |

  

用给定的名称和初始资源创建相册。在 Android 上必须提供 asset 参数，因为该平台无法创建空相册。在 Android 上，默认会把给定的资源从当前相册复制到新相册，不过也可以通过把 `copyAsset` 参数传为 `false` 来移动它。如果采用复制，请留意 `getAssetsAsync` 会返回重复的资源。

> 在 Android 上无法创建空相册。你必须提供一个要复制或移动进相册的现有资源，或提供一个本地文件的 URI，它将用于为该相册创建初始资源。

返回：`Promise<Album>`

新建的 [`Album`](./media-library-legacy.md#album)。

### `MediaLibrary.createAssetAsync(localUri, album)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `localUri` | `string` | 图片或视频文件的 URI。它必须包含扩展名。在 Android 上它必须是本地路径，因此必须以 `file:///` 开头 |
| `album`(optional) | [AlbumRef](./media-library.md#album) | 一个 [Album](./media-library-legacy.md#album) 或其 ID。如果提供，资源会在创建后被添加到该相册，否则会被添加到该媒体类型的默认相册。相册必须已存在。 |

  

从现有文件创建资源。最常见的用法是保存用 [Camera](./camera.md) 拍摄的照片。此方法需要 `CAMERA_ROLL` 权限。

返回：`Promise<Asset>`

一个 Promise，解析为表示 [`Asset`](./media-library-legacy.md#asset) 的对象。

示例

```js
const { uri } = await Camera.takePictureAsync();
const asset = await MediaLibrary.createAssetAsync(uri);
```

### `MediaLibrary.deleteAlbumsAsync(albums, assetRemove)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `albums` | [AlbumRef](./media-library.md#album) \| [AlbumRef[]](https://docs.expo.dev/versions/latest/sdk/media-library.md#album) | 一个由 [`Album`](./media-library-legacy.md#asset) 或其 ID 组成的数组。 |
| `assetRemove`(optional) | `boolean` | **仅 iOS。** 是否同时删除属于给定相册的资源。默认为 `false`。默认值：`false` |

  

从媒体库中删除给定的相册。在 Android 上，默认会从媒体库中删除属于给定相册的资源。在 iOS 上它不会删除这些资源，不过可以通过把 `deleteAssets` 传为 `true` 来做到。

返回：`Promise<boolean>`

返回一个 Promise，如果相册成功从媒体库中删除则解析为 `true`。

### `MediaLibrary.deleteAssetsAsync(assets)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `assets` | [AssetRef](./media-library.md#asset) \| [AssetRef[]](https://docs.expo.dev/versions/latest/sdk/media-library.md#asset) | 一个由 [Asset](./media-library-legacy.md#asset) 或其 ID 组成的数组。 |

  

从媒体库中删除资源。在 iOS 上，它会从资源所属的所有相册中删除资源；而在 Android 上，它会保留资源的所有副本（相册与资源是严格关联的）。此外，iOS 上会弹出一个额外的对话框要求用户确认此操作。

返回：`Promise<boolean>`

返回一个 Promise，如果资源成功删除则解析为 `true`。

### `MediaLibrary.getAlbumAsync(title)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `title` | `string` | 要查找的相册名。 |

  

查询具有特定名称的相册。

返回：`Promise<Album>`

如果存在给定名称的相册，就返回表示该 [`Album`](./media-library-legacy.md#album) 的对象，否则返回 `null`。

### `MediaLibrary.getAssetContentUriAsync(asset)`

支持平台：Android。

| Parameter | Type | Description |
| --- | --- | --- |
| `asset` | [AssetRef](./media-library.md#asset) | 一个 [`Asset`](./media-library-legacy.md#asset) 或其 ID。 |

  

返回给定 legacy 资源的 `content://` URI。在迁移到新的基于类的 API 时请使用它——把返回的 URI 作为 ID 传给 `new Asset(id)`。

返回：`Promise<string>`

一个 Promise，解析为该资源的 `content://` URI 字符串。

### `MediaLibrary.getAssetInfoAsync(asset, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `asset` | [AssetRef](./media-library.md#asset) | 一个 [Asset](./media-library-legacy.md#asset) 或其 ID。 |
| `options`(optional) | [MediaLibraryAssetInfoQueryOptions](./media-library-legacy.md#medialibraryassetinfoqueryoptions) | - |

  

提供关于资源的更多信息，包括 GPS 位置、本地 URI 和 EXIF 元数据。在 Android 上，该库只为图片资源解析位置和 EXIF 数据。为获得更好的性能，建议使用 `asset.getLocation()` 或 `asset.getExif()` 这类单独的 getter 只获取你需要的数据。

返回：`Promise<AssetInfo>`

一个 [AssetInfo](./media-library-legacy.md#assetinfo) 对象，它是 `Asset` 扩展了额外字段后的结果。

### `MediaLibrary.getAssetsAsync(assetsOptions)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `assetsOptions`(optional) | [AssetsOptions](./media-library-legacy.md#assetsoptions) |

  

获取一页符合所给条件的资源。当 GPS 元数据可用时，返回的资源可能包含 `location` 字段。在 Android 上，传入 `resolveWithFullInfo: true` 才能解析位置和完整 EXIF 数据，且仅对图片资源有效。在 iOS 上，`getAssetsAsync` 默认对所有资源类型都包含位置。

> **注意：** 在 Android 上，`resolveWithFullInfo: true` 会显著增加请求时间（约 5 倍），因为该库会为每张图片获取 EXIF 和位置数据。

返回：`Promise<PagedInfo<Asset>>`

一个 Promise，解析为带有 [`Asset`](./media-library-legacy.md#asset) 数组的 [`PagedInfo`](./media-library-legacy.md#pagedinfo) 对象。

### `MediaLibrary.getMomentsAsync()`

支持平台：iOS。

获取时刻（moments）列表，它是一组在同一地点和时间附近拍摄的资源。

返回：`Promise<any>`

一个由[相册](./media-library-legacy.md#album)组成的数组，其类型为 `moment`。

### `MediaLibrary.getPermissionsAsync(writeOnly, granularPermissions)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `writeOnly`(optional) | `boolean` | 默认值：`false` |
| `granularPermissions`(optional) | [GranularPermission[]](https://docs.expo.dev/versions/latest/sdk/media-library-legacy.md#granularpermission) | 一组 [`GranularPermission`](./media-library-legacy.md#granularpermission) 值。此参数只在 Android 13 及更高版本上有效。默认情况下，`expo-media-library` 会请求所有可能的权限。 |

  

检查用户访问媒体库的权限。

返回：`Promise<PermissionResponse>`

一个 Promise，解析为 [`PermissionResponse`](./media-library-legacy.md#permissionresponse) 对象。

### `MediaLibrary.isAvailableAsync()`

支持平台：Android、iOS、tvOS。

返回当前设备上是否启用了 Media Library API。

返回：`Promise<boolean>`

一个 Promise，解析为一个 `boolean`，表示当前设备上 Media Library API 是否可用。

### `MediaLibrary.migrateAlbumIfNeededAsync(album)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `album` | [AlbumRef](./media-library.md#album) | 一个 [Album](./media-library-legacy.md#album) 或其 ID。 |

  

如有需要，在 **Android R 或更高版本** 上把相册内容移动到特殊的媒体目录。这些新位置符合 Android 的 `scoped storage` 要求——因此你的应用在将来不会失去对这些目录的写入权限。

在以下情况下此方法不做任何事：

-   应用运行在 **iOS**、**Web** 或 **R 以下的 Android** 上
-   应用对相册文件夹具有**写入权限**

只有当相册仅包含兼容的文件类型时才可能进行迁移。例如，影片和图片彼此兼容，但音乐和图片则不兼容。如果无法自动迁移，该函数会拒绝。这种情况下，你可以使用 `expo-file-system` 中的方法手动迁移所有文件。

#### 为什么需要迁移文件？

**Android R** 在存储系统上引入了很多变化。现在应用无法向根目录保存任何内容。唯一可用的位置来自 `MediaStore` API。很遗憾，媒体库把相册存储在文件夹中，由于这些变化，应用对这些文件夹不再有权限。不过，这并不意味着你需要迁移所有相册。如果你的应用不向相册添加资源，就不必迁移。一切都和以前一样正常工作。你可以在 [Android 文档](https://developer.android.com/about/versions/11/privacy/storage)中进一步了解分区存储。

返回：`Promise<void>`

一个解析为 `void` 的 Promise。

### `MediaLibrary.presentPermissionsPickerAsync(mediaTypes)`

支持平台：Android 14+、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `mediaTypes`(optional) | [MediaTypeFilter[]](https://docs.expo.dev/versions/latest/sdk/media-library-legacy.md#mediatypefilter) | 限制用户将要授予访问权限的媒体类型。默认会呈现一个同时显示照片和视频的列表。 |

  

允许用户更新你的应用有权访问的资源。只有当用户最初只允许对你的媒体库进行 `limited` 访问时才会显示系统模态框，否则此方法不执行任何操作。

返回：`Promise<void>`

一个 Promise，在方法不可用时拒绝，否则解析为 `void`。

> **注意：** 此方法不会告知你用户是否更改了你的应用可访问的资源。该信息只有 iOS 会暴露，要获取它，你需要用 [`addListener()`](./media-library-legacy.md#medialibraryaddlistenerlistener) 订阅用户媒体库的更新。如果 `hasIncrementalChanges` 为 `false`，说明用户更改了他们的权限。

### `MediaLibrary.removeAssetsFromAlbumAsync(assets, album)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `assets` | [AssetRef](./media-library.md#asset) \| [AssetRef[]](https://docs.expo.dev/versions/latest/sdk/media-library.md#asset) | 一个由 [Asset](./media-library-legacy.md#asset) 或其 ID 组成的数组。 |
| `album` | [AlbumRef](./media-library.md#album) | 一个 [Album](./media-library-legacy.md#album) 或其 ID。 |

  

从相册中移除给定的资源。

在 Android 上，如果相册内不再有资源，该相册会被自动删除。

返回：`Promise<boolean>`

返回一个 Promise，如果资源成功从相册中移除则解析为 `true`。

### `MediaLibrary.removeSubscription(subscription)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `subscription` | `EventSubscription` |

  

返回：`void`

### `MediaLibrary.requestPermissionsAsync(writeOnly, granularPermissions)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `writeOnly`(optional) | `boolean` | 默认值：`false` |
| `granularPermissions`(optional) | [GranularPermission[]](https://docs.expo.dev/versions/latest/sdk/media-library-legacy.md#granularpermission) | 一组 [`GranularPermission`](./media-library-legacy.md#granularpermission) 值。此参数只在 Android 13 及更高版本上有效。默认情况下，`expo-media-library` 会请求所有可能的权限。在配合自定义 config plugin 配置使用细粒度权限时，请确保插件中包含所有被请求的权限。 |

  

请求用户授予在你的应用中访问用户媒体库中媒体的权限。

返回：`Promise<PermissionResponse>`

一个 Promise，解析为 [`PermissionResponse`](./media-library-legacy.md#permissionresponse) 对象。

### `MediaLibrary.saveToLibraryAsync(localUri)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `localUri` | `string` | 图片或视频文件的 URI。它必须包含扩展名。在 Android 上它必须是本地路径，因此必须以 `file:///` 开头。 |

  

把位于给定 `localUri` 的文件保存到用户的媒体库。与 `createAssetAsync()` 不同，此方法不返回创建的资源。在 **iOS 11+** 上，可以不请求 `CAMERA_ROLL` 权限就使用此方法，但此时你的 `Info.plist` 中需要有 `NSPhotoLibraryAddUsageDescription` 键。

返回：`Promise<void>`

### `MediaLibrary.setAssetFavoriteAsync(asset, isFavorite)`

支持平台：iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `asset` | [AssetRef](./media-library.md#asset) | 一个 [Asset](./media-library-legacy.md#asset) 或其 ID。 |
| `isFavorite` | `boolean` | 是否应把该资源标记为收藏。 |

  

在 iOS 上，这会把该资源添加到系统「个人收藏」智能相册，或从中移除。

返回：`Promise<boolean>`

返回一个 Promise，如果操作成功则解析为 `true`。

## 事件订阅

### `MediaLibrary.addListener(listener)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `listener` | (event: [MediaLibraryAssetsChangeEvent](./media-library-legacy.md#medialibraryassetschangeevent)) => void | 当媒体库中插入或删除了任何资源时触发的回调。在 Android 上它会被传入一个空对象调用。在 iOS 上它会被传入 [`MediaLibraryAssetsChangeEvent`](./media-library-legacy.md#medialibraryassetschangeevent) 对象调用。此外，仅在 iOS 上，当用户通过 `presentPermissionsPickerAsync()` 更改对媒体库中单个资源的访问权限时，该订阅者也会被调用。 |

  

订阅用户媒体库的更新。

返回：`EventSubscription`

一个 [`Subscription`](./media-library-legacy.md#subscription) 对象，你可以在希望取消订阅该监听器时对它调用 `remove()`。

### `MediaLibrary.removeAllListeners()`

支持平台：Android、iOS、tvOS。

移除所有监听器。

返回：`void`

## 接口

### `Subscription`

支持平台：Android、iOS、tvOS。

一个订阅对象，可以方便地从事件发射器上移除事件监听器。

Subscription 方法

### `remove()`

支持平台：Android、iOS、tvOS。

移除创建该订阅时对应的事件监听器。调用此函数后，该监听器将不再收到来自事件发射器的任何事件。

返回：`void`

## 类型

### `Album`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| approximateLocation(optional) | [Location](./media-library.md#location) | 支持平台：iOS。仅适用于类型为 `'moment'` 的相册。时刻中所有资源的近似位置。 |
| assetCount | `number` | 相册中资源的估计数量。 |
| endTime | `number` | 支持平台：iOS。仅适用于类型为 `'moment'` 的相册。时刻中所有资源最晚的创建时间戳。 |
| id | `string` | 相册 ID。 |
| locationNames(optional) | `string[]` | 支持平台：iOS。仅适用于类型为 `'moment'` 的相册。时刻中按组划分的位置名称。 |
| startTime | `number` | 支持平台：iOS。仅适用于类型为 `'moment'` 的相册。时刻中所有资源最早的创建时间戳。 |
| title | `string` | 相册标题。 |
| type(optional) | [AlbumType](./media-library-legacy.md#albumtype) | 支持平台：iOS。资源相册的类型。 |

### `AlbumsOptions`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| includeSmartAlbums(optional) | `boolean` | - |

### `AlbumType`

支持平台：Android、iOS、tvOS。

字面量类型：`string`

可接受的值：`'album'` | `'moment'` | `'smartAlbum'`

### `Asset`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| albumId(optional) | `string` | 支持平台：Android。该资源所属的相册 ID。 |
| creationTime | `number` | 文件创建时间戳。 |
| duration | `number` | 视频或音频资源的时长，以秒为单位。 |
| filename | `string` | 资源的文件名。 |
| height | `number` | 图片或视频的高度。 |
| id | `string` | 表示资源的内部 ID。 |
| location(optional) | [Location](./media-library.md#location) | 可用的 GPS 位置。在 iOS 上，当资源有位置元数据时，`getAssetsAsync` 会为所有资源类型包含此字段。在 Android 上，只有传入 `resolveWithFullInfo: true` 时，`getAssetsAsync` 才会为图片资源包含此字段。 |
| mediaSubtypes(optional) | [MediaSubtype[]](https://docs.expo.dev/versions/latest/sdk/media-library-legacy.md#mediasubtype) | 支持平台：iOS。媒体子类型的数组。 |
| mediaType | [MediaTypeValue](./media-library-legacy.md#mediatypevalue) | 媒体类型。 |
| modificationTime | `number` | 最后修改时间戳。 |
| uri | `string` | 指向该资源的 URI。`ph://*`（iOS），`file://*`（Android） |
| width | `number` | 图片或视频的宽度。 |

### `AssetInfo`

支持平台：Android、iOS、tvOS。

类型：[Asset](./asset.md#asset) 扩展自：

| Property | Type | Description |
| --- | --- | --- |
| exif(optional) | `object` | 与图片关联的 EXIF 元数据。 |
| isFavorite(optional) | `boolean` | 支持平台：iOS。该资源是否被标记为收藏。 |
| isNetworkAsset(optional) | `boolean` | 支持平台：iOS。只有当标志 `shouldDownloadFromNetwork` 设为 `false` 时才有此字段。该资源是否存储在网络上（iOS 上的 iCloud）。 |
| localUri(optional) | `string` | 该资源的本地 URI。 |
| location(optional) | [Location](./media-library.md#location) | 可用的 GPS 位置。 |
| orientation(optional) | `number` | 支持平台：iOS。图片的显示方向。方向只对 `mediaType` 为 `MediaType.photo` 的资源可用。值的范围是 1 到 8，详情参见 [EXIF 方向规范](http://sylvana.net/jpegcrop/exif_orientation.html)。 |
| pairedVideoAsset(optional) | [Asset](./asset.md#asset) \| null | 支持平台：iOS。包含与图片文件配对的视频信息。当 `mediaType` 为 `"photo"` 且 `mediaSubtypes` 包含 `"livePhoto"` 时才有此字段。 |

### `AssetsOptions`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| after(optional) | [AssetRef](./media-library.md#asset) | 上一页返回的最后一项的资源 ID。要获取下一页的 ID，请把 [`endCursor`](./media-library-legacy.md#pagedinfo) 作为它的值传入。 |
| album(optional) | [AlbumRef](./media-library.md#album) | 要从中获取资源的 [Album](./media-library-legacy.md#album) 或其 ID。 |
| createdAfter(optional) | [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) \| number | `Date` 对象或 Unix 时间戳（毫秒），用于把返回的资源限制为在此日期之后创建的资源。 |
| createdBefore(optional) | [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) \| number | 与 `createdAfter` 类似，但把资源限制为在指定日期之前创建的资源。 |
| first(optional) | `number` | 单页中的最大条目数。默认值：`20` |
| mediaSubtypes(optional) | [MediaSubtype[]](https://docs.expo.dev/versions/latest/sdk/media-library-legacy.md#mediasubtype) \| [MediaSubtype](./media-library-legacy.md#mediasubtype) | 支持平台：iOS。一个由 [MediaSubtype](./media-library-legacy.md#mediasubtype) 组成的数组，或单个 `MediaSubtype`。 |
| mediaType(optional) | [MediaTypeValue[]](https://docs.expo.dev/versions/latest/sdk/media-library-legacy.md#mediatypevalue) \| [MediaTypeValue](./media-library-legacy.md#mediatypevalue) | 一个由 [MediaTypeValue](./media-library-legacy.md#mediatypevalue) 组成的数组，或单个 `MediaTypeValue`。默认值：`MediaType.photo` |
| resolveWithFullInfo(optional) | `boolean` | 支持平台：Android。是否在查询期间为图片资源解析完整的 EXIF 元数据。启用后，Android 会为图片资源解析 EXIF 数据（包括方向）和 GPS 位置。在 iOS 上，即使禁用此选项，`getAssetsAsync` 也会为所有资源类型包含 GPS 位置。注意：在 Android 上，启用此选项会显著增加请求时间（约 5 倍），因为该库会为每张图片获取 EXIF 和位置数据。默认值：`false` |
| sortBy(optional) | [SortByValue[]](https://docs.expo.dev/versions/latest/sdk/media-library-legacy.md#sortbyvalue) \| [SortByValue](./media-library-legacy.md#sortbyvalue) | 一个由 [`SortByValue`](./media-library-legacy.md#sortbyvalue) 组成的数组，或单个 `SortByValue` 值。默认情况下所有键都按降序排序，不过你也可以传入一对 `[key, ascending]`，其中第二个元素是一个 `boolean` 值，表示是否使用升序。注意，如果使用了 `SortBy.default` 键，那么 `ascending` 参数就不起作用。排序结果时靠前的项优先级更高。如果为空，此方法使用平台提供的默认排序。 |

### `EXPermissionResponse`

支持平台：Android、iOS、tvOS。

权限获取和请求函数返回的对象。

| Property | Type | Description |
| --- | --- | --- |
| canAskAgain | `boolean` | 表示是否可以向用户再次请求特定权限。如果不可以，应引导用户到「设置」应用来启用或禁用该权限。 |
| expires | `PermissionExpiration` | 决定权限何时过期。 |
| granted | `boolean` | 一个便捷的布尔值，表示权限是否已授予。 |
| status | [PermissionStatus](./expo.md#permissionstatus) | 决定权限的状态。 |

### `GranularPermission`

支持平台：Android 13+。

字面量类型：`string`

决定应用会请求操作系统授予访问权限的媒体类型。

可接受的值：`'audio'` | `'photo'` | `'video'`

### `Location`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| latitude | `number` | - |
| longitude | `number` | - |

### `MediaLibraryAssetInfoQueryOptions`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| shouldDownloadFromNetwork(optional) | `boolean` | 是否允许从网络下载该资源。仅在 iOS 上对 iCloud 资源可用。默认值：`true` |

### `MediaLibraryAssetsChangeEvent`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| deletedAssets(optional) | [Asset[]](https://docs.expo.dev/versions/latest/sdk/asset.md#asset) | 仅在 `hasIncrementalChanges` 为 `true` 时可用。从媒体库中删除的 [`Asset`](./media-library-legacy.md#asset) 数组。 |
| hasIncrementalChanges | `boolean` | 媒体库的变更是否可以描述为「增量变更」。`true` 表示变更由 `insertedAssets`、`deletedAssets` 和 `updatedAssets` 的值来描述。`false` 表示变更范围过大，你应该执行一次完整的资源重新加载（例如用户更改了对媒体库中单个资源的访问权限）。 |
| insertedAssets(optional) | [Asset[]](https://docs.expo.dev/versions/latest/sdk/asset.md#asset) | 仅在 `hasIncrementalChanges` 为 `true` 时可用。插入到媒体库的 [`Asset`](./media-library-legacy.md#asset) 数组。 |
| updatedAssets(optional) | [Asset[]](https://docs.expo.dev/versions/latest/sdk/asset.md#asset) | 仅在 `hasIncrementalChanges` 为 `true` 时可用。被更新或从网络存储（iOS 上的 iCloud）下载完成的 [`Asset`](./media-library-legacy.md#asset) 数组。 |

### `MediaSubtype`

支持平台：iOS。

字面量类型：`string`

用于标识资源媒体特定变体的常量，例如全景或截屏照片，以及延时或高帧率视频。映射到 [`PHAssetMediaSubtype`](https://developer.apple.com/documentation/photokit/phassetmediasubtype#1603888)。

可接受的值：`'depthEffect'` | `'hdr'` | `'highFrameRate'` | `'livePhoto'` | `'panorama'` | `'screenshot'` | `'stream'` | `'timelapse'` | `'spatialMedia'` | `'videoCinematic'`

### `MediaTypeFilter`

支持平台：Android 14+。

字面量类型：`string`

表示调用 [`presentPermissionsPickerAsync()`](./media-library-legacy.md#medialibrarypresentpermissionspickerasyncmediatypes) 时应用会请求操作系统授予访问权限的可能媒体类型。

可接受的值：`'photo'` | `'video'`

### `MediaTypeObject`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| audio | `'audio'` | - |
| photo | `'photo'` | - |
| unknown | `'unknown'` | - |
| video | `'video'` | - |

### `MediaTypeValue`

支持平台：Android、iOS、tvOS。

字面量类型：`string`

可接受的值：`'audio'` | `'photo'` | `'video'` | `'unknown'` | `'pairedVideo'`

### `PagedInfo`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| assets | `T[]` | 查询获取的一页 [`Asset`](./media-library-legacy.md#asset)。 |
| endCursor | `string` | 一个标记，表示下一页结果应从何处开始。在 iOS 上它是最后获取的资源的 ID。在 Android 上它是查询结果中最后获取的资源的索引。这个值应作为 `after` 选项传入以加载下一页。 |
| hasNextPage | `boolean` | 是否还有更多资源可获取。 |
| totalCount | `number` | 符合查询条件的资源估计总数。 |

### `PermissionExpiration`

支持平台：Android、iOS、tvOS。

字面量类型：`union`

权限过期时间。目前所有权限都是永久授予的。

可接受的值：`'never'` | `number`

### `PermissionHookOptions`

支持平台：Android、iOS、tvOS。

字面量类型：`union`

可接受的值：`PermissionHookBehavior` | `Options`

### `PermissionResponse`

支持平台：Android、iOS、tvOS。

类型：[EXPermissionResponse](./media-library-legacy.md#expermissionresponse) 扩展自：

| Property | Type | Description |
| --- | --- | --- |
| accessPrivileges(optional) | `'all' \| 'limited' \| 'none'` | 表示你的应用是可以访问整个照片库还是只能访问其中一部分。可能的值为：如果用户授予你的应用访问整个照片库的权限，则为 `'all'`。如果用户只授予你的应用访问所选照片的权限（仅在 Android API 14+ 和 iOS 14.0+ 上可用），则为 `'limited'`。如果用户拒绝或尚未授予该权限，则为 `'none'` |

### `SortByKey`

支持平台：Android、iOS、tvOS。

字面量类型：`string`

可接受的值：`'default'` | `'mediaType'` | `'width'` | `'height'` | `'creationTime'` | `'modificationTime'` | `'duration'`

### `SortByObject`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| creationTime | `'creationTime'` | - |
| default | `'default'` | - |
| duration | `'duration'` | - |
| height | `'height'` | - |
| mediaType | `'mediaType'` | - |
| modificationTime | `'modificationTime'` | - |
| width | `'width'` | - |

### `SortByValue`

支持平台：Android、iOS、tvOS。

字面量类型：`union`

可接受的值：\[[SortByKey](./media-library-legacy.md#sortbykey), boolean\] | [SortByKey](./media-library-legacy.md#sortbykey)

## 枚举

### `PermissionStatus`

支持平台：Android、iOS、tvOS。

#### `DENIED`

`PermissionStatus.DENIED = "denied"`

用户已拒绝该权限。

#### `GRANTED`

`PermissionStatus.GRANTED = "granted"`

用户已授予该权限。

#### `UNDETERMINED`

`PermissionStatus.UNDETERMINED = "undetermined"`

用户尚未授予或拒绝该权限。

## 权限

### Android

以下权限会通过这个库的 **AndroidManifest.xml** 自动添加：

| Android permission | Description |
| --- | --- |
| `READ_EXTERNAL_STORAGE` | 允许应用读取外部存储。 |
| `WRITE_EXTERNAL_STORAGE` | 允许应用写入外部存储。 |
| `READ_MEDIA_IMAGES` | 允许应用从外部存储读取图片文件。 |
| `READ_MEDIA_VIDEO` | 允许应用从外部存储读取视频文件。 |
| `READ_MEDIA_AUDIO` | 允许应用从外部存储读取音频文件。 |
| `READ_MEDIA_VISUAL_USER_SELECTED` | 允许应用从外部存储读取用户通过权限提示中的照片选择器选中的图片或视频文件。应用可以检查此权限，以确认用户选择使用照片选择器，而不是授予对 READ_MEDIA_IMAGES 或 READ_MEDIA_VIDEO 的访问权限。它不会阻止应用手动访问标准的照片选择器。此权限应与 READ_MEDIA_IMAGES 和/或 READ_MEDIA_VIDEO 一起请求，具体取决于所需的媒体类型。 |

### iOS

这个库会使用以下用途描述键：

| Info.plist key | Description |
| --- | --- |
| `NSPhotoLibraryUsageDescription` | 告知用户应用为什么请求访问用户照片库的消息。 |
| `NSPhotoLibraryAddUsageDescription` | 告知用户应用为什么请求对用户照片库的仅添加访问权限的消息。 |
