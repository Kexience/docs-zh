---
source_url: https://reactnative.dev/docs/settings
source_hash: sha256:dfe9dc068c766fbeaa4645920f3d83ba019387da88763a7f5a7a46dbf8b3cfe9
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# Settings

`Settings` 是 [`NSUserDefaults`](https://developer.apple.com/documentation/foundation/nsuserdefaults) 的包装，后者是一个仅在 iOS 上可用的持久化键值存储。

## 示例

```tsx
import {useState} from 'react';
import {Button, Settings, StyleSheet, Text} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const App = () => {
  const [data, setData] = useState(() => Settings.get('data'));

  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.container}>
        <Text>Stored value:</Text>
        <Text style={styles.value}>{data}</Text>
        <Button
          onPress={() => {
            Settings.set({data: 'React'});
            setData(Settings.get('data'));
          }}
          title="Store 'React'"
        />
        <Button
          onPress={() => {
            Settings.set({data: 'Native'});
            setData(Settings.get('data'));
          }}
          title="Store 'Native'"
        />
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
  },
  value: {
    fontSize: 24,
    marginVertical: 12,
  },
});

export default App;
```

# 参考

## 方法

### `clearWatch()`

```tsx
static clearWatch(watchId: number);
```

`watchId` 是当初配置订阅时由 `watchKeys()` 返回的数字。

### `get()`

```tsx
static get(key: string): any;
```

获取 `NSUserDefaults` 中给定 `key` 的当前值。

### `set()`

```tsx
static set(settings: Record<string, any>);
```

在 `NSUserDefaults` 中设置一个或多个值。

### `watchKeys()`

```tsx
static watchKeys(keys: string | array<string>, callback: () => void): number;
```

订阅通知：当 `keys` 参数所指定的任一键在 `NSUserDefaults` 中的值发生变化时收到通知。返回一个 `watchId` 数字，可与 `clearWatch()` 配合使用以取消订阅。

:::note
按其设计，`watchKeys()` 会忽略内部的 `set()` 调用，仅在 React Native 代码之外所做的更改时触发回调。
:::
