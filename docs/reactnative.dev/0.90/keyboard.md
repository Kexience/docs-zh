---
source_url: https://reactnative.dev/docs/keyboard
source_hash: sha256:8a16c5ad148117869636ed9f7606b1f4229b19a6ab7b94c28f88baae4fe702b3
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# Keyboard

`Keyboard` 模块用于控制键盘事件。

### 用法

Keyboard 模块让你可以监听原生事件并对其作出反应，也可以对键盘做一些改动，例如收起键盘。

```tsx
import {useState, useEffect} from 'react';
import {Keyboard, Text, TextInput, StyleSheet} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const Example = () => {
  const [keyboardStatus, setKeyboardStatus] = useState('Keyboard Hidden');

  useEffect(() => {
    const showSubscription = Keyboard.addListener('keyboardDidShow', () => {
      setKeyboardStatus('Keyboard Shown');
    });
    const hideSubscription = Keyboard.addListener('keyboardDidHide', () => {
      setKeyboardStatus('Keyboard Hidden');
    });

    return () => {
      showSubscription.remove();
      hideSubscription.remove();
    };
  }, []);

  return (
    <SafeAreaProvider>
      <SafeAreaView style={style.container}>
        <TextInput
          style={style.input}
          placeholder="Click here…"
          onSubmitEditing={Keyboard.dismiss}
        />
        <Text style={style.status}>{keyboardStatus}</Text>
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

const style = StyleSheet.create({
  container: {
    flex: 1,
    padding: 36,
  },
  input: {
    padding: 10,
    borderWidth: 0.5,
    borderRadius: 4,
  },
  status: {
    padding: 16,
    textAlign: 'center',
  },
});

export default Example;
```

# 参考

## 方法

### `addListener()`

```tsx
static addListener: (
  eventType: KeyboardEventName,
  listener: KeyboardEventListener,
) => EventSubscription;
```

`addListener` 函数把 JavaScript 函数连接到指定的原生键盘通知事件。

该函数随后返回监听器的引用。

**参数：**

| 名称             | 类型     | 说明                                                     |
| ---------------- | -------- | -------------------------------------------------------- |
| eventName 必填   | string   | 标识你要监听的事件的字符串。见下面的列表。               |
| callback 必填    | function | 事件触发时要调用的函数                                   |

**`eventName`**

可以是下列任意一个：

- `keyboardWillShow`
- `keyboardDidShow`
- `keyboardWillHide`
- `keyboardDidHide`
- `keyboardWillChangeFrame`
- `keyboardDidChangeFrame`

:::note
Android 上只有 `keyboardDidShow` 和 `keyboardDidHide` 事件可用。如果你的 Activity 把 `android:windowSoftInputMode` 设为 `adjustResize` 或 `adjustNothing`，在 Android 10 及以下版本上这些事件不会被触发。
:::

### `dismiss()`

```tsx
static dismiss();
```

收起当前活动的键盘并移除焦点。

### `scheduleLayoutAnimation`

```tsx
static scheduleLayoutAnimation(event: KeyboardEvent);
```

用于让 TextInput（或其他键盘附属视图）的尺寸、位置变化与键盘的移动保持同步。

### `isVisible()`

```tsx
static isVisible(): boolean;
```

键盘最近一次已知是否可见。

### `metrics()`

```tsx
static metrics(): KeyboardMetrics | undefined;
```

如果软键盘可见，返回其度量信息。
