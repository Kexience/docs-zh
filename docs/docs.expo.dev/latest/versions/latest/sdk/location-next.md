---
source_url: https://docs.expo.dev/versions/latest/sdk/location-next
source_hash: sha256:de3bc1088c34dcc5cfecd47c4fa5bd42877d75fe50f8655e954a3a8c9de2fbc8
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Location（next）

一个提供访问设备位置能力的库。

Android、iOS

推荐版本：~58.0.24

> Location API 的 `next` 版本包含在 `expo-location` 库中。它可以与之前的 API 一起使用。由于它处于 beta 阶段，API 可能在不同 SDK 版本之间发生变化。

`expo-location/next` 会读取一次设备位置、在应用打开期间持续监听，并在后台接收位置。在 Android 上，它还允许你选择位置提供方。

## 安装

```sh
# npm
npx expo install expo-location

# yarn
yarn expo install expo-location

# pnpm
pnpm expo install expo-location

# bun
bun expo install expo-location
```

如果你要在[现有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 用法

#### 请求精确位置

默认情况下，权限请求会请求精确位置。在 Android 上，这会同时请求 `ACCESS_COARSE_LOCATION` 和 `ACCESS_FINE_LOCATION`；当用户已经授予了大致位置权限时，对话框会请求将其改为精确位置。在 iOS 上，当用户为该应用关闭了**精确位置**时，请求还会显示系统提示以临时获取完整精度。

```tsx
import { Location, LocationAccuracy } from 'expo-location/next';

async function requestPreciseLocation() {
  const { granted, accuracy } = await Location.requestForegroundPermissions();
  if (!granted) {
    return;
  }
  if (accuracy === LocationAccuracy.REDUCED) {
    // The user declined precise location. Positions are accurate to kilometers, not meters.
  }
  const position = await Location.getPosition();
  if (!position) {
    return;
  }
  const { coordinates, horizontalAccuracy } = position;
  console.log(coordinates, horizontalAccuracy);
}
```

iOS 的提示会显示一条默认消息，可以用 config plugin 选项 `locationFullAccuracyPermission` 替换它。

#### 请求大致位置

大致位置的精度是公里级而不是米级。要获取它，请用 `accuracy: RequestPermissionsAccuracyOption.REDUCED` 请求权限。

在 Android 上，这只请求 `ACCESS_COARSE_LOCATION`，因此权限对话框不会提供精确位置选项。

在 iOS 上，应用不会请求升级到精确位置。要让大致位置成为权限对话框中的默认选项，请在 config plugin 中把 `isIosReducedAccuracyByDefault` 设为 `true`。如果应用从不请求精确位置，还请把 `locationFullAccuracyPermission` 设为 `false`，以省略临时完整精度提示的用途说明字符串：

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-location",
        {
          "isIosReducedAccuracyByDefault": true,
          "locationFullAccuracyPermission": false
        }
      ]
    ]
  }
}
```

然后请求降低后的精度：

```tsx
import { Location, RequestPermissionsAccuracyOption } from 'expo-location/next';

async function requestApproximateLocation() {
  const { granted } = await Location.requestForegroundPermissions({
    accuracy: RequestPermissionsAccuracyOption.REDUCED,
  });
  if (!granted) {
    return;
  }
  const position = await Location.getPosition();
  if (!position) {
    return;
  }
  const { coordinates, horizontalAccuracy } = position;
  console.log(coordinates, horizontalAccuracy);
}
```

#### 获取一次位置

`getPosition` 会解析为单个定位结果。如果缓存的定位结果比 `maxCachedAge` 更年轻，它就返回该缓存结果。否则，它最多等待 `timeout` 秒以获取新的定位结果，若没有等到则回退到上一次已知位置。这两个值都以秒为单位。在对新鲜度有要求时请检查 `timestamp`。

当 `timeout` 设为 `0` 时，调用会立即解析为上一次已知位置，而不会请求新的定位结果。

```tsx
import { Location, LocationProfile } from 'expo-location/next';

async function getFreshPosition() {
  const position = await Location.getPosition({
    maxCachedAge: 30,
    timeout: 15,
    profile: LocationProfile.DEFAULT,
  });
  if (!position) {
    console.log('No location available');
    return null;
  }
  const ageSeconds = (Date.now() - position.timestamp) / 1000;
  if (ageSeconds > 30) {
    console.log(`Fell back to a fix from ${Math.round(ageSeconds)} seconds ago`);
  }
  return position;
}
```

#### 查询当前位置的地址

使用 `reverseGeocode` 把设备坐标转换为地址。设置 `locale` 可以请求特定语言的地址。在 Android 上，设备必须有一个地理编码后端，Google Play services 就提供了这样一个后端。

```tsx
import { Location } from 'expo-location/next';

async function getCurrentAddress() {
  const { granted } = await Location.requestForegroundPermissions();
  if (!granted) {
    return null;
  }
  const position = await Location.getPosition();
  if (!position) {
    return null;
  }
  const [address] = await Location.reverseGeocode(position.coordinates, {
    locale: 'en-US',
  });
  return address?.formattedAddress ?? null;
}
```

#### 处理被拒绝的权限

当用户拒绝权限时，`canAskAgain` 表示系统是否会再次显示对话框。当它为 `false` 时，授予该权限的唯一途径是系统设置，所以应引导用户去那里。

```tsx
import { Location } from 'expo-location/next';
import { Linking } from 'react-native';

async function ensureForegroundPermission() {
  const permission = await Location.requestForegroundPermissions();
  if (permission.granted) {
    return true;
  }
  if (!permission.canAskAgain) {
    await Linking.openSettings();
  }
  return false;
}
```

#### 请求后台权限

在 Android 上，后台权限需要先获得前台权限。如果前台权限未授予，请求会抛出错误。要在后台接收位置，还需要在 Android 上声明后台权限，并在 iOS 上启用后台模式。在 config plugin 中同时启用这两项：

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-location",
        {
          "isIosBackgroundLocationEnabled": true,
          "isAndroidBackgroundLocationEnabled": true
        }
      ]
    ]
  }
}
```

在 Android 11 及更高版本上，系统会打开应用的设置页面而不是对话框。当用户返回时请求才会解析。

`isAndroidBackgroundLocationEnabled` 会添加五个权限：`ACCESS_BACKGROUND_LOCATION`、`RECEIVE_BOOT_COMPLETED`、`FOREGROUND_SERVICE`、`FOREGROUND_SERVICE_LOCATION` 和 `POST_NOTIFICATIONS`。后三个用于位置前台服务；把 `isAndroidForegroundServiceEnabled` 设为 `false` 就可以不添加它们。

