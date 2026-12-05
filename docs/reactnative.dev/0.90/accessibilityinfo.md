---
source_url: https://reactnative.dev/docs/accessibilityinfo
source_hash: sha256:a54e29a8488f123842ea3b54f5754091e14d3160e58a68489a12da6de8a17eaf
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# AccessibilityInfo

有时，知道设备当前是否有启用的屏幕阅读器会很有用。`AccessibilityInfo` API 就是为此而设计的。你可以用它查询屏幕阅读器的当前状态，也可以注册以便在屏幕阅读器状态发生变化时收到通知。

## 示例

```tsx
import {useState, useEffect} from 'react';
import {AccessibilityInfo, Text, StyleSheet} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const App = () => {
  const [reduceMotionEnabled, setReduceMotionEnabled] = useState(false);
  const [screenReaderEnabled, setScreenReaderEnabled] = useState(false);

  useEffect(() => {
    const reduceMotionChangedSubscription = AccessibilityInfo.addEventListener(
      'reduceMotionChanged',
      isReduceMotionEnabled => {
        setReduceMotionEnabled(isReduceMotionEnabled);
      },
    );
    const screenReaderChangedSubscription = AccessibilityInfo.addEventListener(
      'screenReaderChanged',
      isScreenReaderEnabled => {
        setScreenReaderEnabled(isScreenReaderEnabled);
      },
    );

    AccessibilityInfo.isReduceMotionEnabled().then(isReduceMotionEnabled => {
      setReduceMotionEnabled(isReduceMotionEnabled);
    });
    AccessibilityInfo.isScreenReaderEnabled().then(isScreenReaderEnabled => {
      setScreenReaderEnabled(isScreenReaderEnabled);
    });

    return () => {
      reduceMotionChangedSubscription.remove();
      screenReaderChangedSubscription.remove();
    };
  }, []);

  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.container}>
        <Text style={styles.status}>
          The reduce motion is {reduceMotionEnabled ? 'enabled' : 'disabled'}.
        </Text>
        <Text style={styles.status}>
          The screen reader is {screenReaderEnabled ? 'enabled' : 'disabled'}.
        </Text>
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
  status: {
    margin: 30,
  },
});

export default App;
```

# 参考

## 方法

### `addEventListener()`

```tsx
static addEventListener(
  eventName: AccessibilityChangeEventName | AccessibilityAnnouncementEventName,
  handler: (
    event: AccessibilityChangeEvent | AccessibilityAnnouncementFinishedEvent,
  ) => void,
): EventSubscription;
```

添加事件处理器。支持的事件：

| 事件名 | 描述 |
| --- | --- |
| `accessibilityServiceChanged`<br />Android | 当 TalkBack、其他 Android 辅助技术以及第三方无障碍服务等某些服务被启用时触发。事件处理器的参数是一个布尔值。当某个无障碍服务被启用时该布尔值为 `true`，否则为 `false`。 |
| `announcementFinished`<br />iOS | 当屏幕阅读器完成一次播报时触发。事件处理器的参数是一个字典，包含以下键：`announcement`：屏幕阅读器播报的字符串。`success`：一个布尔值，表示播报是否成功完成。 |
| `boldTextChanged`<br />iOS | 当粗体文本开关的状态发生变化时触发。事件处理器的参数是一个布尔值。当粗体文本被启用时该布尔值为 `true`，否则为 `false`。 |
| `grayscaleChanged`<br />iOS | 当灰度开关的状态发生变化时触发。事件处理器的参数是一个布尔值。当灰度被启用时该布尔值为 `true`，否则为 `false`。 |
| `invertColorsChanged`<br />iOS | 当反转颜色开关的状态发生变化时触发。事件处理器的参数是一个布尔值。当反转颜色被启用时该布尔值为 `true`，否则为 `false`。 |
| `reduceMotionChanged` | 当减弱动态效果开关的状态发生变化时触发。事件处理器的参数是一个布尔值。当减弱动态效果被启用时（或“开发者选项”中的“Transition Animation Scale”为“Animation off”时）该布尔值为 `true`，否则为 `false`。 |
| `reduceTransparencyChanged`<br />iOS | 当减弱透明度开关的状态发生变化时触发。事件处理器的参数是一个布尔值。当减弱透明度被启用时该布尔值为 `true`，否则为 `false`。 |
| `screenReaderChanged` | 当屏幕阅读器的状态发生变化时触发。事件处理器的参数是一个布尔值。当屏幕阅读器被启用时该布尔值为 `true`，否则为 `false`。 |
| `showBordersChanged`<br />iOS | 当“Show Borders”设置发生变化时触发（在 iOS 26.1 之前称为 Button Shapes）。事件处理器接收一个布尔值：启用时为 `true`，否则为 `false`。 |

### `announceForAccessibility()`

```tsx
static announceForAccessibility(announcement: string);
```

提交一个字符串供屏幕阅读器播报。

### `announceForAccessibilityWithOptions()`

```tsx
static announceForAccessibilityWithOptions(
  announcement: string,
  options: {
    queue?: boolean;
    priority?: 'low' | 'default' | 'high';
  },
);
```

提交一个字符串并附带修改选项，供屏幕阅读器播报。默认情况下播报会打断任何已有语音，但在 iOS 上可以通过把选项对象中的 `queue` 设为 `true`，让播报排在已有语音之后。在 iOS 上还可以指定可选的 `priority`。

