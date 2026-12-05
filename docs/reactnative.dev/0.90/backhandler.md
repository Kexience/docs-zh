---
source_url: https://reactnative.dev/docs/backhandler
source_hash: sha256:25bd95e42fec37b25d1b0858073b6d192bbe1ed739afdfbdd3c018fc85c682fc
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# BackHandler

BackHandler API 用于检测返回导航的硬件按键，让你为系统的返回操作注册事件监听器，并控制应用如何响应。它仅在 Android 上可用。

事件订阅按注册的逆序被调用（即最后注册的订阅最先被调用）。

- **如果某个订阅返回 true**，那么更早注册的订阅将不会被调用。
- **如果没有订阅返回 true，或者没有注册任何订阅**，它会以编程方式触发默认的返回键行为，退出应用。

:::warning[使用 Modal 的用户请注意]
如果你的应用显示了已打开的 `Modal`，`BackHandler` 将不会发布任何事件（[见 `Modal` 文档](./modal.md#onrequestclose)）。
:::

## 模式

```tsx
const subscription = BackHandler.addEventListener(
  'hardwareBackPress',
  function () {
    /**
     * this.onMainScreen and this.goBack are just examples,
     * you need to use your own implementation here.
     *
     * Typically you would use the navigator here to go to the last state.
     */

    if (!this.onMainScreen()) {
      this.goBack();
      /**
       * When true is returned the event will not be bubbled up
       * & no other back action will execute
       */
      return true;
    }
    /**
     * Returning false will let the event to bubble up & let other event listeners
     * or the system's default back action to be executed.
     */
    return false;
  },
);

// Unsubscribe the listener on unmount
subscription.remove();
```

## 示例

下面的示例实现了这样一个场景：你向用户确认是否要退出应用：

```tsx
import {useEffect} from 'react';
import {Text, StyleSheet, BackHandler, Alert} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const App = () => {
  useEffect(() => {
    const backAction = () => {
      Alert.alert('Hold on!', 'Are you sure you want to go back?', [
        {
          text: 'Cancel',
          onPress: () => null,
          style: 'cancel',
        },
        {text: 'YES', onPress: () => BackHandler.exitApp()},
      ]);
      return true;
    };

    const backHandler = BackHandler.addEventListener(
      'hardwareBackPress',
      backAction,
    );

    return () => backHandler.remove();
  }, []);

  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.container}>
        <Text style={styles.text}>Click Back button!</Text>
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    alignItems: 'center',
    justifyContent: 'center',
  },
  text: {
    fontSize: 18,
    fontWeight: 'bold',
  },
});

export default App;
```

`BackHandler.addEventListener` 会创建一个事件监听器，并返回一个 `EventSubscription` 对象，应当用 `EventSubscription.remove` 方法清除它。

## 与 React Navigation 一起使用

如果你用 React Navigation 在不同屏幕间导航，可以参阅其关于[自定义 Android 返回键行为](https://reactnavigation.org/docs/custom-android-back-button-handling/)的指南。

## BackHandler Hook

[React Native Hooks](https://github.com/react-native-community/hooks#usebackhandler) 提供了一个很好用的 `useBackHandler` Hook，能简化设置事件监听器的过程。

# 参考

## 方法

### `addEventListener()`

```tsx
static addEventListener(
  eventName: BackPressEventName,
  handler: () => boolean | null | undefined,
): EventSubscription;
```

### `exitApp()`

```tsx
static exitApp();
```
