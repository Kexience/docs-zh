---
source_url: https://docs.expo.dev/versions/latest/sdk/imagepicker
source_hash: sha256:6feda202174137b56346321ca23dd0962db8b30a8b07d593a8850e9fa11c88b2
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo ImagePicker

一个提供访问系统 UI 的库，用于从手机相册中选择图片和视频，或用相机拍照。

Android、iOS、Web，已包含在 Expo Go 中

推荐版本：~58.0.10

`expo-image-picker` 提供访问系统 UI 的能力，用于从手机相册中选择图片和视频，或用相机拍照。

## 已知问题

在 iOS 上，当从相册中选取一张图片（通常是[更高分辨率](https://openradar.me/49866214)的图片）时，裁剪后图片的结果在某些情况下会给出错误的裁剪矩形。很遗憾，这个问题源于底层的 `UIImagePickerController`，是 iOS 内置闭源工具中的一个 bug。

## 安装

```sh
# npm
npx expo install expo-image-picker

# yarn
yarn expo install expo-image-picker

# pnpm
pnpm expo install expo-image-picker

# bun
bun expo install expo-image-picker
```

如果你要在[现有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 在应用配置中配置

如果你的项目使用 config plugin（[持续原生生成（CNG）](../../../workflow/continuous-native-generation.md)），就可以通过 `expo-image-picker` 内置的 [config plugin](https://docs.expo.dev/config-plugins/introduction.md) 来配置它。该插件允许你配置各种无法在运行时设置、需要重新构建应用二进制才能生效的属性。如果你的应用**不**使用 CNG，则需要手动配置这个库。

默认情况下，`expo-image-picker` 会在 Android 上添加 `RECORD_AUDIO` 权限。你可以通过在下面的配置中把 `microphonePermission` 设为 false 来移除它。

### 带 config plugin 的 app.json 示例

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-image-picker",
        {
          "photosPermission": "The app accesses your photos to let you share them with your friends.",
          "colors": {
            "cropToolbarColor": "#000000"
          },
          "dark": {
            "colors": {
              "cropToolbarColor": "#000000"
            }
          }
        }
      ]
    ]
  }
}
```

### 可配置属性

| Name | Default | Description |
| --- | --- | --- |
| `photosPermission` | `"Allow $(PRODUCT_NAME) to access your photos"` | 仅适用于：iOS。一个字符串，用于设置 `NSPhotoLibraryUsageDescription` 权限提示信息。 |
| `cameraPermission` | `"Allow $(PRODUCT_NAME) to access your camera"` | 一个字符串，用于设置 `NSCameraUsageDescription` 权限提示信息。如果提供的值为 `false`，那么 `CAMERA` 权限将在 Android 上被阻止。 |
| `microphonePermission` | `"Allow $(PRODUCT_NAME) to access your microphone"` | 一个字符串，用于设置 `NSMicrophoneUsageDescription` 权限提示信息。如果提供的值为 `false`，那么 `RECORD_AUDIO` 权限将在 Android 上被阻止。 |
| `colors` | `undefined` | 仅适用于：Android。一个对象，包含用于自定义浅色模式下图片选择器裁剪 UI 的颜色属性。 |
| `colors.cropToolbarColor` | `#00000000` | 仅适用于：Android。裁剪工具栏背景色的十六进制颜色字符串。 |
| `colors.cropToolbarIconColor` | `#000000` | 仅适用于：Android。裁剪工具栏图标颜色的十六进制颜色字符串。 |
| `colors.cropToolbarActionTextColor` | `#000000` | 仅适用于：Android。裁剪工具栏操作文字颜色的十六进制颜色字符串。 |
| `colors.cropBackButtonIconColor` | `#000000` | 仅适用于：Android。裁剪工具栏返回按钮图标颜色的十六进制颜色字符串。 |
| `colors.cropBackgroundColor` | `#ffffff` | 仅适用于：Android。裁剪界面背景色的十六进制颜色字符串。 |
| `dark.colors` | `{ cropToolbarColor: "#00000000", cropToolbarIconColor: "#ffffff", cropToolbarActionTextColor: "#ffffff", cropBackButtonIconColor: "#ffffff", cropBackgroundColor: "#000000" }` | 仅适用于：Android。一个对象，包含用于自定义深色模式下图片选择器裁剪 UI 的颜色属性。 |

#### 你是在现有的 React Native 应用中使用这个库吗？

如果你没有使用持续原生生成（[CNG](../../../workflow/continuous-native-generation.md)），或者你在手动使用原生 **ios** 项目，那么你需要把 `NSPhotoLibraryUsageDescription`、`NSCameraUsageDescription` 和 `NSMicrophoneUsageDescription` 这几个键添加到 **ios/[app]/Info.plist** 中：

