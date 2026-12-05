---
source_url: https://docs.expo.dev/versions/latest/sdk/camera
source_hash: sha256:f4634b4386e15a6510d795a8616e7ee6b0e8a76136e0d64cabd9853909137bae
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Camera

一个 React 组件，用于渲染设备前置或后置摄像头的预览。

Android（仅真机）、iOS（仅真机）、Web，已包含在 Expo Go 中

推荐版本：~58.0.14

`expo-camera` 提供一个 React 组件，用于渲染设备前置或后置摄像头的预览。摄像头的缩放、手电筒和闪光灯模式等参数均可调节。使用 `CameraView`，你可以拍照和录制视频，拍摄结果会保存到应用的缓存目录。该组件还能检测出现在预览中的条码。请在真机上运行[示例](./camera.md#usage)，查看这些功能如何协同工作。

## 安装

#### 安装库

```sh
# npm
npx expo install expo-camera

# yarn
yarn expo install expo-camera

# pnpm
pnpm expo install expo-camera

# bun
bun expo install expo-camera
```

如果你要在[现有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

#### 从示例开始

[`with-camera`](https://github.com/expo/examples/tree/master/with-camera) 示例已经安装并配置好了 `expo-camera`：

```sh
# npm
npx create-expo-app --example with-camera

# yarn
yarn create expo-app --example with-camera

# pnpm
pnpm create expo-app --example with-camera

# bun
bun create expo --example with-camera
```

## 在应用配置中配置

如果你在项目中使用 config plugin（[持续原生生成（Continuous Native Generation，CNG）](../../../workflow/continuous-native-generation.md)），就可以通过 `expo-camera` 内置的 [config plugin](https://docs.expo.dev/config-plugins/introduction.md) 来配置它。该插件允许你配置一些无法在运行时设置、需要重新构建应用二进制才能生效的属性。如果你的应用**没有**使用 CNG，则需要手动配置该库。

### 含 config plugin 的 app.json 示例

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-camera",
        {
          "cameraPermission": "Allow $(PRODUCT_NAME) to access your camera",
          "microphonePermission": "Allow $(PRODUCT_NAME) to access your microphone",
          "recordAudioAndroid": true,
          "barcodeScannerEnabled": true
        }
      ]
    ]
  }
}
```

### 可配置属性

| Name | Default | Description |
| --- | --- | --- |
| `cameraPermission` | `"Allow $(PRODUCT_NAME) to access your camera"` | 仅适用于：iOS。用于设置 [`NSCameraUsageDescription`](./camera.md#ios) 权限提示语的字符串。 |
| `microphonePermission` | `"Allow $(PRODUCT_NAME) to access your microphone"` | 仅适用于：iOS。用于设置 [`NSMicrophoneUsageDescription`](./camera.md#ios) 权限提示语的字符串。 |
| `recordAudioAndroid` | `true` | 仅适用于：Android。决定是否在 Android 上启用 `RECORD_AUDIO` 权限的布尔值。 |
| `barcodeScannerEnabled` | `true` | 决定是否启用条码扫描支持的布尔值。在不需要条码扫描时关闭它可以减小应用体积。在 Android 上，该选项仅在 `expo-camera` 从源码构建时生效。[预构建模块](https://docs.expo.dev/guides/prebuilt-expo-modules.md)已经包含条码扫描相关的库。要让该选项生效，请把 `expo-camera` 加入 **package.json** 中的 `buildFromSource`。 |

要本地化 iOS 相机或麦克风权限提示语，请在每个[语言文件](https://docs.expo.dev/guides/localization.md#translating-app-metadata)的 `ios` 对象中添加 `NSCameraUsageDescription` 或 `NSMicrophoneUsageDescription`。把 `cameraPermission` 和 `microphonePermission` 保留为默认值。Expo 会在 prebuild 期间把本地化的值写入 **InfoPlist.strings**。

#### 是否要在现有的 React Native 应用中使用该库？

如果你没有使用持续原生生成（[CNG](../../../workflow/continuous-native-generation.md)）（即你在手动维护原生 **android** 和 **ios** 项目），则需要在原生项目中配置以下权限：

**Android**

-   `expo-camera` 会自动把 `android.permission.CAMERA` 权限添加到项目的 **android/app/src/main/AndroidManifest.xml**。如果你想录制带音频的视频，请加入 `RECORD_AUDIO` 权限：
    
    ```xml
    <!-- Added permission -->
    <uses-permission android:name="android.permission.CAMERA" />
    
    <!-- Only add when recording videos with audio -->
    <uses-permission android:name="android.permission.RECORD_AUDIO" />
    ```
    
-   然后调整 **android/build.gradle** 文件，在所有其他仓库之后添加一个新的 maven 块，如下所示：
    
    ```groovy
    allprojects {
      repositories {
          // * Your other repositories here *
          // * Add a new maven block after other repositories / blocks *
          maven {
              // expo-camera bundles a custom com.google.android:cameraview
              url "$rootDir/../node_modules/expo-camera/android/maven"
          }
      }
    }
    ```
    

**iOS**

-   在项目的 **ios/[app]/Info.plist** 中添加 `NSCameraUsageDescription` 和 `NSMicrophoneUsageDescription` 键：
    
    ```xml
    <key>NSCameraUsageDescription</key>
    <string>Allow $(PRODUCT_NAME) to access your camera</string>
    <key>NSMicrophoneUsageDescription</key>
    <string>Allow $(PRODUCT_NAME) to access your microphone</string>
    ```
    

## 用法

> 同一时间只能有一个 Camera 预览处于活动状态。如果你的应用有多个屏幕，请在屏幕失去焦点时卸载 `Camera` 组件。

```tsx Basic Camera usage
import { CameraView, CameraType, useCameraPermissions } from 'expo-camera';
import { useState } from 'react';
import { Button, StyleSheet, Text, TouchableOpacity, View } from 'react-native';

