---
source_url: https://reactnative.dev/docs/systrace
source_hash: sha256:c8b0c2eba77495bb5e6e9720b3d07c2d9c1908b63571fce5d88d07b3e17a0a2a
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# Systrace

`Systrace` 是一个标准的 Android 基于标记的性能分析工具（在安装 Android platform-tools 包时会一并安装）。被分析的代码块由开始/结束标记包围，随后以彩色图表的形式可视化。Android SDK 和 React Native 框架都提供了可供你可视化的标准标记。

## 示例

`Systrace` 让你可以用一个标签和一个整数值来标记 JavaScript（JS）事件。先用 Perfetto 或 EasyProfiler 之类的 Android 性能分析工具开始分析，然后用这些标记在捕获的跟踪记录中识别这些事件。

```tsx
import {Button, Text, View, StyleSheet, Systrace} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const App = () => {
  const markEvent = () => {
    Systrace.beginEvent('event_label');
    Systrace.counterEvent('event_label', 10);
    Systrace.endEvent();
  };

  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.container}>
        <Text style={[styles.header, styles.paragraph]}>
          React Native Systrace API
        </Text>
        <View style={styles.buttonsColumn}>
          <Button title="Mark event" onPress={markEvent} />
        </View>
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#fff',
    alignItems: 'center',
    justifyContent: 'center',
    padding: 8,
    gap: 16,
  },
  header: {
    fontSize: 18,
    fontWeight: 'bold',
    textAlign: 'center',
  },
  paragraph: {
    fontSize: 25,
    textAlign: 'center',
  },
  buttonsColumn: {
    gap: 16,
  },
});

export default App;
```

# 参考

## 方法

### `isEnabled()`

```tsx
static isEnabled(): boolean;
```

### `beginEvent()`

```tsx
static beginEvent(eventName: string | (() => string), args?: EventArgs);
```

beginEvent/endEvent 用于在同一个调用栈帧内开始然后结束一次性能分析。

### `endEvent()`

```tsx
static endEvent(args?: EventArgs);
```

### `beginAsyncEvent()`

```tsx
static beginAsyncEvent(
  eventName: string | (() => string),
  args?: EventArgs,
): number;
```

beginAsyncEvent/endAsyncEvent 用于开始然后结束一次性能分析，其中结束可以发生在另一个线程上，或超出当前栈帧，例如 await 返回的 cookie 变量应作为 endAsyncEvent 调用的输入，以结束该性能分析。

### `endAsyncEvent()`

```tsx
static endAsyncEvent(
  eventName: EventName,
  cookie: number,
  args?: EventArgs,
);
```

### `counterEvent()`

```tsx
static counterEvent(eventName: string | (() => string), value: number);
```

在 systrace 时间线上把该值注册到 profileName。
