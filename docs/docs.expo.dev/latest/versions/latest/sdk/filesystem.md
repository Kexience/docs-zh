---
source_url: https://docs.expo.dev/versions/latest/sdk/filesystem
source_hash: sha256:11a4ad23d13b3f141b1709bd50997087968da10692cf8a73676bc3deea76883b
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo FileSystem

一个提供访问设备本地文件系统能力的库。

Android、iOS、tvOS，已包含在 Expo Go 中

推荐版本：~58.0.16

`expo-file-system` 提供对存储在设备上或作为资源打包进原生项目的文件和目录的访问能力。它还允许从网络下载文件。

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

如果你要在[现有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 在应用配置中配置

如果你的项目使用 config plugin（配置插件），可以通过内置的[配置插件](https://docs.expo.dev/config-plugins/introduction.md)来配置 `expo-file-system`（[持续原生生成（CNG）](../../../workflow/continuous-native-generation.md)）。该插件允许你配置各种无法在运行时设置的属性，这些属性需要构建新的应用二进制才能生效。如果你的应用**没有**使用 CNG，则需要手动配置该库。

### 带配置插件的 app.json 示例

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-file-system",
        {
          "supportsOpeningDocumentsInPlace": true,
          "enableFileSharing": true
        }
      ]
    ]
  }
}
```

### 可配置属性

| Name | Default | Description |
| --- | --- | --- |
| `supportsOpeningDocumentsInPlace` | `false` | 仅限：iOS。一个布尔值，用于在 **Info.plist** 中启用 `LSSupportsOpeningDocumentsInPlace`。这允许应用就地打开文档。 |
| `enableFileSharing` | `false` | 仅限：iOS。一个布尔值，用于在 **Info.plist** 中启用 `UIFileSharingEnabled`。这会在 iOS 文件应用中启用文件共享，使用户可以通过文件应用、iTunes 文件共享和其他文件管理工具访问应用的 Documents 目录。 |

#### 你要在现有的 React Native 应用中使用此库吗？

如果你没有使用持续原生生成（[CNG](../../../workflow/continuous-native-generation.md)），或者你手动使用原生 **ios** 项目，那么需要把 `LSSupportsOpeningDocumentsInPlace` 和 `UIFileSharingEnabled` 键添加到项目的 **ios/[app]/Info.plist** 中：

```xml
<key>LSSupportsOpeningDocumentsInPlace</key>
<true/>
<key>UIFileSharingEnabled</key>
<true/>
```

## 用法

```js
import { File, Directory, Paths } from 'expo-file-system';
```

`File` 和 `Directory` 实例持有一个指向文件、内容或资源 URI 的引用。

文件或目录不需要已存在 —— 只有在用错误的类去表示一个已存在的路径时（例如尝试创建一个 `File` 实例并传入一个已存在目录的路径），构造函数才会抛出错误。

## 功能

-   对文件内容的同步和异步读写访问
-   创建、修改和删除
-   可用的属性，例如 `type`、`size`、`creationDate` 等
-   能够以流的方式或使用 `FileHandle` 类读写文件
-   通过 `downloadFileAsync`、`file.upload()` 或 `expo/fetch` 轻松下载/上传文件
-   使用平台原生流程进行文件预览

## 示例

#### 写入和读取文本文件

```ts example.ts
import { File, Paths } from 'expo-file-system';

try {
  const file = new File(Paths.cache, 'example.txt');
  file.create(); // can throw an error if the file already exists or no permission to create it
  await file.write('Hello, world!'); // or `file.writeSync('Hello, world!');` for synchronous call
  console.log(file.textSync()); // Hello, world!
} catch (error) {
  console.error(error);
}
```

#### 使用系统选择器选择文件

与 `expo-document-picker` 配合使用：

```ts example.ts
import { File } from 'expo-file-system';
import * as DocumentPicker from 'expo-document-picker';

try {
  const result = await DocumentPicker.getDocumentAsync({ copyToCacheDirectory: true });
  if (!result.canceled) {
    const { uri } = result.assets[0];
    const file = new File(uri);
    console.log(file.textSync());
  }
} catch (error) {
  console.error(error);
}
```

在 Android 上使用内置的 `pickFileAsync` 或 `pickDirectoryAsync` 方法：

```ts example.ts
import { File } from 'expo-file-system';

try {
  const result = await File.pickFileAsync();
  if (!result.canceled) {
    console.log(result.result.textSync());
  }
} catch (error) {
  console.error(error);
}
```

#### 下载文件

使用 `downloadFileAsync`：

```ts example.ts
import { Directory, File, Paths } from 'expo-file-system';

const url = 'https://pdfobject.com/pdf/sample.pdf';
const destination = new Directory(Paths.cache, 'pdfs');
try {
  destination.create();
  const output = await File.downloadFileAsync(url, destination);
  console.log(output.exists); // true
  console.log(output.uri); // path to the downloaded file, e.g., '${cacheDirectory}/pdfs/sample.pdf'
} catch (error) {
  console.error(error);
}
```

或使用 `expo/fetch`：

```ts example.ts
import { fetch } from 'expo/fetch';
import { File, Paths } from 'expo-file-system';

const url = 'https://pdfobject.com/pdf/sample.pdf';
const response = await fetch(url);
const src = new File(Paths.cache, 'file.pdf');
await src.write(await response.bytes());
```

#### 预览文件

使用 `File.preview()` 在原生查看器中打开本地文件。Android 会打开一个支持该文件 MIME 类型的已安装应用。iOS 使用 Quick Look。

`File.preview()` 和 `File.canPreview()` 接受一个 `File` 或一个有序的 `File[]`。对于单个文件，你也可以直接调用 `file.preview()` 和 `file.canPreview()`。

```ts example.ts
import { File, Paths } from 'expo-file-system';

const file = await File.downloadFileAsync(
  'https://pdfobject.com/pdf/sample.pdf',
  new File(Paths.cache, 'sample.pdf')
);

if (await File.canPreview(file)) {
  await File.preview(file, { title: 'Sample PDF' });
}
```

**多文件仅在 iOS 上受支持。** 此示例先打开笔记，再让用户导航到 PDF：

```ts example.ts
const notes = new File(Paths.cache, 'notes.txt');
await notes.write('Notes about the PDF');
const files = [file, notes];

if (await File.canPreview(files)) {
  await File.preview(files, { initialIndex: 1 });
}
```

`initialIndex` 从 0 开始计数，默认值为 `0`。包含单个文件的数组在两个平台上都可以工作。在 Android 上，传入多个文件会使 `File.canPreview()` 解析为 `false`，并使 `File.preview()` 被拒绝。

如果传入多个文件时还传了 `title` 或 `mimeType`，`File.preview()` 会被拒绝。如果传入多个文件时还传了 `mimeType`，`File.canPreview()` 会被拒绝。对于单个文件，`mimeType` 默认为该文件的 `type`。如果扩展名无法标识类型，请显式传入它，在 Android 上尤其如此。

当平台无法预览，或所检查的文件缺失、类型不受支持时，`File.canPreview()` 会解析为 `false`。如果遇到无效或无法读取的文件，它会被拒绝。如果任何文件无法预览或 `initialIndex` 无效，`File.preview()` 会被拒绝。这两个方法对空数组都会被拒绝。

请让文件在查看器关闭之前保持可用。`File.preview()` 在预览被呈现或移交给另一个应用时完成。

如果你的应用需要分享面板，可以在预览失败时将其与 [`expo-sharing`](./sharing.md) 组合使用：

```ts example.ts
import { File, Paths } from 'expo-file-system';
import * as Sharing from 'expo-sharing';

// This can be a file created, picked, or downloaded earlier.
const file = new File(Paths.cache, 'report.pdf');

try {
  await file.preview({ title: 'Report' });
} catch {
  if (await Sharing.isAvailableAsync()) {
    await Sharing.shareAsync(file.uri, {
      dialogTitle: 'Share report',
      mimeType: file.type || 'application/pdf',
    });
  }
}
```

#### 使用 expo/fetch 上传文件

你可以使用 Expo 包内置的 `fetch` 直接以 blob 形式上传文件：

```ts example.ts
import { fetch } from 'expo/fetch';
import { File, Paths } from 'expo-file-system';

const file = new File(Paths.cache, 'file.txt');
await file.write('Hello, world!');

const response = await fetch('https://example.com', {
  method: 'POST',
  body: file,
});
```

或使用 `FormData` 构造函数：

```ts example.ts
import { fetch } from 'expo/fetch';
import { File, Paths } from 'expo-file-system';

