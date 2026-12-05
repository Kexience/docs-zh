---
source_url: https://reactnative.dev/docs/image
source_hash: sha256:1305c2feda546304b12066c78ebf272d80bbc42c5e969f5a794f505f560ad284
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# Image

一个用于显示各种类型图片的 React 组件，包括网络图片、静态资源、临时本地图片，以及来自本地磁盘的图片（例如相机胶卷）。

这个示例展示了如何从本地存储获取并显示图片，也展示了从网络获取，甚至从 `'data:'` uri scheme 中提供的数据获取。

:::note
对于网络图片和 data 图片，你需要手动指定图片的尺寸！
:::

## 示例

```tsx
import {Image, StyleSheet} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const styles = StyleSheet.create({
  container: {
    flex: 1,
  },
  tinyLogo: {
    width: 50,
    height: 50,
  },
  logo: {
    width: 66,
    height: 58,
  },
});

const DisplayAnImage = () => (
  <SafeAreaProvider>
    <SafeAreaView style={styles.container}>
      <Image
        style={styles.tinyLogo}
        source={require('@expo/snack-static/react-native-logo.png')}
      />
      <Image
        style={styles.tinyLogo}
        source={{
          uri: 'https://reactnative.dev/img/tiny_logo.png',
        }}
      />
      <Image
        style={styles.logo}
        source={{
          uri: 'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAADMAAAAzCAYAAAA6oTAqAAAAEXRFWHRTb2Z0d2FyZQBwbmdjcnVzaEB1SfMAAABQSURBVGje7dSxCQBACARB+2/ab8BEeQNhFi6WSYzYLYudDQYGBgYGBgYGBgYGBgYGBgZmcvDqYGBgmhivGQYGBgYGBgYGBgYGBgYGBgbmQw+P/eMrC5UTVAAAAABJRU5ErkJggg==',
        }}
      />
    </SafeAreaView>
  </SafeAreaProvider>
);

export default DisplayAnImage;
```

你也可以给图片添加 `style`：

```tsx
import {Image, StyleSheet} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const styles = StyleSheet.create({
  container: {
    flex: 1,
  },
  stretch: {
    width: 50,
    height: 200,
    resizeMode: 'stretch',
  },
});

const DisplayAnImageWithStyle = () => (
  <SafeAreaProvider>
    <SafeAreaView style={styles.container}>
      <Image
        style={styles.stretch}
        source={require('@expo/snack-static/react-native-logo.png')}
      />
    </SafeAreaView>
  </SafeAreaProvider>
);

export default DisplayAnImageWithStyle;
```

## Android 上的 GIF 与 WebP 支持

在构建自己的原生代码时，Android 上默认不支持 GIF 和 WebP。

你需要根据应用的需求，在 `android/app/build.gradle` 中添加一些可选模块。

```groovy
dependencies {
  // If your app supports Android versions before Ice Cream Sandwich (API level 14)
  implementation 'com.facebook.fresco:animated-base-support:1.3.0'

  // For animated GIF support
  implementation 'com.facebook.fresco:animated-gif:3.6.0'

  // For WebP support, including animated WebP
  implementation 'com.facebook.fresco:animated-webp:3.6.0'
  implementation 'com.facebook.fresco:webpsupport:3.6.0'

  // For WebP support, without animations
  implementation 'com.facebook.fresco:webpsupport:3.6.0'
}
```

