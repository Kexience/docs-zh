---
source_url: https://reactnative.dev/docs/toastandroid
source_hash: sha256:4809f33f4560301eaf5b061daacafb28dae8974b81f00d99deefb952c696a07e
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# ToastAndroid

React Native 的 ToastAndroid API 以 JS 模块的形式暴露了 Android 平台的 ToastAndroid 模块。它提供了 `show(message, duration)` 方法，接受以下参数：

- _message_ 要弹出的文本字符串
- _duration_ Toast 持续的时间——`ToastAndroid.SHORT` 或 `ToastAndroid.LONG`

你也可以改用 `showWithGravity(message, duration, gravity)` 来指定 Toast 在屏幕布局中出现的位置。可以是 `ToastAndroid.TOP`、`ToastAndroid.BOTTOM` 或 `ToastAndroid.CENTER`。

`showWithGravityAndOffset(message, duration, gravity, xOffset, yOffset)` 方法则增加了以像素为单位指定偏移的能力。

:::note
从 Android 11（API level 30）起，设置 gravity 对文本 Toast 不再有任何效果。相关变更见[这里](https://developer.android.com/about/versions/11/behavior-changes-11#text-toast-api-changes)。
:::

```tsx
import {StyleSheet, ToastAndroid, Button, StatusBar} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const App = () => {
  const showToast = () => {
    ToastAndroid.show('A pikachu appeared nearby !', ToastAndroid.SHORT);
  };

  const showToastWithGravity = () => {
    ToastAndroid.showWithGravity(
      'All Your Base Are Belong To Us',
      ToastAndroid.SHORT,
      ToastAndroid.CENTER,
    );
  };

  const showToastWithGravityAndOffset = () => {
    ToastAndroid.showWithGravityAndOffset(
      'A wild toast appeared!',
      ToastAndroid.LONG,
      ToastAndroid.BOTTOM,
      25,
      50,
    );
  };

  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.container}>
        <Button title="Toggle Toast" onPress={() => showToast()} />
        <Button
          title="Toggle Toast With Gravity"
          onPress={() => showToastWithGravity()}
        />
        <Button
          title="Toggle Toast With Gravity & Offset"
          onPress={() => showToastWithGravityAndOffset()}
        />
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    paddingTop: StatusBar.currentHeight,
    backgroundColor: '#888888',
    padding: 8,
  },
});

export default App;
```

# 参考

## 方法

### `show()`

```tsx
static show(message: string, duration: number);
```

### `showWithGravity()`

该属性只在 Android API 29 及更低版本上生效。在更高的 Android API 上，如需类似功能，可考虑使用 snackbar 或通知。

```tsx
static showWithGravity(message: string, duration: number, gravity: number);
```

### `showWithGravityAndOffset()`

该属性只在 Android API 29 及更低版本上生效。在更高的 Android API 上，如需类似功能，可考虑使用 snackbar 或通知。

```tsx
static showWithGravityAndOffset(
  message: string,
  duration: number,
  gravity: number,
  xOffset: number,
  yOffset: number,
);
```

## 属性

### `SHORT`

表示在屏幕上显示的时长。

```tsx
static SHORT: number;
```

### `LONG`

表示在屏幕上显示的时长。

```tsx
static LONG: number;
```

### `TOP`

表示在屏幕上的位置。

```tsx
static TOP: number;
```

### `BOTTOM`

表示在屏幕上的位置。

```tsx
static BOTTOM: number;
```

### `CENTER`

表示在屏幕上的位置。

```tsx
static CENTER: number;
```
