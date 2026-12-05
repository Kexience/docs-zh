---
source_url: https://docs.expo.dev/versions/latest/sdk/clipboard
source_hash: sha256:1933e0666520176549cb475b6f81460af9366e77cd3d08fda9acabe28c986673
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Clipboard

一个可用于读取和设置剪贴板内容的通用库。

Android、iOS、Web，已包含在 Expo Go 中

推荐版本：~58.0.4

`expo-clipboard` 提供了在 Android、iOS 和 Web 上读取和设置剪贴板内容的接口。

## 安装

```sh
# npm
npx expo install expo-clipboard

# yarn
yarn expo install expo-clipboard

# pnpm
pnpm expo install expo-clipboard

# bun
bun expo install expo-clipboard
```

如果你是在[现有 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装，请确保已在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 用法

```tsx Clipboard
import { useState } from 'react';
import { View, Text, Button, StyleSheet } from 'react-native';
import * as Clipboard from 'expo-clipboard';

export default function App() {
  const [copiedText, setCopiedText] = useState('');

  const copyToClipboard = async () => {
    await Clipboard.setStringAsync('hello world');
  };

  const fetchCopiedText = async () => {
    const text = await Clipboard.getStringAsync();
    setCopiedText(text);
  };

  return (
    <View style={styles.container}>
      <Button title="Click here to copy to Clipboard" onPress={copyToClipboard} />
      <Button title="View copied text" onPress={fetchCopiedText} />
      <Text style={styles.copiedText}>{copiedText}</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
  },
  copiedText: {
    marginTop: 10,
    color: 'red',
  },
});
```

## 把剪贴板内容标记为敏感（Android）

当你复制密码、一次性密码（OTP）、访问令牌、支付信息或可识别个人身份的信息（PII）等敏感数据时，请在 `setStringAsync` 和 `setImageAsync` 中设置 `android.isSensitive`。

设置 `android.isSensitive: true` 会依据 Android 关于[剪贴板安全处理](https://developer.android.com/privacy-and-security/risks/secure-clipboard-handling#flag-sensitive-data)的指引，把剪贴板内容标记为敏感。这有助于：

-   混淆键盘显示的剪贴板预览
-   在 Android 13 及更高版本上隐藏剪贴板预览浮层
-   减少被旁人偷看而意外泄露的风险

```ts
import * as Clipboard from 'expo-clipboard';

// Sensitive text
await Clipboard.setStringAsync('my-secret-token', {
  android: { isSensitive: true },
});

// Sensitive image
await Clipboard.setImageAsync(base64Image, {
  android: { isSensitive: true },
});
```

## API

```ts
import * as Clipboard from 'expo-clipboard';
```

> 在 Web 上，该模块使用 [`AsyncClipboard` API](https://developer.mozilla.org/en-US/docs/Web/API/Clipboard_API)，它在不同浏览器上的行为可能不同，也可能未被完全支持。尤其在 WebKit 上存在一个问题，会导致该 API 无法在异步代码中使用。[点击此处了解详情](https://bugs.webkit.org/show_bug.cgi?id=222262)。

## 组件

### `ClipboardPasteButton`

支持平台：Android、iOS、Web。

类型：React.Element<[ClipboardPasteButtonProps](./clipboard.md#clipboardpastebuttonprops)\>

该组件会在屏幕上显示 `UIPasteControl` 按钮。这样无需向用户请求权限，就能从剪贴板粘贴内容。

只有当 [`Clipboard.isPasteButtonAvailable`](./clipboard.md#ispastebuttonavailable) 为 `true` 时，才应尝试渲染该组件。如果不可用，该组件不会渲染任何内容，并且在开发模式下（`__DEV__ === true`）你会收到一条警告。

该组件的属性继承自 `View`；不过你不应尝试通过 `style` 属性设置 `backgroundColor`、`color` 或 `borderRadius`。Apple 限制了对该视图的自定义。你应改用 backgroundColor 和 foregroundColor 属性来设置按钮的颜色，用 cornerStyle 属性来更改圆角半径，用 displayMode 属性来更改图标和文字的外观。“Paste” 这个词和图标都不可编辑。

请务必通过 style 属性设置 height 和 width，因为缺少这些样式，按钮不会出现在屏幕上。

> **另见：** [Apple 文档](https://developer.apple.com/documentation/uikit/uipastecontrol)，了解更多细节。

ClipboardPasteButtonProps

### `acceptedContentTypes`

支持平台：Android、iOS、Web。

可选 • 类型：[AcceptedContentType[]](https://docs.expo.dev/versions/latest/sdk/clipboard.md#acceptedcontenttype) • 默认值：`['plain-text', 'image']`

会让按钮变为可用状态的内容类型数组。

> 不要同时包含 `plain-text` 和 `html`，因为这样会导致所有文本都被当作 `html` 处理。

### `backgroundColor`

支持平台：Android、iOS、Web。

可选 • 字面量类型：`union`

按钮的 backgroundColor。保持默认值可以让颜色跟随系统主题设置调整。

可接受的值为：`string` | `null`

### `cornerStyle`

支持平台：Android、iOS、Web。

可选 • 字面量类型：`union` • 默认值：`'capsule'`

按钮的 cornerStyle。

> **另见：** [Apple 文档](https://developer.apple.com/documentation/uikit/uibutton/configuration/cornerstyle)，了解更多细节。

可接受的值为：[CornerStyleType](./clipboard.md#cornerstyletype) | `null`

### `displayMode`

支持平台：Android、iOS、Web。

可选 • 字面量类型：`union` • 默认值：`'iconAndLabel'`

按钮的 displayMode。

> **另见：** [Apple 文档](https://developer.apple.com/documentation/uikit/uipastecontrol/displaymode)，了解更多细节。

可接受的值为：[DisplayModeType](./clipboard.md#displaymodetype) | `null`

### `foregroundColor`

支持平台：Android、iOS、Web。

可选 • 字面量类型：`union` • 默认值：`'white'`

按钮的 foregroundColor。

可接受的值为：`string` | `null`

### `imageOptions`

支持平台：Android、iOS、Web。

可选 • 字面量类型：`union`

从剪贴板粘贴图片时使用的选项。

可接受的值为：[GetImageOptions](./clipboard.md#getimageoptions) | `null`

### `onPress`

支持平台：Android、iOS、Web。

类型：(data: [PasteEventPayload](./clipboard.md#pasteeventpayload)) => void

在粘贴操作有结果时调用的回调。检查 `type` 属性可以判断所粘贴数据的类型。

可以是 `text` 或 `image` 之一。

示例

```ts
onPress={(data) => {
    if (data.type === 'image') {
      setImageData(data);
   } else {
      setTextData(data);
    }
  }}
```

### `style`

支持平台：Android、iOS、Web。

可选 • 类型：StyleProp<[Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<[ViewStyle](https://reactnative.dev/docs/view-style-props), 'backgroundColor' | 'borderRadius' | 'color'\>\>

应用于按钮的自定义样式。不应包含 `backgroundColor`、`borderRadius` 或 `color` 属性。

#### 继承的属性

-   [ViewProps](https://reactnative.dev/docs/view#props)

## 常量

### `isPasteButtonAvailable`

支持平台：Android、iOS、Web。

类型：`boolean`

决定 `ClipboardPasteButton` 是否可用的属性。

这要求用户设备至少运行 iOS 16。

如果该组件可用则为 `true`，否则为 `false`。

## 方法

### `getImageAsync(options)`

支持平台：Android、iOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `options` | [GetImageOptions](./clipboard.md#getimageoptions) | 一个 `GetImageOptions` 对象，用于指定图片的目标格式。 |

  

从用户剪贴板中获取图片，并以指定格式返回。在 Web 上调用该方法会提示用户授予你的应用“查看复制到剪贴板的文本和图片”的权限。

注意：在 iOS 16 及更高版本上，如果用户拒绝粘贴权限，该方法会返回 null。由于 iOS 平台的限制，无法区分剪贴板中没有图片和权限被拒绝这两种情况。

返回：`Promise<ClipboardImage | null>`

如果剪贴板中有图片，promise 会解析为包含图片 base64 字符串和元数据的 [`ClipboardImage`](./clipboard.md#clipboardimage) 对象；否则解析为 `null`（包括权限被拒绝的情况）。

示例

```tsx
const img = await Clipboard.getImageAsync({ format: 'png' });
// ...
<Image source={{ uri: img?.data }} style={{ width: 200, height: 200 }} />
```

### `getStringAsync(options)`

支持平台：Android、iOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `options`(optional) | [GetStringOptions](./clipboard.md#getstringoptions) | 用于获取剪贴板内容的选项。默认值：`{}` |

  

获取用户剪贴板的内容。在 Web 上调用该方法会提示用户授予你的应用“查看复制到剪贴板的文本和图片”的权限。

注意：在 iOS 16 及更高版本上，如果用户拒绝粘贴权限，该方法会返回空字符串。由于 iOS 平台的限制，无法区分剪贴板为空和权限被拒绝这两种情况。

返回：`Promise<string>`

一个 promise，会解析为剪贴板的内容；如果剪贴板为空或权限被拒绝，则解析为空字符串。

### `getUrlAsync()`

支持平台：iOS、macOS。

从用户剪贴板中获取 URL。

注意：在 iOS 16 及更高版本上，如果用户拒绝粘贴权限，该方法会返回 null。由于 iOS 平台的限制，无法区分剪贴板中没有 URL 和权限被拒绝这两种情况。

返回：`Promise<string | null>`

一个 promise，会兑现为剪贴板中的 URL；如果没有 URL 或权限被拒绝，则为 null。

### `hasImageAsync()`

支持平台：Android、iOS、Web。

返回剪贴板中是否有图片内容。

在 Web 上，这需要用户授予你的应用“查看复制到剪贴板的文本和图片”的权限。

返回：`Promise<boolean>`

一个 promise，如果剪贴板中有图片内容则兑现为 `true`，否则解析为 `false`。

### `hasStringAsync()`

支持平台：Android、iOS、Web。

返回剪贴板中是否有文本内容。对于纯文本和富文本（例如 HTML）都返回 true。

在 Web 上，这需要用户授予你的应用“查看复制到剪贴板的文本和图片”的权限。

返回：`Promise<boolean>`

一个 promise，如果剪贴板中有文本内容则兑现为 `true`，否则解析为 `false`。

### `hasUrlAsync()`

支持平台：iOS、macOS。

返回剪贴板中是否有 URL 内容。

返回：`Promise<boolean>`

一个 promise，如果剪贴板中有 URL 内容则兑现为 `true`，否则解析为 `false`。

### `setImageAsync(base64Image, options)`

支持平台：Android、iOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `base64Image` | `string` | 编码为 base64 字符串的图片，不带 MIME 类型。 |
| `options`(optional) | [SetImageOptions](./clipboard.md#setimageoptions) | 用于设置剪贴板内容的选项。默认值：`{}` |

  

在用户剪贴板中设置一张图片。

返回：`Promise<void>`

示例

```tsx
const result = await ImagePicker.launchImageLibraryAsync({
  mediaTypes: ImagePicker.MediaTypeOptions.Images,
  base64: true,
});
await Clipboard.setImageAsync(result.base64);
```

### `setStringAsync(text, options)`

支持平台：Android、iOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `text` | `string` | 要保存到剪贴板的字符串。 |
| `options`(optional) | [SetStringOptions](./clipboard.md#setstringoptions) | 用于设置剪贴板内容的选项。默认值：`{}` |

  

设置用户剪贴板的内容。

返回：`Promise<boolean>`

在 Web 上，它返回的 promise 会兑现为一个布尔值，表示字符串是否已保存到用户剪贴板。在 iOS 和 Android 上，promise 始终解析为 `true`。

### `setUrlAsync(url)`

支持平台：iOS、macOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `url` | `string` | 要保存到剪贴板的 URL。 |

  

在用户剪贴板中设置一个 URL。

该函数的行为与 [`setStringAsync()`](./clipboard.md#setstringasynctext-options) 相同，只是它会把剪贴板内容类型设为 URL。这可以让你的应用或其他应用知道剪贴板中包含 URL，并据此处理。

返回：`Promise<void>`

## 事件订阅

### `addClipboardListener(listener)`

支持平台：Android、iOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `listener` | (event: [ClipboardEvent](./clipboard.md#clipboardevent)) => void | 监听器被触发时要执行的回调。回调会接收单个参数，该参数是一个包含剪贴板内容信息的对象。 |

  

添加一个监听器，在用户剪贴板内容发生变化时触发。该方法在 Web 和 macOS 上是空操作。

返回：`EventSubscription`

示例

```typescript
Clipboard.addClipboardListener(({ contentTypes }: ClipboardEvent) => {
  if (contentTypes.includes(Clipboard.ContentType.PLAIN_TEXT)) {
    Clipboard.getStringAsync().then(content => {
      alert('Copy pasta! Here\'s the string that was copied: ' + content)
    });
  } else if (contentTypes.includes(Clipboard.ContentType.IMAGE)) {
    alert('Yay! Clipboard contains an image');
  }
});
```

> **已弃用：** 请改用 subscription.remove()。

### `removeClipboardListener(subscription)`

支持平台：Android、iOS、Web。

| Parameter | Type |
| --- | --- |
| `subscription` | `EventSubscription` |

  

移除由 addClipboardListener 添加的监听器。该方法在 Web 上是空操作。

返回：`void`

## 接口

### `Subscription`

支持平台：Android、iOS、Web。

一个订阅对象，可以方便地从事件发射器中移除事件监听器。

Subscription Methods

### `remove()`

支持平台：Android、iOS、Web。

移除为该订阅创建的事件监听器。调用该函数后，监听器将不再从发射器接收任何事件。

返回：`void`

## 类型

### `AcceptedContentType`

支持平台：Android、iOS、Web。

字面量类型：`string`

可接受的值为：`'plain-text'` | `'image'` | `'url'` | `'html'`

### `ClipboardEvent`

支持平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| contentTypes | [ContentType[]](https://docs.expo.dev/versions/latest/sdk/clipboard.md#contenttype) | 剪贴板上可用的内容类型数组。 |

### `ClipboardImage`

支持平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| data | `string` | 图片数据的 Base64 编码字符串。其格式取决于 `format` 选项。你可以直接把它用作 `Image` 元素的 source。注意：该字符串已经带有 data:image/png;base64, 或 data:image/jpeg;base64, 前缀。示例见下表中的示例 1。 |
| size | `{ height: number, width: number }` | 从剪贴板粘贴的图片尺寸（`width` 和 `height`）。 |

`data` 的示例 1：

```ts
<Image
  source={{ uri: clipboardImage.data }}
  style={{ width: 200, height: 200 }}
/>
```

### `CornerStyleType`

支持平台：Android、iOS、Web。

字面量类型：`string`

可接受的值为：`'dynamic'` | `'fixed'` | `'capsule'` | `'large'` | `'medium'` | `'small'`

### `DisplayModeType`

支持平台：Android、iOS、Web。

字面量类型：`string`

可接受的值为：`'iconAndLabel'` | `'iconOnly'` | `'labelOnly'`

### `GetImageOptions`

支持平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| format | `'png' \| 'jpeg'` | 剪贴板图片要转换成的格式。 |
| jpegQuality(optional) | `number` | 指定返回图片的质量，取值在 `0` 到 `1` 之间。默认为 `1`（最高质量）。仅当 `format` 设为 `jpeg` 时适用，其他情况下会被忽略。默认值：`1` |

### `GetStringOptions`

支持平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| preferredFormat(optional) | [StringFormat](./clipboard.md#stringformat) | 剪贴板字符串要转换成的目标格式（如果可能）。默认值：`StringFormat.PLAIN_TEXT` |

### `ImagePasteEvent`

支持平台：Android、iOS、Web。

类型：[ClipboardImage](./clipboard.md#clipboardimage) 扩展自：

| Property | Type | Description |
| --- | --- | --- |
| type | `'image'` | - |

### `PasteEventPayload`

支持平台：Android、iOS、Web。

字面量类型：`union`

可接受的值为：[TextPasteEvent](./clipboard.md#textpasteevent) | [ImagePasteEvent](./clipboard.md#imagepasteevent)

### `SetImageAndroidOptions`

支持平台：Android。

| Property | Type | Description |
| --- | --- | --- |
| isSensitive(optional) | `boolean` | 是否应把剪贴板内容标记为[敏感](https://developer.android.com/privacy-and-security/risks/secure-clipboard-handling#flag-sensitive-data)。当为 `true` 时，会设置 Android 的 [`ClipDescription.EXTRA_IS_SENSITIVE`](https://developer.android.com/reference/android/content/ClipDescription#EXTRA_IS_SENSITIVE) 标志。在 Android 13+（API 33+）上，这会：阻止剪贴板预览浮层显示所复制的内容。向输入法（例如键盘）发出信号，避免显示剪贴板预览。在更早的 Android 版本上，在支持的情况下会应用一个兼容标志。建议用于密码、助记词、私钥、访问令牌或财务信息等机密和隐私数据。默认值：`false` |

### `SetImageOptions`

支持平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| android(optional) | [SetImageAndroidOptions](./clipboard.md#setimageandroidoptions) | 支持平台：Android。Android 专属的剪贴板行为选项。 |

### `SetStringAndroidOptions`

支持平台：Android。

| Property | Type | Description |
| --- | --- | --- |
| isSensitive(optional) | `boolean` | 是否应把剪贴板内容标记为[敏感](https://developer.android.com/privacy-and-security/risks/secure-clipboard-handling#flag-sensitive-data)。当为 `true` 时，会设置 Android 的 [`ClipDescription.EXTRA_IS_SENSITIVE`](https://developer.android.com/reference/android/content/ClipDescription#EXTRA_IS_SENSITIVE) 标志。在 Android 13+（API 33+）上，这会：阻止剪贴板预览浮层显示所复制的内容。向输入法（例如键盘）发出信号，避免显示剪贴板预览。在更早的 Android 版本上，在支持的情况下会应用一个兼容标志。建议用于密码、助记词、私钥、访问令牌或财务信息等机密和隐私数据。默认值：`false` |

### `SetStringOptions`

支持平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| android(optional) | [SetStringAndroidOptions](./clipboard.md#setstringandroidoptions) | 支持平台：Android。Android 专属的剪贴板行为选项。 |
| inputFormat(optional) | [StringFormat](./clipboard.md#stringformat) | 所提供字符串的输入格式。调整该选项有助于其他应用正确解释复制的字符串。默认值：`StringFormat.PLAIN_TEXT` |

### `TextPasteEvent`

支持平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| text | `string` | - |
| type | `'text'` | - |

## 枚举

### `ContentType`

支持平台：Android、iOS、Web。

用于定义剪贴板中存储何种数据类型的类型。

#### `HTML`

`ContentType.HTML = "html"`

#### `IMAGE`

`ContentType.IMAGE = "image"`

#### `PLAIN_TEXT`

`ContentType.PLAIN_TEXT = "plain-text"`

#### `URL`

支持平台：iOS。

`ContentType.URL = "url"`

### `StringFormat`

支持平台：Android、iOS、Web。

用于确定剪贴板中存储的字符串格式的类型。

#### `HTML`

`StringFormat.HTML = "html"`

#### `PLAIN_TEXT`

`StringFormat.PLAIN_TEXT = "plainText"`
