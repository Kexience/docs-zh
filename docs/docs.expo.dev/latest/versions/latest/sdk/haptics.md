---
source_url: https://docs.expo.dev/versions/latest/sdk/haptics
source_hash: sha256:df96a23916f35e5ab5abf04ca873a7aac0f89ec58d63ed24498657687210507c
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Haptics

一个提供系统触感反馈访问能力的库，涵盖 Android 上的系统振动效果、iOS 上的触感引擎，以及 web 上的 Web Vibration API。

Android、iOS、Web

推荐版本：~58.0.8

`expo-haptics` 为以下平台提供触感（触摸）反馈：

-   使用 Vibrator 系统服务的 Android 设备。
-   使用 Taptic Engine 的 iOS 10+ 设备。
-   使用 Web Vibration API 的 Web 平台。

在 iOS 上，如果用户设备满足以下任一条件，Taptic 引擎将不产生任何效果：

-   已开启低电量模式。可以通过 [`expo-battery`](./battery.md) 检测。
-   用户在设置中禁用了 Taptic Engine。
-   iOS 相机处于活动状态（以避免不稳定）。
-   iOS 听写处于活动状态（以免干扰麦克风输入）。

在 web 上，该库使用 Web Vibration API。请注意以下事项：

-   浏览器必须支持该 API（查看[浏览器兼容性](https://caniuse.com/vibration)）
-   设备必须具有振动硬件
-   用户必须授予使用振动的权限（通常是自动授予）
-   某些浏览器在特定场景下可能忽略振动（例如后台标签页）

> 如需对触感反馈进行更高级的控制，我们推荐使用 [Pulsar haptics SDK](https://docs.swmansion.com/pulsar/)。它可以让你创建自定义触感模式、使用更丰富的预设集合、构建基于手势的触感反馈，并在 worklet 上运行触感反馈。

## 安装

```sh
# npm
npx expo install expo-haptics

# yarn
yarn expo install expo-haptics

# pnpm
pnpm expo install expo-haptics

# bun
bun expo install expo-haptics
```

如果你是在[已有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保先在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 配置

在 Android 上，该库需要控制设备振动的权限。`VIBRATE` 权限会被自动添加。

## 用法

```jsx Haptics usage
import { StyleSheet, View, Text, Button } from 'react-native';
import * as Haptics from 'expo-haptics';

export default function App() {
  return (
    <View style={styles.container}>
      <Text style={styles.text}>Haptics.selectionAsync</Text>
      <View style={styles.buttonContainer}>
        <Button title="Selection" onPress={() => Haptics.selectionAsync()} />
      </View>
      <Text style={styles.text}>Haptics.notificationAsync</Text>
      <View style={styles.buttonContainer}>
        <Button
          title="Success"
          onPress={
            () =>
              Haptics.notificationAsync(
                Haptics.NotificationFeedbackType.Success
              )
          }
        />
        <Button
          title="Error"
          onPress={
            () =>
              Haptics.notificationAsync(
                Haptics.NotificationFeedbackType.Error
              )
          }
        />
        <Button
          title="Warning"
          onPress={
            () =>
              Haptics.notificationAsync(
                Haptics.NotificationFeedbackType.Warning
              )
          }
        />
      </View>
      <Text style={styles.text}>Haptics.impactAsync</Text>
      <View style={styles.buttonContainer}>
        <Button
          title="Light"
          onPress={
            () => Haptics.impactAsync(Haptics.ImpactFeedbackStyle.Light)
          }
        />
        <Button
          title="Medium"
          onPress={
            () => Haptics.impactAsync(Haptics.ImpactFeedbackStyle.Medium)
          }
        />
        <Button
          title="Heavy"
          onPress={
            () => Haptics.impactAsync(Haptics.ImpactFeedbackStyle.Heavy)
          }
        />
        <Button
          title="Rigid"
          onPress={
            () => Haptics.impactAsync(Haptics.ImpactFeedbackStyle.Rigid)
          }
        />
        <Button
          title="Soft"
          onPress={
            () => Haptics.impactAsync(Haptics.ImpactFeedbackStyle.Soft)
          }
        />
      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    paddingHorizontal: 16,
  },
  text: {
    textAlign: 'center',
  },
  buttonContainer: {
    flexDirection: 'row',
    alignItems: 'stretch',
    marginTop: 10,
    marginBottom: 30,
    justifyContent: 'space-between',
  },
});
```

## API

```js
import * as Haptics from 'expo-haptics';
```

## 方法

### `Haptics.impactAsync(style)`

支持的平台：Android、iOS、Web。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `style`(optional) | [ImpactFeedbackStyle](./haptics.md#impactfeedbackstyle) | 碰撞指示类型，在 Android 上通过 [`Vibrator`](https://developer.android.com/reference/android/os/Vibrator) 模拟，在 iOS 上则直接映射到 [`UIImpactFeedbackStyle`](https://developer.apple.com/documentation/uikit/uiimpactfeedbackgenerator/feedbackstyle)。你可以使用 `Haptics.ImpactFeedbackStyle.{Light, Medium, Heavy, Rigid, Soft}` 之一。默认：`ImpactFeedbackStyle.Medium` |

  

返回：`Promise<void>`

一个 `Promise`，原生侧触感功能被触发后即完成。

> **参见：** 不建议使用 Android 的 `Vibrator` API 来实现触感反馈。**你应改用 [`performAndroidHapticsAsync`](./haptics.md#hapticsperformandroidhapticsasynctype)，它类似 iOS 的触感反馈，且不需要 `VIBRATE` 权限。**

### `Haptics.notificationAsync(type)`

支持的平台：Android、iOS、Web。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `type`(optional) | [NotificationFeedbackType](./haptics.md#notificationfeedbacktype) | 通知反馈类型，在 Android 上通过 [`Vibrator`](https://developer.android.com/reference/android/os/Vibrator) 模拟，在 iOS 上则直接映射到 [`UINotificationFeedbackType`](https://developer.apple.com/documentation/uikit/uinotificationfeedbacktype)。你可以使用 `Haptics.NotificationFeedbackType.{Success, Warning, Error}` 之一。默认：`NotificationFeedbackType.Success` |

  

反馈中使用的通知响应类型。

返回：`Promise<void>`

一个 `Promise`，原生侧触感功能被触发后即完成。

### `Haptics.performAndroidHapticsAsync(type)`

支持的平台：Android。

| 参数 | 类型 |
| --- | --- |
| `type` | [AndroidHaptics](./haptics.md#androidhaptics) |

  

使用设备的触感引擎向用户提供物理反馈。

返回：`Promise<void>`

### `Haptics.selectionAsync()`

支持的平台：Android、iOS、Web。

用于在注册了选择变化时提示用户。

返回：`Promise<void>`

一个 `Promise`，原生侧触感功能被触发后即完成。

## 枚举

### `AndroidHaptics`

支持的平台：Android。

#### `Clock_Tick`

`AndroidHaptics.Clock_Tick = "clock-tick"`

用户按下了时钟的小时刻度或分钟刻度。

#### `Confirm`

`AndroidHaptics.Confirm = "confirm"`

一种触感效果，用于表示用户交互已确认或成功完成。

#### `Context_Click`

`AndroidHaptics.Context_Click = "context-click"`

用户在某对象上执行了上下文点击。

#### `Drag_Start`

`AndroidHaptics.Drag_Start = "drag-start"`

用户开始了一个拖放手势。拖放目标刚刚被"拿起"。

#### `Gesture_End`

`AndroidHaptics.Gesture_End = "gesture-end"`

用户完成了一个手势（例如在软键盘上）。

#### `Gesture_Start`

`AndroidHaptics.Gesture_Start = "gesture-start"`

用户开始了一个手势（例如在软键盘上）。

#### `Keyboard_Press`

`AndroidHaptics.Keyboard_Press = "keyboard-press"`

用户按下了虚拟键盘或软键盘上的按键。

#### `Keyboard_Release`

`AndroidHaptics.Keyboard_Release = "keyboard-release"`

用户松开了虚拟键盘上的按键。

#### `Keyboard_Tap`

`AndroidHaptics.Keyboard_Tap = "keyboard-tap"`

用户按下了软键盘上的按键。

#### `Long_Press`

`AndroidHaptics.Long_Press = "long-press"`

用户对某对象进行了长按，并因此触发了某个操作。

#### `No_Haptics`

`AndroidHaptics.No_Haptics = "no-haptics"`

不应执行任何触感反馈。

#### `Reject`

`AndroidHaptics.Reject = "reject"`

一种触感效果，用于表示用户交互被拒绝或失败。

#### `Segment_Frequent_Tick`

`AndroidHaptics.Segment_Frequent_Tick = "segment-frequent-tick"`

用户在一系列大量可选项之间切换。例如表盘上的分钟或单个百分比。该常量预期非常轻微，以免在快速连续触发时令人不适。如果设备无法产生足够轻微的振动，则可能不产生任何振动。

#### `Segment_Tick`

`AndroidHaptics.Segment_Tick = "segment-tick"`

用户在一系列可选项之间切换。例如列表中的条目或滑块上的离散点。

#### `Text_Handle_Move`

`AndroidHaptics.Text_Handle_Move = "text-handle-move"`

用户在文本字段上移动了选择/插入手柄。

#### `Toggle_Off`

`AndroidHaptics.Toggle_Off = "toggle-off"`

用户把开关或按钮切换到关闭位置。

#### `Toggle_On`

`AndroidHaptics.Toggle_On = "toggle-on"`

用户把开关或按钮切换到开启位置。

#### `Virtual_Key`

`AndroidHaptics.Virtual_Key = "virtual-key"`

用户按下了屏幕上的虚拟按键。

#### `Virtual_Key_Release`

`AndroidHaptics.Virtual_Key_Release = "virtual-key-release"`

用户松开了虚拟按键。

### `ImpactFeedbackStyle`

支持的平台：Android、iOS、Web。

`UIImpactFeedbackGenerator` 对象所模拟碰撞中物体的质量 [`UINotificationFeedbackStyle`](https://developer.apple.com/documentation/uikit/uiimpactfeedbackgenerator/feedbackstyle)。

#### `Heavy`

`ImpactFeedbackStyle.Heavy = "heavy"`

大型、重型用户界面元素之间的碰撞。

#### `Light`

`ImpactFeedbackStyle.Light = "light"`

小型、轻型用户界面元素之间的碰撞。

#### `Medium`

`ImpactFeedbackStyle.Medium = "medium"`

中等大小用户界面元素之间的碰撞。

#### `Rigid`

`ImpactFeedbackStyle.Rigid = "rigid"`

刚性用户界面元素之间的碰撞，表现出少量压缩或弹性。

#### `Soft`

`ImpactFeedbackStyle.Soft = "soft"`

柔软用户界面元素之间的碰撞，表现出大量压缩或弹性。

### `NotificationFeedbackType`

支持的平台：Android、iOS、Web。

`UINotificationFeedbackGenerator` 对象生成的通知反馈类型。[`UINotificationFeedbackType`](https://developer.apple.com/documentation/uikit/uinotificationfeedbackgenerator/feedbacktype)。

#### `Error`

`NotificationFeedbackType.Error = "error"`

表示任务已失败的通知反馈类型。

#### `Success`

`NotificationFeedbackType.Success = "success"`

表示任务已成功完成的通知反馈类型。

#### `Warning`

`NotificationFeedbackType.Warning = "warning"`

表示任务产生了警告的通知反馈类型。