export default function App() {
  const [facing, setFacing] = useState<CameraType>('back');
  const [permission, requestPermission] = useCameraPermissions();

  if (!permission) {
    // Camera permissions are still loading.
    return <View />;
  }

  if (!permission.granted) {
    // Camera permissions are not granted yet.
    return (
      <View style={styles.container}>
        <Text style={styles.message}>We need your permission to show the camera</Text>
        <Button onPress={requestPermission} title="grant permission" />
      </View>
    );
  }

  function toggleCameraFacing() {
    setFacing(current => (current === 'back' ? 'front' : 'back'));
  }

  return (
    <View style={styles.container}>
      <CameraView style={styles.camera} facing={facing} />
      <View style={styles.buttonContainer}>
        <TouchableOpacity style={styles.button} onPress={toggleCameraFacing}>
          <Text style={styles.text}>Flip Camera</Text>
        </TouchableOpacity>
      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
  },
  message: {
    textAlign: 'center',
    paddingBottom: 10,
  },
  camera: {
    flex: 1,
  },
  buttonContainer: {
    position: 'absolute',
    bottom: 64,
    flexDirection: 'row',
    backgroundColor: 'transparent',
    width: '100%',
    paddingHorizontal: 64,
  },
  button: {
    flex: 1,
    alignItems: 'center',
  },
  text: {
    fontSize: 24,
    fontWeight: 'bold',
    color: 'white',
  },
});
```

### 高级用法

[Camera app 示例](https://github.com/expo/examples/tree/master/with-camera) — 一个完整示例，演示如何拍照并显示照片。使用 TypeScript 编写。

## Web 支持

大多数浏览器都支持某种版本的网页摄像头功能，你可以查看[网页摄像头浏览器支持情况](https://caniuse.com/#feat=stream)。图片 URI 始终以 base64 字符串返回，因为浏览器中无法使用本地文件系统路径。

### Chrome 中的 `iframe` 用法

使用 **Chrome 64 及以上版本**时，如果你在跨域 iframe 中使用网页摄像头，将不会有任何内容渲染。要为 iframe 中的摄像头添加支持，只需在 iframe 元素上添加 `allow="microphone; camera;"` 属性：

```html
<iframe src="..." allow="microphone; camera;">
  <!-- <CameraView /> -->
</iframe>
```

## API

```js
import { CameraView } from 'expo-camera';
```

## 组件

### `CameraView`

支持平台：Android、iOS、Web。

类型：React.[Component](https://react.dev/reference/react/Component)<[CameraViewProps](./camera.md#cameraviewprops)\>

CameraViewProps

### `active`

支持平台：iOS。

可选 • 类型：`boolean` • 默认值：`true`

决定摄像头是否应处于活动状态的布尔值。适用于摄像头可能尚未卸载、但你仍希望停止摄像头会话的场景。

### `animateShutter`

支持平台：Android、iOS、Web。

可选 • 类型：`boolean` • 默认值：`true`

决定是否启用相机快门动画的布尔值。

### `autofocus`

支持平台：iOS。

可选 • 类型：[FocusMode](./camera.md#focusmode) • 默认值：`off`

指定要使用的对焦模式。

### `barcodeScannerSettings`

支持平台：Android、iOS、Web。

可选 • 类型：[BarcodeSettings](./camera.md#barcodesettings)

示例

```tsx
<CameraView
  barcodeScannerSettings={{
    barcodeTypes: ["qr"],
  }}
