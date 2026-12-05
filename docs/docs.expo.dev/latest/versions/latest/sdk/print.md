---
source_url: https://docs.expo.dev/versions/latest/sdk/print
source_hash: sha256:bfaa10a866b97b9a09099f48df2e06a2142fbc5601710f8e45616bd6623722c3
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Print

一个为 Android 和 iOS（AirPrint）提供打印功能的库。

Android、iOS、Web，已包含在 Expo Go 中

推荐版本：~58.0.9

`expo-print` 提供用于 Android 和 iOS（AirPrint）打印功能的 API。

## 安装

```sh
# npm
npx expo install expo-print

# yarn
yarn expo install expo-print

# pnpm
pnpm expo install expo-print

# bun
bun expo install expo-print
```

如果你是在[已有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保先在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 用法

```jsx Print usage
import { useState } from 'react';
import { View, StyleSheet, Button, Platform, Text } from 'react-native';
import * as Print from 'expo-print';
import { shareAsync } from 'expo-sharing';

const html = `
<html>
  <head>
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, minimum-scale=1.0, user-scalable=no" />
  </head>
  <body style="text-align: center;">
    <h1 style="font-size: 50px; font-family: Helvetica Neue; font-weight: normal;">
      Hello Expo!
    </h1>
    <img
      src="https://docs.expo.dev/static/images/expo-logo.svg"
      style="width: 90vw;" />
  </body>
</html>
`;

export default function App() {
  const [selectedPrinter, setSelectedPrinter] = useState();

  const print = async () => {
    // On iOS/android prints the given html. On web prints the HTML from the current page.
    await Print.printAsync({
      html,
      printerUrl: selectedPrinter?.url, // iOS only
    });
  };

  const printToFile = async () => {
    // On iOS/android prints the given html. On web prints the HTML from the current page.
    const { uri } = await Print.printToFileAsync({ html });
    console.log('File has been saved to:', uri);
    await shareAsync(uri, { UTI: '.pdf', mimeType: 'application/pdf' });
  };

  const selectPrinter = async () => {
    const printer = await Print.selectPrinterAsync(); // iOS only
    setSelectedPrinter(printer);
  };

  return (
    <View style={styles.container}>
      <Button title="Print" onPress={print} />
      <View style={styles.spacer} />
      <Button title="Print to PDF file" onPress={printToFile} />
      {Platform.OS === 'ios' && (
        <>
          <View style={styles.spacer} />
          <Button title="Select printer" onPress={selectPrinter} />
          <View style={styles.spacer} />
          {selectedPrinter ? (
            <Text style={styles.printer}>{`Selected printer: ${selectedPrinter.name}`}</Text>
          ) : undefined}
        </>
      )}
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    backgroundColor: '#ecf0f1',
    flexDirection: 'column',
    padding: 8,
  },
  spacer: {
    height: 8,
  },
  printer: {
    textAlign: 'center',
  },
});
```

## API

```js
import * as Print from 'expo-print';
```

## 常量

### `Print.Orientation`

支持的平台：Android、iOS、Web。

类型：[OrientationType](./print.md#orientationtype)

打印内容的方向。

## 方法

### `Print.printAsync(options)`

支持的平台：Android、iOS、Web。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `options` | [PrintOptions](./print.md#printoptions) | 定义要打印内容的映射。 |

  

打印文档或 HTML；在 web 上会打印页面中的 HTML。

> 注意：在 iOS 上，从 HTML 源码打印不支持本地资源 URL（受 `WKWebView` 限制）。作为替代方案，你可以使用内联的 base64 编码字符串。更多细节参见[这条评论](https://github.com/expo/expo/issues/7940#issuecomment-657111033)。

> 注意：在 iOS 上，如果不提供 `PrintOptions.printerUrl` 进行打印，则原生打印窗口开始打印后 `Promise` 会被 resolve，若窗口未开始打印就被关闭则会被 reject。在 Android 上，显示原生打印窗口后 `Promise` 会立即被 resolve；即使窗口未开始打印就被关闭也不会被 reject。

返回：`Promise<void>`

如果打印已开始，则 resolve 为一个空的 `Promise`。

### `Print.printToFileAsync(options)`

支持的平台：Android、iOS、Web。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `options`(optional) | [FilePrintOptions](./print.md#fileprintoptions) | 打印选项的映射。默认：`{}` |

  

把 HTML 打印为 PDF 文件并保存到[应用的缓存目录](./filesystem.md#cache)。在 Web 上该方法会打开打印对话框。

返回：`Promise<FilePrintResult>`

### `Print.selectPrinterAsync()`

支持的平台：iOS。

选择一个稍后可在 `printAsync` 中使用的打印机。

返回：`Promise<Printer>`

一个 promise，完成时给出包含所选打印机 `name` 和 `url` 的对象。

## 接口

### `OrientationType`

支持的平台：Android、iOS、Web。

打印内容可能的方向值。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| landscape | `string` | - |
| portrait | `string` | - |

## 类型

### `FilePrintOptions`

支持的平台：Android、iOS、Web。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| base64(optional) | `boolean` | 是否在返回的对象中包含文件的 base64 编码字符串。 |
| height(optional) | `number` | 单页高度，单位为像素。默认 `792`，即 72 PPI 的 US Letter 纸张格式的高度。 |
| html(optional) | `string` | 要打印到 PDF 文件中的 HTML 字符串。 |
| margins(optional) | [PageMargins](./print.md#pagemargins) | 支持的平台：iOS。打印文档的页边距。 |
| textZoom(optional) | `number` | 支持的平台：Android。页面文字缩放比例（百分比）。默认值为 100。 |
| useMarkupFormatter(optional) | `boolean` | 支持的平台：iOS。默认选项的替代方案，改用 [UIMarkupTextPrintFormatter](https://developer.apple.com/documentation/uikit/uimarkuptextprintformatter) 而不是 WebView，但它不显示图片。 |
| width(optional) | `number` | 单页宽度，单位为像素。默认 `612`，即 72 PPI 的 US Letter 纸张格式的宽度。 |

### `FilePrintResult`

支持的平台：Android、iOS、Web。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| base64(optional) | `string` | 包含 PDF 文件数据的 base64 编码字符串。**仅在 `base64` 选项为真时可用**。它不包含 data URI 前缀 `data:application/pdf;base64,`。 |
| numberOfPages | `number` | 渲染给定内容所需的页数。 |
| uri | `string` | 指向打印出的 PDF 文件的 URI。 |

### `PageMargins`

支持的平台：Android、iOS、Web。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| bottom | `number` | - |
| left | `number` | - |
| right | `number` | - |
| top | `number` | - |

### `Printer`

支持的平台：Android、iOS、Web。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| name | `string` | 打印机的名称。 |
| url | `string` | 打印机的 URL。 |

### `PrintOptions`

支持的平台：Android、iOS、Web。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| height(optional) | `number` | 单页高度，单位为像素。默认 `792`，即 72 PPI 的 US Letter 纸张格式的高度。**仅在与 `html` 选项一起使用时可用。** |
| html(optional) | `string` | 支持的平台：Android、iOS。要打印的 HTML 字符串。 |
| margins(optional) | [PageMargins](./print.md#pagemargins) | 支持的平台：iOS。打印文档的页边距。 |
| markupFormatterIOS(optional) | `string` | 已弃用：该参数已弃用，请改用 useMarkupFormatter。可能在未来的版本中移除。支持的平台：iOS。 |
| orientation(optional) | `OrientationType[portrait] \| OrientationType[landscape]` | 支持的平台：iOS。打印内容的方向，即 `Print.Orientation.portrait` 或 `Print.Orientation.landscape`。 |
| printerUrl(optional) | `string` | 支持的平台：iOS。要使用的打印机 URL，由 `selectPrinterAsync` 返回。 |
| uri(optional) | `string` | 支持的平台：Android、iOS。要打印的 PDF 文件的 URI。可以是远程文件、本地文件（例如通过 `DocumentPicker` 选择的文件），或以 `data:application/pdf;base64,` 开头的 base64 data URI。它只支持 PDF，不支持其他类型的文档（例如图片）。 |
| useMarkupFormatter(optional) | `boolean` | 支持的平台：iOS。默认选项的替代方案，改用 [UIMarkupTextPrintFormatter](https://developer.apple.com/documentation/uikit/uimarkuptextprintformatter) 而不是 WebView，但它不显示图片。 |
| width(optional) | `number` | 单页宽度，单位为像素。默认 `612`，即 72 PPI 的 US Letter 纸张格式的宽度。**仅在与 `html` 选项一起使用时可用。** |

## 本地图片

在 iOS 上，从 HTML 源码打印不支持本地资源 URL（受 `WKWebView` 限制）。因此，图片需要转换为 base64 并内联到 HTML 中。

```tsx Example
import { Asset } from 'expo-asset';
import { useImageManipulator } from 'expo-image-manipulator';
import { printAsync } from 'expo-print';
import { useEffect } from 'react';

const IMAGE = Asset.fromModule(require('@/assets/images/icon.png'));

export function ImageManipulatorExample() {
  const context = useImageManipulator(IMAGE.uri);

  useEffect(() => {
    async function generateAndPrint() {
      try {
        await IMAGE.downloadAsync();
        const manipulatedImage = await context.renderAsync();
        const result = await manipulatedImage.saveAsync({ base64: true });

        const html = `
          <html>
            <img
              src="data:image/png;base64,${result.base64}"
              style="width: 90vw;" />
          </html>
        `;

        await printAsync({ html });
      } catch (error) {
        console.error('Error:', error);
      }
    }

    generateAndPrint();
  }, [context]);

  return <>{/* Render UI */}</>;
}
```

## 页边距

**在 iOS 上**，你可以使用 `margins` 选项设置页边距：

```js
const { uri } = await Print.printToFileAsync({
  html: 'This page is printed with margins',
  margins: {
    left: 20,
    top: 50,
    right: 20,
    bottom: 100,
  },
});
```

如果 `useMarkupFormatter` 设为 `true`，设置页边距可能会导致打印输出的末尾出现空白页。要避免这种情况，请确保你的 HTML 字符串是一个格式良好的文档，并在字符串开头包含 `<!DOCTYPE html>`。

**在 Android 上**，如果你在 `printAsync` 或 `printToFileAsync` 中使用 `html` 选项，打印结果可能带有页边距（取决于 WebView 引擎）。这些页边距由 `@page` 样式块设置，你可以在自己的 HTML 代码中覆盖它们：

```html
<style>
  @page {
    margin: 20px;
  }
</style>
```

更多细节参见 [MDN 上的 `@page` 文档](https://developer.mozilla.org/en-US/docs/Web/CSS/@page)。
