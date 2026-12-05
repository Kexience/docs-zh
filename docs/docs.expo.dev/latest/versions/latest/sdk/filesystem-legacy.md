---
source_url: https://docs.expo.dev/versions/latest/sdk/filesystem-legacy
source_hash: sha256:8859de31314271ea78cf903bfc7f9ba81ced5086c9c2202d06d8c3790235304e
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo FileSystem (legacy)

一个用于访问设备本地文件系统的库。

Android、iOS、tvOS，已包含在 Expo Go 中

推荐版本：~58.0.16

> FileSystem API 的 `legacy` 版本包含在 `expo-file-system` 库中。出于向后兼容的考虑，它可以与现代 API 一起使用。

`expo-file-system` 提供对存储在设备本地的文件系统的访问。它还能从网络 URL 上传和下载文件。

#### 说明 expo-file-system 如何与不同资源交互的示意图

图片：expo-file-system 各部分及其与不同资源交互方式的示意图

#### expo-file-system 在 Expo Go 应用内部的工作方式有何不同

在 Expo Go 中，每个项目都有独立的文件系统作用域，无法访问其他项目的文件系统。

## 安装

```sh
# npm
npx expo install expo-file-system

# yarn
yarn expo install expo-file-system

# pnpm
pnpm expo install expo-file-system

# bun
bun expo install expo-file-system
```