/>
```

### `enableTorch`

支持平台：Android、iOS、Web。

可选 • 类型：`boolean` • 默认值：`false`

用于启用或禁用手电筒的布尔值。

### `facing`

支持平台：Android、iOS、Web。

可选 • 类型：[CameraType](./camera.md#cameratype) • 默认值：`'back'`

摄像头朝向。使用 `CameraType` 中的一个值。为 `front` 时使用前置摄像头，为 `back` 时使用后置摄像头。

### `flash`

支持平台：Android、iOS、Web。

可选 • 类型：[FlashMode](./camera.md#flashmode) • 默认值：`'off'`

相机闪光灯模式。使用 `FlashMode` 中的一个值。为 `on` 时，拍照会打开设备闪光灯；为 `off` 时不会打开。设置为 `auto` 时会在需要时触发闪光灯。

### `mirror`

支持平台：Android、iOS、Web。

可选 • 类型：`boolean` • 默认值：`false`

决定使用前置摄像头时是否对图像进行镜像处理的布尔值。

### `mode`

支持平台：Android、iOS、Web。

可选 • 类型：[CameraMode](./camera.md#cameramode) • 默认值：`'picture'`

用于选择输出图片还是视频。

### `mute`

支持平台：Android、iOS、Web。

可选 • 类型：`boolean` • 默认值：`false`

如果启用，录制的视频将没有声音。

### `onAvailableLensesChanged`

支持平台：iOS。

可选 • 类型：(event: [AvailableLenses](./camera.md#availablelenses)) => void

当摄像头可用镜头发生变化时调用的回调。

event：[AvailableLenses](./camera.md#availablelenses)

结果对象，包含一个 `lenses` 属性，其值为可用镜头的数组。

### `onBarcodeScanned`

支持平台：Android、iOS、Web。

可选 • 类型：(scanningResult: [BarcodeScanningResult](./camera.md#barcodescanningresult)) => void

成功扫描到条码时调用的回调。回调会收到一个 [`BarcodeScanningResult`](./camera.md#barcodescanningresult) 形状的对象，其中 `type` 表示扫描到的条码类型，`data` 是条码中编码的信息（对于二维码，这通常是一个 URL）。支持的取值参见 [`BarcodeType`](./camera.md#barcodetype)。

### `onCameraReady`

支持平台：Android、iOS、Web。

可选 • 类型：`() => void`

摄像头预览已就绪时调用的回调。

### `onMountError`

支持平台：Android、iOS、Web。

可选 • 类型：(event: [CameraMountError](./camera.md#cameramounterror)) => void

摄像头预览无法启动时调用的回调。

event：[CameraMountError](./camera.md#cameramounterror)

包含 `message` 的错误对象。

### `onRecordingProgress`

支持平台：Android、iOS。

可选 • 类型：(event: [RecordingProgress](./camera.md#recordingprogress)) => void

视频录制过程中反复调用的回调。这些值读取自原生录制器，因此反映的是实际写入磁盘的媒体数据。录制暂停期间不会发送进度事件。默认情况下该回调大约每 500 毫秒触发一次；可通过 `recordAsync` 选项中的 `progressUpdateInterval` 配置频率。

event：[RecordingProgress](./camera.md#recordingprogress)

结果对象，包含已录制的 `duration` 和 `fileSize`，以及在设置了上限时传给 `recordAsync` 的 `maxDuration`。

### `onResponsiveOrientationChanged`

支持平台：iOS。

可选 • 类型：(event: [ResponsiveOrientationChanged](./camera.md#responsiveorientationchanged)) => void

响应式方向发生变化时调用的回调。仅在 `responsiveOrientationWhenOrientationLocked` 为 `true` 时适用。

event：[ResponsiveOrientationChanged](./camera.md#responsiveorientationchanged)

结果对象，包含摄像头更新后的方向。

### `pictureSize`

支持平台：Android、iOS、Web。

可选 • 类型：`string`

一个字符串，表示 [`takePictureAsync`](./camera.md#takepictureasyncoptions) 将拍摄的图片尺寸。可用尺寸可以通过 [`getAvailablePictureSizesAsync`](./camera.md#getavailablepicturesizesasync) 获取。设置该属性会使 `ratio` 属性被忽略，因为宽高比由所选尺寸决定。

### `poster`

支持平台：Web。

可选 • 类型：`string`

摄像头加载期间要显示的图片 URL。

### `ratio`

支持平台：Android。

可选 • 类型：[CameraRatio](./camera.md#cameraratio)

一个字符串，表示预览的宽高比，例如 `4:3` 和 `16:9`。注意：在此设置宽高比会把摄像头预览的 scaleType 从 `FILL` 改为 `FIT`。另外，使用 1:1 时，设备只支持某些尺寸。如果你指定了不支持的尺寸，将使用最接近的受支持比例。

### `responsiveOrientationWhenOrientationLocked`

支持平台：iOS。

可选 • 类型：`boolean`

屏幕方向被锁定时是否允许摄像头响应式调整方向（也就是说，设置为 `true` 时，即使应用或设备方向锁定为竖屏，只要设备横向放置，就会拍摄横屏照片）。

### `selectedLens`

支持平台：iOS。

可选 • 类型：`string`

要使用的镜头的 `deviceType` 标识符。可通过调用 [`getAvailableLensesAsync`](./camera.md#getavailablelensesasync) 或监听 `onAvailableLensesChanged` 回调获取可用镜头，然后传入返回的 `LensInfo` 对象中的 `deviceType` 值。

常见取值包括：

-   `"AVCaptureDeviceTypeBuiltInWideAngleCamera"` - 标准广角镜头
-   `"AVCaptureDeviceTypeBuiltInUltraWideCamera"` - 超广角镜头
-   `"AVCaptureDeviceTypeBuiltInTelephotoCamera"` - 长焦镜头

如果未指定，或指定的值与可用镜头不匹配，则使用当前位置（前置/后置）的默认摄像头。

你可以在 [Apple 文档](https://developer.apple.com/documentation/avfoundation/avcapturedevice/devicetype-swift.struct)中进一步了解设备类型。

示例

```tsx
const lenses = await cameraRef.current.getAvailableLensesAsync();
const ultraWide = lenses.find(l => l.deviceType === 'AVCaptureDeviceTypeBuiltInUltraWideCamera');
if (ultraWide) {
  setSelectedLens(ultraWide.deviceType);
}
```

### `videoBitrate`

支持平台：Android、iOS、Web。

可选 • 类型：`number`

视频录制的码率，单位为比特每秒。注意：在 iOS 上，你必须在使用该选项时于调用 `recordAsync` 的过程中指定视频编解码器。

示例

`10_000_000`

### `videoQuality`

支持平台：Android、iOS、Web。

可选 • 类型：[VideoQuality](./camera.md#videoquality)

指定录制视频的质量。使用 `VideoQuality` 的可取值之一：16:9 分辨率可选 `2160p`、`1080p`、`720p`、`480p`：`Android only`；4:3 可选 `4:3`（尺寸为 640x480）。如果所选质量在设备上不可用，则会选择可用的最高质量。

### `videoStabilizationMode`

支持平台：Android、iOS、Web。

可选 • 类型：[VideoStabilization](./camera.md#videostabilization) • 默认值：`'auto'`

视频录制所使用的视频防抖模式。使用 [`VideoStabilization.<value>`](./camera.md#videostabilization) 中的一个值。你可以在 [Apple 文档](https://developer.apple.com/documentation/avfoundation/avcapturevideostabilizationmode)中进一步了解每种防抖类型。

### `zoom`

支持平台：Android、iOS、Web。

可选 • 类型：`number` • 默认值：`0`

一个 `0` 到 `1` 之间的值，表示设备最大变焦的百分比，其中 `0` 表示不变焦，`1` 表示最大变焦。

#### 继承的属性

-   [ViewProps](https://reactnative.dev/docs/view#props)

## 静态方法

### `dismissScanner()`

支持平台：iOS。

关闭由 `launchScanner` 呈现的扫描器。

> 在 Android 上，扫描到条码后扫描器会自动关闭。

返回：`Promise<void>`

### `getAvailableVideoCodecsAsync()`

支持平台：iOS。

查询设备上可用于视频录制的视频编解码器。

返回：`Promise<VideoCodec[]>`

一个 Promise，解析为表示可用编解码器的字符串列表。

### `isAvailableAsync()`

支持平台：Web。

检查当前设备是否有摄像头。这在 Web 和模拟器场景中很有用。该结果不受 Permissions API（所有平台）或 HTTP 使用情况（在浏览器中）的影响。你仍然需要检查原生权限是否已被授予。

返回：`Promise<boolean>`

### `launchScanner(options)`

支持平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `options`(optional) | [ScanningOptions](./camera.md#scanningoptions) |

  

在 Android 上，我们将使用 [Google 代码扫描器](https://developers.google.com/ml-kit/vision/barcode-scanning/code-scanner)。在 iOS 上，会呈现一个模态视图控制器，使用 iOS 16+ 提供的 [`DataScannerViewController`](https://developer.apple.com/documentation/visionkit/scanning_data_with_the_camera)。

返回：`Promise<void>`

### `onModernBarcodeScanned(listener)`

支持平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `listener` | (event: [ScanningResult](./camera.md#scanningresult)) => void | 成功扫描到条码时以 [ScanningResult](./camera.md#scanningresult) 调用。 |

  

成功扫描到条码时调用 `listener` 函数。回调会收到一个 `ScanningResult` 形状的对象，其中 `type` 表示扫描到的条码类型，`data` 是条码中编码的信息（对于二维码，这通常是一个 URL）。支持的取值参见 [`BarcodeType`](./camera.md#barcodetype)。

返回：`EventSubscription`

### `scanDocumentAsync(options)`

支持平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `options`(optional) | [DocumentScanningOptions](./camera.md#documentscanningoptions) | `DocumentScanningOptions` 的映射对象。 |

  

呈现系统文档扫描器，并在用户保存后返回捕获的页面。在 iOS 上使用 VisionKit 的 [`VNDocumentCameraViewController`](https://developer.apple.com/documentation/visionkit/vndocumentcameraviewcontroller)；在 Android 上使用 [ML Kit 文档扫描器](https://developers.google.com/ml-kit/vision/doc-scanner)。

页面图像和可选的 PDF 会写入应用的缓存目录，因此如果需要长期保留，请用 [`expo-file-system`](./filesystem.md) 把它们复制到永久位置。

返回：`Promise<DocumentScanningResult | null>`

一个 Promise，解析为 [`DocumentScanningResult`](./camera.md#documentscanningresult)；如果用户取消扫描或设备上不支持扫描器，则解析为 `null`。

示例

```ts
const result = await CameraView.scanDocumentAsync({ requestPdf: true });
if (result) {
  console.log(result.pages); // ['file:///.../DocumentScanner/<uuid>.jpg', ...]
  console.log(result.pdfUri); // 'file:///.../DocumentScanner/<uuid>.pdf'
}
```

## 组件方法

### `getAvailableLensesAsync()`

支持平台：iOS。

返回当前所选摄像头的可用镜头。

返回：`Promise<LensInfo[]>`

一个 `LensInfo` 对象数组，既包含稳定的 `deviceType` 标识符，也包含用于显示的 `localizedName`。`deviceType` 可以传给 `selectedLens` 属性。

### `getAvailablePictureSizesAsync()`

支持平台：Android、iOS、Web。

获取设备支持的图片尺寸。

返回：`Promise<string[]>`

返回一个 Promise，解析为表示图片尺寸的字符串数组，可传给 `pictureSize` 属性。该列表在不同 Android 设备上有所不同，但在所有 iOS 设备上都相同。

### `getSupportedFeatures()`

支持平台：Android、iOS、Web。

返回一个对象，包含当前设备摄像头支持的功能。

返回：`{ isModernBarcodeScannerAvailable: boolean, toggleRecordingAsyncAvailable: boolean }`

### `pausePreview()`

支持平台：Android、iOS、Web。

暂停摄像头预览。不推荐在预览暂停时使用 `takePictureAsync`。

返回：`Promise<void>`

### `recordAsync(options)`

支持平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `options`(optional) | [CameraRecordingOptions](./camera.md#camerarecordingoptions) | 一个 `CameraRecordingOptions` 类型的映射对象。 |

  

开始录制视频，视频将保存到缓存目录。视频会旋转以匹配设备方向。录制过程中翻转摄像头会导致录制停止。

返回：`Promise<{ uri: string } | undefined>`

返回一个 Promise，解析为包含视频文件 `uri` 属性的对象，在 iOS 上还包含 `codec` 属性。当调用 `stopRecording`、达到 `maxDuration` 或 `maxFileSize` 之一，或摄像头预览停止时，该 Promise 会返回。

### `resumePreview()`

支持平台：Android、iOS、Web。

恢复摄像头预览。

返回：`Promise<void>`

### `stopRecording()`

支持平台：Android、iOS。

如果有正在进行的录制，则停止录制。

返回：`void`

### `takePictureAsync(optionsWithRef)`

支持平台：Android、iOS、Web。

重载 #1

| Parameter | Type | Description |
| --- | --- | --- |
| `optionsWithRef` | [CameraPictureOptions](./camera.md#camerapictureoptions) & { pictureRef: true } | 一个 `CameraPictureOptions` 形式、并将 `pictureRef` 键设为 `true` 的对象。 |

  

拍照并返回一个引用原生图像实例的对象。

> **注意**：调用该方法前，请确保等待 [`onCameraReady`](./camera.md#oncameraready) 回调。

> **注意：** 请避免在预览暂停时调用该方法。在 Android 上会抛出错误。在 iOS 上，会拍摄当前屏幕上最后一帧的画面。

返回：`Promise<PictureRef>`

返回一个 Promise，解析为 `PictureRef` 类，其中包含基本图像数据，以及对原生图像实例的引用；该引用可以传给其他支持处理这类实例的 Expo 包。

### `takePictureAsync(options)`

支持平台：Android、iOS、Web。

重载 #2

| Parameter | Type | Description |
| --- | --- | --- |
| `options`(optional) | [CameraPictureOptions](./camera.md#camerapictureoptions) | 一个 `CameraPictureOptions` 形式的对象。 |

  

拍照并保存到应用的缓存目录。照片会旋转以匹配设备方向（如果未启用 `options.skipProcessing` 标志），并缩放以匹配预览。

> **注意**：调用该方法前，请确保等待 [`onCameraReady`](./camera.md#oncameraready) 回调。

> **注意：** 请避免在预览暂停时调用该方法。在 Android 上会抛出错误。在 iOS 上，会拍摄当前屏幕上最后一帧的画面。

返回：`Promise<CameraCapturedPicture>`

返回一个 Promise，解析为 `CameraCapturedPicture` 对象，其中 `uri` 在 Android、iOS 上是本地图像文件的 URI，在 Web 上是 base64 字符串（可用作 `Image` 元素的数据源）。`width` 和 `height` 属性指定图像的尺寸。

如果 `base64` 选项为真值，则结果中还包含 `base64`，它是一个以 Base64 表示图像 JPEG 数据的字符串。在它前面加上 `'data:image/jpg;base64,'` 即可得到 data URI，例如可以用作 `Image` 元素的数据源。

如果 `exif` 选项为真值，则结果中还包含 `exif`，它是一个包含图像 EXIF 数据的对象。其属性名是 EXIF 标签，属性的值是这些标签对应的值。

> 在原生平台上，本地图像 URI 是临时的。请使用 [`FileSystem.copy`](./filesystem.md#copydestination-options-1) 生成图像的永久副本。

### `toggleRecordingAsync()`

支持平台：Android、iOS、Web。

暂停或恢复视频录制。仅在存在进行中的录制时生效。在 `iOS` 上，该方法仅在 `iOS` 18 上受支持。

返回：`Promise<void | undefined>`

示例

```ts
const { toggleRecordingAsyncAvailable } = getSupportedFeatures()

