---
source_url: https://docs.expo.dev/versions/latest/sdk/screen-orientation
source_hash: sha256:09a839aaa4e16926ee0d629c342b4844c0e6c7db752de7d44a18180de6acce70
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo ScreenOrientation

一个用于管理设备屏幕方向的通用库。

Android, iOS, Web, 包含在 Expo Go 中

推荐版本：~58.0.4

屏幕方向（Screen Orientation）定义为图形在设备上绘制的方向。例如，下图中设备的物理方向为竖向和横向，但屏幕方向为纵向。关于设备的物理方向，参见 [Device Motion](./devicemotion.md) 的方向一节。

图片：不同物理方向下的纵向屏幕方向。

在 Android 和 iOS 两个平台上，更改屏幕方向都会覆盖任何系统设置或用户偏好。在 Android 上，可以在考虑用户偏好方向的同时更改屏幕方向。在 iOS 上，应用无法访问用户和系统设置，对屏幕方向的任何更改都会覆盖现有设置。

> Web 的[支持有限](https://caniuse.com/#feat=deviceorientation)。

## iOS 27 及更高版本上的方向锁定 

从 iOS 27 开始，iPhone 应用可以调整大小，例如在 macOS 上的 iPhone 镜像（iPhone Mirroring）中，或在 iPad 上运行时。当应用可调整大小时，系统会把受支持的方向视为偏好而不是要求。这带来两个后果：

-   `lockAsync` 可能不起作用。系统可以拒绝该请求，你的应用仍保持可调整大小。
-   `getOrientationAsync` 可能无法描述应用正在绘制的窗口形状。无论窗口的宽高比如何，iPhone 镜像始终报告纵向方向。

请把界面设计为适应可用空间，而不是依赖固定的方向。在调试版构建中，当系统拒绝方向锁定时，该库会记录一条警告。利用这些警告找出仍然依赖平台不再保证的锁定的界面。

## 安装

```sh
# npm
npx expo install expo-screen-orientation

# yarn
yarn expo install expo-screen-orientation

# pnpm
pnpm expo install expo-screen-orientation

# bun
bun expo install expo-screen-orientation
```

如果你是在[已有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装，请确保在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

### 警告

Apple 在 iOS 9 中为 iPad 添加了对*分屏视图*（split view）模式的支持。这改变了系统处理屏幕方向的方式。简而言之，在 iOS 上，除非你并排打开两个应用，否则你的 iPad 始终处于横向模式。要能够使用此模块锁定屏幕方向，你需要在[应用配置](../../../workflow/configuration.md)中将 [`ios.requireFullScreen`](../config/app.md#requirefullscreen) 设置为 `true`，以禁用对该功能的支持。

在 iOS 27 及更高版本上，`requireFullScreen` 不再能让应用退出可调整大小的状态，因此无法可靠地锁定屏幕方向。参见 [iOS 27 及更高版本上的方向锁定](./screen-orientation.md#orientation-locks-on-ios-27-and-later)。关于*分屏视图*模式的更多信息，请查阅 [Apple 官方文档](https://support.apple.com/en-us/HT207582)。

## 在应用配置中配置

如果你的项目中使用了 config plugin（[Continuous Native Generation (CNG)](../../../workflow/continuous-native-generation.md)），你可以使用 `expo-screen-orientation` 内置的 [config plugin](https://docs.expo.dev/config-plugins/introduction.md) 来配置它。该插件允许你配置各种无法在运行时设置、需要重新构建应用二进制才能生效的属性。如果你的应用**不**使用 CNG，那么你需要手动配置该库。

### 带 config plugin 的 app.json 示例

```json app.json
{
  "expo": {
    "ios": {
      "requireFullScreen": true
    },
    "plugins": [
      [
        "expo-screen-orientation",
        {
          "initialOrientation": "DEFAULT"
        }
      ]
    ]
  }
}
```

### 可配置属性

| Name | Default | Description |
| --- | --- | --- |
| `initialOrientation` | `undefined` | 仅适用于：iOS。设置 iOS 初始屏幕方向。可能的值：`DEFAULT`、`ALL`、`PORTRAIT`、`PORTRAIT_UP`、`PORTRAIT_DOWN`、`LANDSCAPE`、`LANDSCAPE_LEFT`、`LANDSCAPE_RIGHT` |

#### 你是在已有的 React Native 应用中使用这个库吗？

1.  使用 `xed ios` 在 Xcode 中打开 **ios** 目录。如果没有该目录，运行 `npx expo prebuild -p ios` 生成一个。
2.  在 Xcode 中勾选 `Requires Full Screen` 复选框。它应位于 **Project Target** > **General** > **Deployment Info** 下。

## 使用 Expo Router 按屏幕设置方向

如果你使用 [Expo Router](../../../router/introduction.md)，可以使用 [`Stack.Screen`](https://docs.expo.dev/router/advanced/stack.md) 上的 `orientation` 选项按屏幕设置方向。这由 `react-native-screens` 提供支持，是在堆栈导航器中按屏幕设置方向的推荐做法。

```tsx src/app/_layout.tsx
import { Stack } from 'expo-router';

export default function Layout() {
  return (
    <Stack>
      <Stack.Screen name="index" options={{ orientation: 'portrait' }} />
      <Stack.Screen name="landscape" options={{ orientation: 'landscape' }} />
    </Stack>
  );
}
```

## API

```js
import * as ScreenOrientation from 'expo-screen-orientation';
```

## 方法

### `ScreenOrientation.getOrientationAsync()`

支持的平台：Android, iOS, Web。

获取当前屏幕方向。

返回值：`Promise<Orientation>`

返回一个 promise，其结果为反映当前屏幕方向的 [`Orientation`](./screen-orientation.md#orientation) 值。

### `ScreenOrientation.getOrientationLockAsync()`

支持的平台：Android, iOS, Web。

获取当前屏幕方向锁定类型。

返回值：`Promise<OrientationLock>`

返回一个 promise，其结果为 [`OrientationLock`](./screen-orientation.md#orientationlock) 值。

### `ScreenOrientation.getPlatformOrientationLockAsync()`

支持的平台：Android, iOS, Web。

获取平台特定的屏幕方向锁定类型。

返回值：`Promise<PlatformOrientationInfo>`

返回一个 promise，其结果为 [`PlatformOrientationInfo`](./screen-orientation.md#platformorientationinfo) 值。

### `ScreenOrientation.lockAsync(orientationLock)`

支持的平台：Android, iOS, Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `orientationLock` | [OrientationLock](./screen-orientation.md#orientationlock) | 要应用的方向锁定。可能的取值参见 [`OrientationLock`](./screen-orientation.md#orientationlock) 枚举。 |

  

将屏幕方向锁定为特定的 `OrientationLock`。

返回值：`Promise<void>`

返回一个值为 `void` 的 promise，在方向被设置后完成。

示例

```ts
async function changeScreenOrientation() {
  await ScreenOrientation.lockAsync(ScreenOrientation.OrientationLock.LANDSCAPE_LEFT);
}
```

### `ScreenOrientation.lockPlatformAsync(options)`

支持的平台：Android, iOS, Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `options` | [PlatformOrientationInfo](./screen-orientation.md#platformorientationinfo) | 要应用的平台特定锁定。不同的平台格式参见 [`PlatformOrientationInfo`](./screen-orientation.md#platformorientationinfo) 对象类型。 |

  

返回值：`Promise<void>`

返回一个值为 `void` 的 promise，在方向被设置时解析，如果传入了无效的选项或值则拒绝。

### `ScreenOrientation.supportsOrientationLockAsync(orientationLock)`

支持的平台：Android, iOS, Web。

| Parameter | Type |
| --- | --- |
| `orientationLock` | [OrientationLock](./screen-orientation.md#orientationlock) |

  

返回设备是否支持 [`OrientationLock`](./screen-orientation.md#orientationlock) 策略。

返回值：`Promise<boolean>`

返回一个 promise，解析为一个 `boolean` 值，反映是否支持该 orientationLock。

### `ScreenOrientation.unlockAsync()`

支持的平台：Android, iOS, Web。

将屏幕方向恢复为 `OrientationLock.DEFAULT` 策略。

返回值：`Promise<void>`

返回一个值为 `void` 的 promise，在方向被设置后完成。

## 事件订阅

### `ScreenOrientation.addOrientationChangeListener(listener)`

支持的平台：Android, iOS, Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `listener` | [OrientationChangeListener](./screen-orientation.md#orientationchangelistenerevent) | 每次方向更新都会向监听器传入一个带有新的 [`OrientationChangeEvent`](./screen-orientation.md#orientationchangeevent) 的对象。 |

  

当屏幕方向从 `portrait` 变为 `landscape` 或从 `landscape` 变为 `portrait` 时调用 `listener` 函数。例如，当屏幕方向从 `portrait up` 变为 `portrait down` 时不会调用它，但从 `portrait up` 变为 `landscape left` 时会调用它。

返回值：`EventSubscription`

> **已废弃：** 此函数将在未来版本中移除。请改用 `subscription.remove()`。

### `ScreenOrientation.removeOrientationChangeListener(subscription)`

支持的平台：Android, iOS, Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `subscription` | `EventSubscription` | 一个订阅对象，用于管理方向变化时传递给监听器函数的更新。 |

  

取消与 `Subscription` 对象关联的监听器对所有方向变化更新的订阅。

返回值：`void`

> **已废弃：** 此函数将在未来版本中移除。请自行跟踪你的订阅。

### `ScreenOrientation.removeOrientationChangeListeners()`

支持的平台：Android, iOS, Web。

移除所有订阅了方向变化更新的监听器。

返回值：`void`

## 接口

### `Subscription`

支持的平台：Android, iOS, Web。

一个订阅对象，可方便地从事件发射器中移除事件监听器。

Subscription 方法

### `remove()`

支持的平台：Android, iOS, Web。

移除已为其创建订阅的事件监听器。调用此函数后，该监听器将不再从事件发射器接收任何事件。

返回值：`void`

## 类型

### `OrientationChangeEvent`

支持的平台：Android, iOS, Web。

| Property | Type | Description |
| --- | --- | --- |
| orientationInfo | [ScreenOrientationInfo](./screen-orientation.md#screenorientationinfo) | 设备当前的 `ScreenOrientationInfo`。 |
| orientationLock | [OrientationLock](./screen-orientation.md#orientationlock) | 设备当前的 `OrientationLock`。 |

### `OrientationChangeListener(event)`

支持的平台：Android, iOS, Web。

| Parameter | Type |
| --- | --- |
| `event` | [OrientationChangeEvent](./screen-orientation.md#orientationchangeevent) |

返回值：

`void`

### `PlatformOrientationInfo`

支持的平台：Android, iOS, Web。

| Property | Type | Description |
| --- | --- | --- |
| screenOrientationArrayIOS(optional) | [Orientation[]](https://docs.expo.dev/versions/latest/sdk/screen-orientation.md#orientation) | 支持的平台：iOS。在 iOS 平台上允许的方向数组。 |
| screenOrientationConstantAndroid(optional) | `number` | 支持的平台：Android。使用 Android 原生 [API](https://developer.android.com/reference/android/R.attr#screenOrientation) 设置的常量。例如，为了把锁定策略设为 [unspecified](https://developer.android.com/reference/android/content/pm/ActivityInfo.html#SCREEN_ORIENTATION_UNSPECIFIED)，应传入 `-1`。 |
| screenOrientationLockWeb(optional) | [WebOrientationLock](./screen-orientation.md#weborientationlock) | 支持的平台：Web。要在浏览器中应用的 web 方向锁定。 |

### `ScreenOrientationInfo`

支持的平台：Android, iOS, Web。

| Property | Type | Description |
| --- | --- | --- |
| horizontalSizeClass(optional) | [SizeClassIOS](./screen-orientation.md#sizeclassios) | 支持的平台：iOS。设备的[水平尺寸类](https://developer.apple.com/documentation/uikit/uitraitcollection/1623508-horizontalsizeclass)。 |
| orientation | [Orientation](./screen-orientation.md#orientation) | 设备当前的方向。 |
| verticalSizeClass(optional) | [SizeClassIOS](./screen-orientation.md#sizeclassios) | 支持的平台：iOS。设备的[垂直尺寸类](https://developer.apple.com/documentation/uikit/uitraitcollection/1623513-verticalsizeclass)。 |

## 枚举

### `Orientation`

支持的平台：Android, iOS, Web。

#### `UNKNOWN`

`Orientation.UNKNOWN = 0`

未知的屏幕方向。例如，设备平放着，可能放在桌上。

#### `PORTRAIT_UP`

`Orientation.PORTRAIT_UP = 1`

正向竖握的纵向界面方向。

#### `PORTRAIT_DOWN`

`Orientation.PORTRAIT_DOWN = 2`

倒置竖握的纵向界面方向。

#### `LANDSCAPE_LEFT`

`Orientation.LANDSCAPE_LEFT = 3`

左侧的横向界面方向。

#### `LANDSCAPE_RIGHT`

`Orientation.LANDSCAPE_RIGHT = 4`

右侧的横向界面方向。

### `OrientationLock`

支持的平台：Android, iOS, Web。

一个枚举，其值可传给 [`lockAsync`](./screen-orientation.md#screenorientationlockasyncorientationlock) 方法。

> **注意：** `OrientationLock.ALL` 和 `OrientationLock.PORTRAIT` 在不支持 `OrientationLock.PORTRAIT_DOWN` 的设备上无效。

#### `DEFAULT`

`OrientationLock.DEFAULT = 0`

默认方向。在 iOS 上，这将允许除 `Orientation.PORTRAIT_DOWN` 之外的所有方向。在 Android 上，这会让系统决定最佳方向。

#### `ALL`

`OrientationLock.ALL = 1`

全部四种可能的方向

#### `PORTRAIT`

`OrientationLock.PORTRAIT = 2`

任意纵向方向。

#### `PORTRAIT_UP`

`OrientationLock.PORTRAIT_UP = 3`

仅正向竖握的纵向。

#### `PORTRAIT_DOWN`

`OrientationLock.PORTRAIT_DOWN = 4`

仅倒置竖握的纵向。

#### `LANDSCAPE`

`OrientationLock.LANDSCAPE = 5`

任意横向方向。

#### `LANDSCAPE_LEFT`

`OrientationLock.LANDSCAPE_LEFT = 6`

仅左侧横向。

#### `LANDSCAPE_RIGHT`

`OrientationLock.LANDSCAPE_RIGHT = 7`

仅右侧横向。

#### `OTHER`

`OrientationLock.OTHER = 8`

平台特定的方向。这不是一个可以在 [`lockAsync`](./screen-orientation.md#screenorientationlockasyncorientationlock) 中应用的有效策略。

#### `UNKNOWN`

`OrientationLock.UNKNOWN = 9`

未知的屏幕方向锁定。这不是一个可以在 [`lockAsync`](./screen-orientation.md#screenorientationlockasyncorientationlock) 中应用的有效策略。

### `SizeClassIOS`

支持的平台：Android, iOS, Web。

每台 iOS 设备都有一组默认的[尺寸类](https://developer.apple.com/documentation/uikit/uiuserinterfacesizeclass)，在设计界面时你可以把它们作为参考。

#### `UNKNOWN`

`SizeClassIOS.UNKNOWN = 0`

#### `COMPACT`

`SizeClassIOS.COMPACT = 1`

#### `REGULAR`

`SizeClassIOS.REGULAR = 2`

### `WebOrientation`

支持的平台：Android, iOS, Web。

#### `LANDSCAPE_PRIMARY`

`WebOrientation.LANDSCAPE_PRIMARY = "landscape-primary"`

#### `LANDSCAPE_SECONDARY`

`WebOrientation.LANDSCAPE_SECONDARY = "landscape-secondary"`

#### `PORTRAIT_PRIMARY`

`WebOrientation.PORTRAIT_PRIMARY = "portrait-primary"`

#### `PORTRAIT_SECONDARY`

`WebOrientation.PORTRAIT_SECONDARY = "portrait-secondary"`

### `WebOrientationLock`

支持的平台：Android, iOS, Web。

一个表示可在 web 平台上应用的锁定策略的枚举，参照 [W3C 规范](https://w3c.github.io/screen-orientation/#dom-orientationlocktype)建模。这些值可通过 [`lockPlatformAsync`](./screen-orientation.md#screenorientationlockplatformasyncoptions) 方法应用。

#### `ANY`

`WebOrientationLock.ANY = "any"`

#### `LANDSCAPE`

`WebOrientationLock.LANDSCAPE = "landscape"`

#### `LANDSCAPE_PRIMARY`

`WebOrientationLock.LANDSCAPE_PRIMARY = "landscape-primary"`

#### `LANDSCAPE_SECONDARY`

`WebOrientationLock.LANDSCAPE_SECONDARY = "landscape-secondary"`

#### `NATURAL`

`WebOrientationLock.NATURAL = "natural"`

#### `PORTRAIT`

`WebOrientationLock.PORTRAIT = "portrait"`

#### `PORTRAIT_PRIMARY`

`WebOrientationLock.PORTRAIT_PRIMARY = "portrait-primary"`

#### `PORTRAIT_SECONDARY`

`WebOrientationLock.PORTRAIT_SECONDARY = "portrait-secondary"`

#### `UNKNOWN`

`WebOrientationLock.UNKNOWN = "unknown"`