如果你是在[现有 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装，请确保已在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 用法

### 下载文件

```js Component.js
const callback = downloadProgress => {
  const progress = downloadProgress.totalBytesWritten / downloadProgress.totalBytesExpectedToWrite;
  this.setState({
    downloadProgress: progress,
  });
};

const downloadResumable = FileSystem.createDownloadResumable(
  'https://example.com/videos/small.mp4',
  FileSystem.documentDirectory + 'small.mp4',
  {},
  callback
);

try {
  const { uri } = await downloadResumable.downloadAsync();
  console.log('Finished downloading to ', uri);
} catch (e) {
  console.error(e);
}

try {
  await downloadResumable.pauseAsync();
  console.log('Paused download operation, saving for future retrieval');
  AsyncStorage.setItem('pausedDownload', JSON.stringify(downloadResumable.savable()));
} catch (e) {
  console.error(e);
}

try {
  const { uri } = await downloadResumable.resumeAsync();
  console.log('Finished downloading to ', uri);
} catch (e) {
  console.error(e);
}

//To resume a download across app restarts, assuming the DownloadResumable.savable() object was stored:
const downloadSnapshotJson = await AsyncStorage.getItem('pausedDownload');
const downloadSnapshot = JSON.parse(downloadSnapshotJson);
const downloadResumable = new FileSystem.DownloadResumable(
  downloadSnapshot.url,
  downloadSnapshot.fileUri,
  downloadSnapshot.options,
  callback,
  downloadSnapshot.resumeData
);

try {
  const { uri } = await downloadResumable.resumeAsync();
  console.log('Finished downloading to ', uri);
} catch (e) {
  console.error(e);
}
```

### 管理 Giphy 图片

```js Giphy example
import * as FileSystem from 'expo-file-system/legacy';

const gifDir = FileSystem.cacheDirectory + 'giphy/';
const gifFileUri = (gifId: string) => gifDir + `gif_${gifId}_200.gif`;
const gifUrl = (gifId: string) => `https://media1.giphy.com/media/${gifId}/200.gif`;

// Checks if gif directory exists. If not, creates it
async function ensureDirExists() {
  const dirInfo = await FileSystem.getInfoAsync(gifDir);
  if (!dirInfo.exists) {
    console.log("Gif directory doesn't exist, creating…");
    await FileSystem.makeDirectoryAsync(gifDir, { intermediates: true });
  }
}

// Downloads all gifs specified as array of IDs
export async function addMultipleGifs(gifIds: string[]) {
  try {
    await ensureDirExists();

    console.log('Downloading', gifIds.length, 'gif files…');
    await Promise.all(gifIds.map(id => FileSystem.downloadAsync(gifUrl(id), gifFileUri(id))));
  } catch (e) {
    console.error("Couldn't download gif files:", e);
  }
}

// Returns URI to our local gif file
// If our gif doesn't exist locally, it downloads it
export async function getSingleGif(gifId: string) {
  await ensureDirExists();

  const fileUri = gifFileUri(gifId);
  const fileInfo = await FileSystem.getInfoAsync(fileUri);

  if (!fileInfo.exists) {
    console.log("Gif isn't cached locally. Downloading…");
    await FileSystem.downloadAsync(gifUrl(gifId), fileUri);
  }

  return fileUri;
}

// Exports shareable URI - it can be shared outside your app
export async function getGifContentUri(gifId: string) {
  return FileSystem.getContentUriAsync(await getSingleGif(gifId));
}

// Deletes whole giphy directory with all its content
export async function deleteAllGifs() {
  console.log('Deleting all GIF files…');
  await FileSystem.deleteAsync(gifDir);
}
```

### 服务器：处理 multipart 请求

下面是一个可以保存上传图片到磁盘的简单 Node.js 服务器：

```js index.js
const express = require('express');
const app = express();
const fs = require('fs');
const multer = require('multer');
const upload = multer({ dest: 'uploads/' });

// This method will save the binary content of the request as a file.
app.patch('/binary-upload', (req, res) => {
  req.pipe(fs.createWriteStream('./uploads/image' + Date.now() + '.png'));
  res.end('OK');
});

// This method will save a "photo" field from the request as a file.
app.patch('/multipart-upload', upload.single('photo'), (req, res) => {
  // You can access other HTTP parameters. They are located in the body object.
  console.log(req.body);
  res.end('OK');
});

app.listen(3000, () => {
  console.log('Working on port 3000');
});
```

## API

```js
import * as FileSystem from 'expo-file-system/legacy';
```

### 目录

该 API 使用指向设备本地文件的 `file://` URI 来标识文件。每个应用只对以下目录下的位置有读写权限：

-   [`FileSystem.documentDirectory`](./filesystem-legacy.md#filesystem-legacydocumentdirectory)
-   [`FileSystem.cacheDirectory`](./filesystem-legacy.md#filesystem-legacycachedirectory)

例如，应用用户文档目录下 `'myDirectory'` 中名为 `'myFile'` 的文件，其 URI 为 `FileSystem.documentDirectory + 'myDirectory/myFile'`。

创建文件的 Expo API 通常在这些目录内操作。这包括 `Audio` 录音、`Camera` 照片、`ImagePicker` 结果、`SQLite` 数据库以及 `takeSnapShotAsync()` 的结果。这使得它们可以与 `FileSystem` API 一起使用。

某些 `FileSystem` 函数可以从其他位置读取（但不能写入）。

### SAF URI

SAF URI 是与 Storage Access Framework 兼容的 URI。它的形式类似 `content://com.android.externalstorage.*`。获取此类 URI 最简单的方式是使用 [`requestDirectoryPermissionsAsync`](./filesystem-legacy.md#requestdirectorypermissionsasyncinitialfileurl) 方法。

## 常量

### `FileSystem Legacy.bundleDirectory`

支持平台：Android、iOS、tvOS。

类型：`string | null`

指向存放随应用打包的资源的目录的 URI。

### `FileSystem Legacy.cacheDirectory`

支持平台：Android、iOS、tvOS。

类型：`string | null`

指向存放此应用所用临时文件的目录的 `file://` URI。当存储空间不足时，存放在这里的文件可能会被系统自动删除。典型用途是存放下载或生成、但应用只需一次性使用的文件。

### `FileSystem Legacy.documentDirectory`

支持平台：Android、iOS、tvOS。

类型：`string | null`

指向存放此应用用户文档的目录的 `file://` URI。存放在这里的文件会一直保留，直到应用显式删除。路径以 `/` 结尾。典型用途是存放用户保存、并期望再次看到的文件。

## 类

### `DownloadResumable`

支持平台：Android、iOS、tvOS。

类型：Class extends [FileSystemCancellableNetworkTask](./filesystem-legacy.md#filesystemcancellablenetworktask)<DownloadProgressData\>

DownloadResumable 属性

### `fileUri`

支持平台：Android、iOS、tvOS。

类型：`string`

DownloadResumable 方法

### `cancelAsync()`

支持平台：Android、iOS、tvOS。

返回值：`Promise<void>`

### `downloadAsync()`

支持平台：Android、iOS、tvOS。

把远程 URI 处的内容下载到应用文件系统中的一个文件。

返回值：`Promise<FileSystemDownloadResult | undefined>`

返回一个 Promise，它会解析为 `FileSystemDownloadResult` 对象；如果任务被取消，则解析为 `undefined`。

### `pauseAsync()`

支持平台：Android、iOS、tvOS。

暂停当前的下载操作。暂停成功后，`resumeData` 会被添加到 `DownloadResumable` 对象上。返回一个可以用 `AsyncStorage` 保存以便日后取回的对象（与调用 `FileSystem.DownloadResumable.savable()` 返回的对象相同）。

返回值：`Promise<DownloadPauseState>`

返回一个解析为 `DownloadPauseState` 对象的 Promise。

### `resumeAsync()`

支持平台：Android、iOS、tvOS。

恢复已暂停的下载操作。

返回值：`Promise<FileSystemDownloadResult | undefined>`

返回一个 Promise，它会解析为 `FileSystemDownloadResult` 对象；如果任务被取消，则解析为 `undefined`。

### `savable()`

支持平台：Android、iOS、tvOS。

获取一个可以用 `AsyncStorage` 保存以便日后取回的对象。

返回值：`DownloadPauseState`

返回形状符合 `DownloadPauseState` 类型的对象。

### `FileSystemCancellableNetworkTask`

支持平台：Android、iOS、tvOS。

FileSystemCancellableNetworkTask 方法

### `cancelAsync()`

支持平台：Android、iOS、tvOS。

返回值：`Promise<void>`

### `UploadTask`

支持平台：Android、iOS、tvOS。

类型：Class extends [FileSystemCancellableNetworkTask](./filesystem-legacy.md#filesystemcancellablenetworktask)<UploadProgressData\>

UploadTask 方法

### `cancelAsync()`

支持平台：Android、iOS、tvOS。

返回值：`Promise<void>`

### `uploadAsync()`

支持平台：Android、iOS、tvOS。

返回值：`Promise<FileSystemUploadResult | null | undefined>`

## 方法

### `FileSystem Legacy.copyAsync(options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `options` | `RelocatingOptions` | 由 [`RelocatingOptions`](./filesystem-legacy.md#relocatingoptions) 类型表示的移动选项映射。 |

  

复制一个文件或目录。目录会被连同其全部内容递归复制。它也可以用来把其他应用共享的内容复制到本地文件系统。

返回值：`Promise<void>`

### `FileSystem Legacy.createDownloadResumable(uri, fileUri, options, callback, resumeData)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `uri` | `string` | 要从中下载的远程 URI。 |
| `fileUri` | `string` | 要下载到的文件的本地 URI。如果该 URI 上不存在文件，会创建一个新文件；如果已存在文件，其内容会被替换。该文件所在的目录必须已存在。 |
| `options`(optional) | [DownloadOptions](./filesystem-legacy.md#downloadoptions) | 由 [`DownloadOptions`](./filesystem-legacy.md#downloadoptions) 类型表示的下载选项映射。 |
| `callback`(optional) | `FileSystemNetworkTaskProgressCallback<DownloadProgressData>` | 每次写入数据时都会调用该函数以更新下载进度。注意：当应用被切到后台后，该回调在应用回到前台之前不会被触发。 |
| `resumeData`(optional) | `string` | 允许 API 恢复已暂停下载的字符串。下载被暂停时会自动设置到 `DownloadResumable` 对象上。初始化新的 `DownloadResumable` 时该值应为 `null`。 |

  

创建一个 `DownloadResumable` 对象，它可以开始、暂停和恢复把远程 URI 处的内容下载到应用文件系统中的一个文件。

> 注意：你需要在 `DownloadResumable` 实例上调用 `downloadAsync()` 来启动下载。`DownloadResumable` 对象有一个提供下载进度更新的回调。通过用 `AsyncStorage` 保存 `DownloadResumable.savable()` 对象以便日后取回，下载可以在应用重启后继续。`savable` 对象包含初始化新的 `DownloadResumable` 对象以在应用重启后继续下载所需的参数。本地文件 URI 所在的目录必须在调用该函数之前已存在。

返回值：`DownloadResumable`

### `FileSystem Legacy.createUploadTask(url, fileUri, options, callback)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `url` | `string` |
| `fileUri` | `string` |
| `options`(optional) | `FileSystemUploadOptions` |
| `callback`(optional) | `FileSystemNetworkTaskProgressCallback<UploadProgressData>` |

  

返回值：`UploadTask`

### `FileSystem Legacy.deleteAsync(fileUri, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `fileUri` | `string` | 指向文件或目录的 `file://` 或 [SAF](./filesystem-legacy.md#saf-uri) URI。 |
| `options`(optional) | `DeletingOptions` | 由 [`DeletingOptions`](./filesystem-legacy.md#deletingoptions) 类型表示的写入选项映射。默认值：`{}` |

  

删除一个文件或目录。如果 URI 指向目录，该目录及其全部内容会被递归删除。

返回值：`Promise<void>`

### `FileSystem Legacy.deleteLegacyDocumentDirectoryAndroid()`

支持平台：Android、iOS、tvOS。

返回值：`Promise<void>`

### `FileSystem Legacy.downloadAsync(uri, fileUri, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `uri` | `string` | 要从中下载的远程 URI。 |
| `fileUri` | `string` | 要下载到的文件的本地 URI。如果该 URI 上不存在文件，会创建一个新文件；如果已存在文件，其内容会被替换。该文件所在的目录必须已存在。 |
| `options`(optional) | [DownloadOptions](./filesystem-legacy.md#downloadoptions) | 由 [`DownloadOptions`](./filesystem-legacy.md#downloadoptions) 类型表示的下载选项映射。默认值：`{}` |

  

把远程 URI 处的内容下载到应用文件系统中的一个文件。本地文件 URI 所在的目录必须在调用该函数之前已存在。

返回值：`Promise<FileSystemDownloadResult>`

返回一个解析为 `FileSystemDownloadResult` 对象的 Promise。

示例

```js
FileSystem.downloadAsync(
  'http://techslides.com/demos/sample-videos/small.mp4',
  FileSystem.documentDirectory + 'small.mp4'
)
  .then(({ uri }) => {
    console.log('Finished downloading to ', uri);
  })
  .catch(error => {
    console.error(error);
  });
```

### `FileSystem Legacy.getContentUriAsync(fileUri)`

支持平台：Android。

| Parameter | Type | Description |
| --- | --- | --- |
| `fileUri` | `string` | 文件的本地 URI。如果该 URI 上不存在文件，会抛出异常。 |

  

接收一个 `file://` URI 并将其转换为 content URI（`content://`），以便 Expo 之外的其他应用可以访问它。

返回值：`Promise<string>`

返回一个解析为 `string` 的 Promise，该字符串包含指向该文件的 `content://` URI。该 URI 与输入参数 `fileUri` 相同，只是格式不同。

示例

```js
FileSystem.getContentUriAsync(uri).then(cUri => {
  console.log(cUri);
  IntentLauncher.startActivityAsync('android.intent.action.VIEW', {
    data: cUri,
    flags: 1,
  });
});
```

### `FileSystem Legacy.getFreeDiskStorageAsync()`

支持平台：Android、iOS、tvOS。

获取可用的内部磁盘存储大小，单位为字节。它返回承载设备上所有应用全部内部存储的数据分区的空闲空间。

返回值：`Promise<number>`

返回一个解析为内部磁盘可用字节数的 Promise。

### `FileSystem Legacy.getInfoAsync(fileUri, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `fileUri` | `string` | 指向文件或目录的 URI。参见[支持的 URI 方案](./filesystem-legacy.md#supported-uri-schemes)。 |
| `options`(optional) | [InfoOptions](./filesystem-legacy.md#infooptions) | 由 [`InfoOptions`](./filesystem-legacy.md#infooptions) 类型表示的选项映射。默认值：`{}` |

  

获取文件、目录或外部内容/资源的元数据信息。

返回值：`Promise<FileInfo>`

一个解析为 `FileInfo` 对象的 Promise。如果该 URI 上不存在任何条目，返回的 Promise 会解析为形如 `{ exists: false, isDirectory: false }` 的 `FileInfo` 对象。

### `FileSystem Legacy.getTotalDiskCapacityAsync()`

支持平台：Android、iOS、tvOS。

获取内部磁盘存储总大小，单位为字节。它是承载设备上所有应用全部内部存储的数据分区的总容量。

返回值：`Promise<number>`

返回一个解析为数字的 Promise，该数字以字节为单位指定内部磁盘存储的总容量。

### `FileSystem Legacy.makeDirectoryAsync(fileUri, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `fileUri` | `string` | 要创建的新目录的 `file://` URI。 |
| `options`(optional) | `MakeDirectoryOptions` | 由 [`MakeDirectoryOptions`](./filesystem-legacy.md#makedirectoryoptions) 类型表示的创建目录选项映射。默认值：`{}` |

  

创建一个新的空目录。

返回值：`Promise<void>`

### `FileSystem Legacy.moveAsync(options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `options` | `RelocatingOptions` | 由 [`RelocatingOptions`](./filesystem-legacy.md#relocatingoptions) 类型表示的移动选项映射。 |

  

把文件或目录移动到新位置。

返回值：`Promise<void>`

### `FileSystem Legacy.readAsStringAsync(fileUri, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `fileUri` | `string` | 指向文件或目录的 `file://` 或 [SAF](./filesystem-legacy.md#saf-uri) URI。 |
| `options`(optional) | `ReadingOptions` | 由 [`ReadingOptions`](./filesystem-legacy.md#readingoptions) 类型表示的读取选项映射。默认值：`{}` |

  

把文件的全部内容作为字符串读取。二进制内容会以原始格式返回，你需要在其前面加上 `data:image/png;base64,` 才能当作 Base64 使用。

返回值：`Promise<string>`

一个解析为包含文件全部内容的字符串的 Promise。

### `FileSystem Legacy.readDirectoryAsync(fileUri)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `fileUri` | `string` | 指向该目录的 `file://` URI。 |

  

枚举目录的内容。

返回值：`Promise<string[]>`

一个解析为字符串数组的 Promise，其中每个字符串是 `fileUri` 所指向目录中包含的文件或目录的名称。

### `FileSystem Legacy.uploadAsync(url, fileUri, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `url` | `string` | 文件将被发送到的远程 URL。 |
| `fileUri` | `string` | 要发送的文件的本地 URI。该文件必须存在。 |
| `options`(optional) | `FileSystemUploadOptions` | 由 [`FileSystemUploadOptions`](./filesystem-legacy.md#filesystemuploadoptions) 类型表示的下载选项映射。默认值：`{}` |

  

把 `fileUri` 所指向文件的内容上传到远程 url。

返回值：`Promise<FileSystemUploadResult>`

返回一个解析为 `FileSystemUploadResult` 对象的 Promise。

示例

**Client**

```js
import * as FileSystem from 'expo-file-system/legacy';

try {
  const response = await FileSystem.uploadAsync(`http://192.168.0.1:1234/binary-upload`, fileUri, {
    fieldName: 'file',
    httpMethod: 'PATCH',
    uploadType: FileSystem.FileSystemUploadType.BINARY_CONTENT,
  });
  console.log(JSON.stringify(response, null, 4));
} catch (error) {
  console.log(error);
}
```

**Server**

参见 "[服务器：处理 multipart 请求](./filesystem-legacy.md#server-handling-multipart-requests)" 示例 —— 其中有一个简单 Node.js 服务器的代码。

### `FileSystem Legacy.writeAsStringAsync(fileUri, contents, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `fileUri` | `string` | 指向文件或目录的 `file://` 或 [SAF](./filesystem-legacy.md#saf-uri) URI。注意：使用 SAF URI 时文件必须已存在，你不能创建新文件。 |
| `contents` | `string` | 用于替换文件内容的字符串。 |
| `options`(optional) | `WritingOptions` | 由 [`WritingOptions`](./filesystem-legacy.md#writingoptions) 类型表示的写入选项映射。默认值：`{}` |

  

把文件的全部内容作为字符串写入。

返回值：`Promise<void>`

## 命名空间

### `StorageAccessFramework`

支持平台：Android。

`StorageAccessFramework` 是 `expo-file-system` 模块内部的一个命名空间，它封装了所有可与 [SAF URI](./filesystem-legacy.md#saf-uri) 一起使用的函数。你可以在 [Android 文档](https://developer.android.com/guide/topics/providers/document-provider)中了解更多关于 SAF 的信息。

示例

#### 基本用法

```ts
import { StorageAccessFramework } from 'expo-file-system';

// Requests permissions for external directory
const permissions = await StorageAccessFramework.requestDirectoryPermissionsAsync();

if (permissions.granted) {
  // Gets SAF URI from response
  const uri = permissions.directoryUri;

  // Gets all files inside of selected directory
  const files = await StorageAccessFramework.readDirectoryAsync(uri);
  alert(`Files inside ${uri}:\n\n${JSON.stringify(files)}`);
}
```

#### 迁移相册

```ts
import * as MediaLibrary from 'expo-media-library/legacy';
import * as FileSystem from 'expo-file-system/legacy';
const { StorageAccessFramework } = FileSystem;

async function migrateAlbum(albumName: string) {
  // Gets SAF URI to the album
  const albumUri = StorageAccessFramework.getUriForDirectoryInRoot(albumName);

  // Requests permissions
  const permissions = await StorageAccessFramework.requestDirectoryPermissionsAsync(albumUri);
  if (!permissions.granted) {
    return;
  }

  const permittedUri = permissions.directoryUri;
  // Checks if users selected the correct folder
  if (!permittedUri.includes(albumName)) {
    return;
  }

  const mediaLibraryPermissions = await MediaLibrary.requestPermissionsAsync();
  if (!mediaLibraryPermissions.granted) {
    return;
  }

  // Moves files from external storage to internal storage
  await StorageAccessFramework.moveAsync({
    from: permittedUri,
    to: FileSystem.documentDirectory!,
  });

  const outputDir = FileSystem.documentDirectory! + albumName;
  const migratedFiles = await FileSystem.readDirectoryAsync(outputDir);

  // Creates assets from local files
  const [newAlbumCreator, ...assets] = await Promise.all(
    migratedFiles.map<Promise<MediaLibrary.Asset>>(
      async fileName => await MediaLibrary.createAssetAsync(outputDir + '/' + fileName)
    )
  );

  // Album was empty
  if (!newAlbumCreator) {
    return;
  }

  // Creates a new album in the scoped directory
  const newAlbum = await MediaLibrary.createAlbumAsync(albumName, newAlbumCreator, false);
  if (assets.length) {
    await MediaLibrary.addAssetsToAlbumAsync(assets, newAlbum, false);
  }
}
```

StorageAccessFramework 方法

### `createFileAsync(parentUri, fileName, mimeType)`

支持平台：Android。

| Parameter | Type | Description |
| --- | --- | --- |
| `parentUri` | `string` | 父目录的 [SAF](./filesystem-legacy.md#saf-uri) URI。 |
| `fileName` | `string` | 新文件的名称，**不带扩展名**。 |
| `mimeType` | `string` | 新文件的 MIME 类型。 |

  

创建一个新的空文件。

返回值：`Promise<string>`

一个解析为所创建文件的 [SAF URI](./filesystem-legacy.md#saf-uri) 的 Promise。

### `getUriForDirectoryInRoot(folderName)`

支持平台：Android。

| Parameter | Type | Description |
| --- | --- | --- |
| `folderName` | `string` | 位于 Android 根目录下的文件夹名称。 |

  

获取指向 Android 根目录下某个文件夹的 [SAF URI](./filesystem-legacy.md#saf-uri)。当你试图迁移相册时，可以用该函数获取传给 `StorageAccessFramework.requestDirectoryPermissionsAsync()` 的 URI。此时相册的名称就是文件夹名称。

返回值：`string`

返回指向该文件夹的 [SAF URI](./filesystem-legacy.md#saf-uri)。

### `makeDirectoryAsync(parentUri, dirName)`

支持平台：Android。

| Parameter | Type | Description |
| --- | --- | --- |
| `parentUri` | `string` | 父目录的 [SAF](./filesystem-legacy.md#saf-uri) URI。 |
| `dirName` | `string` | 新目录的名称。 |

  

创建一个新的空目录。

返回值：`Promise<string>`

一个解析为所创建目录的 [SAF URI](./filesystem-legacy.md#saf-uri) 的 Promise。

### `readDirectoryAsync(dirUri)`

支持平台：Android。

| Parameter | Type | Description |
| --- | --- | --- |
| `dirUri` | `string` | 指向该目录的 [SAF](./filesystem-legacy.md#saf-uri) URI。 |

  

枚举目录的内容。

返回值：`Promise<string[]>`

一个解析为字符串数组的 Promise，其中每个字符串是 `fileUri` 所指向目录中包含的文件或目录的完整 [SAF URI](./filesystem-legacy.md#saf-uri)。

### `requestDirectoryPermissionsAsync(initialFileUrl)`

支持平台：Android 11+。

| Parameter | Type | Description |
| --- | --- | --- |
| `initialFileUrl`(optional) | `string \| null` | 文件选择器首次加载时应显示的目录的 [SAF URI](./filesystem-legacy.md#saf-uri)。如果 URI 不正确或指向不存在的文件夹，它会被忽略。默认值：`null` |

  

允许用户选择特定目录，授予你的应用访问该目录内所有文件和子目录的权限。

返回值：`Promise<FileSystemRequestDirectoryPermissionsResult>`

返回一个解析为 `FileSystemRequestDirectoryPermissionsResult` 对象的 Promise。

## 类型

### `DeletingOptions`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| idempotent(optional) | `boolean` | 如果为 `true`，当该 URI 上不存在文件或目录时不抛出错误。默认值：`false` |

### `DownloadOptions`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| cache(optional) | `boolean` | - |
| headers(optional) | `Record<string, string>` | 包含下载网络请求所有 HTTP 头字段及其值的对象。对象的键和值分别对应头的名称和值。 |
| md5(optional) | `boolean` | 如果为 `true`，在返回的对象中包含文件的 MD5 哈希。这是为了方便使用，因为下载后立即校验文件完整性很常见。默认值：`false` |
| sessionType(optional) | [FileSystemSessionType](./filesystem-legacy.md#filesystemsessiontype) | 支持平台：iOS。会话类型。决定任务能否在后台处理。在 Android 上，会话始终在后台工作，无法更改。默认值：`FileSystemSessionType.BACKGROUND` |

### `DownloadPauseState`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| fileUri | `string` | 要下载到的文件的本地 URI。如果该 URI 上不存在文件，会创建一个新文件；如果已存在文件，其内容会被替换。 |
| options | [DownloadOptions](./filesystem-legacy.md#downloadoptions) | 表示文件下载选项的对象。 |
| resumeData(optional) | `string` | 允许 API 恢复已暂停下载的字符串。 |
| url | `string` | 要从中下载的远程 URI。 |

> **已废弃：**请改用 `FileSystemNetworkTaskProgressCallback<DownloadProgressData>`。

### `DownloadProgressCallback`

支持平台：Android、iOS、tvOS。

类型：`FileSystemNetworkTaskProgressCallback<DownloadProgressData>`

### `DownloadProgressData`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| totalBytesExpectedToWrite | `number` | 下载操作预计要写入的总字节数。值为 `-1` 表示服务器没有返回 `Content-Length` 头，总大小未知。没有该头就无法跟踪下载进度。 |
| totalBytesWritten | `number` | 下载操作已写入的总字节数。 |

> **已废弃：**请改用 `FileSystemDownloadResult`。

### `DownloadResult`

支持平台：Android、iOS、tvOS。

类型：`FileSystemDownloadResult`

### `FileInfo`

支持平台：Android、iOS、tvOS。

类型：`object`，结构如下：

| Property | Type | Description |
| --- | --- | --- |
| exists | `true` | 表示请求的文件存在。 |
| isDirectory | `boolean` | 布尔值，若为目录则设为 `true`，若为文件则为 `false`。 |
| md5(optional) | `string` | 当 `md5` 选项为真时存在。包含文件的 MD5 哈希。 |
| modificationTime | `number` | 文件的最后修改时间，以自 epoch 起的秒数表示。 |
| size | `number` | 文件大小，单位为字节。 |
| uri | `string` | 指向该文件的 URI。它与输入参数 `fileUri` 相同，并保留其 scheme（例如 `file://` 或 `content://`）。 |

或 `object`，结构如下：

| Property | Type | Description |
| --- | --- | --- |
| exists | `false` | - |
| isDirectory | `false` | - |
| uri | `string` | - |

### `FileSystemAcceptedUploadHttpMethod`

支持平台：Android、iOS、tvOS。

字面量类型：`string`

可接受的值为：`'POST'` | `'PUT'` | `'PATCH'`

### `FileSystemDownloadResult`

支持平台：Android、iOS、tvOS。

类型：[FileSystemHttpResult](./filesystem-legacy.md#filesystemhttpresult)，并扩展出以下属性：

| Property | Type | Description |
| --- | --- | --- |
| md5(optional) | `string` | 当 `md5` 选项为真时存在。包含文件的 MD5 哈希。 |
| uri | `string` | 指向该文件的 `file://` URI。它与输入参数 `fileUri` 相同。 |

### `FileSystemHttpResult`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| headers | `Record<string, string>` | 包含下载网络请求所有 HTTP 响应头字段及其值的对象。对象的键和值分别对应头的名称和值。 |
| mimeType | `string \| null` | - |
| status | `number` | 下载网络请求的 HTTP 响应状态码。 |

### `FileSystemNetworkTaskProgressCallback(data)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `data` | `T` |

返回值：

`void`

### `FileSystemRequestDirectoryPermissionsResult`

支持平台：Android、iOS、tvOS。

类型：`object`，结构如下：

| Property | Type | Description |
| --- | --- | --- |
| granted | `false` | - |

或 `object`，结构如下：

| Property | Type | Description |
| --- | --- | --- |
| directoryUri | `string` | 用户所选目录的 [SAF URI](./filesystem-legacy.md#saf-uri)。仅在权限被授予时可用。 |
| granted | `true` | - |

### `FileSystemUploadOptions`

支持平台：Android、iOS、tvOS。

类型：[UploadOptionsBinary](./filesystem-legacy.md#uploadoptionsbinary) | [UploadOptionsMultipart](./filesystem-legacy.md#uploadoptionsmultipart)，并扩展出以下属性：

| Property | Type | Description |
| --- | --- | --- |
| headers(optional) | `Record<string, string>` | 包含上传网络请求所有 HTTP 头字段及其值的对象。对象的键和值分别对应头的名称和值。 |
| httpMethod(optional) | [FileSystemAcceptedUploadHttpMethod](./filesystem-legacy.md#filesystemaccepteduploadhttpmethod) | 请求方法。默认值：`FileSystemAcceptedUploadHttpMethod.POST` |
| sessionType(optional) | [FileSystemSessionType](./filesystem-legacy.md#filesystemsessiontype) | 支持平台：iOS。会话类型。决定任务能否在后台处理。在 Android 上，会话始终在后台工作，无法更改。默认值：`FileSystemSessionType.BACKGROUND` |

### `FileSystemUploadResult`

支持平台：Android、iOS、tvOS。

类型：[FileSystemHttpResult](./filesystem-legacy.md#filesystemhttpresult)，并扩展出以下属性：

| Property | Type | Description |
| --- | --- | --- |
| body | `string` | 服务器响应的正文。 |

### `InfoOptions`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| md5(optional) | `boolean` | 是否返回文件的 MD5 哈希。默认值：`false` |

### `MakeDirectoryOptions`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| intermediates(optional) | `boolean` | 如果为 `true`，当该 URI 上不存在文件或目录时不抛出错误。默认值：`false` |

### `ProgressEvent`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| data | `T` | - |
| uuid | `string` | - |

### `ReadingOptions`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| encoding(optional) | [EncodingType](./filesystem-legacy.md#encodingtype) \| 'utf8' \| 'base64' | 读取文件时使用的编码格式。默认值：`EncodingType.UTF8` |
| length(optional) | `number` | 可选，要读取的字节数。该选项仅在定义了 `position` 时使用。 |
| position(optional) | `number` | 可选，读取前要跳过的字节数。该选项仅在定义了 `length` 时使用。 |

### `RelocatingOptions`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| from | `string` | 资源、文件或目录的 URI 或 [SAF](./filesystem-legacy.md#saf-uri) URI。参见[支持的 URI 方案](./filesystem-legacy.md#supported-uri-schemes)。 |
| to | `string` | 文件或目录新位置的 `file://` URI。 |

### `UploadOptionsBinary`

支持平台：Android、iOS、tvOS。

上传类型设为 binary 时的上传选项。

| Property | Type | Description |
| --- | --- | --- |
| uploadType(optional) | [FileSystemUploadType](./filesystem-legacy.md#filesystemuploadtype) | 上传类型决定文件如何发送到服务器。值将为 `FileSystemUploadType.BINARY_CONTENT`。 |

### `UploadOptionsMultipart`

支持平台：Android、iOS、tvOS。

上传类型设为 multipart 时的上传选项。

| Property | Type | Description |
| --- | --- | --- |
| fieldName(optional) | `string` | 承载上传文件的字段名称。默认为不带扩展名的文件名。 |
| mimeType(optional) | `string` | 所提供文件的 MIME 类型。如果未提供，模块会根据扩展名尝试猜测。 |
| parameters(optional) | `Record<string, string>` | 额外的表单属性。它们会位于请求正文中。 |
| uploadType | [FileSystemUploadType](./filesystem-legacy.md#filesystemuploadtype) | 上传类型决定文件如何发送到服务器。值将为 `FileSystemUploadType.MULTIPART`。 |

### `UploadProgressData`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| totalBytesExpectedToSend | `number` | 上传操作预计要发送的总字节数。 |
| totalBytesSent | `number` | 上传操作已发送的总字节数。 |

### `WritingOptions`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| append(optional) | `boolean` | 是把内容追加到文件末尾，还是覆盖现有文件。默认值：`false` |
| encoding(optional) | [EncodingType](./filesystem-legacy.md#encodingtype) \| 'utf8' \| 'base64' | 写入文件时使用的编码格式。默认值：`FileSystem.EncodingType.UTF8` |

## 枚举

### `EncodingType`

支持平台：Android、iOS、tvOS。

这些值可用于定义如何读取/写入文件系统数据。

#### `Base64`

`EncodingType.Base64 = "base64"`

二进制、基数为 64 的表示形式。

#### `UTF8`

`EncodingType.UTF8 = "utf8"`

标准编码格式。

### `FileSystemSessionType`

支持平台：iOS。

这些值可用于定义会话在 iOS 上的工作方式。

#### `BACKGROUND`

`FileSystemSessionType.BACKGROUND = 0`

使用该模式意味着原生侧的下载/上传会话即使应用被切到后台也会继续工作。如果任务在应用处于后台时完成，Promise 会立即被解析，或者（如果应用执行已被停止）在应用再次回到前台时被解析。

> 注意：后台会话不会因为服务器或你的网络连接中断而失败，而是会持续重试，直到任务成功或被手动取消。

#### `FOREGROUND`

`FileSystemSessionType.FOREGROUND = 1`

使用该模式意味着一旦应用变为非活跃状态（例如切到后台），原生侧的上传/下载会话就会被终止。把应用重新切回前台会触发 Promise 拒绝。

### `FileSystemUploadType`

支持平台：Android、iOS、tvOS。

#### `BINARY_CONTENT`

`FileSystemUploadType.BINARY_CONTENT = 0`

文件会作为请求正文发送。该请求不能包含额外数据。

#### `MULTIPART`

`FileSystemUploadType.MULTIPART = 1`

符合 [RFC 2387](https://www.ietf.org/rfc/rfc2387.txt) 的请求正文。所提供的文件会被编码进 HTTP 请求。该请求可以包含由 [`UploadOptionsMultipart`](./filesystem-legacy.md#uploadoptionsmultipart) 类型表示的额外数据。

## 支持的 URI 方案

在下表中，你可以看到每个方法能处理哪种类型的 URI。例如，如果你有一个以 `content://` 开头的 URI，就不能使用 `FileSystem.readAsStringAsync()`，但可以使用支持该方案的 `FileSystem.copyAsync()`。

| Method name | Android | iOS |
| --- | --- | --- |
| `getInfoAsync` | `file:///`, `content://`, `asset://`, no scheme | `file://`, `ph://`, `assets-library://` |
| `readAsStringAsync` | `file:///`, `asset://`, [SAF URI](./filesystem-legacy.md#saf-uri) | `file://` |
| `writeAsStringAsync` | `file:///`, [SAF URI](./filesystem-legacy.md#saf-uri) | `file://` |
| `deleteAsync` | `file:///`, [SAF URI](./filesystem-legacy.md#saf-uri) | `file://` |
| `moveAsync` | Source: `file:///`, [SAF URI](./filesystem-legacy.md#saf-uri) Destination: `file://` | Source: `file://` Destination: `file://` |
| `copyAsync` | Source: `file:///`, `content://`, `asset://`, [SAF URI](./filesystem-legacy.md#saf-uri), no scheme Destination: `file://` | Source: `file://`, `ph://`, `assets-library://` Destination: `file://` |
| `makeDirectoryAsync` | `file:///` | `file://` |
| `readDirectoryAsync` | `file:///` | `file://` |
| `downloadAsync` | Source: `http://`, `https://` Destination: `file:///` | Source: `http://`, `https://` Destination: `file://` |
| `uploadAsync` | Source: `file:///` Destination: `http://` `https://` | Source: `file://` Destination: `http://` `https://` |
| `createDownloadResumable` | Source: `http://`, `https://` Destination: `file:///` | Source: `http://`, `https://` Destination: `file://` |

> 在 Android 上，**no scheme** 默认表示打包的资源。

## 权限

### Android

以下权限通过该库的 **AndroidManifest.xml** 自动添加。

| Android permission | Description |
| --- | --- |
| `READ_EXTERNAL_STORAGE` | 允许应用读取外部存储。 |
| `WRITE_EXTERNAL_STORAGE` | 允许应用写入外部存储。 |
| `INTERNET` | 允许应用打开网络套接字。 |

### iOS

_无需任何权限_。
