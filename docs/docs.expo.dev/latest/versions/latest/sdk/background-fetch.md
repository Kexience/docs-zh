---
source_url: https://docs.expo.dev/versions/latest/sdk/background-fetch
source_hash: sha256:6976532d41caa8c8953b60fec75d767bbc97a06b09149efa923302f0a157f02a
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo BackgroundFetch

一个提供执行后台抓取（background fetch）任务 API 的库。

Android、iOS

推荐版本：~58.0.14

> **[已废弃](https://docs.expo.dev/more/release-statuses.md#deprecated)：** `expo-background-fetch` 库正被 [`expo-background-task`](./background-task.md) 中的新版本取代。`expo-background-fetch` 已不再接收补丁，并将在后续版本中移除。

`expo-background-fetch` 提供了执行[后台抓取](https://developer.apple.com/documentation/uikit/core_app/managing_your_app_s_life_cycle/preparing_your_app_to_run_in_the_background/updating_your_app_with_background_app_refresh)任务的 API，允许你在后台周期性运行特定代码来更新应用。该模块底层使用 [TaskManager](./task-manager.md) 原生 API。

## 已知问题

`BackgroundFetch` 只在应用处于后台时有效，应用被终止后或设备重启后都不起作用。更多细节请查看[相关 GitHub issue](https://github.com/expo/expo/issues/3582)。

在 iOS 上，`BackgroundFetch` 库要求你使用[开发构建](https://docs.expo.dev/develop/development-builds/introduction.md)，因为 iOS 的 Expo Go 应用中没有启用 Background Fetch。

## 安装

```sh
# npm
npx expo install expo-background-fetch

# yarn
yarn expo install expo-background-fetch

# pnpm
pnpm expo install expo-background-fetch

# bun
bun expo install expo-background-fetch
```

如果你要在[现有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 配置

为了能在 iOS 上运行后台抓取任务，你需要在应用的 **Info.plist** 文件的 `UIBackgroundModes` 数组中添加 `fetch` 值。这是后台抓取正常工作的必要条件。

**如果你使用 [CNG](../../../workflow/continuous-native-generation.md)**，所需的 `UIBackgroundModes` 配置会由 prebuild 自动写入。

#### 在 iOS 上手动配置 UIBackgroundModes

如果你没有使用持续原生生成（Continuous Native Generation，[CNG](../../../workflow/continuous-native-generation.md)），或者你在手动维护原生 **ios** 项目，那么需要把下面的内容添加到 **Expo.plist** 文件中：

```xml ios/project-name/Supporting/Expo.plist
<key>UIBackgroundModes</key>
<array>
  <string>fetch</string>
</array>
```

## 用法

下面是一个演示如何使用 `expo-background-fetch` 的示例。

```tsx Background Fetch usage
import { useState, useEffect } from 'react';
import { StyleSheet, Text, View, Button } from 'react-native';
import * as BackgroundFetch from 'expo-background-fetch';
import * as TaskManager from 'expo-task-manager';

const BACKGROUND_FETCH_TASK = 'background-fetch';

// 1. Define the task by providing a name and the function that should be executed
// Note: This needs to be called in the global scope (e.g outside of your React components)
TaskManager.defineTask(BACKGROUND_FETCH_TASK, async () => {
  const now = Date.now();

  console.log(`Got background fetch call at date: ${new Date(now).toISOString()}`);

  // Be sure to return the successful result type!
  return BackgroundFetch.BackgroundFetchResult.NewData;
});

// 2. Register the task at some point in your app by providing the same name,
// and some configuration options for how the background fetch should behave
// Note: This does NOT need to be in the global scope and CAN be used in your React components!
async function registerBackgroundFetchAsync() {
  return BackgroundFetch.registerTaskAsync(BACKGROUND_FETCH_TASK, {
    minimumInterval: 60 * 15, // 15 minutes
    stopOnTerminate: false, // android only,
    startOnBoot: true, // android only
  });
}

// 3. (Optional) Unregister tasks by specifying the task name
// This will cancel any future background fetch calls that match the given name
// Note: This does NOT need to be in the global scope and CAN be used in your React components!
async function unregisterBackgroundFetchAsync() {
  return BackgroundFetch.unregisterTaskAsync(BACKGROUND_FETCH_TASK);
}

export default function BackgroundFetchScreen() {
  const [isRegistered, setIsRegistered] = useState(false);
  const [status, setStatus] = useState<BackgroundFetch.BackgroundFetchStatus | null>(null);

  useEffect(() => {
    checkStatusAsync();
  }, []);

  const checkStatusAsync = async () => {
    const status = await BackgroundFetch.getStatusAsync();
    const isRegistered = await TaskManager.isTaskRegisteredAsync(BACKGROUND_FETCH_TASK);
    setStatus(status);
    setIsRegistered(isRegistered);
  };

  const toggleFetchTask = async () => {
    if (isRegistered) {
      await unregisterBackgroundFetchAsync();
    } else {
      await registerBackgroundFetchAsync();
    }

    checkStatusAsync();
  };

  return (
    <View style={styles.screen}>
      <View style={styles.textContainer}>
        <Text>
          Background fetch status:{' '}
          <Text style={styles.boldText}>
            {status && BackgroundFetch.BackgroundFetchStatus[status]}
          </Text>
        </Text>
        <Text>
          Background fetch task name:{' '}
          <Text style={styles.boldText}>
            {isRegistered ? BACKGROUND_FETCH_TASK : 'Not registered yet!'}
          </Text>
        </Text>
      </View>
      <View style={styles.textContainer}></View>
      <Button
        title={isRegistered ? 'Unregister BackgroundFetch task' : 'Register BackgroundFetch task'}
        onPress={toggleFetchTask}
      />
    </View>
  );
}

const styles = StyleSheet.create({
  screen: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
  },
  textContainer: {
    margin: 10,
  },
  boldText: {
    fontWeight: 'bold',
  },
});
```

## 触发后台抓取

后台抓取很难测试，因为它们的触发时机并不规律。好在开发应用时你可以手动触发后台抓取。

在 iOS 上，你可以使用 macOS 上的 `Instruments` 应用来手动触发后台抓取：

1.  打开 Instruments 应用。可以通过 Spotlight（Cmd ⌘ + Space）搜索 Instruments，也可以从 `/Applications/Xcode.app/Contents/Applications/Instruments.app` 打开。
2.  选择 `Time Profiler`
3.  选择你的设备 / 模拟器，并挑选 `Expo Go` 应用
4.  点击左上角的 `Record` 按钮
5.  进入 `Document` 菜单，选择 `Simulate Background Fetch - Expo Go`：

图片：Xcode 菜单中的 Simulate Background Fetch 选项

在 Android 上，你可以把任务的 `minimumInterval` 选项设成一个很小的值，然后像下面这样让应用退到后台：

```tsx
async function registerBackgroundFetchAsync() {
  return BackgroundFetch.registerTaskAsync(BACKGROUND_FETCH_TASK, {
    minimumInterval: 1 * 60, // task will fire 1 minute after app is backgrounded
  });
}
```

## API

```js
import * as BackgroundFetch from 'expo-background-fetch';
```

## 方法

> **已废弃：** 请改用 `expo-background-task` 中的 [`getStatusAsync()`](./background-task.md#backgroundtaskgetstatusasync)。`expo-background-fetch` 包已废弃。

### `BackgroundFetch.getStatusAsync()`

支持的平台：Android、iOS。

获取后台抓取的状态。

返回：`Promise<BackgroundFetchStatus | null>`

返回一个 promise，其完成值为 `BackgroundFetchStatus` 枚举值之一。

> **已废弃：** 请改用 `expo-background-task` 中的 [`registerTaskAsync()`](./background-task.md#backgroundtaskregistertaskasynctaskname-options)。`expo-background-fetch` 包已废弃。

### `BackgroundFetch.registerTaskAsync(taskName, options)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `taskName` | `string` | 要注册的任务名称。任务需要先定义，详情参见 [`TaskManager.defineTask`](./task-manager.md#taskmanagerdefinetasktaskname-taskexecutor)。 |
| `options`(optional) | [BackgroundFetchOptions](./background-fetch.md#backgroundfetchoptions) | 包含后台抓取选项的对象。默认值：`{}` |

  

用给定的名称注册后台抓取任务。已注册的任务会保存到持久化存储中，并在应用初始化后恢复。

返回：`Promise<void>`

示例

```ts
import * as BackgroundFetch from 'expo-background-fetch';
import * as TaskManager from 'expo-task-manager';

TaskManager.defineTask(YOUR_TASK_NAME, () => {
  try {
    const receivedNewData = // do your background fetch here
    return receivedNewData ? BackgroundFetch.BackgroundFetchResult.NewData : BackgroundFetch.BackgroundFetchResult.NoData;
  } catch (error) {
    return BackgroundFetch.BackgroundFetchResult.Failed;
  }
});
```

> **已废弃：** 设置任务间隔时间时，请改用 expo-background-task 包中的 [`registerTaskAsync()`](./background-task.md#backgroundtaskregistertaskasynctaskname-options) 方法，并改为传入 [`BackgroundTaskOptions`](./background-task.md#backgroundtaskoptions) 参数。

### `BackgroundFetch.setMinimumIntervalAsync(minimumInterval)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `minimumInterval` | `number` | 下一次后台抓取可以被调用之前必须经过的秒数。 |

  

设置下一次后台抓取可以被发起之前必须经过的最小秒数。该值仅供参考，并不表示两次抓取之间确切的期望时间。

> 此方法在 Android 上不起任何作用。它是一个全局值，这意味着它可能覆盖通过 Expo Go 打开的另一个应用的设置。

返回：`Promise<void>`

一个 promise，在最小间隔设置完成后兑现。

> **已废弃：** 请改用 `expo-background-task` 中的 [`unregisterTaskAsync()`](./background-task.md#backgroundtaskunregistertaskasynctaskname)。`expo-background-fetch` 包已废弃。

### `BackgroundFetch.unregisterTaskAsync(taskName)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `taskName` | `string` | 要注销的任务名称。 |

  

注销后台抓取任务，应用将不再执行该任务。

返回：`Promise<void>`

一个 promise，在任务完全注销后兑现。

## 接口

### `BackgroundFetchOptions`

支持的平台：Android、iOS。

| Property | Type | Description |
| --- | --- | --- |
| minimumInterval(optional) | `number` | 后续重复的后台抓取闹钟之间不精确的间隔秒数。为尽量减少唤醒次数和电量消耗，最终间隔可能与指定值不同。在 Android 上默认是 **10 分钟**。在 iOS 上它会在底层调用 [`BackgroundFetch.setMinimumIntervalAsync`](./background-fetch.md#backgroundfetchsetminimumintervalasyncminimuminterval)，默认值为系统支持的最小抓取间隔 **（10-15 分钟）**。后台抓取任务不会收到任何数据，但你的任务应返回一个最能描述本次后台抓取工作结果的值。 |
| startOnBoot(optional) | `boolean` | 支持的平台：Android。是否在设备启动完成后重新启动后台抓取事件。默认值：`false` |
| stopOnTerminate(optional) | `boolean` | 支持的平台：Android。是否在用户终止应用后停止接收后台抓取事件。默认值：`true` |

## 枚举

### `BackgroundFetchResult`

支持的平台：Android、iOS。

这个返回值用于告诉 iOS 你的后台抓取结果如何，以便平台更好地安排未来的后台抓取。同时，你的应用最多有 30 秒时间完成该任务，否则应用会被终止，未来的后台抓取也可能被推迟。

#### `NoData`

`BackgroundFetchResult.NoData = 1`

没有需要下载的新数据。

#### `NewData`

`BackgroundFetchResult.NewData = 2`

新数据已成功下载。

#### `Failed`

`BackgroundFetchResult.Failed = 3`

尝试下载数据但该尝试失败。

### `BackgroundFetchStatus`

支持的平台：Android、iOS。

#### `Denied`

`BackgroundFetchStatus.Denied = 1`

用户明确禁用了此应用或整个系统的后台行为。

#### `Restricted`

`BackgroundFetchStatus.Restricted = 2`

后台更新不可用，且用户无法再次启用它们。例如当前用户启用了家长控制时，就可能出现此状态。

#### `Available`

`BackgroundFetchStatus.Available = 3`

该应用可以使用后台更新。

## 权限

### Android

在 Android 上，该模块可能会在设备启动时进行监听。这对于继续执行以 `startOnBoot` 启动的任务是必需的。它还会让那些即将进入空闲并快速休眠的设备保持"唤醒"，以提高任务的可靠性。因此，`RECEIVE_BOOT_COMPLETED` 和 `WAKE_LOCK` 两项权限会被自动添加。

| Android permission | Description |
| --- | --- |
| `RECEIVE_BOOT_COMPLETED` | 允许应用接收系统启动完成后广播的 Intent.ACTION_BOOT_COMPLETED。允许应用接收系统启动完成后广播的 Intent.ACTION_BOOT_COMPLETED。如果你不申请此权限，就无法在那个时刻收到该广播。虽然持有此权限没有安全方面的影响，但它会增加系统启动所需的时间，并允许应用在用户不知情的情况下自行运行，从而对用户体验产生负面影响。因此，你必须明确声明对该能力的用途，让用户能看到。 |
| `WAKE_LOCK` | 允许使用 PowerManager WakeLock 使处理器不休眠或屏幕不变暗。 |