```xml Info.plist
<key>NSPhotoLibraryUsageDescription</key>
<string>Give $(PRODUCT_NAME) permission to save photos</string>
<key>NSCameraUsageDescription</key>
<string>Give $(PRODUCT_NAME) permission to access your camera</string>
<key>NSMicrophoneUsageDescription</key>
<string>Give $(PRODUCT_NAME) permission to use your microphone</string>
```

## 用法

```tsx Image Picker
import { useState } from 'react';
import { Alert, Button, Image, View, StyleSheet } from 'react-native';
import * as ImagePicker from 'expo-image-picker';

export default function ImagePickerExample() {
  const [image, setImage] = useState<string | null>(null);

  const pickImage = async () => {
    // No permissions request is necessary for launching the image library.
    // Manually request permissions for videos on iOS when `allowsEditing` is set to `false`
    // and `videoExportPreset` is `'Passthrough'` (the default), ideally before launching the picker
    // so the app users aren't surprised by a system dialog after picking a video.
    // See "Invoke permissions for videos" sub section for more details.
    const permissionResult = await ImagePicker.requestMediaLibraryPermissionsAsync();

    if (!permissionResult.granted) {
      Alert.alert('Permission required', 'Permission to access the media library is required.');
      return;
    }

    let result = await ImagePicker.launchImageLibraryAsync({
      mediaTypes: ['images', 'videos'],
      allowsEditing: true,
      aspect: [4, 3],
      quality: 1,
    });

    console.log(result);

    if (!result.canceled) {
      setImage(result.assets[0].uri);
    }
  };

  const takePhoto = async () => {
    // Camera access always requires the user's permission.
    // Taking a photo also requires a device with a camera. The iOS Simulator
    // does not have one, so use a physical device to test this button.
    const permissionResult = await ImagePicker.requestCameraPermissionsAsync();

    if (!permissionResult.granted) {
      Alert.alert('Permission required', 'Permission to access the camera is required.');
      return;
    }

    let result = await ImagePicker.launchCameraAsync({
      allowsEditing: true,
      aspect: [4, 3],
      quality: 1,
    });

    console.log(result);

    if (!result.canceled) {
      setImage(result.assets[0].uri);
    }
  };

  return (
    <View style={styles.container}>
      <Button title="Pick an image from camera roll" onPress={pickImage} />
      <Button title="Take a photo" onPress={takePhoto} />
      {image && <Image source={{ uri: image }} style={styles.image} />}
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    alignItems: 'center',
    justifyContent: 'center',
  },
  image: {
    width: 200,
    height: 200,
  },
});
```

运行这个示例并选择一张图片后，你会看到所选图片显示在应用中，控制台里也会输出类似下面的日志：

```json
{
  "assets": [
    {
      "assetId": "C166F9F5-B5FE-4501-9531",
      "base64": null,
      "duration": null,
      "exif": null,
      "fileName": "IMG.HEIC",
      "fileSize": 6018901,
      "height": 3025,
      "type": "image",
      "uri": "file:///data/user/0/host.exp.exponent/cache/cropped1814158652.jpg"
      "width": 3024
    }
  ],
  "canceled": false
}
```

### 为视频请求权限

