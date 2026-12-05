---
source_url: https://docs.expo.dev/versions/latest/sdk/live-photo
source_hash: sha256:5a62e4ea98a4ab35f9a1e95c3d2bf726c9a2d19dafdb14609b253ac9c9fc8b3b
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo LivePhoto

一个可在 iOS 上显示实况照片（Live Photo）的库。

iOS，已包含在 Expo Go 中

推荐版本：~58.0.8

## 安装

```sh
# npm
npx expo install expo-live-photo

# yarn
yarn expo install expo-live-photo

# pnpm
pnpm expo install expo-live-photo

# bun
bun expo install expo-live-photo
```

如果你要在[现有 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 用法

下面是 `expo-live-photo` 与 `expo-image-picker` 结合使用的一个简单示例。

```tsx LivePhoto
import * as ImagePicker from 'expo-image-picker';
import { LivePhotoAsset, LivePhotoView, LivePhotoViewType } from 'expo-live-photo';
import { useRef, useState } from 'react';
import { View, StyleSheet, Text, Button } from 'react-native';

export default function LivePhotoScreen() {
  const viewRef = useRef<LivePhotoViewType>(null);
  const [livePhoto, setLivePhoto] = useState<LivePhotoAsset | null>(null);

  const pickImage = async () => {
    const result = await ImagePicker.launchImageLibraryAsync({
      mediaTypes: ['livePhotos'],
    });

    if (!result.canceled && result.assets[0].pairedVideoAsset?.uri) {
      setLivePhoto({
        photoUri: result.assets[0].uri,
        pairedVideoUri: result.assets[0].pairedVideoAsset.uri,
      });
    } else {
      console.error('Failed to pick a live photo');
    }
  };

  if (!LivePhotoView.isAvailable()) {
    return (
      <View style={styles.container}>
        <Text>expo-live-photo is not available on this platform 😕</Text>
      </View>
    );
  }

  return (
    <View style={styles.container}>
      <LivePhotoView
        ref={viewRef}
        source={livePhoto}
        style={[styles.livePhotoView, { display: livePhoto ? 'flex' : 'none' }]}
        onLoadComplete={() => {
          console.log('Live photo loaded successfully!');
        }}
        onLoadError={error => {
          console.error('Failed to load the live photo: ', error.message);
        }}
      />
      <View style={livePhoto ? styles.pickImageCollapsed : styles.pickImageExpanded}>
        <Button title={livePhoto ? 'Change image' : 'Pick an image'} onPress={pickImage} />
      </View>
      <Button title="Start playback hint" onPress={() => viewRef.current?.startPlayback('hint')} />
      <Button title="Start playback" onPress={() => viewRef.current?.startPlayback('full')} />
      <Button title="Stop playback" onPress={() => viewRef.current?.stopPlayback()} />
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    alignItems: 'center',
    paddingVertical: 20,
    paddingHorizontal: 40,
  },
  livePhotoView: {
    alignSelf: 'stretch',
    height: 300,
  },
  pickImageExpanded: {
    alignSelf: 'stretch',
    height: 300,
    justifyContent: 'center',
  },
  pickImageCollapsed: {
    marginVertical: 10,
  },
  button: {
    marginVertical: 10,
  },
});
```

## API

```js
import { LivePhotoView } from 'expo-live-photo';
```

## 组件

### `LivePhotoView`

支持的平台：iOS。

类型：React.Element<[LivePhotoViewProps](./live-photo.md#livephotoviewprops) & { ref: Ref<[LivePhotoViewType](./live-photo.md#livephotoviewtype)\> }\>

LivePhotoViewProps

### `contentFit`

支持的平台：iOS。

可选 • 类型：[ContentFit](./live-photo.md#contentfit) • 默认值：`'contain'`

确定图像应如何缩放以适配容器。

-   `'contain'` - 缩放图像，使其较大的维度适应目标尺寸。
-   `'cover'` - 缩放图像，使其完全填满目标尺寸。

### `isMuted`

支持的平台：iOS。

可选 • 类型：`boolean` • 默认值：`true`

确定实况照片是否同时播放音频。

### `onLoadComplete`

支持的平台：iOS。

可选 • 类型：`() => void`

在实况照片加载完成并可以播放时调用。

### `onLoadError`

支持的平台：iOS。

可选 • 类型：(error: [LivePhotoLoadError](./live-photo.md#livephotoloaderror)) => void

在加载过程中发生错误时调用。

### `onLoadStart`

支持的平台：iOS。

可选 • 类型：`() => void`

在实况照片开始加载时调用。

### `onPlaybackStart`

支持的平台：iOS。

可选 • 类型：`() => void`

在开始播放时调用。

### `onPlaybackStop`

支持的平台：iOS。

可选 • 类型：`() => void`

在停止播放时调用。

### `onPreviewPhotoLoad`

支持的平台：iOS。

可选 • 类型：`() => void`

在实况照片的预览照片加载完成时调用。

### `source`

支持的平台：iOS。

可选 • 字面量类型：`union`

要显示的实况照片资源。

可接受的值为：[LivePhotoAsset](./live-photo.md#livephotoasset) | `null`

### `useDefaultGestureRecognizer`

支持的平台：iOS。

可选 • 类型：`boolean` • 默认值：`true`

确定是否应使用 iOS 默认的手势识别器。为 `true` 时，如果用户在 `LivePhotoView` 上按住不放，就会开始播放。

#### 继承的属性

-   [ViewProps](https://reactnative.dev/docs/view#props)

## 类型

### `ContentFit`

支持的平台：iOS。

字面量类型：`string`

确定图像应如何缩放以适配容器。

-   `'contain'` - 缩放图像，使其较大的维度适应目标尺寸。
-   `'cover'` - 缩放图像，使其完全填满目标尺寸。

可接受的值为：`'contain'` | `'cover'`

### `LivePhotoAsset`

支持的平台：iOS。

一个实况照片资源。

> **注意：** 由于原生限制，实况照片的照片部分和视频部分必须来自有效的实况照片文件且未被修改。拍摄时，照片会通过元数据与视频配对。如果配对关系被破坏，就无法把它们合成为实况照片。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| pairedVideoUri | `string` | 实况照片中视频部分的 URI。 |
| photoUri | `string` | 实况照片中照片部分的 URI。 |

### `LivePhotoLoadError`

支持的平台：iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| message | `string` | 加载失败的原因。 |

### `LivePhotoViewStatics`

支持的平台：iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| isAvailable | `() => boolean` | 确定当前设备是否能够显示实况照片。 |

### `LivePhotoViewType`

支持的平台：iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| startPlayback | (playbackStyle: [PlaybackStyle](./live-photo.md#playbackstyle)) => void | 开始播放实况照片中的视频部分。playbackStyle：[PlaybackStyle](./live-photo.md#playbackstyle)。确定使用哪种播放样式。如果未提供，将播放完整视频。 |
| stopPlayback | `() => void` | 停止播放实况照片中的视频部分。 |

### `PlaybackStyle`

支持的平台：iOS。

字面量类型：`string`

确定播放实况照片时使用的样式。

-   `'hint'` - 播放视频的一小段，提示正在显示实况照片。
-   `'full'` - 播放完整的视频部分。

可接受的值为：`'hint'` | `'full'`
