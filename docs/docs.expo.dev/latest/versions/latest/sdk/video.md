---
source_url: https://docs.expo.dev/versions/latest/sdk/video
source_hash: sha256:de9fe3e19f9d19d1f7896b1c938a8e4f2d37f3c7ae9ed74336590856e2407321
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Video (expo-video)

一个提供用于在应用中实现视频播放的 API 的库。

Android、iOS、tvOS、Web，已包含在 Expo Go 中

推荐版本：~58.0.14

`expo-video` 是一个跨平台、高性能的视频组件，适用于 React Native 和 Expo，并支持 Web。

## 已知问题

当两个 [`VideoView`](./video.md#videoview) 组件相互重叠，且 [`contentFit`](./video.md#contentfit) prop 被设置为 [`cover`](./video.md#videocontentfit) 时，其中一个视频可能会显示到边界之外。这是一个[已知的上游问题](https://github.com/androidx/media/issues/1107)。要规避该问题，请使用 [`surfaceType`](./video.md#surfacetype) prop 并将其设置为 [`textureView`](./video.md#surfacetype-1)。

## 安装

```sh
# npm
npx expo install expo-video

# yarn
yarn expo install expo-video

# pnpm
pnpm expo install expo-video

# bun
bun expo install expo-video
```

如果你是在[已有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 在 app config 中配置

如果项目中使用了 config plugin（[Continuous Native Generation (CNG)](../../../workflow/continuous-native-generation.md)），你可以使用 `expo-video` 内置的 [config plugin](https://docs.expo.dev/config-plugins/introduction.md) 来配置它。该插件允许你配置各种无法在运行时设置、需要构建新的应用二进制才能生效的属性。如果你的应用**不**使用 CNG，那么你需要手动配置该库。

### 带 config plugin 的 app.json 示例

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-video",
        {
          "supportsBackgroundPlayback": true,
          "supportsPictureInPicture": true
        }
      ]
    ],
  }
}
```

### 可配置的属性

| Name | Default | Description |
| --- | --- | --- |
| `supportsBackgroundPlayback` | `undefined` | 一个布尔值，用于启用后台播放支持。如果为 `true`，在 iOS 上会把 `audio` 键添加到 **Info.plist** 文件的 `UIBackgroundModes` 数组中。如果为 `false`，则移除该键。为 `undefined` 时不修改该键。在 Android 上，为 `true` 时会添加前台服务权限，并在 AndroidManifest.xml 中创建一个 expo-video 前台服务。 |
| `supportsPictureInPicture` | `undefined` | 一个布尔值，用于在 Android 和 iOS 上启用画中画。如果为 `true`，在 Android 上启用 `android:supportsPictureInPicture` 属性，并在 iOS 上把 `audio` 键添加到 **Info.plist** 文件的 `UIBackgroundModes` 数组中。如果为 `false`，则移除该键。为 `undefined` 时不修改配置。 |

## 用法

这里是一个带播放和暂停按钮的视频的简单示例。

```jsx Video
import { useEvent } from 'expo';
import { useVideoPlayer, VideoView } from 'expo-video';
import { StyleSheet, View, Button } from 'react-native';

const videoSource =
  'https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/BigBuckBunny.mp4';

export default function VideoScreen() {
  const player = useVideoPlayer(videoSource, player => {
    player.loop = true;
    player.play();
  });

  const { isPlaying } = useEvent(player, 'playingChange', { isPlaying: player.playing });

  return (
    <View style={styles.contentContainer}>
      <VideoView
        style={styles.video}
        player={player}
        fullscreenOptions={{ enable: true }}
        allowsPictureInPicture
      />
      <View style={styles.controlsContainer}>
        <Button
          title={isPlaying ? 'Pause' : 'Play'}
          onPress={() => {
            if (isPlaying) {
              player.pause();
            } else {
              player.play();
            }
          }}
        />
      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  contentContainer: {
    flex: 1,
    padding: 10,
    alignItems: 'center',
    justifyContent: 'center',
    paddingHorizontal: 50,
  },
  video: {
    width: 350,
    height: 275,
  },
  controlsContainer: {
    padding: 10,
  },
});
```

### 接收事件

[`VideoPlayer`](./video.md#videoplayer) 属性的变化不会更新 React state。因此，要展示 `VideoPlayer` 当前状态的信息，就必须监听它发出的[事件](./video.md#videoplayerevents)。事件系统基于 [`EventEmitter`](./expo.md#eventemittertype) 类以及 [`expo`](./expo.md) 包提供的 [hooks](./expo.md#hooks)。有几种监听事件的方式：

#### `useEvent` hook

创建一个监听器，它会返回一个可在组件中使用的有状态值。它还会在组件卸载时自动清理。

```tsx useEvent
import { useEvent } from 'expo';
// ... Other imports, definition of the component, creating the player etc.

const { status, error } = useEvent(player, 'statusChange', { status: player.status });
// Rest of the component...
```

#### `useEventListener` hook

围绕 `Player.addListener` 和 `Player.removeListener` 方法构建，创建带自动清理的事件监听器。

```tsx useEventListener
import { useEventListener } from 'expo';
// ...Other imports, definition of the component, creating the player etc.

useEventListener(player, 'statusChange', ({ status, error }) => {
  setPlayerStatus(status);
  setPlayerError(error);
  console.log('Player status changed: ', status);
});
// Rest of the component...
```

#### `Player.addListener` 方法

监听事件最灵活的方式，但需要手动清理，样板代码也更多。

```tsx Player.addListener
// ...Imports, definition of the component, creating the player etc.

useEffect(() => {
  const subscription = player.addListener('statusChange', ({ status, error }) => {
    setPlayerStatus(status);
    setPlayerError(error);
    console.log('Player status changed: ', status);
  });

  return () => {
    subscription.remove();
  };
}, []);
// Rest of the component...
```

### 从 assets 目录播放本地媒体

`expo-video` 支持播放使用 `require` 函数加载的本地媒体。你可以直接把结果用作 source，如果你还想配置其他属性，也可以把它赋给 [`VideoSource`](./video.md#videosource) 的 `assetId` 参数。

```tsx Playing local media
import { VideoSource } from 'expo-video';

const assetId = require('./assets/bigbuckbunny.mp4');

const videoSource: VideoSource = {
  assetId,
  metadata: {
    title: 'Big Buck Bunny',
    artist: 'The Open Movie Project',
  },
};

const player1 = useVideoPlayer(assetId); // You can use the `asset` directly as a video source
const player2 = useVideoPlayer(videoSource);
```

### 从媒体库播放媒体

`expo-video` 支持播放从用户媒体库中挑选的视频，可使用 [`expo-media-library/legacy`](./media-library-legacy.md) 或任何有效的、具有相应权限的 `PHAsset` URI。

要从媒体库播放视频，你应该用 [`MediaLibrary.getAssetsAsync()`](./media-library-legacy.md#medialibrarygetassetsasyncassetsoptions) 获取一个 [`Asset`](./asset.md#asset) 对象，并把它的 [`uri`](./asset.md#uri) 属性用作视频 source 的 [`uri`](./video.md#videosource)。播放之前，请确保用 [`MediaLibrary.requestPermissionsAsync()`](./media-library-legacy.md#medialibraryrequestpermissionsasyncwriteonly-granularpermissions) 请求必要的权限。

在 iOS 上请确保**不要**使用 asset 信息的 `localUri` 属性，因为它不包含读取该 asset 所需的权限。

```tsx Playing media from media library
import * as MediaLibrary from 'expo-media-library/legacy';
import { VideoSource, useVideoPlayer, VideoView } from 'expo-video';

// ...Definition of the component, creating the player etc.

const loadAssetAndReplace = async () => {
  const { granted } = await MediaLibrary.requestPermissionsAsync(false, ['video']);
  if (!granted) {
    return;
  }

  const pagedAssets = await MediaLibrary.getAssetsAsync({
    mediaType: 'video',
  });

  if (pagedAssets.assets.length > 0) {
    const [asset] = pagedAssets.assets;
    const videoSource: VideoSource = {
      uri: asset.uri,
      metadata: {
        title: asset.filename,
      },
    };

    await player.replaceAsync(videoSource);
    await player.replaceAsync(asset.uri); // Alternatively you can use the asset uri directly
    player.play();
  }
};

// You can now use loadAssetAndReplace to load and play the first video from the media library
```

### 预加载视频

在另一个视频正在播放时，可以在显示某个视频之前先加载它。这样可以更快地在后续视频之间切换，并带来更好的用户体验。

要预加载视频，你必须用视频 source 创建一个 `VideoPlayer`。即使播放器没有连接到 `VideoView`，它也会填充缓冲区。一旦它连接到 `VideoView`，就能在不缓冲的情况下开始播放。

在某些情况下，在屏幕生命周期的较晚阶段预加载视频是有益的。这种情况下，应创建一个 source 为 `null` 的 `VideoPlayer`。要开始预加载，使用 `replace()` 函数把播放器的 source 替换为视频 source。

下面是一个如何预加载视频的示例：

```tsx Preloading videos
import { useVideoPlayer, VideoView, VideoSource } from 'expo-video';
import { useState, useCallback } from 'react';
import { StyleSheet, Text, TouchableOpacity, View } from 'react-native';