在 SDK 54 及更高版本中，默认配置会将 `allowsEditing` 保持为 `false`，并将 [`videoExportPreset`](./imagepicker.md#videoexportpreset) 设为 `'Passthrough'`。这些设置会立即返回原始资源（包括 HEIC 和 AVIF 文件），因为选择器跳过了压缩；但 iOS 需要媒体库权限才能访问原始文件，并且会在用户选择视频后立即显示权限对话框。

要避免在用户选择后显示权限对话框，请在**打开选择器之前手动请求媒体库权限**，可以通过 [`requestMediaLibraryPermissionsAsync`](./imagepicker.md#imagepickerrequestmedialibrarypermissionsasyncwriteonly) 或 [`useMediaLibraryPermissions`](./imagepicker.md#usemedialibrarypermissionsoptions)。

### 配合 AWS S3

[AWS 存储示例](https://github.com/expo/examples/tree/master/with-aws-storage-upload) —— 在 with-aws-storage-upload 中可以看到一个使用 AWS 存储的示例。

参见 [Amplify 文档](https://docs.amplify.aws/)中的指南来正确配置你的项目。

### 配合 Firebase

[Firebase 存储示例](https://github.com/expo/examples/tree/master/with-firebase-storage-upload) —— 在 with-firebase-storage-upload 中可以看到一个使用 Firebase 存储的示例。

参见[使用 Firebase](https://docs.expo.dev/guides/using-firebase.md)指南来正确配置你的项目。

## API

```js
import * as ImagePicker from 'expo-image-picker';
```

## Hooks

### `useCameraPermissions(options)`

支持平台：Android、iOS、Web。

| Parameter | Type |
| --- | --- |
| `options`(optional) | `PermissionHookOptions<object>` |

  

检查或请求访问相机的权限。它同时使用 `requestCameraPermissionsAsync` 和 `getCameraPermissionsAsync` 来与权限系统交互。

返回：`[PermissionResponse | null, RequestPermissionMethod<PermissionResponse>, GetPermissionMethod<PermissionResponse>]`

示例

```ts
const [status, requestPermission] = ImagePicker.useCameraPermissions();
```

### `useMediaLibraryPermissions(options)`

支持平台：Android、iOS、Web。

| Parameter | Type |
| --- | --- |
| `options`(optional) | `PermissionHookOptions<{ writeOnly: boolean }>` |

  

检查或请求访问媒体库的权限。它同时使用 `requestMediaLibraryPermissionsAsync` 和 `getMediaLibraryPermissionsAsync` 来与权限系统交互。

返回：`[MediaLibraryPermissionResponse | null, RequestPermissionMethod<MediaLibraryPermissionResponse>, GetPermissionMethod<MediaLibraryPermissionResponse>]`

示例

```ts
const [status, requestPermission] = ImagePicker.useMediaLibraryPermissions();
```

## 方法

### `ImagePicker.getCameraPermissionsAsync()`

支持平台：Android、iOS、Web。

检查用户访问相机的权限。

返回：`Promise<PermissionResponse>`

一个 Promise，解析为 [CameraPermissionResponse](./imagepicker.md#camerapermissionresponse) 类型的对象。

### `ImagePicker.getMediaLibraryPermissionsAsync(writeOnly)`

支持平台：Android、iOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `writeOnly`(optional) | `boolean` | 要请求写入权限还是读写权限。默认值为 `false`。默认值：`false` |

  

检查用户访问照片的权限。

返回：`Promise<MediaLibraryPermissionResponse>`

一个 Promise，解析为 [MediaLibraryPermissionResponse](./imagepicker.md#medialibrarypermissionresponse) 类型的对象。

### `ImagePicker.getPendingResultAsync()`

支持平台：Android、iOS、Web。

Android 系统有时会在 `ImagePicker` 结束后杀掉 `MainActivity`。发生这种情况时，通过 `ImagePicker` 选中的数据就会丢失。不过，你可以调用 `getPendingResultAsync` 取回丢失的数据。你可以在开发者选项中打开 `Don't keep activities` 来测试这个功能。

返回：`Promise<ImagePickerErrorResult | ImagePickerResult | null>`

-   **在 Android 上：** 如果 `ImagePicker` 成功结束，这个 Promise 解析为与 `ImagePicker.launchImageLibraryAsync` 或 `ImagePicker.launchCameraAsync` 中类型完全相同的对象。否则，解析为 [`ImagePickerErrorResult`](./imagepicker.md#imagepickererrorresult) 类型的对象。
-   **在其他平台上：** `null`

### `ImagePicker.launchCameraAsync(options)`

支持平台：Android、iOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `options`(optional) | [ImagePickerOptions](./imagepicker.md#imagepickeroptions) | 一个 `ImagePickerOptions` 对象。默认值：`{}` |

  

显示用相机拍照的系统 UI。需要 `Permissions.CAMERA`。在 Android 和 iOS 10 上还需要 `Permissions.CAMERA_ROLL`。在移动端 Web 上，必须在用户交互（例如按下按钮）中立即调用它，否则浏览器会静默阻止该请求。

> **注意：** 请务必处理 **Android** 上的 `MainActivity` 销毁。参见 [ImagePicker.getPendingResultAsync](./imagepicker.md#imagepickergetpendingresultasync)。**Web 端说明：** 系统 UI 只能在用户激活（例如按下 `Button`）之后显示。因此，比如在 `componentDidMount` 中调用 `launchCameraAsync` **不会**按预期工作。由于平台限制以及各浏览器之间的不一致，浏览器中不会返回 `cancelled` 事件。

返回：`Promise<ImagePickerResult>`

一个 Promise，解析为带有 `canceled` 和 `assets` 字段的对象。当用户取消操作时，`assets` 始终为 `null`，否则它是一个由所选媒体资源组成的数组，其形式为 [`ImagePickerAsset`](./imagepicker.md#imagepickerasset)。

### `ImagePicker.launchImageLibraryAsync(options)`

支持平台：Android、iOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `options`(optional) | [ImagePickerOptions](./imagepicker.md#imagepickeroptions) | 由 [`ImagePickerOptions`](./imagepicker.md#imagepickeroptions) 扩展的对象。默认值：`{}` |

  

显示从手机相册中选择图片或视频的系统 UI。仅在 iOS 10 上需要 `Permissions.MEDIA_LIBRARY`。在移动端 Web 上，必须在用户交互（例如按下按钮）中立即调用它，否则浏览器会静默阻止该请求。

**动画 GIF 支持：** 在 Android 上，如果所选图片是动画 GIF，那么仅当 `quality` 显式设为 `1.0` 且 `allowsEditing` 设为 `false` 时，结果图片才会同样是动画 GIF。否则压缩和/或裁剪工具会取 GIF 的第一帧作为结果返回（在 Android 上结果会是 PNG）。在 iOS 上，质量和裁剪都支持。

> **Web 端说明：** 系统 UI 只能在用户激活（例如按下 `Button`）之后显示。因此，比如在 `componentDidMount` 中调用 `launchImageLibraryAsync` **不会**按预期工作。由于平台限制以及各浏览器之间的不一致，浏览器中不会返回 `cancelled` 事件。

返回：`Promise<ImagePickerResult>`

一个 Promise，解析为带有 `canceled` 和 `assets` 字段的对象。当用户取消操作时，`assets` 始终为 `null`，否则它是一个由所选媒体资源组成的数组，其形式为 [`ImagePickerAsset`](./imagepicker.md#imagepickerasset)。

### `ImagePicker.requestCameraPermissionsAsync()`

支持平台：Android、iOS、Web。

请求用户授予访问相机的权限。它在 Web 上不做任何事，因为不会使用浏览器相机。

返回：`Promise<PermissionResponse>`

一个 Promise，解析为 [CameraPermissionResponse](./imagepicker.md#camerapermissionresponse) 类型的对象。

### `ImagePicker.requestMediaLibraryPermissionsAsync(writeOnly)`

支持平台：Android、iOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `writeOnly`(optional) | `boolean` | 要请求写入权限还是读写权限。默认值为 `false`。默认值：`false` |

  

请求用户授予访问其照片的权限。这个方法在 Web 上不做任何事。

返回：`Promise<MediaLibraryPermissionResponse>`

一个 Promise，解析为 [MediaLibraryPermissionResponse](./imagepicker.md#medialibrarypermissionresponse) 类型的对象。

## 类型

### `CameraPermissionResponse`

支持平台：Android、iOS、Web。

类型：`PermissionResponse`

`expo-modules-core` 导出的 `PermissionResponse` 类型的别名。

### `CropShape`

支持平台：Android、iOS、Web。

字面量类型：`string`

裁剪区域的形状。

可接受的值：`'rectangle'` | `'oval'`

### `DefaultTab`

支持平台：Android。

字面量类型：`string`

图片选择器打开时默认显示的标签页。

-   `'photos'` - 将打开照片/视频标签页。
-   `'albums'` - 将打开相册标签页。

可接受的值：`'photos'` | `'albums'`

### `ImagePickerAsset`

支持平台：Android、iOS、Web。

表示图片选择器或相机返回的资源（图片或视频）。

| Property | Type | Description |
| --- | --- | --- |
| assetId(optional) | `string \| null` | 支持平台：Android、iOS。表示所选图片或视频的唯一 ID（如果是从相册中选择的）。它可以被 [expo-media-library](./media-library.md) 用来管理所选资源。当 ID 不可用或用户只授予了有限的媒体库访问权限时，它可能为 null。在 Android 上，当用户直接浏览文件系统选择照片时，ID 不可用。 |
| base64(optional) | `string \| null` | 当 `base64` 选项为真时，它是所选图片 JPEG 数据的 Base64 编码字符串，否则为 `null`。如果在它前面加上 `'data:image/jpeg;base64,'` 构成 data URI，就可以把它用作 `Image` 元素的 source；例如：参见表格下方的示例 1。 |
| duration(optional) | `number \| null` | 视频长度（毫秒），如果该资源不是视频则为 `null`。 |
| exif(optional) | `Record<string, any> \| null` | 支持平台：Android、iOS。如果 `exif` 选项为真，就会包含 `exif` 字段，它是一个包含图片 EXIF 数据的对象。该对象属性的名字是 EXIF 标签，值是这些标签对应的 EXIF 值。 |
| file(optional) | [File](./filesystem.md#file) | 支持平台：Web。包含所选媒体的 Web `File` 对象。此属性仅适用于 Web，可用于通过 `FormData` 上传到服务器。 |
| fileName(optional) | `string \| null` | 保存此项时优先使用的文件名。当名称不可用或用户只授予了有限的媒体库访问权限时，它可能为 `null`。 |
| fileSize(optional) | `number` | 所选图片或视频的文件大小，以字节为单位。 |
| height | `number` | 图片或视频的高度。如果系统没有提供高度，可能为 `0`。 |
| mimeType(optional) | `string` | 所选资源的 MIME 类型，如果无法确定则为 `null`。 |
| pairedVideoAsset(optional) | [ImagePickerAsset](./imagepicker.md#imagepickerasset) \| null | 支持平台：iOS。包含与图片文件配对的视频信息。只有当启动选择器时 `mediaTypes` 数组中包含 `livePhotos` 媒体类型并且选择了实况照片（Live Photo）时，才会设置此属性。 |
| type(optional) | `'image' \| 'video' \| 'livePhoto' \| 'pairedVideo' \| null` | 资源的类型。`'image'` - 用于图片。`'video'` - 用于视频。`'livePhoto'` - 用于实况照片。（仅 iOS）。`'pairedVideo'` - 用于与照片配对的视频，它们可以组合成实况照片。（仅 iOS）。`null` - 无法确定类型时。这种情况很少见，但在某些 Android ContentProvider 上可能发生。 |
| uri | `string` | 本地图片或视频文件的 URI（就图片而言，可用作 `Image` 元素的 source），`width` 和 `height` 指定媒体的尺寸。 |
| width | `number` | 图片或视频的宽度。如果系统没有提供宽度，可能为 `0`。 |

`base64(optional)` 的示例 1：

```ts
<Image
  source={{ uri: 'data:image/jpeg;base64,' + asset.base64 }}
  style={{ width: 200, height: 200 }}
/>
```

### `ImagePickerCanceledResult`

支持平台：Android、iOS、Web。

表示已取消的选择结果的类型。

| Property | Type | Description |
| --- | --- | --- |
| assets | `null` | `null`，表示请求已被取消。 |
| canceled | `true` | 布尔标志，设为 `true` 表示请求已被取消。 |

### `ImagePickerErrorResult`

支持平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| code | `string` | 错误代码。 |
| exception(optional) | `string` | 导致该错误的异常。 |
| message | `string` | 错误消息。 |

### `ImagePickerOptions`

支持平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| allowsEditing(optional) | `boolean` | 支持平台：Android、iOS。是否在选取图片后显示用于编辑图片的 UI。在 Android 上用户可以裁剪和旋转图片，在 iOS 上只能裁剪。不支持裁剪多张图片——这个选项与 allowsMultipleSelection 互斥。在 iOS 上，如果启用了 allowsMultipleSelection，此选项会被忽略。在 iOS 上裁剪 .bmp 图片会将其转换为 .png。默认值：`false` |
| allowsMultipleSelection(optional) | `boolean` | 支持平台：Android、iOS 14+、Web。是否允许一次选择多个媒体文件。不支持裁剪多张图片——这个选项与 allowsEditing 互斥。如果启用了这个选项，allowsEditing 会被忽略。默认值：`false` |
| aspect(optional) | `[number, number]` | 一个包含两个条目的数组 `[x, y]`，指定在允许用户编辑图片（通过传入 `allowsEditing: true`）时要保持的宽高比。它只在 Android 上适用，因为在 iOS 上裁剪矩形始终是正方形。 |
| base64(optional) | `boolean` | 是否同时以 Base64 格式包含图片数据。 |
| cameraType(optional) | [CameraType](./imagepicker.md#cameratype) | 选择相机朝向类型。`CameraType` 枚举提供两个选项：`front` 表示前置摄像头，`back` 表示后置摄像头。**在 Android 上**，此选项的行为可能因设备上安装的相机应用而异。**在 Web 上**，如果未提供此选项，则出于向后兼容，对内部 input 元素使用 "camera" 作为默认值。默认值：`CameraType.back` |
| defaultTab(optional) | [DefaultTab](./imagepicker.md#defaulttab) | 支持平台：Android。选择图片选择器打开时默认显示的标签页。默认值：`'photos'` |
| exif(optional) | `boolean` | 支持平台：Android、iOS。是否同时包含图片的 EXIF 数据。在 iOS 上，相机场景中的 EXIF 数据不包含 GPS 标签。 |
| legacy(optional) | `boolean` | 支持平台：Android。在 Android 上使用旧版图片选择器。这将允许从用户照片库之外选择媒体。默认值：`false` |
| mediaTypes(optional) | [MediaType](./imagepicker.md#mediatype) \| [MediaType[]](https://docs.expo.dev/versions/latest/sdk/imagepicker.md#mediatype) \| [MediaTypeOptions](./imagepicker.md#mediatypeoptions) | 选择要选取的媒体类型。默认值：`'images'` |
| orderedSelection(optional) | `boolean` | 支持平台：iOS 15+。是否在选中资源时显示数字标记。标记按选择顺序编号。资源随后会按选择它们的确切顺序返回。无论此选项如何，资源都应按选择顺序返回，但禁用此选项时无法保证总是如此。默认值：`false` |
| preferredAssetRepresentationMode(optional) | [UIImagePickerPreferredAssetRepresentationMode](./imagepicker.md#uiimagepickerpreferredassetrepresentationmode) | 支持平台：iOS 14+。选择加载资源时要使用的[首选资源表示模式](https://developer.apple.com/documentation/photokit/phpickerconfigurationassetrepresentationmode)。默认值：`ImagePicker.UIImagePickerPreferredAssetRepresentationMode.Automatic` |
| presentationStyle(optional) | [UIImagePickerPresentationStyle](./imagepicker.md#uiimagepickerpresentationstyle) | 支持平台：iOS。选择[展现样式](https://developer.apple.com/documentation/uikit/uiviewcontroller/1621355-modalpresentationstyle?language=objc)来自定义拍照/录像时的视图。默认值：`ImagePicker.UIImagePickerPresentationStyle.Automatic` |
| quality(optional) | `number` | 支持平台：Android、iOS。指定压缩质量，从 `0` 到 `1`。`0` 表示压缩到较小体积，`1` 表示压缩到最高质量。注意：如果所选图片之前已被压缩过，输出文件的大小可能比原始图片更大。注意：在 iOS 上，如果从相册中选择的是 .bmp 或 .png 图片，此选项会被忽略。默认值：`1.0` |
| selectionLimit(optional) | `number` | 支持平台：Android、iOS 14+。用户最多可以选择的项目数。在启用 `allowsMultipleSelection` 时适用。把值设为 `0` 会把选择上限设为系统支持的最大值。默认值：`0` |
| shape(optional) | [CropShape](./imagepicker.md#cropshape) | 支持平台：Android。指定在允许用户编辑图片（通过传入 `allowsEditing: true`）时裁剪区域的形状。此选项只在 Android 上适用。默认值：`rectangle` |
| shouldDownloadFromNetwork(optional) | `boolean` | 支持平台：iOS。启用后，如果资源未存储在设备本地，允许选择器访问并从 iCloud 或其他远程来源下载媒体。此选项会控制选择器首先尝试的直接资源读取。该读取用于实况照片（Live Photo），以及当 [`videoExportPreset`](./imagepicker.md#videoexportpreset) 设为 `Passthrough` 时的视频。在其他所有情况下，媒体都会自动从 iCloud 下载。注意：对于视频，此选项不会阻止下载。当它被禁用并且因为数据未存储在本地而导致直接读取失败时，选择器会回退到一条较慢的路径，自行从 iCloud 获取该资源。启用此选项即可为此类视频走更快的路径。注意：实况照片也遵守此选项，而且它们没有回退路径。在选取可能未存储在本地的实况照片时请启用它。默认值：`false` |
| videoExportPreset(optional) | [VideoExportPreset](./imagepicker.md#videoexportpreset) | 已废弃：参见 Apple 文档中的 videoExportPreset。支持平台：iOS 11+。指定用于压缩所选视频的预设。默认值：`ImagePicker.VideoExportPreset.Passthrough` |
| videoMaxDuration(optional) | `number` | 录像的最长时长，以秒为单位。设为 `0` 表示不限制。默认为 `0`（无限制）。**在 iOS 上**，当 `allowsEditing` 设为 `true` 时，最长时长限制为 10 分钟。如果指定为 `0` 或未指定值，会自动应用这个限制。**在 Android 上**，此选项的效果取决于已安装相机应用的支持情况。**在 Web 上**此选项没有效果——限制取决于浏览器。 |
| videoQuality(optional) | [UIImagePickerControllerQualityType](./imagepicker.md#uiimagepickercontrollerqualitytype) | 支持平台：iOS。指定录制视频的质量。默认为设备可用的最高质量。默认值：`ImagePicker.UIImagePickerControllerQualityType.High` |

### `ImagePickerResult`

支持平台：Android、iOS、Web。

字面量类型：`union`

表示成功和已取消的选择结果的类型。

可接受的值：[ImagePickerSuccessResult](./imagepicker.md#imagepickersuccessresult) | [ImagePickerCanceledResult](./imagepicker.md#imagepickercanceledresult)

### `ImagePickerSuccessResult`

支持平台：Android、iOS、Web。

表示成功的选择结果的类型。

| Property | Type | Description |
| --- | --- | --- |
| assets | [ImagePickerAsset[]](https://docs.expo.dev/versions/latest/sdk/imagepicker.md#imagepickerasset) | 所选资源的数组。 |
| canceled | `false` | 布尔标志，设为 `false` 表示请求成功。 |

### `MediaLibraryPermissionResponse`

支持平台：Android、iOS、Web。

扩展 `expo-modules-core` 导出的 `PermissionResponse` 类型，包含额外的 iOS 专属字段。

类型：`PermissionResponse` 扩展自：

| Property | Type | Description |
| --- | --- | --- |
| accessPrivileges(optional) | `'all' \| 'limited' \| 'none'` | 表示你的应用是可以访问整个照片库还是只能访问其中一部分。可能的值为：如果用户授予你的应用访问整个照片库的权限，则为 `'all'`。如果用户只授予你的应用访问所选照片的权限（仅在 Android API 34+ 和 iOS 14.0+ 上可用），则为 `'limited'`。如果用户拒绝或尚未授予该权限，则为 `'none'` |

### `MediaType`

支持平台：Android、iOS、Web。

字面量类型：`string`

可以被图片选择器选取的媒体类型。

-   `'images'` - 用于图片。
-   `'videos'` - 用于视频。
-   `'livePhotos'` - 用于实况照片（仅 iOS）。

> 当 `livePhotos` 类型被添加到媒体类型数组并且选择了实况照片时，生成的 `ImagePickerAsset` 会包含未做修改的图片，而 `pairedVideoAsset` 字段会包含与该图片配对的视频资源。当启用 `allowsEditing` 选项时，此选项会被忽略。由于平台限制，实况照片会以原始质量返回，与 `quality` 选项无关。

> 在 Android 或 Web 上，作为媒体类型传入的 `livePhotos` 类型会被忽略。

可接受的值：`'images'` | `'videos'` | `'livePhotos'`

### `PermissionExpiration`

支持平台：Android、iOS、Web。

字面量类型：`union`

权限过期时间。目前所有权限都是永久授予的。

可接受的值：`'never'` | `number`

### `PermissionHookOptions`

支持平台：Android、iOS、Web。

字面量类型：`union`

可接受的值：`PermissionHookBehavior` | `Options`

### `PermissionResponse`

支持平台：Android、iOS、Web。

权限获取和请求函数返回的对象。

| Property | Type | Description |
| --- | --- | --- |
| canAskAgain | `boolean` | 表示是否可以向用户再次请求特定权限。如果不可以，应引导用户到「设置」应用来启用或禁用该权限。 |
| expires | `PermissionExpiration` | 决定权限何时过期。 |
| granted | `boolean` | 一个便捷的布尔值，表示权限是否已授予。 |
| status | [PermissionStatus](./expo.md#permissionstatus) | 决定权限的状态。 |

## 枚举

### `CameraType`

支持平台：Android、iOS、Web。

#### `back`

`CameraType.back = "back"`

后置/背面摄像头。

#### `front`

`CameraType.front = "front"`

前置摄像头

> **已废弃：** 要设置图片选择器中可用的媒体类型，请改用 [`MediaType`](./imagepicker.md#mediatype) 数组。

### `MediaTypeOptions`

支持平台：Android、iOS、Web。

#### `All`

`MediaTypeOptions.All = "All"`

图片和视频。

#### `Images`

`MediaTypeOptions.Images = "Images"`

仅图片。

#### `Videos`

`MediaTypeOptions.Videos = "Videos"`

仅视频。

### `PermissionStatus`

支持平台：Android、iOS、Web。

#### `DENIED`

`PermissionStatus.DENIED = "denied"`

用户已拒绝该权限。

#### `GRANTED`

`PermissionStatus.GRANTED = "granted"`

用户已授予该权限。

#### `UNDETERMINED`

`PermissionStatus.UNDETERMINED = "undetermined"`

用户尚未授予或拒绝该权限。

### `UIImagePickerControllerQualityType`

支持平台：Android、iOS、Web。

#### `High`

`UIImagePickerControllerQualityType.High = 0`

可用的最高分辨率。

#### `Medium`

`UIImagePickerControllerQualityType.Medium = 1`

取决于设备。

#### `Low`

`UIImagePickerControllerQualityType.Low = 2`

取决于设备。

#### `VGA640x480`

`UIImagePickerControllerQualityType.VGA640x480 = 3`

640 × 480

#### `IFrame1280x720`

`UIImagePickerControllerQualityType.IFrame1280x720 = 4`

1280 × 720

#### `IFrame960x540`

`UIImagePickerControllerQualityType.IFrame960x540 = 5`

960 × 540

### `UIImagePickerPreferredAssetRepresentationMode`

支持平台：iOS。

选择器首选的资源表示模式。它的值直接映射到 [`PHPickerConfigurationAssetRepresentationMode`](https://developer.apple.com/documentation/photokit/phpickerconfigurationassetrepresentationmode)。

#### `Automatic`

`UIImagePickerPreferredAssetRepresentationMode.Automatic = "automatic"`

一种表示由系统选择合适的资源表示的模式。

#### `Compatible`

`UIImagePickerPreferredAssetRepresentationMode.Compatible = "compatible"`

一种使用兼容性最好的资源表示的模式。

#### `Current`

`UIImagePickerPreferredAssetRepresentationMode.Current = "current"`

一种在可能时使用当前表示以避免转码的模式。

### `UIImagePickerPresentationStyle`

支持平台：iOS。

选择器的展现样式。它的值直接映射到 [`UIModalPresentationStyle`](https://developer.apple.com/documentation/uikit/uiviewcontroller/1621355-modalpresentationstyle)。

#### `AUTOMATIC`

支持平台：iOS。

`UIImagePickerPresentationStyle.AUTOMATIC = "automatic"`

系统选择的默认展现样式。在较旧的 iOS 版本上，回退到 `WebBrowserPresentationStyle.FullScreen`。

#### `CURRENT_CONTEXT`

`UIImagePickerPresentationStyle.CURRENT_CONTEXT = "currentContext"`

一种选择器显示在应用内容之上的展现样式。

#### `FORM_SHEET`

`UIImagePickerPresentationStyle.FORM_SHEET = "formSheet"`

一种在屏幕中央显示选择器的展现样式。

#### `FULL_SCREEN`

`UIImagePickerPresentationStyle.FULL_SCREEN = "fullScreen"`

一种所展现的选择器覆盖整个屏幕的展现样式。

#### `OVER_CURRENT_CONTEXT`

`UIImagePickerPresentationStyle.OVER_CURRENT_CONTEXT = "overCurrentContext"`

一种选择器显示在应用内容之上的展现样式。

#### `OVER_FULL_SCREEN`

`UIImagePickerPresentationStyle.OVER_FULL_SCREEN = "overFullScreen"`

一种选择器视图覆盖整个屏幕的展现样式。

#### `PAGE_SHEET`

`UIImagePickerPresentationStyle.PAGE_SHEET = "pageSheet"`

一种部分覆盖底层内容的展现样式。

#### `POPOVER`

`UIImagePickerPresentationStyle.POPOVER = "popover"`

一种在弹出视图（popover）中显示选择器的展现样式。

### `VideoExportPreset`

支持平台：Android、iOS、Web。

#### `Passthrough`

`VideoExportPreset.Passthrough = 0`

分辨率：**不变** • 视频压缩：**无** • 音频压缩：**无**

#### `LowQuality`

`VideoExportPreset.LowQuality = 1`

分辨率：**取决于设备** • 视频压缩：**H.264** • 音频压缩：**AAC**

#### `MediumQuality`

`VideoExportPreset.MediumQuality = 2`

分辨率：**取决于设备** • 视频压缩：**H.264** • 音频压缩：**AAC**

#### `HighestQuality`

`VideoExportPreset.HighestQuality = 3`

分辨率：**取决于设备** • 视频压缩：**H.264** • 音频压缩：**AAC**

#### `H264_640x480`

`VideoExportPreset.H264_640x480 = 4`

分辨率：**640 × 480** • 视频压缩：**H.264** • 音频压缩：**AAC**

#### `H264_960x540`

`VideoExportPreset.H264_960x540 = 5`

分辨率：**960 × 540** • 视频压缩：**H.264** • 音频压缩：**AAC**

#### `H264_1280x720`

`VideoExportPreset.H264_1280x720 = 6`

分辨率：**1280 × 720** • 视频压缩：**H.264** • 音频压缩：**AAC**

#### `H264_1920x1080`

`VideoExportPreset.H264_1920x1080 = 7`

分辨率：**1920 × 1080** • 视频压缩：**H.264** • 音频压缩：**AAC**

#### `H264_3840x2160`

`VideoExportPreset.H264_3840x2160 = 8`

分辨率：**3840 × 2160** • 视频压缩：**H.264** • 音频压缩：**AAC**

#### `HEVC_1920x1080`

`VideoExportPreset.HEVC_1920x1080 = 9`

分辨率：**1920 × 1080** • 视频压缩：**HEVC** • 音频压缩：**AAC**

#### `HEVC_3840x2160`

`VideoExportPreset.HEVC_3840x2160 = 10`

分辨率：**3840 × 2160** • 视频压缩：**HEVC** • 音频压缩：**AAC**

## 权限

### Android

以下权限会通过这个库的 **AndroidManifest.xml** 自动添加。

| Android permission | Description |
| --- | --- |
| `CAMERA` | 访问相机设备所必需。 |
| `READ_EXTERNAL_STORAGE` | 允许应用读取外部存储。 |
| `WRITE_EXTERNAL_STORAGE` | 允许应用写入外部存储。 |

### iOS

这个库中的 API 会使用以下用途描述键。

| Info.plist key | Description |
| --- | --- |
| `NSMicrophoneUsageDescription` | 告知用户应用为什么请求访问设备麦克风的消息。 |
| `NSPhotoLibraryUsageDescription` | 告知用户应用为什么请求访问用户照片库的消息。 |
| `NSCameraUsageDescription` | 告知用户应用为什么请求访问设备相机的消息。 |
