---
source_url: https://reactnative.dev/docs/appstate
source_hash: sha256:a94030f433d847bf06cb802d00e97f3bf9ccf933ae38c9a9dd188a127a351446
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# AppState

`AppState` 可以告诉你应用当前处于前台还是后台，并在状态变化时通知你。

在处理推送通知时，AppState 常被用来判断用户意图和应有的行为。

### 应用状态

- `active` - 应用正在前台运行。
- `background` - 应用正在后台运行。用户此时可能：
  - 在另一个应用里
  - 在桌面上
  - （Android）在另一个 `Activity` 中，包括自动填充凭据选择器之类的临时系统 Activity（即使是由你的应用或系统启动的）
- （iOS）`inactive` - 这是在前台/后台之间切换时出现的状态，也会出现在不活跃的时段，例如进入多任务视图、打开通知中心，或有来电时。
- （iOS）`extension` - 应用正在扩展（extension）上下文中运行。
- （iOS）`unknown` - 当前应用状态尚不可知。

更多信息见 [Apple 文档](https://developer.apple.com/documentation/uikit/managing-your-app-s-life-cycle)和 [Android 文档](https://developer.android.com/guide/components/activities/activity-lifecycle)。

## 用法

要查看当前状态，可以检查 `AppState.currentState`，它会保持最新。

:::info
如果你使用的是旧架构，`currentState` 在启动时会为 `null`，直到从原生侧异步取回。
:::

```tsx
import {useRef, useState, useEffect} from 'react';
import {AppState, StyleSheet, Text} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const AppStateExample = () => {
  const appState = useRef(AppState.currentState);
  const [appStateVisible, setAppStateVisible] = useState(appState.current);

  useEffect(() => {
    const subscription = AppState.addEventListener('change', nextAppState => {
      if (
        appState.current?.match(/inactive|background/) &&
        nextAppState === 'active'
      ) {
        console.log('App has come to the foreground!');
      }

      appState.current = nextAppState;
      setAppStateVisible(appState.current);
      console.log('AppState', appState.current);
    });

    return () => {
      subscription.remove();
    };
  }, []);

  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.container}>
        <Text>Current state is: {appStateVisible}</Text>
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
});

export default AppStateExample;
```

这个示例永远只会显示 "Current state is: active"，因为只有在 `active` 状态下用户才能看到应用。如果你想试验这段代码，我们建议使用自己的设备而不是内嵌预览。

### Hook

`useAppState` Hook 返回当前应用状态，并订阅状态变化。状态变化时，调用该 Hook 的组件会重新渲染。

```tsx title="useAppState Hook Example"
import {useAppState, Text} from 'react-native';

const AppStateHookExample = () => {
  const appState = useAppState();
  return <Text>Current state is: {appState}</Text>;
};

export default AppStateHookExample;
```

该 Hook 返回[应用状态值](#app-states)之一。在 `AppState` 报告出可识别的状态之前，它返回 `unknown`。

# 参考

## 事件

### `change`

应用状态发生变化时会收到此事件。监听器会收到[当前应用状态值](./appstate.md#app-states)之一。

### `memoryWarning`（iOS）

当应用收到操作系统发出的内存警告时触发。

### `focus`（Android）

当应用获得焦点（用户正在与应用交互）时收到。

### `blur`（Android）

当用户没有在积极与应用交互时收到。当用户下拉[通知抽屉](https://developer.android.com/guide/topics/ui/notifiers/notifications#bar-and-drawer)时很有用。此时 `AppState` 不会变化，但 `blur` 事件会被触发。

## 方法

### `addEventListener()`

```tsx
static addEventListener(
  type: AppStateEvent,
  listener: (state: AppStateStatus) => void,
): EventSubscription;
```

设置一个函数，在 AppState 上发生指定类型的事件时被调用。`eventType` 的有效值[上面已列出](#events)。返回 `EventSubscription`。

## 属性

### `currentState`

```tsx
static currentState: AppStateStatus;
```

### `isAvailable`

```tsx
static isAvailable: boolean;
```
