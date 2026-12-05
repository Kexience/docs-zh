---
source_url: https://docs.expo.dev/versions/latest/sdk/crypto
source_hash: sha256:056662318dcf69a47992450ee1bea4aa69c5bcd2f5b77e7ffa63df464719216c
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Crypto

一个用于加密操作的通用库。

Android、iOS、tvOS、Web，已包含在 Expo Go 中

推荐版本：~58.0.9

`expo-crypto` 让你能以与 Node.js 核心 `crypto` API 等价的方式对数据做哈希，并执行 AES 加密解密等加密操作。

## 安装

```sh
# npm
npx expo install expo-crypto

# yarn
yarn expo install expo-crypto

# pnpm
pnpm expo install expo-crypto

# bun
bun expo install expo-crypto
```

如果你是在[现有 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装，请确保已在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 用法

```jsx Basic Crypto usage
import { useEffect } from 'react';
import { StyleSheet, View, Text } from 'react-native';
import * as Crypto from 'expo-crypto';

export default function App() {
  useEffect(() => {
    (async () => {
      const digest = await Crypto.digestStringAsync(
        Crypto.CryptoDigestAlgorithm.SHA256,
        'GitHub stars are neat 🌟'
      );
      console.log('Digest: ', digest);
      /* Some crypto operation... */
    })();
  }, []);

  return (
    <View style={styles.container}>
      <Text>Crypto Module Example</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#fff',
    alignItems: 'center',
    justifyContent: 'center',
  },
});
```

### AES 加密与解密

```tsx Simple encryption / decryption
import { useEffect } from 'react';
import { StyleSheet, View, Text } from 'react-native';
import { AESEncryptionKey, aesEncryptAsync, aesDecryptAsync } from 'expo-crypto';

export default function App() {
  useEffect(() => {
    (async () => {
      const plaintext = 'Hello, world!';
      const plaintextBase64 = btoa(plaintext);

      const encryptionKey = await AESEncryptionKey.generate();
      const sealedData = await aesEncryptAsync(plaintextBase64, encryptionKey);
      const decryptedBase64 = await aesDecryptAsync(sealedData, encryptionKey, {
        output: 'base64',
      });

      const decrypted = atob(decryptedBase64);
      console.log('Decrypted: ', decrypted);
    })();
  }, []);

  return (
    <View style={styles.container}>
      <Text>Crypto Module Example</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#fff',
    alignItems: 'center',
    justifyContent: 'center',
  },
});
```

#### 加密数据并保存到文件

```ts example.ts
import { AESEncryptionKey, aesEncryptAsync } from 'expo-crypto';
import { File, Paths } from 'expo-file-system';
import * as SecureStore from 'expo-secure-store';

async function encryptAndSaveData(plaintextData: Uint8Array) {
  // Generate encryption key
  const encryptionKey = await AESEncryptionKey.generate();

  // Encrypt data
  const sealedData = await aesEncryptAsync(plaintextData, encryptionKey);
  const encryptedBytes = await sealedData.combined();

  // Store encryption key
  const keyHex = await encryptionKey.encoded('hex');
  await SecureStore.setItemAsync('aes-encryption-key', keyHex);

  // Save encrypted file
  const file = new File(Paths.cache, 'encrypted.dat');
  file.create({ overwrite: true });
  await file.write(encryptedBytes);
}
```

#### 加载文件并解密数据

```ts example.ts
import { AESEncryptionKey, AESSealedData, aesDecryptAsync } from 'expo-crypto';
import { File, Paths } from 'expo-file-system';
import * as SecureStore from 'expo-secure-store';

async function loadAndDecryptData(): Promise<Uint8Array | null> {
  // Load encryption key
  const keyHex = await SecureStore.getItemAsync('aes-encryption-key');
  if (!keyHex) {
    return null;
  }
  const encryptionKey = await AESEncryptionKey.import(keyHex, 'hex');

  // Load encrypted file
  const file = new File(Paths.cache, 'encrypted.dat');
  if (!file.exists) {
    return null;
  }
  const encryptedBytes = await file.bytes();
  const sealedData = AESSealedData.fromCombined(encryptedBytes);

  // Decrypt data
  const plaintextBytes = await aesDecryptAsync(data, encryptionKey);
  return plaintextBytes;
}
```

## API

```js
import * as Crypto from 'expo-crypto';
```

## 类

### `AESEncryptionKey`

支持平台：Android、iOS、tvOS、Web。

类型：Class extends `EncryptionKey`

表示可用于加密和解密操作的 AES 加密密钥。该类提供了生成、导入和导出密钥的方法。

AESEncryptionKey 属性

### `size`

支持平台：Android、iOS、tvOS、Web。

类型：[AESKeySize](./crypto.md#aeskeysize)

加密密钥的位数（128、192 或 256）。

AESEncryptionKey 方法

### `bytes()`

支持平台：Android、iOS、tvOS、Web。

以字节数组形式获取密钥。由于使用了 [`SubtleCrypto` `exportKey`](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/exportKey) API，该操作是异步的。

返回：`Promise<Uint8Array<ArrayBufferLike>>`

一个 promise，会解析为密钥的字节数组表示。

### `encoded(encoding)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `encoding` | `'base64' \| 'hex'` | 要使用的编码格式（'hex' 或 'base64'）。 |

  

以指定格式的字符串形式获取编码后的密钥。由于使用了 [`SubtleCrypto` `exportKey`](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/exportKey) API，该操作是异步的。

返回：`Promise<string>`

一个 promise，会解析为密钥的字符串表示。

### `generate(size)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `size`(optional) | [AESKeySize](./crypto.md#aeskeysize) | 密钥的位数（128、192 或 256）。默认为 256。 |

  

生成一个指定大小的新 AES 加密密钥。

返回：`Promise<EncryptionKey>`

一个 promise，会解析为一个 EncryptionKey 实例。

### `import(bytes)`

支持平台：Android、iOS、tvOS、Web。

重载 #1

| Parameter | Type | Description |
| --- | --- | --- |
| `bytes` | [Uint8Array](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array) | 以字节数组表示的密钥。 |

  

从字节数组导入加密密钥。会校验密钥的大小。

返回：`Promise<EncryptionKey>`

一个 promise，会解析为一个 `EncryptionKey` 实例。

### `import(hexString, encoding)`

支持平台：Android、iOS、tvOS、Web。

重载 #2

| Parameter | Type | Description |
| --- | --- | --- |
| `hexString` | `string` | 以字符串表示的密钥。 |
| `encoding` | `'base64' \| 'hex'` | 字符串中使用的编码（'hex' 或 'base64'）。 |

  

从字符串表示（hex 或 base64）导入加密密钥。会校验密钥的大小。

返回：`Promise<EncryptionKey>`

一个 promise，会解析为一个 `EncryptionKey` 实例。

### `AESSealedData`

支持平台：Android、iOS、tvOS、Web。

类型：Class extends `SealedData`

表示加密后的数据，包括密文、初始化向量和认证标签。该类提供了从多种格式创建 sealed data 并提取其各组成部分的方法。

AESSealedData 属性

### `combinedSize`

支持平台：Android、iOS、tvOS、Web。

只读 • 类型：`number`

组合数据（IV + 密文 + tag）的总字节数。

### `ivSize`

支持平台：Android、iOS、tvOS、Web。

只读 • 类型：`number`

初始化向量的字节数。

### `tagSize`

支持平台：Android、iOS、tvOS、Web。

只读 • 类型：[GCMTagByteLength](./crypto.md#gcmtagbytelength)

认证标签的字节数。

AESSealedData 方法

### `ciphertext(options)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `options` | `{ encoding: 'base64' \| 'bytes', includeTag: boolean }` | 控制是否包含认证标签以及输出编码的选项。 |

  

从 sealed data 中获取密文。

返回：`Promise<string | Uint8Array<ArrayBufferLike>>`

根据编码选项，密文为 `Uint8Array` 或 `base64` 字符串。

### `combined(encoding)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `encoding`(optional) | `'base64' \| 'bytes'` | 输出编码格式。默认为 `bytes`。 |

  

获取 IV、密文和 tag 的组合表示。

返回：`Promise<string | Uint8Array<ArrayBufferLike>>`

根据编码，组合数据为 `Uint8Array` 或 `base64` 字符串。

### `fromCombined(combined, config)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `combined` | [BinaryInput](./crypto.md#binaryinput) | 组合数据数组。提供字符串时，必须是 base64 编码的。 |
| `config`(optional) | [AESSealedDataConfig](./crypto.md#aessealeddataconfig) | 指定 IV 和 tag 长度的配置。 |

  

静态方法。从包含 IV、密文和 tag 的组合字节数组创建 SealedData 实例。

返回：`AESSealedData`

一个 SealedData 对象。

### `fromParts(iv, ciphertext, tag)`

支持平台：Android、iOS、tvOS、Web。

重载 #1

| Parameter | Type | Description |
| --- | --- | --- |
| `iv` | [BinaryInput](./crypto.md#binaryinput) | 初始化向量。提供字符串时，必须是 base64 编码的。 |
| `ciphertext` | [BinaryInput](./crypto.md#binaryinput) | 加密后的数据。不应包含 GCM tag。提供字符串时，必须是 base64 编码的。 |
| `tag` | [BinaryInput](./crypto.md#binaryinput) | 认证标签。提供字符串时，必须是 base64 编码的。 |

  

静态方法。从分开的 nonce、密文以及可选的 tag 创建 SealedData 实例。

返回：`AESSealedData`

一个 SealedData 对象。

### `fromParts(iv, ciphertextWithTag, tagLength)`

支持平台：Android、iOS、tvOS、Web。

重载 #2

| Parameter | Type | Description |
| --- | --- | --- |
| `iv` | [BinaryInput](./crypto.md#binaryinput) | 初始化向量。提供字符串时，必须是 base64 编码的。 |
| `ciphertextWithTag` | [BinaryInput](./crypto.md#binaryinput) | 追加了 GCM tag 的加密数据。提供字符串时，必须是 base64 编码的。 |
| `tagLength`(optional) | `number` | 认证标签的字节长度。默认为 16。 |

  

静态方法。从分开的 nonce、密文以及可选的 tag 创建 SealedData 实例。

返回：`AESSealedData`

一个 SealedData 对象。

### `iv(encoding)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `encoding`(optional) | `'base64' \| 'bytes'` | 输出编码格式。默认为 `bytes`。 |

  

从 sealed data 中获取初始化向量（nonce）。

返回：`Promise<string | Uint8Array<ArrayBufferLike>>`

根据编码，初始化向量为 `Uint8Array` 或 `base64` 字符串。

### `tag(encoding)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `encoding`(optional) | `'base64' \| 'bytes'` | 输出编码格式。默认为 `bytes`。 |

  

从 sealed data 中获取认证标签。

返回：`Promise<string | Uint8Array<ArrayBufferLike>>`

根据编码，认证标签为 `Uint8Array` 或 `base64` 字符串。

## 方法

### `Crypto.aesDecryptAsync(sealedData, key, options)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `sealedData` | [AESSealedData](./crypto.md#aessealeddata) | 要解密的数据。 |
| `key` | [AESEncryptionKey](./crypto.md#aesencryptionkey) | 用于解密的密钥。 |
| `options`(optional) | [AESDecryptOptions](./crypto.md#aesdecryptoptions) | 解密选项，包括输出编码和附加数据。 |

  

使用指定的密钥和选项解密给定的 sealed data。

返回：`Promise<string | Uint8Array<ArrayBufferLike>>`

一个 promise，会解析为解密后的数据缓冲区或字符串，取决于编码选项。

### `Crypto.aesEncryptAsync(plaintext, key, options)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `plaintext` | [BinaryInput](./crypto.md#binaryinput) | 要加密的数据。提供字符串时，必须是 base64 编码的。 |
| `key` | [AESEncryptionKey](./crypto.md#aesencryptionkey) | 要使用的加密密钥。 |
| `options`(optional) | [AESEncryptOptions](./crypto.md#aesencryptoptions) | 可选的加密参数，包括 nonce、tag 长度和附加数据。默认值：`{}` |

  

使用指定的密钥以 AES-GCM 加密给定的明文。

返回：`Promise<AESSealedData>`

一个 promise，会解析为一个包含加密数据的 SealedData 实例。

### `Crypto.digest(algorithm, data)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `algorithm` | [CryptoDigestAlgorithm](./crypto.md#cryptodigestalgorithm) | 用于把一块数据转换为定长输出的加密哈希函数。 |
| `data` | `BufferSource` | 用于生成摘要的值。 |

  

`Crypto` 的 `digest()` 方法会用提供的摘要 `algorithm` 对传入的 `TypedArray` 字节 `data` 生成摘要。摘要是由某种可变长度输入推导出的短定长值。**加密摘要**应具备_抗碰撞性_，也就是说很难生成多个摘要值相同的输入。在 Web 上，该方法只能从安全源（HTTPS）调用，否则会抛出错误。

返回：`Promise<ArrayBuffer>`

一个 Promise，会兑现为代表哈希后输入的 ArrayBuffer。

示例

```ts
const array = new Uint8Array([1, 2, 3, 4, 5]);
const digest = await Crypto.digest(Crypto.CryptoDigestAlgorithm.SHA512, array);
console.log('Your digest: ' + digest);
```

### `Crypto.digestStringAsync(algorithm, data, options)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `algorithm` | [CryptoDigestAlgorithm](./crypto.md#cryptodigestalgorithm) | 用于把一块数据转换为定长输出的加密哈希函数。 |
| `data` | `string` | 用于生成摘要的值。 |
| `options`(optional) | [CryptoDigestOptions](./crypto.md#cryptodigestoptions) | 摘要字符串的格式。默认为：`CryptoDigestOptions.HEX`。 |

  

`Crypto` 的 `digestStringAsync()` 方法会用提供的摘要 `algorithm` 对传入的 `data` 字符串生成摘要。摘要是由某种可变长度输入推导出的短定长值。**加密摘要**应具备_抗碰撞性_，也就是说很难生成多个摘要值相同的输入。你可以把返回的字符串格式指定为 `CryptoEncoding` 之一。默认情况下，解析出的值会被格式化为 `HEX` 字符串。在 Web 上，该方法只能从安全源（HTTPS）调用，否则会抛出错误。

返回：`Promise<string>`

返回一个 Promise，会兑现为表示哈希后输入的值。

示例

```ts
const digest = await Crypto.digestStringAsync(
  Crypto.CryptoDigestAlgorithm.SHA512,
  '🥓 Easy to Digest! 💙'
);
```

### `Crypto.getRandomBytes(byteCount)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `byteCount` | `number` | 一个 `0` 到 `1024` 范围内的数字。其他任何值都会抛出 `TypeError`。 |

  

使用原生实现生成完全随机的字节。`byteCount` 属性是一个 `number`，表示要以 `Uint8Array` 形式生成的字节数。在开发期间会回退到 `Math.random`，以避免 React Native Debugger 出现问题。

返回：`Uint8Array`

一个随机字节数组，长度与 `byteCount` 相同。

### `Crypto.getRandomBytesAsync(byteCount)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `byteCount` | `number` | 一个 `0` 到 `1024` 范围内的数字。其他任何值都会抛出 `TypeError`。 |

  

使用原生实现生成完全随机的字节。`byteCount` 属性是一个 `number`，表示要以 `Uint8Array` 形式生成的字节数。

返回：`Promise<Uint8Array<ArrayBufferLike>>`

一个 promise，会兑现为长度与 `byteCount` 相同的随机字节数组。

### `Crypto.getRandomValues(typedArray)`

支持平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `typedArray` | `T` | 一个基于整数的 [`TypedArray`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/TypedArray)，用于填充加密安全的随机值。它会就地修改传入的数组。 |

  

`Crypto` 的 `getRandomValues()` 方法会用加密安全的随机值填充传入的 `TypedArray`。

返回：`T`

填充了加密安全随机值的输入数组。

示例

```ts
const byteArray = new Uint8Array(16);
Crypto.getRandomValues(byteArray);
console.log('Your lucky bytes: ' + byteArray);
```

### `Crypto.randomUUID()`

支持平台：Android、iOS、tvOS、Web。

`randomUUID()` 方法会基于 V4 UUID 规范（RFC4122）返回唯一标识符。它使用加密安全的随机值来生成 UUID。

返回：`string`

一个包含新生成的 UUIDv4 标识符的字符串

示例

```ts
const UUID = Crypto.randomUUID();
console.log('Your UUID: ' + UUID);
```

## 接口

### `AESDecryptOptions`

支持平台：Android、iOS、tvOS、Web。

解密过程的选项。

| Property | Type | Description |
| --- | --- | --- |
| additionalData(optional) | [BinaryInput](./crypto.md#binaryinput) | 用于 GCM 模式的附加认证数据（AAD）。以字符串形式提供时，必须是 base64 编码的。 |
| output(optional) | `'base64' \| 'bytes'` | 解密后数据的输出格式。默认值：`'bytes'` |

### `AESEncryptOptions`

支持平台：Android、iOS、tvOS、Web。

加密过程的选项。

| Property | Type | Description |
| --- | --- | --- |
| additionalData(optional) | [BinaryInput](./crypto.md#binaryinput) | 用于 GCM 模式的附加认证数据（AAD）。以字符串形式提供时，必须是 base64 编码的。 |
| nonce(optional) | [GCMNonceParam](./crypto.md#gcmnonceparam) | nonce 生成的参数。 |
| tagLength(optional) | [GCMTagByteLength](./crypto.md#gcmtagbytelength) | 支持平台：Android、Web。认证标签的字节长度。注意：在 Apple 平台上该选项会被忽略，tag 始终为 16 字节。默认值：`16` |

### `AESSealedDataConfig`

支持平台：Android、iOS、tvOS、Web。

从组合格式解析 sealed data 的配置。

| Property | Type | Description |
| --- | --- | --- |
| ivLength(optional) | `number` | 初始化向量的字节长度。默认值：`12` |
| tagLength(optional) | [GCMTagByteLength](./crypto.md#gcmtagbytelength) | 认证标签的字节长度。默认值：`16` |

## 类型

### `BinaryInput`

支持平台：Android、iOS、tvOS、Web。

字面量类型：`union`

表示可由 AES API 处理的二进制输入数据。以字符串形式提供时，必须是 base64 编码的。

可接受的值为：`string` | [Uint8Array](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array) | [ArrayBuffer](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ArrayBuffer)

### `CryptoDigestOptions`

支持平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| encoding | [CryptoEncoding](./crypto.md#cryptoencoding) | 摘要返回时使用的格式。 |

### `Digest`

支持平台：Android、iOS、tvOS、Web。

类型：`string`

### `GCMNonceParam`

支持平台：Android、iOS、tvOS、Web。

加密期间 nonce（初始化向量）的配置。既可以指定要生成的 IV 字节长度，也可以直接提供 IV。

类型：`object`，结构如下：

| Property | Type | Description |
| --- | --- | --- |
| length(optional) | `number` | 要生成的 nonce 字节长度。默认值：`12` |

或 `object`，结构如下：

| Property | Type | Description |
| --- | --- | --- |
| bytes | [BinaryInput](./crypto.md#binaryinput) | 提供的 nonce 字节。 |

### `GCMTagByteLength`

支持平台：Android、iOS、tvOS、Web。

字面量类型：`number`

GCM 认证标签的字节长度，是一个安全参数。AES-GCM 规范建议它应为 16、15、14、13 或 12 字节，不过在部分应用中 8 或 4 字节也可能可接受。更多指导参见 NIST 出版物《Recommendation for Block Cipher Modes of Operation》的[附录 C](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf)。

默认且推荐的值为 16。在 Apple 平台上，加密时唯一支持的值是 16。

可接受的值为：`'16'` | `'15'` | `'14'` | `'13'` | `'12'` | `'8'` | `'4'`

## 枚举

### `AESKeySize`

支持平台：Android、iOS、tvOS、Web。

以位为单位的 AES 密钥大小。

#### `AES128`

`AESKeySize.AES128 = 128`

128 位 AES 密钥

#### `AES192`

支持平台：Android、Apple。

`AESKeySize.AES192 = 192`

192 位 AES 密钥。在 Web 上不受支持。

#### `AES256`

`AESKeySize.AES256 = 256`

256 位 AES 密钥

### `CryptoDigestAlgorithm`

支持平台：Android、iOS、tvOS、Web。

[`Cryptographic hash function`](https://developer.mozilla.org/en-US/docs/Glossary/Cryptographic_hash_function)（加密哈希函数）

#### `MD2`

支持平台：iOS。

`CryptoDigestAlgorithm.MD2 = "MD2"`

`128` 位。

#### `MD4`

支持平台：iOS。

`CryptoDigestAlgorithm.MD4 = "MD4"`

`128` 位。

#### `MD5`

支持平台：Android、iOS。

`CryptoDigestAlgorithm.MD5 = "MD5"`

`128` 位。

#### `SHA1`

`CryptoDigestAlgorithm.SHA1 = "SHA-1"`

`160` 位。

#### `SHA256`

`CryptoDigestAlgorithm.SHA256 = "SHA-256"`

`256` 位。抗碰撞。

#### `SHA384`

`CryptoDigestAlgorithm.SHA384 = "SHA-384"`

`384` 位。抗碰撞。

#### `SHA512`

`CryptoDigestAlgorithm.SHA512 = "SHA-512"`

`512` 位。抗碰撞。

### `CryptoEncoding`

支持平台：Android、iOS、tvOS、Web。

#### `BASE64`

`CryptoEncoding.BASE64 = "base64"`

带尾部填充。不折行。末尾没有换行符。

#### `HEX`

`CryptoEncoding.HEX = "hex"`

## 错误码

| Code | Description |
| --- | --- |
| `ERR_CRYPTO_UNAVAILABLE` | **仅 Web。** 对 WebCrypto API 的访问仅限于安全源（localhost/https）。 |
| `ERR_CRYPTO_DIGEST` | 提供了无效的编码类型。 |
