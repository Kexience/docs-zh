---
source_url: https://docs.expo.dev/versions/latest/sdk/audio
source_hash: sha256:c5e9b60ceac0934c46bf644d2e5dae44cd2e8cd39863f61ab4161931d3365b68
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Audio (expo-audio)

一个提供 API 以在应用中实现音频播放与录音的库。

Android、iOS、tvOS、Web，已包含在 Expo Go 中

推荐版本：~58.0.12

`expo-audio` 是一个跨平台音频库，用于访问设备的原生音频能力。

[Android 媒体格式支持文档](https://developer.android.com/media/media3/exoplayer/supported-formats) 介绍了在 Android 上使用 Expo Player 时支持的格式。[iOS 音频与视频格式文档](https://developer.apple.com/documentation/coreaudiotypes/audio-format-identifiers) 列出了 Apple 设备支持的媒体格式。

请注意，如果耳机/蓝牙音频设备断开连接，音频会自动停止。

> 如需对音频进行更高级的控制，我们推荐 [React Native Audio API](https://docs.swmansion.com/react-native-audio-api/)。它实现了 Web Audio API，因此你可以构建音频图来合成声音、应用实时效果与滤波器、为可视化分析音频，并以采样级精确的时间安排播放。

## 安装

```sh
# npm
npx expo install expo-audio

# yarn
yarn expo install expo-audio

# pnpm
pnpm expo install expo-audio

# bun
bun expo install expo-audio
```

如果你是在 [现有 React Native 应用](https://docs.expo.dev/bare/overview.md) 中安装，请确保在项目中 [安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 在 app config 中配置

如果你的项目使用 config plugin（配置插件），可以通过 `expo-audio` 内置的 [config plugin](https://docs.expo.dev/config-plugins/introduction.md) 来配置它（[Continuous Native Generation (CNG)](../../../workflow/continuous-native-generation.md)）。该插件允许你配置各种无法在运行时设置、需要重新构建应用二进制文件才能生效的属性。如果你的应用 **不** 使用 CNG，则需要手动配置该库。

### 带 config plugin 的 app.json 示例

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-audio",
        {
          "microphonePermission": "Allow $(PRODUCT_NAME) to access your microphone.",
          "enableBackgroundPlayback": true,
          "enableBackgroundRecording": false
        }
      ]
    ]
  }
}
```

### 可配置属性

| Name | Default | Description |
| --- | --- | --- |
| `microphonePermission` | `"Allow $(PRODUCT_NAME) to access your microphone"` | 仅适用于：iOS。用于设置 `NSMicrophoneUsageDescription` 权限提示信息的字符串。将其设为 `false` 会禁用该权限，此时录音不可用，`getRecordingPermissionsAsync()` 会以 `denied` 状态解析。 |
| `recordAudioAndroid` | `true` | 仅适用于：Android。一个布尔值，决定是否在 Android 上启用 `RECORD_AUDIO` 权限。 |
| `enableBackgroundRecording` | `false` | 一个布尔值，决定是否启用后台音频录制。在 Android 上，这会添加录音前台服务和相关权限，并在录音期间显示常驻通知。在 iOS 上，这会添加 `audio` 后台模式。**注意：** 后台录制会显著影响电池续航。 |
| `enableBackgroundPlayback` | `true` | 一个布尔值，决定是否启用后台音频播放。在 Android 上，这会添加媒体播放前台服务，允许你显示锁屏控件，并且是持续后台播放所必需的。在 iOS 上，这会添加 `audio` 后台模式。 |

## 用法

### 播放声音

```jsx Playing sounds
import { View, StyleSheet, Button } from 'react-native';
import { useAudioPlayer } from 'expo-audio';

const audioSource = require('./assets/Hello.mp3');

export default function App() {
  const player = useAudioPlayer(audioSource);

  return (
    <View style={styles.container}>
      <Button title="Play sound" onPress={() => player.play()} />
      <Button
        title="Replay sound"
        onPress={() => {
          player.seekTo(0);
          player.play();
        }}
      />
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    backgroundColor: '#ecf0f1',
    padding: 10,
  },
});
```

### 录制声音

```jsx Recording sounds
import { useState, useEffect } from 'react';
import { View, StyleSheet, Button, Alert } from 'react-native';
import {
  useAudioRecorder,
  AudioModule,
  RecordingPresets,
  setAudioModeAsync,
  useAudioRecorderState,
} from 'expo-audio';

export default function App() {
  const audioRecorder = useAudioRecorder(RecordingPresets.HIGH_QUALITY);
  const recorderState = useAudioRecorderState(audioRecorder);

  const record = async () => {
    await audioRecorder.prepareToRecordAsync();
    audioRecorder.record();
  };

  const stopRecording = async () => {
    // The recording will be available on `audioRecorder.uri`.
    await audioRecorder.stop();
  };

  useEffect(() => {
    (async () => {
      const status = await AudioModule.requestRecordingPermissionsAsync();
      if (!status.granted) {
        Alert.alert('Permission to access microphone was denied');
      }

      setAudioModeAsync({
        playsInSilentMode: true,
        allowsRecording: true,
        // To record in the background, also set allowsBackgroundRecording: true
        // and enable the enableBackgroundRecording config plugin option.
      });
    })();
  }, []);

  return (
    <View style={styles.container}>
      <Button
        title={recorderState.isRecording ? 'Stop recording' : 'Start recording'}
        onPress={recorderState.isRecording ? stopRecording : record}
      />
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    backgroundColor: '#ecf0f1',
    padding: 10,
  },
});
```

在 Android 和 iOS 上，`expo-audio` 默认将录音保存在应用的缓存目录中。设备存储空间不足时，系统可能会删除缓存文件。若要把新录音保存到更持久的位置，可向 `useAudioRecorder` 或 `prepareToRecordAsync()` 传入 `{ ...RecordingPresets.HIGH_QUALITY, directory: 'document' }`。这会把录音保存在应用的 document 目录下。对于已保存在缓存中的录音，可使用返回的录音 URI 通过 [`expo-file-system`](./filesystem.md) 将其移动。

### 后台播放音频

后台音频播放让应用在切到后台或设备锁屏时仍能继续播放音频。

#### 配置

要启用后台音频播放，请在 [app config](../../../workflow/configuration.md) 中使用 config plugin：

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-audio",
        {
          "enableBackgroundPlayback": true
        }
      ]
    ]
  }
}
```

上述配置会自动配置所需的原生设置：

-   Android 添加 `FOREGROUND_SERVICE` 和 `FOREGROUND_SERVICE_MEDIA_PLAYBACK` 权限。还会在应用的 **AndroidManifest.xml** 中声明媒体播放前台服务（`AudioControlsService`）。
-   iOS 添加 `audio` 的 `UIBackgroundMode` 能力

#### 用法

用 config plugin 配置好应用后，你需要：

1.  **配置音频会话** 以允许后台播放
2.  **启用锁屏控件**（在 Android 上，持续后台播放需要此项）

```jsx
import { View, Button } from 'react-native';
import { useAudioPlayer, setAudioModeAsync } from 'expo-audio';
import { useEffect } from 'react';

export default function AudioPlayerScreen() {
  const audioSource = require('./assets/audio.mp3');
  const player = useAudioPlayer(audioSource);

  useEffect(() => {
    // Configure audio session for background playback
    setAudioModeAsync({
      playsInSilentMode: true,
      shouldPlayInBackground: true,
      interruptionMode: 'doNotMix',
    });
  }, []);

  const handlePlay = () => {
    // Enable lock screen controls with metadata
    player.setActiveForLockScreen(true, {
      title: 'My Audio Title',
      artist: 'Artist Name',
      albumTitle: 'Album Name',
      artworkUrl: 'https://example.com/artwork.jpg', // optional
    });

    // Start playback - this will continue in the background
    player.play();
  };

  const handleStop = () => {
    player.pause();
    // Optionally disable lock screen controls when done
    player.setActiveForLockScreen(false);
  };

  return (
    <View>
      <Button title="Play" onPress={handlePlay} />
      <Button title="Stop" onPress={handleStop} />
    </View>
  );
}
```
Android

> **注意**：在 Android 上，要实现持续后台播放，必须通过 [`setActiveForLockScreen`](./audio.md#setactiveforlockscreenactive-metadata-options) 启用锁屏控件。否则，后台播放约 3 分钟后音频就会停止（系统限制）。请务必正确 [配置 config plugin](./audio.md#configuration-in-app-config)。

-   通知抽屉中会出现带播放控件的媒体通知
-   音频可在后台无限期持续播放
-   用户可以从锁屏和通知中控制播放
-   前台服务在播放期间保持播放不中断
iOS

在 iOS 上，一旦音频会话配置了 `shouldPlayInBackground: true`，音频播放就会在后台无缝继续。锁屏控件是可选的，但它通过在锁屏和控制中心提供播放控件来提升用户体验。

#### 是否在现有 React Native 应用中使用该库？

如果你没有使用 Continuous Native Generation（[CNG](../../../workflow/continuous-native-generation.md)）（即你手动维护原生 **android** 和 **ios** 项目），则需要为后台播放进行以下配置：

-   Android：添加到 **android/app/src/main/AndroidManifest.xml**：
    
    ```xml android/app/src/main/AndroidManifest.xml
    <uses-permission android:name="android.permission.FOREGROUND_SERVICE" />
    <uses-permission android:name="android.permission.FOREGROUND_SERVICE_MEDIA_PLAYBACK" />
    
    <application>
      <!-- Other application components -->
      <service
        android:name="expo.modules.audio.service.AudioControlsService"
        android:exported="false"
        android:foregroundServiceType="mediaPlayback">
        <intent-filter>
          <action android:name="androidx.media3.session.MediaSessionService" />
        </intent-filter>
      </service>
    </application>
    ```
    
-   iOS：添加到 **ios/YourApp/Info.plist**：
    
    ```xml ios/YourApp/Info.plist
    <key>UIBackgroundModes</key>
    <array>
      <string>audio</string>
    </array>
    ```
    

### 后台录制音频

> 后台录制会显著影响电池续航。只有当应用功能确实需要时才启用。

后台音频录制让应用在切到后台或设备锁屏时仍能继续录音。

要启用后台录制，请在 [app config](../../../workflow/configuration.md) 中使用 config plugin：

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-audio",
        {
          "microphonePermission": "Allow $(PRODUCT_NAME) to record audio.",
          "enableBackgroundRecording": true
        }
      ]
    ]
  }
}
```

上述配置会自动配置所需的原生设置：

-   Android 添加 `FOREGROUND_SERVICE`、`FOREGROUND_SERVICE_MICROPHONE` 和 `POST_NOTIFICATIONS` 权限。还会在应用的 **AndroidManifest.xml** 中声明音频录制前台服务。
-   iOS 添加 `audio` 的 `UIBackgroundMode` 能力

#### 是否在现有 React Native 应用中使用该库？

如果你没有使用 Continuous Native Generation（[CNG](../../../workflow/continuous-native-generation.md)）（即你手动维护原生 **android** 和 **ios** 项目），则需要在原生项目中配置以下权限：

-   Android：添加到 **android/app/src/main/AndroidManifest.xml**：
    
    ```xml android/app/src/main/AndroidManifest.xml
    <uses-permission android:name="android.permission.FOREGROUND_SERVICE_MICROPHONE" />
    <uses-permission android:name="android.permission.POST_NOTIFICATIONS" />
    ```
    
-   iOS：添加到 **ios/YourApp/Info.plist**：
    
    ```xml ios/YourApp/Info.plist
    <key>UIBackgroundModes</key>
    <array>
      <string>audio</string>
    </array>
    ```
    

#### 用法

配置好应用后，在运行时通过 [`setAudioModeAsync`](./audio.md#audiosetaudiomodeasyncmode) 启用后台录制：

```jsx
import { setAudioModeAsync, useAudioRecorder, RecordingPresets } from 'expo-audio';

