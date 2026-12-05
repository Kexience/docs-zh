---
source_url: https://reactnative.dev/docs/statusbar
source_hash: sha256:ef0244824fa0e863c2ebc87637989624095228fca13d686e8e2da9f0fad770e8
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# StatusBar

用于控制应用状态栏的组件。状态栏通常是屏幕顶部的区域，显示当前时间、Wi-Fi 和蜂窝网络信息、电池电量以及/或其他状态图标。

### 与导航器一起使用

可以同时挂载多个 `StatusBar` 组件。props 会按 `StatusBar` 组件挂载的顺序合并。

#### JavaScript

```tsx
import {useState} from 'react';
import {
  Button,
  Platform,
  StatusBar,
  StyleSheet,
  Text,
  View,
} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const STYLES = ['default', 'auto', 'dark-content', 'light-content'];
const TRANSITIONS = ['fade', 'slide', 'none'];

const App = () => {
  const [hidden, setHidden] = useState(false);
  const [statusBarStyle, setStatusBarStyle] = useState(STYLES[0]);
  const [statusBarTransition, setStatusBarTransition] = useState(
    TRANSITIONS[0],
  );

  const changeStatusBarVisibility = () => setHidden(!hidden);

  const changeStatusBarStyle = () => {
    const styleId = STYLES.indexOf(statusBarStyle) + 1;
    if (styleId === STYLES.length) {
      setStatusBarStyle(STYLES[0]);
    } else {
      setStatusBarStyle(STYLES[styleId]);
    }
  };

  const changeStatusBarTransition = () => {
    const transition = TRANSITIONS.indexOf(statusBarTransition) + 1;
    if (transition === TRANSITIONS.length) {
      setStatusBarTransition(TRANSITIONS[0]);
    } else {
      setStatusBarTransition(TRANSITIONS[transition]);
    }
  };

  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.container}>
        <StatusBar
          animated={true}
          barStyle={statusBarStyle}
          showHideTransition={statusBarTransition}
          hidden={hidden}
        />
        <Text style={styles.textStyle}>
          StatusBar Visibility:{'\n'}
          {hidden ? 'Hidden' : 'Visible'}
        </Text>
        <Text style={styles.textStyle}>
          StatusBar Style:{'\n'}
          {statusBarStyle}
        </Text>
        {Platform.OS === 'ios' ? (
          <Text style={styles.textStyle}>
            StatusBar Transition:{'\n'}
            {statusBarTransition}
          </Text>
        ) : null}
        <View style={styles.buttonsContainer}>
          <Button
            title="Toggle StatusBar"
            onPress={changeStatusBarVisibility}
          />
          <Button
            title="Change StatusBar Style"
            onPress={changeStatusBarStyle}
          />
          {Platform.OS === 'ios' ? (
            <Button
              title="Change StatusBar Transition"
              onPress={changeStatusBarTransition}
            />
          ) : null}
        </View>
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    backgroundColor: '#ECF0F1',
  },
  buttonsContainer: {
    padding: 10,
  },
  textStyle: {
    textAlign: 'center',
    marginBottom: 8,
  },
});

export default App;
```

#### TypeScript

```tsx
import {useState} from 'react';
import {
  Button,
  Platform,
  StatusBar,
  StyleSheet,
  Text,
  View,
  StatusBarStyle,
} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const STYLES = ['default', 'auto', 'dark-content', 'light-content'] as const;
const TRANSITIONS = ['fade', 'slide', 'none'] as const;

const App = () => {
  const [hidden, setHidden] = useState(false);
  const [statusBarStyle, setStatusBarStyle] = useState<StatusBarStyle>(
    STYLES[0],
  );
  const [statusBarTransition, setStatusBarTransition] = useState<
    'fade' | 'slide' | 'none'
  >(TRANSITIONS[0]);

  const changeStatusBarVisibility = () => setHidden(!hidden);

  const changeStatusBarStyle = () => {
    const styleId = STYLES.indexOf(statusBarStyle) + 1;
    if (styleId === STYLES.length) {
      setStatusBarStyle(STYLES[0]);
    } else {
      setStatusBarStyle(STYLES[styleId]);
    }
  };

  const changeStatusBarTransition = () => {
    const transition = TRANSITIONS.indexOf(statusBarTransition) + 1;
    if (transition === TRANSITIONS.length) {
      setStatusBarTransition(TRANSITIONS[0]);
    } else {
      setStatusBarTransition(TRANSITIONS[transition]);
    }
  };

  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.container}>
        <StatusBar
          animated={true}
          barStyle={statusBarStyle}
          showHideTransition={statusBarTransition}
          hidden={hidden}
        />
        <Text style={styles.textStyle}>
          StatusBar Visibility:{'\n'}
          {hidden ? 'Hidden' : 'Visible'}
        </Text>
        <Text style={styles.textStyle}>
          StatusBar Style:{'\n'}
          {statusBarStyle}
        </Text>
        {Platform.OS === 'ios' ? (
          <Text style={styles.textStyle}>
            StatusBar Transition:{'\n'}
            {statusBarTransition}
          </Text>
        ) : null}
        <View style={styles.buttonsContainer}>
          <Button
            title="Toggle StatusBar"
            onPress={changeStatusBarVisibility}
          />
          <Button
            title="Change StatusBar Style"
            onPress={changeStatusBarStyle}
          />
          {Platform.OS === 'ios' ? (
            <Button
              title="Change StatusBar Transition"
              onPress={changeStatusBarTransition}
            />
          ) : null}
        </View>
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    backgroundColor: '#ECF0F1',
  },
  buttonsContainer: {
    padding: 10,
  },
  textStyle: {
    textAlign: 'center',
    marginBottom: 8,
  },
});

export default App;
```