return (
 {toggleRecordingAsyncAvailable && (
   <Button title="Toggle Recording" onPress={toggleRecordingAsync} />
 )}
)
```

## Hooks

### `useCameraPermissions(options)`

支持平台：Android、iOS、Web。

| Parameter | Type |
| --- | --- |
| `options`(optional) | `PermissionHookOptions<object>` |

  

检查或请求访问摄像头的权限。该 Hook 同时使用 `requestCameraPermissionsAsync` 和 `getCameraPermissionsAsync` 与权限系统交互。

返回：`[PermissionResponse | null, RequestPermissionMethod<PermissionResponse>, GetPermissionMethod<PermissionResponse>]`

示例

```ts
const [status, requestPermission] = useCameraPermissions();
```

### `useMicrophonePermissions(options)`

支持平台：Android、iOS、Web。

| Parameter | Type |
| --- | --- |
| `options`(optional) | `PermissionHookOptions<object>` |

  

检查或请求访问麦克风的权限。该 Hook 同时使用 `requestMicrophonePermissionsAsync` 和 `getMicrophonePermissionsAsync` 与权限系统交互。

返回：`[PermissionResponse | null, RequestPermissionMethod<PermissionResponse>, GetPermissionMethod<PermissionResponse>]`

示例

```ts
const [status, requestPermission] = Camera.useMicrophonePermissions();
```

## 类

### `CameraNativeModule`

支持平台：Android、iOS、Web。

类型：Class extends [NativeModule](https://docs.expo.dev/versions/v58.0.0/sdk/expo.md#nativemoduletype)<[CameraEvents](./camera.md#cameraevents)\>

CameraNativeModule 属性

### `dismissScanner`

支持平台：Android、iOS、Web。

只读 • 类型：() => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<void\>

### `FlashMode`

支持平台：Android、iOS、Web。

只读 • 类型：Record<keyof [FlashMode](./camera.md#flashmode), CameraNativeProps[flashMode]\>

### `getAvailableVideoCodecsAsync`

支持平台：Android、iOS、Web。

只读 • 类型：() => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[VideoCodec[]](https://docs.expo.dev/versions/latest/sdk/camera.md#videocodec)\>

### `getCameraPermissionsAsync`

支持平台：Android、iOS、Web。

只读 • 类型：() => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<PermissionResponse\>

### `getMicrophonePermissionsAsync`

支持平台：Android、iOS、Web。

只读 • 类型：() => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<PermissionResponse\>

### `isAvailableAsync`

支持平台：Android、iOS、Web。

只读 • 类型：() => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<boolean\>

### `isDocumentScannerAvailable`

支持平台：Android、iOS、Web。

只读 • 类型：`boolean`

### `isModernBarcodeScannerAvailable`

支持平台：Android、iOS、Web。

只读 • 类型：`boolean`

### `launchScanner`

支持平台：Android、iOS、Web。

只读 • 类型：(options?: [ScanningOptions](./camera.md#scanningoptions)) => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<void\>

### `requestCameraPermissionsAsync`

支持平台：Android、iOS、Web。

只读 • 类型：() => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<PermissionResponse\>

### `requestMicrophonePermissionsAsync`

支持平台：Android、iOS、Web。

只读 • 类型：() => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<PermissionResponse\>

### `scanDocumentAsync`

支持平台：Android、iOS、Web。

只读 • 类型：(options?: [DocumentScanningOptions](./camera.md#documentscanningoptions)) => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[DocumentScanningResult](./camera.md#documentscanningresult) | null\>

### `scanFromURLAsync`

支持平台：Android、iOS、Web。

只读 • 类型：(url: string, barcodeTypes?: [BarcodeType[]](https://docs.expo.dev/versions/latest/sdk/camera.md#barcodetype)) => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[BarcodeScanningResult[]](https://docs.expo.dev/versions/latest/sdk/camera.md#barcodescanningresult)\>

### `toggleRecordingAsyncAvailable`

支持平台：Android、iOS、Web。

只读 • 类型：`boolean`

### `Type`

支持平台：Android、iOS、Web。

只读 • 类型：Record<keyof [CameraType](./camera.md#cameratype), CameraNativeProps[facing]\>

### `PictureRef`

支持平台：Android、iOS、Web。

类型：Class extends [SharedRef](https://docs.expo.dev/versions/v58.0.0/sdk/expo.md#sharedreftype)<'image'\>

对图像原生实例的引用。

PictureRef 属性

### `height`

支持平台：Android、iOS、Web。

类型：`number`

图像的高度。

### `nativeRefType`

支持平台：Android、iOS、Web。

类型：`string`

原生引用的类型。

### `width`

支持平台：Android、iOS、Web。

类型：`number`

图像的宽度。

PictureRef 方法

### `savePictureAsync(options)`

支持平台：Android、iOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `options`(optional) | [SavePictureOptions](./camera.md#savepictureoptions) | 定义修改后的图像应如何保存的映射对象。 |

  

把图像保存到文件系统的缓存目录中。

返回：`Promise<PhotoResult>`

## 方法

### `Camera.scanFromURLAsync(url, barcodeTypes)`

支持平台：Android、iOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `url` | `string` | 获取图像的 URL。 |
| `barcodeTypes`(optional) | [BarcodeType[]](https://docs.expo.dev/versions/latest/sdk/camera.md#barcodetype) | 条码类型数组。默认为该平台支持的所有条码类型。注意：iOS 上仅支持二维码。在 Android 上，为获得最佳效果，条码应占据图像的绝大部分区域。 |

  

从给定 URL 的图像中扫描条码。

返回：`Promise<BarcodeScanningResult[]>`

一个可能为空的数组，其中的对象为 `BarcodeScanningResult` 形状，其中 type 表示扫描到的条码类型，data 是条码中编码的信息。

## 接口

### `Subscription`

支持平台：Android、iOS、Web。

一个订阅对象，可方便地从事件发射器中移除事件监听器。

Subscription 方法

### `remove()`

支持平台：Android、iOS、Web。

移除创建该订阅时所对应的事件监听器。调用该函数后，该监听器将不再接收发射器发出的任何事件。

返回：`void`

## 类型

### `AvailableLenses`

支持平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| lenses | [LensInfo[]](https://docs.expo.dev/versions/latest/sdk/camera.md#lensinfo) | - |

### `BarcodeBounds`

支持平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| origin | [BarcodePoint](./camera.md#barcodepoint) | 边界框的原点。 |
| size | [BarcodeSize](./camera.md#barcodesize) | 边界框的尺寸。 |

### `BarcodePoint`

支持平台：Android、iOS、Web。

类型：[Point](./camera.md#point)

这些坐标以摄像头源的坐标空间表示（例如，在使用相机视图时，这些值会按视图的尺寸进行调整）。

### `BarcodeScanningResult`

支持平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| bounds | [BarcodeBounds](./camera.md#barcodebounds) | [`BarcodeBounds`](./camera.md#barcodebounds) 对象。某些情况下 `bounds` 会表示一个空矩形。此外，`bounds` 不一定包围整个条码。对某些类型，它表示扫描器使用的区域。 |
| cornerPoints | [BarcodePoint[]](https://docs.expo.dev/versions/latest/sdk/camera.md#barcodepoint) | 边界框的角点。`cornerPoints` 并非始终可用，可能为空。在 iOS 上，对于 `code39` 和 `pdf417`，不会得到该值。**注意：** 角点的顺序目前在各平台上并不相同。在 Android 上使用 [Google MLKit 的原生顺序](https://developers.google.com/android/reference/com/google/mlkit/vision/barcode/common/Barcode#getCornerPoints\(\))，即 `topLeft`、`topRight`、`bottomRight`、`bottomLeft`。在 iOS 上顺序为 `bottomLeft`、`bottomRight`、`topLeft`、`topRight`。在 Web 上顺序为 `topLeft`、`topRight`、`bottomRight`、`bottomLeft`（与 Android/BarcodeDetector 的顺序一致）。 |
| data | `string` | 条码中编码的解析后的信息。 |
| extra(optional) | `AndroidBarcode` | 支持的平台：Android。特定条码类型返回的额外信息。 |
| type | `string` | 条码类型。 |

### `BarcodeSettings`

支持平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| barcodeTypes | [BarcodeType[]](https://docs.expo.dev/versions/latest/sdk/camera.md#barcodetype) | - |

### `BarcodeSize`

支持平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| height | `number` | 高度值。 |
| width | `number` | 宽度值。 |

### `BarcodeType`

支持平台：Android、iOS、Web。

字面量类型：`string`

可扫描的条码类型。

可接受的值：`'aztec'` | `'ean13'` | `'ean8'` | `'qr'` | `'pdf417'` | `'upc_e'` | `'datamatrix'` | `'code39'` | `'code93'` | `'itf14'` | `'codabar'` | `'code128'` | `'upc_a'`

### `CameraCapturedPicture`

支持平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| base64(optional) | `string` | 图像的 Base64 表示。 |
| exif(optional) | [Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<[MediaTrackSettings](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackSettings)\> \| any | 在 Android 和 iOS 上，该对象可能根据设备和操作系统包含各种字段。在 Web 上，它是 [`MediaTrackSettings`](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackSettings) 字典的部分表示。 |
| format | `'jpg' \| 'png'` | 所捕获图像的格式。 |
| height | `number` | 所捕获图像的高度。 |
| uri | `string` | 在 Web 上，`uri` 的值与 `base64` 相同，因为浏览器中不支持文件系统 URL。 |
| width | `number` | 所捕获图像的宽度。 |

### `CameraEvents`

支持平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| onModernBarcodeScanned | (event: [ScanningResult](./camera.md#scanningresult)) => void | - |

### `CameraMode`

支持平台：Android、iOS、Web。

字面量类型：`string`

可接受的值：`'picture'` | `'video'`

### `CameraMountError`

支持平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| message | `string` | - |

### `CameraOrientation`

支持平台：Android、iOS、Web。

字面量类型：`string`

可接受的值：`'portrait'` | `'portraitUpsideDown'` | `'landscapeLeft'` | `'landscapeRight'`

### `CameraPictureOptions`

支持平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| additionalExif(optional) | `Record<string, any>` | 支持的平台：Android、iOS。为图像包含的额外 EXIF 数据。仅在 `exif` 选项设为 `true` 时有用。键是标准 EXIF 标签名，例如 `UserComment`、`ImageDescription` 或 `GPSLatitude`。原生写入器会忽略任何其他键，且不会报错。Android 只写入 `ExifInterface` 能够识别的标签。iOS 会把值合并进图像的 EXIF 字典，而 ImageIO 只写入它能识别的标签。像 `Address` 这样的自定义键永远不会写入文件。`GPSLatitude` 和 `GPSLongitude` 接受带符号的十进制度数。两个平台都会把它们转换为 EXIF 的 GPS 格式，并设置半球参考标签。 |
| base64(optional) | `boolean` | 是否同时以 Base64 格式包含图像数据。 |
| exif(optional) | `boolean` | 是否同时包含图像的 EXIF 数据。 |
| imageType(optional) | [ImageType](./camera.md#imagetype) | 支持的平台：Web。 |
| isImageMirror(optional) | `boolean` | 支持的平台：Web。 |
| mirror(optional) | `boolean` | 已废弃：请改用 CameraView 的 mirror 属性。支持的平台：Android、iOS。设置为 `true` 时，使用前置摄像头拍摄的输出图像会沿垂直轴翻转。默认值：`false` |
| onPictureSaved(optional) | (picture: [CameraCapturedPicture](./camera.md#cameracapturedpicture)) => void | 图像保存完成后调用的回调。如果设置了该回调，拍照后该方法的 Promise 会立即返回且不带任何数据。它本应包含的数据会传给该回调。如果你不需要在拍照后立即显示或处理照片，这个回调可以让你无需等待保存完成。 |
| pictureRef(optional) | `boolean` | 摄像头是否应返回一个可直接用于 `Image` 组件的图像引用。 |
| quality(optional) | `number` | 指定 `0` 到 `1` 之间的压缩质量。`0` 表示压缩到最小体积，`1` 表示压缩到最高质量。默认值：`1` |
| scale(optional) | `number` | 支持的平台：Web。 |
| shutterSound(optional) | `boolean` | 以编程方式禁用相机快门声音。默认值：`true` |
| skipProcessing(optional) | `boolean` | 如果设为 `true`，摄像头会跳过方向调整，直接返回设备摄像头输出的图像。启用后会丢弃 `quality` 选项（整个处理流程都被跳过）。虽然启用该选项能显著缩短图像交付时间，但可能导致图像在 `Image` 组件中以错误的方向显示（在撰写本文时，它不遵循图像的 EXIF 方向）。注意：启用 skipProcessing 会导致方向不确定。Image 组件不遵循 EXIF 存储的方向信息，这意味着获取到的图像可能显示错误（旋转 90°、180° 或 270°）。不同设备提供不同的方向。例如某些 Sony Xperia 或 Samsung 设备默认不提供方向正确的图像。若要始终获得方向正确的图像，请禁用 skipProcessing 选项。 |

### `CameraRatio`

支持平台：Android、iOS、Web。

字面量类型：`string`

可接受的值：`'4:3'` | `'16:9'` | `'1:1'`

### `CameraRecordingOptions`

支持平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| codec(optional) | [VideoCodec](./camera.md#videocodec) | 支持的平台：iOS。该选项指定录制视频时使用的编解码器。可取值参见 [`VideoCodec`](./camera.md#videocodec)。 |
| maxDuration(optional) | `number` | 视频最长时长，单位为秒。 |
| maxFileSize(optional) | `number` | 视频文件最大体积，单位为字节。 |
| mirror(optional) | `boolean` | 已废弃：请改用 CameraView 的 mirror 属性。如果为 `true`，录制的视频会沿垂直轴翻转。iOS 默认会翻转前置摄像头录制的视频，但你可以通过把该值设为 `true` 将其反转回来。在 Android 上，这由用户设备设置决定。 |
| progressUpdateInterval(optional) | `number` | `onRecordingProgress` 事件的发送频率，单位为秒。小于 `0.1` 的值会被钳制为 `0.1`。默认值：`0.5` |

### `CameraType`

支持平台：Android、iOS、Web。

字面量类型：`string`

可接受的值：`'front'` | `'back'`

### `DocumentScanningOptions`

支持平台：Android、iOS。

| Property | Type | Description |
| --- | --- | --- |
| quality(optional) | `number` | 保存的页面图像的 JPEG 压缩质量，取值在 `0` 到 `1` 之间。`0` 表示压缩到最小体积，`1` 表示压缩到最高质量。在 Android 上无效，因为那里的图像压缩由 ML Kit 扫描器控制。默认值：`1` |
| requestPdf(optional) | `boolean` | 除逐页图像外，是否还生成扫描结果的多页 PDF。默认值：`false` |

### `DocumentScanningResult`

支持平台：Android、iOS。

| Property | Type | Description |
| --- | --- | --- |
| pages | `string[]` | 按顺序排列的 `file://` URI 数组，每个扫描页面图像对应一项。 |
| pdfUri(optional) | `string` | 生成的多页 PDF 的 `file://` URI。仅在 `requestPdf` 为 `true` 时存在。 |

