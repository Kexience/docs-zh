---
source_url: https://reactnative.dev/docs/images
source_hash: sha256:e6aece745120dc2882b15d57da15d86e0d649e0afed324044494594b16a5215e
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 图片

## 静态图片资源

React Native 提供了一种统一的方式来管理 Android 和 iOS 应用中的图片及其他媒体资源。要在应用中添加静态图片，把它放在源码树的某个位置，然后这样引用：

```tsx
<Image source={require('./my-icon.png')} />
```

图片名的解析方式与 JS 模块的解析方式相同。在上面的示例中，打包器会在引用它的组件所在文件夹里查找 `my-icon.png`。

你可以用 `@2x` 和 `@3x` 后缀为不同屏幕密度提供图片。假如你有这样的文件结构：

```
.
├── button.js
└── img
    ├── check.png
    ├── check@2x.png
    └── check@3x.png
```

……而 `button.js` 的代码中包含：

```tsx
<Image source={require('./img/check.png')} />
```

……打包器会打包并分发与设备屏幕密度对应的那张图片。例如，在 iPhone 7 上会使用 `check@2x.png`，而在 iPhone 7 Plus 或 Nexus 5 上会使用 `check@3x.png`。如果没有与屏幕密度匹配的图片，就会选择最接近的最佳选项。

在 Windows 上，如果你往项目中新增了图片，可能需要重启打包器。

这样做会带来一些好处：