### 命令式 API

在不太适合使用组件的场景下，还提供了一套命令式 API，以静态函数的形式暴露在组件上。不过，不建议对同一个 prop 同时使用静态 API 和组件，因为静态 API 设置的值会在下一次渲染时被组件设置的值覆盖。

# 参考

## 常量

### `currentHeight` （Android）

状态栏的高度，如果存在刘海，则包含刘海高度。

## Props

### `animated`

状态栏属性变化之间的过渡是否应使用动画。支持 `barStyle` 和 `hidden` 属性。

| 类型    | 是否必填 | 默认值  |
| ------- | -------- | ------- |
| boolean | 否       | `false` |

### `barStyle`

设置状态栏文本的颜色。

在 Android 上，这只会对 API 23 及以上的版本生效。

| 类型                                       | 是否必填 | 默认值      |
| ------------------------------------------ | -------- | ----------- |
| [StatusBarStyle](./statusbar.md#statusbarstyle) | 否       | `'default'` |

### `hidden`

状态栏是否隐藏。

| 类型    | 是否必填 | 默认值  |
| ------- | -------- | ------- |
| boolean | 否       | `false` |

### `showHideTransition` （iOS）

使用 `hidden` prop 显示和隐藏状态栏时的过渡效果。

| 类型                                               | 默认值   |
| -------------------------------------------------- | -------- |
| [StatusBarAnimation](./statusbar.md#statusbaranimation) | `'fade'` |

## 方法

### `popStackEntry()`

```tsx
static popStackEntry(entry: StatusBarProps);
```

从栈中取出并移除最后一个 StatusBar 条目。

**参数：**

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| entry Required | any | `pushStackEntry` 返回的条目。 |

### `pushStackEntry()`

```tsx
static pushStackEntry(props: StatusBarProps): StatusBarProps;
```

把一个 StatusBar 条目压入栈中。完成后应将返回值传给 `popStackEntry`。

**参数：**

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| props Required | any | 包含要在栈条目中使用的 StatusBar props 的对象。 |

### `replaceStackEntry()`

```tsx
static replaceStackEntry(
  entry: StatusBarProps,
  props: StatusBarProps
): StatusBarProps;
```

用新的 props 替换已有的 StatusBar 栈条目。

**参数：**

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| entry Required | any | 要替换的、由 `pushStackEntry` 返回的条目。 |
| props Required | any | 包含要在替换后的栈条目中使用的 StatusBar props 的对象。 |

### `setBarStyle()`

```tsx
static setBarStyle(style: StatusBarStyle, animated?: boolean);
```

设置状态栏样式。

**参数：**

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| style Required | [StatusBarStyle](./statusbar.md#statusbarstyle) | 要设置的状态栏样式。 |
| animated | boolean | 为样式变化添加动画。 |

### `setHidden()`

```tsx
static setHidden(hidden: boolean, animation?: StatusBarAnimation);
```

显示或隐藏状态栏。

**参数：**

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| hidden Required | boolean | 隐藏状态栏。 |
| animation iOS | [StatusBarAnimation](./statusbar.md#statusbaranimation) | 更改状态栏隐藏属性时的动画。 |

## 类型定义

### StatusBarAnimation

iOS 上过渡使用的状态栏动画类型。

| 类型 |
| ---- |
| enum |

**常量：**

| 值        | 类型   | 描述           |
| --------- | ------ | -------------- |
| `'fade'`  | string | 淡入淡出动画   |
| `'slide'` | string | 滑动动画       |
| `'none'`  | string | 无动画         |

### StatusBarStyle

状态栏样式类型。

| 类型 |
| ---- |
| enum |

**常量：**

| 值                | 类型   | 描述                                                                                              |
| ----------------- | ------ | --------------------------------------------------------------------------------------------------- |
| `'default'`       | string | 默认状态栏样式（Android 上为浅色，iOS 上为深色）                                                   |
| `'auto'`          | string | 根据当前配色方案自动选择 `light-content` 或 `dark-content`。配色方案变化时会随之更新。                |
| `'light-content'` | string | 白色文本和图标                                                                                     |
| `'dark-content'`  | string | 深色文本和图标（在 Android 上需要 API>=23）                                                        |