在 iOS 上，请求会显示**改为始终允许**对话框。选择**仅在使用期间允许**会解析为 `status: "denied"` 和 `scope: "whenInUse"`，因为前台权限仍然保持已授予状态。

```tsx
import { Location, LocationScope } from 'expo-location/next';

async function requestBackgroundPermission() {
  const { granted } = await Location.requestForegroundPermissions();
  if (!granted) {
    return false;
  }
  const { scope } = await Location.requestBackgroundPermissions();
  return scope === LocationScope.ALWAYS;
}
```

#### 在屏幕上显示实时位置

`watchPosition` 返回一个用于控制原生监听器的句柄。屏幕失去焦点时暂停它，屏幕恢复时继续它，屏幕卸载时释放它。失去焦点的屏幕仍然挂载在其他标签页、被推入的屏幕或模态视图之后。在 Android 上，除非有位置前台服务在运行，否则当应用处于后台时监听器也会自行暂停。

```tsx
import { Location, LocationProfile, PositionWatchHandle } from 'expo-location/next';
import { useFocusEffect } from 'expo-router';
import { useCallback, useEffect, useRef } from 'react';

export default function LiveMapScreen() {
  const watcher = useRef<PositionWatchHandle | null>(null);

  useEffect(() => {
    watcher.current = Location.watchPosition({
      profile: LocationProfile.OTHER_NAVIGATION,
      onPosition: position => console.log(position.coordinates),
      onError: error => console.warn(error.message),
    });
    return () => {
      watcher.current?.dispose();
      watcher.current = null;
    };
  }, []);

  useFocusEffect(
    useCallback(() => {
      watcher.current?.resume();
      return () => watcher.current?.pause();
    }, [])
  );

  return null;
}
```

#### 处理位置服务被关闭的情况

位置服务是设备级的开关，与应用的权限是分开的。服务关闭时，任何应用都收不到位置。在 Android 上，`enableLocationServices` 会请求用户开启它们：Google Play services 会显示一个应用内提示，而 Android 提供方会打开系统设置。两者都要求应用处于前台并且有当前的 Activity。在 iOS 上，只有用户自己才能在「设置」中开启它们。

```tsx
import { Location } from 'expo-location/next';
import { Alert, Platform } from 'react-native';

async function ensureLocationServices() {
  if (Location.hasLocationServicesEnabled()) {
    return true;
  }
  if (Platform.OS === 'android') {
    return Location.enableLocationServices();
  }
  Alert.alert(
    'Location Services are off',
    'Turn them on in Settings > Privacy & Security > Location Services.'
  );
  return false;
}
```

#### 在后台接收位置

要在应用处于后台时接收位置，请用 `defineLocationTask` 在模块顶层定义一个任务。然后用 `LocationUpdatesHandle` 开始投递。这需要 `expo-task-manager`、后台权限、在 Android 上声明 `ACCESS_BACKGROUND_LOCATION` 和 `RECEIVE_BOOT_COMPLETED`，以及在 iOS 上启用 `location` 后台模式。在 config plugin 中启用后两项：

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-location",
        {
          "isIosBackgroundLocationEnabled": true,
          "isAndroidBackgroundLocationEnabled": true
        }
      ]
    ]
  }
}
```

应用进程结束后位置仍会继续到达；系统会在后台启动应用来投递它们。当应用处于后台时，Android 每小时只投递几次位置。

```ts locationTask.ts
import { defineLocationTask } from 'expo-location/next';

defineLocationTask({
  onPosition: position => {
    console.log('Background position', position.coordinates);
  },
  onError: error => {
    console.warn('Background updates failed', error.message);
  },
});
```

从根布局中导入那个模块，这样每次启动时任务都存在，包括系统终止应用之后的重启：

```tsx app/_layout.tsx
import '../locationTask';
```

然后在屏幕中控制投递：

```tsx app/index.tsx
import {
  Location,
  LocationProfile,
  LocationScope,
  LocationUpdatesHandle,
} from 'expo-location/next';
import { useEffect, useState } from 'react';
import { Button, View } from 'react-native';

const locationUpdates = new LocationUpdatesHandle().withProfile(LocationProfile.LOW_POWER);

export default function TrackingScreen() {
  const [isTracking, setIsTracking] = useState(false);

  useEffect(() => {
    locationUpdates.hasStarted().then(setIsTracking);
  }, []);

  async function start() {
    const foreground = await Location.requestForegroundPermissions();
    if (!foreground.granted) {
      return;
    }
    const { scope } = await Location.requestBackgroundPermissions();
    if (scope !== LocationScope.ALWAYS) {
      return;
    }
    await locationUpdates.start();
    setIsTracking(true);
  }

  async function stop() {
    await locationUpdates.stop();
    setIsTracking(false);
  }

  return (
    <View>
      <Button
        title={isTracking ? 'Stop tracking' : 'Start tracking'}
        onPress={isTracking ? stop : start}
      />
    </View>
  );
}
```

在 Android 上，对后台任务而言 profile 的含义与对监听器不同。`LOW_POWER` 会在两次位置之间等待更长时间、批量投递，并跳过与上一次位置接近的位置，因此一直静止的设备可能不会产生任何位置。`AUTOMOTIVE_NAVIGATION` 会以系统允许的最快频率投递，不做批量处理，也不做距离过滤。

两侧默认使用同一个任务名，因此你可以省略它。要运行多个任务，请给每个任务各自的名字，并把该名字同时传给 `defineLocationTask` 和 `LocationUpdatesHandle` 构造函数。

#### 启动后台会话

在 Android 8 及更高版本上，当应用处于后台时监听器会停止，位置任务也很少触发。如果你希望在后台持续获得位置定位流，请用 `ensureBackgroundSessionStarted` 启动一个后台会话。该会话以带通知的位置前台服务形式运行。你只能在应用处于前台时启动它。它需要 `FOREGROUND_SERVICE` 和 `FOREGROUND_SERVICE_LOCATION` 权限，因此请在 config plugin 中把 `isAndroidForegroundServiceEnabled` 设为 `true`。

对 `ensureBackgroundSessionStarted` 的调用会持久化传给它的配置。只要该配置存在，每当应用进入前台时模块都会重启后台会话，即使应用被关闭后又重新打开也是如此。

```tsx
import { Location } from 'expo-location/next';
import { Platform } from 'react-native';