const file = new File(Paths.cache, 'file.txt');
await file.write('Hello, world!');
const formData = new FormData();
formData.append('data', file);
const response = await fetch('https://example.com/api/upload', {
  method: 'POST',
  body: formData,
});
```

要在服务器上接收此上传，你可以使用 [Expo Router API 路由](https://docs.expo.dev/router/web/api-routes.md)。下面的路由会从 `data` 字段读取文件，并返回它的名称、类型和大小：

```ts src/app/api/upload+api.ts
export async function POST(request: Request) {
  const formData = await request.formData();
  const [file] = formData.getAll('data');

  if (!(file instanceof File)) {
    return Response.json({ error: 'Expected a file in the "data" field.' }, { status: 400 });
  }

  return Response.json({ name: file.name, type: file.type, size: file.size });
}
```

如果你通过 [Expo Hosting](https://docs.expo.dev/eas/hosting/introduction.md) 部署该路由，它运行时使用的是[内存文件系统](https://docs.expo.dev/eas/hosting/reference/worker-runtime.md#nodejs-compatibility)。若要保留上传的文件，请把它们发送到存储服务，而不是用 `node:fs` 写入。

#### 带进度上传文件

使用 [`file.upload()`](./filesystem.md#uploadurl-options) 将文件发送到服务器。`onProgress` 回调会报告上传已发送的字节数。

> 在 iOS 上，此示例需要 `expo-file-system` 58.0.16 或更高版本。更早的版本可能会在上传开始时导致应用崩溃。

```ts example.ts
import { File, Paths, UploadType } from 'expo-file-system';

// This can be a file created, picked, or downloaded earlier.
const file = new File(Paths.document, 'video.mp4');
const controller = new AbortController();

try {
  const result = await file.upload('https://example.com/upload', {
    uploadType: UploadType.MULTIPART,
    fieldName: 'file',
    onProgress: ({ bytesSent, totalBytes }) => {
      console.log(`Uploaded ${Math.round((bytesSent / totalBytes) * 100)}%`);
    },
    signal: controller.signal,
  });
  console.log(result.status, result.body);
} catch (error) {
  console.error(error);
}
```

要取消上传，请调用 `controller.abort()`。此时 Promise 会以 `AbortError` 被拒绝。

对于服务器返回的每个响应（包括 `400` 之类的错误响应），该 Promise 都会完成。在使用 `result.body` 之前，请先检查 `result.status`。

要读取上传状态，或稍后再开始上传，请使用 [`file.createUploadTask()`](./filesystem.md#createuploadtaskurl-options)。然后在该任务上调用 `uploadAsync()`。

#### 移动和复制文件

```ts example.ts
import { Directory, File, Paths } from 'expo-file-system';
try {
  const file = new File(Paths.document, 'example.txt');
  file.create();
  console.log(file.uri); // '${documentDirectory}/example.txt'
  const copiedFile = new File(Paths.cache, 'example-copy.txt');
  await file.copy(copiedFile); // or `file.copySync(copiedFile);` for synchronous call
  console.log(copiedFile.uri); // '${cacheDirectory}/example-copy.txt'
  await file.move(Paths.cache); // or `file.moveSync(Paths.cache);` for synchronous call
  console.log(file.uri); // '${cacheDirectory}/example.txt'
  await file.move(new Directory(Paths.cache, 'newFolder'));
  console.log(file.uri); // '${cacheDirectory}/newFolder/example.txt'
} catch (error) {
  console.error(error);
}
```

#### 使用 FileHandle 进行随机访问读取

对于大文件，使用 [`FileHandle`](./filesystem.md#filehandle) 可以进行高效的随机访问读取，而无需把整个文件加载到内存中。通过调用 `file.open()` 获取句柄，使用 `offset` 属性在任意位置读写，并在完成后始终关闭句柄。

```ts example.ts
import { File, Paths, FileMode } from 'expo-file-system';

const file = new File(Paths.document, 'recording.wav');
const handle = file.open(FileMode.ReadOnly);

// Read the WAV header (first 44 bytes)
const header = handle.readBytesSync(44);
const sampleRate = new DataView(header.buffer).getUint32(24, true);
console.log(`Sample rate: ${sampleRate} Hz`);

// Seek to a specific offset and read a chunk
handle.offset = 1024;
const chunk = await handle.readBytes(4096);
console.log(`Read ${chunk.length} bytes from offset 1024`);

// Read an entire file in 64 KB chunks
handle.offset = 0;
const CHUNK_SIZE = 64 * 1024;
while (handle.offset! < handle.size!) {
  const data = await handle.readBytes(CHUNK_SIZE);
  // Process data...
}

handle.close();
```

#### 使用旧版 FileSystem API

```ts example.ts
import * as FileSystem from 'expo-file-system/legacy';
import { File, Paths } from 'expo-file-system';

try {
  const file = new File(Paths.cache, 'example.txt');
  const content = await FileSystem.readAsStringAsync(file.uri);
  console.log(content);
} catch (error) {
  console.error(error);
}
```

#### 递归列出目录内容

```ts example.ts
import { Directory, Paths } from 'expo-file-system';

function printDirectory(directory: Directory, indent: number = 0) {
  console.log(`${' '.repeat(indent)} + ${directory.name}`);
  const contents = directory.list();
  for (const item of contents) {
    if (item instanceof Directory) {
      printDirectory(item, indent + 2);
    } else {
      console.log(`${' '.repeat(indent + 2)} - ${item.name} (${item.size} bytes)`);
    }
  }
}