await setAudioModeAsync({
  playsInSilentMode: true,
  allowsRecording: true,
  allowsBackgroundRecording: true,
});

const recorder = useAudioRecorder(RecordingPresets.HIGH_QUALITY);
await recorder.prepareToRecordAsync();
await recorder.record();

// Recording continues in background
```
Android

在 Android 上，后台录制需要前台服务，它会显示一条内容为 "Recording audio" 的常驻通知以及一个停止按钮。录音进行期间该通知无法被关闭，录音停止后会自动消失。

后台录制不需要通知权限。如果用户未授予该权限，录制仍然可用，但通知只会出现在任务管理器中，而不会出现在通知抽屉里。
iOS

在 iOS 上，当应用处于后台或屏幕锁定时，后台录制会无缝继续。除了系统状态栏之外，不会向应用用户显示额外的通知或指示。

### 直接使用 AudioPlayer

大多数情况下，请使用 [`useAudioPlayer`](./audio.md#useaudioplayersource-options) hook 创建 `AudioPlayer` 实例。它会管理播放器的生命周期，并确保在组件卸载时正确释放。但在某些高级用例中，你可能需要创建一个生命周期超出组件的 `AudioPlayer`。此时请使用 [`createAudioPlayer`](./audio.md#audiocreateaudioplayersource-options) 函数。你需要了解这种做法带来的风险，因为当播放器不再需要时，释放 [`release()`](./expo.md#release) 方法由你负责。如果处理不当，这种做法可能导致内存泄漏。

```tsx
import { createAudioPlayer } from 'expo-audio';
const player = createAudioPlayer(audioSource);
```

### Web 使用说明

-   Chrome 上的 MediaRecorder 问题会生成缺少时长元数据的 WebM 文件。[参见这个未关闭的 Chromium issue](https://bugs.chromium.org/p/chromium/issues/detail?id=642012)。
-   MediaRecorder 的编码选项和其他配置在不同浏览器之间并不一致。在应用中使用 [kbumsik/opus-media-recorder](https://github.com/kbumsik/opus-media-recorder) 或 [ai/audio-recorder-polyfill](https://github.com/ai/audio-recorder-polyfill) 之类的 polyfill 会改善体验。传给 `prepareToRecordAsync` 的任何选项都会直接传给 MediaRecorder API，因而也会传给该 polyfill。
-   Web 浏览器要求网站以安全方式提供服务，才能使用麦克风。详见 [MediaDevices `getUserMedia()` 安全性](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getUserMedia#security)。

## API

```js
import { useAudioPlayer, useAudioRecorder } from 'expo-audio';
```

## 常量

### `Audio.RecordingPresets`

支持的平台：Android、iOS、tvOS、Web。

类型：{ HIGH_QUALITY: [RecordingOptions](./audio.md#recordingoptions), LOW_QUALITY: [RecordingOptions](./audio.md#recordingoptions) }

包含 Audio SDK 中实现的两个 `RecordingOptions` 预设示例定义的常量。

#### `HIGH_QUALITY`

```ts
RecordingPresets.HIGH_QUALITY = {
 extension: '.m4a',
  sampleRate: 44100,
  numberOfChannels: 2,
  bitRate: 128000,
  android: {
    outputFormat: 'mpeg4',
    audioEncoder: 'aac',
  },
  ios: {
    outputFormat: IOSOutputFormat.MPEG4AAC,
    audioQuality: AudioQuality.MAX,
    linearPCMBitDepth: 16,
    linearPCMIsBigEndian: false,
    linearPCMIsFloat: false,
  },
  web: {
    mimeType: 'audio/webm',
    bitsPerSecond: 128000,
  },
};
```

#### `LOW_QUALITY`

```ts
RecordingPresets.LOW_QUALITY = {
  extension: '.m4a',
  sampleRate: 44100,
  numberOfChannels: 2,
  bitRate: 64000,
  android: {
    extension: '.3gp',
    outputFormat: '3gp',
    audioEncoder: 'amr_nb',
  },
  ios: {
    audioQuality: AudioQuality.MIN,
    outputFormat: IOSOutputFormat.MPEG4AAC,
    linearPCMBitDepth: 16,
    linearPCMIsBigEndian: false,
    linearPCMIsFloat: false,
  },
  web: {
    mimeType: 'audio/webm',
    bitsPerSecond: 128000,
  },
};
```

## Hooks

### `useAudioPlayer(source, options)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `source`(optional) | [AudioSource](./audio.md#audiosource) | 要加载的音频源。可以是 `require()` 引用的本地资源、远程 URL，或在无初始源时为 null。默认：`null` |
| `options`(optional) | [AudioPlayerOptions](./audio.md#audioplayeroptions) | 音频播放器配置选项。默认：`{}` |

  

创建一个在组件卸载时会自动释放的 `AudioPlayer` 实例。

该 hook 管理播放器的生命周期，确保在不再需要时正确释放。播放器会在创建后立即开始加载音频源。

返回值：`AudioPlayer`

一个由组件生命周期自动管理的 `AudioPlayer` 实例。

示例

```tsx
import { useAudioPlayer } from 'expo-audio';

function MyComponent() {
  const player = useAudioPlayer(require('./sound.mp3'));

  return (
    <Button title="Play" onPress={() => player.play()} />
  );
}
```

示例

```tsx
import { useAudioPlayer } from 'expo-audio';

function MyComponent() {
  const player = useAudioPlayer('https://example.com/audio.mp3', {
    updateInterval: 1000,
    downloadFirst: true,
  });

  return (
    <Button title="Play" onPress={() => player.play()} />
  );
}
```

### `useAudioPlayerStatus(player)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `player` | [AudioPlayer](./audio.md#audioplayer) | 要监控的 `AudioPlayer` 实例。 |

  

为 `AudioPlayer` 提供实时播放状态更新的 hook。

该 hook 会自动订阅播放状态变化并返回当前状态。状态中包含播放状态、当前时间、时长、加载状态等信息。

返回值：`AudioStatus`

包含播放信息的当前 `AudioStatus` 对象。

示例

```tsx
import { useAudioPlayer, useAudioPlayerStatus } from 'expo-audio';

function PlayerComponent() {
  const player = useAudioPlayer(require('./sound.mp3'));
  const status = useAudioPlayerStatus(player);

  return (
    <View>
      <Text>Playing: {status.playing ? 'Yes' : 'No'}</Text>
      <Text>Current Time: {status.currentTime}s</Text>
      <Text>Duration: {status.duration}s</Text>
    </View>
  );
}
```

### `useAudioPlaylist(options)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `options`(optional) | [AudioPlaylistOptions](./audio.md#audioplaylistoptions) | 音频播放列表配置选项，包括初始音源和循环模式。默认：`{}` |

  

创建一个在组件卸载时会自动释放的 `AudioPlaylist` 实例。

该 hook 管理播放列表的生命周期，确保在不再需要时正确释放。音频播放列表让你可以管理一组音频源，并支持无缝（gapless）播放。

返回值：`AudioPlaylist`

一个由组件生命周期自动管理的 `AudioPlaylist` 实例。

示例

```tsx
import { useAudioPlaylist } from 'expo-audio';

function PlaylistPlayer() {
  const playlist = useAudioPlaylist({
    sources: [
      require('./track1.mp3'),
      require('./track2.mp3'),
      'https://example.com/track3.mp3',
    ],
    loop: 'all',
  });

  return (
    <View>
      <Text>Track {playlist.currentIndex + 1} of {playlist.trackCount}</Text>
      <Button title="Previous" onPress={() => playlist.previous()} />
      <Button title={playlist.playing ? 'Pause' : 'Play'} onPress={() => playlist.playing ? playlist.pause() : playlist.play()} />
      <Button title="Next" onPress={() => playlist.next()} />
    </View>
  );
}
```

### `useAudioPlaylistStatus(playlist)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `playlist` | [AudioPlaylist](./audio.md#audioplaylist) | 要监控的 `AudioPlaylist` 实例。 |

  

为 `AudioPlaylist` 提供实时状态更新的 hook。

该 hook 会自动订阅播放列表状态变化并返回当前状态。状态中包含当前曲目、播放状态和播放列表位置等信息。

返回值：`AudioPlaylistStatus`

包含播放列表与播放信息的当前 `AudioPlaylistStatus` 对象。

示例

```tsx
import { useAudioPlaylist, useAudioPlaylistStatus } from 'expo-audio';

function PlaylistStatusDisplay() {
  const playlist = useAudioPlaylist({ sources: [require('./track1.mp3')] });
  const status = useAudioPlaylistStatus(playlist);

  return (
    <View>
      <Text>Track: {status.currentIndex + 1} / {status.trackCount}</Text>
      <Text>Time: {status.currentTime}s / {status.duration}s</Text>
      <Text>Playing: {status.playing ? 'Yes' : 'No'}</Text>
    </View>
  );
}
```

### `useAudioRecorder(options, statusListener)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `options` | [RecordingOptions](./audio.md#recordingoptions) | 录制配置选项，包括格式、质量、采样率等。 |
| `statusListener`(optional) | (status: [RecordingStatus](./audio.md#recordingstatus)) => void | 可选的回调函数，用于接收录音状态更新。 |

  

创建一个用于录制音频的 `AudioRecorder` 实例的 hook。

该 hook 管理录音器的生命周期，确保在不再需要时正确释放。录音器会使用提供的选项自动准备就绪，可用于录制音频。

返回值：`AudioRecorder`

一个由组件生命周期自动管理的 `AudioRecorder` 实例。

示例

```tsx
import { useAudioRecorder, RecordingPresets } from 'expo-audio';

function RecorderComponent() {
  const recorder = useAudioRecorder(
    RecordingPresets.HIGH_QUALITY,
    (status) => console.log('Recording status:', status)
  );

  const startRecording = async () => {
    await recorder.prepareToRecordAsync();
    recorder.record();
  };

  return (
    <Button title="Start Recording" onPress={startRecording} />
  );
}
```

### `useAudioRecorderState(recorder, interval)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `recorder` | [AudioRecorder](./audio.md#audiorecorder) | 要监控的 `AudioRecorder` 实例。 |
| `interval`(optional) | `number` | 轮询录音器状态的频率（毫秒）。默认 500ms。默认：`500` |

  

为 `AudioRecorder` 提供实时录制状态更新的 hook。

该 hook 按固定时间间隔轮询录音器状态并返回当前录制状态。当你需要在不设置状态监听器的情况下监控录音状态时使用它。

返回值：`RecorderState`

包含录制信息的当前 `RecorderState`。

示例

```tsx
import { useAudioRecorder, useAudioRecorderState, RecordingPresets } from 'expo-audio';

function RecorderStatusComponent() {
  const recorder = useAudioRecorder(RecordingPresets.HIGH_QUALITY);
  const state = useAudioRecorderState(recorder);

  return (
    <View>
      <Text>Recording: {state.isRecording ? 'Yes' : 'No'}</Text>
      <Text>Duration: {Math.round(state.durationMillis / 1000)}s</Text>
      <Text>Can Record: {state.canRecord ? 'Yes' : 'No'}</Text>
    </View>
  );
}
```

### `useAudioSampleListener(player, listener)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `player` | [AudioPlayer](./audio.md#audioplayer) | 要从中采样音频的 `AudioPlayer` 实例。 |
| `listener` | (data: [AudioSample](./audio.md#audiosample)) => void | 每个包含波形数据的音频采样都会调用的函数。 |

  

为 `AudioPlayer` 设置音频采样，并用音频数据调用监听器的 hook。

该 hook 会在播放器上启用音频采样（如果支持），并订阅音频采样更新。音频采样提供对音频波形数据的实时访问，可用于可视化或分析。

> **注意：** 音频采样在 Android 上需要 `RECORD_AUDIO` 权限，并且并非所有平台都支持。

返回值：`void`

示例

```tsx
import { useEffect } from 'react';
import { useAudioPlayer, useAudioSampleListener, requestRecordingPermissionsAsync } from 'expo-audio';

function AudioVisualizerComponent() {
  const player = useAudioPlayer(require('./music.mp3'));

  // if required on Android, request recording permissions
  useEffect(() => {
    async function requestPermission() {
      const { granted } = await requestRecordingPermissionsAsync();
      if (granted) {
        console.log("Permission granted");
      }
    }

    requestPermission();
   }, []);

  useAudioSampleListener(player, (sample) => {
    // Use sample.channels array for audio visualization
    console.log('Audio sample:', sample.channels[0].frames);
  });

  return <AudioWaveform player={player} />;
}
```

### `useAudioStream(options)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `options`(optional) | [AudioStreamOptions](./audio.md#audiostreamoptions) |

  

创建一个用于实时 PCM 麦克风采集的原生音频流的 hook。调用 `stream.start()` 开始，调用 `stream.stop()` 结束。需要通过 `requestRecordingPermissionsAsync()` 获得麦克风权限。

返回值：`AudioStreamResult`

## 类

### `AudioPlayer`

支持的平台：Android、iOS、tvOS、Web。

类型：Class extends [SharedObject](https://docs.expo.dev/versions/v58.0.0/sdk/expo.md#sharedobjecttype)<[AudioEvents](./audio.md#audioevents)\>

AudioPlayer 属性

### `currentTime`

支持的平台：Android、iOS、tvOS、Web。

类型：`number`

当前在音频项目中的播放位置，单位为秒。

### `duration`

支持的平台：Android、iOS、tvOS、Web。

类型：`number`

音频的总时长，单位为秒。

### `id`

支持的平台：Android、iOS、tvOS、Web。

类型：`string`

播放器对象的唯一标识符。

### `isAudioSamplingSupported`

支持的平台：Android、iOS、tvOS、Web。

类型：`boolean`

布尔值，表示该平台是否支持音频采样。

### `isBuffering`

支持的平台：Android、iOS、tvOS、Web。

类型：`boolean`

布尔值，表示播放器是否正在缓冲。

### `isLoaded`

支持的平台：Android、iOS、tvOS、Web。

类型：`boolean`

布尔值，表示播放器是否已完成加载。

### `loop`

支持的平台：Android、iOS、tvOS、Web。

类型：`boolean`

布尔值，表示播放器当前是否正在循环播放。

### `muted`

支持的平台：Android、iOS、tvOS、Web。

类型：`boolean`

布尔值，表示播放器当前是否已静音。

### `paused`

支持的平台：Android、iOS、tvOS、Web。

类型：`boolean`

布尔值，表示播放器当前是否已暂停。

### `playbackRate`

支持的平台：Android、iOS、tvOS、Web。

类型：`number`

音频当前的播放速率。它接受的取值因平台而异：

-   **Android**：`0.1` 到 `2.0`
-   **iOS**：`0.0` 到 `2.0`
-   **Web**：遵循浏览器实现

示例

```tsx
import { useAudioPlayer } from 'expo-audio';

export default function App() {
  const player = useAudioPlayer(source);

  // Normal playback speed
  player.playbackRate = 1.0;

  // Slow motion (half speed)
  player.playbackRate = 0.5;

  // Fast playback (1.5x speed)
  player.playbackRate = 1.5;

  // Maximum speed on mobile
  player.playbackRate = 2.0;
}
```

### `playing`

支持的平台：Android、iOS、tvOS、Web。

类型：`boolean`

布尔值，表示播放器当前是否正在播放。

### `shouldCorrectPitch`

支持的平台：Android、iOS、tvOS、Web。

类型：`boolean`

一个布尔值，描述在改变速率时是否进行音高校正。

### `volume`

支持的平台：Android、iOS、tvOS、Web。

类型：`number`

音频当前的音量。

**范围：** `0.0` 到 `1.0`。例如，`0.0` 表示完全静音（0%），`0.5` 是半音量（50%），`1.0` 是满音量（100%）。

示例

```tsx
import { useAudioPlayer } from 'expo-audio';

export default function App() {
  const player = useAudioPlayer(source);

  // Mute the audio
  player.volume = 0.0;

  // Set volume to 50%
  player.volume = 0.5;

  // Set to full volume
  player.volume = 1.0;
}
```

AudioPlayer 方法

### `clearLockScreenControls()`

支持的平台：Android、iOS、tvOS、Web。

如果该播放器当前处于活动状态，将其从锁屏控件中移除。这会清除锁屏的"正在播放"信息。

返回值：`void`

### `pause()`

支持的平台：Android、iOS、tvOS、Web。

暂停播放器。

返回值：`void`

### `play()`

支持的平台：Android、iOS、tvOS、Web。

开始播放音频。

返回值：`void`

### `remove()`

支持的平台：Android、iOS、tvOS、Web。

将播放器从内存中移除以释放资源。

返回值：`void`

### `replace(source)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `source` | [AudioSource](./audio.md#audiosource) |

  

用新的音频源替换当前的音频源。

返回值：`void`

### `seekTo(seconds, toleranceMillisBefore, toleranceMillisAfter)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `seconds` | `number` | 要跳转到的位置。 |
| `toleranceMillisBefore`(optional) | `number` | 允许早于请求的跳转时间点的容差，单位为毫秒。仅 iOS。 |
| `toleranceMillisAfter`(optional) | `number` | 允许晚于请求的跳转时间点的容差，单位为毫秒。仅 iOS。 |

  

将播放跳转到指定的秒数位置。

返回值：`Promise<void>`

### `setActiveForLockScreen(active, metadata, options)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `active` | `boolean` | 该播放器是否应作为锁屏控件的活动播放器。 |
| `metadata`(optional) | [AudioMetadata](./audio.md#audiometadata) | 可选的元数据，用于在锁屏上显示（标题、艺术家、专辑、封面）。 |
| `options`(optional) | [AudioLockScreenOptions](./audio.md#audiolockscreenoptions) | 可选的配置，用于配置锁屏控件。 |

  

将该播放器设为锁屏控件的活动播放器，或将其移除。同一时间只能有一个播放器控制锁屏。

> **注意：** 要让锁屏控件正常工作，必须通过 [`setAudioModeAsync`](./audio.md#audiosetaudiomodeasyncmode) 将 [`interruptionMode`](./audio.md#interruptionmode) 设为 `doNotMix` 或 `doNotMixPersistent`。否则系统可能不会将锁屏控件与你的播放器关联。

返回值：`void`

### `setPlaybackRate(rate, pitchCorrectionQuality)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `rate` | `number` | 音频的播放速率。详细的取值范围参见 [`playbackRate`](./audio.md#playbackrate) 属性。 |
| `pitchCorrectionQuality`(optional) | [PitchCorrectionQuality](./audio.md#pitchcorrectionquality) | 音高校正的质量。 |

  

设置音频当前的播放速率。

返回值：`void`

### `updateLockScreenMetadata(metadata)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `metadata` | [AudioMetadata](./audio.md#audiometadata) | 要显示的元数据（标题、艺术家、专辑、封面）。 |

  

更新该播放器在锁屏上显示的元数据。仅当该播放器当前是锁屏控件的活动播放器时，此方法才会生效。

返回值：`void`

### `AudioPlaylist`

支持的平台：Android、iOS、tvOS、Web。

类型：Class extends [SharedObject](https://docs.expo.dev/versions/v58.0.0/sdk/expo.md#sharedobjecttype)<[AudioPlaylistEvents](./audio.md#audioplaylistevents)\>

AudioPlaylist 属性

### `currentIndex`

支持的平台：Android、iOS、tvOS、Web。

只读 • 类型：`number`

播放列表中当前播放曲目的索引。

### `currentTime`

支持的平台：Android、iOS、tvOS、Web。

类型：`number`

当前播放位置，单位为秒。

### `duration`

支持的平台：Android、iOS、tvOS、Web。

类型：`number`

当前曲目的时长，单位为秒。

### `id`

支持的平台：Android、iOS、tvOS、Web。

类型：`string`

播放列表实例的唯一标识符。

### `isBuffering`

支持的平台：Android、iOS、tvOS、Web。

类型：`boolean`

布尔值，表示播放列表是否正在缓冲。

### `isLoaded`

支持的平台：Android、iOS、tvOS、Web。

类型：`boolean`

布尔值，表示当前曲目是否已完成加载。

### `loop`

支持的平台：Android、iOS、tvOS、Web。

类型：[AudioPlaylistLoopMode](./audio.md#audioplaylistloopmode)

当前的循环模式。

### `muted`

支持的平台：Android、iOS、tvOS、Web。

类型：`boolean`

布尔值，表示播放列表当前是否已静音。

### `playbackRate`

支持的平台：Android、iOS、tvOS、Web。

类型：`number`

当前播放速率（1.0 = 正常速度）。

### `playing`

支持的平台：Android、iOS、tvOS、Web。

类型：`boolean`

布尔值，表示播放列表当前是否正在播放。

### `sources`

支持的平台：Android、iOS、tvOS、Web。

只读 • 类型：[AudioSourceInfo[]](https://docs.expo.dev/versions/latest/sdk/audio.md#audiosourceinfo)

播放列表中当前的音频源。

### `trackCount`

支持的平台：Android、iOS、tvOS、Web。

只读 • 类型：`number`

播放列表中的曲目总数。

### `volume`

支持的平台：Android、iOS、tvOS、Web。

类型：`number`

当前音量（0.0 到 1.0）。

AudioPlaylist 方法

### `add(source)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `source` | [AudioSource](./audio.md#audiosource) | 要添加的音频源。 |

  

在播放列表末尾添加一个曲目。

返回值：`void`

### `clear()`

支持的平台：Android、iOS、tvOS、Web。

清除播放列表中的所有曲目。

返回值：`void`

### `clearLockScreenControls()`

支持的平台：Android、iOS、tvOS、Web。

如果该播放列表当前处于活动状态，将其从锁屏控件中移除。这会清除锁屏的"正在播放"信息。

返回值：`void`

### `destroy()`

支持的平台：Android、iOS、tvOS、Web。

销毁播放列表并释放资源。

返回值：`void`

### `insert(source, index)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `source` | [AudioSource](./audio.md#audiosource) | 要插入的音频源。 |
| `index` | `number` | 插入的位置。 |

  

在播放列表的指定位置插入一个曲目。

返回值：`void`

### `next()`

支持的平台：Android、iOS、tvOS、Web。

跳到播放列表中的下一个曲目。如果已到列表末尾且循环模式为 'all'，则回到第一个曲目。如果循环模式为 'none' 且已到末尾，则不做任何操作。

返回值：`void`

### `pause()`

支持的平台：Android、iOS、tvOS、Web。

暂停播放。

返回值：`void`

### `play()`

支持的平台：Android、iOS、tvOS、Web。

开始播放播放列表中的当前曲目。

返回值：`void`

### `previous()`

支持的平台：Android、iOS、tvOS、Web。

跳到播放列表中的上一个曲目。如果已到列表开头且循环模式为 'all'，则回到最后一个曲目。如果循环模式为 'none' 且已到开头，则不做任何操作。

返回值：`void`

### `remove(index)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `index` | `number` | 要移除的曲目索引。 |

  

按索引从播放列表中移除一个曲目。

返回值：`void`

### `seekTo(seconds)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `seconds` | `number` | 要跳转到的位置。 |

  

将播放跳转到指定的秒数位置。

返回值：`Promise<void>`

### `setActiveForLockScreen(active, metadata, options)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `active` | `boolean` | 该播放列表是否应作为锁屏控件的活动播放列表。 |
| `metadata`(optional) | [AudioMetadata](./audio.md#audiometadata) | 可选的元数据，用于在锁屏上显示（标题、艺术家、专辑、封面）。 |
| `options`(optional) | [AudioLockScreenOptions](./audio.md#audiolockscreenoptions) | 可选的配置，用于配置锁屏控件。 |

  

将音频播放列表设为锁屏控件的活动播放列表，或将其移除。同一时间只能有一个音频播放器或播放列表控制锁屏。

> **注意：** 要让锁屏控件正常工作，必须通过 [`setAudioModeAsync`](./audio.md#audiosetaudiomodeasyncmode) 将 [`interruptionMode`](./audio.md#interruptionmode) 设为 `doNotMix` 或 `doNotMixPersistent`。否则系统可能不会将锁屏控件与你的播放列表关联。

返回值：`void`

### `skipTo(index)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `index` | `number` | 要跳转到的曲目索引。 |

  

按索引跳到播放列表中的指定曲目。

返回值：`void`

### `updateLockScreenMetadata(metadata)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `metadata` | [AudioMetadata](./audio.md#audiometadata) | 要显示的元数据（标题、艺术家、专辑、封面）。 |

  

更新该播放列表在锁屏上显示的元数据。仅当该播放列表当前是锁屏控件的活动播放列表时，此方法才会生效。

返回值：`void`

### `AudioRecorder`

支持的平台：Android、iOS、tvOS、Web。

类型：Class extends [SharedObject](https://docs.expo.dev/versions/v58.0.0/sdk/expo.md#sharedobjecttype)<[RecordingEvents](./audio.md#recordingevents)\>

AudioRecorder 属性

### `currentTime`

支持的平台：Android、iOS、tvOS、Web。

类型：`number`

录音的当前长度，单位为秒。

### `id`

支持的平台：Android、iOS、tvOS、Web。

类型：`string`

录音器对象的唯一标识符。

### `isRecording`

支持的平台：Android、iOS、tvOS、Web。

类型：`boolean`

布尔值，表示录音是否正在进行。

### `uri`

支持的平台：Android、iOS、tvOS、Web。

字面量类型：`union`

录音的 uri。

可接受的值为：`string` | `null`

AudioRecorder 方法

### `getAvailableInputs()`

支持的平台：Android、iOS、tvOS、Web。

返回可用录音输入的列表。只有在 `Recording` 已完成准备后才能调用此方法。

返回值：`RecordingInput[]`

一个 `Promise`，以 `RecordingInput` 对象数组兑现。

### `getCurrentInput()`

支持的平台：Android、iOS、tvOS、Web。

返回当前选中的录音输入。只有在 `Recording` 已完成准备后才能调用此方法。

返回值：`Promise<RecordingInput>`

一个 `Promise`，以一个 `RecordingInput` 对象兑现。

### `getStatus()`

支持的平台：Android、iOS、tvOS、Web。

当前录音的状态。

返回值：`RecorderState`

### `pause()`

支持的平台：Android、iOS、tvOS、Web。

暂停录音。

返回值：`void`

### `prepareToRecordAsync(options)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `options`(optional) | [Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<[RecordingOptions](./audio.md#recordingoptions)\> |

  

准备录音以开始录制。

返回值：`Promise<void>`

### `record(options)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `options`(optional) | [RecordingStartOptions](./audio.md#recordingstartoptions) | 可选的录音配置选项。 |

  

开始录音。

返回值：`void`

> **已废弃：** 请改用 `record({ forDuration: seconds })`。

### `recordForDuration(seconds)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `seconds` | `number` | 停止录音的时间点，单位为秒。 |

  

在指定时间过去后停止录音。

返回值：`void`

### `setInput(inputUid)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `inputUid` | `string` | 某个 `RecordingInput` 的 uid。 |

  

设置当前的录音输入。

返回值：`void`

一个 `Promise`，成功时兑现，失败时拒绝。

> **已废弃：** 请改用 `record({ atTime: seconds })`。

### `startRecordingAtTime(seconds)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `seconds` | `number` | 开始录音的时间点，单位为秒。 |

  

在指定的时间开始录音。

返回值：`void`

### `stop()`

支持的平台：Android、iOS、tvOS、Web。

停止录音。

返回值：`Promise<void>`

### `AudioStream`

支持的平台：Android、iOS、tvOS、Web。

类型：Class extends [SharedObject](https://docs.expo.dev/versions/v58.0.0/sdk/expo.md#sharedobjecttype)<[AudioStreamEvents](./audio.md#audiostreamevents)\>

一个实时从麦克风采集 PCM 音频的原生音频流。

AudioStream 属性

### `channels`

支持的平台：Android、iOS、tvOS、Web。

只读 • 类型：`number`

实际交付的声道数。在 `start()` 之后可用。

### `id`

支持的平台：Android、iOS、tvOS、Web。

类型：`string`

### `isStreaming`

支持的平台：Android、iOS、tvOS、Web。

只读 • 类型：`boolean`

### `sampleRate`

支持的平台：Android、iOS、tvOS、Web。

只读 • 类型：`number`

实际交付的采样率，单位为 Hz。在 `start()` 之后可用。

AudioStream 方法

### `start()`

支持的平台：Android、iOS、tvOS、Web。

开始从麦克风采集音频。需要麦克风权限——请先调用 `requestRecordingPermissionsAsync()`。

返回值：`Promise<void>`

### `startFileRecordingAsync(options)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `options`(optional) | [AudioStreamFileRecordingOptions](./audio.md#audiostreamfilerecordingoptions) | 输出文件的配置。省略时，会在应用的缓存目录中自动生成一个 WAV 文件。 |

  

在继续实时交付缓冲数据的同时，开始把采集到的音频写入文件。文件会立即创建，并且从本次调用完成的那一刻起就是一个有效、可播放的文件。

调用时必须让流处于运行状态——请先调用 `start()`。同一时间只能有一个文件录制处于活动状态；若已有录制正在进行，则会抛出错误。

如果在文件录制进行期间调用了 `stop()`，录制会自动完成收尾，文件仍可通过此处返回的 URI 访问。

返回值：`Promise<{ uri: string }>`

### `stop()`

支持的平台：Android、iOS、tvOS、Web。

停止采集并释放原生音频资源。如果有文件录制正在进行，会先自动完成收尾，然后才释放资源。

返回值：`void`

### `stopFileRecordingAsync()`

支持的平台：Android、iOS。

完成当前的文件录制并返回该录制文件的元数据。如果没有正在进行的文件录制，则抛出错误。

返回值：`Promise<AudioStreamFileRecordingResult>`

## 方法

### `Audio.clearAllPreloadedSources()`

支持的平台：Android、iOS、tvOS、Web。

释放所有已预加载的音频源以释放内存。

返回值：`Promise<void>`

### `Audio.clearPreloadedSource(source)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `source` | [AudioSource](./audio.md#audiosource) | 要释放的音频源。必须与之前传给 `preload()` 的源一致。 |

  

释放指定的已预加载音频源以释放内存。

返回值：`Promise<void>`

### `Audio.createAudioPlayer(source, options)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `source`(optional) | [AudioSource](./audio.md#audiosource) | 要加载的音频源。默认：`null` |
| `options`(optional) | [AudioPlayerOptions](./audio.md#audioplayeroptions) | 音频播放器配置选项。默认：`{}` |

  

创建一个不会自动释放的 `AudioPlayer` 实例。

> 大多数用例应改用 [`useAudioPlayer`](./audio.md#useaudioplayersource-options) hook。更多细节参见 [直接使用 `AudioPlayer`](./audio.md#using-the-audioplayer-directly) 一节。

返回值：`AudioPlayer`

### `Audio.createAudioPlaylist(options)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `options`(optional) | [AudioPlaylistOptions](./audio.md#audioplaylistoptions) | 音频播放列表配置选项。默认：`{}` |

  

创建一个不会自动释放的 `AudioPlaylist` 实例。

> 大多数用例应改用 [`useAudioPlaylist`](./audio.md#useaudioplaylistoptions) hook。

返回值：`AudioPlaylist`

### `Audio.getPreloadedSources()`

支持的平台：Android、iOS、tvOS、Web。

返回当前所有已预加载音频源的 URI。

在 iOS 上，当源被 `useAudioPlayer()`、`createAudioPlayer()` 或 `player.replace()` 使用后，会从该列表中移除。在 Android 和 web 上，源会一直保留，直到通过 `clearPreloadedSource()` / `clearAllPreloadedSources()` 显式清除。

返回值：`Promise<string[]>`

一个 URI 字符串数组，对应当前位于预加载缓存中的音频源。

### `Audio.getRecordingPermissionsAsync()`

支持的平台：Android、iOS、tvOS、Web。

在不请求权限的情况下检查录音权限的当前状态。

该函数返回麦克风访问权限的当前状态，不会触发权限请求对话框。可用它在决定是否调用 `requestRecordingPermissionsAsync()` 之前检查权限。

返回值：`Promise<PermissionResponse>`

一个 Promise，会解析为包含当前权限状态的 `PermissionResponse` 对象。

示例

```tsx
import { getRecordingPermissionsAsync, requestRecordingPermissionsAsync } from 'expo-audio';

const ensureRecordingPermissions = async () => {
  const { status } = await getRecordingPermissionsAsync();

  if (status !== 'granted') {
    // Permission not granted, request it
    const { granted } = await requestRecordingPermissionsAsync();
    return granted;
  }

  return true; // Already granted
};
```

### `Audio.preload(source, options)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `source` | [AudioSource](./audio.md#audiosource) | 要预加载的音频源。可以是 URL 字符串、通过 `require()` 引用的本地资源，或音频源对象。 |
| `options`(optional) | [PreloadOptions](./audio.md#preloadoptions) | 可选的预加载行为配置。默认：`{}` |

  

预加载音频源，以便之后近乎即时地播放。

该方法应在模块作用域中、任何 React 组件渲染之前调用。之后用 `useAudioPlayer()`、`createAudioPlayer()` 或 `player.replace()` 使用该源时，播放启动的延迟会降到最低。

返回值：`Promise<void>`

示例

```tsx
import { preload, useAudioPlayer } from 'expo-audio';

const track1 = 'https://example.com/track1.mp3';
const track2 = 'https://example.com/track2.mp3';

// Preload at module scope — starts buffering immediately
preload(track1);
preload(track2, { preferredForwardBufferDuration: 20 });

export default function App() {
  const player = useAudioPlayer(track1);
  // Playback starts near-instantly because the source was preloaded
  return <Button title="Play" onPress={() => player.play()} />;
}
```

### `Audio.requestNotificationPermissionsAsync()`

支持的平台：Android、iOS、tvOS、Web。

请求在 Android 上发布通知的权限。

在通知栏中显示媒体播放控件需要该权限。该函数仅在 Android 上可用，在其他平台上会抛出错误。

返回值：`Promise<PermissionResponse>`

一个 Promise，会解析为包含权限状态的 `PermissionResponse` 对象。

示例

```tsx
import { requestNotificationPermissionsAsync } from 'expo-audio';

const checkPermissions = async () => {
  const { status, granted } = await requestNotificationPermissionsAsync();

  if (granted) {
    console.log('Notification permission granted');
  } else {
    console.log('Notification permission denied:', status);
  }
};
```

### `Audio.requestRecordingPermissionsAsync()`

支持的平台：Android、iOS、tvOS、Web。

请求从麦克风录制音频的权限。

该函数会提示用户授予麦克风访问权限，音频录制功能需要该权限。在 iOS 上会显示系统权限对话框。在 Android 上会请求 `RECORD_AUDIO` 权限。

返回值：`Promise<PermissionResponse>`

一个 Promise，会解析为包含权限状态的 `PermissionResponse` 对象。

示例

```tsx
import { requestRecordingPermissionsAsync } from 'expo-audio';

const checkPermissions = async () => {
  const { status, granted } = await requestRecordingPermissionsAsync();

  if (granted) {
    console.log('Recording permission granted');
  } else {
    console.log('Recording permission denied:', status);
  }
};
```

### `Audio.setAudioModeAsync(mode)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `mode` | [Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<[AudioMode](./audio.md#audiomode)\> | 部分音频模式配置对象。只有指定的属性会被更新。 |

  

配置全局的音频行为和会话设置。

该函数让你可以控制应用的音频如何与其他应用交互、后台播放行为、音频路由以及中断处理。

返回值：`Promise<void>`

一个 Promise，在音频模式应用完成后兑现。

示例

```tsx
import { setAudioModeAsync } from 'expo-audio';

// Configure audio for background playback with mixing
await setAudioModeAsync({
  playsInSilentMode: true,
  shouldPlayInBackground: true,
  interruptionMode: 'mixWithOthers'
});

// Configure audio for recording
await setAudioModeAsync({
  allowsRecording: true,
  playsInSilentMode: true
});
```

### `Audio.setIsAudioActiveAsync(active)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `active` | `boolean` | 音频是否应处于活动状态（`true`）或禁用状态（`false`）。 |

  

全局启用或禁用音频子系统。

设为 `false` 时，会暂停所有音频播放并阻止新的音频播放。这适用于实现应用级音频控制或响应系统事件。

返回值：`Promise<void>`

一个 Promise，在音频状态更新完成后兑现。

示例

```tsx
import { setIsAudioActiveAsync } from 'expo-audio';

// Disable all audio when app goes to background
const handleAppStateChange = async (nextAppState) => {
  if (nextAppState === 'background') {
    await setIsAudioActiveAsync(false);
  } else if (nextAppState === 'active') {
    await setIsAudioActiveAsync(true);
  }
};
```

## 事件订阅

### `Audio.useAudioSampleListener(player, listener)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `player` | [AudioPlayer](./audio.md#audioplayer) | 要从中采样音频的 `AudioPlayer` 实例。 |
| `listener` | (data: [AudioSample](./audio.md#audiosample)) => void | 每个包含波形数据的音频采样都会调用的函数。 |

  

为 `AudioPlayer` 设置音频采样，并用音频数据调用监听器的 hook。

该 hook 会在播放器上启用音频采样（如果支持），并订阅音频采样更新。音频采样提供对音频波形数据的实时访问，可用于可视化或分析。

> **注意：** 音频采样在 Android 上需要 `RECORD_AUDIO` 权限，并且并非所有平台都支持。

返回值：`void`

示例

```tsx
import { useEffect } from 'react';
import { useAudioPlayer, useAudioSampleListener, requestRecordingPermissionsAsync } from 'expo-audio';

function AudioVisualizerComponent() {
  const player = useAudioPlayer(require('./music.mp3'));

  // if required on Android, request recording permissions
  useEffect(() => {
    async function requestPermission() {
      const { granted } = await requestRecordingPermissionsAsync();
      if (granted) {
        console.log("Permission granted");
      }
    }

    requestPermission();
   }, []);

  useAudioSampleListener(player, (sample) => {
    // Use sample.channels array for audio visualization
    console.log('Audio sample:', sample.channels[0].frames);
  });

  return <AudioWaveform player={player} />;
}
```

## 类型

### `AndroidAudioEncoder`

支持的平台：Android。

字面量类型：`string`

Android 录音的音频编码器选项。

指定在 Android 上编码录制音频时使用的音频编解码器。不同的编码器在质量、压缩率和兼容性上有不同的取舍。

可接受的值为：`'default'` | `'amr_nb'` | `'amr_wb'` | `'aac'` | `'he_aac'` | `'aac_eld'`

### `AndroidOutputFormat`

支持的平台：Android。

字面量类型：`string`

Android 录音的音频输出格式选项。

指定 Android 上录制音频文件的容器格式。不同格式有不同的兼容性和压缩特性。

可接受的值为：`'default'` | `'3gp'` | `'mpeg4'` | `'amrnb'` | `'amrwb'` | `'aac_adts'` | `'mpeg2ts'` | `'webm'`

### `AudioEvents`

支持的平台：Android、iOS、tvOS、Web。

`AudioPlayer` 可以发出的事件类型。

这些事件让你可以监听播放状态的变化并接收实时音频数据。使用 `player.addListener()` 订阅这些事件。

| Property | Type | Description |
| --- | --- | --- |
| audioSampleUpdate | (data: [AudioSample](./audio.md#audiosample)) => void | 当启用了音频采样且有新的采样数据可用时触发。 |
| playbackStatusUpdate | (status: [AudioStatus](./audio.md#audiostatus)) => void | 当播放器状态变化（播放/暂停/跳转/加载等）时触发。 |

> **已废弃：** 请改用 `AudioPlayerOptions`。音频加载行为的选项。

### `AudioLoadOptions`

支持的平台：Android、iOS、tvOS、Web。

类型：[AudioPlayerOptions](./audio.md#audioplayeroptions)

### `AudioLockScreenOptions`

支持的平台：Android、iOS、tvOS、Web。

用于配置锁屏上应显示哪些播放控件的选项。

| Property | Type | Description |
| --- | --- | --- |
| isLiveStream(optional) | `boolean` | 音频是否为直播流。为 `true` 时，锁屏会隐藏时长和进度条，并禁用跳转控件。 |
| showNextTrack(optional) | `boolean` | 是否在锁屏上显示下一曲按钮。 |
| showPreviousTrack(optional) | `boolean` | 是否在锁屏上显示上一曲按钮。 |
| showSeekBackward(optional) | `boolean` | 是否在锁屏上显示后退按钮。 |
| showSeekForward(optional) | `boolean` | 是否在锁屏上显示快进按钮。 |

### `AudioMetadata`

支持的平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| albumTitle(optional) | `string` | - |
| artist(optional) | `string` | - |
| artworkUrl(optional) | `string` | - |
| title(optional) | `string` | - |

### `AudioMode`

支持的平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| allowsBackgroundRecording(optional) | `boolean` | 支持的平台：Android、iOS。应用切到后台时是否应继续录音。默认：`false` |
| allowsRecording(optional) | `boolean` | 支持的平台：iOS。音频会话是否允许录音。默认：`false` |
| interruptionMode(optional) | [InterruptionMode](./audio.md#interruptionmode) | 决定音频会话如何与其他音频会话交互。`'doNotMix'`：请求短暂的独占音频焦点。其他应用会暂停它们的音频，并可能在你的应用不再需要焦点时恢复。`'doNotMixPersistent'`：请求持久的独占音频焦点。其他应用会暂停它们的音频，且不应在你的应用不再需要焦点时自动恢复。`'duckOthers'`：请求带闪避（ducking）的音频焦点。其他应用会降低音量但继续播放。`'mixWithOthers'`：音频与其他应用一起播放，不会打断它们。在 Android 上，这意味着不请求音频焦点。最适合音效、UI 反馈或短音频片段。注意：doNotMixPersistent 本身不会在播放停止后让音频会话保持活动。将 keepAudioSessionActive 设为 true 可保持其活动。默认：`'mixWithOthers'` |
| interruptionModeAndroid(optional) | [InterruptionModeAndroid](./audio.md#interruptionmodeandroid) | 已废弃：请改用 interruptionMode，它现在在两个平台上都有效。支持的平台：Android。决定 Android 上音频会话如何与其他会话交互。 |
| playsInSilentMode(optional) | `boolean` | 决定设备处于静音模式时是否允许音频播放。在 Android 上，当为 `false` 时，若铃声模式为静音或振动，播放会被抑制。默认：`true` |
| shouldPlayInBackground(optional) | `boolean` | 应用切到后台时音频会话是否保持活动。注意：在 Android 上，要实现持续后台播放，必须通过 setActiveForLockScreen 启用锁屏控件。否则，后台播放约 3 分钟后音频就会停止（系统限制）。请务必同时正确配置 config-plugin。默认：`false` |
| shouldRouteThroughEarpiece(optional) | `boolean` | 音频是否应通过听筒输出。在 iOS 上，仅当 `allowsRecording` 为 `true` 时（即音频会话类别为 `.playAndRecord`）才生效。为 `false`（默认值）时，音频通过扬声器输出。默认：`false` |

### `AudioPlayerOptions`

支持的平台：Android、iOS、tvOS、Web。

用于配置音频播放器行为的选项。

| Property | Type | Description |
| --- | --- | --- |
| allowsExternalPlayback(optional) | `boolean` | 支持的平台：iOS。播放器是否可以切换到 AirPlay 的外部播放模式。在该模式下，iOS 会把媒体 URL 直接发送到 AirPlay 设备，本地播放器只向其发送播放命令。设为 `false` 可让本地播放器保持控制权。音频仍会通过音频会话路由到 AirPlay 设备，播放通知（包括循环播放）也继续有效。默认：`true` |
| crossOrigin(optional) | `'anonymous' \| 'use-credentials'` | 支持的平台：Web。决定 web 上底层原生视图使用的 [跨源策略](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/crossorigin)。如果为 `undefined`（默认值），则完全不使用 CORS。若设为 `'anonymous'`，音频将在启用 CORS 的情况下加载。注意，启用 CORS 后，取决于 CDN 设置，某些音频可能无法播放。如果遇到问题，可考虑调整 `crossOrigin` 属性。默认：`undefined` |
| downloadFirst(optional) | `boolean` | 支持的平台：Android、iOS、Web。如果设为 `true`，系统会在加载前尝试把资源下载到设备上。该值默认为 `false`。适用于：来自 `require('path/to/file')` 的本地资源。远程 HTTP/HTTPS URL。资源对象。启用后，可确保音频文件在开始播放前完整下载。这可以提升播放性能并减少缓冲，尤其在用户同时管理多个音频播放器时。在 Android 和 iOS 上，这会在播放开始前把音频文件下载到设备的 tmp 目录。系统会自行决定何时清除该文件。在 web 上，这会把音频文件下载到用户设备的内存中，并使其可供用户播放。通常在页面重新加载后或内存紧张时，系统会清除内存中的该文件。在 web 上，CORS 限制会应用于 blob URL，因此你需要确保服务器返回 `Access-Control-Allow-Origin` 头。 |
| keepAudioSessionActive(optional) | `boolean` | 支持的平台：Android、iOS。如果设为 `true`，当该播放器暂停或播放结束时，音频会话（iOS）或音频焦点（Android）将保持活动。在 iOS 上，`AVAudioSession` 保持活动。在 Android 上，播放器已获取的音频焦点会被保留。在与其他音频混合的模式下，Android 不会请求音频焦点，但如果之后的音频模式变更导致焦点被获取，播放器会保留该焦点。注意：如有需要，可以使用 setIsAudioActiveAsync(false) 手动停用音频并释放焦点。默认：`false` |
| preferredForwardBufferDuration(optional) | `number` | 支持的平台：Android、iOS。播放器应在当前播放位置之前缓冲的时长，单位为秒。值越大播放越稳定，但会占用更多内存/网络流量。**iOS**：映射到 `AVPlayerItem.preferredForwardBufferDuration`。值为 `0` 时由系统决定。**Android**：配置 ExoPlayer 的 `DefaultLoadControl` 最大缓冲时长。**Web**：不适用（由浏览器管理缓冲）。默认：`0 (system default)` |
| updateInterval(optional) | `number` | 支持的平台：Android、iOS、Web。发出播放状态更新的频率（毫秒）。默认 500ms。默认：`500ms`。示例 参见下表下方的示例 1。 |

`updateInterval(optional)` 的示例 1：

```tsx
import { useAudioPlayer } from 'expo-audio';

export default function App() {
  const player = useAudioPlayer(source);

  // High-frequency updates for smooth progress bars
  const player = useAudioPlayer(source, { updateInterval: 100 });

  // Standard updates (default behavior)
  const player = useAudioPlayer(source, { updateInterval: 500 });

  // Low-frequency updates for better performance
  const player = useAudioPlayer(source, { updateInterval: 1000 });
}
```

### `AudioPlaylistEvents`

支持的平台：Android、iOS、tvOS、Web。

`AudioPlaylist` 可以发出的事件类型。

这些事件让你可以监听播放列表播放状态的变化。使用 `playlist.addListener()` 订阅这些事件。

| Property | Type | Description |
| --- | --- | --- |
| playlistStatusUpdate | (status: [AudioPlaylistStatus](./audio.md#audioplayliststatus)) => void | 当播放列表的状态变化（播放/暂停/跳转/加载/切换曲目）时触发。 |
| trackChanged | `(data: { currentIndex: number, previousIndex: number }) => void` | 当当前曲目变化（下一曲/上一曲/跳转）时触发。 |

### `AudioPlaylistLoopMode`

支持的平台：Android、iOS、tvOS、Web。

字面量类型：`string`

音频播放列表播放的循环模式。

-   `'none'`：不循环。播放完最后一个曲目后停止。
-   `'single'`：无限循环当前曲目。
-   `'all'`：循环整个播放列表，最后一个曲目之后回到第一个。

可接受的值为：`'none'` | `'single'` | `'all'`

### `AudioPlaylistOptions`

支持的平台：Android、iOS、tvOS、Web。

用于配置音频播放列表的选项。

| Property | Type | Description |
| --- | --- | --- |
| crossOrigin(optional) | `'anonymous' \| 'use-credentials'` | 支持的平台：Web。设置用于播放的 `<audio>` 元素上的 `crossOrigin` 属性。当你需要访问音频数据时，对启用 CORS 的音频文件必需。默认：`undefined` |
| loop(optional) | [AudioPlaylistLoopMode](./audio.md#audioplaylistloopmode) | 播放列表的循环模式。`'none'`：不循环（默认）。`'single'`：循环当前曲目。`'all'`：循环整个播放列表。默认：`'none'` |
| sources(optional) | [AudioSource[]](https://docs.expo.dev/versions/latest/sdk/audio.md#audiosource) | 要添加到播放列表的初始音源。每个源可以是本地资源、远程 URL 或 null。默认：`[]` |
| updateInterval(optional) | `number` | 发出播放状态更新的频率（毫秒）。默认 500ms。默认：`500` |

### `AudioPlaylistStatus`

支持的平台：Android、iOS、tvOS、Web。

音频播放列表的状态信息。

| Property | Type | Description |
| --- | --- | --- |
| currentIndex | `number` | 播放列表中当前播放曲目的索引。 |
| currentTime | `number` | 当前播放位置，单位为秒。 |
| didJustFinish | `boolean` | 当前曲目是否刚刚播放结束。 |
| duration | `number` | 当前曲目的总时长，单位为秒。 |
| id | `string` | 播放列表实例的唯一标识符。 |
| isBuffering | `boolean` | 播放器是否正在缓冲。 |
| isLoaded | `boolean` | 当前曲目是否已完成加载。 |
| loop | [AudioPlaylistLoopMode](./audio.md#audioplaylistloopmode) | 当前的循环模式。 |
| muted | `boolean` | 播放器是否已静音。 |
| playbackRate | `number` | 当前播放速率（1.0 = 正常速度）。 |
| playing | `boolean` | 播放器当前是否正在播放。 |
| trackCount | `number` | 播放列表中的曲目总数。 |
| volume | `number` | 当前音量级别（0.0 到 1.0）。 |

### `AudioSample`

支持的平台：Android、iOS、tvOS、Web。

表示一个包含所有音频声道波形数据的单个音频采样。

当在 `AudioPlayer` 上启用音频采样时，会实时提供音频采样。每个采样包含所有声道的原始 PCM 音频数据（单声道有 1 个声道，立体声有 2 个）。这些数据可用于音频可视化、分析或处理。

| Property | Type | Description |
| --- | --- | --- |
| channels | [AudioSampleChannel[]](https://docs.expo.dev/versions/latest/sdk/audio.md#audiosamplechannel) | 音频声道数组，每个声道包含 PCM 帧数据。立体声音频会有 2 个声道（左/右）。 |
| timestamp | `number` | 该采样相对于音轨时间轴的时间戳，单位为秒。 |

### `AudioSampleChannel`

支持的平台：Android、iOS、tvOS、Web。

表示单个声道的音频数据（例如立体声音频中的左声道或右声道）。

包含该声道的原始 PCM（脉冲编码调制）音频帧。帧值归一化在 -1.0 到 1.0 之间，其中 0 表示静音。

| Property | Type | Description |
| --- | --- | --- |
| frames | `number[]` | PCM 音频帧值数组，每个值在 -1.0 到 1.0 之间。 |

### `AudioSource`

支持的平台：Android、iOS、tvOS、Web。

类型：`string` 或 `number` 或 `null`，或形如下表的 `object`：

| Property | Type | Description |
| --- | --- | --- |
| assetId(optional) | `number` | 本地音频资源的 asset ID，通过 `require` 函数获取。该属性与 `uri` 属性互斥。当两者同时存在时，`assetId` 会被忽略。 |
| headers(optional) | `Record<string, string>` | 一个对象，表示请求远程音频源时要随请求发送的 HTTP 头。在 web 上，要求服务器返回的 `Access-Control-Allow-Origin` 头包含当前域名。 |
| name(optional) | `string` | 音频源的可选显示名称。适用于在队列或播放列表界面中显示音轨名称。 |
| uri(optional) | `string` | 表示音频资源标识符的字符串，可以是 HTTPS 地址、本地文件路径，或静态音频文件资源的名称。 |

### `AudioSourceInfo`

支持的平台：Android、iOS、tvOS、Web。

表示从原生层返回的音频源信息。这是从队列读取音源时返回的对象。

| Property | Type | Description |
| --- | --- | --- |
| name(optional) | `string` | 音频源的可选显示名称。 |
| uri(optional) | `string` | 表示音频资源标识符的字符串。 |

### `AudioStatus`

支持的平台：Android、iOS、tvOS、Web。

`AudioPlayer` 的完整状态信息。

该对象包含音频播放的全部当前状态信息，包括播放位置、时长、加载状态和播放设置。`useAudioPlayerStatus()` 会用它来提供实时状态更新。

| Property | Type | Description |
| --- | --- | --- |
| currentOffsetFromLive | `number \| null` | 支持的平台：Android、iOS。落后于直播边缘的秒数；如果并非直播流或无法确定偏移，则为 `null`。 |
| currentTime | `number` | 当前播放位置，单位为秒。 |
| didJustFinish | `boolean` | 音频是否刚刚播放结束。 |
| duration | `number` | 音频总时长，单位为秒；尚未确定时为 0。 |
| error | `string \| null` | 播放错误信息；没有错误时为 `null`。加载新音源或播放成功恢复时清除。 |
| id | `string` | 播放器实例的唯一标识符。 |
| isBuffering | `boolean` | 播放器当前是否正在缓冲数据。 |
| isLive | `boolean` | 当前音频源是否为时长不定的直播流。 |
| isLoaded | `boolean` | 音频是否已完成加载并可以播放。 |
| loop | `boolean` | 音频是否设置为播放到结尾时循环。 |
| mediaServicesDidReset(optional) | `boolean` | 支持的平台：iOS。媒体服务是否被系统重置。为 `true` 时，播放器因系统媒体守护进程崩溃而中断。播放器会自动尝试通过重新加载音源并恢复播放来恢复。 |
| mute | `boolean` | 播放器当前是否已静音。 |
| playbackRate | `number` | 当前播放速率（1.0 = 正常速度）。 |
| playbackState | `string` | 播放器内部播放状态的字符串表示。 |
| playing | `boolean` | 音频当前是否正在播放。 |
| reasonForWaitingToPlay | `string` | 播放器等待播放的原因（如适用）。 |
| shouldCorrectPitch(optional) | `boolean` | 是否为速率变化启用音高校正。默认：`true` |
| timeControlStatus | `string` | 播放器时间控制状态（playing/paused/waiting）的字符串表示。 |

### `AudioStreamBuffer`

支持的平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| channels | `number` | 实际声道数。 |
| data | [ArrayBuffer](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ArrayBuffer) | 原始 PCM 音频数据。`'float32'`：每个采样 4 字节，取值在 -1.0 到 1.0 之间。`'int16'`：每个采样 2 字节，小端有符号整数。对于多声道音频，采样按如下方式交错排列：[L, R, L, R, ...]。 |
| sampleRate | `number` | 实际采样率，单位为 Hz。可能与请求的采样率不同。 |
| timestamp | `number` | 自流启动以来的秒数。 |

### `AudioStreamEncoding`

支持的平台：Android、iOS、tvOS、Web。

字面量类型：`string`

可接受的值为：`'float32'` | `'int16'`

### `AudioStreamEvents`

支持的平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| audioStreamBuffer | (buffer: [AudioStreamBuffer](./audio.md#audiostreambuffer)) => void | - |
| audioStreamStatus | (status: [AudioStreamStatus](./audio.md#audiostreamstatus)) => void | - |

### `AudioStreamFileRecordingOptions`

支持的平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| directory(optional) | [RecordingDirectory](./audio.md#recordingdirectory) | 自动生成文件所在的目录。提供 `uri` 时被忽略。默认：`'cache'` |
| format(optional) | `'wav' \| 'pcm'` | 写入文件的容器格式。`'wav'`：把 PCM 封装在 WAV 容器中（录制期间保持头部有效）。`'pcm'`：与流的 `encoding`/`sampleRate`/`channels` 相匹配的、无头部的原始 PCM。默认：`'wav'` |
| uri(optional) | `string` | 要写入的绝对文件 URI。省略时，会在 `directory` 中自动生成一个文件。 |

### `AudioStreamFileRecordingResult`

支持的平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| channels | `number` | 录制音频的声道数。 |
| duration | `number` | 已录制的音频秒数。 |
| encoding | [AudioStreamEncoding](./audio.md#audiostreamencoding) | 录制音频的 PCM 采样编码。 |
| sampleRate | `number` | 录制音频的采样率，单位为 Hz。 |
| size | `number` | 写入的总字节数。对于 `'wav'` 格式，包含 44 字节的头部；对于 `'pcm'`，仅为 PCM 字节。 |
| uri | `string` | 最终文件的 URI（在 web 上是 Blob URL）。 |

### `AudioStreamOptions`

支持的平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| channels(optional) | `number` | 音频声道数。1 为单声道，2 为立体声。默认：`1` |
| encoding(optional) | [AudioStreamEncoding](./audio.md#audiostreamencoding) | PCM 编码格式。默认：`'float32'` |
| onBuffer(optional) | (buffer: [AudioStreamBuffer](./audio.md#audiostreambuffer)) => void | 每次从麦克风采集到新的 PCM 缓冲区时调用。 |
| sampleRate(optional) | `number` | 期望的采样率，单位为 Hz。如果硬件无法提供，实际采样率可能不同。默认：`48000` |

### `AudioStreamResult`

支持的平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| isStreaming | `boolean` | - |
| stream | [AudioStream](./audio.md#audiostream) | - |

### `AudioStreamStatus`

支持的平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| isStreaming | `boolean` | - |

### `BitRateStrategy`

支持的平台：Android、iOS、tvOS、Web。

字面量类型：`string`

音频编码的比特率策略。

决定编码器在录音期间如何管理比特率，影响文件大小的一致性和质量特性。

可接受的值为：`'constant'` | `'longTermAverage'` | `'variableConstrained'` | `'variable'`

### `InterruptionMode`

支持的平台：Android、iOS、tvOS、Web。

字面量类型：`string`

音频中断行为模式。

控制应用的音频如何与其他应用的音频交互。

-   `'doNotMix'`：请求短暂的独占音频焦点。其他应用会暂停它们的音频，并可能在你的应用不再需要焦点时恢复。
    
-   `'doNotMixPersistent'`：请求持久的独占音频焦点。其他应用会暂停它们的音频，且不应在你的应用不再需要焦点时自动恢复。
    
-   `'duckOthers'`：请求带闪避的音频焦点。其他应用会降低音量但继续播放。
    
-   `'mixWithOthers'`：音频与其他应用一起播放，不会打断它们。
    
    在 Android 上，这意味着不请求音频焦点。最适合音效、UI 反馈或短音频片段。注意在 Android 上使用该模式时，你的应用不会收到音频焦点丢失的回调（例如通话期间）。
    

> **注意：** 使用 `setActiveForLockScreen` 时，该项必须设为 `doNotMix` 或 `doNotMixPersistent`。

默认：`'mixWithOthers'`

可接受的值为：`'mixWithOthers'` | `'doNotMix'` | `'doNotMixPersistent'` | `'duckOthers'`

> **已废弃：** 请改用 `InterruptionMode`，它现在在两个平台上都有效。

### `InterruptionModeAndroid`

支持的平台：Android、iOS、tvOS、Web。

类型：[InterruptionMode](./audio.md#interruptionmode)

### `PermissionExpiration`

支持的平台：Android、iOS、tvOS、Web。

字面量类型：`union`

权限过期时间。目前所有权限都是永久授予的。

可接受的值为：`'never'` | `number`

### `PermissionResponse`

支持的平台：Android、iOS、tvOS、Web。

通过权限获取和请求函数得到的对象。

| Property | Type | Description |
| --- | --- | --- |
| canAskAgain | `boolean` | 表示是否可以向用户再次请求该特定权限。如果不可，应引导用户前往"设置"应用启用/禁用该权限。 |
| expires | `PermissionExpiration` | 决定权限过期的时间。 |
| granted | `boolean` | 一个便捷的布尔值，表示权限是否已授予。 |
| status | [PermissionStatus](./expo.md#permissionstatus) | 决定权限的状态。 |

### `PitchCorrectionQuality`

支持的平台：iOS。

字面量类型：`string`

播放速率变化时的音高校正质量设置。

改变播放速率时，可以应用音高校正以保持原始音高。不同的质量级别在处理能力与音质之间做权衡。

可接受的值为：`'low'` | `'medium'` | `'high'`

### `PreloadOptions`

支持的平台：Android、iOS、tvOS、Web。

用于配置音频预加载行为的选项。

| Property | Type | Description |
| --- | --- | --- |
| preferredForwardBufferDuration(optional) | `number` | 支持的平台：Android、iOS。播放器应在当前播放位置之前缓冲的时长，单位为秒。值越大播放越稳定，但会占用更多内存/网络流量。**iOS**：映射到 `AVPlayerItem.preferredForwardBufferDuration`。值为 `0` 时由系统决定。**Android**：配置 ExoPlayer 的缓冲时长。**Web**：不适用（由浏览器管理缓冲）。默认：`10` |

### `RecorderState`

支持的平台：Android、iOS、tvOS、Web。

`AudioRecorder` 的当前状态信息。

该对象包含录音器当前状态的详细信息，包括录音状态、时长和技术细节。调用 `recorder.getStatus()` 或使用 `useAudioRecorderState()` 时得到的就是它。

| Property | Type | Description |
| --- | --- | --- |
| canRecord | `boolean` | 录音器是否已就绪并能录音。 |
| durationMillis | `number` | 当前录音的时长，单位为毫秒。 |
| fileSize | `number` | 录音文件的当前大小（字节），如果还没有录音文件则为 `0`。该值反映的是已刷写到磁盘的字节数，因此在录音进行中可能略微滞后于真实时间。在 web 上，它会在浏览器交付录制数据时更新（通常在录音停止时），且该值是近似值，可能与最终文件大小略有差异。 |
| isRecording | `boolean` | 当前是否正在录音。 |
| mediaServicesDidReset | `boolean` | 媒体服务是否已被重置（通常表示系统中断）。 |
| metering(optional) | `number` | 当前正在录制的音频电平/音量（如果启用了 metering）。 |
| url | `string \| null` | 录音将要保存到的文件 URL（如果可用）。 |

### `RecordingDirectory`

支持的平台：Android、iOS。

字面量类型：`string`

录音文件存储的目录。

-   `cache`：把录音存储在应用缓存目录中，该位置用于存放当设备存储空间不足时可能被系统删除的文件。
-   `document`：把录音存储在应用 document 目录中，该位置用于存放不会被系统删除的文件。

可接受的值为：`'cache'` | `'document'`

### `RecordingEvents`

支持的平台：Android、iOS、tvOS、Web。

`AudioRecorder` 可以发出的事件类型。

这些事件由 `expo-audio` 的 hook 在内部使用，以提供实时状态更新。请使用 `useAudioRecorderState()` 或 `useAudioRecorder()` 的 `statusListener` 参数，而不是直接订阅。

| Property | Type | Description |
| --- | --- | --- |
| recordingStatusUpdate | (status: [RecordingStatus](./audio.md#recordingstatus)) => void | 当录音器状态变化（开始/停止/暂停/错误等）时触发。 |

### `RecordingInput`

支持的平台：Android、iOS、tvOS、Web。

表示一个可用的录音音频输入设备。

该类型描述可用于录音的音频输入源，例如内置麦克风、外接麦克风或其他音频输入设备。每个输入都带有标识信息，可用于选择首选的录音源。

| Property | Type | Description |
| --- | --- | --- |
| name | `string` | 音频输入设备的可读名称。 |
| type | `string` | 输入设备的类型或类别（例如 'Built-in Microphone'、'External Microphone'）。 |
| uid | `string` | 输入设备的唯一标识符，用于选择录音所用的输入（'Built-in Microphone'、'External Microphone'）。 |

### `RecordingOptions`

支持的平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| android | [RecordingOptionsAndroid](./audio.md#recordingoptionsandroid) | 支持的平台：Android。Android 平台的录音选项。 |
| bitRate | `number` | 期望的比特率。示例。`128000` |
| directory(optional) | [RecordingDirectory](./audio.md#recordingdirectory) | 支持的平台：Android、iOS。录音文件应存储的目录。默认：`'cache'` |
| extension | `string` | 期望的文件扩展名。示例。`.caf` |
| fileName(optional) | `string` | 支持的平台：Android、iOS。录音文件的基本名（不含扩展名）。SDK 会追加 `extension`，并在 Android 上写入 `<directory>/Audio/<fileName><extension>`，在 iOS 上写入 `<directory>/ExpoAudio/<fileName><extension>`。如果省略，默认为随机 UUID。运行时会拒绝路径分隔符（`/`、`\`）和父目录引用（`..`），以免调用方逃逸出录音目录。注意：使用默认缓存目录时，文件在未被使用期间可能被系统删除。请使用 document 目录或 expo-file-system 加以保留。 |
| ios | [RecordingOptionsIos](./audio.md#recordingoptionsios) | 支持的平台：iOS。iOS 平台的录音选项。 |
| isMeteringEnabled(optional) | `boolean` | 一个布尔值，决定音频电平信息是否会以 "metering" 键包含在状态对象中。 |
| numberOfChannels | `number` | 期望的声道数。示例。`2` |
| sampleRate | `number` | 期望的采样率。示例。`44100` |
| web | [RecordingOptionsWeb](./audio.md#recordingoptionsweb) | 支持的平台：Web。Web 平台的录音选项。 |

### `RecordingOptionsAndroid`

支持的平台：Android。

Android 专属的录音配置选项。

Android 录音使用 `MediaRecorder`，可配置格式、编码器和文件限制。这些设置控制输出格式和质量特性。

| Property | Type | Description |
| --- | --- | --- |
| audioEncoder | [AndroidAudioEncoder](./audio.md#androidaudioencoder) | 期望的音频编码器。所有有效取值参见 [`AndroidAudioEncoder`](./audio.md#androidaudioencoder) 类型。 |
| audioSource(optional) | [RecordingSource](./audio.md#recordingsource) | 期望的音频源。所有有效取值参见 [`RecordingSource`](./audio.md#recordingsource) 类型。 |
| extension(optional) | `string` | 期望的文件扩展名。示例。`.caf` |
| maxFileSize(optional) | `number` | 期望的文件大小上限（字节），超过后录音会停止（但此后仍必须调用 `stopAndUnloadAsync()`）。示例。`65536` |
| outputFormat | [AndroidOutputFormat](./audio.md#androidoutputformat) | 期望的文件格式。所有有效取值参见 [`AndroidOutputFormat`](./audio.md#androidoutputformat) 类型。 |
| sampleRate(optional) | `number` | 期望的采样率。示例。`44100` |

### `RecordingOptionsIos`

支持的平台：iOS。

iOS 专属的录音配置选项。

iOS 录音使用 `AVAudioRecorder`，拥有丰富的格式和质量选项。这些设置提供对录音特性的细粒度控制。

| Property | Type | Description |
| --- | --- | --- |
| audioQuality | [AudioQuality](./audio.md#audioquality) \| number | 期望的音频质量。所有有效取值参见 [`AudioQuality`](./audio.md#audioquality) 枚举。 |
| bitDepthHint(optional) | `number` | 期望的位深提示。示例。`16` |
| bitRateStrategy(optional) | `number` | 期望的比特率策略。`bitRateStrategy` 的所有有效取值参见下一节的枚举。 |
| extension(optional) | `string` | 期望的文件扩展名。示例。`.caf` |
| linearPCMBitDepth(optional) | `number` | 期望的 PCM 位深。示例。`16` |
| linearPCMIsBigEndian(optional) | `boolean` | 一个布尔值，描述 PCM 数据是否应以大端序格式化。 |
| linearPCMIsFloat(optional) | `boolean` | 一个布尔值，描述 PCM 数据应以浮点数还是整数值编码。 |
| outputFormat(optional) | string \| [IOSOutputFormat](./audio.md#iosoutputformat) \| number | 期望的文件格式。所有有效取值参见 [`IOSOutputFormat`](./audio.md#iosoutputformat) 枚举。 |
| sampleRate(optional) | `number` | 期望的采样率。示例。`44100` |

### `RecordingOptionsWeb`

支持的平台：Web。

Web 的录音选项。

Web 录音使用 `MediaRecorder` API，其能力与原生平台不同。这些选项会直接映射到 `MediaRecorder` 的设置。

| Property | Type | Description |
| --- | --- | --- |
| bitsPerSecond(optional) | `number` | 录音的目标比特率（每秒位数）。 |
| mimeType(optional) | `string` | 录音的 MIME 类型（例如 'audio/webm'、'audio/mp4'）。 |

### `RecordingSource`

支持的平台：Android。

字面量类型：`string`

Android 的录音源。

音频源同时定义了音频信号的默认物理来源和录音配置。

-   `camcorder`：为视频录制调校的麦克风音频源，如可用则采用与摄像头相同的方向。
-   `default`：默认音频源。
-   `mic`：麦克风音频源。
-   `unprocessed`：为未处理（原始）声音调校的麦克风音频源，如不可用则表现为 `default`。
-   `voice_communication`：为 VoIP 等语音通信调校的麦克风音频源。例如，如可用它会利用回声消除或自动增益控制。
-   `voice_performance`：用于采集需要实时处理并回放以进行现场表演（如卡拉 OK）的音频的源。采集路径会尽量降低延迟以及与回放路径的耦合。
-   `voice_recognition`：为语音识别调校的麦克风音频源。

> **参见：** [https://developer.android.com/reference/android/media/MediaRecorder.AudioSource](https://developer.android.com/reference/android/media/MediaRecorder.AudioSource)

可接受的值为：`'camcorder'` | `'default'` | `'mic'` | `'remote_submix'` | `'unprocessed'` | `'voice_communication'` | `'voice_performance'` | `'voice_recognition'`

### `RecordingStartOptions`

支持的平台：Android、iOS、tvOS、Web。

用于控制音频录制如何开始的选项。

| Property | Type | Description |
| --- | --- | --- |
| atTime(optional) | `number` | 支持的平台：iOS。开始录音前等待的秒数。如果未提供，录音立即开始。**平台行为：**。Android：忽略，录音立即开始。iOS：使用原生 AVAudioRecorder.record(atTime:) 以实现精确定时。Web：忽略，录音立即开始。在 iOS 上，录音流程会立即开始（你会看到状态更新），但实际的音频采集会在指定延迟之后才开始。这不是倒计时，因为在延迟期间录音器处于活动但静音的状态。 |
| forDuration(optional) | `number` | 支持的平台：Android、iOS、Web。录制音频的最长时长，单位为秒。暂停所花的时间不计入该上限。受限的录音在不带选项恢复时会保持相同的上限。如果在开始新录音时未提供，录音会一直持续到手动停止。 |

### `RecordingStatus`

支持的平台：Android、iOS、tvOS、Web。

来自事件系统的录音操作状态信息。

该类型表示 `recordingStatusUpdate` 事件发出的状态数据。它包含录音会话的高层信息以及任何错误。由事件系统内部使用。大多数用户应改用 `useAudioRecorderState()`。

| Property | Type | Description |
| --- | --- | --- |
| error | `string \| null` | 发生错误时的错误信息，否则为 `null`。 |
| hasError | `boolean` | 录音期间是否发生了错误。 |
| id | `string` | 录音会话的唯一标识符。 |
| isFinished | `boolean` | 录音是否已结束（停止）。 |
| mediaServicesDidReset(optional) | `boolean` | 支持的平台：iOS。媒体服务是否被系统重置。为 `true` 时，录音因系统媒体守护进程崩溃而中断。录音器此时已失效，必须调用 `prepareToRecordAsync()` 重新准备。 |
| url | `string \| null` | 已完成的录音的文件 URL（如果可用）。 |

## 枚举

### `AudioQuality`

支持的平台：Android、iOS、tvOS、Web。

录音的音频质量级别。

预设的质量级别，在文件大小与音频保真度之间做平衡。更高的质量级别产生更好的声音，但文件更大，也需要更多处理能力。

#### `MIN`

`AudioQuality.MIN = 0`

最低质量：文件最小，保真度最低。

#### `LOW`

`AudioQuality.LOW = 32`

低质量：适合文件大小很重要的语音录制。

#### `MEDIUM`

`AudioQuality.MEDIUM = 64`

中等质量：适合大多数用例的平衡选项。

#### `HIGH`

`AudioQuality.HIGH = 96`

高质量：保真度好，文件较大。

#### `MAX`

`AudioQuality.MAX = 127`

最高质量：保真度最佳，文件最大。

### `IOSOutputFormat`

支持的平台：iOS。

iOS 录音的音频输出格式选项。

iOS 支持的录音音频格式的完整枚举。每种格式在质量、文件大小和兼容性方面各有特点。像 LINEARPCM 这样的格式提供最高质量但文件更大，而像 AAC 这样的压缩格式则以较小的文件提供良好质量。

#### `MPEGLAYER1`

`IOSOutputFormat.MPEGLAYER1 = ".mp1"`

#### `MPEGLAYER2`

`IOSOutputFormat.MPEGLAYER2 = ".mp2"`

#### `MPEGLAYER3`

`IOSOutputFormat.MPEGLAYER3 = ".mp3"`

#### `MPEG4AAC`

`IOSOutputFormat.MPEG4AAC = "aac "`

#### `MPEG4AAC_ELD`

`IOSOutputFormat.MPEG4AAC_ELD = "aace"`

#### `MPEG4AAC_ELD_SBR`

`IOSOutputFormat.MPEG4AAC_ELD_SBR = "aacf"`

#### `MPEG4AAC_ELD_V2`

`IOSOutputFormat.MPEG4AAC_ELD_V2 = "aacg"`

#### `MPEG4AAC_HE`

`IOSOutputFormat.MPEG4AAC_HE = "aach"`

#### `MPEG4AAC_LD`

`IOSOutputFormat.MPEG4AAC_LD = "aacl"`

#### `MPEG4AAC_HE_V2`

`IOSOutputFormat.MPEG4AAC_HE_V2 = "aacp"`

#### `MPEG4AAC_SPATIAL`

`IOSOutputFormat.MPEG4AAC_SPATIAL = "aacs"`

#### `AC3`

`IOSOutputFormat.AC3 = "ac-3"`

#### `AES3`

`IOSOutputFormat.AES3 = "aes3"`

#### `APPLELOSSLESS`

`IOSOutputFormat.APPLELOSSLESS = "alac"`

#### `ALAW`

`IOSOutputFormat.ALAW = "alaw"`

#### `AUDIBLE`

`IOSOutputFormat.AUDIBLE = "AUDB"`

#### `60958AC3`

`IOSOutputFormat.60958AC3 = "cac3"`

#### `MPEG4CELP`

`IOSOutputFormat.MPEG4CELP = "celp"`

#### `ENHANCEDAC3`

`IOSOutputFormat.ENHANCEDAC3 = "ec-3"`

#### `MPEG4HVXC`

`IOSOutputFormat.MPEG4HVXC = "hvxc"`

#### `ILBC`

`IOSOutputFormat.ILBC = "ilbc"`

#### `APPLEIMA4`

`IOSOutputFormat.APPLEIMA4 = "ima4"`

#### `LINEARPCM`

`IOSOutputFormat.LINEARPCM = "lpcm"`

#### `MACE3`

`IOSOutputFormat.MACE3 = "MAC3"`

#### `MACE6`

`IOSOutputFormat.MACE6 = "MAC6"`

#### `AMR`

`IOSOutputFormat.AMR = "samr"`

#### `AMR_WB`

`IOSOutputFormat.AMR_WB = "sawb"`

#### `DVIINTELIMA`

`IOSOutputFormat.DVIINTELIMA = 1836253201`

#### `MICROSOFTGSM`

`IOSOutputFormat.MICROSOFTGSM = 1836253233`

#### `QUALCOMM`

`IOSOutputFormat.QUALCOMM = "Qclp"`

#### `QDESIGN2`

`IOSOutputFormat.QDESIGN2 = "QDM2"`

#### `QDESIGN`

`IOSOutputFormat.QDESIGN = "QDMC"`

#### `MPEG4TWINVQ`

`IOSOutputFormat.MPEG4TWINVQ = "twvq"`

#### `ULAW`

`IOSOutputFormat.ULAW = "ulaw"`

### `PermissionStatus`

支持的平台：Android、iOS、tvOS、Web。

#### `DENIED`

`PermissionStatus.DENIED = "denied"`

用户已拒绝该权限。

#### `GRANTED`

`PermissionStatus.GRANTED = "granted"`

用户已授予该权限。

#### `UNDETERMINED`

`PermissionStatus.UNDETERMINED = "undetermined"`

用户尚未授予或拒绝该权限。