async function startTracking() {
  if (Platform.OS !== 'android') {
    return;
  }
  const { granted } = await Location.requestForegroundPermissions();
  if (!granted) {
    return;
  }
  await Location.requestNotificationPermissions();
  await Location.ensureBackgroundSessionStarted({
    notificationTitle: 'Tracking your route',
    notificationBody: 'Tap to return to the app',
  });
}

async function stopTracking() {
  if (Platform.OS !== 'android') {
    return;
  }
  await Location.stopBackgroundSession();
}
```

如果你不再需要后台会话，需要手动用 `stopBackgroundSession` 停止它。

## API

```js
import { Location } from 'expo-location/next';
```

## Hooks

### `useBackgroundLocationPermissions(options)`

支持平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `options`(optional) | PermissionHookOptions<[RequestPermissionsOptions](./location-next.md#requestpermissionsoptions)\> |

  

在组件中检查或请求后台位置权限。参见[请求后台权限](./location-next.md#request-the-background-permission)。

返回：`[LocationPermissionResponse | null, RequestPermissionMethod<LocationPermissionResponse>, GetPermissionMethod<LocationPermissionResponse>]`

示例

```tsx
const [foreground, requestForeground] = useForegroundLocationPermissions();
const [background, requestBackground] = useBackgroundLocationPermissions();

if (!foreground?.granted) {
  return <Button title="Allow location" onPress={requestForeground} />;
}
if (background?.scope !== LocationScope.ALWAYS) {
  return <Button title="Allow background location" onPress={requestBackground} />;
}
```

### `useForegroundLocationPermissions(options)`

支持平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `options`(optional) | PermissionHookOptions<[RequestPermissionsOptions](./location-next.md#requestpermissionsoptions)\> |

  

在组件中检查或请求前台位置权限。参见[请求精确位置](./location-next.md#request-the-precise-location)。

返回：`[LocationPermissionResponse | null, RequestPermissionMethod<LocationPermissionResponse>, GetPermissionMethod<LocationPermissionResponse>]`

示例

```tsx
const [permission, requestPermission] = useForegroundLocationPermissions();

if (!permission?.granted) {
  return <Button title="Allow location" onPress={requestPermission} />;
}
```

### `useLocationServices()`

支持平台：Android、iOS。

跟踪位置服务是否开启，并在应用每次返回前台时重新读取该开关。`enable` 会调用 `enableLocationServices`，因此它只在 Android 上有效。参见[处理位置服务被关闭的情况](./location-next.md#handle-location-services-turned-off)。

返回：`[enabled: boolean, enable: undefined]`

示例

```tsx
const [enabled, enable] = useLocationServices();