const bigBuckBunnySource: VideoSource =
  'https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/BigBuckBunny.mp4';

const elephantsDreamSource: VideoSource =
  'https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/ElephantsDream.mp4';

export default function PreloadingVideoPlayerScreen() {
  const player1 = useVideoPlayer(bigBuckBunnySource, player => {
    player.play();
  });

  const player2 = useVideoPlayer(elephantsDreamSource, player => {
    player.currentTime = 20;
  });

  const [currentPlayer, setCurrentPlayer] = useState(player1);

  const replacePlayer = useCallback(async () => {
    currentPlayer.pause();
    if (currentPlayer === player1) {
      setCurrentPlayer(player2);
      player1.pause();
      player2.play();
    } else {
      setCurrentPlayer(player1);
      player2.pause();
      player1.play();
    }
  }, [player1, currentPlayer]);

  return (
    <View style={styles.contentContainer}>
      <VideoView player={currentPlayer} style={styles.video} nativeControls={false} />
      <TouchableOpacity style={styles.button} onPress={replacePlayer}>
        <Text style={styles.buttonText}>Replace player</Text>
      </TouchableOpacity>
    </View>
  );
}

const styles = StyleSheet.create({
  contentContainer: {
    flex: 1,
    padding: 10,
    alignItems: 'center',
    justifyContent: 'center',
    paddingHorizontal: 50,
  },
  button: {
    alignItems: 'center',
    justifyContent: 'center',
    borderRadius: 3,
    paddingVertical: 8,
    paddingHorizontal: 12,
    backgroundColor: '#4630ec',
  },
  buttonText: {
    fontSize: 12,
    fontWeight: 'bold',
    color: '#eeeeee',
    textAlign: 'center',
  },
  video: {
    width: 300,
    height: 168.75,
    marginVertical: 20,
  },
});
```

### 直接使用 VideoPlayer

在大多数情况下，应使用 [`useVideoPlayer`](./video.md#usevideoplayersource-setup-playerbuilderoptions) hook 来创建 `VideoPlayer` 实例。它会管理播放器的生命周期，并确保在组件卸载时正确释放它。不过，在某些高级用例中，可能需要创建一个不会在组件卸载时被自动销毁的 `VideoPlayer`。这种情况下，可以使用 [`createVideoPlayer`](./video.md#videocreatevideoplayersource-playerbuilderoptions) 函数创建 `VideoPlayer`。你需要意识到这种方式带来的风险，因为你需要在不再需要播放器时调用 [`release()`](./expo.md#release) 方法。如果没有正确处理，这种方式可能会导致内存泄漏。

```tsx Creating player instance
import { createVideoPlayer } from 'expo-video';
const player = createVideoPlayer(videoSource);
```

> 在 Android 上，由于[平台限制](https://github.com/expo/expo/issues/35012)，同时用同一个 `VideoPlayer` 实例挂载多个 `VideoView` 组件将无法工作。

### 缓存视频

如果你的应用频繁重播同一个视频，可以使用缓存来减少网络用量并提升用户体验，代价是占用更多的设备存储空间。`expo-video` 在 `Android` 和 `iOS` 平台上支持视频缓存。可以通过把 [`VideoSource`](./video.md#videosource) 对象的 [`useCaching`](./video.md#videosource) 属性设置为 `true` 来启用该功能。

缓存是持久化的，一旦超出首选大小就会按最近最少使用的顺序清理。此外，系统在存储空间不足时也可能清除缓存，因此不建议依赖缓存来存放关键数据。

缓存在离线状态下可用。如果某个视频的一部分或全部已被缓存，那么即使设备离线，也可以从缓存中播放，直到缓存数据耗尽。

> 由于平台限制，在 iOS 上缓存无法用于 HLS 视频源。Android 和 iOS 均不支持缓存带 DRM 保护的视频。

### 管理缓存

-   可以用 [`setVideoCacheSizeAsync`](./video.md#videosetvideocachesizeasyncsizebytes) 函数定义以字节为单位的首选缓存大小。默认缓存大小为 1GB。
-   可以用 [`getCurrentVideoCacheSize`](./video.md#videogetcurrentvideocachesize) 获取缓存当前占用的存储字节数。
-   可以用 [`clearVideoCacheAsync`](./video.md#videoclearvideocacheasync) 函数清除所有已缓存的视频。

### 拦截原生资源的加载

#### 这是一个面向高级用户的原生 expo-video 功能。展开以了解更多。

#### 简介

`expo-video` 在 iOS 上包含一个名为 `VideoAssetTransportProvider` 的原生扩展点。它允许你拦截特定的视频源、自定义底层 `AVURLAsset` 的创建方式，并覆盖它的数据加载方式。

当某个源无法由 `AVKit` 直接处理、需要原生预处理时，这很有用。例如，provider 可以重写 URL、挂载自定义的 `AVAssetResourceLoaderDelegate`、启动本地代理服务器，或在播放开始前把一种流媒体格式转换成另一种。

provider 会在模块启动时注册到 `VideoAssetTransportRegistry` 中。当 `expo-video` 加载某个源时，它会创建一个 `VideoAssetSourceDescriptor`，并按优先级顺序询问已注册的 provider 是否愿意处理它。第一个返回 `VideoAssetLoadPlan` 的 provider 会被使用。

该 API 面向高级原生集成。它需要自定义的原生模块，因此在 Expo Go 中不可用。请改用开发版构建。

#### 可自定义的属性

主要的自定义点是 `VideoAssetTransportProvider` 上的字段以及它返回的 `VideoAssetLoadPlan` 上的字段。

`VideoAssetTransportProvider` 让你可以控制以下属性：

| Property | Description |
| --- | --- |
| `identifier` | provider 的稳定名称。在替换或注销 provider 时会使用它。 |
| `priority` | 当多个 provider 匹配同一个源时，哪个 provider 会胜出。值越大优先级越高。 |
| `makeLoadPlan(for:)` | 匹配与配置的入口点。返回 `nil` 表示忽略该源，返回 `VideoAssetLoadPlan` 表示处理它。 |

`VideoAssetLoadPlan` 让你可以通过以下属性控制 `expo-video` 如何构造和管理资源：

| Property | Description |
| --- | --- |
| `assetURL` | 用于初始化底层 `AVURLAsset` 的 URL。它可以是原始源 URL，也可以是传输层特定的替换值，例如重写后的 scheme、本地代理 URL 或生成的播放列表 URL。 |
| `assetOptions` | 可选的 `AVURLAsset` 初始化选项。用它来覆盖 `expo-video` 通常会从源中推导出的默认选项。 |
| `reportedContentTypeHint` | 一个可选的内容类型，描述 `assetURL` 的实际播放格式。当传输层改变了源类型（例如把 DASH 转换为 HLS）时设置它。 |
| `resourceLoaderDelegate` | 一个可选的 `AVAssetResourceLoaderDelegate`，应挂载到资源的 resource loader 上。 |
| `resourceLoaderQueue` | 可选的 dispatch queue，`resourceLoaderDelegate` 在该队列上接收回调。 |
| `prepareAsset` | 可选的异步工作，在 `expo-video` 急切加载资源属性之前运行。用于传输层引导，例如获取清单或启动本地服务器。 |
| `retainedObjects` | 可选的辅助对象数组，必须在资源的整个生命周期内保持存活，例如本地 HTTP 服务器、解析器或传输状态持有者。 |
| `attachErrorHandler` | 一个可选的 hook，让传输层在加载计划应用之后把异步错误转发回 `expo-video`。 |
| `onAssetDeinit` | 可选的清理工作，在 `VideoAsset` 被释放时运行。 |

#### 实现与用法

典型的设置如下：

1.  用 [`create-expo-module`](https://docs.expo.dev/modules/get-started.md) 创建一个 Expo 模块。
2.  添加一个遵循 `VideoAssetTransportProvider` 的类。
3.  在模块的 `OnCreate` 块中注册该 provider。
4.  构建应用，让原生模块被编译进你的项目。

如果你只需要在单个应用中使用该 provider，请使用[本地 Expo 模块](https://docs.expo.dev/modules/get-started.md#add-a-new-module-to-an-existing-application)流程。

如果你想在多个应用之间复用该 provider，请改用[独立 Expo 模块](https://docs.expo.dev/modules/get-started.md#create-a-new-module-with-an-example-project)流程。

#### 基本用法示例

1.  定义 provider 和加载计划。创建模块后，添加一个遵循 `VideoAssetTransportProvider` 的类。在 `makeLoadPlan(for:)` 中检查 `VideoAssetSourceDescriptor`，并对你不想处理的源返回 `nil`。

```swift
import ExpoVideo

final class ExampleVideoTransportProvider: VideoAssetTransportProvider {
  static let providerIdentifier = "com.example.video-transport"

  let identifier = Self.providerIdentifier
  let priority = 500

  func makeLoadPlan(for source: VideoAssetSourceDescriptor) -> VideoAssetLoadPlan? {
    guard source.contentTypeHint == .dash, source.url.pathExtension == "mpd" else {
      return nil
    }

    let transformedURL = URL(string: "http://127.0.0.1:8080/master.m3u8")!

    return VideoAssetLoadPlan(
      assetURL: transformedURL,
      reportedContentTypeHint: .hls
    )
  }
}
```

2.  要注册 provider，推荐的注册位置是 Expo 模块的 `OnCreate` 块。这样可以确保 provider 在视频开始加载之前就已可用。

```swift
import ExpoModulesCore
import ExpoVideo