**参数：**

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| announcement Required | string | 要播报的字符串 |
| options Required | object | 包含以下键的选项对象：`queue`：将播报排在已有语音之后。iOS`priority`：播报的优先级（`'low'`、`'default'` 或 `'high'`）。高优先级的播报会打断任何正在进行的语音，且不能被中断。默认优先级的播报会打断任何正在进行的语音，但可以被中断。低优先级的播报不会打断正在进行的语音，且可以被中断。iOS |

### `getRecommendedTimeoutMillis()` （Android）

```tsx
static getRecommendedTimeoutMillis(originalTimeout: number): Promise<number>;
```

获取用户需要的超时时间（毫秒）。
该值在“无障碍”设置的“Time to take action (Accessibility timeout)”中设置。

**参数：**

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| originalTimeout Required | number | 当未设置“Accessibility timeout”时要返回的超时时间。以毫秒为单位指定。 |

### `isAccessibilityServiceEnabled()` （Android）

```tsx
static isAccessibilityServiceEnabled(): Promise<boolean>;
```

检查是否启用了任何无障碍服务。这包括 TalkBack，也包括任何已安装的第三方无障碍应用。如果只想检查 TalkBack 是否启用，请使用 [isScreenReaderEnabled](#isscreenreaderenabled)。返回一个会解析为布尔值的 promise。当某个无障碍服务被启用时结果为 `true`，否则为 `false`。

:::note
如果你只想检查 TalkBack 的状态，请使用 [`isScreenReaderEnabled`](#isscreenreaderenabled)。
:::

### `isBoldTextEnabled()` （iOS）

```tsx
static isBoldTextEnabled(): Promise<boolean>:
```

查询当前是否启用了粗体文本。返回一个会解析为布尔值的 promise。当粗体文本被启用时结果为 `true`，否则为 `false`。

### `isGrayscaleEnabled()` （iOS）

```tsx
static isGrayscaleEnabled(): Promise<boolean>;
```

查询当前是否启用了灰度。返回一个会解析为布尔值的 promise。当灰度被启用时结果为 `true`，否则为 `false`。

### `isInvertColorsEnabled()` （iOS）

```tsx
static isInvertColorsEnabled(): Promise<boolean>;
```

查询当前是否启用了反转颜色。返回一个会解析为布尔值的 promise。当反转颜色被启用时结果为 `true`，否则为 `false`。

### `isReduceMotionEnabled()`

```tsx
static isReduceMotionEnabled(): Promise<boolean>;
```

查询当前是否启用了减弱动态效果。返回一个会解析为布尔值的 promise。当减弱动态效果被启用时结果为 `true`，否则为 `false`。

### `isReduceTransparencyEnabled()` （iOS）

```tsx
static isReduceTransparencyEnabled(): Promise<boolean>;
```

查询当前是否启用了减弱透明度。返回一个会解析为布尔值的 promise。当减弱透明度被启用时结果为 `true`，否则为 `false`。

### `isScreenReaderEnabled()`

```tsx
static isScreenReaderEnabled(): Promise<boolean>;
```

查询当前是否启用了屏幕阅读器。返回一个会解析为布尔值的 promise。当屏幕阅读器被启用时结果为 `true`，否则为 `false`。

### `isShowBordersEnabled()` （iOS）

```tsx
static isShowBordersEnabled(): Promise<boolean>;
```

查询是否启用了“Show Borders”设置。此设置会为可点按的控件绘制轮廓，在 iOS 26.1 之前称为 Button Shapes。启用时该 promise 解析为 `true`，否则为 `false`。在 Android 上，该 promise 解析为 `false`。

### `isHighTextContrastEnabled()` （Android）

```tsx
static isHighTextContrastEnabled(): Promise<boolean>
```

查询当前是否启用了高对比度文本。返回一个会解析为布尔值的 promise。当高对比度文本被启用时结果为 `true`，否则为 `false`。

### `isDarkerSystemColorsEnabled()` （iOS）

```tsx
static isDarkerSystemColorsEnabled(): Promise<boolean>
```

查询当前是否启用了深色系统颜色。返回一个会解析为布尔值的 promise。当深色系统颜色被启用时结果为 `true`，否则为 `false`。

### `prefersCrossFadeTransitions()` （iOS）

```tsx
static prefersCrossFadeTransitions(): Promise<boolean>;
```

查询当前是否启用了减弱动态效果和优先交叉淡化过渡设置。返回一个会解析为布尔值的 promise。当优先交叉淡化过渡被启用时结果为 `true`，否则为 `false`。

### 🗑️ `setAccessibilityFocus()`

:::warning[已弃用]
建议改用 eventType 为 `focus` 的 `sendAccessibilityEvent`。
:::

```tsx
static setAccessibilityFocus(reactTag: number);
```

将无障碍焦点设置到某个 React 组件。

在 Android 上，这会调用 `UIManager.sendAccessibilityEvent` 方法，并传入 `reactTag` 和 `UIManager.AccessibilityEventTypes.typeViewFocused` 参数。

:::note
请确保你希望接收无障碍焦点的任何 `View` 都设置了 `accessible={true}`。
:::

### `sendAccessibilityEvent()`

```tsx
static sendAccessibilityEvent(host: HostInstance, eventType: AccessibilityEventTypes);
```

以命令式方式在 React 组件上触发无障碍事件，例如为屏幕阅读器改变聚焦的元素。

:::note
请确保你希望接收无障碍焦点的任何 `View` 都设置了 `accessible={true}`。
:::

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| host Required | HostInstance | 要向其发送事件的组件 ref。 |
| eventType Required | AccessibilityEventTypes | `'click'`（仅 Android）、`'focus'`、`'viewHoverEnter'`（仅 Android）或 `'windowStateChange'`（仅 Android）之一 |