if (!enabled) {
  return <Button title="Turn on location services" onPress={enable} />;
}
```

### `useNotificationPermissions(options)`

支持平台：Android。

| Parameter | Type |
| --- | --- |
| `options`(optional) | `PermissionHookOptions<object>` |

  

检查或请求发布通知的权限。

返回：`[PermissionResponse | null, RequestPermissionMethod<PermissionResponse>, GetPermissionMethod<PermissionResponse>]`

## 类

### `LocationProvider`

支持平台：Android。

位置提供方是在 Android 上为位置请求提供服务的后端。每个静态方法都会返回一个提供方，可传给 `setLocationProvider`。默认实现会先尝试 Google Play services，失败后回退到 Android 框架，因此大多数应用都不需要用到它。

LocationProvider 方法

### `Android()`

支持平台：Android。

Android 框架的 `LocationManager`，无需 Google Play services 即可使用。

返回：`SharedRef<'LocationProvider'>`

### `Fallback(providers)`

支持平台：Android。

| Parameter | Type | Description |
| --- | --- | --- |
| `providers` | [SharedRef[]](https://docs.expo.dev/versions/v58.0.0/sdk/expo.md#sharedreftype) | 要尝试的提供方，最优先的放在前面。 |

  

按顺序尝试这些提供方，并使用第一个能够处理该请求的提供方。

返回：`SharedRef<'LocationProvider'>`

### `Gms()`

支持平台：Android。

来自 Google Play services 的融合位置提供方。当 Google Play services 缺失时，使用该提供方的位置请求会抛出错误。

返回：`SharedRef<'LocationProvider'>`

### `LocationUpdatesHandle`

支持平台：Android、iOS。

启动和停止向用 `defineLocationTask` 定义的任务投递位置。该投递已在系统中注册，因此它的生命周期长于 JS 上下文：它能经受应用进入后台，而在有后台权限时，还能经受应用被终止。

在 Android 上，应用进程结束后位置仍会继续到达。这需要后台权限。当应用处于后台且没有位置前台服务在运行时，Android 会限制投递频率。该句柄在构造期间会保持选定的提供方；要使用其他提供方，请构造一个新的句柄。

在 iOS 上，位置来自 `CLLocationUpdate.liveUpdates`。需要 `location` 后台模式和前台权限。

参见[在后台接收位置](./location-next.md#receive-positions-in-the-background)。

LocationUpdatesHandle 方法

### `hasStarted()`

支持平台：Android、iOS。

检查该投递是否已在系统中注册。它在应用重启后会保持注册状态，因此请在启动时检查它，然后再调用 `start()`。

返回：`Promise<boolean>`

### `start()`

支持平台：Android、iOS。

在系统中注册该投递，并开始向任务发送位置。

在 Android 上，即使提供方拒绝了更新请求，该 Promise 也会解析。

返回：`Promise<void>`

### `status()`

支持平台：Android。

读取任务的状态。该状态存在于应用进程中，因此进程每次重启时它都会重置，即使任务仍在系统中保持注册。

返回：`BackgroundTaskStatus`

### `stop()`

支持平台：Android、iOS。

注销该投递。位置不再到达，应用也不会再为它而被重新启动。

返回：`Promise<void>`

### `withProfile(profile)`

支持平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `profile` | [LocationProfile](./location-next.md#locationprofile) |

  

为下一次 `start()` 暂存 profile。它对已在运行的投递没有影响；要应用它，请调用 `stop()` 再调用 `start()`。

返回：`this`

同一个句柄，用于链式调用。

### `PositionWatchHandle`

支持平台：Android、iOS。

控制正在运行的位置监听器。使用 `watchPosition()` 创建一个。

在 Android 8 及更高版本上，当应用进入后台时监听器会停止发出定位结果，回到前台时再恢复。后台会话可以让它在后台继续运行。参见[启动后台会话](./location-next.md#start-a-background-session)。

参见[在屏幕上显示实时位置](./location-next.md#show-live-position-on-a-screen)。

PositionWatchHandle 方法

### `addListener(onPosition, onError)`

支持平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `onPosition` | (position: [Position](./location-next.md#position)) => void | 投递新位置时调用。 |
| `onError`(optional) | (error: [PositionWatchError](./location-next.md#positionwatcherror)) => void | 发生错误时调用。 |

  

订阅位置事件和错误事件。一个监听器可以有多个订阅者。

返回：`EventSubscription`

一个带有 `remove` 方法的订阅对象，用于停止监听变化。

### `dispose()`

支持平台：Android、iOS。

移除所有订阅者并释放原生监听器。

返回：`void`

### `pause()`

支持平台：Android、iOS。

停止投递位置并释放系统请求，同时保留监听器供 `resume()` 使用。

返回：`void`

### `restart()`

支持平台：Android、iOS。

使用由 `withProfile()` 和 `withInterval()` 暂存的设置重新订阅。它不会恢复已暂停的监听器。

返回：`boolean`

当提供方立即拒绝请求时为 `false`。后续的失败会通过 `onError` 到达。`true` 表示没有发生失败，而不是表示监听器已订阅。在 Android 上，当监听器没有发出请求时（例如应用处于后台时），它也会返回 `true`。

### `resume()`

支持平台：Android、iOS。

在 `pause()` 之后重新请求位置。

返回：`boolean`

当提供方立即拒绝请求时为 `false`。后续的失败（包括 iOS 上以及与 Google Play services 一起使用时的所有失败）会通过 `onError` 到达。`true` 表示没有发生失败，而不是表示监听器已订阅。在 Android 上，当监听器没有发出请求时（例如应用处于后台时），它也会返回 `true`。

### `status()`

支持平台：Android、iOS。

读取监听器当前的标志。

返回：`PositionWatchStatus`

### `withInterval(intervalSeconds)`

支持平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `intervalSeconds` | `number` | 一个大于或等于 `0` 的有限秒数。其他值会抛出错误。 |

  

暂存两次投递位置之间的时间间隔，以秒为单位。在调用 `restart()` 之前它不会生效。当系统没有新的定位结果时，位置到达的频率会降低。`0` 表示投递系统产生的每一个位置。

在 Android 上，它会替换 profile 向提供方请求的更新间隔。在 iOS 上，由系统决定更新速率，早于该间隔到达的位置会被丢弃。

返回：`this`

同一个句柄，用于链式调用。

### `withProfile(profile)`

支持平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `profile` | [LocationProfile](./location-next.md#locationprofile) |

  

为监听器暂存新的 profile。在调用 `restart()` 之前它不会生效。在 Android 上，它会覆盖先前由 `withInterval()` 暂存的间隔；要同时设置两者，请随后再调用 `withInterval()`。

返回：`this`

同一个句柄，用于链式调用。

## 方法

### `defineLocationTask(options)`

支持平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `options` | [LocationTaskOptions](./location-next.md#locationtaskoptions) | 任务名，以及用于位置和错误的回调。 |

  

定义接收由 `LocationUpdatesHandle` 启动的位置投递的任务。它封装了 `TaskManager.defineTask`，因此请在启动时导入的模块的全局作用域中调用它。参见[在后台接收位置](./location-next.md#receive-positions-in-the-background)。

返回：`void`

## 命名空间

### `Location`

支持平台：Android、iOS。

Location 方法

### `enableLocationServices()`

支持平台：Android。

请求用户开启位置服务。使用 GMS 提供方时，这是一个应用内对话框；使用 Android 提供方时，它会打开系统「设置」，并在用户返回时解析。如果服务已经开启，则解析为 `true`。参见[处理位置服务被关闭的情况](./location-next.md#handle-location-services-turned-off)。

返回：`Promise<boolean>`

一个 Promise，在用户作答后如果服务已开启则解析为 `true`。

### `ensureBackgroundSessionStarted(options)`

支持平台：Android。

| Parameter | Type |
| --- | --- |
| `options`(optional) | [BackgroundSessionOptions](./location-next.md#backgroundsessionoptions) |

  

启动前台服务，让位置更新在应用处于后台时继续流动。如果该服务已经被提升为前台，则用给定的选项重新发布它的通知。

启动该服务要求应用处于前台。当没有服务在运行时，从后台发起的调用会被拒绝，但它仍会持久化 `options`，因此服务会在应用下次进入前台时启动。

该服务会保留 `options`，并在应用被关闭后又重新打开时重启。省略 `options` 时使用持久化的配置，若未设置则使用默认配置。

在 Android 7 及更低版本上不做任何事，因为这些版本的后台位置从不受限制。

缺少 `POST_NOTIFICATIONS` 权限不算错误。服务仍会运行，但它的通知不会出现在通知抽屉中。

参见[启动后台会话](./location-next.md#start-a-background-session)。

返回：`Promise<void>`

### `geocode(address, options)`

支持平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `address` | `string` | 要查找的文本，例如 `1 Infinite Loop, Cupertino`。 |
| `options`(optional) | [GeocodeOptions](./location-next.md#geocodeoptions) | 结果的语言。 |

  

查找与地址字符串匹配的地点。需要网络连接。

返回：`Promise<Address[]>`

一个 Promise，解析为匹配的地址；没有匹配项时解析为空数组。

示例

```ts
const [match] = await Location.geocode('1 Infinite Loop, Cupertino');
if (match) {
  console.log(match.coordinates.latitude, match.coordinates.longitude);
}
```

### `getBackgroundPermissions()`

支持平台：Android、iOS。

在不询问用户的情况下检查后台位置权限。

返回：`Promise<LocationPermissionResponse>`

一个 Promise，解析为当前的权限。授予时 `scope` 为 `always`。只有当同时授予了前台权限时 `granted` 才为 true，而 `status` 只反映后台权限。

### `getBackgroundSessionStatus()`

支持平台：Android。

读取后台会话的当前状态。

参见[启动后台会话](./location-next.md#start-a-background-session)。

返回：`BackgroundSessionStatus`

### `getForegroundPermissions()`

支持平台：Android、iOS。

在不询问用户的情况下检查前台位置权限。

返回：`Promise<LocationPermissionResponse>`

一个 Promise，解析为当前的权限，包括它的范围和精度。

### `getNotificationPermissions()`

支持平台：Android。

检查用户发布通知的权限。参见[启动后台会话](./location-next.md#start-a-background-session)。

返回：`Promise<PermissionResponse>`

一个 Promise，解析为 `PermissionResponse` 类型的对象。

### `getPosition(getPositionOptions)`

支持平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `getPositionOptions`(optional) | [GetPositionOptions](./location-next.md#getpositionoptions) | 位置请求的选项。 |

  

解析为单个定位结果。它返回缓存结果，前提是该结果比 `maxCachedAge` 更年轻。否则，它会最多等待 `timeout` 秒以获取新的定位结果，若没有等到则回退到上一次已知位置。当 `timeout` 为 `0` 时，它会立即返回上一次已知位置。在对新鲜度有要求时请检查 `timestamp`。

在 Android 上，当位置服务关闭时，调用仍会解析为上一次已知位置，如果没有则为 `null`。

返回：`Promise<Position | null>`

一个 Promise，解析为位置，或当设备没有位置时解析为 `null`。

示例

```ts
const position = await Location.getPosition({ maxCachedAge: 60, timeout: 10 });
if (!position) {
  console.log('No location available');
  return;
}
const ageSeconds = (Date.now() - position.timestamp) / 1000;
if (ageSeconds > 60) {
  console.log(
    `Last known location from ${Math.round(ageSeconds)} s ago, no fresh fix within the timeout`
  );
}
console.log(position.coordinates.latitude, position.coordinates.longitude);
```

### `getSelectedLocationProviderName()`

支持平台：Android。

获取当前正在投递位置的提供方名称：`GMS`、`Android`，或某个回退链，例如默认的 `Fallback: GMS -> Android`。

返回：`string`

### `hasLocationServicesEnabled()`

支持平台：Android、iOS。

检查整个设备的位置服务是否开启。这是系统开关而不是应用的权限：服务关闭时，即使应用已获授权，也收不到位置。参见[处理位置服务被关闭的情况](./location-next.md#handle-location-services-turned-off)。

返回：`boolean`

### `requestBackgroundPermissions(options)`

支持平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `options`(optional) | [RequestPermissionsOptions](./location-next.md#requestpermissionsoptions) | 要请求的精度 |

  

请求用户授予在应用处于后台时读取位置的权限。在 Android 上，当清单中缺少 `ACCESS_BACKGROUND_LOCATION` 或前台权限未授予时，它会抛出错误。在 iOS 上，选择**仅在使用期间允许**会解析为 `status` 为 `denied`、`scope` 为 `whenInUse`。

参见[请求后台权限](./location-next.md#request-the-background-permission)。

返回：`Promise<LocationPermissionResponse>`

一个 Promise，在用户作答后解析为权限。

### `requestForegroundPermissions(options)`

支持平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `options`(optional) | [RequestPermissionsOptions](./location-next.md#requestpermissionsoptions) | 要请求的精度。 |

  

请求用户授予在应用处于前台时读取位置的权限。只有当权限尚未确定时才会显示系统对话框；之后它会解析为当前状态，因此请检查 `canAskAgain` 来了解用户是否需要去系统设置中操作。

参见[请求精确位置](./location-next.md#request-the-precise-location)和[处理被拒绝的权限](./location-next.md#handle-a-denied-permission)。

返回：`Promise<LocationPermissionResponse>`

一个 Promise，在用户作答后解析为权限。

### `requestNotificationPermissions()`

支持平台：Android。

请求用户授予发布通知的权限。在 Android 12 及更低版本上不会显示对话框，结果会报告该应用的通知是否已开启。

参见[启动后台会话](./location-next.md#start-a-background-session)。

返回：`Promise<PermissionResponse>`

一个 Promise，解析为 `PermissionResponse` 类型的对象。

### `reverseGeocode(coordinates, options)`

支持平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `coordinates` | [Coordinates](./location-next.md#coordinates) | 要查询的点。 |
| `options`(optional) | [ReverseGeocodeOptions](./location-next.md#reversegeocodeoptions) | 结果的语言。 |

  

查找给定坐标处的地址。需要网络连接。

返回：`Promise<Address[]>`

一个 Promise，解析为该点处的地址；没有时解析为空数组。

示例

```ts
const position = await Location.getPosition();
if (position) {
  const [address] = await Location.reverseGeocode(position.coordinates);
  console.log(address?.formattedAddress);
}
```

### `setLocationProvider(provider)`

支持平台：Android。

| Parameter | Type | Description |
| --- | --- | --- |
| `provider` | [SharedRef](https://docs.expo.dev/versions/v58.0.0/sdk/expo.md#sharedreftype)<'LocationProvider'\> | 来自 `LocationProvider` 的提供方。 |

  

选择为之后所有位置请求提供服务的提供方。

返回：`void`

### `stopBackgroundSession()`

支持平台：Android。

停止前台服务并清除持久化的配置。

参见[启动后台会话](./location-next.md#start-a-background-session)。

返回：`Promise<void>`

### `watchPosition(options)`

支持平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `options` | [WatchPositionParams](./location-next.md#watchpositionparams) | profile，以及用于位置和错误的回调。 |

  

开始监听位置并返回控制该监听器的句柄。

参见[在屏幕上显示实时位置](./location-next.md#show-live-position-on-a-screen)。

返回：`PositionWatchHandle`

用于控制监听器的句柄。

示例

```ts
const watcher = Location.watchPosition({
  profile: LocationProfile.FITNESS,
  onPosition: (position) => console.log(position.coordinates),
  onError: (error) => console.warn(error.code, error.message),
});

