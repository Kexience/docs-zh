---
source_url: https://reactnative.dev/docs/vibration
source_hash: sha256:7cca0074dff3f8969845fc9ac206e1eb0b7e7c30120cf41c63329a5030775ba3
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# Vibration

让设备振动。

## 示例

```tsx
import {
  Button,
  Platform,
  Text,
  Vibration,
  View,
  StyleSheet,
} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const Separator = () => {
  return <View style={Platform.OS === 'android' ? styles.separator : null} />;
};

const App = () => {
  const ONE_SECOND_IN_MS = 1000;

  const PATTERN = [
    1 * ONE_SECOND_IN_MS,
    2 * ONE_SECOND_IN_MS,
    3 * ONE_SECOND_IN_MS,
  ];

  const PATTERN_DESC =
    Platform.OS === 'android'
      ? 'wait 1s, vibrate 2s, wait 3s'
      : 'wait 1s, vibrate, wait 2s, vibrate, wait 3s';

  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.container}>
        <Text style={[styles.header, styles.paragraph]}>Vibration API</Text>
        <View>
          <Button title="Vibrate once" onPress={() => Vibration.vibrate()} />
        </View>
        <Separator />
        {Platform.OS === 'android'
          ? [
              <View>
                <Button
                  title="Vibrate for 10 seconds"
                  onPress={() => Vibration.vibrate(10 * ONE_SECOND_IN_MS)}
                />
              </View>,
              <Separator />,
            ]
          : null}
        <Text style={styles.paragraph}>Pattern: {PATTERN_DESC}</Text>
        <Button
          title="Vibrate with pattern"
          onPress={() => Vibration.vibrate(PATTERN)}
        />
        <Separator />
        <Button
          title="Vibrate with pattern until cancelled"
          onPress={() => Vibration.vibrate(PATTERN, true)}
        />
        <Separator />
        <Button
          title="Stop vibration pattern"
          onPress={() => Vibration.cancel()}
          color="#FF0000"
        />
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    paddingTop: 44,
    padding: 8,
  },
  header: {
    fontSize: 18,
    fontWeight: 'bold',
    textAlign: 'center',
  },
  paragraph: {
    margin: 24,
    textAlign: 'center',
  },
  separator: {
    marginVertical: 8,
    borderBottomColor: '#737373',
    borderBottomWidth: StyleSheet.hairlineWidth,
  },
});

export default App;
```

:::info
Android 应用应通过在 `AndroidManifest.xml` 中添加 `<uses-permission android:name="android.permission.VIBRATE"/>` 来请求 `android.permission.VIBRATE` 权限。
:::

:::note
在 iOS 上，Vibration API 是通过调用 `AudioServicesPlaySystemSound(kSystemSoundID_Vibrate)` 实现的。
:::

# 参考

## 方法

### `cancel()`

```tsx
static cancel();
```

在启用重复的情况下调用过 `vibrate()` 之后，调用它来停止振动。

### `vibrate()`

```tsx
static vibrate(
  pattern?: number | number[],
  repeat?: boolean
);
```

触发一次固定时长的振动。

**在 Android 上，** 振动时长默认为 400 毫秒，可以通过给 `pattern` 参数传入一个数字来指定任意振动时长。**在 iOS 上，** 振动时长固定为大约 400 毫秒。

`vibrate()` 方法可以接受一个由表示毫秒时间的数字数组组成的 `pattern` 参数。你可以把 `repeat` 设为 true，让振动模式循环执行，直到调用 `cancel()`。

**在 Android 上，** `pattern` 数组中奇数索引表示振动时长，偶数索引表示间隔时间。**在 iOS 上，** 由于振动时长固定，`pattern` 数组中的数字表示间隔时间。

**参数：**

| 名称 | 类型 | 默认值 | 描述 |
| --- | --- | --- | --- |
| pattern | number Androidarray of numbers | `400` | 以毫秒为单位的振动时长。以毫秒为单位的数字数组表示的振动模式。 |
| repeat  | boolean                                                                  | `false` | 重复振动模式直到调用 `cancel()`。 |
