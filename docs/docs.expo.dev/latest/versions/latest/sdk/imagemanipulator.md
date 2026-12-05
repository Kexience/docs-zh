---
source_url: https://docs.expo.dev/versions/latest/sdk/imagemanipulator
source_hash: sha256:988a692fb3d74a391f387f30af77f164b522b600a3fe5d3b52c0f1e61410a950
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo ImageManipulator

一个提供在本地文件系统上操作图像 API 的库。

Android、iOS、tvOS、Web，已包含在 Expo Go 中

推荐版本：~58.0.16

`expo-image-manipulator` 提供修改存储在本地文件系统上的图像的 API。

## 安装

```sh
# npm
npx expo install expo-image-manipulator

# yarn
yarn expo install expo-image-manipulator

# pnpm
pnpm expo install expo-image-manipulator

# bun
bun expo install expo-image-manipulator
```

如果你要在[现有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 用法

下面的示例会先把图像顺时针旋转 90 度，然后把旋转后的图像垂直翻转，并保存为 PNG。

```jsx Basic ImageManipulator usage
import { useEffect, useState } from 'react';
import { Button, Image, StyleSheet, Text, View } from 'react-native';
import { Asset } from 'expo-asset';
import { FlipType, SaveFormat, useImageManipulator } from 'expo-image-manipulator';

const IMAGE = Asset.fromModule(require('./assets/snack-icon.png'));

export default function App() {
  const [imageUri, setImageUri] = useState(IMAGE.uri);
  const [isReady, setIsReady] = useState(false);
  const context = useImageManipulator(imageUri);

  const loadImageAsync = async () => {
    await IMAGE.downloadAsync();
    setImageUri(IMAGE.localUri ?? IMAGE.uri);
    setIsReady(true);
  };

  useEffect(() => {
    loadImageAsync();
  }, []);

  const rotate90andFlip = async () => {
    context.rotate(90).flip(FlipType.Vertical);
    const renderedImage = await context.renderAsync();
    const result = await renderedImage.saveAsync({
      format: SaveFormat.PNG,
    });

    setImageUri(result.uri);
  };

  if (!isReady) {
    return (
      <View style={styles.container}>
        <Text>Loading image...</Text>
      </View>
    );
  }

  return (
    <View style={styles.container}>
      <View style={styles.imageContainer}>
        <Image source={{ uri: imageUri }} style={styles.image} />
      </View>
      <Button title="Rotate and flip" onPress={rotate90andFlip} />
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
  },
  imageContainer: {
    marginVertical: 20,
    alignItems: 'center',
    justifyContent: 'center',
  },
  image: {
    width: 300,
    height: 300,
    resizeMode: 'contain',
  },
});
```

## API

```js
import * as ImageManipulator from 'expo-image-manipulator';
```

## 常量

### `ImageManipulator.ImageManipulator`

支持的平台：Android、iOS、tvOS、Web。

类型：[ImageManipulator](./imagemanipulator.md#imagemanipulator)

## Hooks

### `useImageManipulator(source, options)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `source` | string \| [SharedRef](https://docs.expo.dev/versions/v58.0.0/sdk/expo.md#sharedreftype)<'image', Record<never, never\>\> |
| `options`(optional) | [ImageLoadOptions](./imagemanipulator.md#imageloadoptions) |

  

返回：`ImageManipulatorContext`

## 类

### `ImageManipulator`

支持的平台：Android、iOS、tvOS、Web。

类型：Class extends [NativeModule](https://docs.expo.dev/versions/v58.0.0/sdk/expo.md#nativemoduletype)

ImageManipulator 方法

### `manipulate(source, options)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `source` | string \| [SharedRef](https://docs.expo.dev/versions/v58.0.0/sdk/expo.md#sharedreftype)<'image', Record<never, never\>\> | 要操作的图像的 URI，或对之前已加载图像的引用。 |
| `options`(optional) | [ImageLoadOptions](./imagemanipulator.md#imageloadoptions) | 定义源图像如何加载的对象。 |

  

从给定的 URI 加载图像，并创建一个新的图像操作上下文。

返回：`ImageManipulatorContext`

### `ImageManipulatorContext`

支持的平台：Android、iOS、tvOS、Web。

类型：Class extends [SharedObject](https://docs.expo.dev/versions/v58.0.0/sdk/expo.md#sharedobjecttype)

图像操作的上下文。它提供同步的、可链式调用的函数，把对原图的变换排入后台线程。使用异步的 [`renderAsync`](./imagemanipulator.md#renderasync) 等待所有变换完成并访问最终图像。

ImageManipulatorContext 方法

### `crop(rect)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `rect` | `{ height: number, originX: number, originY: number, width: number }` | 各字段指定裁剪矩形的左上角与尺寸。 |

  

将图像裁剪到给定矩形的原点与尺寸。

返回：`ImageManipulatorContext`

### `extent(options)`

支持的平台：Web。

| Parameter | Type |
| --- | --- |
| `options` | `{ backgroundColor: string \| null, height: number, originX: number, originY: number, width: number }` |

  

设置图像的尺寸与偏移。如果图像被放大，未填充的区域会设为 `backgroundColor`。要定位图像，可使用 `originX` 和 `originY`。

返回：`ImageManipulatorContext`

### `flip(flipType)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `flipType` | `'vertical' \| 'horizontal'` | 图像翻转所沿的轴。每次变换只支持一次翻转。如果希望沿两个轴都翻转，请提供两次独立的变换。 |

  

垂直或水平翻转图像。

返回：`ImageManipulatorContext`

### `renderAsync()`

支持的平台：Android、iOS、tvOS、Web。

等待所有操作任务完成，并解析为指向结果原生图像的引用。

返回：`Promise<ImageRef>`

### `reset()`

支持的平台：Android、iOS、tvOS、Web。

把操作上下文重置为最初加载的原始图像。

返回：`ImageManipulatorContext`

### `resize(size)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `size` | `{ height: number \| null, width: number \| null }` | 各值对应结果图像的尺寸。如果只指定一个值，另一个值会自动计算以保持图像比例。 |

  

将图像调整到给定尺寸。

返回：`ImageManipulatorContext`

### `rotate(degrees)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `degrees` | `number` | 旋转图像的角度。值为正时顺时针旋转，为负时逆时针旋转。 |

  

按给定角度旋转图像。

返回：`ImageManipulatorContext`

### `ImageRef`

支持的平台：Android、iOS、tvOS、Web。

类型：Class extends [SharedRef](https://docs.expo.dev/versions/v58.0.0/sdk/expo.md#sharedreftype)<'image'\>

指向图像原生实例的引用。

ImageRef 属性

### `height`

支持的平台：Android、iOS、tvOS、Web。

类型：`number`

图像的高度。

### `nativeRefType`

支持的平台：Android、iOS、tvOS、Web。

类型：`string`

原生引用类型。

### `width`

支持的平台：Android、iOS、tvOS、Web。

类型：`number`

图像的宽度。

ImageRef 方法

### `saveAsync(options)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `options`(optional) | [SaveOptions](./imagemanipulator.md#saveoptions) | 定义修改后的图像应如何保存的映射。 |

  

把图像保存到缓存目录中的文件系统。

返回：`Promise<ImageResult>`

## 方法

> **已废弃：** 它已被新的、面向上下文的、面向对象的 API 取代。请改用 [`ImageManipulator.manipulate`](./imagemanipulator.md#manipulatesource-options) 或 [`useImageManipulator`](./imagemanipulator.md#useimagemanipulatorsource-options)。

### `ImageManipulator.manipulateAsync(uri, actions, saveOptions)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `uri` | `string` | 要操作的文件的 URI。应位于本地文件系统上，或为 base64 data URI。 |
| `actions`(optional) | `Action[]` | 表示操作选项的对象数组。每个对象应当**只包含一个**对应特定变换的键。默认值：`[]` |
| `saveOptions`(optional) | [SaveOptions](./imagemanipulator.md#saveoptions) | 定义修改后的图像应如何保存的映射。默认值：`{}` |

  

操作通过 `uri` 提供的图像。可用的修改包括旋转、翻转（镜像）、调整尺寸和裁剪。每次调用都会产生一个新文件。一次调用中你可以提供一组操作来作用于该图像。覆盖源文件不会有显示效果，因为图像会被缓存。

返回：`Promise<ImageResult>`

一个 promise，完成时得到 [`ImageResult`](./imagemanipulator.md#imageresult) 对象。

## 类型

### `Action`

支持的平台：Android、iOS、tvOS、Web。

字面量类型：`union`

可接受的值为：[ActionResize](./imagemanipulator.md#actionresize) | [ActionRotate](./imagemanipulator.md#actionrotate) | [ActionFlip](./imagemanipulator.md#actionflip) | [ActionCrop](./imagemanipulator.md#actioncrop) | [ActionExtent](./imagemanipulator.md#actionextent)

### `ActionCrop`

支持的平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| crop | `{ height: number, originX: number, originY: number, width: number }` | 各字段指定裁剪矩形的左上角与尺寸。 |

### `ActionExtent`

支持的平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| extent | `{ backgroundColor: string \| null, height: number, originX: number, originY: number, width: number }` | 支持的平台：Web。设置图像的尺寸与偏移。如果图像被放大，未填充的区域会设为 `backgroundColor`。要定位图像，可使用 `originX` 和 `originY`。 |

### `ActionFlip`

支持的平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| flip | [FlipType](./imagemanipulator.md#fliptype) | 图像翻转所沿的轴。每次变换只支持一次翻转。如果希望沿两个轴都翻转，请提供两次独立的变换。 |

### `ActionResize`

支持的平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| resize | `{ height: number, width: number }` | 各值对应结果图像的尺寸。如果只指定一个值，另一个值会自动计算以保持图像比例。 |

### `ActionRotate`

支持的平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| rotate | `number` | 旋转图像的角度。值为正时顺时针旋转，为负时逆时针旋转。 |

### `ImageLoadOptions`

支持的平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| maxHeight(optional) | `number` | 如果提供，源图像在解码时会被限制为不超过该像素高度，同时保持其宽高比。大图在解码阶段即被降采样，因此完整尺寸的图像永远不会被载入内存。当操作的图像不需要完整分辨率时（例如用现代相机拍摄的照片），使用它可以显著降低内存占用峰值并避免内存溢出崩溃。 |
| maxWidth(optional) | `number` | 如果提供，源图像在解码时会被限制为不超过该像素宽度，同时保持其宽高比。大图在解码阶段即被降采样，因此完整尺寸的图像永远不会被载入内存。当操作的图像不需要完整分辨率时（例如用现代相机拍摄的照片），使用它可以显著降低内存占用峰值并避免内存溢出崩溃。 |

### `ImageResult`

支持的平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| base64(optional) | `string` | 当 `base64` 保存选项为真值时包含该项，是一个以 Base64 表示图像数据的字符串，数据格式为 JPEG 或 PNG（取决于 `format`）。在其前面加上 `'data:image/xxx;base64,'` 就能得到 data URI，例如可以用作 `Image` 元素的 source（其中 `xxx` 为 `jpeg` 或 `png`）。 |
| height | `number` | 图像或视频的高度。 |
| uri | `string` | 指向修改后图像的 URI（可用作 `Image` 或 `Video` 元素的 source）。 |
| width | `number` | 图像或视频的宽度。 |

### `SaveOptions`

支持的平台：Android、iOS、tvOS、Web。

定义修改后的图像应如何保存的映射。

| Property | Type | Description |
| --- | --- | --- |
| base64(optional) | `boolean` | 是否同时以 Base64 格式包含图像数据。 |
| compress(optional) | `number` | `0.0` - `1.0` 范围内的值，指定结果图像的压缩程度。`1` 表示不压缩（最高质量），`0` 表示最高压缩（最低质量）。 |
| format(optional) | [SaveFormat](./imagemanipulator.md#saveformat) | 指定应使用哪种压缩方式以及结果文件的扩展名。`SaveFormat.PNG` 压缩是无损的但较慢，`SaveFormat.JPEG` 更快但图像会有可见的压缩痕迹。默认为 `SaveFormat.JPEG` |

## 枚举

### `FlipType`

支持的平台：Android、iOS、tvOS、Web。

#### `Horizontal`

`FlipType.Horizontal = "horizontal"`

#### `Vertical`

`FlipType.Vertical = "vertical"`

### `SaveFormat`

支持的平台：Android、iOS、tvOS、Web。

#### `JPEG`

`SaveFormat.JPEG = "jpeg"`

#### `PNG`

`SaveFormat.PNG = "png"`

#### `WEBP`

`SaveFormat.WEBP = "webp"`