// When the positions are no longer needed:
watcher.dispose();
```

## 类型

### `Address`

支持平台：Android、iOS。

一个地址及其所代表的坐标。对于某个地点，平台不认识的字段为 `null`。

示例

```ts
{
  coordinates: { latitude: 37.3317, longitude: -122.0301 },
  name: '1 Infinite Loop',
  formattedAddress: '1 Infinite Loop, Cupertino, CA 95014, United States',
  city: 'Cupertino',
  country: 'United States',
  isoCountryCode: 'US',
}
```

| Property | Type | Description |
| --- | --- | --- |
| city | `string \| null` | 地址所在城市名称，例如 `Cupertino`。当后端没有该地点的城市信息时，它为 `null`。即使是你叫得出名字的城镇也可能如此，这时城市名通常仍包含在 `formattedAddress` 中。 |
| coordinates | [Coordinates](./location-next.md#coordinates) | 该地点的纬度和经度，以度为单位，例如 `{ latitude: 37.3317, longitude: -122.0301 }`。 |
| country | `string \| null` | 地址所在国家的名称，例如 `United States`。 |
| formattedAddress | `string \| null` | 写在一行里的完整地址，例如 `1 Infinite Loop, Cupertino, CA 95014, United States`。 |
| isoCountryCode | `string \| null` | 地址的 ISO 3166-1 alpha-2 国家代码，例如 `US`。 |
| name | `string \| null` | 地点名称，例如 `1 Infinite Loop`。每个平台都从自己的字段读取它，因此它可能是建筑物、街道、邮政编码或行政区。 |

### `BackgroundSessionOptions`

支持平台：Android。

后台会话的配置。

| Property | Type | Description |
| --- | --- | --- |
| notificationBody(optional) | `string` | 通知正文。省略时通知没有文字。 |
| notificationColor(optional) | `number` | 通知的强调色，为 RGB 整数，例如 `0x2196f3`。设置后通知会带颜色。 |
| notificationTitle(optional) | `string` | 通知标题。默认为应用名称。 |
| stopOnTaskRemoved(optional) | `boolean` | 当用户把应用从最近任务列表中滑掉时是否停止该服务。配置会保持持久化，因此服务会在应用下次进入前台时再次启动。默认为 `false`。 |

### `BackgroundSessionStatus`

支持平台：Android。

后台会话的状态，由 `getBackgroundSessionStatus` 返回。

| Property | Type | Description |
| --- | --- | --- |
| state | [BackgroundSessionState](./location-next.md#backgroundsessionstate) | 前台服务的生命周期状态。 |
| stopOnTaskRemoved | `boolean` | 当前生效的值，在没有服务运行时为 `false`。 |
| unthrottled | `boolean` | 应用处于后台时位置更新是否继续流动。服务被提升为前台时为 `true`，在 Android 7 及更低版本上始终为 `true`，因为这些版本不存在限制。 |

### `BackgroundTaskStatus`

支持平台：Android。

后台位置任务的状态。

| Property | Type | Description |
| --- | --- | --- |
| isRegistered | `boolean` | 任务是否已在系统中注册。 |
| isRunning | `boolean` | 提供方是否接受了更新请求。 |
| lastError | `string \| null` | 上一次更新请求失败的原因，若没有报告失败则为 `null`。 |
| lastFixAt | `number \| null` | 上一次投递位置的 `timestamp`，为自 Unix epoch 起的毫秒数；若从未到达则为 `null`。 |

### `Coordinates`

支持平台：Android、iOS。

一组用十进制度表示的坐标。

示例

```ts
{
 latitude: 40.7128,
 longitude: -74.0060
}
```

| Property | Type | Description |
| --- | --- | --- |
| latitude | `number` | - |
| longitude | `number` | - |

### `GeocodeOptions`

支持平台：Android、iOS。

[`geocode`](./location-next.md#geocodeaddress-options) 的选项。

| Property | Type | Description |
| --- | --- | --- |
| locale(optional) | `string` | 结果中文本字段的语言，为 BCP 47 标记，例如 `en-US`。默认为设备语言。 |

### `GetPositionOptions`

支持平台：Android、iOS。

[`getPosition`](./location-next.md#getpositiongetpositionoptions) 的选项。

| Property | Type | Description |
| --- | --- | --- |
| maxCachedAge(optional) | `number` | 可以返回的缓存位置的最大年龄。以秒为单位。如果在超时时间内没有新的定位结果到达，`getPosition` 会返回缓存的位置，不论它的年龄。默认值：`0` |
| profile(optional) | [LocationProfile](./location-next.md#locationprofile) | 该定位结果所服务的用途。它会改变向操作系统请求位置的方式，并可能影响精度和耗电。在 iOS 上，降低后的精度授权会限制定位结果，与 profile 无关；参见[请求大致位置](./location-next.md#request-an-approximate-location)。默认值：`LocationProfile.DEFAULT` |
| timeout(optional) | `number` | 等待新的定位结果的最长时间。以秒为单位。当 `timeout` 为 `0` 时，`getPosition` 会返回上一次已知位置（如果可用）。在 Android 上，提供方会把它限制在 30 秒。默认值：`30` |

### `LocationPermissionResponse`

支持平台：Android、iOS。

由权限函数返回，带有位置专属的 `scope` 和 `accuracy`。

类型：`PermissionResponse` 扩展自：

| Property | Type | Description |
| --- | --- | --- |
| accuracy | [LocationAccuracy](./location-next.md#locationaccuracy) | 应用接收的是精确位置还是大致位置。 |
| scope | [LocationScope](./location-next.md#locationscope) | 应用何时可以读取位置：始终、仅在使用期间，或完全不能。 |

### `LocationTaskOptions`

支持平台：Android、iOS。

`defineLocationTask` 的参数。

| Property | Type | Description |
| --- | --- | --- |
| onError(optional) | (error: [TaskManagerError](./task-manager.md#taskmanagererror)) => void | 当任务收到错误而不是位置时调用。 |
| onPosition | (position: [Position](./location-next.md#position)) => void | 每次向任务投递位置时调用。 |
| taskName(optional) | `string` | 任务名。必须与传给 `LocationUpdatesHandle` 构造函数的名字一致；两者默认使用同一个名字。 |

### `Position`

支持平台：Android、iOS。

单个定位结果。

示例

```ts
{
  coordinates: { latitude: 50.0614, longitude: 19.9372 },
  horizontalAccuracy: 12.5,   // meters
  timestamp: 1791277756380,   // milliseconds since the Unix epoch
  altitude: 253.1,            // meters above the WGS 84 ellipsoid
  mslAltitude: 212.4,         // meters above mean sea level
  verticalAccuracy: 4.8,      // meters
  mocked: false,
  heading: 87.3,              // degrees clockwise from true north, course over ground
  headingAccuracy: 5,         // degrees
  speed: 1.4,                 // meters per second
  speedAccuracy: 0.3,         // meters per second
}
```

| Property | Type | Description |
| --- | --- | --- |
| altitude | `number \| null` | 高于 WGS 84 椭球面的高度，以米为单位。 |
| coordinates | [Coordinates](./location-next.md#coordinates) | 该定位结果的纬度和经度，以度为单位。 |
| heading | `number \| null` | 设备行进的方向，为从真北起顺时针方向的度数，范围从 `0` 到 `360`。它与设备的朝向无关。 |
| headingAccuracy | `number \| null` | 支持平台：Android 8+、iOS。`heading` 的不确定度，以度为单位。 |
| horizontalAccuracy | `number \| null` | 以 `coordinates` 为中心、设备所处范围的半径，以米为单位。 |
| mocked | `boolean` | 该定位结果是否来自模拟来源，例如模拟器或模拟位置应用。在 Android 12 及更高版本上它映射到 `Location.isMock`，在更早的版本上映射到 `Location.isFromMockProvider()`；在 iOS 上映射到 `CLLocation.sourceInformation.isSimulatedBySoftware`。 |
| mslAltitude | `number \| null` | 支持平台：Android 14+、iOS。高于平均海平面的高度，以米为单位。 |
| speed | `number \| null` | 速度，以米每秒为单位。 |
| speedAccuracy | `number \| null` | 支持平台：Android 8+、iOS。`speed` 的不确定度，以米每秒为单位。 |
| timestamp | `number` | 该定位结果的获取时间，为自 Unix epoch 起的毫秒数。在位置必须新鲜时请检查它，因为定位结果可能早于它被投递的时刻。 |
| verticalAccuracy | `number \| null` | 支持平台：Android 8+、iOS。`altitude` 和 `mslAltitude` 的不确定度，以米为单位。 |

### `PositionUpdate`

支持平台：Android、iOS。

来自原生监听器的一次 `positionChanged` 事件：一个位置或一个错误，绝不会两者兼有。

类型：如下形式的 `object`：

| Property | Type | Description |
| --- | --- | --- |
| data | [Position](./location-next.md#position) | - |
| error | `null` | - |

或如下形式的 `object`：

| Property | Type | Description |
| --- | --- | --- |
| data | `null` | - |
| error | [PositionWatchError](./location-next.md#positionwatcherror) | - |

### `PositionWatchError`

支持平台：Android、iOS。

监听器停止投递位置的原因，传给 `onError`。

| Property | Type | Description |
| --- | --- | --- |
| code | `string` | 失败的稳定标识符，用于在代码中分支处理。 |
| message | `string` | 失败的描述，用于日志和错误界面。 |

### `PositionWatchStatus`

支持平台：Android、iOS。

监听器标志的快照，由 `status()` 返回。

| Property | Type | Description |
| --- | --- | --- |
| areUpdatesAllowed(optional) | `boolean` | 支持平台：Android。监听器是否被允许运行。当应用处于前台或后台会话已被提升为前台时为 `true`，在 Android 7 及更低版本上始终为 `true`，因为这些版本不需要服务。 |
| canDeliverUpdates(optional) | `boolean` | 支持平台：Android。监听器是否能投递位置。当没有系统提供方匹配该请求，或 Google Play services 报告位置不可用时为 `false`。当位置重新可用时它会自行变回 `true`。 |
| isHandleAlive | `boolean` | 该句柄是否还能被恢复到发送状态。仅在释放后为 false。 |
| isInForeground | `boolean` | 应用是否处于前台。在 Android 上，只有当它为 `true` 或位置前台服务正在运行时，监听器才持有系统请求。 |
| isPaused | `boolean` | 是否调用了 `pause()` 且尚未调用 `resume()`。 |
| isStarted | `boolean` | 投递是否已启动。在 Android 上，当至少有一个订阅者附加时为 `true`。 |
| isSubscribed | `boolean` | 监听器是否已订阅位置更新。在 Android 上，这不意味着位置正在到达。请检查 `canDeliverUpdates` 来确认这一点。 |

### `RequestPermissionsOptions`

支持平台：Android、iOS。

[`requestForegroundPermissions`](./location-next.md#requestforegroundpermissionsoptions) 和 [`requestBackgroundPermissions`](./location-next.md#requestbackgroundpermissionsoptions) 的选项。

| Property | Type | Description |
| --- | --- | --- |
| accuracy(optional) | [RequestPermissionsAccuracyOption](./location-next.md#requestpermissionsaccuracyoption) | 要请求的精度。在 Android 上会被 `requestBackgroundPermissions` 忽略。默认值：`RequestPermissionsAccuracyOption.FULL` |

### `ReverseGeocodeOptions`

支持平台：Android、iOS。

[`reverseGeocode`](./location-next.md#reversegeocodecoordinates-options) 的选项。

| Property | Type | Description |
| --- | --- | --- |
| locale(optional) | `string` | 结果中文本字段的语言，为 BCP 47 标记，例如 `en-US`。默认为设备语言。 |

### `WatchPositionParams`

支持平台：Android、iOS。

`watchPosition` 的参数。

| Property | Type | Description |
| --- | --- | --- |
| onError(optional) | (error: [PositionWatchError](./location-next.md#positionwatcherror)) => void | 当监听器无法投递位置时调用，例如应用返回前台后提供方拒绝了请求。 |
| onPosition | (position: [Position](./location-next.md#position)) => void | 每次投递位置时调用。 |
| profile(optional) | [LocationProfile](./location-next.md#locationprofile) | 这些位置所服务的用途。它决定精度和更新频率。默认值：`LocationProfile.DEFAULT` |

## 枚举

### `BackgroundSessionState`

支持平台：Android。

Android 前台服务的生命周期。

#### `NOT_RUNNING`

`BackgroundSessionState.NOT_RUNNING = "NOT_RUNNING"`

没有服务在运行，也没有服务正在启动或停止。

#### `PENDING`

`BackgroundSessionState.PENDING = "PENDING"`

服务处于过渡状态。它要么正在启动且尚未提升为前台，要么正在停止且尚未销毁。

#### `PROMOTED`

`BackgroundSessionState.PROMOTED = "PROMOTED"`

服务正在前台运行。在 Android 13 及更高版本上，只有当授予了 `android.permission.POST_NOTIFICATIONS` 权限时，它的通知才会出现在通知抽屉中。

### `LocationAccuracy`

支持平台：Android、iOS。

#### `FULL`

`LocationAccuracy.FULL = "full"`

应用接收到精确位置。

在 Android 上，授予了 `ACCESS_FINE_LOCATION`。

在 iOS 上，为该应用开启了**精确位置**。

#### `NOT_GRANTED`

`LocationAccuracy.NOT_GRANTED = "notGranted"`

应用无法读取位置。

#### `REDUCED`

`LocationAccuracy.REDUCED = "reduced"`

应用接收到大致位置，精度为公里级而不是米级。

在 Android 上，只授予了 `ACCESS_COARSE_LOCATION`。

在 iOS 上，为该应用关闭了**精确位置**。

### `LocationProfile`

支持平台：Android、iOS。

一种用途，各平台会把它转换为精度、更新间隔和耗电预算。

在 Android 上，它映射为 `LocationRequest` 的优先级、间隔、批处理和更新之间的最小距离。位置监听器与后台位置更新的映射方式不同，后者对大多数 profile 使用更长的间隔。

在 iOS 17 及更高版本上，它映射为 `CLLocationUpdate.LiveConfiguration`；在更早的版本上映射为带有最佳可用精度的 `CLLocationManager` 活动类型。

#### `AIRBORNE`

`LocationProfile.AIRBORNE = "airborne"`

飞行中，例如在飞机或滑翔机上。

在 Android 上，使用高精度和最频繁的更新。

在 iOS 上，`CLLocationUpdate.LiveConfiguration.airborne`。

#### `AUTOMOTIVE_NAVIGATION`

`LocationProfile.AUTOMOTIVE_NAVIGATION = "automotiveNavigation"`

车辆中的逐向导航。

在 Android 上，使用高精度和最频繁的更新。

在 iOS 上，`CLLocationUpdate.LiveConfiguration.automotiveNavigation`。

#### `DEFAULT`

`LocationProfile.DEFAULT = "default"`

通用定位，适用于其他 profile 未覆盖的任何场景。

在 Android 上，使用平衡优先级。

在 iOS 上，`CLLocationUpdate.LiveConfiguration.default`。

#### `FITNESS`

`LocationProfile.FITNESS = "fitness"`

锻炼跟踪，例如跑步或骑行。

在 Android 上，使用高精度和频繁的更新。

在 iOS 上，`CLLocationUpdate.LiveConfiguration.fitness`。

#### `LOW_POWER`

`LocationProfile.LOW_POWER = "lowPower"`

以最低功耗获取粗略位置。

在 Android 上，使用低功耗优先级和最不频繁的更新，提供方可以延迟并批量投递这些更新。Android 提供方会向 `NETWORK_PROVIDER` 请求它，当 `NETWORK_PROVIDER` 不可用时则向 `PASSIVE_PROVIDER` 请求。

在 iOS 上，在所有 iOS 版本上都使用公里级精度并带 3 km 的距离过滤。

#### `OTHER_NAVIGATION`

`LocationProfile.OTHER_NAVIGATION = "otherNavigation"`

步行、骑行或水上导航。

在 Android 上，使用高精度和频繁的更新。

在 iOS 上，`CLLocationUpdate.LiveConfiguration.otherNavigation`。

### `LocationScope`

支持平台：Android、iOS。

#### `ALWAYS`

`LocationScope.ALWAYS = "always"`

在 Android 上，授予了 `ACCESS_BACKGROUND_LOCATION`。

在 iOS 上，授权为 `Always`。

#### `NOT_GRANTED`

`LocationScope.NOT_GRANTED = "notGranted"`

应用无法读取位置。

#### `WHEN_IN_USE`

`LocationScope.WHEN_IN_USE = "whenInUse"`

在 Android 上，授予了 `ACCESS_FINE_LOCATION` 或 `ACCESS_COARSE_LOCATION`，但没有授予 `ACCESS_BACKGROUND_LOCATION`。

在 iOS 上，授权为 `When In Use`。

### `RequestPermissionsAccuracyOption`

支持平台：Android、iOS。

权限请求所要求的精度。

#### `FULL`

`RequestPermissionsAccuracyOption.FULL = "full"`

请求精确位置。

在 Android 上，请求 `ACCESS_FINE_LOCATION` 以及 `ACCESS_COARSE_LOCATION`。

在 iOS 上，当应用持有降低后的精度时，会在权限授予后显示临时完整精度的系统提示。该提示需要 config plugin 默认写入的用途说明字符串；`locationFullAccuracyPermission: false` 会移除它并跳过该提示。

#### `REDUCED`

`RequestPermissionsAccuracyOption.REDUCED = "reduced"`

只请求大致位置。

在 Android 上，只请求 `ACCESS_COARSE_LOCATION`，因此系统对话框不会提供精确位置选项。

在 iOS 上，从不请求提升降低后的精度。

## 权限

### Android

安装 `expo-location` 会添加 `ACCESS_COARSE_LOCATION` 和 `ACCESS_FINE_LOCATION`。

当 `isAndroidBackgroundLocationEnabled` 为 `true` 时，config plugin 会添加其余权限。在新的构建中启用 `ACCESS_BACKGROUND_LOCATION` 或位置前台服务需要提交应用以供审核。参见 Google Play 对[后台位置权限](https://support.google.com/googleplay/android-developer/answer/9799150)和[前台服务](https://support.google.com/googleplay/android-developer/answer/13392821)的要求。

| Android permission | Description |
| --- | --- |
| `ACCESS_COARSE_LOCATION` | 允许应用访问大致位置。或者，你可能需要 ACCESS_FINE_LOCATION。 |
| `ACCESS_FINE_LOCATION` | 允许应用访问精确位置。或者，你可能需要 ACCESS_COARSE_LOCATION。 |
| `ACCESS_BACKGROUND_LOCATION` | 允许应用在后台访问位置。如果你请求此权限，还必须同时请求 ACCESS_COARSE_LOCATION 或 ACCESS_FINE_LOCATION。单独请求此权限不会给你位置访问权限。 |
| `RECEIVE_BOOT_COMPLETED` | 允许应用接收系统完成启动后广播的 Intent.ACTION_BOOT_COMPLETED。允许应用接收系统完成启动后广播的 Intent.ACTION_BOOT_COMPLETED。如果你不请求此权限，届时你将收不到该广播。虽然持有此权限没有任何安全影响，但它会增加系统启动所需的时间，并允许应用在用户不知情的情况下自行运行，从而对用户体验产生负面影响。因此，你必须明确声明你对此功能的使用，以便让用户知晓。 |
| `FOREGROUND_SERVICE` | 允许普通应用使用 Service.startForeground。 |
| `FOREGROUND_SERVICE_LOCATION` | 允许普通应用使用类型为 "location" 的 Service.startForeground。 |
| `POST_NOTIFICATIONS` | 允许应用发布通知 |

### iOS

这个库会使用以下 **Info.plist** 键。config plugin 会为除 `NSLocationDefaultAccuracyReduced` 之外的每个键写入一个默认值。

| Info.plist key | Description |
| --- | --- |
| `NSLocationWhenInUseUsageDescription` | 告知用户应用为什么在应用于前台运行时请求访问用户位置信息的消息。 |
| `NSLocationAlwaysAndWhenInUseUsageDescription` | 告知用户应用为什么始终请求访问用户位置信息的消息。 |
| `NSLocationTemporaryUsageDescriptionDictionary` | 当应用请求临时完整精度时显示的用途说明字符串字典。`expo-location/next` 使用 `ExpoLocationFullAccuracy` 键，由 `locationFullAccuracyPermission` 插件选项写入。 |
| `NSLocationDefaultAccuracyReduced` | 一个布尔值，使权限对话框默认提供大致位置。由 `isIosReducedAccuracyByDefault` 插件选项设置。 |