### `FlashMode`

支持平台：Android、iOS、Web。

字面量类型：`string`

相机的闪光灯模式。

-   `off` - 禁用闪光灯。
-   `on` - 每次拍摄都会触发闪光灯。
-   `auto` - 在需要时自动触发闪光灯。
-   `screen` - 使用设备屏幕作为前置摄像头自拍的补光。在 Android 上，这使用 CameraX 专用的屏幕闪光模式。在 iOS 上，这会映射为 'on'，从而自动触发 Retina Flash。

可接受的值：`'off'` | `'on'` | `'auto'` | `'screen'`

### `FocusMode`

支持平台：Android、iOS、Web。

字面量类型：`string`

该选项指定设备上的对焦模式。

-   `on` - 表示设备应自动对焦一次，然后锁定对焦。
-   `off` - 表示设备应在需要时自动对焦。

默认值：`off`

可接受的值：`'on'` | `'off'`

### `ImageType`

支持平台：Android、iOS、Web。

字面量类型：`string`

可接受的值：`'png'` | `'jpg'`

### `LensInfo`

支持平台：Android、iOS、Web。

关于可用摄像头镜头的信息。

| Property | Type | Description |
| --- | --- | --- |
| deviceType | `string` | 稳定的设备类型标识符（例如 `"AVCaptureDeviceTypeBuiltInUltraWideCamera"`）。将该值用于 `selectedLens` 属性。 |
| localizedName | `string` | 镜头的本地化显示名称（例如 `"Back Ultra Wide Camera"`）。用于在 UI 中显示镜头选项。 |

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