try {
  printDirectory(new Directory(Paths.cache));
} catch (error) {
  console.error(error);
}
```

## API

## 类

### `Directory`

支持平台：Android、iOS、tvOS。

类型：Class extends `FileSystemDirectory`

表示文件系统上的一个目录。

可以为任意路径创建 `Directory` 实例，创建时该路径不必存在于文件系统中。

构造函数接受一个字符串数组，这些字符串会被拼接以创建目录 URI。第一个参数也可以是 `Directory` 实例（例如 `Paths.cache`）。

示例

```ts
const directory = new Directory(Paths.cache, "subdirName");
```

Directory 属性

### `exists`

支持平台：Android、iOS、tvOS。

类型：`boolean`

一个布尔值，表示目录是否存在且可以访问。

### `size`

支持平台：Android、iOS、tvOS。

字面量类型：`union`

目录的大小，单位为字节。如果目录不存在或无法读取，则为 null。

可接受的值为：`number` | `null`

### `uri`

支持平台：Android、iOS、tvOS。

只读 • 类型：`string`

表示目录 URI。该字段是只读的，但调用 `move` 等某些方法后它可能会改变。

### `name`

支持平台：Android、iOS、tvOS。

类型：`string`

目录名称。

### `parentDirectory`

支持平台：Android、iOS、tvOS。

类型：[Directory](./filesystem.md#directory)

包含该文件的目录。

Directory 方法

### `copy(destination, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `destination` | [File](./filesystem.md#file) \| [Directory](./filesystem.md#directory) |
| `options`(optional) | [RelocationOptions](./filesystem.md#relocationoptions) |

  

复制一个目录。

返回：`Promise<void>`

### `copySync(destination, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `destination` | [File](./filesystem.md#file) \| [Directory](./filesystem.md#directory) |
| `options`(optional) | [RelocationOptions](./filesystem.md#relocationoptions) |

  

同步复制一个目录。

返回：`void`

### `create(options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `options`(optional) | [DirectoryCreateOptions](./filesystem.md#directorycreateoptions) |

  

创建当前 uri 所指向的目录。

返回：`void`

### `createDirectory(name)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `name` | `string` |

  

返回：`Directory`

### `createFile(name, mimeType)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `name` | `string` |
| `mimeType` | `string \| null` |

  

返回：`File`

### `delete()`

支持平台：Android、iOS、tvOS。

删除一个目录。同时删除该目录内的所有文件和目录。

返回：`void`

### `info()`

支持平台：Android、iOS、tvOS。

获取一个包含目录属性的对象。

返回：`DirectoryInfo`

一个包含目录元数据（例如大小、创建日期等）的对象。

### `list()`

支持平台：Android、iOS、tvOS。

列出目录的内容。如果父目录不存在，调用此方法将抛出错误。

返回：`(File | Directory)[]`

由 `Directory` 和 `File` 实例组成的数组。

### `move(destination, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `destination` | [File](./filesystem.md#file) \| [Directory](./filesystem.md#directory) |
| `options`(optional) | [RelocationOptions](./filesystem.md#relocationoptions) |

  

移动一个目录。会更新 `uri` 属性，使其指向新位置。

返回：`Promise<void>`

### `moveSync(destination, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `destination` | [File](./filesystem.md#file) \| [Directory](./filesystem.md#directory) |
| `options`(optional) | [RelocationOptions](./filesystem.md#relocationoptions) |

  

同步移动一个目录。会更新 `uri` 属性，使其指向新位置。

返回：`void`

### `rename(newName)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `newName` | `string` |

  

重命名一个目录。

返回：`void`

### `watch(callback, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `callback` | (event: [WatchEvent](./filesystem.md#watchevent)<[File](./filesystem.md#file) \| [Directory](./filesystem.md#directory)\>) => void | 检测到更改时调用。会收到一个描述更改内容的 `WatchEvent`。 |
| `options`(optional) | [WatchOptions](./filesystem.md#watchoptions) | 用于防抖和过滤事件的配置。 |

  

监视此目录内容或目录本身的变化。

当此目录内创建、修改、删除或重命名文件或子目录时会发出事件。在 iOS 上，子项更改会以粗粒度的 `modified` 事件形式在目录本身上呈现，因此按子项级别的 `created`、`deleted` 或 `renamed` 事件进行过滤并不可靠。目录被删除或重命名时，监视器会自动停止。要手动停止监视，请在返回的订阅上调用 `remove()`。

返回：`WatchSubscription`

一个订阅句柄。调用 `remove()` 可停止监视。

示例

```ts
const cacheDir = new Directory(Paths.cache);
const subscription = cacheDir.watch((event) => {
  console.log(`${event.type}: ${event.target.uri}`);
});

// Later, stop watching:
subscription.remove();
```

### `DownloadTask`

支持平台：Android、iOS、tvOS。

表示一个支持暂停/恢复和进度跟踪的下载任务。

下载任务以 `idle` 状态开始。调用 `downloadAsync()` 会把任务切换到 `active`；暂停会把它切换到 `paused`，而完成、取消或失败的传输会把它切换到相应的终止状态。

DownloadTask 属性

### `state`

支持平台：Android、iOS、tvOS。

字面量类型：`string`

下载任务的当前状态。

可接受的值为：`'idle'` | `'active'` | `'paused'` | `'completed'` | `'cancelled'` | `'error'`

DownloadTask 方法

### `acknowledgeBackgroundCompletionAsync()`

支持平台：iOS。

确认已处理完此次成功的下载。需要 `deferBackgroundSessionCompletion`。请在 `downloadAsync()` 或 `resumeAsync()` 完成之后调用，通常放在处理逻辑外层的 `finally` 块中。过早调用会被拒绝；完成后重复调用没有副作用。Android 和前台会话无需确认。

返回：`Promise<void>`

### `addListener(eventName, listener)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `eventName` | `'progress'` | 要监听的事件。仅支持 `'progress'`。 |
| `listener` | (data: [DownloadProgress](./filesystem.md#downloadprogress)) => void | 在下载进度更新时调用。 |

  

添加一个下载进度事件的监听器。

> **注意：** 除非你需要手动控制订阅，否则优先使用 `onProgress` 选项。

返回：`EventSubscription`

一个订阅句柄。调用 `remove()` 可停止监听。

### `cancel()`

支持平台：Android、iOS、tvOS。

取消下载操作。

如果 `downloadAsync()` 或 `resumeAsync()` 处于等待状态，其 Promise 会在原生请求被取消后被拒绝。在任务达到 `completed`、`cancelled` 或 `error` 之后调用此方法没有效果。

返回：`void`

### `downloadAsync()`

支持平台：Android、iOS、tvOS。

开始下载操作。

此方法只能在任务处于 `idle` 时调用一次。Promise 会在传输完成时以已下载的文件完成，如果任务在完成前被暂停则以 `null` 完成。当请求失败或任务被取消时，它会被拒绝。

如果 `options.signal` 被中止，Promise 会以 `AbortError` 被拒绝。

返回：`Promise<File | null>`

一个 Promise，完成值为已下载的文件，任务被暂停时完成值为 `null`。

### `fromSavable(state, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `state` | [DownloadPauseState](./filesystem.md#downloadpausestate) | 已保存的暂停状态。 |
| `options`(optional) | [DownloadTaskOptions](./filesystem.md#downloadtaskoptions) | 可选的下载任务选项，会附加到恢复的任务上。 |

  

根据已保存的状态创建一个暂停的下载任务。

用于在持久化 `savable()` 返回的值之后继续下载。可以附加新的选项来提供进度回调或中止信号，因为函数和信号不会被存入 `DownloadPauseState`。如果已保存状态和新选项中包含同名 headers，新 headers 会覆盖已保存的 headers。

返回：`DownloadTask`

一个处于 `paused` 状态的下载任务。

### `pause()`

支持平台：Android、iOS、tvOS。

请求暂停正在进行的下载操作。

在原生代码生成恢复数据且任务进入 `paused` 状态后，处于等待状态的 `downloadAsync()` 或 `resumeAsync()` Promise 会以 `null` 完成。如果你需要等到任务可以恢复或保存，请使用 `pauseAsync()`。

返回：`void`

### `pauseAsync()`

支持平台：Android、iOS、tvOS。

请求暂停正在进行的下载操作，并等待任务达到 `paused` 状态。

返回：`Promise<void>`

一个在恢复数据可用后完成的 Promise。

### `release()`

支持平台：Android、iOS、tvOS。

释放原生任务句柄。

当你不再需要该任务并希望手动释放原生资源时调用此方法。

返回：`void`

### `resumeAsync()`

支持平台：Android、iOS、tvOS。

恢复一个已暂停的下载操作。

Promise 会在传输完成时以已下载的文件完成，如果任务在完成前再次被暂停则以 `null` 完成。当请求失败或任务被取消时，它会被拒绝。

返回：`Promise<File | null>`

一个 Promise，完成值为已下载的文件，任务被暂停时完成值为 `null`。

### `savable()`

支持平台：Android、iOS、tvOS。

返回可被持久化并在之后恢复的暂停任务状态。

此方法只能在任务处于 `paused` 时调用。返回的状态包含平台特定的恢复数据和请求元数据，但不包含回调或中止信号。

返回：`DownloadPauseState`

一个可序列化的暂停下载状态。

### `File`

支持平台：Android、iOS、tvOS。

类型：Class extends `FileSystemFile` implements [Blob](https://developer.mozilla.org/en-US/docs/Web/API/Blob)

表示文件系统上的一个文件。

可以为任意路径创建 `File` 实例，创建时该路径不必存在于文件系统中。

构造函数接受一个字符串数组，这些字符串会被拼接以创建文件 URI。第一个参数也可以是 `Directory` 实例（例如 `Paths.cache`）或 `File` 实例（这会创建对同一文件的新引用）。

示例

```ts
const file = new File(Paths.cache, "subdirName", "file.txt");
```

File 属性

### `contentUri`

支持平台：Android。

类型：`string`

指向该文件的内容 URI，可分享给外部应用。

### `creationTime`

支持平台：Android、iOS、tvOS。

字面量类型：`union`

文件的创建时间，以自纪元起的毫秒数表示。如果文件不存在、无法读取，或 Android 版本早于 API 26，则返回 `null`。

可接受的值为：`number` | `null`

### `exists`

支持平台：Android、iOS、tvOS。

类型：`boolean`

一个布尔值，表示文件是否存在。文件存在时为 `true`，否则为 `false`。如果应用对该文件没有读取权限，也为 `false`。

### `lastModified`

支持平台：Android、iOS、tvOS。

字面量类型：`union`

文件的最后修改时间，以自纪元起的毫秒数表示。如果文件不存在或无法读取，则返回 `null`。

可接受的值为：`number` | `null`

> **已废弃：** 请改用 `await file.digest('MD5')`。

### `md5`

支持平台：Android、iOS、tvOS。

字面量类型：`union`

文件的 md5 哈希值。如果文件不存在或无法读取，则为 null。

可接受的值为：`string` | `null`

> **已废弃：** 改用 `lastModified`，以便与 Web 的 [`File`](https://developer.mozilla.org/en-US/docs/Web/API/File) 更保持一致

### `modificationTime`

支持平台：Android、iOS、tvOS。

字面量类型：`union`

文件的最后修改时间，以自纪元起的毫秒数表示。如果文件不存在或无法读取，则返回 `null`。

可接受的值为：`number` | `null`

### `size`

支持平台：Android、iOS、tvOS。

类型：`number`

文件的大小，单位为字节。如果文件不存在或无法读取，则为 0。

### `type`

支持平台：Android、iOS、tvOS。

类型：`string`

文件的 mime 类型。如果文件不存在或无法读取，则为空字符串。

### `extension`

支持平台：Android、iOS、tvOS。

类型：`string`

文件扩展名。

示例

`'.png'`

### `name`

支持平台：Android、iOS、tvOS。

类型：`string`

文件名。包含扩展名。

### `parentDirectory`

支持平台：Android、iOS、tvOS。

类型：[Directory](./filesystem.md#directory)

包含该文件的目录。

### `uri`

支持平台：Android、iOS、tvOS。

类型：`string`

表示文件 URI。该字段是只读的，但调用 `move` 等某些方法后它可能会改变。

File 方法

### `arrayBuffer()`

支持平台：Android、iOS、tvOS。

Blob 接口的 **`arrayBuffer()`** 方法返回一个 Promise，其完成值为以 ArrayBuffer 中的二进制数据表示的 blob 内容。

[MDN 参考](https://developer.mozilla.org/docs/Web/API/Blob/arrayBuffer)

返回：`Promise<ArrayBuffer>`

### `base64()`

支持平台：Android、iOS、tvOS。

以 base64 形式获取文件内容。

返回：`Promise<string>`

一个 Promise，完成值为以 base64 字符串表示的文件内容。

### `base64Sync()`

支持平台：Android、iOS、tvOS。

以 base64 形式获取文件内容。

返回：`string`

以 base64 字符串表示的文件内容。

### `bytes()`

支持平台：Android、iOS、tvOS。

获取整个文件的字节内容。

返回：`Promise<Uint8Array<ArrayBuffer>>`

一个 Promise，完成值为以 `Uint8Array` 表示的文件内容。

### `bytesSync()`

支持平台：Android、iOS、tvOS。

获取整个文件的字节内容。

返回：`Uint8Array`

以 `Uint8Array` 表示的文件内容。

### `canPreview(options)`

支持平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `options`(optional) | [FileCanPreviewOptions](./filesystem.md#filecanpreviewoptions) | 预览选项。 |

  

判断平台是否能预览此文件。

在 iOS 上，这会检查 Quick Look 是否能预览该文件。在 Android 上，这会检查是否有已安装的应用能处理该文件 MIME 类型的预览 intent。对于无效文件和应用无法读取的文件，会被拒绝而不是返回 `false`。如果文件不存在，Promise 会解析为 `false`。

返回：`Promise<boolean>`

一个 Promise，如果文件可以预览则解析为 `true`，否则解析为 `false`。

### `canPreview(input, options)`

支持平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `input` | [File](./filesystem.md#file) \| [File[]](https://docs.expo.dev/versions/latest/sdk/filesystem.md#file) |
| `options`(optional) | [FileCanPreviewOptions](./filesystem.md#filecanpreviewoptions) |

  

检查提供的每个本地文件是否都可以预览。在 Android 上，传入多个文件会解析为 `false`。只有 iOS 能预览多个文件。包含单个文件的数组与单个 `File` 行为相同。对空数组和无效参数会被拒绝。

返回：`Promise<boolean>`

示例

```ts
const files = [new File(Paths.cache, 'report.pdf'), new File(Paths.cache, 'notes.txt')];
const canPreviewAll = await File.canPreview(files);
```

### `copy(destination, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `destination` | [File](./filesystem.md#file) \| [Directory](./filesystem.md#directory) |
| `options`(optional) | [RelocationOptions](./filesystem.md#relocationoptions) |

  

复制一个文件。

返回：`Promise<void>`

### `copySync(destination, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `destination` | [File](./filesystem.md#file) \| [Directory](./filesystem.md#directory) |
| `options`(optional) | [RelocationOptions](./filesystem.md#relocationoptions) |

  

同步复制一个文件。

返回：`void`

### `create(options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `options`(optional) | [FileCreateOptions](./filesystem.md#filecreateoptions) |

  

创建一个文件。

返回：`void`

### `createDownloadTask(url, destination, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `url` | `string` | 要下载的文件的 URL。 |
| `destination` | [File](./filesystem.md#file) \| [Directory](./filesystem.md#directory) | 目标文件或目录。如果提供的是目录，结果文件名会从响应头或 URL 中推断。 |
| `options`(optional) | [DownloadTaskOptions](./filesystem.md#downloadtaskoptions) | 下载任务选项。 |

  

创建一个下载任务但不启动它。

在返回的任务上调用 `downloadAsync()` 可开始下载。当你需要暂停/恢复支持、任务状态、取消或手动进度订阅时使用它。

返回：`DownloadTask`

一个可通过 `downloadAsync()` 启动的下载任务。

示例

```ts
const destination = new File(Paths.document, 'video.mp4');
const task = File.createDownloadTask('https://example.com/video.mp4', destination, {
  onProgress: ({ bytesWritten, totalBytes }) => {
    console.log(`${bytesWritten} / ${totalBytes}`);
  },
});

const file = await task.downloadAsync();
```

### `createUploadTask(url, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `url` | `string` | 要上传文件的 URL。 |
| `options`(optional) | [UploadOptions](./filesystem.md#uploadoptions) | 上传选项。 |

  

为这个文件创建一个上传任务但不启动它。

在返回的任务上调用 `uploadAsync()` 可开始上传。当你需要检查任务状态、取消上传或手动订阅进度时使用它。

返回：`UploadTask`

一个可通过 `uploadAsync()` 启动的上传任务。

示例

```ts
const file = new File(Paths.document, 'photo.jpg');
const task = file.createUploadTask('https://example.com/upload', {
  uploadType: UploadType.MULTIPART,
  onProgress: ({ bytesSent, totalBytes }) => {
    console.log(`${bytesSent} / ${totalBytes}`);
  },
});

const result = await task.uploadAsync();
```

### `delete()`

支持平台：Android、iOS、tvOS。

删除一个文件。

返回：`void`

### `digest(algorithm)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `algorithm` | [FileDigestAlgorithm](./filesystem.md#filedigestalgorithm) | 要使用的摘要算法。 |

  

计算文件内容的摘要。

返回：`Promise<string>`

一个 Promise，完成值为小写十六进制格式的摘要。

### `formData()`

支持平台：Android、iOS、tvOS。

返回：`Promise<FormData>`

### `info(options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `options`(optional) | [InfoOptions](./filesystem.md#infooptions) |

  

获取一个包含文件属性的对象

返回：`FileInfo`

一个包含文件元数据（例如大小、创建日期等）的对象。

### `json()`

支持平台：Android、iOS、tvOS。

返回：`Promise<any>`

### `move(destination, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `destination` | [File](./filesystem.md#file) \| [Directory](./filesystem.md#directory) |
| `options`(optional) | [RelocationOptions](./filesystem.md#relocationoptions) |

  

移动一个目录。会更新 `uri` 属性，使其指向新位置。

返回：`Promise<void>`

### `moveSync(destination, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `destination` | [File](./filesystem.md#file) \| [Directory](./filesystem.md#directory) |
| `options`(optional) | [RelocationOptions](./filesystem.md#relocationoptions) |

  

同步移动一个文件。会更新 `uri` 属性，使其指向新位置。

返回：`void`

### `open(mode)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `mode`(optional) | [FileMode](./filesystem.md#filemode) | 要使用的 [`FileMode`](./filesystem.md#filemode)。在 **Android** 上，SAF 的 `content://` URI 不支持 `ReadWrite` 模式。**默认值**：对于 SAF `content://` URI，默认为 `FileMode.ReadOnly`。对于标准 `file://` URI，默认为 `FileMode.ReadWrite`。 |

  

返回一个 `FileHandle` 对象，可用于向该文件读写数据。

返回：`FileHandle`

### `pickFileAsync(options)`

支持平台：Android、iOS、tvOS。

重载 #1

| Parameter | Type | Description |
| --- | --- | --- |
| `options`(optional) | [PickSingleFileOptions](./filesystem.md#picksinglefileoptions) | 文件选择器选项。 |

  

打开系统文件选择器以选择一个文件。

此重载要求 `options.multipleFiles` 为 `undefined` 或 `false`。

返回：`Promise<PickSingleFileResult>`

### `pickFileAsync(options)`

支持平台：Android、iOS、tvOS。

重载 #2

| Parameter | Type | Description |
| --- | --- | --- |
| `options`(optional) | [PickMultipleFilesOptions](./filesystem.md#pickmultiplefilesoptions) | 文件选择器选项。 |

  

打开系统文件选择器以选择多个文件。

此重载要求 `options.multipleFiles` 为 `true`。

返回：`Promise<PickMultipleFilesResult>`

示例

```ts
const result = await File.pickFileAsync({
  multipleFiles: true,
  mimeTypes: ['image/*', 'application/pdf'],
});

if (!result.canceled) {
  for (const file of result.result) {
    console.log(file.uri);
  }
}
```

> **已废弃：** 请改用 `pickFileAsync({initialUri, mimeTypes: mimeType})`。

### `pickFileAsync(initialUri, mimeType)`

支持平台：Android、iOS、tvOS。

重载 #3

| Parameter | Type | Description |
| --- | --- | --- |
| `initialUri`(optional) | `string` | 一个可选的 URI，指向文件选择器打开时所在的初始文件夹。 |
| `mimeType`(optional) | `string` | 用于过滤可选取文件的 mime 类型。 |

  

一个静态方法，会打开文件选择器以选择指定类型的单个文件。在 iOS 上，它返回文件的一个临时副本，原文件不受影响。

目前尚不支持选择多个文件。

返回：`Promise<File | File[]>`

一个 `File` 实例或由 `File` 实例组成的数组。

### `preview(options)`

支持平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `options`(optional) | [FilePreviewOptions](./filesystem.md#filepreviewoptions) | 预览选项。 |

  

使用平台的文件预览流程打开此文件。

在 iOS 上，这会呈现 Quick Look。在 Android 上，这会启动一个 `ACTION_VIEW` intent。Promise 在预览被呈现或移交给另一个应用后完成。如果文件不存在或无法预览，Promise 会被拒绝。

返回：`Promise<void>`

### `preview(input, options)`

支持平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `input` | [File](./filesystem.md#file) \| [File[]](https://docs.expo.dev/versions/latest/sdk/filesystem.md#file) |
| `options`(optional) | [FilePreviewOptions](./filesystem.md#filepreviewoptions) & [FilePreviewCollectionOptions](./filesystem.md#filepreviewcollectionoptions) |

  

按提供的顺序预览本地文件，从 `initialIndex`（默认 `0`）开始。Android 对多于一个文件会被拒绝。只有 iOS 能预览多个文件。包含单个文件的数组与单个 `File` 行为相同。如果传入多个文件时还传了 `title` 或 `mimeType`，会被拒绝。空数组、无效的 `initialIndex` 以及无法预览的文件也会被拒绝。在呈现或移交给另一个应用时完成，而不是在查看器关闭时完成。

返回：`Promise<void>`

示例

```ts
// The files must exist before previewing.
const files = [new File(Paths.cache, 'report.pdf'), new File(Paths.cache, 'notes.txt')];
if (await File.canPreview(files)) {
  await File.preview(files, { initialIndex: 1 });
}
```

### `readableStream()`

支持平台：Android、iOS、tvOS。

创建一个 `ReadableStream`，它在内部使用 `FileHandle` 从此文件读取。

该流默认按 1024 字节的块读取。当流被完全消费或取消时，底层的文件句柄会自动关闭。

返回：`ReadableStream<Uint8Array<ArrayBuffer>>`

一个由该文件支撑的面向字节的 `ReadableStream`。

### `rename(newName)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `newName` | `string` |

  

重命名一个文件。

返回：`void`

### `slice(start, end, contentType)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `start`(optional) | `number` |
| `end`(optional) | `number` |
| `contentType`(optional) | `string` |

  

Blob 接口的 **`slice()`** 方法会创建并返回一个新的 Blob 对象，其中包含其所调用 blob 的一个子集的数据。

[MDN 参考](https://developer.mozilla.org/docs/Web/API/Blob/slice)

返回：`Blob`

### `stream()`

支持平台：Android、iOS、tvOS。

返回此文件的一个 `ReadableStream`。它是 `readableStream()` 的别名，实现了 `Blob.stream()` 接口。

返回：`ReadableStream<Uint8Array<ArrayBuffer>>`

一个由该文件支撑的面向字节的 `ReadableStream`。

### `text()`

支持平台：Android、iOS、tvOS。

从文件中获取文本。

返回：`Promise<string>`

一个 Promise，完成值为以字符串表示的文件内容。

### `textSync()`

支持平台：Android、iOS、tvOS。

从文件中获取文本。

返回：`string`

以字符串表示的文件内容。

### `upload(url, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `url` | `string` | 要上传文件的 URL。 |
| `options`(optional) | [UploadOptions](./filesystem.md#uploadoptions) | 上传选项。 |

  

将此文件上传到服务器并立即开始请求。

对于任何已完成的响应（包括非 2xx 状态码），Promise 都会以 HTTP 响应元数据和正文完成。只有当文件无法读取、请求失败或上传被取消时，它才会被拒绝。

返回：`Promise<UploadResult>`

一个 Promise，完成值为上传结果。

### `watch(callback, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `callback` | (event: [WatchEvent](./filesystem.md#watchevent)<[File](./filesystem.md#file)\>) => void | 检测到更改时调用。会收到一个描述更改内容的 `WatchEvent`。 |
| `options`(optional) | [WatchOptions](./filesystem.md#watchoptions) | 用于防抖和过滤事件的配置。 |

  

监视此文件在文件系统上的变化。

文件被删除或重命名时，监视器会自动停止。要手动停止监视，请在返回的订阅上调用 `remove()`。

返回：`WatchSubscription`

一个订阅句柄。调用 `remove()` 可停止监视。

示例

```ts
const file = new File(Paths.cache, 'data.json');
const subscription = file.watch((event) => {
  console.log(`File ${event.type}`);
});

// Later, stop watching:
subscription.remove();
```

### `writableStream()`

支持平台：Android、iOS、tvOS。

创建一个 `WritableStream`，它在内部使用 `FileHandle` 写入此文件。

底层的文件句柄在流关闭或中止时会自动关闭。

返回：`WritableStream<Uint8Array<ArrayBufferLike>>`

一个接受 `Uint8Array` 块的 `WritableStream`。

### `write(content, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `content` | string \| [ArrayBuffer](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ArrayBuffer) \| [Uint8Array](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array)<ArrayBufferLike\> | 要写入文件的内容。 |
| `options`(optional) | `FileWriteOptions` | - |

  

向文件写入内容。

返回：`Promise<void>`

### `writeSync(content, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `content` | string \| [ArrayBuffer](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ArrayBuffer) \| [Uint8Array](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array)<ArrayBufferLike\> | 要写入文件的内容。 |
| `options`(optional) | `FileWriteOptions` | - |

  

向文件写入内容。

返回：`void`

### `Paths`

支持平台：Android、iOS、tvOS。

类型：Class extends `PathUtilities`

Paths 属性

### `appleSharedContainers`

支持平台：Android、iOS、tvOS。

类型：Record<string, [Directory](./filesystem.md#directory)\>

### `availableDiskSpace`

支持平台：Android、iOS、tvOS。

类型：`number`

一个表示设备内部存储可用空间的属性，以字节为单位。

### `bundle`

支持平台：Android、iOS、tvOS。

类型：[Directory](./filesystem.md#directory)

一个包含 bundle 目录的属性 —— 即存放随应用打包的资源的目录。

### `cache`

支持平台：Android、iOS、tvOS。

类型：[Directory](./filesystem.md#directory)

一个包含缓存目录的属性 —— 用于存放设备存储空间不足时可能被系统删除的文件。

### `document`

支持平台：Android、iOS、tvOS。

类型：[Directory](./filesystem.md#directory)

一个包含文档目录的属性 —— 用于存放不会被系统删除的文件。

### `totalDiskSpace`

支持平台：Android、iOS、tvOS。

类型：`number`

一个表示设备内部存储总空间的属性，以字节为单位。

Paths 方法

### `basename(path, ext)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `path` | string \| [File](./filesystem.md#file) \| [Directory](./filesystem.md#directory) | 要获取基本名称的路径。 |
| `ext`(optional) | `string` | 一个可选的文件扩展名。 |

  

返回路径的基本名称。

返回：`string`

一个表示基本名称的字符串。

### `dirname(path)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `path` | string \| [File](./filesystem.md#file) \| [Directory](./filesystem.md#directory) | 要获取目录名的路径。 |

  

返回路径的目录名。

返回：`string`

一个表示目录名的字符串。

### `extname(path)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `path` | string \| [File](./filesystem.md#file) \| [Directory](./filesystem.md#directory) | 要获取扩展名的路径。 |

  

返回路径的扩展名。

返回：`string`

一个表示扩展名的字符串。

### `info(...uris)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `...uris` | `string[]` |

  

返回一个对象，指示指定路径是否表示一个目录。

返回：`PathInfo`

### `isAbsolute(path)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `path` | string \| [File](./filesystem.md#file) \| [Directory](./filesystem.md#directory) | 要检查的路径。 |

  

检查路径是否为绝对路径。

返回：`boolean`

如果路径是绝对路径则为 `true`，否则为 `false`。

### `join(...paths)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `...paths` | (string \| [File](./filesystem.md#file) \| [Directory](./filesystem.md#directory))[] | 由路径片段组成的数组。 |

  

把多个路径片段拼接成一个路径。

返回：`string`

一个表示拼接后路径的字符串。

### `normalize(path)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `path` | string \| [File](./filesystem.md#file) \| [Directory](./filesystem.md#directory) | 要规范化的路径。 |

  

规范化一个路径。

返回：`string`

一个表示规范化后路径的字符串。

### `parse(path)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `path` | string \| [File](./filesystem.md#file) \| [Directory](./filesystem.md#directory) | 要解析的路径。 |

  

把路径解析为其各个组成部分。

返回：`{ base: string, dir: string, ext: string, name: string, root: string }`

一个包含解析后路径各部分的对象。

### `relative(from, to)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `from` | string \| [File](./filesystem.md#file) \| [Directory](./filesystem.md#directory) | 基础路径。 |
| `to` | string \| [File](./filesystem.md#file) \| [Directory](./filesystem.md#directory) | 相对路径。 |

  

把相对路径解析为绝对路径。

返回：`string`

一个表示解析后路径的字符串。

### `UploadTask`

支持平台：Android、iOS、tvOS。

表示一个支持进度跟踪和取消的上传任务。

上传任务以 `idle` 状态开始。调用 `uploadAsync()` 会把任务切换到 `active`，然后切换到 `completed`、`cancelled` 或 `error`。

UploadTask 属性

### `state`

支持平台：Android、iOS、tvOS。

类型：[UploadTaskState](./filesystem.md#uploadtaskstate)

上传任务的当前状态。

UploadTask 方法

### `addListener(eventName, listener)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `eventName` | `'progress'` | 要监听的事件。仅支持 `'progress'`。 |
| `listener` | (data: [UploadProgress](./filesystem.md#uploadprogress)) => void | 在上传进度更新时调用。 |

  

添加上传进度事件的监听器。

> **注意：** 除非你需要手动控制订阅，否则优先使用 `onProgress` 选项。

返回：`EventSubscription`

一个订阅句柄。调用 `remove()` 可停止监听。

### `cancel()`

支持平台：Android、iOS、tvOS。

取消上传操作。

如果 `uploadAsync()` 处于等待状态，其 Promise 会在原生请求被取消后被拒绝。在任务达到 `completed`、`cancelled` 或 `error` 之后调用此方法没有效果。

返回：`void`

### `release()`

支持平台：Android、iOS、tvOS。

释放原生任务句柄。

当你不再需要该任务并希望手动释放原生资源时调用此方法。

返回：`void`

### `uploadAsync()`

支持平台：Android、iOS、tvOS。

开始上传操作。

此方法只能在任务处于 `idle` 时调用一次。对于已完成的 HTTP 响应（包括非 2xx 状态码），Promise 会以响应元数据和正文完成。当文件无法读取、请求失败或任务被取消时，它会被拒绝。

如果 `options.signal` 被中止，Promise 会以 `AbortError` 被拒绝。

返回：`Promise<UploadResult>`

一个 Promise，完成值为上传响应。

### `FileHandle`

支持平台：Android、iOS、tvOS。

提供文件上底层的随机访问读写操作。

通过在 `File` 实例上调用 [`File.open()`](./filesystem.md#openmode) 获取 `FileHandle`。该句柄维护一个内部字节偏移量，每次读或写后会自动前移。设置 `offset` 属性可以跳到任意位置。同一句柄上的异步操作不保证按调用顺序执行。为确保顺序，请始终对同一句柄上的异步操作使用 `await`。

完成后务必调用 `close()` 以释放底层文件描述符。未关闭句柄可能会导致文件无法被删除、移动或被其他进程打开。

示例

```ts
import { File, Paths, FileMode } from 'expo-file-system';

const file = new File(Paths.cache, 'data.bin');
const handle = file.open(FileMode.ReadOnly);

// Read the first 4 bytes (for example, a magic number)
const header = handle.readBytesSync(4);

// Seek to byte 100 and read 50 bytes
handle.offset = 100;
const chunk = await handle.readBytes(50);

handle.close();
```

FileHandle 属性

### `offset`

支持平台：Android、iOS、tvOS。

字面量类型：`union`

文件中的当前字节偏移量。

读或写会按已处理的字节数前移偏移量。请在下次读或写之前设置此属性以跳到任意位置。如果设置为大于文件大小的值，下一次写入会把数据追加到文件末尾。

句柄关闭后返回 `null`。

可接受的值为：`number` | `null`

### `size`

支持平台：Android、iOS、tvOS。

字面量类型：`union`

文件的总大小，单位为字节；如果句柄已关闭则为 `null`。

读取此属性不会改变当前偏移量。

可接受的值为：`number` | `null`

FileHandle 方法

### `close()`

支持平台：Android、iOS、tvOS。

关闭文件句柄并释放底层文件描述符。

关闭后，`offset` 和 `size` 属性会返回 `null`，之后任何对 `readBytes`、`readBytesSync`、`writeBytes` 或 `writeBytesSync` 的调用都会抛出错误。

返回：`void`

### `readBytes(length)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `length` | `number` | 要读取的字节数。 |

  

从当前偏移量开始，从文件中读取最多 `length` 个字节。

如果到达文件末尾，返回的 `Uint8Array` 可能包含少于 `length` 个字节。当偏移量已位于或超过文件末尾时，返回一个空的 `Uint8Array`。`offset` 会按实际读取的字节数前移。

单次调用可读取的最大字节数受平台 `ArrayBuffer` 大小的限制：在 Android 上为 2 GB（有符号 32 位最大值），在 iOS 上为 64 位上限。要读取更大的文件，请在循环中调用此方法。

返回：`Promise<Uint8Array<ArrayBuffer>>`

一个以包含所读取字节的 `Uint8Array` 完成的 Promise。

### `readBytesSync(length)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `length` | `number` | 要读取的字节数。 |

  

同步地从当前偏移量开始，从文件中读取最多 `length` 个字节。

行为与 `readBytes` 完全相同，但会阻塞 JS 线程直到数据可用。

返回：`Uint8Array<ArrayBuffer>`

一个包含所读取字节的 `Uint8Array`。

### `writeBytes(bytes)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `bytes` | [Uint8Array](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array) | 一个包含要写入字节的 `Uint8Array`。 |

  

在写入时按当前偏移量把提供的字节写入文件，然后按已写入的字节数前移偏移量。

返回：`Promise<void>`

### `writeBytesSync(bytes)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `bytes` | [Uint8Array](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array) | 一个包含要写入字节的 `Uint8Array`。 |

  

同步地在写入时按当前偏移量把提供的字节写入文件，然后按已写入的字节数前移偏移量。

返回：`void`

## 方法

> **已废弃：** 请改用 `new File().copy()`，或从 `expo-file-system/legacy` 导入此方法。该方法在运行时会抛出异常。

### `FileSystem.copyAsync(options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `options` | `RelocatingOptions` |

  

返回：`Promise<void>`

> **已废弃：** 请从 `expo-file-system/legacy` 导入此方法。该方法在运行时会抛出异常。

### `FileSystem.createDownloadResumable(uri, fileUri, options, callback, resumeData)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `uri` | `string` |
| `fileUri` | `string` |
| `options`(optional) | [DownloadOptions](./filesystem.md#downloadoptions) |
| `callback`(optional) | `FileSystemNetworkTaskProgressCallback<DownloadProgressData>` |
| `resumeData`(optional) | `string` |

  

返回：`any`

> **已废弃：** 请从 `expo-file-system/legacy` 导入此方法。该方法在运行时会抛出异常。

### `FileSystem.createUploadTask(url, fileUri, options, callback)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `url` | `string` |
| `fileUri` | `string` |
| `options`(optional) | `FileSystemUploadOptions` |
| `callback`(optional) | `FileSystemNetworkTaskProgressCallback<UploadProgressData>` |

  

返回：`any`

> **已废弃：** 请改用 `new File().delete()` 或 `new Directory().delete()`，或从 `expo-file-system/legacy` 导入此方法。该方法在运行时会抛出异常。

### `FileSystem.deleteAsync(fileUri, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `fileUri` | `string` |
| `options`(optional) | `DeletingOptions` |

  

返回：`Promise<void>`

> **已废弃**

### `FileSystem.deleteLegacyDocumentDirectoryAndroid()`

支持平台：Android、iOS、tvOS。

返回：`Promise<void>`

> **已废弃：** 请改用 `File.downloadFileAsync`，或从 `expo-file-system/legacy` 导入此方法。该方法在运行时会抛出异常。

### `FileSystem.downloadAsync(uri, fileUri, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `uri` | `string` |
| `fileUri` | `string` |
| `options`(optional) | [DownloadOptions](./filesystem.md#downloadoptions) |

  

返回：`Promise<FileSystemDownloadResult>`

> **已废弃：** 请从 `expo-file-system/legacy` 导入此方法。该方法在运行时会抛出异常。

### `FileSystem.getContentUriAsync(fileUri)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `fileUri` | `string` |

  

返回：`Promise<string>`

> **已废弃：** 请改用 `Paths.availableDiskSpace`，或从 `expo-file-system/legacy` 导入此方法。该方法在运行时会抛出异常。

### `FileSystem.getFreeDiskStorageAsync()`

支持平台：Android、iOS、tvOS。

返回：`Promise<number>`

> **已废弃：** 请改用 `new File().info`，或从 `expo-file-system/legacy` 导入此方法。该方法在运行时会抛出异常。

### `FileSystem.getInfoAsync(fileUri, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `fileUri` | `string` |
| `options`(optional) | [InfoOptions](./filesystem.md#infooptions) |

  

返回：`Promise<FileInfo>`

> **已废弃：** 请改用 `Paths.totalDiskSpace`，或从 `expo-file-system/legacy` 导入此方法。该方法在运行时会抛出异常。

### `FileSystem.getTotalDiskCapacityAsync()`

支持平台：Android、iOS、tvOS。

返回：`Promise<number>`

> **已废弃：** 请改用 `new Directory().create()`，或从 `expo-file-system/legacy` 导入此方法。该方法在运行时会抛出异常。

### `FileSystem.makeDirectoryAsync(fileUri, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `fileUri` | `string` |
| `options`(optional) | `MakeDirectoryOptions` |

  

返回：`Promise<void>`

> **已废弃：** 请改用 `new File().move()`，或从 `expo-file-system/legacy` 导入此方法。该方法在运行时会抛出异常。

### `FileSystem.moveAsync(options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `options` | `RelocatingOptions` |

  

返回：`Promise<void>`

> **已废弃：** 请改用 `new File().text()`，或从 `expo-file-system/legacy` 导入此方法。该方法在运行时会抛出异常。

### `FileSystem.readAsStringAsync(fileUri, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `fileUri` | `string` |
| `options`(optional) | `ReadingOptions` |

  

返回：`Promise<string>`

> **已废弃：** 请改用 `new Directory().list()`，或从 `expo-file-system/legacy` 导入此方法。该方法在运行时会抛出异常。

### `FileSystem.readDirectoryAsync(fileUri)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `fileUri` | `string` |

  

返回：`Promise<string[]>`

> **已废弃：** 请改用 `@expo/fetch`，或从 `expo-file-system/legacy` 导入此方法。该方法在运行时会抛出异常。

### `FileSystem.uploadAsync(url, fileUri, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `url` | `string` |
| `fileUri` | `string` |
| `options`(optional) | `FileSystemUploadOptions` |

  

返回：`Promise<FileSystemUploadResult>`

> **已废弃：** 请改用 `await new File().write()` 或 `new File().writeSync()`，或从 `expo-file-system/legacy` 导入此方法。该方法在运行时会抛出异常。

### `FileSystem.writeAsStringAsync(fileUri, contents, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `fileUri` | `string` |
| `contents` | `string` |
| `options`(optional) | `WritingOptions` |

  

返回：`Promise<void>`

## 类型

### `DirectoryCreateOptions`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| idempotent(optional) | `boolean` | 此标志控制 `create` 操作是否幂等（可安全地多次调用而不报错）。如果为 `true`，创建已存在的文件或目录会静默成功。如果为 `false`，当目标已存在时会抛出错误。默认值：`false` |
| intermediates(optional) | `boolean` | 是否在中间目录不存在时创建它们。默认值：`false` |
| overwrite(optional) | `boolean` | 目录存在时是否覆盖它。默认值：`false` |

### `DirectoryInfo`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| creationTime(optional) | `number` | 目录的创建时间，以自纪元起的毫秒数表示。如果 Android 版本早于 API 26，则返回 null。 |
| exists | `boolean` | 指示目录是否存在。 |
| files(optional) | `string[]` | 目录内包含的文件名列表。 |
| modificationTime(optional) | `number` | 目录的最后修改时间，以自纪元起的毫秒数表示。 |
| size(optional) | `number` | 文件的大小，单位为字节。 |
| uri(optional) | `string` | 指向该目录的 `file://` URI。 |

### `DownloadOptions`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| headers(optional) | `undefined` | 随请求一起发送的 headers。 |
| idempotent(optional) | `boolean` | 此标志控制 `download` 操作是否幂等（可安全地多次调用而不报错）。如果为 `true`，下载已存在的文件会覆盖前一个。如果为 `false`，当目标文件已存在时会抛出错误。默认值：`false` |
| onProgress(optional) | (data: [DownloadProgress](./filesystem.md#downloadprogress)) => void | 在下载过程中收到进度更新时调用的回调。 |
| signal(optional) | [AbortSignal](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal) | 一个可用于取消下载的 `AbortSignal`。信号被中止时，下载会被取消，Promise 会以 `AbortError` 被拒绝。 |

### `DownloadPauseState`

支持平台：Android、iOS、tvOS。

表示可被持久化并在之后恢复的暂停下载状态。

| Property | Type | Description |
| --- | --- | --- |
| fileUri | `string` | 目标文件或目录的 URI。 |
| headers(optional) | `Record<string, string>` | 下载请求所使用的自定义 headers。 |
| isDirectory | `boolean` | 目标是否为目录。为 `true` 时，文件名从 URL 推断。 |
| resumeData(optional) | `string` | 平台特定的不透明恢复数据。 |
| url | `string` | 下载的 URL。 |

### `DownloadProgress`

支持平台：Android、iOS、tvOS。

在文件下载过程中提供给 `onProgress` 回调的数据。

| Property | Type | Description |
| --- | --- | --- |
| bytesWritten | `number` | 目前已写入的字节数。 |
| totalBytes | `number` | 预期要下载的总字节数。如果服务器未提供 `Content-Length` 头，则为 `-1`。 |

### `DownloadTaskOptions`

支持平台：Android、iOS、tvOS。

下载任务操作的选项。

| Property | Type | Description |
| --- | --- | --- |
| deferBackgroundSessionCompletion(optional) | `boolean` | 支持平台：iOS。推迟 iOS 后台会话的完成处理器，直到下载成功后通过 `DownloadTask.acknowledgeBackgroundCompletionAsync()` 确认处理完成。每个成功选择启用的下载都需要各自的确认。25 秒的期限涵盖事件传递和 JS 处理；系统处理器在所有事件到达之前绝不会被调用。仅适用于 iOS 后台会话。Android 和前台会话会忽略此选项。进程终止后不会恢复 JS 任务或确认状态。默认值：`false` |
| headers(optional) | `Record<string, string>` | 请求中包含的自定义 headers。 |
| onProgress(optional) | (data: [DownloadProgress](./filesystem.md#downloadprogress)) => void | 下载进度更新的回调。 |
| sessionType(optional) | [NetworkTaskSessionType](./filesystem.md#networktasksessiontype) | 支持平台：iOS。决定 iOS 原生会话是否应在后台继续。Android 出于 API 一致性接受此选项但会忽略它。设置为 `'background'` 时，原生传输可能在应用挂起后继续。但是，如果应用被终止或重新启动，JavaScript 的 `DownloadTask` 实例不会被恢复，因此其 Promise、进度回调和取消状态仅在原始 JS 运行时仍存活时可用。默认值：`'background'` |
| signal(optional) | [AbortSignal](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal) | 用于取消下载的 AbortSignal。 |

### `DownloadTaskState`

支持平台：Android、iOS、tvOS。

字面量类型：`string`

表示下载任务的当前状态。

可接受的值为：`'idle'` | `'active'` | `'paused'` | `'completed'` | `'cancelled'` | `'error'`

### `FileCanPreviewOptions`

支持平台：Android、iOS。

用于检查文件是否可以预览的选项。

| Property | Type | Description |
| --- | --- | --- |
| mimeType(optional) | `string` | 文件的 MIME 类型。Android 使用该值来为预览 intent 查找匹配的应用。如果省略，MIME 类型默认为文件的 `type` 属性。 |

### `FileCreateOptions`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| intermediates(optional) | `boolean` | 是否在中间目录不存在时创建它们。默认值：`false` |
| overwrite(optional) | `boolean` | 文件存在时是否覆盖它。默认值：`false` |

### `FileDigestAlgorithm`

支持平台：Android、iOS、tvOS。

字面量类型：`string`

用于计算文件摘要的算法。

可接受的值为：`'MD5'` | `'SHA-1'` | `'SHA-256'` | `'SHA-384'` | `'SHA-512'`

### `FileInfo`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| creationTime(optional) | `number` | 文件的创建时间，以自纪元起的毫秒数表示。如果 Android 版本早于 API 26，则返回 null。 |
| exists | `boolean` | 指示文件是否存在。 |
| md5(optional) | `string` | 已废弃：请改用 await file.digest('MD5')。当 `md5` 选项为真值时存在。包含文件的 MD5 哈希。 |
| modificationTime(optional) | `number` | 文件的最后修改时间，以自纪元起的毫秒数表示。 |
| size(optional) | `number` | 文件的大小，单位为字节。 |
| uri(optional) | `string` | 指向该文件的 URI。这与 `fileUri` 输入参数相同，并保留其 scheme（例如 `file://` 或 `content://`）。 |

### `FilePreviewCollectionOptions`

支持平台：Android、iOS。

用于选择 `File.preview()` 先显示哪个文件的选项。

| Property | Type | Description |
| --- | --- | --- |
| initialIndex(optional) | `number` | 要首先显示的文件索引，从 0 开始计数。必须位于提供的数组范围内。默认值：`0` |

### `FilePreviewOptions`

支持平台：Android、iOS。

用于预览单个文件的选项。

| Property | Type | Description |
| --- | --- | --- |
| mimeType(optional) | `string` | 文件的 MIME 类型。Android 使用该值来为预览 intent 查找匹配的应用。如果省略，MIME 类型默认为文件的 `type` 属性。 |
| title(optional) | `string` | 平台支持时，预览的可选显示标题。 |

### `FileWriteOptions`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| append(optional) | `boolean` | 是把内容追加到文件末尾，还是覆盖已有文件。默认值：`false` |
| encoding(optional) | [EncodingType](./filesystem.md#encodingtype) \| 'utf8' \| 'base64' | 写入文件时使用的编码格式。默认值：`FileSystem.EncodingType.UTF8` |

> **已废弃：** 请使用 `await file.digest('MD5')` 计算 MD5 摘要。

### `InfoOptions`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| md5(optional) | `boolean` | 已废弃：请改用 await file.digest('MD5')。是否返回文件的 MD5 哈希。默认值：`false` |

### `NetworkTaskSessionType`

支持平台：Android、iOS、tvOS。

字面量类型：`string`

iOS 上传和下载任务使用的原生 URL 会话模式。

可接受的值为：`'background'` | `'foreground'`

### `PathInfo`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| exists | `boolean` | 指示路径是否存在。存在时返回 true；路径不存在或没有读取权限时返回 false。 |
| isDirectory | `boolean \| null` | 指示路径是否为目录。路径存在时返回 true 或 false；否则返回 null。 |

### `PickFileGeneralOptions`

支持平台：Android、iOS、tvOS。

文件选择器调用所接受的共享选项。

| Property | Type | Description |
| --- | --- | --- |
| initialUri(optional) | `string` | 一个 URI，指向文件选择器打开时所在的初始文件夹。 |
| mimeTypes(optional) | `string \| string[]` | 可选取文档的 [MIME 类型](https://en.wikipedia.org/wiki/Media_type)。它也支持通配符，例如用 `'image/*'` 选择任意图片。要允许任意类型的文档，可以使用 `'*/*'`。默认值：`'*/*'` |
| multipleFiles(optional) | `boolean` | 允许在系统界面中选择多个文件。默认值：`false` |

### `PickMultipleFilesOptions`

支持平台：Android、iOS、tvOS。

选择多个文件的选项。

类型：[PickFileGeneralOptions](./filesystem.md#pickfilegeneraloptions)，并由以下属性扩展：

| Property | Type | Description |
| --- | --- | --- |
| multipleFiles | `true` | 允许在系统界面中选择多个文件。 |

### `PickMultipleFilesResult`

支持平台：Android、iOS、tvOS。

选择多个文件的结果类型。

成功选择返回 `{ result: File[], canceled: false }`。取消选择返回 `{ result: null, canceled: true }`。

类型：`object`，结构如下：

| Property | Type | Description |
| --- | --- | --- |
| canceled | `false` | 表示选择器已完成并选中了文件。 |
| result | [File[]](https://docs.expo.dev/versions/latest/sdk/filesystem.md#file) | 选中的文件。 |

或 `object`，结构如下：

| Property | Type | Description |
| --- | --- | --- |
| canceled | `true` | 表示用户未选择文件就取消了选择器。 |
| result | `null` | 选择器被取消时始终为 `null`。 |

### `PickSingleFileOptions`

支持平台：Android、iOS、tvOS。

选择单个文件的选项。

类型：[PickFileGeneralOptions](./filesystem.md#pickfilegeneraloptions)，并由以下属性扩展：

| Property | Type | Description |
| --- | --- | --- |
| multipleFiles(optional) | `false` | 使选择器保持单文件模式。选择单个文件时省略此属性或将其设置为 `false`。默认值：`false` |

### `PickSingleFileResult`

支持平台：Android、iOS、tvOS。

选择单个文件的结果类型。

成功选择返回 `{ result: File, canceled: false }`。取消选择返回 `{ result: null, canceled: true }`。

类型：`object`，结构如下：

| Property | Type | Description |
| --- | --- | --- |
| canceled | `false` | 表示选择器已完成并选中了文件。 |
| result | [File](./filesystem.md#file) | 选中的文件。 |

或 `object`，结构如下：

| Property | Type | Description |
| --- | --- | --- |
| canceled | `true` | 表示用户未选择文件就取消了选择器。 |
| result | `null` | 选择器被取消时始终为 `null`。 |

### `RelocationOptions`

支持平台：Android、iOS、tvOS。

移动或复制文件和目录的选项。

| Property | Type | Description |
| --- | --- | --- |
| overwrite(optional) | `boolean` | 目标存在时是否覆盖它。默认值：`false` |

### `UploadOptions`

支持平台：Android、iOS、tvOS。

上传操作的选项。

| Property | Type | Description |
| --- | --- | --- |
| fieldName(optional) | `string` | 在 multipart 上传中该文件的字段名。默认值：`'file'` |
| headers(optional) | `Record<string, string>` | 请求中包含的自定义 headers。 |
| httpMethod(optional) | `'POST' \| 'PUT' \| 'PATCH'` | 要使用的 HTTP 方法。默认值：`'POST'` |
| mimeType(optional) | `string` | 文件的 MIME 类型。 |
| onProgress(optional) | (data: [UploadProgress](./filesystem.md#uploadprogress)) => void | 上传进度更新的回调。注意：对于 multipart 上传，报告的字节数可能除文件内容外还包含 multipart 框架开销（boundary 字符串、headers、表单参数）。 |
| parameters(optional) | `Record<string, string>` | 在 multipart 上传中包含的额外表单参数。 |
| sessionType(optional) | [NetworkTaskSessionType](./filesystem.md#networktasksessiontype) | 支持平台：iOS。决定 iOS 原生会话是否应在后台继续。设置为 `'background'` 时，原生传输可能在应用挂起后继续。但是，如果应用被终止或重新启动，JavaScript 的 `UploadTask` 实例不会被恢复，因此其 Promise、进度回调和取消状态仅在原始 JS 运行时仍存活时可用。默认值：`'background'` |
| signal(optional) | [AbortSignal](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal) | 一个可用于取消上传的 `AbortSignal`。信号被中止时，上传会被取消，Promise 会以 `AbortError` 被拒绝。 |
| uploadType(optional) | [UploadType](./filesystem.md#uploadtype) | 上传操作的类型。默认值：`UploadType.BINARY_CONTENT` |

### `UploadProgress`

支持平台：Android、iOS、tvOS。

表示上传进度数据。

| Property | Type | Description |
| --- | --- | --- |
| bytesSent | `number` | 目前已发送的字节数。 |
| totalBytes | `number` | 要发送的总字节数。 |

### `UploadResult`

支持平台：Android、iOS、tvOS。

表示上传操作的结果。

| Property | Type | Description |
| --- | --- | --- |
| body | `string` | 以字符串表示的响应正文。 |
| headers | `Record<string, string>` | 响应 headers。 |
| status | `number` | HTTP 状态码。 |

### `UploadTaskState`

支持平台：Android、iOS、tvOS。

类型：[Exclude](https://www.typescriptlang.org/docs/handbook/utility-types.html#excludeuniontype-excludedmembers)<'idle' | 'active' | 'paused' | 'completed' | 'cancelled' | 'error', 'paused'\>

表示上传任务的当前状态。

### `WatchEvent`

支持平台：Android、iOS、tvOS。

描述文件系统监视器检测到的更改。

| Property | Type | Description |
| --- | --- | --- |
| nativeEventFlags(optional) | `number` | 用于高级场景的平台特定原始事件标志。在 Android 上：FileObserver 事件标志。在 iOS 上：DispatchSource.FileSystemEvent 标志。 |
| newTarget(optional) | `T` | 支持平台：Android。对于重命名事件，重命名后的新路径。当 MOVED_FROM 和 MOVED_TO 事件在防抖窗口内相互关联时填充。 |
| target | `T` | 发生更改的文件或目录。对于 `renamed` 事件，这是重命名之前的原始路径。 |
| type | [WatchEventType](./filesystem.md#watcheventtype) | 发生的更改类型。 |

### `WatchEventType`

支持平台：Android、iOS、tvOS。

字面量类型：`string`

触发监视器事件的更改类型。

-   `created` —— 创建了新的文件或目录
-   `modified` —— 文件内容或元数据发生了变化
-   `deleted` —— 文件或目录被移除
-   `renamed` —— 文件或目录被重命名或移动

可接受的值为：`'created'` | `'modified'` | `'deleted'` | `'renamed'`

### `WatchOptions`

支持平台：Android、iOS、tvOS。

用于配置文件系统监视器的选项。

| Property | Type | Description |
| --- | --- | --- |
| debounce(optional) | `number` | 用于把快速连续的多个事件合并为一次回调的防抖间隔，单位为毫秒。默认值：`100` |
| events(optional) | [WatchEventType[]](https://docs.expo.dev/versions/latest/sdk/filesystem.md#watcheventtype) | 限制哪些事件类型会触发回调。如果省略，则观察所有事件类型。在 iOS 上，目录监视器只提供目录本身发生变化的粗粒度通知，因此按子项级别的 `created`、`deleted` 或 `renamed` 事件进行过滤并不可靠。 |

### `WatchSubscription`

支持平台：Android、iOS、tvOS。

一个活跃文件系统监视器的句柄。调用 `remove()` 可停止监视并释放资源。

| Property | Type | Description |
| --- | --- | --- |
| remove | `() => void` | 停止监视更改并释放原生资源。调用此方法后，回调将不再被调用。 |

## 枚举

### `EncodingType`

支持平台：Android、iOS、tvOS。

#### `Base64`

`EncodingType.Base64 = "base64"`

二进制、基数为 64 的表示形式。

#### `UTF8`

`EncodingType.UTF8 = "utf8"`

标准编码格式。

### `FileMode`

支持平台：Android、iOS、tvOS。

指定打开文件句柄时的访问模式。

#### `ReadOnly`

`FileMode.ReadOnly = "r"`

以只读方式打开文件。光标位于文件开头。

#### `ReadWrite`

`FileMode.ReadWrite = "rw"`

以读写方式打开文件。光标位于文件开头。

> **注意**：此模式不能与 SAF（存储访问框架）的 `content://` URI 一起使用。

#### `WriteOnly`

`FileMode.WriteOnly = "w"`

以只写方式打开文件。光标位于文件开头。

#### `Append`

`FileMode.Append = "wa"`

以只写方式打开文件。光标位于文件末尾。

> **注意**：对于 SAF 文件，这是严格的仅追加模式。光标无法移动；调用 `seek()` 不会产生效果。

#### `Truncate`

`FileMode.Truncate = "wt"`

以只写方式打开文件，并把文件截断为零长度（清空内容）。

### `UploadType`

支持平台：Android、iOS、tvOS。

表示上传操作的类型。

#### `BINARY_CONTENT`

`UploadType.BINARY_CONTENT = 0`

二进制内容上传 —— 文件按原样作为请求正文上传。

#### `MULTIPART`

`UploadType.MULTIPART = 1`

Multipart 表单上传 —— 文件作为 multipart/form-data 请求的一部分上传。
