---
source_url: https://docs.expo.dev/versions/latest/sdk/background-task
source_hash: sha256:83613b21f47cee4f6ab8e67bb218d5eff629666a46e7627b84230e254e093713
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo BackgroundTask

一个提供运行后台任务 API 的库。

Android、iOS、tvOS，已包含在 Expo Go 中

推荐版本：~58.0.14

`expo-background-task` 提供了运行可延迟后台任务的 API，其方式能够优化最终用户设备上的电池与功耗表现。该模块在 Android 上使用 [`WorkManager`](https://developer.android.com/topic/libraries/architecture/workmanager) API，在 iOS 上使用 [`BGTaskScheduler`](https://developer.apple.com/documentation/backgroundtasks/bgtaskscheduler) API 来调度任务。它还使用 [`expo-task-manager`](./task-manager.md) 原生 API 来运行 JavaScript 任务。

[观看：Expo Background Task 深入解析](https://www.youtube.com/watch?v=4lFus7TvayI) — 使用 expo-background-task 在后台同步数据、预取内容并执行可延迟的工作。

## 后台任务

后台任务是一个可延迟的工作单元，在应用生命周期之外于后台执行。对于需要在应用不活跃时执行的任务，这很有用，例如与服务器同步数据、抓取新内容，甚至检查是否有任何 [`expo-updates`](./updates.md)。

### 后台任务何时运行？

Expo Background Task API 利用各平台的能力，在应用处于后台时，选择对用户和设备都最合适的时机执行任务。

这意味着任务不一定在调度后立即运行，但如果系统决定运行，它会在未来某个时刻运行。你可以以分钟为单位为任务指定最小间隔。在间隔过去之后，只要满足指定条件，任务就会执行。

后台任务只有在电量足够（或设备已接入电源）且网络可用时才会运行。缺少这些条件时任务不会执行。具体行为会因操作系统而异。

### 它们何时会被停止？

后台任务由平台 API 和系统约束管理。了解任务何时停止有助于有效地规划其用法。

-   如果用户杀掉应用，后台任务会停止。应用重新启动后任务会恢复。
-   如果系统停止应用或设备重启，后台任务会恢复，应用也会被重新启动。

在 Android 上，从最近任务列表中移除应用并不会完全停止它，而在 iOS 上，在应用切换器中向上滑动会让它彻底终止。

> 在 Android 上，行为因设备厂商而异。例如，某些实现会把从最近任务列表中移除应用视为杀掉该应用。关于这些差异的更多信息见：[https://dontkillmyapp.com](https://dontkillmyapp.com)。

## 平台差异

### Android

在 Android 上，[`WorkManager`](https://developer.android.com/topic/libraries/architecture/workmanager) API 允许为任务指定最小间隔（最少 15 分钟）。在间隔过去之后，只要满足指定条件，任务就会执行。

### iOS

在 iOS 上，[`BGTaskScheduler`](https://developer.apple.com/documentation/backgroundtasks/bgtaskscheduler) API 会决定启动后台任务的最佳时机。系统会综合电量、网络可用性和用户使用习惯来决定何时运行任务。你仍然可以为任务指定最小间隔，但系统可能选择稍后再运行它。

## 已知限制

### iOS

[`Background Tasks`](https://developer.apple.com/documentation/backgroundtasks) API 在 iOS 模拟器上不可用。它只在真机上运行时可用。

## 安装

```sh
# npm
npx expo install expo-background-task

# yarn
yarn expo install expo-background-task

# pnpm
pnpm expo install expo-background-task

# bun
bun expo install expo-background-task
```

如果你要在[现有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 在 app config 中配置

为了能在 iOS 上运行后台任务，你需要在应用的 **Info.plist** 文件中添加以下内容：

-   在 `UIBackgroundModes` 数组中添加 `processing` 值。这会启用后台处理能力。
-   添加 `BGTaskSchedulerPermittedIdentifiers` 数组，并包含 `com.expo.modules.backgroundtask.processing` 标识符。这会注册允许使用的后台任务标识符。

**如果你使用 [CNG](../../../workflow/continuous-native-generation.md)**，所需的 `UIBackgroundModes` 和 `BGTaskSchedulerPermittedIdentifiers` 配置都会由 prebuild 自动写入。

#### 在 iOS 上手动配置 Info.plist

如果你没有使用持续原生生成（Continuous Native Generation，[CNG](../../../workflow/continuous-native-generation.md)），那么需要把下面的内容添加到 **Info.plist** 文件中：

```xml ios/project-name/Supporting/Info.plist
<key>UIBackgroundModes</key>
<array>
  <string>processing</string>
</array>
<key>BGTaskSchedulerPermittedIdentifiers</key>
<array>
  <string>com.expo.modules.backgroundtask.processing</string>
</array>
```

## 用法

下面是一个演示如何使用 `expo-background-task` 的示例。

```tsx App.tsx
import * as BackgroundTask from 'expo-background-task';
import * as TaskManager from 'expo-task-manager';
import { useEffect, useState } from 'react';
import { StyleSheet, Text, View, Button } from 'react-native';

const BACKGROUND_TASK_IDENTIFIER = 'background-task';

// Register and create the task so that it is available also when the background task screen
// (a React component defined later in this example) is not visible.
// Note: This needs to be called in the global scope, not in a React component.
TaskManager.defineTask(BACKGROUND_TASK_IDENTIFIER, async () => {
  try {
    const now = Date.now();
    console.log(`Got background task call at date: ${new Date(now).toISOString()}`);
  } catch (error) {
    console.error('Failed to execute the background task:', error);
    return BackgroundTask.BackgroundTaskResult.Failed;
  }
  return BackgroundTask.BackgroundTaskResult.Success;
});

// 2. Register the task at some point in your app by providing the same name
// Note: This does NOT need to be in the global scope and CAN be used in your React components!
async function registerBackgroundTaskAsync() {
  return BackgroundTask.registerTaskAsync(BACKGROUND_TASK_IDENTIFIER);
}

// 3. (Optional) Unregister tasks by specifying the task name
// This will cancel any future background task calls that match the given name
// Note: This does NOT need to be in the global scope and CAN be used in your React components!
async function unregisterBackgroundTaskAsync() {
  return BackgroundTask.unregisterTaskAsync(BACKGROUND_TASK_IDENTIFIER);
}

export default function BackgroundTaskScreen() {
  const [isRegistered, setIsRegistered] = useState<boolean>(false);
  const [status, setStatus] = useState<BackgroundTask.BackgroundTaskStatus | null>(null);

  useEffect(() => {
    updateAsync();
  }, []);

  const updateAsync = async () => {
    const status = await BackgroundTask.getStatusAsync();
    setStatus(status);
    const isRegistered = await TaskManager.isTaskRegisteredAsync(BACKGROUND_TASK_IDENTIFIER);
    setIsRegistered(isRegistered);
  };

  const toggle = async () => {
    if (!isRegistered) {
      await registerBackgroundTaskAsync();
    } else {
      await unregisterBackgroundTaskAsync();
    }
    await updateAsync();
  };

  return (
    <View style={styles.screen}>
      <View style={styles.textContainer}>
        <Text>
          Background Task Service Availability:{' '}
          <Text style={styles.boldText}>
            {status ? BackgroundTask.BackgroundTaskStatus[status] : null}
          </Text>
        </Text>
      </View>
      <Button
        disabled={status === BackgroundTask.BackgroundTaskStatus.Restricted}
        title={isRegistered ? 'Cancel background task' : 'Schedule background task'}
        onPress={toggle}
      />
      <Button title="Check background task status" onPress={updateAsync} />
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

## 多个后台任务

由于 iOS 的 Background Tasks API 和 Android 的 WorkManager API 都会限制单个应用可调度的任务数量，Expo Background Task 在两个平台上都只使用一个 worker。虽然你可以定义多个 JavaScript 后台任务，但它们都会通过这个唯一的 worker 运行。

最后注册的后台任务决定执行的最小间隔。

## 测试后台任务

可以使用 [`triggerTaskWorkerForTestingAsync`](./background-task.md#backgroundtasktriggertaskworkerfortestingasync) 方法测试后台任务。该方法会在 Android 上直接运行所有已注册的任务，并在 iOS 上调用 `BGTaskScheduler`。这对于在不必等待系统触发的情况下测试后台任务的行为很有用。

该方法仅在开发模式下可用。它在生产构建中不会生效。

```tsx
import * as BackgroundTask from 'expo-background-task';
import { Button } from 'react-native';

function App() {
  const triggerTask = async () => {
    await BackgroundTask.triggerTaskWorkerForTestingAsync();
  };

  return <Button title="Trigger background task" onPress={triggerTask} />;
}
```

## 检查后台任务

要在 Android 上排查或调试后台任务问题，可以使用 Android SDK 自带的 `adb` 工具来检查已调度的任务，并把 `<package-name>` 替换为 app config 中你应用的 [Android 包名](../config/app.md#package)：

```sh
adb shell dumpsys jobscheduler | grep -A 40 -m 1 -E "JOB #.* <package-name>"
```

该命令的输出会显示你应用的已调度任务，包括它们的状态、约束条件和其他信息。在输出中查找 `JOB` 这一行，以找到作业的 ID 和其他细节：

```text
JOB #u0a453/275: 216a359 <package-name>/androidx.work.impl.background.systemjob.SystemJobService
  u0a453 tag=*job*/<package-name>/androidx.work.impl.background.systemjob.SystemJobService#275
  Source: uid=u0a453 user=0 pkg=<package-name>
  ...
  Required constraints: TIMING_DELAY CONNECTIVITY UID_NOT_RESTRICTED [0x90100000]
  Preferred constraints:
  Dynamic constraints:
  Satisfied constraints: CONNECTIVITY DEVICE_NOT_DOZING BACKGROUND_NOT_RESTRICTED TARE_WEALTH WITHIN_QUOTA UID_NOT_RESTRICTED [0x1b500000]
  Unsatisfied constraints: TIMING_DELAY [0x80000000]
  ...
  Enqueue time: -8m12s280ms
  Run time: earliest=+6m47s715ms, latest=none, original latest=none
  Restricted due to: none.
  Ready: false (job=false user=true !restricted=true !pending=true !active=true !backingup=true comp=true)
```

第一行包含 Job ID（275）。`Run time: earliest` 值表示任务可能开始的最早时间，而 `enqueue time` 显示任务是在多久之前被调度的。

要强制运行某个任务，使用 `adb shell am broadcast` 命令。运行该命令前先把应用切到后台，因为应用在前台时任务不会运行。

```sh
adb shell cmd jobscheduler run -f <package-name> <JOB_ID>
```

其中 `JOB_ID` 是你在上一步找到的、想运行的那个作业的标识符。

## 后台任务排错

iOS 没有类似 `adb` 的工具来检查后台任务。要在 iOS 上测试后台任务，请使用内置的 [`triggerTaskWorkerForTestingAsync`](./background-task.md#backgroundtasktriggertaskworkerfortestingasync) 方法。该方法会模拟系统触发任务。

你可以在 debug 模式下从应用中触发该方法（它在生产构建中不生效），以便在不等待系统的情况下测试后台任务的行为。如果你的后台任务配置不正确，Xcode 控制台会显示错误描述：

```text
No task request with identifier com.expo.modules.backgroundtask.processing has been scheduled
```

上面的错误告诉你需要运行 prebuild，把改动应用到应用的配置中。

这个错误也意味着你必须运行 prebuild 才能把后台任务配置应用到应用上。此外，请确保你已按[此示例](./background-task.md#usage)所演示的那样定义并注册了后台任务。

## API

```js
import * as BackgroundTask from 'expo-background-task';
```

## 方法

### `BackgroundTask.getStatusAsync()`

支持的平台：Android、iOS、tvOS。

返回 Background Task API 的状态。在 Web 上它始终返回 `BackgroundTaskStatus.Restricted`，而在原生平台上它返回 `BackgroundTaskStatus.Available`。

返回：`Promise<BackgroundTaskStatus>`

一个 BackgroundTaskStatus 枚举值，若不可用则为 `null`。

### `BackgroundTask.registerTaskAsync(taskName, options)`

支持的平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `taskName` | `string` | 要注册的任务名称。任务需要先定义，详情参见 [`TaskManager.defineTask`](./task-manager.md#taskmanagerdefinetasktaskname-taskexecutor)。 |
| `options`(optional) | [BackgroundTaskOptions](./background-task.md#backgroundtaskoptions) | 包含后台任务选项的对象。默认值：`{}` |

  

用给定的名称注册后台任务。已注册的任务会保存到持久化存储中，并在应用初始化后恢复。

返回：`Promise<void>`

示例

```ts
import * as TaskManager from 'expo-task-manager';

// Register the task outside of the component
TaskManager.defineTask(BACKGROUND_TASK_IDENTIFIER, async () => {
  try {
    await AsyncStorage.setItem(LAST_TASK_DATE_KEY, Date.now().toString());
  } catch (error) {
    console.error('Failed to save the last fetch date', error);
    return BackgroundTaskResult.Failed;
  }
  return BackgroundTaskResult.Success;
});
```

现在你可以使用 `registerTaskAsync` 函数来注册任务：

```ts
BackgroundTask.registerTaskAsync(BACKGROUND_TASK_IDENTIFIER, {});
```

### `BackgroundTask.triggerTaskWorkerForTestingAsync()`

支持的平台：Android、iOS、tvOS。

在 debug 模式下，此函数会触发运行后台任务。此函数只对以 debug 模式构建的应用有效。该方法仅在开发模式下可用。它在生产构建中不会生效。

返回：`Promise<boolean>`

一个 promise，在任务被触发后兑现。

### `BackgroundTask.unregisterTaskAsync(taskName)`

支持的平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `taskName` | `string` | 要注销的任务名称。 |

  

注销后台任务，应用将不再执行该任务。

返回：`Promise<void>`

一个 promise，在任务完全注销后兑现。

## 事件订阅

### `BackgroundTask.addExpirationListener(listener)`

支持的平台：iOS。

| Parameter | Type |
| --- | --- |
| `listener` | `() => void` |

  

添加一个监听器，在后台执行器到期时被调用。在 iOS 上，任务可以运行数分钟，但系统随时可能中断该进程。当系统决定停止后台任务时会调用此监听器，你应当在其中清理资源或保存状态。到期处理函数被调用后，主任务运行器会自动重新调度。

返回：`{ remove: () => void }`

一个带有 `remove` 方法的对象，用于取消订阅该监听器。

## 类型

### `BackgroundTaskOptions`

支持的平台：Android、iOS、tvOS。

注册后台任务的选项

| Property | Type | Description |
| --- | --- | --- |
| minimumInterval(optional) | `number` | 后台任务后续重复之间不精确的间隔分钟数。为尽量减少唤醒次数和电量消耗，最终间隔可能与指定值不同。默认约每 12 小时运行一次（最小间隔为 15 分钟）。系统控制后台任务的执行间隔，并把指定值视为最小延迟。任务不会完全按计划运行。在 iOS 上，短间隔通常会被忽略——系统一般会在特定时间窗口（例如夜间）运行后台任务。 |

## 枚举

### `BackgroundTaskResult`

支持的平台：Android、iOS、tvOS。

后台任务的返回值。

#### `Success`

`BackgroundTaskResult.Success = 1`

任务成功完成。

#### `Failed`

`BackgroundTaskResult.Failed = 2`

任务失败。

### `BackgroundTaskStatus`

支持的平台：Android、iOS、tvOS。

后台任务的可用状态

#### `Restricted`

`BackgroundTaskStatus.Restricted = 1`

后台任务不可用。

#### `Available`

`BackgroundTaskStatus.Available = 2`

该应用可以使用后台任务。
