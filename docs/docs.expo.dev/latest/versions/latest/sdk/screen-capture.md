---
source_url: https://docs.expo.dev/versions/latest/sdk/screen-capture
source_hash: sha256:c54c7f1e37ded56be04699669da2dcc26aed473b593b0a0c5c4ae827a1c754de
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo ScreenCapture

一个允许你保护应用中的屏幕免遭截屏或录屏的库。

Android、iOS，已包含在 Expo Go 中

推荐版本：~58.0.6

`expo-screen-capture` 允许你保护应用中的屏幕免遭截屏或录屏，并在应用处于前台时有人截图的情况下收到通知。你可能想要阻止屏幕捕获的两个最常见原因是：

-   某个屏幕正在显示敏感信息（密码、信用卡数据等）
-   你正在展示不希望被录制和分享的付费内容

这在 Android 上尤其重要，因为 [`android.media.projection`](https://developer.android.com/about/versions/android-5.0.html#ScreenCapture) API 允许第三方应用执行屏幕捕获或屏幕共享（即使该应用处于后台）。

在 Android 上，屏幕捕获回调只有在 Android 14+ 上才无需额外权限就能工作。**在 Android 14+ 上阻止屏幕捕获或使用该回调时，你不需要申请或检查权限。**

如果你想在 Android 13 或更低版本上使用屏幕捕获回调，需要在 **AndroidManifest.xml** 文件中添加 `READ_MEDIA_IMAGES` 权限。你可以在 app config 中使用 `android.permissions` 键。更多信息请参阅 [Android 权限](https://docs.expo.dev/guides/permissions.md#android)。

> `READ_MEDIA_IMAGES` 权限只能为需要广泛访问照片的应用添加。请参阅[关于 Google Play 照片和视频权限政策的说明](https://support.google.com/googleplay/android-developer/answer/14115180)。

> 关于测试屏幕捕获功能：在 Android 模拟器上，可在另一个终端中运行 `adb shell input keyevent 120` 来触发截图。在 iOS 模拟器上，可以从菜单栏使用 **Device** > **Trigger Screenshot** 触发截图。

## 安装

```sh
# npm
npx expo install expo-screen-capture

# yarn
yarn expo install expo-screen-capture

# pnpm
pnpm expo install expo-screen-capture

# bun
bun expo install expo-screen-capture
```

如果你要在[现有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 用法

### 示例：hook

```jsx Screen Capture hook
import { usePreventScreenCapture } from 'expo-screen-capture';
import { Text, View } from 'react-native';

export default function ScreenCaptureExample() {
  usePreventScreenCapture();

  return (
    <View style={{ flex: 1, alignItems: 'center', justifyContent: 'center' }}>
      <Text>As long as this component is mounted, this screen is unrecordable!</Text>
    </View>
  );
}
```

### 示例：命令式阻止屏幕捕获

```jsx Blocking screen capture
import * as ScreenCapture from 'expo-screen-capture';
import { useEffect } from 'react';
import { Button, StyleSheet, View } from 'react-native';

export default function ScreenCaptureExample() {
  const activate = async () => {
    await ScreenCapture.preventScreenCaptureAsync();
  };

  const deactivate = async () => {
    await ScreenCapture.allowScreenCaptureAsync();
  };

  return (
    <View style={styles.container}>
      <Button title="Activate" onPress={activate} />
      <Button title="Deactivate" onPress={deactivate} />
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    alignItems: 'center',
    justifyContent: 'center',
  },
});
```

### 示例：屏幕捕获的回调

```jsx Callback for screen capture
import * as ScreenCapture from 'expo-screen-capture';
import { useEffect } from 'react';
import { Button, StyleSheet, View } from 'react-native';

export default function useScreenCaptureCallback() {
  // Only use this if you add the READ_MEDIA_IMAGES permission to your AndroidManifest.xml
  const hasPermissions = async () => {
    const { status } = await ScreenCapture.requestPermissionsAsync();
    return status === 'granted';
  };

  useEffect(() => {
    let subscription;

    const addListenerAsync = async () => {
      if (await hasPermissions()) {
        subscription = ScreenCapture.addScreenshotListener(() => {
          alert('Thanks for screenshotting my beautiful app 😊');
        });
      } else {
        console.error('Permissions needed to subscribe to screenshot events are missing!');
      }
    };
    addListenerAsync();

    return () => {
      subscription?.remove();
    };
  }, []);
}
```

## API

```js
import * as ScreenCapture from 'expo-screen-capture';
```

## Hooks

### `usePermissions(options)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `options`(optional) | `PermissionHookOptions<object>` |

  

检查或申请检测截图所需的权限。它会同时使用 [`requestPermissionsAsync`](./screen-capture.md#screencapturerequestpermissionsasync) 和 [`getPermissionsAsync`](./screen-capture.md#screencapturegetpermissionsasync) 与权限系统交互。

返回：`[PermissionResponse | null, RequestPermissionMethod<PermissionResponse>, GetPermissionMethod<PermissionResponse>]`

示例

```js
const [status, requestPermission] = ScreenCapture.usePermissions();
```

### `usePreventScreenCapture(key)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `key`(optional) | `string` | 如果提供，可避免该 hook 的多个实例，或 `preventScreenCaptureAsync` 与 `allowScreenCaptureAsync` 方法之间相互冲突。当你有多个活跃组件使用 `allowScreenCaptureAsync` hook 时，该参数很有用。默认值：`'default'` |

  

一个 React hook，在所属组件挂载期间阻止屏幕捕获。

返回：`void`

### `useScreenshotListener(listener)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `listener` | `() => void` | 每当检测到截图时就会被调用的函数。该 hook 会在组件挂载时自动开始监听，并在组件卸载时停止监听。 |

  

一个 React hook，在组件挂载期间监听发生的截图。

返回：`void`

## 方法

### `ScreenCapture.allowScreenCaptureAsync(key)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `key`(optional) | `string` | 这可避免 `preventScreenCaptureAsync` 与 `allowScreenCaptureAsync` 方法的多个实例相互冲突。如果提供，该值必须与传给 `preventScreenCaptureAsync` 的 key 相同，才能重新允许屏幕捕获。默认值：`'default'` |

  

重新允许用户对你的应用进行录屏或截屏。如果你尚未调用 `preventScreenCapture()`，此方法不执行任何操作。

返回：`Promise<void>`

### `ScreenCapture.disableAppSwitcherProtectionAsync()`

支持的平台：iOS。

禁用先前通过 `enableAppSwitcherProtectionAsync` 启用的隐私保护遮罩。

返回：`Promise<void>`

### `ScreenCapture.enableAppSwitcherProtectionAsync(blurIntensity)`

支持的平台：iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `blurIntensity`(optional) | `number` | 模糊效果的强度，从 0.0（不模糊）到 1.0（最大模糊）。默认值为 0.5。默认值：`0.5` |

  

启用一个隐私保护模糊遮罩，在应用不在焦点时隐藏敏感内容。当应用处于应用切换器、后台或处于中断状态（来电、Siri、控制中心等）时，该遮罩会施加可自定义的模糊效果；当应用重新变为活跃状态时，它会自动移除。

它通过防止敏感的应用内容在下列场景中可见，从而提供视觉隐私保护：

-   应用切换器预览
-   后台应用快照
-   非活跃状态下进行的截图

在 Android 上，应用切换器保护由 `preventScreenCaptureAsync()` 使用 FLAG_SECURE 窗口标志自动提供，它会在最近任务预览中显示空白屏幕。

返回：`Promise<void>`

### `ScreenCapture.getPermissionsAsync()`

支持的平台：Android、iOS。

检查用户关于检测截图的权限。

> 只有 Android 需要额外权限来检测截图。在 iOS 设备上，此方法始终解析为 `granted` 的权限响应。

返回：`Promise<PermissionResponse>`

一个 promise，它会解析为 [`PermissionResponse`](./screen-capture.md#permissionresponse) 对象。

### `ScreenCapture.isAvailableAsync()`

支持的平台：Android、iOS。

返回 Screen Capture API 在当前设备上是否可用。

返回：`Promise<boolean>`

一个 promise，它会解析为一个 `boolean`，表示 Screen Capture API 在当前设备上是否可用。

### `ScreenCapture.preventScreenCaptureAsync(key)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `key`(optional) | `string` | 可选。如果提供，可帮助避免 `preventScreenCaptureAsync` 与 `allowScreenCaptureAsync` 方法（以及 `usePreventScreenCapture` hook）的多个实例相互冲突。使用多个 key 时，你需要逐个重新允许，才能重新启用屏幕捕获。默认值：`'default'` |

  

阻止截图和录屏，直到调用 `allowScreenCaptureAsync` 或应用重启为止。如果你已经在阻止屏幕捕获，此方法不执行任何操作（除非你传入一个新的、唯一的 `key`）。

> 在 iOS 上，它会阻止录屏和截图，仅在 iOS 11+（录屏）和 iOS 13+（截图）上可用。在更旧的 iOS 版本上，此方法不执行任何操作。

返回：`Promise<void>`

### `ScreenCapture.requestPermissionsAsync()`

支持的平台：Android、iOS。

请求用户授予检测截图所需的权限。

> 只有 Android 需要额外权限来检测截图。在 iOS 设备上，此方法始终解析为 `granted` 的权限响应。

返回：`Promise<PermissionResponse>`

一个 promise，它会解析为 [`PermissionResponse`](./screen-capture.md#permissionresponse) 对象。

## 事件订阅

### `ScreenCapture.addScreenshotListener(listener)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `listener` | `() => void` | 用户截图时将执行的函数。该函数不接受任何参数。 |

  

添加一个监听器，当应用处于前台时用户每次截图都会触发。

此方法的权限要求取决于你设备的 Android 版本：

-   **Android 13 之前**：需要 `READ_EXTERNAL_STORAGE`。
-   **Android 13**：改为 `READ_MEDIA_IMAGES`。
-   **Android 13 之后**：无需额外权限。你可以使用 [`MediaLibrary.requestPermissionsAsync()`](./media-library.md#medialibraryrequestpermissionsasyncwriteonly-granularpermissions) 申请相应权限。

返回：`EventSubscription`

一个 `Subscription` 对象，你可以用它注销该监听器，方式是调用 `remove()` 或把它传给 `removeScreenshotListener`。

> **已废弃：** 请改用 subscription.remove()。

### `ScreenCapture.removeScreenshotListener(subscription)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `subscription` | `EventSubscription` |

  

移除你提供的订阅，从而不再监听截图。

返回：`void`

### `ScreenCapture.useScreenshotListener(listener)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `listener` | `() => void` | 每当检测到截图时就会被调用的函数。该 hook 会在组件挂载时自动开始监听，并在组件卸载时停止监听。 |

  

一个 React hook，在组件挂载期间监听发生的截图。

返回：`void`

## 接口

### `Subscription`

支持的平台：Android、iOS。

一个订阅对象，便于从 emitter 上移除事件监听器。

Subscription 方法

### `remove()`

支持的平台：Android、iOS。

移除已创建订阅的事件监听器。调用此函数后，该监听器将不再从 emitter 收到任何事件。

返回：`void`

## 类型

### `PermissionHookOptions`

支持的平台：Android、iOS。

字面量类型：`union`

可接受的值为：`PermissionHookBehavior` | `Options`

### `PermissionResponse`

支持的平台：Android、iOS。

通过权限读取与申请函数得到的对象。

| Property | Type | Description |
| --- | --- | --- |
| canAskAgain | `boolean` | 表示是否还能再次向用户申请该特定权限。如果不能，应引导用户前往设置应用以启用/禁用该权限。 |
| expires | `PermissionExpiration` | 决定权限何时过期。 |
| granted | `boolean` | 一个便利布尔值，表示权限是否已授予。 |
| status | [PermissionStatus](./expo.md#permissionstatus) | 决定权限的状态。 |

## 枚举

### `PermissionStatus`

支持的平台：Android、iOS。

#### `DENIED`

`PermissionStatus.DENIED = "denied"`

用户已拒绝该权限。

#### `GRANTED`

`PermissionStatus.GRANTED = "granted"`

用户已授予该权限。

#### `UNDETERMINED`

`PermissionStatus.UNDETERMINED = "undetermined"`

用户尚未授予或拒绝该权限。
