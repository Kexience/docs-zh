---
source_url: https://docs.expo.dev/versions/latest/sdk/video-thumbnails
source_hash: sha256:aec647dcfbb5b7588faff0ea5bf224d77d8a844c14892e95bcd8e88fc526bbe1
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo VideoThumbnails

一个可以从视频文件生成图片作为缩略图的库。

Android、iOS、tvOS，已包含在 Expo Go 中

推荐版本：~58.0.3

> **[已废弃](https://docs.expo.dev/more/release-statuses.md#deprecated)：** Video Thumbnails 库已废弃，请改用 [`expo-video`](./video.md) 中的 [`generateThumbnailsAsync`](./video.md#generatethumbnailsasynctimes-options)。`expo-video-thumbnails` 不再接受补丁更新，并将在 SDK 59 中移除。

`expo-video-thumbnails` 允许你从视频文件生成图片作为缩略图。

## 安装

```sh
# npm
npx expo install expo-video-thumbnails

# yarn
yarn expo install expo-video-thumbnails

# pnpm
pnpm expo install expo-video-thumbnails

# bun
bun expo install expo-video-thumbnails
```

如果你要在[现有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 用法

```jsx Video Thumbnails
import { useState } from 'react';
import { StyleSheet, Button, View, Image, Text } from 'react-native';
import * as VideoThumbnails from 'expo-video-thumbnails';

export default function App() {
  const [image, setImage] = useState(null);

  const generateThumbnail = async () => {
    try {
      const { uri } = await VideoThumbnails.getThumbnailAsync(
        'https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/BigBuckBunny.mp4',
        {
          time: 15000,
        }
      );
      setImage(uri);
    } catch (e) {
      console.warn(e);
    }
  };

  return (
    <View style={styles.container}>
      <Button onPress={generateThumbnail} title="Generate thumbnail" />
      {image && <Image source={{ uri: image }} style={styles.image} />}
      <Text>{image}</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
    backgroundColor: '#F5FCFF',
  },
  image: {
    width: 200,
    height: 200,
  },
});
```

## API

```js
import * as VideoThumbnails from 'expo-video-thumbnails';
```

## 方法

### `VideoThumbnails.getThumbnailAsync(sourceFilename, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `sourceFilename` | `string` | 视频的 URI，可以是本地或远程地址。 |
| `options`(optional) | [VideoThumbnailsOptions](./video-thumbnails.md#videothumbnailsoptions) | 一个用于定义应如何创建修改后的缩略图的映射。默认值：`{}` |

  

从通过 `sourceFilename` 提供的视频创建图片缩略图。

返回：`Promise<VideoThumbnailsResult>`

返回一个 Promise，其完成值为 [`VideoThumbnailsResult`](./video-thumbnails.md#videothumbnailsresult)。

## 类型

### `VideoThumbnailsOptions`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| headers(optional) | `Record<string, string>` | 当 `sourceFilename` 是远程 URI 时，`headers` 对象会被传入网络请求。 |
| quality(optional) | `number` | 取值在 `0.0` - `1.0` 范围内的数值，用于指定结果图片的质量等级。`1` 表示不压缩（最高质量），`0` 表示最高压缩（最低质量）。 |
| time(optional) | `number` | 提取图片的时间位置，单位为毫秒。 |

### `VideoThumbnailsResult`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| height | `number` | 所创建图片的高度。 |
| uri | `string` | 所创建图片的 URI（可用作 Image/Video 元素的来源）。 |
| width | `number` | 所创建图片的宽度。 |