由权限获取和请求函数返回的对象。

| Property | Type | Description |
| --- | --- | --- |
| canAskAgain | `boolean` | 表示能否再次向用户请求特定权限。如果不能，则应引导用户前往设置应用来启用或禁用该权限。 |
| expires | `PermissionExpiration` | 决定权限的过期时间。 |
| granted | `boolean` | 一个便捷的布尔值，表示权限是否已授予。 |
| status | [PermissionStatus](./expo.md#permissionstatus) | 决定权限的状态。 |

### `PhotoResult`

支持平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| base64(optional) | `string` | 图像的 Base64 表示。 |
| height | `number` | 图像的高度。 |
| uri | `string` | 修改后图像的 URI（可用作 `Image` 或 `Video` 元素的数据源）。 |
| width | `number` | 图像的宽度。 |

### `Point`

支持平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| x | `number` | - |
| y | `number` | - |

### `RecordingProgress`

支持平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| duration | `number` | 目前已录制媒体的时长，单位为秒。 |
| fileSize | `number` | 目前已录制视频文件的体积，单位为字节。 |
| maxDuration(optional) | `number` | 传给 `recordAsync` 的 `maxDuration`，单位为秒。仅在设置了上限时存在。 |

### `ResponsiveOrientationChanged`

支持平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| orientation | [CameraOrientation](./camera.md#cameraorientation) | - |

### `SavePictureOptions`

支持平台：Android、iOS、Web。

定义修改后的图像应如何保存的映射对象。

| Property | Type | Description |
| --- | --- | --- |
| base64(optional) | `boolean` | 是否同时以 Base64 格式包含图像数据。 |
| metadata(optional) | `Record<string, any>` | 为图像包含的额外元数据。 |
| quality(optional) | `number` | 指定 `0` 到 `1` 之间的压缩质量。`0` 表示压缩到最小体积，`1` 表示压缩到最高质量。 |

### `ScanningOptions`

支持平台：iOS。

| Property | Type | Description |
| --- | --- | --- |
| barcodeTypes | [BarcodeType[]](https://docs.expo.dev/versions/latest/sdk/camera.md#barcodetype) | 要扫描的码类型。 |
| isGuidanceEnabled(optional) | `boolean` | 支持的平台：iOS。诸如“Slow Down”之类的引导文字会显示在实时画面上。默认值：`true` |
| isHighlightingEnabled(optional) | `boolean` | 支持的平台：iOS。表示扫描器是否在识别到的项目周围显示高亮。默认值：`false` |
| isPinchToZoomEnabled(optional) | `boolean` | 支持的平台：iOS。表示用户是否可以使用双指捏合缩放手势。默认值：`true` |

### `ScanningResult`

支持平台：Android、iOS、Web。

类型：[Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<[BarcodeScanningResult](./camera.md#barcodescanningresult), 'bounds' | 'cornerPoints'\>

### `VideoCodec`

支持平台：iOS。

字面量类型：`string`

该选项指定录制视频时使用的编解码器。

可接受的值：`'avc1'` | `'hvc1'` | `'jpeg'` | `'apcn'` | `'ap4h'`

### `VideoQuality`

支持平台：Android、iOS、Web。

字面量类型：`string`

可接受的值：`'2160p'` | `'1080p'` | `'720p'` | `'480p'` | `'4:3'`

### `VideoStabilization`

支持平台：Android、iOS、Web。

字面量类型：`string`

该选项指定录制视频时使用的防抖模式。

-   `off` - 不防抖。
-   `standard` - 标准防抖。
-   `cinematic` - 电影级防抖（提供更激进的防抖效果）。
-   `auto` - 系统自动选择最佳防抖模式。

在 Android 上，`standard`、`cinematic` 和 `auto` 都会启用视频防抖，而 `off` 会禁用。具体采用的防抖方式由设备决定。

可接受的值：`'off'` | `'standard'` | `'cinematic'` | `'auto'`

## 枚举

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

## 权限

### Android

该包会自动把 `CAMERA` 权限添加到你的应用。如果你想录制带音频的视频，必须在 **app.json** 的 [`expo.android.permissions`](../config/app.md#permissions) 数组中包含 `RECORD_AUDIO`。

| Android permission | Description |
| --- | --- |
| `CAMERA` | 访问摄像头设备所必需。 |
| `RECORD_AUDIO` | 允许应用录制音频。 |

### iOS

该库使用以下用途说明键：

| Info.plist key | Description |
| --- | --- |
| `NSCameraUsageDescription` | 向用户说明应用为何需要请求访问设备摄像头的消息。 |
| `NSMicrophoneUsageDescription` | 向用户说明应用为何需要请求访问设备麦克风的消息。 |