:::note
上面列出的版本可能不会及时更新。请查看主仓库中的 [`packages/react-native/gradle/libs.versions.toml`](https://github.com/react/react-native/blob/main/packages/react-native/gradle/libs.versions.toml)，了解某个特定 tag 版本中使用的是哪个 fresco 版本。
:::

# 参考

## Props

### [View Props](./view.md#props)

继承 [View Props](./view.md#props)。

### `accessible`

为 true 时，表示该图片是一个无障碍元素。

| 类型 | 默认值  |
| ---- | ------- |
| bool | `false` |

### `accessibilityLabel`

用户与图片交互时屏幕阅读器朗读的文本。

| 类型   |
| ------ |
| string |

### `alt`

一个字符串，定义图片的替代文本描述；用户与其交互时，屏幕阅读器会朗读它。使用它会自动把该元素标记为无障碍元素。

| 类型   |
| ------ |
| string |

### `blurRadius`

blurRadius：添加到图片上的模糊滤镜的模糊半径。

| 类型   |
| ------ |
| number |

:::tip
在 IOS 上，你需要把 `blurRadius` 增大到超过 `5`。
:::

### `capInsets` （iOS）

图片被调整大小时，`capInsets` 指定尺寸的四个角会保持固定大小，而图片的中心内容和边框会被拉伸。这适用于创建可缩放的圆角按钮、阴影以及其他可缩放素材。更多信息见 [Apple 官方文档](https://developer.apple.com/library/ios/documentation/UIKit/Reference/UIImage_Class/index.html#//apple_ref/occ/instm/UIImage/resizableImageWithCapInsets)。

| 类型         |
| ------------ |
| [Rect](./rect.md) |

### `crossOrigin`

一个关键字字符串，指定获取图片资源时要使用的 CORS 模式。它类似 HTML 中的 crossorigin 属性。

- `anonymous`：图片请求中不交换用户凭据。
- `use-credentials`：在图片请求中把 `Access-Control-Allow-Credentials` 头的值设为 `true`。

| 类型                                     | 默认值        |
| ---------------------------------------- | ------------- |
| enum(`'anonymous'`, `'use-credentials'`) | `'anonymous'` |

### `defaultSource`

加载图片源期间显示的一张静态图片。

| 类型                             |
| -------------------------------- |
| [ImageSource](./image.md#imagesource) |

:::note
在 Android 上，debug 构建会忽略 default source prop。
:::

### `fadeDuration` （Android）

淡入动画时长，单位为毫秒。

| 类型   | 默认值 |
| ------ | ------- |
| number | `300`   |

### `height`

图片组件的高度。

| 类型   |
| ------ |
| number |

### `loadingIndicatorSource`

与 `source` 类似，该属性表示用于渲染图片加载指示器的资源。加载指示器会一直显示，直到图片准备好被显示，通常在图片下载完成之后。

| 类型                                                  |
| ----------------------------------------------------- |
| [ImageSource](./image.md#imagesource)（仅 `uri`）、number |

### `onError`

加载出错时调用。

| 类型                                |
| ----------------------------------- |
| (`{nativeEvent: {error} }`) => void |

### `onLayout`

挂载时以及布局变化时调用。

| 类型                                                    |
| ------------------------------------------------------- |
| `md ({nativeEvent: [LayoutEvent](./layoutevent.md)} => void` |

### `onLoad`

加载成功完成时调用。

**示例：** `onLoad={({nativeEvent: {source: {width, height}}}) => setImageRealSize({width, height})}`

| 类型                                                                |
| ------------------------------------------------------------------- |
| `md ({nativeEvent: [ImageLoadEvent](./image.md#imageloadevent)} => void` |

### `onLoadEnd`

加载成功或失败时调用。

| 类型       |
| ---------- |
| () => void |

### `onLoadStart`

加载开始时调用。

**示例：** `onLoadStart={() => this.setState({loading: true})}`

| 类型       |
| ---------- |
| () => void |

### `onPartialLoad` （iOS）

图片的部分加载完成时调用。"部分加载"的定义与加载器有关，但它主要用于渐进式 JPEG 加载。

| 类型       |
| ---------- |
| () => void |

### `onProgress`

下载进度变化时调用。

| 类型                                        |
| ------------------------------------------- |
| (`{nativeEvent: {loaded, total} }`) => void |

### `progressiveRenderingEnabled` （Android）

为 `true` 时，启用渐进式 jpeg 流式加载 —— https://frescolib.org/docs/progressive-jpegs。

| 类型 | 默认值  |
| ---- | ------- |
| bool | `false` |

### `referrerPolicy`

一个字符串，表示获取资源时使用哪个 referrer。它设置图片请求中 `Referrer-Policy` 头的值。效果类似 HTML 中的 `referrerpolicy` 属性。

| 类型                                                                                                                                                                                     | 默认值                              |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------- |
| enum(`'no-referrer'`, `'no-referrer-when-downgrade'`, `'origin'`, `'origin-when-cross-origin'`, `'same-origin'`, `'strict-origin'`, `'strict-origin-when-cross-origin'`, `'unsafe-url'`) | `'strict-origin-when-cross-origin'` |

### `ref`

一个 ref 设置器，挂载时会被赋予一个[元素节点](./element-nodes.md)。

### `resizeMethod` （Android）

当图片尺寸与图片视图尺寸不同时，用于调整图片大小的机制。默认为 `auto`。

- `auto`：用启发式方法在 `resize` 和 `scale` 之间选择。

- `resize`：一种软件操作，在解码前改变内存中已编码的图片。当图片远大于视图时，应使用它而不是 `scale`。

- `scale`：图片被降采样或升采样绘制。与 `resize` 相比，`scale` 更快（通常有硬件加速）并且生成的图片质量更高。如果图片小于视图，应使用它。如果图片略大于视图，也应使用它。

- `none`：不执行采样，图片以完整分辨率显示。这只应在极少情况下使用，因为当 Android 尝试渲染消耗内存过多的图片时会抛出运行时异常，因此被认为是不安全的。

关于 `resize` 和 `scale` 的更多细节见 https://frescolib.org/docs/resizing。

| 类型                                            | 默认值   |
| ----------------------------------------------- | -------- |
| enum(`'auto'`, `'resize'`, `'scale'`, `'none'`) | `'auto'` |

### `resizeMode`

确定当框架与原始图片尺寸不匹配时如何调整图片大小。默认为 `cover`。

- `cover`：等比缩放图片（保持图片宽高比），使得
  - 图片的两个维度（宽和高）都等于或大于视图的对应维度（减去 padding）
  - 缩放后图片至少有一个维度等于视图的对应维度（减去 padding）

- `contain`：等比缩放图片（保持图片宽高比），使图片的两个维度（宽和高）都等于或小于视图的对应维度（减去 padding）。

- `stretch`：独立缩放宽度和高度，这可能改变源图片的宽高比。

- `repeat`：重复图片以覆盖视图的框架。图片会保持其尺寸和宽高比，除非它比视图大，此时它会被等比缩小以容纳在视图中。

- `center`：在两个维度上把图片居中于视图中。如果图片比视图大，则等比缩小以容纳在视图中。

| 类型                                                              | 默认值    |
| ----------------------------------------------------------------- | --------- |
| enum(`'cover'`, `'contain'`, `'stretch'`, `'repeat'`, `'center'`) | `'cover'` |

### `resizeMultiplier` （Android）

当 `resizeMethod` 被设为 `resize` 时，目标尺寸会乘以该值。剩余的缩放由 `scale` 方法完成。默认值 `1.0` 意味着位图大小被设计为恰好适配目标尺寸。大于 `1.0` 的乘数会把 resize 选项设得比目标尺寸更大，最终位图会从该硬件尺寸缩小。默认为 `1.0`。

当目标尺寸相当小、而源图片明显更大时，这个 prop 最有用。`resize` 方式会执行降采样，源尺寸与目标尺寸之间的图片质量损失显著，常常导致图片模糊。使用乘数后，解码出的图片会比目标尺寸略大、但小于源图片（如果源图片足够大）。这样就能让缩放操作在乘过倍数的图片上产生伪影，从而伪装出质量。

如果你的源图片尺寸为 200x200，目标尺寸为 24x24，则 `2.0` 的 resizeMultiplier 会告诉 Fresco 把图片降采样到 48x48。Fresco 会选取最接近的 2 的幂（即 50x50）并把图片解码为该尺寸的位图。没有乘数时，最接近的 2 的幂是 25x25。最终图片由系统缩小。

| 类型   | 默认值 |
| ------ | ------ |
| number | `1.0`  |

### `source`

图片源（远程 URL 或本地文件资源）。

这个 prop 也可以包含多个远程 URL，连同它们的宽度和高度一起指定，还可以带上 scale/其他 URI 参数。原生侧随后会根据测得的图片容器尺寸选择最佳的 `uri` 来显示。可以添加 `cache` 属性来控制网络请求与本地缓存的交互方式。（更多信息见[图片缓存控制](./images.md#cache-control)）。

当前支持的格式有 `png`、`jpg`、`jpeg`、`bmp`、`gif`、`webp`、`psd`（仅 iOS）。此外，iOS 还支持若干 RAW 图片格式。当前支持的相机型号列表请参阅 Apple 的文档（对于 iOS 12，见 https://support.apple.com/en-ca/HT208967）。

请注意，`webp` 格式在 iOS 上**只有**与 JavaScript 代码一起打包时才受支持。

| 类型                             |
| -------------------------------- |
| [ImageSource](./image.md#imagesource) |

### `src`

一个表示图片远程 URL 的字符串。该 prop 的优先级高于 `source` prop。

**示例：** `src={'https://reactnative.dev/img/tiny_logo.png'}`

| 类型   |
| ------ |
| string |

### `srcSet`

一个字符串，表示以逗号分隔的候选图片源列表。每个图片源包含一个图片 URL 和一个像素密度描述符。如果没有指定描述符，默认使用 `1x` 描述符。

如果 `srcSet` 不包含 `1x` 描述符，则把 `src` 中的值作为带 `1x` 描述符的图片源（如果提供了的话）。

该 prop 的优先级高于 `src` 和 `source` 两个 prop。

**示例：** `srcSet={'https://reactnative.dev/img/tiny_logo.png 1x, https://reactnative.dev/img/header_logo.svg 2x'}`

| 类型   |
| ------ |
| string |

### `style`

| 类型                                                                                                                                                     |
| -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Image Style Props](./image-style-props.md#props)、[Layout Props](./layout-props.md#props)、[Shadow Props](./shadow-props.md#props)、[Transforms](./transforms.md#transform) |

### `testID`

此元素的唯一标识符，用于 UI 自动化测试脚本。

| 类型   |
| ------ |
| string |

### `tintColor`

把所有非透明像素的颜色改为 `tintColor`。

| 类型               |
| ------------------ |
| [color](./colors.md) |

### `width`

图片组件的宽度。

| 类型   |
| ------ |
| number |

## 方法

### `abortPrefetch()` （Android）

```tsx
static abortPrefetch(requestId: number);
```

中止预取请求。

**参数：**

| 名称                                                           | 类型   | 说明                             |
| -------------------------------------------------------------- | ------ | --------------------------------------- |
| requestId（必填）                                              | number | `prefetch()` 返回的请求 id。 |

### `getSize()`

```tsx
static getSize(uri: string): Promise<{width: number, height: number}>;
```

在显示图片之前获取它的宽度和高度（以像素为单位）。如果图片找不到，或下载失败，该方法会失败。

为了获取图片尺寸，图片可能需要先被加载或下载，之后会被缓存。这意味着原则上你可以用该方法预加载图片，但它并非为此目的优化，将来可能会以不完全加载/下载图片数据的方式实现。预加载图片的正规、受支持的方式将作为单独的 API 提供。

**参数：**

| 名称                                                           | 类型   | 说明                |
| -------------------------------------------------------- | ------ | -------------------------- |
| uri（必填）                                              | string | 图片的位置。 |

### `getSizeWithHeaders()`

```tsx
static getSizeWithHeaders(
  uri: string,
  headers: {[index: string]: string}
): Promise<{width: number, height: number}>;
```

在显示图片之前获取它的宽度和高度（以像素为单位），并且可以为请求提供 headers。如果图片找不到，或下载失败，该方法会失败。它对静态图片资源也不起作用。

为了获取图片尺寸，图片可能需要先被加载或下载，之后会被缓存。这意味着原则上你可以用该方法预加载图片，但它并非为此目的优化，将来可能会以不完全加载/下载图片数据的方式实现。预加载图片的正规、受支持的方式将作为单独的 API 提供。

**参数：**

| 名称                                                           | 类型   | 说明                  |
| ------------------------------------------------------------ | ------ | ---------------------------- |
| uri（必填）                                              | string | 图片的位置。   |
| headers（必填）                                          | object | 请求的 headers。 |

### `prefetch()`

```tsx
await Image.prefetch(url);
```

预取一张远程图片，通过把它下载到磁盘缓存中供后续使用。返回一个解析为布尔值的 promise。

**参数：**

| 名称                                                     | 类型                                                  | 说明                                            |
| -------------------------------------------------------- | ----------------------------------------------------- | ------------------------------------------------------ |
| url（必填）                                              | string                                                | 图片的远程位置。                      |
| callback                                                 | function Android                                      | 会被以 `requestId` 调用的函数。 |

### `queryCache()`

```tsx
static queryCache(
  urls: string[],
): Promise<Record<string, 'memory' | 'disk' | 'disk/memory'>>;
```

执行缓存查询。返回一个 promise，它会解析为一个从 URL 到缓存状态的映射，例如 "disk"、"memory" 或 "disk/memory"。如果某个请求的 URL 不在映射中，说明它不在缓存里。

**参数：**

| 名称                                                      | 类型  | 说明                                |
| --------------------------------------------------------- | ----- | ------------------------------------------ |
| urls（必填）                                             | array | 要检查缓存状态的图片 URL 列表。 |

### `resolveAssetSource()`

```tsx
static resolveAssetSource(source: ImageSourcePropType): {
  height: number;
  width: number;
  scale: number;
  uri: string;
};
```

把资源引用解析为一个具有 `uri`、`scale`、`width` 和 `height` 属性的对象。

**参数：**

| 名称                                                      | 类型                                     | 说明                                                                  |
| ----------------------------------------------------------- | ---------------------------------------- | ---------------------------------------------------------------------------- |
| source（必填）                                           | [ImageSource](./image.md#imagesource)、number | 一个数字（`require('./foo.png')` 返回的不透明类型）或一个 ImageSource。 |

## 类型定义

### ImageCacheEnum （iOS）

一个枚举，可用于设置对可能被缓存的响应的缓存处理方式或策略。

| 类型                                                               | 默认值      |
| ------------------------------------------------------------------ | ----------- |
| enum(`'default'`, `'reload'`, `'force-cache'`, `'only-if-cached'`) | `'default'` |

- `default`：使用原生平台的默认策略。
- `reload`：该 URL 的数据将从原始源加载。不应使用任何已有缓存数据来满足 URL 加载请求。
- `force-cache`：将使用已有的缓存数据来满足请求，无论其年龄或过期日期如何。如果缓存中没有与该请求对应的数据，则从原始源加载数据。
- `only-if-cached`：将使用已有的缓存数据来满足请求，无论其年龄或过期日期如何。如果缓存中没有与某个 URL 加载请求对应的数据，则不尝试从原始源加载数据，并且认为该加载失败。

### ImageLoadEvent

`onLoad` 回调中返回的对象。

| 类型   |
| ------ |
| object |

**属性：**

| 名称   | 类型   | 说明                                |
| ------ | ------ | ----------------------------------- |
| source | object | [源对象](#source-object)            |

#### 源对象

**属性：**

| 名称   | 类型   | 说明                                                  |
| ------ | ------ | ------------------------------------------------------------ |
| width  | number | 已加载图片的宽度。                                   |
| height | number | 已加载图片的高度。                                  |
| uri    | string | 一个表示该图片资源标识符的字符串。 |

### ImageSource

| 类型                             |
| -------------------------------- |
| object、对象数组、number          |

**属性（以对象或对象数组传入时）：**

| 名称                                                             | 类型                                       | 说明                                                                                                                                                                                 |
| ------------------------------------------ | ------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| uri                                        | string                                     | 一个表示该图片资源标识符的字符串，可以是 http 地址、本地文件路径，或静态图片资源的名称。                              |
| width                                      | number                                     | 如果构建时已知可以指定，此时该值会用于设置 `<Image/>` 组件的默认尺寸。                                                     |
| height                                     | number                                     | 如果构建时已知可以指定，此时该值会用于设置 `<Image/>` 组件的默认尺寸。                                                     |
| scale                                      | number                                     | 用于表示图片的缩放系数。未指定时默认为 `1.0`，意味着一个图片像素对应一个显示点 / DIP。                                   |
| bundle（iOS）                              | string                                     | 图片所在的 iOS 资源 bundle。未设置时默认为 `[NSBundle mainBundle]`。                                                    |
| method                                     | string                                     | 要使用的 HTTP Method。未指定时默认为 `'GET'`。                                                                        |
| headers                                    | object                                     | 一个对象，表示随远程图片请求一起发送的 HTTP headers。                                                           |
| body                                       | string                                     | 随请求发送的 HTTP body。它必须是合法的 UTF-8 字符串，并且会完全按指定内容发送，不额外施加编码（例如 URL 转义或 base64）。 |
| cache（iOS）                               | [ImageCacheEnum](./image.md#imagecacheenum-ios) | 决定请求如何处理可能被缓存的响应。                                                                                    |

**如果传入数字：**

- `number` —— 由 `require('./image.jpg')` 之类返回的不透明类型。