1. Android 和 iOS 上使用同一套机制。
2. 图片与 JavaScript 代码位于同一文件夹，组件自成一体。
3. 不占用全局命名空间，即不必担心命名冲突。
4. 只有实际用到的图片才会被打包进应用。
5. 新增和修改图片不需要重新编译应用，像平时一样刷新模拟器即可。
6. 打包器知道图片的尺寸，无需在代码里重复声明。
7. 图片可以通过 [npm](https://www.npmjs.com/) 包分发。

要让这套机制生效，`require` 中的图片名必须是静态可知的。

```tsx
// GOOD
<Image source={require('./my-icon.png')} />;

// BAD
const icon = this.props.active
  ? 'my-icon-active'
  : 'my-icon-inactive';
<Image source={require('./' + icon + '.png')} />;

// GOOD
const icon = this.props.active
  ? require('./my-icon-active.png')
  : require('./my-icon-inactive.png');
<Image source={icon} />;
```

注意，用这种方式 require 的图片源会包含 Image 的尺寸（width、height）信息。如果你需要动态缩放图片（例如通过 flex），可能需要在 style 属性中手动设置 `{width: undefined, height: undefined}`。

### 把图片打包进资产目录（asset catalog，iOS）

默认情况下，打包器会把每个被 require 的图片及其所有 `@2x`、`@3x` 变体，作为散落文件复制到 iOS 应用的 JavaScript bundle 旁边。在 iOS 上，你也可以改为把它们编译进[资产目录](https://developer.apple.com/documentation/xcode/managing-assets-with-asset-catalogs)，这样系统只会下发设备实际需要的那个倍率。

要启用这一行为，在应用的 `Info.plist` 中把 `RCTUseAssetCatalog` 键设为 `true`：

```xml
<key>RCTUseAssetCatalog</key>
<true/>
```

启用后，iOS 构建脚本会在构建时把你打包的图片编译成 `RNAssets.bundle` 资产目录。你的 `require('./my-icon.png')` 调用完全不变，也不需要对 Xcode 工程做任何改动。

修改这一设置后，请务必做一次干净构建（clean build）。

## 静态的非图片资源

上面介绍的 `require` 语法也可以用来把音频、视频或文档文件静态地包含进项目。常见文件类型大多受支持，包括 `.mp3`、`.wav`、`.mp4`、`.mov`、`.html`、`.pdf` 等。完整列表见[打包器默认值](https://github.com/react/metro/blob/main/packages/metro-config/src/defaults/defaults.js#L16-L51)。

你可以在 [Metro 配置](https://metrobundler.dev/docs/configuration)中加上 [`assetExts` 解析器选项](https://metrobundler.dev/docs/configuration#resolver-options)，从而支持其他类型。

需要注意一点：视频必须使用绝对定位而不能用 `flexGrow`，因为目前非图片资源不会传递尺寸信息。直接链接进 Xcode 或 Android 的 Assets 文件夹的视频不受此限制。

## 来自混合应用资源的图片

如果你在构建混合应用（部分 UI 用 React Native，部分 UI 用平台代码），你仍然可以使用已经打包进应用的图片。

对于通过 Xcode 资产目录或 Android drawable 文件夹包含的图片，使用不带扩展名的图片名：

```tsx
<Image
  source={{uri: 'app_icon'}}
  style={{width: 40, height: 40}}
/>
```

对于 Android 的 assets 文件夹中的图片，使用 `asset:/` 协议：

```tsx
<Image
  source={{uri: 'asset:/app_icon.png'}}
  style={{width: 40, height: 40}}
/>
```

这些做法不提供任何安全检查。你需要自己保证这些图片在应用中可用，同时必须手动指定图片尺寸。

## 网络图片

你在应用中展示的许多图片在编译时并不存在，或者你会希望动态加载一部分以减小二进制体积。与静态资源不同，**你需要手动指定图片的尺寸**。同时强烈建议使用 https，以满足 iOS 上[应用传输安全（App Transport Security）](https://developer.apple.com/documentation/security/preventing_insecure_network_connections)的要求。

```tsx
// GOOD
<Image source={{uri: 'https://reactjs.org/logo-og.png'}}
       style={{width: 400, height: 400}} />

// BAD
<Image source={{uri: 'https://reactjs.org/logo-og.png'}} />
```

### 图片的网络请求

如果你想为图片请求设置 HTTP 方法、请求头或请求体之类的内容，可以在 source 对象上定义这些属性：

```tsx
<Image
  source={{
    uri: 'https://reactjs.org/logo-og.png',
    method: 'POST',
    headers: {
      Pragma: 'no-cache',
    },
    body: 'Your Body goes here',
  }}
  style={{width: 400, height: 400}}
/>
```

## URI 数据图片

有时，你可能是从 REST API 调用中拿到经过编码的图片数据。可以用 `'data:'` URI 协议来使用这些图片。与网络资源一样，**你需要手动指定图片的尺寸**。

:::info
这只推荐用于非常小且动态的图片，例如从数据库读出的列表中的图标。
:::

```tsx
// include at least width and height!
<Image
  style={{
    width: 51,
    height: 51,
    resizeMode: 'contain',
  }}
  source={{
    uri: 'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAADMAAAAzCAYAAAA6oTAqAAAAEXRFWHRTb2Z0d2FyZQBwbmdjcnVzaEB1SfMAAABQSURBVGje7dSxCQBACARB+2/ab8BEeQNhFi6WSYzYLYudDQYGBgYGBgYGBgYGBgYGBgZmcvDqYGBgmhivGQYGBgYGBgYGBgYGBgYGBgbmQw+P/eMrC5UTVAAAAABJRU5ErkJggg==',
  }}
/>
```

### 缓存控制

有些情况下，你可能只想在图片已在本地缓存中时才显示它，例如在高分辨率版本可用之前先显示低分辨率占位图。另一些情况下，你不在意图片是否过时，愿意显示旧图片以节省带宽。source 的 `cache` 属性让你可以控制网络层如何与缓存交互。

- `default`：使用原生平台的默认策略。
- `reload`：URL 的数据将从源站加载。不应用现有缓存数据来满足该 URL 的加载请求。
- `force-cache`：无论缓存数据的年龄或过期日期如何，都用现有缓存数据满足请求。如果缓存中没有与请求对应的数据，则从源站加载。
- `only-if-cached`：无论缓存数据的年龄或过期日期如何，都用现有缓存数据满足请求。如果缓存中没有与 URL 加载请求对应的数据，则不会尝试从源站加载，并认为加载失败。

```tsx
<Image
  source={{
    uri: 'https://reactjs.org/logo-og.png',
    cache: 'only-if-cached',
  }}
  style={{width: 400, height: 400}}
/>
```

## 本地文件系统图片

关于如何使用 `Images.xcassets` 之外的本地资源，参见 [CameraRoll](https://github.com/react-native-community/react-native-cameraroll) 的示例。

### Drawable 资源

Android 支持通过 `xml` 文件类型加载 [drawable 资源](https://developer.android.com/guide/topics/resources/drawable-resource)。这意味着你可以用[矢量 drawable](https://developer.android.com/develop/ui/views/graphics/vector-drawable-resources)来渲染图标，或者用[形状 drawable](https://developer.android.com/guide/topics/resources/drawable-resource#Shape)来……嗯，绘制形状！你可以像使用其他任何[静态资源](#static-image-resources)或[混合资源](#images-from-hybrid-apps-resources)一样引入并使用这些资源类型。你必须手动指定图片尺寸。

对于与 JS 代码放在一起的静态 drawable，使用 `require` 或 `import` 语法（两者效果相同）：

```tsx
<Image
  source={require('./img/my_icon.xml')}
  style={{width: 40, height: 40}}
/>
```

对于包含在 Android drawable 文件夹（即 `res/drawable`）中的 drawable，使用不带扩展名的资源名：

```tsx
<Image
  source={{uri: 'my_icon'}}
  style={{width: 40, height: 40}}
/>
```

drawable 资源与其他图片类型的一个关键区别是：该资源必须在 Android 应用编译时被引用，因为 Android 需要运行 [Android 资源打包工具（AAPT）](https://developer.android.com/tools/aapt2)来打包该资源。AAPT 生成的二进制 XML 文件格式无法由 Metro 通过网络加载。如果你改变了资源的目录或名称，每次都需要重新构建 Android 应用。

#### 创建 XML drawable 资源

Android 在其 [Drawable 资源](https://developer.android.com/guide/topics/resources/drawable-resource)指南中为每种受支持的 drawable 资源类型都提供了详尽的文档，以及原始 XML 文件的示例。你可以借助 Android Studio 中的工具，例如 [Vector Asset Studio](https://developer.android.com/studio/write/vector-asset-studio)，从可缩放矢量图形（SVG）和 Adobe Photoshop 文档（PSD）文件创建矢量 drawable。

:::info
如果你想把 XML 文件当作静态图片资源使用（即用 `import` 或 `require` 语句），应尽量避免在你创建的 XML 文件中引用其他资源。如果你希望引用其他 drawable 或属性，例如[颜色状态列表](https://developer.android.com/guide/topics/resources/color-list-resource)或[尺寸资源](https://developer.android.com/guide/topics/resources/more-resources#Dimension)，应把 drawable 作为[混合资源](#images-from-hybrid-apps-resources)包含，并通过名称引入。
:::

### 相机胶卷中的最佳图片

iOS 会为相机胶卷中的同一张图片保存多个尺寸，出于性能考虑，挑选尽可能接近目标尺寸的那张非常重要。显示 200x200 的缩略图时，你不会想用 3264x2448 的完整质量图片作为源。如果有精确匹配的尺寸，React Native 会选用它；否则会使用第一个至少大 50% 的尺寸，以避免从接近的尺寸缩放时出现模糊。这些都是默认完成的，你无需自己编写那些繁琐（且容易出错）的代码。

## 为什么不自动为所有图片设定尺寸？

**在浏览器中**，如果你没有给图片指定尺寸，浏览器会先渲染一个 0x0 的元素，下载图片，然后以正确的尺寸渲染。这种行为最大的问题在于，图片加载过程中你的 UI 会到处跳动，用户体验非常糟糕。这被称为[累积布局偏移（Cumulative Layout Shift）](https://web.dev/cls/)。

**在 React Native 中**，这种行为是被有意不予实现的。开发者需要提前知道远程图片的尺寸（或宽高比），这确实多了一些工作，但我们相信这会带来更好的用户体验。通过 `require('./my-icon.png')` 语法从应用 bundle 加载的静态图片**可以自动获得尺寸**，因为它们的尺寸在挂载时立即可得。

例如，`require('./my-icon.png')` 的结果可能是：

```tsx
{"__packager_asset":true,"uri":"my-icon.png","width":591,"height":573}
```

## source 作为对象

在 React Native 中，有一个有趣的取舍：`src` 属性被命名为 `source`，而且它接收的不是字符串，而是一个带有 `uri` 属性的对象。

```tsx
<Image source={{uri: 'something.jpg'}} />
```

从基础设施的角度看，这样做是为了能在这个对象上附加元数据。例如，如果你使用 `require('./my-icon.png')`，我们会加上它的实际位置和尺寸信息（不要依赖这一事实，将来它可能会变！）。这也为将来预留了空间——比如我们可能想在某个时候支持雪碧图（sprite），那时就可以不只输出 `{uri: ...}`，而是输出 `{uri: ..., crop: {left: 10, top: 50, width: 20, height: 40}}`，并在所有现有调用点上透明地支持切图。

从使用者的角度看，这让你可以给对象标注有用的属性，例如图片的尺寸，以便计算它显示时的大小。你也可以放心把它当作自己的数据结构，用来存放更多关于图片的信息。

## 通过嵌套实现背景图

要把内容叠加在图片之上，可以在 [`View`](./view.md) 中渲染一个绝对定位的 [`Image`](./image.md)，然后把应显示在上层的内容放在后面。

```tsx
return (
  <View style={{width: '100%', height: '100%'}}>
    <Image source={...} style={StyleSheet.absoluteFill} />
    <Text>Inside</Text>
  </View>
);
```

注意，你必须在作为容器的 `View` 上指定一些宽高样式属性。

## iOS 圆角样式

请注意，下面这些针对特定角的圆角样式属性可能会被 iOS 的图片组件忽略：

- `borderTopLeftRadius`
- `borderTopRightRadius`
- `borderBottomLeftRadius`
- `borderBottomRightRadius`

## 离线程解码

图片解码可能耗时超过一帧的时间。这是 Web 上掉帧的主要来源之一，因为解码在主线程中进行。在 React Native 中，图片解码在另一个线程中进行。实践中你本来就需要处理图片尚未下载完成的情况，所以在解码期间多显示几帧占位图并不需要改动任何代码。

## 配置 iOS 图片缓存上限

在 iOS 上，我们暴露了一个用于覆盖 React Native 默认图片缓存上限的 API。在应用启动早期，从 `SceneDelegate`（在 `scene:willConnectToSession:options:` 中）调用它；如果你没使用 UIScene 生命周期，则从 `AppDelegate` 调用（例如在 `application:didFinishLaunchingWithOptions:` 中）。

```objectivec
RCTSetImageCacheLimits(4*1024*1024, 200*1024*1024);
```

**参数：**

| 名称           | 类型   | 必填 | 说明               |
| -------------- | ------ | ---- | ------------------ |
| imageSizeLimit | number | 是   | 图片缓存大小上限。 |
| totalCostLimit | number | 是   | 缓存总开销上限。   |

在上面的代码示例中，图片大小上限设为 4 MB，总开销上限设为 200 MB。
