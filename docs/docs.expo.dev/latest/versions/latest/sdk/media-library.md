---
source_url: https://docs.expo.dev/versions/latest/sdk/media-library
source_hash: sha256:c5faaf3bba19172359b38bc57d8377695933230b5208367fe85a2c28cf556992
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo MediaLibrary

一个提供访问设备媒体库能力的库。

Android、iOS、tvOS，已包含在 Expo Go 中

推荐版本：~58.0.14

`expo-media-library` 提供对用户媒体库的访问，让应用可以读取已有的图片和视频，也可以保存新的图片和视频。

> 在 Android 上，只有需要广泛访问照片的应用才被允许获得对媒体库的完整访问权限（这正是本包的主要用途）。详情请参阅 [Google Play 的照片和视频权限政策](https://support.google.com/googleplay/android-developer/answer/14115180)。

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

## 用法

#### 从 web 添加新资源

```tsx Add a new asset from the web
import { View, Text } from 'react-native';
import { Image } from 'expo-image';
import { useEffect, useState } from 'react';
import { File, Paths } from 'expo-file-system';
import { Asset, requestPermissionsAsync } from 'expo-media-library';

export default function SaveToMediaLibraryExample() {
  const [asset, setAsset] = useState<Asset | null>(null);

  const downloadFile = async () => {
    const url = 'https://picsum.photos/200/300';
    const destinationFile = new File(Paths.cache, 'test_image.jpg');
    if (destinationFile.exists) {
      return destinationFile;
    } else {
      return File.downloadFileAsync(url, destinationFile);
    }
  };

  useEffect(() => {
    const downloadAndSaveAsset = async () => {
      const file = await downloadFile();
      const { status } = await requestPermissionsAsync();
      if (status !== 'granted') {
        return;
      }
      const asset = await Asset.create(file.uri);
      setAsset(asset);
    };

    downloadAndSaveAsset();
  }, []);

  return (
    <View>
      {asset ? (
        <>
          <Text>{asset.id}</Text>
          <Image source={{ uri: asset.id }} style={{ width: 200, height: 300 }} />
        </>
      ) : (
        <Text>Downloading and creating asset...</Text>
      )}
    </View>
  );
}
```

#### 读取资源的属性

```tsx Retrieve asset properties
import { View, Text } from 'react-native';
import { useEffect, useState } from 'react';
import { AssetField, MediaType, Query, requestPermissionsAsync } from 'expo-media-library';

export default function RetrievingAssetPropertiesExample() {
  const [assetInfo, setAssetInfo] = useState<{
    id: string;
    filename: string;
    mediaType: string;
    width: number;
    height: number;
    creationTime: number | null;
    modificationTime: number | null;
  } | null>(null);

  useEffect(() => {
    const querySomeAsset = async () => {
      const { status } = await requestPermissionsAsync();
      if (status !== 'granted') {
        return;
      }

      const [asset] = await new Query().limit(1).eq(AssetField.MEDIA_TYPE, MediaType.IMAGE).exe();

      if (asset) {
        const filename = await asset.getFilename();
        const mediaType = (await asset.getMediaType()).toString();
        const width = await asset.getWidth();
        const height = await asset.getHeight();
        const creationTime = await asset.getCreationTime();
        const modificationTime = await asset.getModificationTime();
        setAssetInfo({
          id: asset.id,
          filename,
          mediaType,
          width,
          height,
          creationTime,
          modificationTime,
        });
      } else {
        console.log('No assets found in the media library.');
      }
    };

    querySomeAsset();
  }, []);

  return (
    <View>
      {assetInfo ? (
        <View>
          <Text>Asset ID: {assetInfo.id}</Text>
          <Text>Filename: {assetInfo.filename}</Text>
          <Text>Media Type: {assetInfo.mediaType}</Text>
          <Text>
            Dimensions: {assetInfo.width} x {assetInfo.height}
          </Text>
          <Text>
            Creation Time:{' '}
            {assetInfo.creationTime
              ? new Date(assetInfo.creationTime).toLocaleString()
              : 'Unavailable'}
          </Text>
          <Text>
            Modification Time:{' '}
            {assetInfo.modificationTime
              ? new Date(assetInfo.modificationTime).toLocaleString()
              : 'Unavailable'}
          </Text>
        </View>
      ) : (
        <Text>Fetching asset ...</Text>
      )}
    </View>
  );
}
```

#### 创建新相册

```tsx Create a new album
import { View, Text, FlatList, Image, Button } from 'react-native';
import { useState } from 'react';
import {
  Asset,
  AssetField,
  MediaType,
  Query,
  requestPermissionsAsync,
  Album,
} from 'expo-media-library';

export default function CreateAlbumExample() {
  const [assets, setAssets] = useState<Asset[]>([]);
  const [album, setAlbum] = useState<Album | null>(null);
  const [albumTitle, setAlbumTitle] = useState<string>('');

  const createAlbumWithAsset = async () => {
    await requestPermissionsAsync();

    const [asset] = await new Query().limit(1).eq(AssetField.MEDIA_TYPE, MediaType.IMAGE).exe();

    if (!asset) {
      console.log('No assets found in the media library.');
      return;
    }

    const newAlbum = await Album.create('MyNewAlbum', [asset]);

    setAlbum(newAlbum);
    setAlbumTitle(await newAlbum.getTitle());
    const albumAssets = await newAlbum.getAssets();
    setAssets(albumAssets);
  };

  return (
    <View style={{ flex: 1, padding: 20 }}>
      <Button title="Create album and add asset" onPress={createAlbumWithAsset} />

      {assets.length > 0 ? (
        <>
          <Text style={{ marginTop: 20, fontSize: 18, fontWeight: 'bold' }}>
            Assets in {albumTitle}:
          </Text>
          <FlatList
            data={assets}
            keyExtractor={item => item.id}
            renderItem={({ item }) => (
              <View style={{ marginVertical: 10 }}>
                <Image
                  source={{ uri: item.id }}
                  style={{ width: 100, height: 100, borderRadius: 8 }}
                />
              </View>
            )}
          />
        </>
      ) : (
        <Text style={{ marginTop: 20 }}>{album ? 'Album is empty.' : 'No album created yet.'}</Text>
      )}
    </View>
  );
}
```

## API

## Hooks

### `usePermissions(options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `options`(optional) | PermissionHookOptions<{ granularPermissions: [GranularPermission[]](https://docs.expo.dev/versions/latest/sdk/media-library.md#granularpermission), writeOnly: boolean }\> |

  

检查或请求访问媒体库的权限。它会同时使用 `requestPermissionsAsync` 和 `getPermissionsAsync` 来处理权限。

返回：`[PermissionResponse | null, RequestPermissionMethod<PermissionResponse>, GetPermissionMethod<PermissionResponse>]`

示例

```ts
const [permissionResponse, requestPermission] = MediaLibrary.usePermissions({
  writeOnly: true,
  granularPermissions: ['photo'],
});
```

## 类

### `Album`

支持平台：Android、iOS、tvOS。

表示设备上的一个媒体相册（资源的集合）。

一个 [`Album`](./media-library.md#album) 把媒体资源（图片、视频或音频文件）归集在一起。要创建新相册，请使用 `Album.create()`。要获取已有相册，请使用 `Album.get()`。

Album 属性

### `id`

支持平台：Android、iOS、tvOS。

只读 • 类型：`string`

相册的唯一标识符。之后可用它重新实例化一个 [`Album`](./media-library.md#album)。

Album 方法

### `add(assets)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `assets` | [Asset](./asset.md#asset) \| [Asset[]](https://docs.expo.dev/versions/latest/sdk/asset.md#asset) | 要添加的 [`Asset`](./media-library.md#asset) 或 [`Asset`](./media-library.md#asset) 对象列表。 |

  

向相册添加一个或多个资源。

返回：`Promise<void>`

一个在资源添加完成后 resolve 的 promise。

示例

```ts
const asset = await Asset.create("file:///path/to/photo.png");
await album.add(asset);
```

示例

```ts
await album.add([asset1, asset2]);
```

### `create(name, assetsRefs, moveAssets)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `name` | `string` | 新相册的名称。 |
| `assetsRefs` | string[] \| [Asset[]](https://docs.expo.dev/versions/latest/sdk/asset.md#asset) | 要包含的 [`Asset`](./media-library.md#asset) 对象或文件路径（file:///...）列表。 |
| `moveAssets`(optional) | `boolean` | 在 Android 上，是否把资源移动到该相册中。默认为 `true`。 |

  

一个静态函数。用给定名称和资源创建新相册。在 Android 上，如果提供了资源且 `moveAssets` 为 true，资源会被移动到新相册中。如果为 false 或不受支持，资源会被复制。

返回：`Promise<Album>`

一个解析为所创建 [`Album`](./media-library.md#album) 的 promise。

示例

```ts
const album = await Album.create("My Album", [asset]);
console.log(await album.getTitle()); // "My Album"
```

### `delete()`

支持平台：Android、iOS、tvOS。

从设备上永久删除该相册。在 Android 上，它会删除相册及其所有资源。在 iOS 上，它会删除相册但把资源保留在主媒体库中。

返回：`Promise<void>`

一个在删除完成后 resolve 的 promise。

示例

```ts
await album.delete();
```

### `delete(albums, deleteAssets)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `albums` | [Album[]](https://docs.expo.dev/versions/latest/sdk/media-library.md#album) | 要删除的 [`Album`](./media-library.md#album) 实例数组。 |
| `deleteAssets`(optional) | `boolean` | 在 iOS 上，是否同时删除相册中的资源。默认为 `false`。 |

  

一个静态函数。一次删除多个相册。在 Android 上，无论 `deleteAssets` 如何，资源都会随相册一起删除。

返回：`Promise<void>`

一个在相册删除完成后 resolve 的 promise。

示例

```ts
const album = await Album.create("My Album", [asset]);
await Album.delete([album]);
```

### `get(title)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `title` | `string` | 要获取的相册标题。 |

  

一个静态函数。按标题获取相册。

返回：`Promise<Album | null>`

一个解析为所找到的 [`Album`](./media-library.md#album) 的 promise；如果未找到则为 `null`。

示例

```ts
const album = await Album.get("Camera");
if (album) {
  console.log(await album.getTitle()); // "Camera"
}
```

### `getAlbumsMetadata()`

支持平台：Android、iOS、tvOS。

一个静态函数。在一次调用中获取所有相册的轻量元数据。

返回可以从媒体存储中廉价读取的字段，而不必为每个条目实例化一个 [`Album`](./media-library.md#album)。当你需要更重的数据（例如相册的资源或资源数量）时，请使用 [`Album`](./media-library.md#album) 实例。

返回：`Promise<AlbumMetadata[]>`

一个解析为 [`AlbumMetadata`](./media-library.md#albummetadata) 对象数组的 promise。

示例

```ts
const albums = await Album.getAlbumsMetadata();
albums.forEach((album) => console.log(album.title));
```

### `getAll()`

支持平台：Android、iOS、tvOS。

一个静态函数。从设备媒体库中获取相册。

返回：`Promise<Album[]>`

一个解析为 [`Album`](./media-library.md#album) 对象数组的 promise。

示例

```ts
const albums = await Album.getAll();
```

### `getAssetCount()`

支持平台：Android、iOS、tvOS。

获取相册中包含的资源数量，而不实际取出这些资源。

返回：`Promise<number>`

一个解析为该相册资源数量的 promise。

示例

```ts
const count = await album.getAssetCount();
console.log(count); // 243
```

### `getAssets()`

支持平台：Android、iOS、tvOS。

获取相册中包含的所有资源。

返回：`Promise<Asset[]>`

一个解析为 [`Asset`](./media-library.md#asset) 对象数组的 promise。

示例

```ts
const assets = await album.getAssets();
console.log(assets.length);
```

### `getSmartAlbums()`

支持平台：iOS。

一个静态函数。获取系统智能相册（例如“个人收藏”、“视频”或“截屏”）。

返回：`Promise<Album[]>`

一个解析为 [`Album`](./media-library.md#album) 对象数组的 promise。

示例

```ts
const smartAlbums = await Album.getSmartAlbums();
```

### `getTitle()`

支持平台：Android、iOS、tvOS。

获取相册的显示标题（名称）。注意相册标题并不保证唯一。

返回：`Promise<string>`

一个解析为相册标题字符串的 promise。

示例

```ts
const title = await album.getTitle();
console.log(title); // "Camera"
```

### `getType()`

支持平台：iOS。

获取相册的类型——即它是普通相册还是智能相册。

返回：`Promise<AlbumType>`

一个解析为 [`AlbumType`](./media-library.md#albumtype) 的 promise。

示例

```ts
const type = await album.getType(); // AlbumType.ALBUM
```

### `removeAssets(assets)`

支持平台：iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `assets` | [Asset[]](https://docs.expo.dev/versions/latest/sdk/asset.md#asset) | 要从相册中移除的 [`Asset`](./media-library.md#asset) 对象数组。 |

  

从相册中移除资源，但不把它们从媒体库中删除。这仅在 iOS 上受支持。

在 Android 上，一个资源只能属于一个相册。要把它从某个相册中移除，请删除它或把它添加到另一个相册。

返回：`Promise<void>`

一个在资源移除完成后 resolve 的 promise。

示例

```ts
const assets = await album.getAssets();
await album.removeAssets(assets.slice(0, 2));
```

### `Asset`

支持平台：Android、iOS、tvOS。

表示设备媒体库中的一个媒体资源。

Asset 属性

### `id`

支持平台：Android、iOS、tvOS。

只读 • 类型：`string`

资源标识符。之后可用它重新实例化一个 [`Asset`](./media-library.md#asset)。

Asset 方法

### `create(filePath, album)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `filePath` | `string` | 要创建的资源的本地文件 URI。 |
| `album`(optional) | [Album](./media-library.md#album) | 可选的相册，用于把创建的资源添加进去。 |

  

从本地文件路径创建一个资源。

返回：`Promise<Asset>`

一个解析为所创建 [`Asset`](./media-library.md#asset) 的 promise。

### `delete()`

支持平台：Android、iOS、tvOS。

从媒体库中删除该资源。

返回：`Promise<void>`

一个在删除完成后 resolve 的 promise。

### `delete(assets)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `assets` | [Asset[]](https://docs.expo.dev/versions/latest/sdk/asset.md#asset) | 要删除的资源。 |

  

从媒体库中删除多个资源。

返回：`Promise<void>`

一个在删除完成后 resolve 的 promise。

### `getAlbums()`

支持平台：Android、iOS、tvOS。

获取包含该资源的相册。

返回：`Promise<Album[]>`

一个解析为 [`Album`](./media-library.md#album) 对象数组的 promise。

### `getCreationTime()`

支持平台：Android、iOS、tvOS。

获取资源的创建时间。

返回：`Promise<number | null>`

一个解析为以秒为单位的时间戳的 promise；当该值不可用时为 `null`。

### `getDuration()`

支持平台：Android、iOS、tvOS。

获取资源的时长。

返回：`Promise<number | null>`

一个解析为以秒为单位的时长的 promise；当该值不可用时为 `null`。

### `getExif()`

支持平台：Android、iOS、tvOS。

获取资源的 EXIF 元数据。

返回：`Promise<undefined>`

一个解析为 EXIF 标签映射的 promise。

### `getFavorite()`

支持平台：Android、iOS、tvOS。

获取资源是否被标记为收藏。在 iOS 上，这会检查资源是否属于系统的“个人收藏”智能相册。在 Android 上，它会从 MediaStore 读取 `IS_FAVORITE` 列。这需要 Android 10 或更高版本，在更低版本上始终返回 `false`。

返回：`Promise<boolean>`

一个在资源为收藏时解析为 `true`、否则为 `false` 的 promise。

### `getFilename()`

支持平台：Android、iOS、tvOS。

获取资源的文件名。

返回：`Promise<string>`

一个解析为资源文件名的 promise。

### `getHeight()`

支持平台：Android、iOS、tvOS。

获取资源的高度。

返回：`Promise<number>`

一个解析为以像素为单位的资源高度的 promise。

### `getInfo()`

支持平台：Android、iOS、tvOS。

获取资源的完整信息。

返回：`Promise<AssetInfo>`

一个解析为 [`AssetInfo`](./media-library.md#assetinfo) 对象的 promise。

> 在 Android 上，`isFavorite` 字段反映 MediaStore 的 `IS_FAVORITE` 列，某些第三方相册应用可能不使用该列来记录自己的收藏。

### `getIsInCloud()`

支持平台：iOS。

获取资源是否存储在 iCloud 中且本地不可用。这不会触发资源下载。

返回：`Promise<boolean>`

一个在资源存储在 iCloud 且本地不可用时解析为 `true`、否则为 `false` 的 promise。

### `getLivePhotoVideoUri()`

支持平台：iOS。

获取实况照片资源所配对视频的 URI。该视频会被提取到临时文件中。

返回：`Promise<string | null>`

一个解析为配对视频 URI 的 promise；如果该资源不是实况照片或没有可用的配对视频，则为 `null`。

### `getLocation()`

支持平台：Android、iOS、tvOS。

获取资源的位置。

返回：`Promise<Location | null>`

一个解析为资源位置的 promise；当位置不可用时为 `null`。

### `getMediaSubtypes()`

支持平台：iOS。

获取资源的媒体子类型，描述实况照片、全景、HDR 等具体变体。

返回：`Promise<MediaSubtype[]>`

一个解析为 [`MediaSubtype`](./media-library.md#mediasubtype) 值数组的 promise。

### `getMediaType()`

支持平台：Android、iOS、tvOS。

获取资源的媒体类型。

返回：`Promise<MediaType>`

一个解析为资源媒体类型的 promise。

### `getModificationTime()`

支持平台：Android、iOS、tvOS。

获取资源的修改时间。

返回：`Promise<number | null>`

一个解析为以秒为单位的时间戳的 promise；当该值不可用时为 `null`。

### `getOrientation()`

支持平台：iOS。

获取资源的 EXIF 显示方向。仅适用于媒体类型为 `MediaType.IMAGE` 的资源。

返回：`Promise<number | null>`

一个解析为 EXIF 方向值的 promise；当不可用时为 `null`。

### `getShape()`

支持平台：Android、iOS、tvOS。

获取资源的尺寸。

返回：`Promise<Shape | null>`

一个解析为资源形状的 promise；当该值不可用时为 `null`。

### `getUri(options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `options`(optional) | [AssetUriOptions](./media-library.md#asseturioptions) | 选择要解析的资源配置版本。 |

  

获取资源的 URI。

在 iOS 上，这解析为资源当前在“照片”应用中呈现的样子。传入 `version: AssetUriVersion.ORIGINAL` 则可以获取应用编辑之前的那份文件。该选项在 Android 上被忽略。注意，解析慢动作视频或裁剪过的视频的当前版本会导出文件，因此比解析原始版本耗时更长。

返回：`Promise<string>`

一个解析为资源 URI 的 promise。

### `getWidth()`

支持平台：Android、iOS、tvOS。

获取资源的宽度。

返回：`Promise<number>`

一个解析为以像素为单位的资源宽度的 promise。

### `setFavorite(isFavorite)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `isFavorite` | `boolean` | 是否应把该资源标记为收藏。 |

  

把资源标记为收藏或取消收藏。在 iOS 上，这会把资源加入或移出系统的“个人收藏”智能相册。在 Android 上，这会更新 MediaStore 中的 `IS_FAVORITE` 列。它需要 Android 10 或更高版本，在更低版本上不做任何事。

返回：`Promise<void>`

一个在收藏状态更新后 resolve 的 promise。

> 在 Android 上，某些第三方相册应用维护自己的收藏列表，可能不会反映通过此方法做出的更改。

### `Query`

支持平台：Android、iOS、tvOS。

表示一个从媒体库获取数据的查询。

`query` 实现构建器模式，允许你链式组合多个过滤和排序方法，以构造复杂查询。

Query 方法

### `album(album)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `album` | [Album](./media-library.md#album) | 用于过滤资源的相册。 |

  

把资源过滤为只包含指定相册中的那些。

返回：`Query`

更新后的 query 对象，用于链式调用。

### `eq(field, value)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `field` | `T` | 用于过滤的 [`AssetField`](./media-library.md#assetfield)。 |
| `value` | `AssetFieldValueMap[T]` | 该字段应等于的值。每个字段都有各自特定的唯一类型。 |

  

过滤出指定字段等于给定值的资源。

返回：`Query`

更新后的 query 对象，用于链式调用。

### `exe()`

支持平台：Android、iOS、tvOS。

执行查询并获取匹配的资源。

返回：`Promise<Asset[]>`

一个解析为符合查询条件的 [`Asset`](./media-library.md#asset) 对象数组的 promise。

示例

```ts
const assets = await new Query()
 .eq(AssetField.MEDIA_TYPE, MediaType.IMAGE)
 .lte(AssetField.HEIGHT, 1080)
 .orderBy(AssetField.CREATION_TIME)
 .limit(20)
 .exe();
```

### `exeForMetadata()`

支持平台：Android、iOS、tvOS。

执行查询并获取匹配资源的轻量元数据。

返回可以从媒体存储中廉价读取的字段，而不必解析文件路径或解码文件。

返回：`Promise<AssetMetadata[]>`

一个解析为符合查询条件的 `AssetMetadata` 对象数组的 promise。

示例

```ts
const assets = await new Query()
 .eq(AssetField.MEDIA_TYPE, MediaType.IMAGE)
 .lte(AssetField.HEIGHT, 1080)
 .orderBy(AssetField.CREATION_TIME)
 .limit(20)
 .exeForMetadata();
```

### `gt(field, value)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `field` | [AssetField](./media-library.md#assetfield) | 用于过滤的 [`AssetField`](./media-library.md#assetfield)。 |
| `value` | `number` | 该字段应大于的值。 |

  

过滤出指定字段大于给定值的资源。

返回：`Query`

更新后的 query 对象，用于链式调用。

### `gte(field, value)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `field` | [AssetField](./media-library.md#assetfield) | 用于过滤的 [`AssetField`](./media-library.md#assetfield)。 |
| `value` | `number` | 该字段应大于或等于的值。 |

  

过滤出指定字段大于或等于给定值的资源。

返回：`Query`

更新后的 query 对象，用于链式调用。

### `limit(limit)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `limit` | `number` | 要返回的最大结果数。 |

  

限制查询返回的结果数量。

返回：`Query`

更新后的 query 对象，用于链式调用。

### `lt(field, value)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `field` | [AssetField](./media-library.md#assetfield) | 用于过滤的 [`AssetField`](./media-library.md#assetfield)。 |
| `value` | `number` | 该字段应小于的值。 |

  

过滤出指定字段小于给定值的资源。

返回：`Query`

更新后的 query 对象，用于链式调用。

### `lte(field, value)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `field` | [AssetField](./media-library.md#assetfield) | 用于过滤的 [`AssetField`](./media-library.md#assetfield)。 |
| `value` | `number` | 该字段应小于或等于的值。 |

  

过滤出指定字段小于或等于给定值的资源。

返回：`Query`

更新后的 query 对象，用于链式调用。

### `offset(offset)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `offset` | `number` | 要跳过的结果数量。 |

  

跳过指定数量的结果。

返回：`Query`

更新后的 query 对象，用于链式调用。

### `orderBy(sortDescriptors)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `sortDescriptors` | [AssetField](./media-library.md#assetfield) \| [SortDescriptor](./media-library.md#sortdescriptor) | SortDescriptor 的实例或一个 AssetField。如果传入的是 AssetField，默认按升序排序。 |

  

按指定的排序描述符或资源字段对结果排序。

返回：`Query`

更新后的 query 对象，用于链式调用。

### `within(field, value)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `field` | `T` | 用于过滤的 [`AssetField`](./media-library.md#assetfield)。 |
| `value` | `undefined` | 该字段应匹配的值数组。每个字段都有各自特定的唯一类型。 |

  

过滤出指定字段的值落在给定值数组中的资源。

返回：`Query`

更新后的 query 对象，用于链式调用。

## 方法

> **已废弃：** 请使用 `album.add()`，或从 `expo-media-library/legacy` 导入此方法。该方法在运行时会抛出错误。

### `MediaLibrary.addAssetsToAlbumAsync(assets, album, copy)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `assets` | [AssetRef](./media-library.md#asset) \| [AssetRef[]](https://docs.expo.dev/versions/latest/sdk/media-library.md#asset) |
| `album` | [AlbumRef](./media-library.md#album) |
| `copy`(optional) | `boolean` |

  

返回：`Promise<boolean>`

> **已废弃：** 请从 `expo-media-library/legacy` 导入此方法。该方法在运行时会抛出错误。

### `MediaLibrary.albumNeedsMigrationAsync(album)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `album` | [AlbumRef](./media-library.md#album) |

  

返回：`Promise<boolean>`

> **已废弃：** 请使用 `Album.create()`，或从 `expo-media-library/legacy` 导入此方法。该方法在运行时会抛出错误。

### `MediaLibrary.createAlbumAsync(albumName, asset, copyAsset, initialAssetLocalUri)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `albumName` | `string` |
| `asset`(optional) | [AssetRef](./media-library.md#asset) |
| `copyAsset`(optional) | `boolean` |
| `initialAssetLocalUri`(optional) | `string` |

  

返回：`Promise<Album>`

> **已废弃：** 请使用 `Asset.create()`，或从 `expo-media-library/legacy` 导入此方法。该方法在运行时会抛出错误。

### `MediaLibrary.createAssetAsync(localUri, album)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `localUri` | `string` |
| `album`(optional) | [AlbumRef](./media-library.md#album) |

  

返回：`Promise<Asset>`

> **已废弃：** 请使用 `album.delete()` 或 `Album.delete()`，或从 `expo-media-library/legacy` 导入此方法。该方法在运行时会抛出错误。

### `MediaLibrary.deleteAlbumsAsync(albums, assetRemove)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `albums` | [AlbumRef](./media-library.md#album) \| [AlbumRef[]](https://docs.expo.dev/versions/latest/sdk/media-library.md#album) |
| `assetRemove`(optional) | `boolean` |

  

返回：`Promise<boolean>`

> **已废弃：** 请使用 `asset.delete()` 或 `Asset.delete()`，或从 `expo-media-library/legacy` 导入此方法。该方法在运行时会抛出错误。

### `MediaLibrary.deleteAssetsAsync(assets)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `assets` | [AssetRef](./media-library.md#asset) \| [AssetRef[]](https://docs.expo.dev/versions/latest/sdk/media-library.md#asset) |

  

返回：`Promise<boolean>`

> **已废弃：** 请使用 `Album.get(title)`，或从 `expo-media-library/legacy` 导入此方法。该方法在运行时会抛出错误。

### `MediaLibrary.getAlbumAsync(title)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `title` | `string` |

  

返回：`Promise<Album>`

> **已废弃：** 请使用 `Album.getAll()`，或从 `expo-media-library/legacy` 导入此方法。该方法在运行时会抛出错误。

### `MediaLibrary.getAlbumsAsync(options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `options`(optional) | [AlbumsOptions](./media-library-legacy.md#albumsoptions) |

  

返回：`Promise<Album[]>`

> **已废弃：** 请从 `expo-media-library/legacy` 导入此方法。该方法在运行时会抛出错误。

### `MediaLibrary.getAssetContentUriAsync(asset)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `asset` | [AssetRef](./media-library.md#asset) |

  

返回：`Promise<string>`

> **已废弃：** 请使用 `asset.getInfo()`，或从 `expo-media-library/legacy` 导入此方法。该方法在运行时会抛出错误。

### `MediaLibrary.getAssetInfoAsync(asset, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `asset` | [AssetRef](./media-library.md#asset) |
| `options`(optional) | [MediaLibraryAssetInfoQueryOptions](./media-library-legacy.md#medialibraryassetinfoqueryoptions) |

  

返回：`Promise<AssetInfo>`

> **已废弃：** 请使用 `Query` 类，或从 `expo-media-library/legacy` 导入此方法。该方法在运行时会抛出错误。

### `MediaLibrary.getAssetsAsync(assetsOptions)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `assetsOptions`(optional) | [AssetsOptions](./media-library-legacy.md#assetsoptions) |

  

返回：`Promise<PagedInfo<Asset>>`

> **已废弃：** 请从 `expo-media-library/legacy` 导入此方法。该方法在运行时会抛出错误。

### `MediaLibrary.getMomentsAsync()`

支持平台：Android、iOS、tvOS。

返回：`Promise<Album[]>`

### `MediaLibrary.getPermissionsAsync(writeOnly, granularPermissions)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `writeOnly`(optional) | `boolean` | 是否在不需要读取权限的情况下检查只写访问权限。默认为 `false`。默认：`false` |
| `granularPermissions`(optional) | [GranularPermission[]](https://docs.expo.dev/versions/latest/sdk/media-library.md#granularpermission) | [`GranularPermission`](./media-library.md#granularpermission) 值的列表。该参数仅在 Android 13 及更高版本上有效。默认情况下，`expo-media-library` 会请求所有可能的权限。 |

  

检查用户访问媒体库的权限。

返回：`Promise<PermissionResponse>`

一个以 [`PermissionResponse`](./media-library.md#permissionresponse) 对象兑现的 promise。

> **已废弃：** 请从 `expo-media-library/legacy` 导入此方法。该方法在运行时会抛出错误。

### `MediaLibrary.isAvailableAsync()`

支持平台：Android、iOS、tvOS。

返回：`Promise<boolean>`

> **已废弃：** 请从 `expo-media-library/legacy` 导入此方法。该方法在运行时会抛出错误。

### `MediaLibrary.migrateAlbumIfNeededAsync(album)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `album` | [AlbumRef](./media-library.md#album) |

  

返回：`Promise<void>`

### `MediaLibrary.presentPermissionsPicker(mediaTypes)`

支持平台：Android 14+、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `mediaTypes`(optional) | [MediaTypeFilter[]](https://docs.expo.dev/versions/latest/sdk/media-library.md#mediatypefilter) | 限制用户将要授予访问权限的媒体类型。默认情况下会展示一个同时包含照片和视频的列表。 |

  

允许用户更新你的应用可以访问的资源。只有当用户最初只允许对其媒体库进行 `limited` 访问时，才会显示系统弹窗，否则此方法不执行任何操作。

返回：`Promise<void>`

一个在该方法不可用时被拒绝，否则解析为 `void` 的 promise。

> **注意：** 此方法不会告知你用户是否更改了你的应用可以访问的资源。该信息只由 iOS 暴露，要获取它，你需要用 [`addListener()`](./media-library.md#medialibraryaddlistenerlistener) 订阅用户媒体库的更新。如果 `hasIncrementalChanges` 为 `false`，则说明用户更改了权限。

> **已废弃：** 请使用 `presentPermissionsPicker()`，或从 `expo-media-library/legacy` 导入此方法。该方法在运行时会抛出错误。

### `MediaLibrary.presentPermissionsPickerAsync(mediaTypes)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `mediaTypes`(optional) | [MediaTypeFilter[]](https://docs.expo.dev/versions/latest/sdk/media-library.md#mediatypefilter) |

  

返回：`Promise<void>`

> **已废弃：** 请使用 `album.removeAssets()`，或从 `expo-media-library/legacy` 导入此方法。该方法在运行时会抛出错误。

### `MediaLibrary.removeAssetsFromAlbumAsync(assets, album)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `assets` | [AssetRef](./media-library.md#asset) \| [AssetRef[]](https://docs.expo.dev/versions/latest/sdk/media-library.md#asset) |
| `album` | [AlbumRef](./media-library.md#album) |

  

返回：`Promise<boolean>`

> **已废弃：** 请使用 `subscription.remove()`，或从 `expo-media-library/legacy` 导入此方法。该方法在运行时会抛出错误。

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
| `writeOnly`(optional) | `boolean` | 是否在不需要读取权限的情况下请求只写访问权限。默认为 `false`。默认：`false` |
| `granularPermissions`(optional) | [GranularPermission[]](https://docs.expo.dev/versions/latest/sdk/media-library.md#granularpermission) | [`GranularPermission`](./media-library.md#granularpermission) 值的列表。该参数仅在 Android 13 及更高版本上有效。默认情况下，`expo-media-library` 会请求所有可能的权限。在使用细化权限并配合自定义 config plugin 配置时，请确保所有请求的权限都包含在插件中。 |

  

请求用户授予访问其媒体库中媒体的权限。

返回：`Promise<PermissionResponse>`

一个以 [`PermissionResponse`](./media-library.md#permissionresponse) 对象兑现的 promise。

> **已废弃：** 请使用 `Asset.create()`，或从 `expo-media-library/legacy` 导入此方法。该方法在运行时会抛出错误。

### `MediaLibrary.saveToLibraryAsync(localUri)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `localUri` | `string` |

  

返回：`Promise<void>`

> **已废弃：** 请使用 `asset.setFavorite()`，或从 `expo-media-library/legacy` 导入此方法。该方法在运行时会抛出错误。

### `MediaLibrary.setAssetFavoriteAsync(asset, isFavorite)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `asset` | [AssetRef](./media-library.md#asset) |
| `isFavorite` | `boolean` |

  

返回：`Promise<boolean>`

## 事件订阅

### `MediaLibrary.addListener(listener)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `listener` | (event: [MediaLibraryAssetsChangeEvent](./media-library.md#medialibraryassetschangeevent)) => void | 当媒体库中有任何资源被插入或删除时触发的回调。在 Android 上它会以一个空对象被调用。在 iOS 上它会以 [`MediaLibraryAssetsChangeEvent`](./media-library.md#medialibraryassetschangeevent) 对象被调用。 |

  

订阅用户媒体库的更新。

返回：`EventSubscription`

一个 [`EventSubscription`](./media-library.md#eventsubscription) 对象，当你想要取消订阅该监听器时可以对它调用 `remove()`。

### `MediaLibrary.removeAllListeners()`

支持平台：Android、iOS、tvOS。

移除所有监听器。

返回：`void`

## 接口

### `EventSubscription`

支持平台：Android、iOS、tvOS。

一个订阅对象，可方便地从 emitter 中移除事件监听器。

EventSubscription 方法

### `remove()`

支持平台：Android、iOS、tvOS。

移除创建该订阅时对应的事件监听器。调用此函数后，该监听器将不再从 emitter 接收任何事件。

返回：`void`

## 类型

### `AlbumMetadata`

支持平台：Android、iOS、tvOS。

单个相册的轻量元数据，由 [`Album.getAlbumsMetadata`](./media-library.md#getalbumsmetadata) 返回。

包含可以从媒体存储中廉价读取的字段，而不必为每个条目实例化一个 [`Album`](./media-library.md#album)。当你需要更重的数据（例如相册的资源或资源数量）时，请使用 [`Album`](./media-library.md#album) 实例。

> `type` 仅在 iOS 上可用；在 Android 上为 `null`。

| Property | Type | Description |
| --- | --- | --- |
| id | `string` | - |
| title | `string` | - |
| type | [AlbumType](./media-library.md#albumtype) \| null | - |

### `AssetFieldValueMap`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| creationTime | `number` | - |
| duration | `number` | - |
| height | `number` | - |
| isFavorite | `boolean` | - |
| mediaType | [MediaType](./media-library.md#mediatype) | - |
| modificationTime | `number` | - |
| width | `number` | - |

### `AssetInfo`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| creationTime | `number \| null` | - |
| duration | `number \| null` | - |
| filename | `string` | - |
| height | `number` | - |
| id | `string` | - |
| isFavorite(optional) | `boolean` | - |
| mediaType | [MediaType](./media-library.md#mediatype) | - |
| modificationTime | `number \| null` | - |
| uri | `string` | - |
| width | `number` | - |

### `AssetUriOptions`

支持平台：iOS。

| Property | Type | Description |
| --- | --- | --- |
| version(optional) | [AssetUriVersion](./media-library.md#asseturiversion) | 要解析的资源配置版本。默认：`AssetUriVersion.CURRENT` |

### `EXPermissionResponse`

支持平台：Android、iOS、tvOS。

由权限获取函数和请求函数得到的对象。

| Property | Type | Description |
| --- | --- | --- |
| canAskAgain | `boolean` | 表示是否还可以就特定权限再次询问用户。如果不可以，应把用户引导到“设置”应用以启用或禁用该权限。 |
| expires | `PermissionExpiration` | 决定权限何时过期。 |
| granted | `boolean` | 一个表示权限是否已授予的便捷布尔值。 |
| status | [PermissionStatus](./expo.md#permissionstatus) | 决定权限的状态。 |

### `GranularPermission`

支持平台：Android、iOS、tvOS。

字面量类型：`string`

可接受的值为：`'audio'` | `'photo'` | `'video'`

### `Location`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| latitude | `number` | - |
| longitude | `number` | - |

### `MediaLibraryAssetsChangeEvent`

支持平台：Android、iOS、tvOS。

媒体库中的资源发生变化时发出的事件。

| Property | Type | Description |
| --- | --- | --- |
| deletedAssets(optional) | `string[]` | 支持平台：iOS。已从媒体库中删除的资源 ID（`ph://` URI）数组。仅当 `hasIncrementalChanges` 为 `true` 时才有内容。 |
| hasIncrementalChanges | `boolean` | 媒体库的更改是否可以描述为增量更改。`true` 表示更改由 `insertedAssets`、`deletedAssets` 和 `updatedAssets` 的值描述。`false` 表示更改范围太大，你应该执行一次完整的资源重新加载。在 Android 上这始终为 `false`，因为该平台不提供增量更改详情。 |
| insertedAssets(optional) | `string[]` | 支持平台：iOS。已插入媒体库的资源 ID（`ph://` URI）数组。仅当 `hasIncrementalChanges` 为 `true` 时才有内容。 |
| updatedAssets(optional) | `string[]` | 支持平台：iOS。已更新的资源 ID（`ph://` URI）数组。仅当 `hasIncrementalChanges` 为 `true` 时才有内容。 |

### `MediaTypeFilter`

支持平台：Android、iOS、tvOS。

字面量类型：`string`

可接受的值为：`'photo'` | `'video'`

### `PermissionExpiration`

支持平台：Android、iOS、tvOS。

字面量类型：`union`

权限过期时间。目前所有权限都是永久授予的。

可接受的值为：`'never'` | `number`

### `PermissionHookOptions`

支持平台：Android、iOS、tvOS。

字面量类型：`union`

可接受的值为：`PermissionHookBehavior` | `Options`

### `PermissionResponse`

支持平台：Android、iOS、tvOS。

类型：[EXPermissionResponse](./media-library.md#expermissionresponse)，并扩展了：

| Property | Type | Description |
| --- | --- | --- |
| accessPrivileges(optional) | `'all' \| 'limited' \| 'none'` | 表示你的应用可以访问整个照片图库还是只能访问其中一部分。可能的值为：如果用户授予你的应用访问整个照片图库的权限，则为 `'all'`。如果用户只授予你的应用访问所选照片的权限，则为 `'limited'`（仅在 Android API 14+ 和 iOS 14.0+ 上可用）。如果用户拒绝了权限或尚未授予权限，则为 `'none'` |

### `Shape`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| height | `number` | - |
| width | `number` | - |

### `SortDescriptor`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| ascending(optional) | `boolean` | - |
| key | [AssetField](./media-library.md#assetfield) | - |

## 枚举

### `AlbumType`

支持平台：iOS。

相册的类型。映射到 [`PHAssetCollectionType`](https://developer.apple.com/documentation/photokit/phassetcollectiontype)。

#### `ALBUM`

`AlbumType.ALBUM = "album"`

#### `SMART_ALBUM`

`AlbumType.SMART_ALBUM = "smartAlbum"`

### `AssetField`

支持平台：Android、iOS、tvOS。

#### `CREATION_TIME`

`AssetField.CREATION_TIME = "creationTime"`

#### `DURATION`

`AssetField.DURATION = "duration"`

#### `HEIGHT`

`AssetField.HEIGHT = "height"`

#### `IS_FAVORITE`

`AssetField.IS_FAVORITE = "isFavorite"`

#### `MEDIA_TYPE`

`AssetField.MEDIA_TYPE = "mediaType"`

#### `MODIFICATION_TIME`

`AssetField.MODIFICATION_TIME = "modificationTime"`

#### `WIDTH`

`AssetField.WIDTH = "width"`

### `AssetUriVersion`

支持平台：iOS。

选择要解析的资源配置版本。

#### `CURRENT`

`AssetUriVersion.CURRENT = "current"`

资源当前在“照片”应用中呈现的样子，包括已应用的所有编辑。

#### `ORIGINAL`

`AssetUriVersion.ORIGINAL = "original"`

应用编辑之前的那份资源。对于从未编辑过的资源，这与 `CURRENT` 是同一个文件。

### `MediaSubtype`

支持平台：iOS。

描述资源媒体的具体变体。映射到 [`PHAssetMediaSubtype`](https://developer.apple.com/documentation/photokit/phassetmediasubtype)。

#### `ANIMATION`

`MediaSubtype.ANIMATION = "animation"`

#### `DEPTH_EFFECT`

`MediaSubtype.DEPTH_EFFECT = "depthEffect"`

#### `HDR`

`MediaSubtype.HDR = "hdr"`

#### `HIGH_FRAME_RATE`

`MediaSubtype.HIGH_FRAME_RATE = "highFrameRate"`

#### `LIVE_PHOTO`

`MediaSubtype.LIVE_PHOTO = "livePhoto"`

#### `PANORAMA`

`MediaSubtype.PANORAMA = "panorama"`

#### `SCREEN_RECORDING`

`MediaSubtype.SCREEN_RECORDING = "screenRecording"`

#### `SCREENSHOT`

`MediaSubtype.SCREENSHOT = "screenshot"`

#### `SPATIAL_MEDIA`

`MediaSubtype.SPATIAL_MEDIA = "spatialMedia"`

#### `STREAM`

`MediaSubtype.STREAM = "stream"`

#### `TIME_LAPSE`

`MediaSubtype.TIME_LAPSE = "timelapse"`

#### `VIDEO_CINEMATIC`

`MediaSubtype.VIDEO_CINEMATIC = "videoCinematic"`

### `MediaType`

支持平台：Android、iOS、tvOS。

#### `AUDIO`

`MediaType.AUDIO = "audio"`

#### `IMAGE`

`MediaType.IMAGE = "image"`

#### `UNKNOWN`

`MediaType.UNKNOWN = "unknown"`

#### `VIDEO`

`MediaType.VIDEO = "video"`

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
