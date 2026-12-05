---
source_url: https://docs.expo.dev/versions/latest/sdk/speech
source_hash: sha256:f25a6299278cd919c08a7f46b234ab29a373803a4b8c1b80f799665c269dbd72
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Speech

一个提供文本转语音功能访问能力的库。

Android、iOS、Web，已包含在 Expo Go 中

推荐版本：~58.0.4

`expo-speech` 提供一个 API，让你可以在应用中使用文本转语音功能。

> 在 iOS 真机上，如果设备处于静音模式，`expo-speech` 不会发出声音。请确保已关闭静音模式。

## 安装

```sh
# npm
npx expo install expo-speech

# yarn
yarn expo install expo-speech

# pnpm
pnpm expo install expo-speech

# bun
bun expo install expo-speech
```

如果你是在[已有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保先在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 用法

```jsx Speech
import { View, StyleSheet, Button } from 'react-native';
import * as Speech from 'expo-speech';

export default function App() {
  const speak = () => {
    const thingToSay = '1';
    Speech.speak(thingToSay);
  };

  return (
    <View style={styles.container}>
      <Button title="Press to hear some words" onPress={speak} />
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    backgroundColor: '#ecf0f1',
    padding: 8,
  },
});
```

## API

```js
import * as Speech from 'expo-speech';
```

## 常量

### `Speech.maxSpeechInputLength`

支持的平台：Android、iOS、Web。

类型：`number`

`Speech.speak()` 方法可接受的最大文本长度。它取决于平台。在 iOS 上，该值返回 `Number.MAX_VALUE`。

## 方法

### `Speech.getAvailableVoicesAsync()`

支持的平台：Android、iOS、Web。

返回所有可用语音的列表。

返回：`Promise<Voice[]>`

`Voice` 对象的列表。

### `Speech.isSpeakingAsync()`

支持的平台：Android、iOS、Web。

判断文本转语音工具当前是否正在朗读。如果朗读器已暂停，也会返回 `true`。

返回：`Promise<boolean>`

返回一个 Promise，完成时给出一个 boolean：正在朗读则为 `true`，否则为 `false`。

### `Speech.pause()`

支持的平台：iOS、web。

暂停当前朗读。该方法在 Android 上不可用。

返回：`Promise<void>`

### `Speech.resume()`

支持的平台：iOS、web。

恢复朗读此前被暂停的内容；如果没有被暂停的内容，则不做任何事。该方法在 Android 上不可用。

返回：`Promise<void>`

### `Speech.speak(text, options)`

支持的平台：Android、iOS、Web。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `text` | `string` | 要朗读的文本。长度不能超过 [`Speech.maxSpeechInputLength`](./speech.md#speechmaxspeechinputlength)。 |
| `options`(optional) | [SpeechOptions](./speech.md#speechoptions) | 一个 `SpeechOptions` 对象。默认：`{}` |

  

按给定选项朗读文本。在另一段文本正在朗读时调用该方法，会把新的朗读内容加入队列。

返回：`void`

### `Speech.stop()`

支持的平台：Android、iOS、Web。

中断当前朗读并删除队列中的所有内容。

返回：`Promise<void>`

## 类型

### `SpeechEventCallback(this, ev)`

支持的平台：Android、iOS、Web。

| 参数 | 类型 |
| --- | --- |
| `this` | [SpeechSynthesisUtterance](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance) |
| `ev` | [SpeechSynthesisEvent](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisEvent) |

返回：

`any`

### `SpeechOptions`

支持的平台：Android、iOS、Web。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| _voiceIndex(optional) | `number` | - |
| language(optional) | `string` | 用于朗读 `text` 的语言代码，有效代码参见 IETF BCP 47。 |
| onBoundary(optional) | NativeBoundaryEventCallback \| [SpeechEventCallback](./speech.md#speecheventcallbackthis-ev) \| null | 朗读内容到达某个单词时调用的回调。 |
| onDone(optional) | () => void \| [SpeechEventCallback](./speech.md#speecheventcallbackthis-ev) | 朗读结束时调用的回调。 |
| onError(optional) | (error: [Error](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error)) => void \| [SpeechEventCallback](./speech.md#speecheventcallbackthis-ev) | 支持的平台：Android、iOS。朗读过程中发生错误时调用的回调。 |
| onMark(optional) | [SpeechEventCallback](./speech.md#speecheventcallbackthis-ev) \| null | - |
| onPause(optional) | [SpeechEventCallback](./speech.md#speecheventcallbackthis-ev) \| null | - |
| onResume(optional) | [SpeechEventCallback](./speech.md#speecheventcallbackthis-ev) \| null | - |
| onStart(optional) | () => void \| [SpeechEventCallback](./speech.md#speecheventcallbackthis-ev) | 朗读开始时调用的回调。 |
| onStopped(optional) | () => void \| [SpeechEventCallback](./speech.md#speecheventcallbackthis-ev) | 通过调用 `Speech.stop()` 停止朗读时调用的回调。 |
| pitch(optional) | `number` | 朗读 `text` 的音调。`1.0` 为正常音调。 |
| rate(optional) | `number` | 朗读 `text` 的语速。`1.0` 为正常语速。 |
| useApplicationAudioSession(optional) | `boolean` | 支持的平台：iOS。如果你把该值设为 `false`，系统会创建一个独立的音频会话，以自动管理语音、中断，以及语音与其他音频源的混音和闪避。 |
| voice(optional) | `string` | [`Speech.getAvailableVoicesAsync()`](./speech.md#speechgetavailablevoicesasync) 返回的某个语音的 [`identifier`](./speech.md#voice)。 |
| volume(optional) | `number` | 朗读 `text` 的音量。取值在 `0.0`（静音）到 `1.0`（最大音量）之间。默认：`1.0` |

### `Voice`

支持的平台：Android、iOS、Web。

描述设备上可用语音的对象。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| identifier | `string` | 语音标识符，可被 [`Speech.speak()`](./speech.md#speechspeaktext-options) 的 `voice` 选项接受。其格式取决于平台：在 Android 上，它是设备默认文本转语音引擎中的语音名称，由 [`Voice.getName()`](https://developer.android.com/reference/android/speech/tts/Voice#getName\(\)) 返回。它与 `name` 的值相同。在 iOS 上，它是 `AVSpeechSynthesisVoice` 的 [`identifier`](https://developer.apple.com/documentation/avfaudio/avspeechsynthesisvoice/identifier)。在 web 上，它是 `SpeechSynthesisVoice` 的 [`voiceURI`](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisVoice/voiceURI)。可用语音也取决于设备。请在运行时从 [`Speech.getAvailableVoicesAsync()`](./speech.md#speechgetavailablevoicesasync) 获取该标识符，而不要硬编码。 |
| language | `string` | 语音语言。 |
| name | `string` | 语音名称。在 Android 上，它与 `identifier` 的值相同。 |
| quality | [VoiceQuality](./speech.md#voicequality) | 语音质量。 |

### `WebVoice`

支持的平台：Android、iOS、Web。

类型：[Voice](./speech.md#voice)，并扩展出：

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| isDefault | `boolean` | - |
| localService | `boolean` | - |
| name | `string` | - |
| voiceURI | `string` | - |

## 枚举

### `VoiceQuality`

支持的平台：Android、iOS、Web。

表示语音质量的枚举。

#### `Default`

`VoiceQuality.Default = "Default"`

#### `Enhanced`

`VoiceQuality.Enhanced = "Enhanced"`
