---
source_url: https://docs.expo.dev/versions/latest/sdk/image
source_hash: sha256:e3bffef42ca701a61bf8bcfdf50ca23ea053d8adf3e16a7489a1ce95a739e574
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Image

一个跨平台、高性能的 React 组件，用于加载和渲染图片。

Android, iOS, tvOS, Web, Included in Expo Go

推荐版本：~58.0.19

`expo-image` 是一个跨平台 React 组件，用于加载和渲染图片。

**主要特性：**

-   为速度而设计
-   支持多种图片格式（包括动图）
-   磁盘缓存与内存缓存
-   支持 [BlurHash](https://blurha.sh) 和 [ThumbHash](https://evanw.github.io/thumbhash/) —— 图片占位符的紧凑表示形式
-   源发生变化时在图片之间过渡（不再有闪烁！）
-   实现了 CSS 的 [`object-fit`](https://developer.mozilla.org/en-US/docs/Web/CSS/object-fit) 和 [`object-position`](https://developer.mozilla.org/en-US/docs/Web/CSS/object-position) 属性（参见 [`contentFit`](./image.md#contentfit) 和 [`contentPosition`](./image.md#contentposition) 属性）
-   底层使用高性能的 [`SDWebImage`](https://github.com/SDWebImage/SDWebImage) 和 [`Glide`](https://github.com/bumptech/glide)

**支持的图片格式**

| Format | Android | iOS | Web |
| --- | --- | --- | --- |
| WebP | ✓ | ✓ | ✓ |
| PNG / APNG | ✓ | ✓ | ✓ |
| AVIF | ✓ | ✓ | ✓ |
| HEIC | ✓ | ✓ | ✗ [尚未被采用](https://caniuse.com/heif) |
| JPEG | ✓ | ✓ | ✓ |
| GIF | ✓ | ✓ | ✓ |
| SVG | ✓ | ✓ † | ✓ |
| ICO | ✓ | ✓ | ✓ |
| ICNS | ✗ | ✓ | ✗ |
| PSD (composite preview) | ✗ | ✓ | ✗ |

> † 在 iOS 上，系统 SVG 解码器并不能处理所有合法的路径。当椭圆弧命令（`A` 或 `a`）包含不止一组参数，且 `large-arc-flag` 与 `sweep-flag` 被紧凑地写在一起时，可能渲染失真甚至完全不渲染。大多数 SVG 压缩工具都会输出这种紧凑形式，例如 `a6 6 0 0111.573-2.226 3.75 3.75 0 014.133 4.303`。要修复该文件，可以用空格把这两个标志分开（`a6 6 0 0 1 11.573 -2.226 3.75 3.75 0 0 1 4.133 4.303`），或者为每一段弧单独使用一条命令。如果需要更广泛的 SVG 支持，请使用 [`react-native-svg`](./svg.md)，它能正确渲染这些路径。

## 安装

```sh
# npm
npx expo install expo-image

# yarn
yarn expo install expo-image

# pnpm
pnpm expo install expo-image

# bun
bun expo install expo-image
```

如果你要在[现有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保已在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 在应用配置中配置

你可以通过 `expo-image` 的 [config plugin](https://docs.expo.dev/config-plugins/introduction.md) 配置构建期设置。把该插件添加到 **app.json** 或 **app.config.js** 的 `plugins` 数组中，然后重新构建原生工程。

### 使用 config plugin 的 app.json 示例

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-image",
        {
          "disableLibdav1d": true
        }
      ]
    ]
  }
}
```

### 可配置属性

| Name | Default | Description |
| --- | --- | --- |
| `disableLibdav1d` | `false` | 仅适用于：iOS。当为 `true` 时，跳过添加自带的 `libavif/libdav1d` Pod。当其他依赖（例如 `FFmpegKit`）已经链接了 `libdav1d` 时可使用该选项。禁用该 Pod 会移除 iOS 上的 AVIF 图片支持，除非有其他可用的解码器。 |

#### 你是否在现有 React Native 应用中使用该库？

如果你没有使用 Continuous Native Generation（[CNG](../../../workflow/continuous-native-generation.md)），或者正在手动使用原生 **ios** 工程，请在运行 `pod install` 之前设置 shell 环境变量 `EXPO_IMAGE_DISABLE_LIBDAV1D=1`，以达到相同效果。你也可以在 `Podfile` 顶部添加 `ENV['EXPO_IMAGE_DISABLE_LIBDAV1D'] ||= '0'`。

## 用法

```jsx
import { Image } from 'expo-image';
import { StyleSheet, View } from 'react-native';

const blurhash =
  '|rF?hV%2WCj[ayj[a|j[az_NaeWBj@ayfRayfQfQM{M|azj[azf6fQfQfQIpWXofj[ayj[j[fQayWCoeoeaya}j[ayfQa{oLj?j[WVj[ayayj[fQoff7azayj[ayj[j[ayofayayayj[fQj[ayayj[ayfjj[j[ayjuayj[';

export default function App() {
  return (
    <View style={styles.container}>
      <Image
        style={styles.image}
        source="https://picsum.photos/seed/696/3000/2000"
        placeholder={{ blurhash }}
        contentFit="cover"
        transition={1000}
      />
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
  image: {
    flex: 1,
    width: '100%',
    backgroundColor: '#0553',
  },
});
```

### 使用来自原生资源的图片

打包在 Xcode 资源目录或 Android drawable 资源中的图片，可以通过名称加载：`source={{ uri: 'app_icon' }}`。请省略文件扩展名，并手动提供图片尺寸：

```tsx
import { Image } from 'expo-image';

export default function AppIcon() {
  return <Image source={{ uri: 'app_icon' }} style={{ width: 40, height: 40 }} />;
}
```

### 使用 React Native 的资源目录

在 iOS 上，React Native 可以把通过 `require()` 引入的 PNG 和 JPEG 图片编译进资源目录，而不是把它们作为单独文件复制进应用。Apple 的 app thinning 随后会移除设备不需要的倍数版本。要启用该功能，请在[应用配置](../../../workflow/configuration.md)的 [`ios.infoPlist`](../config/app.md#infoplist) 下设置 `RCTUseAssetCatalog` 键，并做一次干净构建。增量构建会保留上一次构建留下的文件，因此修改该键后请清理构建文件夹。

```json app.json
{
  "expo": {
    "ios": {
      "infoPlist": {
        "RCTUseAssetCatalog": true
      }
    }
  }
}
```

`Image` 组件加载资源目录图片的方式与加载其他内置图片相同，但有几项限制：

-   `Image.prefetch`、`Image.generateBlurhashAsync`、`Image.generateThumbhashAsync` 和 `Image.writeToCacheAsync` 会读取源路径上的文件，而资源目录图片在应用中并不存在该文件，因此它们对资源目录图片会失败。
-   `Image.loadAsync` 会忽略 `maxWidth` 和 `maxHeight` 选项，按内置尺寸返回图片。
-   动画 PNG 只会渲染为单帧，因为资源目录不支持动画。

### 缓存图片

在使用默认的 [`cachePolicy`](./image.md#cachepolicy) `'disk'` 时，`Image` 会把从 URL 加载的每张图片存入磁盘缓存。在 Android 和 iOS 上，磁盘缓存不遵循图片响应中的 `Cache-Control` 或 `Expires` 头。图片在缓存中保留多久取决于平台：

-   **Android**：Glide 会在应用的缓存目录中最多保留 250 MB 图片。当缓存超过 250 MB 时，Glide 会移除最近最少使用的图片，直到缓存低于该上限。已缓存的图片不会过期。
-   **iOS**：如果应用一周内没有从磁盘缓存读取某张图片，SDWebImage 会移除它。该清理会在应用进入后台或终止时执行。磁盘缓存默认没有大小限制。要设置限制，请向 [`Image.configureCache()`](./image.md#configurecacheconfig) 传入 `maxDiskSize`。如果缓存仍大于限制，SDWebImage 会移除最近最少使用的图片，直到缓存低于该限制的一半。
-   **Web**：浏览器的 HTTP 缓存会存储该图片，并遵循响应的缓存头。

内存缓存（由 `'memory'` 和 `'memory-disk'` 缓存策略使用）仅在应用运行期间有效。当设备存储空间不足时，Android 和 iOS 也可能删除应用缓存目录中的文件。

要在 Android 和 iOS 上移除已缓存的图片，请调用 [`Image.clearDiskCache()`](./image.md#cleardiskcache) 或 [`Image.clearMemoryCache()`](./image.md#clearmemorycache)。要从同一个 URL 加载更新后的图片，可以在 URL 中添加版本查询参数，或在 source 上设置新的 `cacheKey`。在 Android 和 iOS 上，你也可以把 `cachePolicy` 设为 `'none'`。

## API

```js
import { Image } from 'expo-image';
```

## 组件

### `Image`

支持的平台：Android、iOS、tvOS、Web。

类型：React.[PureComponent](https://react.dev/reference/react/PureComponent)<[ImageProps](./image.md#imageprops)\>

部分属性来自 React Native Image，Expo Image 为便于迁移而（或多或少地）支持它们，但它们全部已废弃，将来可能被移除。

ImageProps

### `accessibilityElementsHidden`

支持的平台：iOS。

可选 • 类型：`boolean` • 默认值：`false`

一个布尔值，指示图片中包含的无障碍元素是否对屏幕阅读器隐藏。

### `accessibilityLabel`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`string` • 默认值：`undefined`

用户与图片交互时由屏幕阅读器朗读的文本。在 web 上会设置 `alt` 标签，供网络爬虫和链接遍历使用。

### `accessible`

支持的平台：Android、iOS。

可选 • 类型：`boolean` • 默认值：`false`

为 true 时，表示该视图是一个无障碍元素。当视图是无障碍元素时，它会把子元素组合成单个可选中的组件。

在 Android 上，`accessible` 属性会被转换为原生的 `isScreenReaderFocusable`，因此它只影响屏幕阅读器的行为。

### `allowDownscaling`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`boolean` • 默认值：`true`

图片是否应降采样以匹配视图容器的大小。关闭该功能可能会对应用性能产生负面影响，尤其是在处理大尺寸资源时。不过这样可以让图片缩放更平滑，最终用户也始终能获得尽可能高画质的资源。

当 `contentFit` 属性设为 `none` 或 `fill` 时，永远不会使用降采样。

### `alt`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`string` • 默认值：`undefined`

用户与图片交互时由屏幕阅读器朗读的文本。在 web 上会设置 `alt` 标签，供网络爬虫和链接遍历使用。它是 `accessibilityLabel` 的别名。

### `autoplay`

支持的平台：Android、iOS。

可选 • 类型：`boolean` • 默认值：`true`

决定当图片是动图时是否自动开始播放。

### `blurRadius`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`number` • 默认值：`0`

模糊半径，单位为点，`0` 表示没有模糊效果。该效果不会应用到占位符上。

### `cachePolicy`

支持的平台：Android、iOS、tvOS、Web。

可选 • 字面量类型：`union` • 默认值：`'disk'`

决定是否缓存图片以及缓存位置：磁盘、内存或两者都缓存。

-   `'none'` - 完全不缓存图片。

-   `'disk'` - 如果磁盘缓存中存在图片就从缓存读取，否则先下载再存入磁盘。

-   `'memory'` - 图片缓存在内存中。当你多次渲染高分辨率图片时可能有帮助。内存缓存可能会被很快清空，以避免高内存占用和内存溢出异常的风险。

-   `'memory-disk'` - 图片缓存在内存中，但会回退到磁盘缓存。

可接受的值：`'none'` | `'disk'` | `'memory'` | `'memory-disk'` | `null`

### `contentFit`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`ImageContentFit` • 默认值：`'cover'`

决定图片应如何调整大小以适配其容器。该属性以多种方式告诉图片填充容器，例如“保持宽高比”或“拉伸并尽可能占满空间”。它对应 CSS 的 [`object-fit`](https://developer.mozilla.org/en-US/docs/Web/CSS/object-fit) 属性。

-   `'cover'` - 图片在保持宽高比的同时缩放以填满容器框。如果图片的宽高比与容器框的宽高比不一致，则会裁剪图片以适配。

-   `'contain'` - 图片在保持宽高比的同时放大或缩小，以完整放入容器框内。

-   `'fill'` - 图片缩放以完全填满容器框。必要时图片会被拉伸或压扁以适配。

-   `'none'` - 图片不调整大小，默认居中。指定该值时，可以用 [`contentPosition`](./image.md#contentposition) 属性精确控制位置。

-   `'scale-down'` - 图片按 `none` 或 `contain` 中能得到更小实际图片尺寸的那种方式调整大小。

### `contentPosition`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：[ImageContentPosition](./image.md#imagecontentposition) • 默认值：`'center'`

与 [`contentFit`](./image.md#contentfit) 一起使用，用于指定图片如何以其自身容器内的 x/y 坐标定位。等同于 CSS 的 [`object-position`](https://developer.mozilla.org/en-US/docs/Web/CSS/object-position) 属性。

### `decodeFormat`

支持的平台：Android。

可选 • 类型：`ImageDecodeFormat` • 默认值：`'argb'`

图片数据解码时使用的格式。并不保证平台会使用指定的格式。

-   `'argb'` - 图片被解码为带 alpha 通道的 32 位色彩空间（[https://developer.android.com/reference/android/graphics/Bitmap.Config#ARGB_8888](https://developer.android.com/reference/android/graphics/Bitmap.Config#ARGB_8888)）。

-   `'rgb'` - 图片被解码为不带 alpha 通道的 16 位色彩空间（[https://developer.android.com/reference/android/graphics/Bitmap.Config#RGB_565](https://developer.android.com/reference/android/graphics/Bitmap.Config#RGB_565)）。

> **已废弃：** 为 [React Native Image 的 `defaultSource`](https://reactnative.dev/docs/image#defaultsource) 提供兼容。请改用 [`placeholder`](./image.md#placeholder) 属性。

### `defaultSource`

支持的平台：Android、iOS、tvOS、Web。

可选 • 字面量类型：`union`

可接受的值：[ImageSource](./image.md#imagesource) | `null`

### `draggable`

支持的平台：Web。

可选 • 类型：`boolean` • 默认值：`undefined`

在 web 上 `img` 元素是否可拖动。

### `enableLiveTextInteraction`

支持的平台：iOS 16.0+。

可选 • 类型：`boolean` • 默认值：`false`

启用与图片的实况文本（Live Text）交互。更多细节请查看 Apple 的[官方文档](https://developer.apple.com/documentation/visionkit/enabling_live_text_interactions_with_images)。

### `enforceEarlyResizing`

支持的平台：iOS。

可选 • 类型：`boolean` • 默认值：`false`

强制提前调整图片大小以匹配容器尺寸。该选项有助于减少图片视图的内存占用，尤其是当图片大于容器时。当图片视图被动态调整大小时，它可能影响 `resizeType` 和 `contentPosition` 属性。

> **已废弃：** 为 [React Native Image 的 `fadeDuration`](https://reactnative.dev/docs/image#fadeduration-android) 提供兼容。请改用 [`transition`](./image.md#transition) 并指定持续时间。

### `fadeDuration`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`number`

### `focusable`

支持的平台：Android。

可选 • 类型：`boolean` • 默认值：`false`

该 View 是否应可通过非触摸输入设备聚焦，并能通过硬件键盘获得焦点。

### `loading`

支持的平台：Web。

可选 • 字面量类型：`string` • 默认值：`` `'lazy'`（当 `responsivePolicy` 为 `'static'` 时，否则为 `'eager'`） ``

设置 `<img>` 元素上的 HTML [`loading`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/img#loading) 属性。对原生平台没有影响。

-   `'lazy'` - 延迟到图片接近视口时再加载。
-   `'eager'` - 立即加载图片。

当 `responsivePolicy` 为 `'static'`（默认策略）时默认为 `'lazy'`，因为 `static` 所使用的 `sizes="auto"` 源选择只对延迟加载的图片生效。

可接受的值：`'lazy'` | `'eager'`

> **已废弃：** 为 [React Native Image 的 `loadingIndicatorSource`](https://reactnative.dev/docs/image#loadingindicatorsource) 提供兼容。请改用 [`placeholder`](./image.md#placeholder) 属性。

### `loadingIndicatorSource`

支持的平台：Android、iOS、tvOS、Web。

可选 • 字面量类型：`union`

可接受的值：[ImageSource](./image.md#imagesource) | `null`

### `onDisplay`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`() => void`

在图片视图成功渲染源图片时调用。

### `onError`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：(event: [ImageErrorEventData](./image.md#imageerroreventdata)) => void

在图片获取出错时调用。

### `onLoad`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：(event: [ImageLoadEventData](./image.md#imageloadeventdata)) => void

在图片加载成功完成时调用。

### `onLoadEnd`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`() => void`

在图片加载成功或失败时调用。

### `onLoadStart`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`() => void`

在图片开始加载时调用。

### `onProgress`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：(event: [ImageProgressEventData](./image.md#imageprogresseventdata)) => void

在图片加载过程中调用。在图片加载完成之前可能被多次调用。事件对象提供了目前已加载字节数以及预期总大小的详细信息。

### `placeholder`

支持的平台：Android、iOS、tvOS、Web。

可选 • 字面量类型：`union`

在加载正式图片、且尚未显示任何图片或 source 未设置时显示的图片。

> **注意**：占位符的 content fit 默认值是 'scale-down'，与源图片的默认值不同。使用分辨率较低的占位符可能因其与最终图片之间的缩放差异而导致闪烁。为避免这种情况，可以把 [`placeholderContentFit`](./image.md#placeholdercontentfit) 设为与 [`contentFit`](./image.md#contentfit) 相同的值。

可接受的值：`string` | `number` | `string[]` | [ImageSource](./image.md#imagesource) | [SharedRef](https://docs.expo.dev/versions/v58.0.0/sdk/expo.md#sharedreftype)<'image', Record<never, never\>\> | [ImageSource[]](https://docs.expo.dev/versions/latest/sdk/image.md#imagesource) | `null`

### `placeholderContentFit`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`ImageContentFit` • 默认值：`'scale-down'`

决定占位符应如何调整大小以适配其容器。可用的缩放模式与 [`contentFit`](./image.md#contentfit) 属性相同。

### `preferHighDynamicRange`

支持的平台：iOS 17.0+、tvOS 17.0+。

可选 • 类型：`boolean` • 默认值：`false`

控制图片视图是否可以利用扩展动态范围（EDR）。如果你想支持高动态范围（HDR）图片就使用该属性，否则所有图片都会以标准动态范围（SDR）渲染。

### `priority`

支持的平台：Android、iOS、tvOS、Web。

可选 • 字面量类型：`union` • 默认值：`'normal'`

完成加载的优先级。如果同时有多个加载排队，优先级更高的加载会先开始。优先级属于尽力而为，不保证加载开始或完成的顺序。

可接受的值：`'normal'` | `'low'` | `'high'` | `null`

### `recyclingKey`

支持的平台：Android、iOS。

可选 • 字面量类型：`union` • 默认值：`null`

更改该属性会在加载并渲染最终图片之前，把图片视图的内容重置为空白或占位符。这对于 [FlashList](https://github.com/shopify/flash-list) 之类的各种回收视图特别有用，可以避免在新图片完全加载之前显示上一张图片。

可接受的值：`string` | `null`

> **已废弃：** 为 [React Native Image 的 `resizeMode`](https://reactnative.dev/docs/image#resizemode) 提供兼容。注意完全不支持 `"repeat"` 选项。请改用功能更强大的 [`contentFit`](./image.md#contentfit) 和 [`contentPosition`](./image.md#contentposition) 属性。

### `resizeMode`

支持的平台：Android、iOS、tvOS、Web。

可选 • 字面量类型：`string`

可接受的值：`'center'` | `'cover'` | `'contain'` | `'repeat'` | `'stretch'`

### `responsivePolicy`

支持的平台：Web。

可选 • 字面量类型：`string` • 默认值：`'static'`

控制 web 上如何根据容器或视口大小选择图片源。

如果设为 `'static'`，浏览器会从生成的 `srcset`/`sizes` 组合中选择源。可与静态渲染配合使用。生成的 `sizes` 以 `auto` 关键字开头，因此支持该关键字的浏览器会根据图片实际渲染的布局尺寸选择源。这要求图片延迟加载，这也是 `static` 会把 `loading` 默认为 `'lazy'` 的原因（传入 `loading="eager"` 可以退出该行为，此时 `sizes="auto"` 会被忽略）。对于尚不支持 `sizes="auto"` 的浏览器，`sizes` 会回退到各源自身的断点（只有设置了已废弃的 `webMaxViewportWidth` 的源才会输出断点），最后回退到 `100vw`。

如果设为 `'initial'`，组件会在挂载时根据容器大小选择正确的源。不能与静态渲染配合使用。

如果设为 `'live'`，组件会在每次调整大小时根据容器大小选择正确的源。不能与静态渲染配合使用。

可接受的值：`'static'` | `'live'` | `'initial'`

### `sfEffect`

支持的平台：iOS 17.0+。

可选 • 字面量类型：`union`

SF Symbol 效果动画。可以是单个效果字符串、一个效果对象，或由效果字符串和/或对象组成的数组。

示例

```tsx
// Single effect as string
sfEffect="bounce"

// Single effect as object with options
sfEffect={{ effect: "bounce", repeat: -1, scope: "by-layer" }}

// Array of mixed strings and objects
sfEffect={["bounce", { effect: "pulse", repeat: -1 }]}
```

可接受的值：[SFSymbolEffect](./image.md#sfsymboleffect) | `null`

### `source`

支持的平台：Android、iOS、tvOS、Web。

可选 • 字面量类型：`union`

图片源，可以是远程 URL、本地文件资源，或 `require()` 函数返回的数字。当以源数组形式提供时，会选择最适配容器尺寸且最接近屏幕缩放比例的源。这种情况下务必提供 `width`、`height` 和 `scale` 属性。

对于 SF Symbols（iOS），请使用 `sf:` 前缀加符号名称，例如 `sf:star.fill`。

> **注意**：完整的 SF Symbols 列表请参见 [Apple 的 SF Symbols 目录](https://developer.apple.com/sf-symbols/) 或 [`sf-symbols-typescript`](https://github.com/nandorojo/sf-symbols-typescript) 库的文档。

可接受的值：`number` | `string[]` | `string & undefined` | [ImageSource](./image.md#imagesource) | [SharedRef](https://docs.expo.dev/versions/v58.0.0/sdk/expo.md#sharedreftype)<'image', Record<never, never\>\> | [ImageSource[]](https://docs.expo.dev/versions/latest/sdk/image.md#imagesource) | `sf:<symbol>`

### `svgVariables`

支持的平台：Android、iOS。

可选 • 字面量类型：`union`

SVG 源通过 `var()` 引用的 [CSS 自定义属性](https://developer.mozilla.org/en-US/docs/Web/CSS/--*)的取值。每一项都会在文档被解析之前替换进去，因此图片仍然是矢量图，这与 iOS 上用 `tintColor` 着色的 SVG 不同。

由于替换发生在文档本身，同一个 SVG 的不同部分可以赋予不同的值，因此单个文档可以用多种颜色着色。

取值不限于颜色。任何自定义属性所代表的内容，例如 `stroke-width` 或 `opacity`，都会以同样的方式替换。键包含开头的 `--`。值按原样插入，不能引用其他自定义属性：像 `'var(--other)'` 这样的值不会被解析。要引用文档定义的 paint server，请使用 `url(#id)`。

未提供的属性会回退到其自身 `var()` 中声明的值。若没有回退值，该声明会被丢弃，渲染器会使用自己的默认值。使用了 `var()` 的 SVG 即使未设置该属性也会按其回退值渲染。为浏览器编写的文档在应用中看起来是一样的。

> **注意：** 颜色必须是 SVG 本身能理解的值，例如 `'#ff0000'` 或 `'red'`。`PlatformColor` 之类的 React Native 颜色描述符不会被解析。

> **注意：** `tintColor` 会应用在替换后的文档之上。它用单一颜色填充每个像素，因此颜色值会被它掩盖，而宽度、不透明度等其他值仍然生效。在 iOS 上，这种情况下图片会被栅格化，与单独使用 `tintColor` 时相同。

对非 SVG 的源没有影响。

示例

```tsx
// house.svg contains fill="var(--roof, #888)" and fill="var(--wall, #ccc)"
<Image
  source={require('./house.svg')}
  svgVariables={{ '--roof': '#ee3333', '--wall': '#3399ff', '--stroke-width': 2 }}
/>
```

可接受的值：`Record<string, string | number>` | `null`

### `tintColor`

支持的平台：Android、iOS、tvOS、Web。

可选 • 字面量类型：`union` • 默认值：`null`

用于给模板图片（只有不透明度有意义的位图）着色的颜色。该颜色会应用到每个非透明像素，使图片的形状呈现该颜色。该效果不会应用到占位符上。

注意 `useImage` 的 options 参数也有 `tintColor` 字段。当你把 `useImage` 的结果作为 `source` 时，请改用它的 `tintColor`。

可接受的值：`string` | `null`

### `transition`

支持的平台：Android、iOS、tvOS、Web。

可选 • 字面量类型：`union`

描述切换图片源时图片视图应如何过渡内容。  
如果以数字形式提供，表示 `'cross-dissolve'` 效果的持续时间（毫秒）。

可接受的值：`number` | [ImageTransition](./image.md#imagetransition) | `null`

### `useAppleWebpCodec`

支持的平台：iOS。

可选 • 类型：`boolean` • 默认值：`true`

是否使用 Apple 默认的 WebP 编解码器。

把该属性设为 `false` 可以使用官方符合标准的 [libwebp](https://github.com/webmproject/libwebp) 编解码器处理 WebP 图片。Apple 的默认实现更快、占用内存更少，但渲染动图时可能出现混合错误或播放帧率不正确。有些动画 WebP 文件用 Apple 的编解码器解码非常慢，这会让图片需要很长时间才能出现，并在加载期间持续占用一个 CPU 核心。如果遇到这种情况，可以尝试把该属性设为 `false` 切换到 libwebp。

> **参见：** [https://github.com/SDWebImage/SDWebImage/wiki/Advanced-Usage#awebp-coder](https://github.com/SDWebImage/SDWebImage/wiki/Advanced-Usage#awebp-coder)

#### 继承的属性

-   [Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<[ViewProps](https://reactnative.dev/docs/view#props), 'style' | 'children'\>

### `ImageBackground`

支持的平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[ImageBackgroundProps](./image.md#imagebackgroundprops)\>

它允许你把图片用作背景，并在其上渲染其他内容。它继承 `Image` 的所有属性，但为容器和背景图片本身提供各自独立的样式控制。

ImageBackgroundProps

### `imageStyle`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：StyleProp<[ImageStyle](./image.md#imagestyle)\>

图片的样式对象。

### `style`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：StyleProp<[ViewStyle](https://reactnative.dev/docs/view-style-props)\>

图片容器的样式。

#### 继承的属性

-   [Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<[ImageProps](./image.md#imageprops), 'style'\>

## 静态方法

### `clearDiskCache()`

支持的平台：Android、iOS。

异步清除磁盘缓存中的所有图片。

返回：`Promise<boolean>`

一个在操作成功时解析为 `true` 的 Promise。当 Activity 不再可用时，在 Android 上它可能解析为 `false`。在 Web 上解析为 `false`。

### `clearMemoryCache()`

支持的平台：Android、iOS。

异步清除内存中存储的所有图片。

返回：`Promise<boolean>`

一个在操作成功时解析为 `true` 的 Promise。当 Activity 不再可用时，在 Android 上它可能解析为 `false`。在 Web 上解析为 `false`。

### `configureCache(config)`

支持的平台：iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `config` | [ImageCacheConfig](./image.md#imagecacheconfig) | 缓存配置。 |

  

配置图片缓存。这使你可以管理缓存的淘汰策略。

返回：`void`

### `generateBlurhashAsync(source, numberOfComponents)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `source` | `string \| ImageRef` | 图片源，可以是 URL（字符串）或 ImageRef |
| `numberOfComponents` | `[number, number] \| { height: number, width: number }` | 生成 blurhash 时使用的分量数量。必须在 1 到 9 之间。默认为 `[4, 3]`。 |

  

从图片异步生成 [Blurhash](https://blurha.sh)。

返回：`Promise<string | null>`

一个解析为 blurhash 字符串的 Promise。

### `generateThumbhashAsync(source)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `source` | `string \| ImageRef` | 图片源，可以是 URL（字符串）或 ImageRef |

  

从图片异步生成 [Thumbhash](https://evanw.github.io/thumbhash/)。

返回：`Promise<string>`

一个解析为 thumbhash 字符串的 Promise。

### `getCachePathAsync(cacheKey)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `cacheKey` | `string` | 所请求图片的缓存键。除非你设置了自定义缓存键，否则它就是图片的源 URL。 |

  

异步检查磁盘缓存中是否存在某张图片，如果存在则解析为该缓存图片的路径。

返回：`Promise<string | null>`

一个解析为缓存图片路径的 Promise。如果图片不在缓存中，它会解析为 `null`。

### `loadAsync(source, options)`

支持的平台：Android、iOS、Web。

| Parameter | Type |
| --- | --- |
| `source` | string \| number \| [ImageSource](./image.md#imagesource) |
| `options`(optional) | [ImageLoadOptions](./image.md#imageloadoptions) |

  

从给定源把图片加载到内存，并解析为引用该原生图片实例的对象。

在 Android 上，当既未提供 `maxWidth` 也未提供 `maxHeight` 时，大图片可能被降采样以适配平台的位图大小限制。返回的 `ImageRef.width` 和 `ImageRef.height` 反映的是解码后的尺寸，可能与原始尺寸或 iOS 上的值不同。

返回：`Promise<ImageRef>`

### `prefetch(urls, cachePolicy)`

支持的平台：Android、iOS、tvOS、Web。

重载 #1

| Parameter | Type | Description |
| --- | --- | --- |
| `urls` | `string \| string[]` | 要预取的图片 URL 字符串或 URL 数组。 |
| `cachePolicy`(optional) | `'disk' \| 'memory' \| 'memory-disk'` | 预取图片使用的缓存策略。 |

  

预加载给定 URL 上的图片，之后可在图片视图中使用。预加载的图片默认会缓存到内存和磁盘，因此请确保使用 `disk`（默认）或 `memory-disk` [缓存策略](./image.md#cachepolicy)。

返回：`Promise<boolean>`

一个在所有图片都成功预取后立即解析为 `true` 的 Promise。如果某张图片预取失败，无论其他图片是否已完成预取，该 Promise 都会立即解析为 `false`。

### `prefetch(urls, options)`

支持的平台：Android、iOS、tvOS、Web。

重载 #2

| Parameter | Type | Description |
| --- | --- | --- |
| `urls` | `string \| string[]` | 要预取的图片 URL 字符串或 URL 数组。 |
| `options`(optional) | [ImagePrefetchOptions](./image.md#imageprefetchoptions) | 预取图片的选项。 |

  

预加载给定 URL 上的图片，之后可在图片视图中使用。预加载的图片默认会缓存到内存和磁盘，因此请确保使用 `disk`（默认）或 `memory-disk` [缓存策略](./image.md#cachepolicy)。

返回：`Promise<boolean>`

一个在所有图片都成功预取后立即解析为 `true` 的 Promise。如果某张图片预取失败，无论其他图片是否已完成预取，该 Promise 都会立即解析为 `false`。

### `readFromCacheAsync(cacheKey)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `cacheKey` | `string` | 读取图片所用的缓存键。除非你设置了自定义缓存键，否则它就是图片的源 URL。 |

  

异步读取缓存在给定缓存键下的图片，并解析为一个 [`ImageRef`](./image.md#imageref)，可以直接传给图片视图的 [`source`](./image.md#imagesource)。当该键没有缓存的图片时解析为 `null`。

返回：`Promise<ImageRef | null>`

一个解析为缓存图片引用的 Promise，如果未缓存则为 `null`。

### `writeToCacheAsync(source, cacheKey)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `source` | `string \| ImageRef` | 要缓存的图片，可以是本地文件 URI（`string`）或 [`ImageRef`](./image.md#imageref)。注意：从 ImageRef 缓存动图（GIF、APNG、动画 WebP）会把它压平为单帧，因为该引用持有的是解码后的图片而不是原始编码字节。要无损地写入动图，请改为传入它的本地文件 URI。 |
| `cacheKey` | `string` | 存储图片所用的缓存键。之后渲染该图片时，请在 [`source`](./image.md#imagesource) 的 `cacheKey` 中传入相同的值。 |

  

异步把本地图片写入给定缓存键下的磁盘缓存，而无需通过网络获取。可以用它来把你设备上已有的图片写入缓存，例如 `expo-image-picker` 返回的图片，或通过 `expo-file-system` 下载的图片。之后加载在该 [`source`](./image.md#imagesource) 中使用相同 `cacheKey` 的图片时，就会直接从缓存读取。

返回：`Promise<void>`

一个在图片写入磁盘缓存后解析的 Promise。

## 组件方法

### `getAnimatableRef()`

支持的平台：Android、iOS、tvOS、Web。

返回：`View | Image | null`

### `lockResourceAsync()`

支持的平台：Android、iOS。

通过锁定资源来阻止其被重新加载。

返回：`Promise<void>`

### `reloadAsync()`

支持的平台：Android、iOS。

重新加载资源，忽略锁定。

返回：`Promise<void>`

### `startAnimating()`

支持的平台：Android、iOS。

如果视图中的图片是动图，则异步开始播放。

返回：`Promise<void>`

### `stopAnimating()`

支持的平台：Android、iOS。

如果视图中的图片是动图，则异步停止播放。

返回：`Promise<void>`

### `unlockResourceAsync()`

支持的平台：Android、iOS。

释放资源上的锁，允许其被重新加载。

返回：`Promise<void>`

## Hooks

### `useImage(source, options, dependencies)`

支持的平台：Android、iOS、Web。

| Parameter | Type |
| --- | --- |
| `source` | string \| number \| [ImageSource](./image.md#imagesource) |
| `options`(optional) | [ImageLoadOptions](./image.md#imageloadoptions) |
| `dependencies`(optional) | `DependencyList` |

  

一个从给定源加载图片的 Hook，返回对原生图片实例的引用，在首次成功加载图片之前为 `null`。

每当所提供 source 的 `uri` 发生变化时，它都会加载新图片。若要在其他场景下触发重新加载，可以额外提供一个依赖列表。

在 Android 上，当既未提供 `maxWidth` 也未提供 `maxHeight` 时，大图片可能被降采样以适配平台的位图大小限制。返回的 `ImageRef.width` 和 `ImageRef.height` 反映的是解码后的尺寸，可能与原始尺寸或 iOS 上的值不同。

> 请不要在没有指定尺寸约束的情况下用该 Hook 处理大图片，因为内存占用过大会导致崩溃。建议使用 `maxWidth` 或 `maxHeight` 选项，按你的使用场景适当缩小图片。

返回：`ImageRef | null`

示例

```ts
import { useImage, Image } from 'expo-image';
import { Text } from 'react-native';

export default function MyImage() {
  const image = useImage('https://picsum.photos/1000/800', {
    maxWidth: 800,
    onError(error, retry) {
      console.error('Loading failed:', error.message);
    }
  });

  if (!image) {
    return <Text>Image is loading...</Text>;
  }

  return <Image source={image} style={{ width: image.width / 2, height: image.height / 2 }} />;
}
```

## 类

### `ImageRef`

支持的平台：Android、iOS、tvOS、Web。

类型：Class extends [SharedRef](https://docs.expo.dev/versions/v58.0.0/sdk/expo.md#sharedreftype)<'image'\>

一个引用原生图片实例的对象 —— Android 上是 [Drawable](https://developer.android.com/reference/android/graphics/drawable/Drawable)，iOS 上是 [UIImage](https://developer.apple.com/documentation/uikit/uiimage)。该类的实例可以作为 source 传给 [Image](./image.md#image) 组件，此时图片会立即渲染，因为它的原生表示已经在内存中可用。

ImageRef 属性

### `height`

支持的平台：Android、iOS、tvOS、Web。

只读 • 类型：`number`

图片的逻辑高度。把它乘以 `scale` 属性中的值即可得到以像素为单位的高度。

### `isAnimated`

支持的平台：Android、iOS、tvOS、Web。

可选 • 只读 • 类型：`boolean`

所引用的图片是否为动图。

### `mediaType`

支持的平台：iOS。

只读 • 字面量类型：`union`

图片的媒体类型（也称为 MIME 类型），基于其格式。当格式未知或不支持时返回 `null`。

可接受的值：`string` | `null`

### `nativeRefType`

支持的平台：Android、iOS、tvOS、Web。

类型：`string`

原生引用的类型。

### `scale`

支持的平台：Android、iOS、tvOS、Web。

只读 • 类型：`number`

在 iOS 上，如果你从文件名包含 `@2x` 修饰符的文件加载图片，缩放比例会被设为 **2.0**。其他所有图片都假定缩放比例为 **1.0**。在 Android 上，它会根据位图密度除以屏幕密度来计算缩放比例。

在所有平台上，把图片的逻辑尺寸乘以该值即可得到以像素为单位的图片尺寸。

### `width`

支持的平台：Android、iOS、tvOS、Web。

只读 • 类型：`number`

图片的逻辑宽度。把它乘以 `scale` 属性中的值即可得到以像素为单位的宽度。

## 类型

### `ImageCacheConfig`

支持的平台：iOS。

一个包含 [`configureCache`](./image.md#configurecacheconfig) 函数选项的对象。更多信息请参见 [`SDImageCacheConfig`](https://sdwebimage.github.io/documentation/sdwebimage/sdimagecacheconfig)。

| Property | Type | Description |
| --- | --- | --- |
| maxDiskSize(optional) | `number` | 磁盘缓存的最大大小，单位为字节。默认为 0，表示没有缓存大小限制。 |
| maxMemoryCost(optional) | `number` | 内存图片缓存的“总开销”上限。开销函数计算的是内存中占用的字节数，而不仅仅是像素数量。例如一张典型的 ARGB8888 图片每个像素占 4 字节（32 位）。默认为 0，表示没有内存开销限制。 |
| maxMemoryCount(optional) | `number` | 内存图片缓存应持有的最大对象数量。默认为 0，表示没有内存数量限制。 |

### `ImageContentPosition`

支持的平台：Android、iOS、tvOS、Web。

指定图片在其容器内的位置。第一个值控制 x 轴，第二个值控制 y 轴。

此外，它还支持字符串简写形式，用于指定图片内容对齐到哪些边缘：  
`'center'`、`'top'`、`'right'`、`'bottom'`、`'left'`、`'top center'`、`'top right'`、`'top left'`、`'right center'`、`'right top'`、`'right bottom'`、`'bottom center'`、`'bottom right'`、`'bottom left'`、`'left center'`、`'left top'`、`'left bottom'`。  
如果只提供一个关键字，另一维度会被设为 `'center'`（`'50%'`），因此图片会被放在指定边缘的中间。  
例如，`'top right'` 等同于 `{ top: 0, right: 0 }`，而 `'bottom'` 等同于 `{ bottom: 0, left: '50%' }`。

类型：`ImageContentPositionString` 或形如下面的 `object`：

| Property | Type | Description |
| --- | --- | --- |
| right(optional) | [ImageContentPositionValue](./image.md#imagecontentpositionvalue) | - |
| top(optional) | [ImageContentPositionValue](./image.md#imagecontentpositionvalue) | - |

或形如下面的 `object`：

| Property | Type | Description |
| --- | --- | --- |
| left(optional) | [ImageContentPositionValue](./image.md#imagecontentpositionvalue) | - |
| top(optional) | [ImageContentPositionValue](./image.md#imagecontentpositionvalue) | - |

或形如下面的 `object`：

| Property | Type | Description |
| --- | --- | --- |
| bottom(optional) | [ImageContentPositionValue](./image.md#imagecontentpositionvalue) | - |
| right(optional) | [ImageContentPositionValue](./image.md#imagecontentpositionvalue) | - |

或形如下面的 `object`：

| Property | Type | Description |
| --- | --- | --- |
| bottom(optional) | [ImageContentPositionValue](./image.md#imagecontentpositionvalue) | - |
| left(optional) | [ImageContentPositionValue](./image.md#imagecontentpositionvalue) | - |

### `ImageContentPositionValue`

支持的平台：Android、iOS、tvOS、Web。

字面量类型：`union`

表示单个轴相对位置的值。

如果是 `number`，它表示距相应边缘的距离，单位为点（逻辑像素）。  
如果是 `string`，它必须是百分比值，其中 `'100%'` 表示容器与图片在相应轴上的尺寸差，或者为 `'center'`，它是 `'50%'` 的别名，也是默认值。关于百分比，你可以阅读 MDN 文档中 [`background-position`](https://developer.mozilla.org/en-US/docs/Web/CSS/background-position#regarding_percentages) 的相关内容，那里很好地描述了这一概念。

可接受的值：`number` | `string` | `{number}%` | `{number}` | `'center'`

### `ImageErrorEventData`

支持的平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| error | `string` | - |

### `ImageLoadEventData`

支持的平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| cacheType | `'none' \| 'disk' \| 'memory'` | - |
| source | `{ height: number, isAnimated: boolean, mediaType: string \| null, url: string, width: number }` | - |

### `ImageLoadOptions`

支持的平台：Android、iOS、tvOS、Web。

一个包含 [`useImage`](./image.md#useimagesource-options-dependencies) Hook 选项的对象。

| Property | Type | Description |
| --- | --- | --- |
| maxHeight(optional) | `number` | 如果提供，图片会被自动调整大小，使其高度不超过该像素值，并保持宽高比。 |
| maxWidth(optional) | `number` | 如果提供，图片会被自动调整大小，使其宽度不超过该像素值，并保持宽高比。 |
| tintColor(optional) | [ColorValue](https://reactnative.dev/docs/colors) \| number | 用于给模板图片（只有不透明度有意义的位图）着色的颜色。该颜色会应用到每个非透明像素，使图片的形状呈现该颜色。默认值：`null` |
| onError(optional) | (error: [Error](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error), retry: () => void) => void | 图片加载失败时调用的函数。除了错误之外，它还提供一个可重试加载图片的函数。 |

### `ImagePrefetchOptions`

支持的平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| cachePolicy(optional) | `'disk' \| 'memory-disk' \| 'memory'` | 预取图片使用的缓存策略。默认值：`'memory-disk'` |
| headers(optional) | `Record<string, string>` | 预取图片时使用的请求头映射。 |

### `ImageProgressEventData`

支持的平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| loaded | `number` | - |
| total | `number` | - |

### `ImageSource`

支持的平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| blurhash(optional) | `string` | 用于生成图片 [`placeholder`](./image.md#placeholder) 的字符串。例如 `placeholder={blurhash}`。如果把 `uri` 作为 `source` 属性的值提供，该项会被忽略，因为 `source` 只能包含 `blurhash` 或 `uri`。使用 blurhash 时还应提供 `width` 和 `height`（值越大性能越差），否则它们的默认值为 `16`。更多信息请参见 [`woltapp/blurhash`](https://github.com/woltapp/blurhash) 仓库。 |
| cacheKey(optional) | `string` | 用于查询和存储该图片的缓存键。如果未提供，`uri` 也会被用作缓存键。 |
| headers(optional) | `Record<string, string>` | 一个对象，表示获取远程图片时随请求发送的 HTTP 头。在 web 上要求服务器返回的 `Access-Control-Allow-Origin` 头包含当前域名。 |
| height(optional) | `number \| null` | 若在构建时已知可以指定，此时该值会用于设置默认的 `<Image/>` 组件尺寸。 |
| isAnimated(optional) | `boolean` | 支持的平台：Android、iOS。图片是否为动图（例如动画 GIF 或 WebP）。 |
| thumbhash(optional) | `string` | 用于生成图片 [`placeholder`](./image.md#placeholder) 的字符串。例如 `placeholder={thumbhash}`。如果把 `uri` 作为 `source` 属性的值提供，该项会被忽略，因为 `source` 只能包含 `thumbhash` 或 `uri`。更多信息请参见 [`thumbhash website`](https://evanw.github.io/thumbhash/)。 |
| uri(optional) | `string` | 表示图片资源标识符的字符串，可以是 HTTPS 地址、本地文件路径，或静态图片资源的名称。 |
| webMaxViewportWidth(optional) | `number` | 支持的平台：Web。应选择该源的视口最大宽度。如果 `source` 属性不是数组或只有一个元素则无效。如果 `responsivePolicy` 未设为 `static` 则无效。如果提供了 `blurhash` 或 `thumbhash` 则会被忽略（以数组传入时永远不会选择图片哈希）。 |
| width(optional) | `number \| null` | 若在构建时已知可以指定，此时该值会用于设置默认的 `<Image/>` 组件尺寸。 |

### `ImageTransition`

支持的平台：Android、iOS、tvOS、Web。

一个描述切换图片源时平滑过渡方式的对象。

| Property | Type | Description |
| --- | --- | --- |
| duration(optional) | `number` | 过渡的持续时间，单位为毫秒。默认值：`0` |
| effect(optional) | `'cross-dissolve' \| 'flip-from-top' \| 'flip-from-right' \| 'flip-from-bottom' \| 'flip-from-left' \| 'curl-up' \| 'curl-down' \| 'sf:replace' \| 'sf:down-up' \| 'sf:up-up' \| 'sf:off-up' \| null` | 用于过渡的动画效果。默认值：``'cross-dissolve' 在 Android 上仅支持 `'cross-dissolve'`。在 Web 上不支持 `'curl-up'` 和 `'curl-down'` 效果。对于 SF Symbols（iOS 17+），当符号源发生变化时可用 `sf:` 效果播放动画：- `'sf:replace'` - 符号被替换为另一个符号时播放动画。- `'sf:down-up'` - 新符号从底部滑入。- `'sf:up-up'` - 新符号从顶部滑入。- `'sf:off-up'` - 符号之间的交叉淡化过渡。对于其他 SF Symbol 动画（bounce、pulse、scale 等），请改用 `sfEffect` 属性。`` |
| skipOnCacheHit(optional) | `'none' \| 'memory' \| 'all' \| null` | 支持的平台：Android、iOS。跳过图片因缓存命中而首次出现时的过渡。这样已缓存的图片会被立即显示，而不是在每次挂载、切换标签页或滚动回视图时重新播放动画。它只影响图片在视图中的首次出现。视图已有内容后再次更改 `source` 时仍会播放过渡。已显示的占位符仍算作首次出现。`'none'` - 始终播放过渡。这是默认值。`'memory'` - 对来自内存缓存的图片跳过过渡。`'all'` - 对任何缓存命中都跳过，因此只有未缓存（通常是网络）的加载会播放动画。本地打包的资源始终立即可用，因此 `'memory'` 和 `'all'` 都会把它们视为内存缓存命中并跳过过渡。默认值：`'none'`。示例见下表中的示例 1。 |
| timing(optional) | `'ease-in-out' \| 'ease-in' \| 'ease-out' \| 'linear'` | 指定过渡效果的速度曲线以及中间值的计算方式。默认值：`'ease-in-out'` |

`skipOnCacheHit(optional)` 的示例 1：

```tsx
// Fade a list item in the first time it loads, but show it instantly
// when it scrolls back into view.
<Image
  source={item.uri}
  recyclingKey={item.id}
  transition={{ duration: 300, skipOnCacheHit: 'all' }}
/>
```

### `SFSymbolEffect`

支持的平台：iOS 17.0+。

字面量类型：`union`

SF Symbol 效果配置。可以是单个效果字符串、一个效果对象，或由效果字符串和/或对象组成的数组。

示例

```tsx
// Single effect as string
sfEffect="bounce"

// Single effect as object with options
sfEffect={{ effect: "bounce", repeat: -1, scope: "by-layer" }}

// Array of mixed strings and objects
sfEffect={["bounce", { effect: "pulse", repeat: -1 }]}
```

可接受的值：[SFSymbolEffectType](./image.md#sfsymboleffecttype) | [SFSymbolEffectObject](./image.md#sfsymboleffectobject)

### `SFSymbolEffectObject`

支持的平台：iOS 17.0+。

一个描述 SF Symbol 效果动画的对象。

| Property | Type | Description |
| --- | --- | --- |
| effect | [SFSymbolEffectType](./image.md#sfsymboleffecttype) | SF Symbol 效果动画的类型。`'bounce'` - 符号弹跳。`'bounce/up'` / `'bounce/down'` - 定向弹跳。`'pulse'` - 符号淡入淡出。`'variable-color'` - 符号的颜色层依次播放动画。`'variable-color/iterative'` / `'variable-color/cumulative'` - 可变颜色模式。`'scale'` - 符号放大和缩小。`'scale/up'` / `'scale/down'` - 定向缩放。`'appear'` - 符号以动画方式出现。`'disappear'` - 符号以动画方式消失。对于 iOS 18+：`'wiggle'` - 符号摆动。`'rotate'` - 符号旋转。`'breathe'` - 符号呼吸（脉冲缩放效果）。对于 iOS 26+：`'draw/on'` - 符号各层像被绘制一样播放动画。`'draw/off'` - 符号各层像被擦除一样播放动画。 |
| repeat(optional) | `number` | 效果的重复次数。`-1` - 无限重复。`0` - 不重复，只播放一次（默认）。`1+` - 重复指定的次数。默认值：`0` |
| scope(optional) | `'by-layer' \| 'whole-symbol' \| null` | 控制效果在符号各层之间如何播放动画。`'by-layer'` - 分别对符号的每一层播放动画。`'whole-symbol'` - 把整个符号作为一个整体播放动画。默认值：`undefined (uses system default)` |

### `SFSymbolEffectType`

支持的平台：iOS 17.0+。

字面量类型：`string`

SF Symbol 效果动画的类型。

可接受的值：`'bounce'` | `'bounce/up'` | `'bounce/down'` | `'pulse'` | `'variable-color'` | `'variable-color/iterative'` | `'variable-color/cumulative'` | `'scale'` | `'scale/up'` | `'scale/down'` | `'appear'` | `'disappear'` | `'wiggle'` | `'rotate'` | `'breathe'` | `'draw/on'` | `'draw/off'`

## 在服务端生成 blurhash

图片能显著改善视觉体验，但由于文件体积较大，它们也会拖慢应用/页面的加载时间。为解决这一问题，你可以使用 blurhash 算法创建占位图片，从而在推迟加载真实图片的同时提供沉浸式体验。

本指南演示如何使用 JavaScript 和 Express.js 在服务端为上传的图片创建 blurhash。同样的技术和原理也适用于其他语言和服务端技术。

首先安装几个依赖：[`multer`](https://github.com/expressjs/multer) 用于处理 multipart 请求，[`sharp`](https://github.com/lovell/sharp) 用于把文件转换为数据缓冲区，以及官方的 [`blurhash` JavaScript 包](https://github.com/woltapp/blurhash/tree/master/TypeScript)。

```sh
# npm
npm install multer sharp blurhash

# yarn
yarn add multer sharp blurhash

# pnpm
pnpm add multer sharp blurhash

# bun
bun add multer sharp blurhash
```

接下来，从已安装的包中导入所有需要的函数并初始化 `multer`：

```js
// Multer is a middleware for handling `multipart/form-data`.
const multer = require('multer');
// Sharp allows you to receive a data buffer from the uploaded image.
const sharp = require('sharp');
// Import the encode function from the blurhash package.
const { encode } = require('blurhash');

// Initialize `multer`.
const upload = multer();
```

假设 `app` 是一个持有 Express 服务引用的变量，就可以创建一个端点，接受图片并返回包含所生成 blurhash 的 JSON 响应。

```js
app.post('/blurhash', upload.single('image'), async (req, res) => {
  const { file } = req;
  // If the file is not available we're returning with error.
  if (file === null) {
    res.status(400).json({ message: 'Image is missing' });
    return;
  }

  // Users can specify number of components in each axes.
  const componentX = req.body.componentX ?? 4;
  const componentY = req.body.componentY ?? 3;

  // We're converting provided image to a byte buffer.
  // Sharp currently supports multiple common formats like JPEG, PNG, WebP, GIF, and AVIF.
  const { data, info } = await sharp(file.buffer).ensureAlpha().raw().toBuffer({
    resolveWithObject: true,
  });

  const blurhash = encode(
    new Uint8ClampedArray(data),
    info.width,
    info.height,
    componentX,
    componentY
  );
  res.json({ blurhash });
});
```

此外，请求还可以包含两个参数：`componentX` 和 `componentY`，它们会传给该算法。这些值可以由服务端计算或写死，也可以由用户指定。不过它们必须在 1 到 9 之间，并且具有与上传图片相似的宽高比。取值 9 会得到最佳效果，但生成哈希可能更耗时。

生成 blurhash 的过程可以用各种语言和服务端技术实现，方式与上面使用 JavaScript 的示例类似。关键一步是为所选语言找到编码器，通常可以在 [`woltapp/blurhash`](https://github.com/woltapp/blurhash#implementations) 仓库中找到。有了编码器之后，你还需要获得图片的表示形式。有些库使用默认的图片类（例如 Swift 实现使用 `UIImage`），另一些情况下你需要提供原始字节数据。请务必查看编码器的文档以确认所期望的数据格式。

> 处理原始字节数据时，请确保存在 alpha 层（每个像素由红、绿、蓝和 alpha 值表示）。否则会导致诸如 “width and height must match the pixels array” 之类的错误。