public final class CustomVideoTransportModule: Module {
  public func definition() -> ModuleDefinition {
    Name("CustomVideoTransport")

    OnCreate {
      VideoAssetTransportRegistry.registerProvider(ExampleVideoTransportProvider())
    }

    OnDestroy {
      VideoAssetTransportRegistry.unregisterProvider(
        withId: ExampleVideoTransportProvider.providerIdentifier
      )
    }
  }
}
```

#### 完整示例

你可以使用以下完整示例来更好地理解如何使用该 API。

-   [基本 DASH 支持 provider](https://github.com/expo/expo/tree/main/apps/bare-expo/modules/expo-video-dash-support-module) - Bare Expo 中的一个本地模块，为 iOS 上的 `expo-video` 提供有限的 DASH 支持。
-   [`expo-video` iOS 缓存](https://github.com/expo/expo/blob/main/packages/expo-video/ios/Cache/CacheVideoAssetTransportProvider.swift) - 内置缓存 provider 的实现。

## API

```js
import { VideoView, useVideoPlayer } from 'expo-video';
```

## Components

### `VideoView`

支持的平台：Android, iOS, tvOS, Web。

类型：React.[PureComponent](https://react.dev/reference/react/PureComponent)<[VideoViewProps](./video.md#videoviewprops)\>

VideoViewProps

### `allowsPictureInPicture`

支持的平台：Android, iOS, Web。

可选 • 类型：`boolean`

决定播放器是否允许画中画（PiP）模式。

> **注意：** 必须配置 [config plugin](./video.md#configuration-in-app-config) 的 `supportsPictureInPicture` 属性，画中画才能工作。

### `allowsVideoFrameAnalysis`

支持的平台：iOS 16.0+。

可选 • 类型：`boolean` • 默认值：`true`

指定是否执行视频帧分析（视频中的实时文本）。更多细节请查看官方的 [Apple 文档](https://developer.apple.com/documentation/avkit/avplayerviewcontroller/allowsvideoframeanalysis)。

### `buttonOptions`

支持的平台：Android。

可选 • 类型：[ButtonOptions](./video.md#buttonoptions)

用于控制播放器控制按钮可见性的配置。

### `contentFit`

支持的平台：Android, iOS, tvOS, Web。

可选 • 类型：[VideoContentFit](./video.md#videocontentfit) • 默认值：`'contain'`

描述视频应如何缩放以适配容器。选项有 `'contain'`、`'cover'` 和 `'fill'`。

### `contentPosition`

支持的平台：iOS。

可选 • 类型：`{ dx: number, dy: number }`

决定视频在容器内的位置偏移。

### `controllerAutoShow`

支持的平台：Android。

可选 • 类型：`boolean` • 默认值：`true`

决定播放开始、暂停或结束时是否自动显示原生控制栏。为 `false` 时，控制栏不会自动出现，但仍可通过点击视图来显示。当播放由程序驱动时（例如自动推进的播放列表）这很有用，因为每次播放都弹出控制栏会显得像闪烁。

### `crossOrigin`

支持的平台：Web。

可选 • 字面量类型：`string` • 默认值：`undefined`

决定 web 上底层原生视图所使用的[跨源策略](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/crossorigin)。如果为 `undefined`（默认），则完全不使用 CORS。如果设置为 `'anonymous'`，视频会在启用 CORS 的情况下加载。注意，取决于 CDN 设置，启用 CORS 后某些视频可能无法播放。如果遇到问题，可以考虑调整 `crossOrigin` 属性。

可接受的值为：`'anonymous'` | `'use-credentials'`

### `fullscreenOptions`

支持的平台：Android, iOS, tvOS, Web。

可选 • 类型：[FullscreenOptions](./video.md#fullscreenoptions)

决定全屏模式的选项。

### `nativeControls`

支持的平台：Android, iOS, tvOS, Web。

可选 • 类型：`boolean` • 默认值：`true`

决定是否显示原生控制栏。

> **注意**：由于平台限制，在全屏模式下原生控制栏始终启用。

### `onFirstFrameRender`

支持的平台：Android, iOS, tvOS, Web。

可选 • 类型：`() => void`

在已挂载的 `VideoPlayer` 把第一帧渲染到 `VideoView` 之后调用的回调。该事件可用于隐藏那些遮挡播放器初始加载过程的封面图片。

> **注意：** 当当前视频轨道发生变化时（例如播放器切换视频质量），该事件也可能在播放过程中被调用。

### `onFullscreenEnter`

支持的平台：Android, iOS, tvOS, Web。

可选 • 类型：`() => void`

在视频播放器进入全屏模式之后调用的回调。

### `onFullscreenExit`

支持的平台：Android, iOS, tvOS, Web。

可选 • 类型：`() => void`

在视频播放器退出全屏模式之后调用的回调。

### `onPictureInPictureStart`

支持的平台：Android, iOS, Web。

可选 • 类型：`() => void`

在视频播放器进入画中画（PiP）模式之后调用的回调。

### `onPictureInPictureStop`

支持的平台：Android, iOS, Web。

可选 • 类型：`() => void`

在视频播放器退出画中画（PiP）模式之后调用的回调。

### `player`

支持的平台：Android, iOS, tvOS, Web。

可选 • 字面量类型：`union`

一个视频播放器实例。使用 [`useVideoPlayer()`](./video.md#usevideoplayersource-setup-playerbuilderoptions) hook 来创建。

可接受的值为：[VideoPlayer](./video.md#videoplayer) | `null`

### `playsInline`

支持的平台：Web。

可选 • 类型：`boolean`

决定视频是否应该"内联"播放，即在元素自身的播放区域内播放。

### `requiresLinearPlayback`

支持的平台：Android, iOS。

可选 • 类型：`boolean` • 默认值：`false`

决定播放器是否允许用户跳过媒体内容。

### `showsTimecodes`

支持的平台：iOS。

可选 • 类型：`boolean` • 默认值：`true`

决定是否显示时间码。

### `startsPictureInPictureAutomatically`

支持的平台：Android 12+, iOS。

可选 • 类型：`boolean` • 默认值：`false`

决定当应用处于后台时，播放器是否应自动启动画中画（PiP）。

> **注意：** 同一时间只能有一个播放器处于画中画（PiP）模式。

> **注意：** 必须配置 [config plugin](./video.md#configuration-in-app-config) 的 `supportsPictureInPicture` 属性，画中画才能工作。

### `surfaceType`

支持的平台：Android。

可选 • 类型：[SurfaceType](./video.md#surfacetype) • 默认值：`'surfaceView'`

决定用于渲染视频的 surface 类型。

> 不应在运行时更改该 prop。

### `useAudioNodePlayback`

支持的平台：Web。

可选 • 类型：`boolean` • 默认值：`false`

使用 Audio Nodes 进行声音播放。当同一个播放器在多个视频视图中播放时，音量不会随播放器数量增加而增大。

> **注意**：该属性是实验性的，启用后已知会使某些源的音频失效。请勿在运行时更改该属性。

### `useExoShutter`

支持的平台：Android。

可选 • 类型：`boolean` • 默认值：`false`

决定播放器是否应使用默认的 ExoPlayer 遮板（shutter），在第一帧视频渲染之前覆盖 `VideoView`。把该属性设置为 `false` 会使 Android 的行为与 iOS 一致。

#### 继承的 props

-   [ViewProps](https://reactnative.dev/docs/view#props)

### `VideoAirPlayButton`

支持的平台：iOS。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[VideoAirPlayButtonProps](./video.md#videoairplaybuttonprops)\>

一个显示 [`AVRoutePickerView`](https://developer.apple.com/documentation/avkit/avroutepickerview) 的视图。它显示为一个按钮，按下后会出现 AirPlay 设备选择器，让用户可以把当前正在播放的视频串流到任何可用的 AirPlay sink。

> 使用该视图时，请确保播放器的 [`allowsExternalPlayback`](./video.md#allowsexternalplayback) 属性已设置为 `true`。

VideoAirPlayButtonProps

### `activeTint`

支持的平台：iOS。

可选 • 类型：[ColorValue](https://reactnative.dev/docs/colors) • 默认值：`undefined`

AirPlay 共享处于活动状态时按钮图标的颜色。

### `onBeginPresentingRoutes`

支持的平台：iOS。

可选 • 类型：`() => void`

当 AirPlay 路由选择弹窗即将显示时调用的回调。

### `onEndPresentingRoutes`

支持的平台：iOS。

可选 • 类型：`() => void`

当 AirPlay 路由选择弹窗已经消失时调用的回调。

### `prioritizeVideoDevices`

支持的平台：iOS。

可选 • 类型：`boolean` • 默认值：`true`

决定 AirPlay 设备选择弹窗是否应优先显示视频输出设备。

### `tint`

支持的平台：iOS。

可选 • 类型：[ColorValue](https://reactnative.dev/docs/colors) • 默认值：`undefined`

AirPlay 共享未激活时按钮图标的颜色。

#### 继承的 props

-   [Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<[ViewProps](https://reactnative.dev/docs/view#props), 'children'\>

## Component methods

### `enterFullscreen()`

支持的平台：Android, iOS, tvOS, Web。

进入全屏模式。

Returns: `Promise<void>`

### `exitFullscreen()`

支持的平台：Android, iOS, tvOS, Web。

退出全屏模式。

> **注意：** 在 Android 上，当 `VideoView` 处于全屏模式时 JS 运行时会被暂停。因此 `exitFullscreen` 只有在从原生监听器中调用时才会生效 —— 参见下面的示例。

Returns: `Promise<void>`

示例

```tsx
const ref = useRef<VideoView>()
  const player = useVideoPlayer(source)

  // This will work on all platforms
  useEventListener(player, 'playToEnd', () => {
    ref.current?.exitFullscreen();
  });

  // This will not work on Android
  const enterAndExit = useCallback(() => {
    setTimeout(() => {
      ref.current?.exitFullscreen()
    }, 5000)
    ref.current?.enterFullscreen()
  },[])
