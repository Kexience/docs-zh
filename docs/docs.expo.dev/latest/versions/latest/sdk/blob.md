---
source_url: https://docs.expo.dev/versions/latest/sdk/blob
source_hash: sha256:d9973abf0723cbc7005b011c34047cd2f98b3ea7c9a51f524ab27f438f45491c
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Blob

面向 React Native 的、符合 Web 标准的 Blob 实现。

Android、iOS、Web，包含在 Expo Go 中

`expo-blob` 为 React Native 提供了一个符合 Web 标准的 Blob 实现，性能更优，并且能在所有平台上表现一致。相比从 `react-native` 导出的实现，它更可靠——`react-native` 的 Blob 在 `slice()` 方法及其他 Web API 特性上存在限制。

## 安装

```sh
# npm
npx expo install expo-blob

# yarn
yarn expo install expo-blob

# pnpm
pnpm expo install expo-blob

# bun
bun expo install expo-blob
```

如果要在[已有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 用法

### 基本的 blob 创建

```typescript
import { Blob } from 'expo-blob';

// Create an empty blob
const emptyBlob = new Blob();

// Create a blob from text
const textBlob = new Blob(['Hello, World!'], { type: 'text/plain' });

// Create a blob from binary data
const binaryBlob = new Blob([new Uint8Array([1, 2, 3, 4])], {
  type: 'application/octet-stream',
});

// Create a blob from mixed content
const mixedBlob = new Blob(
  [
    'Text content',
    new Uint8Array([65, 66, 67]), // ABC in ASCII
    'More text',
  ],
  { type: 'text/plain' }
);
```

### Blob 属性

```typescript
const blob = new Blob(['Hello, World!'], { type: 'text/plain' });

console.log(blob.size); // 13 (bytes)
console.log(blob.type); // "text/plain"
```

### 读取 blob 内容

```typescript
const blob = new Blob(['Hello, World!'], { type: 'text/plain' });

// Read as text
const text = await blob.text();
console.log(text); // "Hello, World!"

// Read as bytes
const bytes = await blob.bytes();
console.log(bytes); // Uint8Array(13) [72, 101, 108, 108, 111, 44, 32, 87, 111, 114, 108, 100, 33]

// Read as ArrayBuffer
const arrayBuffer = await blob.arrayBuffer();
console.log(arrayBuffer); // ArrayBuffer(13)
```

### 切分 blobs

```typescript
const blob = new Blob(['Hello, World!'], { type: 'text/plain' });

// Slice from position 0 to 5
const slice1 = blob.slice(0, 5);
console.log(await slice1.text()); // "Hello"

// Slice from position 7 to end
const slice2 = blob.slice(7);
console.log(await slice2.text()); // "World!"

// Slice with custom type
const slice3 = blob.slice(0, 5, 'text/html');
console.log(slice3.type); // "text/html"
```

### 流式传输

```typescript
const blob = new Blob(['Large content...'], { type: 'text/plain' });

// Create a readable stream
const stream = blob.stream();
const reader = stream.getReader();

// Read chunks
while (true) {
  const { done, value } = await reader.read();
  if (done) break;
  console.log('Chunk:', value);
}
```

## API

## 类

### `Blob`

支持的平台：Android、iOS、Web。

Blob 属性

### `size`

支持的平台：Android、iOS、Web。

只读 • 类型：`number`

`Blob` 的大小，单位为字节。

### `type`

支持的平台：Android、iOS、Web。

只读 • 类型：`string`

`Blob` 的 MIME 类型；如果无法确定类型，则为空字符串。

Blob 方法

### `arrayBuffer()`

支持的平台：Android、iOS、Web。

返回：`Promise<ArrayBuffer>`

一个 Promise，解析结果为 `Blob` 的二进制数据，形式为 `ArrayBuffer`。

### `bytes()`

支持的平台：Android、iOS、Web。

返回：`Promise<Uint8Array<ArrayBufferLike>>`

一个 Promise，解析结果为 `Blob` 的二进制数据，形式为 `Uint8Array`。

### `slice(start, end, contentType)`

支持的平台：Android、iOS、Web。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `start`（可选） | `number` | 起始字节索引（含），以有符号 32 位整数表示（最大 2^31 - 1）。 |
| `end`（可选） | `number` | 结束字节索引（不含），以有符号 32 位整数表示（最大 2^31 - 1）。 |
| `contentType`（可选） | `string` | 新 `Blob` 的 MIME 类型。若未提供，默认为空字符串。 |

  

返回：`Blob`

一个新的 `Blob` 对象，包含源 `Blob` 中指定字节范围内的数据。

### `stream()`

支持的平台：Android、iOS、Web。

> **注意**：当前实现在开始流式传输之前，会将整个 `Blob` 加载到内存中。

返回：`ReadableStream`

`Blob` 数据的 `ReadableStream`。

### `text()`

支持的平台：Android、iOS、Web。

返回：`Promise<string>`

一个 Promise，解析结果为 `Blob` 的全部内容，形式为 UTF-8 字符串。

## 类型

### `BlobPart`

支持的平台：Android、iOS、Web。

字面量类型：`union`

表示 `Blob` 的一部分。可以是 `string`、`ArrayBuffer`、`ArrayBufferView` 或另一个 `Blob`。

可取的值为：`string` | [ArrayBuffer](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ArrayBuffer) | `ArrayBufferView` | [Blob](./blob.md#blob)