```

### `startPictureInPicture()`

支持的平台：Android, iOS, Web。

进入画中画（PiP）模式。如果设备不支持画中画则抛出异常。

> **注意：** 同一时间只能有一个播放器处于画中画（PiP）模式。

> **注意：** 必须配置 [config plugin](./video.md#configuration-in-app-config) 的 `supportsPictureInPicture` 属性，画中画才能工作。

Returns: `Promise<void>`

### `stopPictureInPicture()`

支持的平台：Android, iOS, Web。

退出画中画（PiP）模式。

Returns: `Promise<void>`

## Hooks

### `useVideoPlayer(source, setup, playerBuilderOptions)`

支持的平台：Android, iOS, tvOS, Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `source` | [VideoSource](./video.md#videosource) | 用于初始化播放器的视频源。 |
| `setup`(optional) | (player: [VideoPlayer](./video.md#videoplayer)) => void | 一个用于设置播放器的函数。它会在播放器创建之后运行。 |
| `playerBuilderOptions`(optional) | [PlayerBuilderOptions](./video.md#playerbuilderoptions) | 在调用原生构造函数之前应用到 Android player builder 上的选项。 |

  

创建一个 `VideoPlayer`，它会在组件卸载时被自动清理。

Returns: `VideoPlayer`

## Classes

### `VideoPlayer`

支持的平台：Android, iOS, tvOS, Web。

类型：Class extends [SharedObject](https://docs.expo.dev/versions/v58.0.0/sdk/expo.md#sharedobjecttype)<[VideoPlayerEvents](./video.md#videoplayerevents)\>

表示视频播放器实例的类。

VideoPlayer Properties

### `allowsExternalPlayback`

支持的平台：iOS。

类型：`boolean` • 默认值：`true`

决定播放器是否应允许外部播放。

### `audioMixingMode`

支持的平台：Android, iOS。

类型：[AudioMixingMode](./video.md#audiomixingmode) • 默认值：`'auto'`

决定播放器与系统中其他正在播放的音频如何交互。

### `audioTrack`

支持的平台：Android, iOS。

字面量类型：`union` • 默认值：`null`

指定播放器当前播放的音轨。没有播放音频时为 `null`。

可接受的值为：[AudioTrack](./video.md#audiotrack) | `null`

### `availableAudioTracks`

支持的平台：Android, iOS。

只读 • 类型：[AudioTrack[]](https://docs.expo.dev/versions/latest/sdk/video.md#audiotrack)

当前视频可用的音轨数组。

### `availableSubtitleTracks`

支持的平台：Android, iOS。

只读 • 类型：[SubtitleTrack[]](https://docs.expo.dev/versions/latest/sdk/video.md#subtitletrack)

当前视频可用的字幕轨数组。

### `availableVideoTracks`

支持的平台：Android, iOS。

只读 • 类型：[VideoTrack[]](https://docs.expo.dev/versions/latest/sdk/video.md#videotrack)

当前视频可用的视频轨数组。

> 在 iOS 上使用 HLS 源时，请确保 uri 包含 `.m3u8` 扩展名，或者 [`VideoSource`](./video.md#videosource) 的 [`contentType`](./video.md#contenttype) 属性已被设置为 `'hls'`。否则，视频轨将不可用。

### `bufferedPosition`

支持的平台：Android, iOS, tvOS, Web。

只读 • 类型：`number`

浮点值，表示播放器已缓冲视频的时长（秒）。

当播放器尚未缓冲到当前播放位置时，该值为 0。当无法确定缓冲状态时（例如播放器没有播放任何媒体），该值为 -1。

### `bufferOptions`

支持的平台：Android, iOS。

类型：[BufferOptions](https://docs.expo.dev/versions/v58.0.0/sdk/video.md#bufferoptions-1)

指定播放器在缓冲视频时将使用的缓冲选项。

> 设置该属性时应提供一个 `BufferOptions` 对象。不支持单独设置各个缓冲属性。

### `currentLiveTimestamp`

支持的平台：Android, iOS。

只读 • 字面量类型：`union`

当前显示的视频帧从服务器发出的确切时间戳，基于直播元数据中的 `EXT-X-PROGRAM-DATE-TIME` 标签。如果缺少该元数据，此属性将返回 `null`。

可接受的值为：`number` | `null`

### `currentOffsetFromLive`

支持的平台：Android, iOS。

只读 • 字面量类型：`union`

浮点值，表示直播流的延迟时间（秒）。如果直播流缺少所需的元数据，则返回 `null`。

可接受的值为：`number` | `null`

### `currentTime`

支持的平台：Android, iOS, tvOS, Web。

类型：`number`

浮点值，表示当前播放位置（秒）。

如果播放器尚未开始播放，该值表示调用 `play()` 方法后播放将从哪个时间位置开始。

把 `currentTime` 设置为新值会把播放器定位到指定时间。请查看 [`seekTolerance`](./video.md#seektolerance) 属性来配置定位精度。

### `duration`

支持的平台：Android, iOS, tvOS, Web。

只读 • 类型：`number`

浮点值，表示当前视频的时长（秒）。

### `isExternalPlaybackActive`

支持的平台：iOS。

只读 • 类型：`boolean`

指示播放器当前是否正在通过 AirPlay 向外部设备播放媒体。

### `isLive`

支持的平台：Android, iOS, tvOS, Web。

只读 • 类型：`boolean`

布尔值，指示播放器当前是否正在播放直播流。

### `keepScreenOnWhilePlaying`

支持的平台：Android, iOS。

类型：`boolean` • 默认值：`true`

布尔值，指示播放器在播放时是否应保持屏幕常亮。

> 在 Android 上，该属性只有在 [`VideoView`](./video.md#videoview) 可见时才有效。如果你希望屏幕始终保持唤醒，请使用 [`expo-keep-awake`](./keep-awake.md)。

### `loop`

支持的平台：Android, iOS, tvOS, Web。

类型：`boolean` • 默认值：`false`

决定播放器在播放到视频结尾后是否应自动重播。

### `maxResolution`

支持的平台：Android, iOS。

字面量类型：`union` • 默认值：`null`

指定播放器在自适应流的各视频轨之间选择时会选取的最大分辨率。播放器会挑选不超过该分辨率的最高画质轨道。

把该属性设置为 `null` 可移除限制并允许所有可用分辨率。不大于零的尺寸会被视为与 `null` 相同。

该上限在各平台上的强制执行方式不同：

-   在 Android 上它是硬性约束，除非没有任何轨道能满足它，此时会使用分辨率最低的轨道。
-   在 iOS 上它是首选的最大值，播放器在选择轨道时把它当作软性提示。

> **注意：** 在 iOS 上该属性仅适用于 HTTP Live Streaming（HLS）源。

可接受的值为：[VideoSize](./video.md#videosize) | `null`

### `muted`

支持的平台：Android, iOS, tvOS, Web。

类型：`boolean` • 默认值：`false`

布尔值，表示播放器当前是否静音。把该属性设置为 `true`/`false` 会使播放器静音/取消静音。

### `playbackRate`

支持的平台：Android, iOS, tvOS, Web。

类型：`number` • 默认值：`1.0`

介于 `0` 和 `16.0` 之间的浮点值，表示播放器当前的播放速度。

### `playing`

支持的平台：Android, iOS, tvOS, Web。

只读 • 类型：`boolean`

布尔值，表示播放器当前是否正在播放。

> 使用 `play` 和 `pause` 方法来控制播放。

### `preservesPitch`

支持的平台：Android, iOS, tvOS, Web。

类型：`boolean` • 默认值：`true`

布尔值，指示播放器在播放速度变化时是否应校正音频音高。

### `scrubbingModeOptions`

支持的平台：Android, iOS, tvOS, Web。

类型：[ScrubbingModeOptions](https://docs.expo.dev/versions/v58.0.0/sdk/video.md#scrubbingmodeoptions-1)

决定是否启用拖动浏览（scrubbing）模式，以及应启用哪些拖动优化。

> 参见 [`SeekTolerance`](./video.md#seektolerance) 来设置定位容差，它也会影响拖动浏览的性能。

### `seekTolerance`

支持的平台：Android, iOS, tvOS, Web。

类型：[SeekTolerance](https://docs.expo.dev/versions/v58.0.0/sdk/video.md#scrubbingmodeoptions-1)

决定实际定位到的位置可以早于或超出所请求定位位置的时间。

该属性会影响设置 [`currentTime`](./video.md#currenttime) 属性和 [`seekBy`](./video.md#seekbyseconds) 方法的精度，并且在 Android 上还会影响默认原生控制栏中进度滑块的精度。

默认情况下，播放器会定位到精确的请求时间。

> 如果你正在针对拖动浏览（大量频繁定位）做优化，也请参见 [`ScrubbingModeOptions`](./video.md#scrubbingmodeoptions-1)。

### `showNowPlayingNotification`

支持的平台：Android, iOS。

类型：`boolean` • 默认值：`false`

布尔值，决定播放器是否应显示正在播放通知。

> **注意**：在 Android 上，[config plugin](./video.md#configuration-in-app-config) 的 `supportsBackgroundPlayback` 属性必须为 `true`，正在播放通知才能工作。

### `status`

支持的平台：Android, iOS, tvOS, Web。

只读 • 类型：[VideoPlayerStatus](./video.md#videoplayerstatus)

表示播放器的当前状态。

### `staysActiveInBackground`

支持的平台：Android, iOS。

类型：`boolean` • 默认值：`false`

决定应用进入后台后播放器是否应继续播放。

> **注意**：要使后台播放生效，[config plugin](./video.md#configuration-in-app-config) 的 `supportsBackgroundPlayback` 属性必须为 `true`。

### `subtitleTrack`

支持的平台：Android, iOS。

字面量类型：`union` • 默认值：`null`

指定播放器当前显示的字幕轨。没有显示字幕时为 `null`。

> 为确保字幕轨有效，请始终从 [`availableSubtitleTracks`](./video.md#availablesubtitletracks) 数组中分配一条字幕轨。

可接受的值为：[SubtitleTrack](./video.md#subtitletrack) | `null`

### `targetOffsetFromLive`

支持的平台：iOS。

类型：`number`

浮点值，表示相对于直播的时间偏移（秒）。

### `timeUpdateEventInterval`

支持的平台：Android, iOS, tvOS, Web。

类型：`number` • 默认值：`0`

浮点值，表示播放器发出 [`timeUpdate`](./video.md#videoplayerevents) 事件的时间间隔（秒）。当值等于 `0` 时，不会发出该事件。

### `videoTrack`

支持的平台：Android, iOS。

只读 • 字面量类型：`union` • 默认值：`null`

指定播放器当前播放的视频轨。没有显示视频时为 `null`。

可接受的值为：[VideoTrack](./video.md#videotrack) | `null`

### `volume`

支持的平台：Android, iOS, tvOS, Web。

类型：`number` • 默认值：`1.0`

介于 `0` 和 `1.0` 之间的浮点值，表示当前音量。静音播放器不会影响音量。换句话说，当播放器静音时，音量与未静音时相同。同理，设置音量也不会取消静音。

VideoPlayer Methods

### `generateThumbnailsAsync(times, options)`

支持的平台：Android, iOS。

| Parameter | Type |
| --- | --- |
| `times` | `number \| number[]` |
| `options`(optional) | [VideoThumbnailOptions](./video.md#videothumbnailoptions) |

  

从当前播放的资源生成缩略图。缩略图是对原生图片的引用，因此可以把它们用作 `expo-image` 中 `Image` 组件的 source。

Returns: `Promise<VideoThumbnail[]>`

### `pause()`

支持的平台：Android, iOS, tvOS, Web。

暂停播放器。

Returns: `void`

### `play()`

支持的平台：Android, iOS, tvOS, Web。

继续播放。

Returns: `void`

### `replace(source, disableWarning)`

支持的平台：Android, iOS, tvOS, Web。

| Parameter | Type |
| --- | --- |
| `source` | [VideoSource](./video.md#videosource) |
| `disableWarning`(optional) | `boolean` |

  

用新的 source 替换当前的 source。

> 在 iOS 上，该方法会在 UI 线程上同步加载资源数据，可能会长时间阻塞 UI 线程。请使用 `replaceAsync` 异步加载资源，避免 UI 卡顿。

> 该方法将在未来废弃。

Returns: `void`

### `replaceAsync(source)`

支持的平台：Android, iOS, tvOS, Web。

| Parameter | Type |
| --- | --- |
| `source` | [VideoSource](./video.md#videosource) |

  

用新的 source 替换当前的 source，同时把资源的加载放到另一个线程上执行。

> 在 Android 和 Web 上，该方法等价于 `replace`。

Returns: `Promise<void>`

### `replay()`

支持的平台：Android, iOS, tvOS, Web。

将播放定位到开头。

Returns: `void`

### `seekBy(seconds)`

支持的平台：Android, iOS, tvOS, Web。

| Parameter | Type |
| --- | --- |
| `seconds` | `number` |

  

按给定的秒数定位播放。出于效率考虑，播放器实际定位到的时间可能与请求的时间不同，这取决于编码格式以及播放器当前已缓冲的内容。使用该函数实现按特定时长定位的播放控件，在这种情况下实际时间通常不需要精确。若需要逐帧精确地定位，请使用 [`currentTime`](./video.md#currenttime) 属性。

Returns: `void`

### `VideoThumbnail`

支持的平台：Android, iOS。

类型：Class extends [SharedRef](https://docs.expo.dev/versions/v58.0.0/sdk/expo.md#sharedreftype)<'image'\>

表示引用原生图片的视频缩略图。该类的实例可以作为 source 传给 `expo-image` 中的 `Image` 组件。

VideoThumbnail Properties

### `actualTime`

支持的平台：iOS。

类型：`number`

缩略图实际生成时的时间（秒）。

### `height`

支持的平台：Android, iOS。

类型：`number`

所创建缩略图的高度。

### `nativeRefType`

支持的平台：Android, iOS。

类型：`string`

原生引用的类型。

### `requestedTime`

支持的平台：Android, iOS。

类型：`number`

要求创建缩略图时的时间（秒）。

### `width`

支持的平台：Android, iOS。

类型：`number`

所创建缩略图的宽度。

## Methods

### `Video.clearVideoCacheAsync()`

支持的平台：Android, iOS。

清除所有视频缓存。

> 只有在不存在任何 `VideoPlayer` 实例时才能调用该函数。

Returns: `Promise<void>`

在缓存清理完成后兑现的 promise。

### `Video.createVideoPlayer(source, playerBuilderOptions)`

支持的平台：Android, iOS, tvOS, Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `source` | [VideoSource](./video.md#videosource) | 用于初始化播放器的视频源。 |
| `playerBuilderOptions`(optional) | [PlayerBuilderOptions](./video.md#playerbuilderoptions) | 在调用原生构造函数之前应用到 Android player builder 上的选项。 |

  

创建一个不会自动释放的 `VideoPlayer` 直接实例。

> 对大多数用例，你应该改用 [`useVideoPlayer`](./video.md#usevideoplayersource-setup-playerbuilderoptions) hook。更多细节请参见[直接使用 VideoPlayer](./video.md#using-the-videoplayer-directly) 一节。

Returns: `VideoPlayer`

### `Video.getCurrentVideoCacheSize()`

支持的平台：Android, iOS。

返回视频缓存当前占用的空间字节数。

Returns: `number`

### `Video.isPictureInPictureSupported()`

支持的平台：Android, iOS。

返回当前设备是否支持画中画（PiP）模式。

Returns: `boolean`

一个 `boolean`，如果设备支持画中画模式则为 `true`，否则为 `false`。

### `Video.setVideoCacheSizeAsync(sizeBytes)`

支持的平台：Android, iOS。

| Parameter | Type |
| --- | --- |
| `sizeBytes` | `number` |

  

设置期望的视频缓存大小（字节）。默认的视频缓存大小为 1GB。该函数设置的值是持久化的。缓存大小不保证精确，实际缓存大小可能略大一些。缓存按最近最少使用的顺序淘汰。

> 只有在不存在任何 `VideoPlayer` 实例时才能调用该函数。

Returns: `Promise<void>`

在缓存大小设置完成后兑现的 promise。

## Types

### `AudioMixingMode`

支持的平台：Android, iOS, tvOS, Web。

字面量类型：`string`

指定播放器应使用的音频模式。音频模式是按应用设置的，如果同时有多个播放器在播放且指定了不同的 `AudioMode`，则会使用优先级最高的模式。优先级顺序：'doNotMix' > 'auto' > 'duckOthers' > 'mixWithOthers'。

-   `mixWithOthers`：播放器会把它的音频输出与其他应用混合。
-   `duckOthers`：如果任何处于活动状态的播放器正在输出音频，播放器会降低其他应用的音量。
-   `auto`：播放器只在自身静音时允许其他应用继续播放音频。在 iOS 上，由于系统要求，当 `showNowPlayingNotification` 为 `true` 时它会始终打断其他应用。
-   `doNotMix`：播放器会暂停其他应用中的播放，即使自身处于静音状态。

> 在 iOS 上，正在播放（Now Playing）通知依赖音频模式。如果音频模式不是 `doNotMix` 或 `auto`，该功能将不起作用。

可接受的值为：`'mixWithOthers'` | `'duckOthers'` | `'auto'` | `'doNotMix'`

### `AudioTrack`

支持的平台：Android, iOS, tvOS, Web。

| Property | Type | Description |
| --- | --- | --- |
| autoSelect(optional) | `boolean` | 支持的平台：Android, iOS。指示该轨道是否应根据用户偏好被自动选中。 |
| id(optional) | `string` | 支持的平台：Android。expo-video 用来标识音轨的字符串。 |
| isDefault(optional) | `boolean` | 支持的平台：Android, iOS。指示这是否为默认音轨。 |
| label | `string` | 以设备语言表示的音轨标签。 |
| language | `string` | 音轨的语言。例如 'en'、'pl'、'de'。 |
| name(optional) | `string` | 支持的平台：Android, iOS。媒体源中指定的音轨名称。 |

### `BufferOptions`

支持的平台：Android, iOS。

指定播放器在缓冲视频时将使用的缓冲选项。

| Property | Type | Description |
| --- | --- | --- |
| maxBufferBytes(optional) | `number \| null` | 支持的平台：Android。播放器可以从网络缓冲的最大字节数。为 0 时播放器会自动决定合适的缓冲区大小。默认值：`0` |
| minBufferForPlayback(optional) | `number` | 支持的平台：Android。在播放器已暂停或开始缓冲之后，要继续播放所需的缓冲区最短时长（秒）。如果 preferredForwardBufferDuration 更小，该属性会被忽略。默认值：`2` |
| preferredForwardBufferDuration(optional) | `number` | 支持的平台：Android, iOS。以秒为单位的时长，决定播放器应在当前播放位置之前缓冲多少媒体内容。在 iOS 上设置为 `0` 时播放器会自动决定合适的缓冲时长。等价于 [`AVPlayerItem.preferredForwardBufferDuration`](https://developer.apple.com/documentation/avfoundation/avplayeritem/1643630-preferredforwardbufferduration)。默认值：`Android: 20, iOS: 0` |
| prioritizeTimeOverSizeThreshold(optional) | `boolean` | 支持的平台：Android。一个布尔值，决定播放器在缓冲媒体时是否应优先考虑时间而非大小。默认值：`false` |
| waitsToMinimizeStalling(optional) | `boolean` | 支持的平台：iOS。一个布尔值，指示播放器是否应自动延迟播放以尽量减少卡顿。等价于 [`AVPlayer.automaticallyWaitsToMinimizeStalling`](https://developer.apple.com/documentation/avfoundation/avplayer/1643482-automaticallywaitstominimizestal)。默认值：`true` |

### `ButtonOptions`

支持的平台：Android。

用于控制播放器控制按钮可见性的配置。

> 全屏按钮应通过 [`fullscreenOptions.enable`](./video.md#fullscreenoptions) 来控制。

| Property | Type | Description |
| --- | --- | --- |
| showBottomBar(optional) | `boolean` | 是否显示底部控制栏（包含时间、进度条和按钮）。设置为 `false` 时，整个底部栏（包括进度条）都会被隐藏。注意：在全屏模式下底部栏始终可见，以便用户可以退出全屏。默认值：`true` |
| showNext(optional) | `boolean` | 是否显示下一个按钮。默认值：`false` |
| showPlayPause(optional) | `boolean` | 是否显示播放/暂停按钮。默认值：`true` |
| showPrevious(optional) | `boolean` | 是否显示上一个按钮。默认值：`false` |
| showSeekBackward(optional) | `boolean` | 是否显示快退按钮。默认值：`true` |
| showSeekForward(optional) | `boolean` | 是否显示快进按钮。默认值：`true` |
| showSettings(optional) | `boolean` | 是否显示设置按钮。默认值：`true` |
| showSubtitles(optional) | `boolean \| null` | 是否显示字幕按钮。`true`：按钮始终可见。`false`：按钮始终不可见。`undefined`：按钮只在有可用字幕时可见（默认行为）。默认值：`undefined` |

### `ContentType`

支持的平台：Android, iOS, tvOS, Web。

字面量类型：`string`

指定源的内容类型。

-   `auto`：播放器会自动判断视频的内容类型。
-   `progressive`：播放器将使用渐进式下载内容类型。当 uri 不包含扩展名时，这是默认的 `ContentType`。
-   `hls`：播放器将使用 HLS 内容类型。
-   `dash`：播放器将使用 DASH 内容类型（仅 Android）。
-   `smoothStreaming`：播放器将使用 SmoothStreaming 内容类型（仅 Android）。

Default: `` `auto` ``

可接受的值为：`'auto'` | `'progressive'` | `'hls'` | `'dash'` | `'smoothStreaming'`

### `DRMOptions`

支持的平台：Android, iOS, tvOS, Web。

指定播放器在加载视频时将使用的 DRM 选项。

| Property | Type | Description |
| --- | --- | --- |
| base64CertificateData(optional) | `string` | 支持的平台：iOS。指定用于 FairPlay DRM 的 base64 编码证书数据。设置该属性后，`certificateUrl` 属性会被忽略。 |
| certificateUrl(optional) | `string` | 支持的平台：iOS。指定 FairPlay DRM 的证书 URL。 |
| contentId(optional) | `string` | 支持的平台：iOS。指定流的内容 ID。 |
| headers(optional) | `Record<string, string>` | 决定在许可证请求时发送给许可证服务器的头。 |
| licenseServer | `string` | 决定许可证服务器的 URL。 |
| multiKey(optional) | `boolean` | 支持的平台：Android。指定该 DRM 是否为多密钥 DRM。 |
| type | [DRMType](./video.md#drmtype) | 决定使用哪种类型的 DRM。 |

### `DRMType`

支持的平台：Android, iOS, tvOS, Web。

字面量类型：`string`

指定使用哪种类型的 DRM：

-   Android 支持 ClearKey、PlayReady 和 Widevine。
-   iOS 支持 FairPlay。

可接受的值为：`'clearkey'` | `'fairplay'` | `'playready'` | `'widevine'`

### `IsExternalPlaybackActiveChangeEventPayload`

支持的平台：Android, iOS, tvOS, Web。

| Property | Type | Description |
| --- | --- | --- |
| isExternalPlaybackActive | `boolean` | 当前的外部播放状态。 |
| oldIsExternalPlaybackActive(optional) | `boolean` | 之前的外部播放状态。 |

### `MutedChangeEventPayload`

支持的平台：Android, iOS, tvOS, Web。

随 [`mutedChange`](./video.md#videoplayerevents) 事件一同传递的数据。

| Property | Type | Description |
| --- | --- | --- |
| muted | `boolean` | 布尔值，表示播放器当前是否静音。 |
| oldMuted(optional) | `boolean` | `isMuted` 属性之前的值。 |

### `PlaybackRateChangeEventPayload`

支持的平台：Android, iOS, tvOS, Web。

随 [`playbackRateChange`](./video.md#videoplayerevents) 事件一同传递的数据。

| Property | Type | Description |
| --- | --- | --- |
| oldPlaybackRate(optional) | `number` | `playbackRate` 属性之前的值。 |
| playbackRate | `number` | 浮点值，表示播放器当前的播放速度。 |

### `PlayerBuilderOptions`

支持的平台：Android。

在调用原生构造函数之前应用到 player builder 上的选项

| Property | Type | Description |
| --- | --- | --- |
| seekBackwardIncrement(optional) | `number` | 支持的平台：Android。快退步长（秒）。取值会被限制在 0.001 到 999 秒之间。 |
| seekForwardIncrement(optional) | `number` | 支持的平台：Android。快进步长（秒）。取值会被限制在 0.001 到 999 秒之间。 |
| videoChangeFrameRateStrategy(optional) | [VideoChangeFrameRateStrategy](./video.md#videochangeframeratestrategy) | 支持的平台：Android。决定是否允许播放器更改显示刷新率以匹配视频的帧率。默认值：`'onlyIfSeamless'` |

### `PlayerError`

支持的平台：Android, iOS, tvOS, Web。

包含播放器在播放过程中遇到的任何错误的信息

| Property | Type | Description |
| --- | --- | --- |
| message | `string` | - |

### `PlayingChangeEventPayload`

支持的平台：Android, iOS, tvOS, Web。

随 [`playingChange`](./video.md#videoplayerevents) 事件一同传递的数据。

| Property | Type | Description |
| --- | --- | --- |
| isPlaying | `boolean` | 布尔值，表示播放器当前是否正在播放。 |
| oldIsPlaying(optional) | `boolean` | `isPlaying` 属性之前的值。 |

### `ScrubbingModeOptions`

支持的平台：Android, iOS, tvOS, Web。

定义 [`VideoPlayer`](./video.md#videoplayer) 使用的拖动浏览模式选项。

| Property | Type | Description |
| --- | --- | --- |
| allowSkippingMediaCodecFlush(optional) | `boolean` | 支持的平台：Android。设置拖动浏览模式下是否（尽可能）避免刷新解码器。为 `true` 时，当新的定位在兼容内容中从关键帧开始解码，会避免刷新解码器。默认值：`true` |
| enableDynamicScheduling(optional) | `boolean` | 支持的平台：Android。设置拖动浏览模式下是否应启用 ExoPlayer 的动态调度。这可以让定位时更快地处理可用的输出缓冲区。默认值：`true` |
| increaseCodecOperatingRate(optional) | `boolean` | 支持的平台：Android。拖动浏览模式下是否应提高编解码器的工作速率。默认值：`true` |
| scrubbingModeEnabled(optional) | `boolean` | 支持的平台：Android, iOS。拖动浏览模式下是否应提高编解码器的工作速率。只有当播放器在短时间内收到大量定位请求时才应启用它。对于不那么频繁的定位，微调 [`SeekTolerance`](./video.md#seektolerance-1) 可能就足够了。在 Android 上，该模式下播放器可能消耗更多资源，因此只应在响应用户交互时（例如在进度条 UI 元素上拖动）短时间使用。在 Android 上，当 `scrubbingModeEnabled` 为 `true` 时播放会被抑制。用户交互结束时你应将该属性设置回 `false`，以允许播放恢复。在 iOS 上为了获得最佳效果，拖动浏览时应暂停播放。为了获得最佳拖动性能，还可以考虑使用 SeekTolerance 属性提高定位容差。当该项为 false 时，其他拖动浏览模式选项都不会起作用。默认值：`false` |
| useDecodeOnlyFlag(optional) | `boolean` | 支持的平台：Android。设置拖动浏览模式下是否使用 `MediaCodec.BUFFER_FLAG_DECODE_ONLY`。当在 API 34+ 上使用 MediaCodec 播放时，该标志可以加快定位速度，因为它表明播放器不需要上一关键帧与目标帧之间缓冲区的解码输出。默认值：`true` |

### `SeekTolerance`

支持的平台：Android, iOS。

决定实际定位到的位置可以早于或超出所请求定位位置的时间。容差越大通常定位越快。该属性会影响设置 [`currentTime`](./video.md#currenttime) 属性和 [`seekBy`](./video.md#seekbyseconds) 方法的精度，并且在 Android 上还会影响默认原生控制栏中进度滑块的精度。

> 如果你正在针对拖动浏览（大量频繁定位）做优化，也请参见 [`ScrubbingModeOptions`](./video.md#scrubbingmodeoptions-1)。

| Property | Type | Description |
| --- | --- | --- |
| toleranceAfter(optional) | `number` | 实际定位到的位置可以超出所请求定位位置的最大时间（秒）。必须为非负数。默认值：`0` |
| toleranceBefore(optional) | `number` | 实际定位到的位置可以早于所请求定位位置的最大时间（秒）。必须为非负数。默认值：`0` |

### `SourceChangeEventPayload`

支持的平台：Android, iOS, tvOS, Web。

随 [`sourceChange`](./video.md#videoplayerevents) 事件一同传递的数据。

| Property | Type | Description |
| --- | --- | --- |
| oldSource(optional) | [VideoSource](./video.md#videosource) | 播放器之前的 source。 |
| source | [VideoSource](./video.md#videosource) | 播放器新的 source。 |

### `SourceLoadEventPayload`

支持的平台：Android, iOS, tvOS, Web。

随 [`sourceLoad`](./video.md#videoplayerevents) 事件一同传递的数据，包含已完成加载的视频源的信息。

| Property | Type | Description |
| --- | --- | --- |
| availableAudioTracks | [AudioTrack[]](https://docs.expo.dev/versions/latest/sdk/video.md#audiotrack) | 已加载视频源可用的音轨。 |
| availableSubtitleTracks | [SubtitleTrack[]](https://docs.expo.dev/versions/latest/sdk/video.md#subtitletrack) | 已加载视频源可用的字幕轨。 |
| availableVideoTracks | [VideoTrack[]](https://docs.expo.dev/versions/latest/sdk/video.md#videotrack) | 已加载视频源可用的视频轨。在 iOS 上使用 HLS 源时，请确保 uri 包含 .m3u8 扩展名，或者 VideoSource 的 contentType 属性已被设置为 'hls'。否则，视频轨将不可用。 |
| duration | `number` | 视频源的时长（秒）。 |
| videoSource | [VideoSource](./video.md#videosource) \| null | 已加载的视频源。 |

### `StatusChangeEventPayload`

支持的平台：Android, iOS, tvOS, Web。

随 [`statusChange`](./video.md#videoplayerevents) 事件一同传递的数据。

| Property | Type | Description |
| --- | --- | --- |
| error(optional) | [PlayerError](./video.md#playererror) | 包含所发生错误信息的错误对象。 |
| oldStatus(optional) | [VideoPlayerStatus](./video.md#videoplayerstatus) | 播放器之前的状态。 |
| status | [VideoPlayerStatus](./video.md#videoplayerstatus) | 播放器新的状态。 |

### `SubtitleTrack`

支持的平台：Android, iOS, tvOS, Web。

| Property | Type | Description |
| --- | --- | --- |
| autoSelect(optional) | `boolean` | 支持的平台：Android, iOS。指示该轨道是否应根据用户偏好被自动选中。 |
| id(optional) | `string` | 支持的平台：Android。`expo-video` 用来标识字幕轨的字符串。 |
| isDefault(optional) | `boolean` | 支持的平台：Android, iOS。指示这是否为默认字幕轨。 |
| label | `string` | 以设备语言表示的字幕轨标签。 |
| language | `string` | 字幕轨的语言。例如 `en`、`pl`、`de`。 |
| name(optional) | `string` | 支持的平台：Android, iOS。媒体源中指定的字幕轨名称。 |

### `SubtitleTrackChangeEventPayload`

支持的平台：Android, iOS, tvOS, Web。

| Property | Type | Description |
| --- | --- | --- |
| oldSubtitleTrack(optional) | [SubtitleTrack](./video.md#subtitletrack) \| null | 播放器之前的字幕轨。 |
| subtitleTrack | [SubtitleTrack](./video.md#subtitletrack) \| null | 播放器新的字幕轨。 |

### `SurfaceType`

支持的平台：Android。

字面量类型：`string`

描述用于渲染视频的 surface 类型。

-   `surfaceView`：使用 `SurfaceView` 渲染视频。大多数情况下应使用该值。它显著降低了功耗，并提供更好的性能和更多功能。
-   `textureView`：使用 `TextureView` 渲染视频。当不支持 SurfaceView 或 SurfaceView 引发问题时（例如视频视图重叠）应使用它。

你可以在官方的 [ExoPlayer 文档](https://developer.android.com/media/media3/ui/playerview#surfacetype)中了解更多关于 surface 类型的信息。

可接受的值为：`'textureView'` | `'surfaceView'`

### `TimeUpdateEventPayload`

支持的平台：Android, iOS, tvOS, Web。

随 [`timeUpdate`](./video.md#videoplayerevents) 事件一同传递的数据，包含当前播放进度的信息。

| Property | Type | Description |
| --- | --- | --- |
| bufferedPosition | `number` | 支持的平台：Android, iOS。浮点值，表示播放器已缓冲视频的时长（秒）。与 [`bufferedPosition`](./video.md#bufferedposition) 属性相同。 |
| currentLiveTimestamp | `number \| null` | 支持的平台：Android, iOS。当前显示的视频帧从服务器发出的确切时间戳，基于直播元数据中的 `EXT-X-PROGRAM-DATE-TIME` 标签。与 [`currentLiveTimestamp`](./video.md#currentlivetimestamp) 属性相同。 |
| currentOffsetFromLive | `number \| null` | 支持的平台：Android, iOS。浮点值，表示直播流的延迟时间（秒）。与 [`currentOffsetFromLive`](./video.md#currentoffsetfromlive) 属性相同。 |
| currentTime | `number` | 浮点值，表示当前播放位置（秒）。与 [`currentTime`](./video.md#currenttime) 属性相同。 |

### `VideoChangeFrameRateStrategy`

支持的平台：Android。

字面量类型：`string`

决定是否允许播放器调用 [`Surface.setFrameRate`](https://developer.android.com/reference/android/view/Surface#setFrameRate\(float,%20int\)) 来让显示刷新率与正在播放视频的帧率匹配。

-   `'onlyIfSeamless'`：仅当切换是无缝的（没有视觉中断）时才更改显示刷新率。这是 ExoPlayer 的默认值。
-   `'off'`：播放器永不调用 `Surface.setFrameRate`。

> 在配备自适应刷新率显示屏的设备上（例如 Pixel 9 和 10 系列），平台可能会对 30 fps 的视频作出反应，降低显示渲染速率，并在视频可见期间把整个应用的渲染（包括滚动和动画）限制在 30 Hz。把该选项设置为 `'off'` 可以让 UI 以完整刷新率运行，例如在竖屏视频流中。帧率匹配主要对电视级显示屏有益，因为帧率不匹配在那里会引起抖动（judder）。

可接受的值为：`'off'` | `'onlyIfSeamless'`

### `VideoContentFit`

支持的平台：Android, iOS, tvOS, Web。

字面量类型：`string`

描述视频应如何缩放以适配容器。

-   `contain`：视频保持宽高比并适配在容器内，可能出现黑边/白边（letterboxing/pillarboxing）。
-   `cover`：视频保持宽高比并覆盖整个容器，可能裁剪掉部分内容。
-   `fill`：视频被拉伸/挤压以完全填满容器，可能导致变形。

可接受的值为：`'contain'` | `'cover'` | `'fill'`

### `VideoMetadata`

支持的平台：Android, iOS。

包含视频播放时会显示在正在播放通知中的信息。

| Property | Type | Description |
| --- | --- | --- |
| artist(optional) | `string` | 支持的平台：Android, iOS。将显示在标题下方的次要文本。 |
| artwork(optional) | `string` | 支持的平台：Android, iOS。视频封面的 uri。 |
| title(optional) | `string` | 支持的平台：Android, iOS。视频的标题。 |

### `VideoPlayerEvents`

支持的平台：Android, iOS, tvOS, Web。

播放器可发出的事件的处理函数。

| Property | Type | Description |
| --- | --- | --- |
| audioTrackChange | `(payload: AudioTrackChangeEventPayload) => void` | 当前音轨变化时发出的事件的处理函数。 |
| availableAudioTracksChange | `(payload: AvailableAudioTracksChangeEventPayload) => void` | 可用音轨变化时发出的事件的处理函数。 |
| availableSubtitleTracksChange | `(payload: AvailableSubtitleTracksChangeEventPayload) => void` | 可用字幕轨变化时发出的事件的处理函数。 |
| isExternalPlaybackActiveChange | (payload: [IsExternalPlaybackActiveChangeEventPayload](./video.md#isexternalplaybackactivechangeeventpayload)) => void | 支持的平台：iOS。视频播放器开始或停止通过 AirPlay 共享视频时发出的事件的处理函数。 |
| mutedChange | (payload: [MutedChangeEventPayload](./video.md#mutedchangeeventpayload)) => void | 播放器的 `muted` 属性变化时发出的事件的处理函数 |
| playbackRateChange | (payload: [PlaybackRateChangeEventPayload](./video.md#playbackratechangeeventpayload)) => void | 播放器的 `playbackRate` 属性变化时发出的事件的处理函数。 |
| playingChange | (payload: [PlayingChangeEventPayload](./video.md#playingchangeeventpayload)) => void | 播放器开始或停止播放时发出的事件的处理函数。 |
| playToEnd | `() => void` | 播放器播放到当前 source 结尾时发出的事件的处理函数。 |
| sourceChange | (payload: [SourceChangeEventPayload](./video.md#sourcechangeeventpayload)) => void | 播放器的当前媒体源变化时发出的事件的处理函数。 |
| sourceLoad | (payload: [SourceLoadEventPayload](./video.md#sourceloadeventpayload)) => void | 播放器完成加载当前视频源的元数据时发出的事件的处理函数。该事件在播放器完成 [`VideoSource`](./video.md#videosource) 的元数据加载时发出，但这并不意味着已缓冲足够的数据来开始播放。 |
| statusChange | (payload: [StatusChangeEventPayload](./video.md#statuschangeeventpayload)) => void | 播放器的状态变化时发出的事件的处理函数。 |
| subtitleTrackChange | (payload: [SubtitleTrackChangeEventPayload](./video.md#subtitletrackchangeeventpayload)) => void | 当前字幕轨变化时发出的事件的处理函数。 |
| timeUpdate | (payload: [TimeUpdateEventPayload](./video.md#timeupdateeventpayload)) => void | 按 `timeUpdateEventInterval` 指定的间隔发出的事件的处理函数。 |
| videoTrackChange | (payload: [VideoTrackChangeEventPayload](./video.md#videotrackchangeeventpayload)) => void | 当前视频轨变化时发出的事件的处理函数。 |
| volumeChange | (payload: [VolumeChangeEventPayload](./video.md#volumechangeeventpayload)) => void | 播放器的 `volume` 或 `muted` 属性变化时发出的事件的处理函数。 |

### `VideoPlayerStatus`

支持的平台：Android, iOS, tvOS, Web。

字面量类型：`string`

描述播放器的当前状态。

-   `idle`：播放器没有在播放或加载任何视频。
-   `loading`：播放器正在从提供的源加载视频数据
-   `readyToPlay`：播放器已加载足够的数据，可以开始播放或继续播放。
-   `error`：播放器在加载或播放视频时遇到了错误。

可接受的值为：`'idle'` | `'loading'` | `'readyToPlay'` | `'error'`

### `VideoRange`

支持的平台：Android, iOS, tvOS, Web。

字面量类型：`string`

指定视频内容的动态范围。

-   `sdr`：标准动态范围（Standard Dynamic Range）视频。
-   `hlg`：Hybrid Log-Gamma —— 向后兼容 SDR 显示器的 HDR
-   `pq`：Perceptual Quantizer —— 诸如 HDR10 和 Dolby Vision 之类的格式

可接受的值为：`'sdr'` | `'hlg'` | `'pq'`

### `VideoSize`

支持的平台：Android, iOS, tvOS, Web。

指定视频轨的尺寸。

| Property | Type | Description |
| --- | --- | --- |
| height | `number` | 视频轨的高度（像素）。 |
| width | `number` | 视频轨的宽度（像素）。 |

### `VideoSource`

支持的平台：Android, iOS, tvOS, Web。

字面量类型：`union`

可接受的值为：`string` | `number` | `null` | [VideoSourceObject](./video.md#videosourceobject)

### `VideoSourceObject`

支持的平台：Android, iOS, tvOS, Web。

| Property | Type | Description |
| --- | --- | --- |
| assetId(optional) | `number` | 用 `require` 函数获取的本地视频资源的 asset ID。该属性与 `uri` 属性互斥。当两者都存在时，`assetId` 会被忽略。 |
| contentType(optional) | [ContentType](./video.md#contenttype) | 支持的平台：Android, iOS。指定视频源的内容类型。设置为 `'auto'` 时，播放器会尝试自动判断内容类型。当从 uri 播放 HLS、SmoothStreaming 或 DASH 视频，而该 uri 不包含相应媒体类型的标准扩展名时，你应使用该属性。默认值：`'auto'` |
| drm(optional) | [DRMOptions](./video.md#drmoptions) | 指定播放器在加载视频时将使用的 DRM 选项。 |
| headers(optional) | `Record<string, string>` | 支持的平台：Android, iOS。指定随视频请求发送的头。DRM 许可证头请使用 DRMOptions 的 headers 字段。 |
| metadata(optional) | [VideoMetadata](./video.md#videometadata) | 支持的平台：Android, iOS。指定将显示在正在播放通知中的信息。为 undefined 时，播放器会显示视频元数据中包含的信息。 |
| uri(optional) | `string` | 视频的 URI。在 iOS 上支持 `PHAsset` URI，但只能通过 [`replaceAsync`](./video.md#replaceasyncsource) 方法或默认的 [`VideoPlayer`](./video.md#videoplayer) 构造函数加载。该属性与 `assetId` 属性互斥。当两者都存在时，`assetId` 会被忽略。 |
| useCaching(optional) | `boolean` | 支持的平台：Android, iOS。指定播放器是否应对视频使用缓存。由于平台限制，在 iOS 上缓存无法用于 HLS 视频源。Android 和 iOS 均不支持缓存带 DRM 保护的视频。默认值：`false` |

### `VideoThumbnailOptions`

支持的平台：Android, iOS, tvOS, Web。

视频缩略图生成的其他选项。

| Property | Type | Description |
| --- | --- | --- |
| maxHeight(optional) | `number` | 支持的平台：Android, iOS。如果提供，生成的缩略图高度不会超过该像素值，并保持其宽高比。 |
| maxWidth(optional) | `number` | 支持的平台：Android, iOS。如果提供，生成的缩略图宽度不会超过该像素值，并保持其宽高比。 |

### `VideoTrack`

支持的平台：Android, iOS, tvOS, Web。

指定从 [`VideoSource`](./video.md#videosource) 加载的视频轨。

| Property | Type | Description |
| --- | --- | --- |
| averageBitrate | `number \| null` | 指定平均比特率（比特每秒），值未知时为 null。 |
| bitrate | `number \| null` | 已废弃：请改用 peakBitrate 或 averageBitrate。指定比特率（比特每秒）。这是已知时的峰值比特率，否则是已知时的平均比特率，否则为 null。 |
| frameRate | `number \| null` | 指定视频轨的帧率（帧每秒）。 |
| id | `string` | 视频轨的 id。该字段与平台相关，可能因操作系统不同而返回不同的值。 |
| isSupported | `boolean` | 支持的平台：Android。指示设备是否支持该视频轨格式。 |
| mimeType | `string \| null` | 视频轨的 MimeType，未知时为 null。 |
| peakBitrate | `number \| null` | 指定平均比特率（比特每秒），值未知时为 null。 |
| size | [VideoSize](./video.md#videosize) | 视频轨的尺寸。 |
| url | `string \| null` | HLS 视频源中 `VideoTrack` 的 URL。其他源类型为 `null`。 |
| videoRange | [VideoRange](./video.md#videorange) | 指定视频轨的视频范围。 |

### `VideoTrackChangeEventPayload`

支持的平台：Android, iOS, tvOS, Web。

随 [`videoTrackChange`](./video.md#videoplayerevents) 事件一同传递的数据，包含当前正在播放的视频轨的信息。

| Property | Type | Description |
| --- | --- | --- |
| oldVideoTrack(optional) | [VideoTrack](./video.md#videotrack) \| null | 播放器之前的视频轨。 |
| videoTrack | [VideoTrack](./video.md#videotrack) \| null | 播放器新的视频轨。 |

### `VolumeChangeEventPayload`

支持的平台：Android, iOS, tvOS, Web。

随 [`volumeChange`](./video.md#videoplayerevents) 事件一同传递的数据。

| Property | Type | Description |
| --- | --- | --- |
| oldVolume(optional) | `number` | `volume` 属性之前的值。 |
| volume | `number` | 浮点值，表示播放器当前的音量。 |
