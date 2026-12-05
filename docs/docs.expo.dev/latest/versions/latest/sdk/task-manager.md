---
source_url: https://docs.expo.dev/versions/latest/sdk/task-manager
source_hash: sha256:a03300683d0225ed523bd6ea9c7f883041efba39a45449eb7dc6aec5f3191b08
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo TaskManager

一个为可在后台运行的任务提供支持的库。

Android、iOS、tvOS，已包含在 Expo Go 中

推荐版本：~58.0.15

`expo-task-manager` 提供一个 API，让你可以管理长时间运行的任务，特别是那些可以在应用处于后台时运行的任务。该库的部分功能会被其他库在底层使用。以下是使用 `TaskManager` 的 Expo SDK 库列表。

## 使用 Expo TaskManager 的库

-   [Location](./location.md)
-   [BackgroundTask](./background-task.md)
-   [BackgroundFetch](./background-fetch.md)
-   [Notifications](./notifications.md)

## 安装

```sh
# npm
npx expo install expo-task-manager

# yarn
yarn expo install expo-task-manager

# pnpm
pnpm expo install expo-task-manager

# bun
bun expo install expo-task-manager
```

如果你是在[已有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保先在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

  

> 你可以在 Expo Go 应用中测试 `TaskManager`。不过，请查阅每个使用 `TaskManager` 的[库](./task-manager.md#libraries-using-expo-taskmanager)的文档，确认其是否支持在 Expo Go 中测试。

## 配置

独立应用需要一些额外配置：在 iOS 上，每个后台功能都需要在 **Info.plist** 文件的 `UIBackgroundModes` 数组中有一个特殊的键。

要了解如何配置，请阅读每个使用 `TaskManager` 的[库](./task-manager.md#libraries-using-expo-taskmanager)参考文档中的相关内容。

## 用法

```jsx Example
import { Button, View, StyleSheet } from 'react-native';
import * as TaskManager from 'expo-task-manager';
import * as Location from 'expo-location';

const LOCATION_TASK_NAME = 'background-location-task';

const requestPermissions = async () => {
  const { status: foregroundStatus } = await Location.requestForegroundPermissionsAsync();
  if (foregroundStatus === 'granted') {
    const { status: backgroundStatus } = await Location.requestBackgroundPermissionsAsync();
    if (backgroundStatus === 'granted') {
      await Location.startLocationUpdatesAsync(LOCATION_TASK_NAME, {
        accuracy: Location.Accuracy.Balanced,
      });
    }
  }
};

const PermissionsButton = () => (
  <View style={styles.container}>
    <Button onPress={requestPermissions} title="Enable background location" />
  </View>
);

// Define the task at module scope so the background runtime can find it.
// This needs to be called in the global scope, not in a React component.
TaskManager.defineTask(LOCATION_TASK_NAME, ({ data, error }) => {
  if (error) {
    // Error occurred - check `error.message` for more details.
    return;
  }
  if (data) {
    const { locations } = data;
    // do something with the locations captured in the background
  }
});

const styles = StyleSheet.create({
  container: {
    flex: 1,
    alignItems: 'center',
    justifyContent: 'center',
  },
});

export default PermissionsButton;
```

> **注意：** [`TaskManager.defineTask`](./task-manager.md#taskmanagerdefinetasktaskname-taskexecutor) 必须在模块作用域中调用，而不能在 React 组件内部调用。上面的示例把它放在了屏幕文件的模块作用域中，这对非 router 应用是可行的。在 Expo Router 项目中，请把它移到单独的文件（例如 **tasks.ts**），并在根布局（**app/_layout.tsx**）顶部导入该文件，这样任务会在任何导航运行之前完成注册。

## API

```js
import * as TaskManager from 'expo-task-manager';
```

## 方法

### `TaskManager.defineTask(taskName, taskExecutor)`

支持的平台：Android、iOS、tvOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `taskName` | `string` | 任务的名称。它必须与你注册该任务时提供的名称相同。 |
| `taskExecutor` | [TaskManagerTaskExecutor](./task-manager.md#taskmanagertaskexecutorbody)<T\> | 当具有给定 `taskName` 的任务被执行时会被调用的函数。 |

  

定义任务函数。它必须在 JavaScript bundle 的全局作用域中调用，而不能在 React 组件内部调用。当应用在后台被启动时不会挂载任何组件，因此任务必须在模块加载时就已注册。

返回：`void`

### `TaskManager.getRegisteredTasksAsync()`

支持的平台：Android、iOS、tvOS。

提供应用中已注册任务的信息。

返回：`Promise<TaskManagerTask[]>`

一个 promise，完成时给出应用中已注册任务组成的数组。

示例

```js
[
  {
    taskName: 'location-updates-task-name',
    taskType: 'location',
    options: {
      accuracy: Location.Accuracy.High,
      showsBackgroundLocationIndicator: false,
    },
  },
  {
    taskName: 'geofencing-task-name',
    taskType: 'geofencing',
    options: {
      regions: [...],
    },
  },
]
```

### `TaskManager.getTaskOptionsAsync(taskName)`

支持的平台：Android、iOS、tvOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `taskName` | `string` | 任务的名称。 |

  

获取与该任务关联的 `options`，即传给注册该任务的函数（例如 `Location.startLocationUpdatesAsync`）的选项。

返回：`Promise<TaskOptions>`

一个 promise，完成时给出注册该名称任务时传入的 `options` 对象；如果找不到该任务，则为 `null`。

### `TaskManager.isAvailableAsync()`

支持的平台：Android、iOS、tvOS。

判断该应用中是否可以使用 `TaskManager` API。

返回：`Promise<boolean>`

一个 promise，如果该 API 可用则完成并给出 `true`，否则为 `false`。在 Expo Go 中，`TaskManager` 在 Android 上不可用，在 iOS 上也不支持后台执行。请使用开发构建以避免这些限制：[https://expo.fyi/dev-client](https://expo.fyi/dev-client)。在 web 上，它始终返回 `false`。

### `TaskManager.isTaskDefined(taskName)`

支持的平台：Android、iOS、tvOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `taskName` | `string` | 任务的名称。 |

  

检查该任务是否已被定义。

返回：`boolean`

### `TaskManager.isTaskRegisteredAsync(taskName)`

支持的平台：Android、iOS、tvOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `taskName` | `string` | 任务的名称。 |

  

判断该任务是否已注册。已注册的任务存储在持久化存储中，会在会话之间保留。

返回：`Promise<boolean>`

一个 promise，如果具有给定名称的任务已注册则 resolve 为 `true`，否则为 `false`。

### `TaskManager.unregisterAllTasksAsync()`

支持的平台：Android、iOS、tvOS。

取消注册为当前运行应用注册的所有任务。当用户退出登录、而你又不再需要跟踪其位置或运行其他后台任务时，可以调用它。

返回：`Promise<void>`

一个 promise，在所有任务被完全取消注册后立即完成。

### `TaskManager.unregisterTaskAsync(taskName)`

支持的平台：Android、iOS、tvOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `taskName` | `string` | 要取消注册的任务名称。 |

  

从应用中取消注册该任务，因此应用将不再收到该任务的更新。_建议使用注册该任务的模块所提供的方法，例如 [`Location.stopLocationUpdatesAsync`](./location.md#locationstoplocationupdatesasynctaskname)。_

返回：`Promise<void>`

一个 promise，在任务被取消注册后立即完成。

## 接口

### `TaskManagerError`

支持的平台：Android、iOS、tvOS。

任务失败时可通过 [`TaskManagerTaskBody`](./task-manager.md#taskmanagertaskbody) 收到的错误对象。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| code | `string \| number` | - |
| message | `string` | - |

### `TaskManagerTask`

支持的平台：Android、iOS、tvOS。

表示一个已注册的任务。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| options | `any` | 提供该任务注册时所带的 `options`。 |
| taskName | `string` | 该任务注册时使用的名称。 |
| taskType | `string` | 任务类型，取决于任务的注册方式。Expo SDK 库发出的标准值为 `'location'` 和 `'geofencing'`（`expo-location`）、`'backgroundFetch'`（`expo-background-fetch`）、Android 上的 `'expo-background-task'` 或 iOS 上的 `'backgroundTask'`（`expo-background-task`），以及 `'remote-notification'`（`expo-notifications`）。用户注册的任务可以是任意字符串值。 |

### `TaskManagerTaskBody`

支持的平台：Android、iOS、tvOS。

表示传给任务执行器的对象。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| data | `T` | 传给任务执行器的数据对象。其属性取决于任务类型。 |
| error | [TaskManagerError](./task-manager.md#taskmanagererror) \| null | 任务失败时为错误对象，否则为 `null`。 |
| executionInfo | [TaskManagerTaskBodyExecutionInfo](./task-manager.md#taskmanagertaskbodyexecutioninfo) | 附加细节，包含任务事件的唯一 ID 和任务名称。 |

### `TaskManagerTaskBodyExecutionInfo`

支持的平台：Android、iOS、tvOS。

`TaskManagerTaskBody` 中提供的关于执行的附加细节。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| appState(optional) | `'active' \| 'background' \| 'inactive'` | 支持的平台：iOS。应用的状态。 |
| eventId | `string` | 任务事件的唯一 ID。 |
| taskName | `string` | 任务的名称。 |

## 类型

### `TaskManagerTaskExecutor(body)`

支持的平台：Android、iOS、tvOS。

任务执行器的类型——一个处理该任务的函数。

| 参数 | 类型 |
| --- | --- |
| `body` | [TaskManagerTaskBody](./task-manager.md#taskmanagertaskbody)<T\> |

返回：

[Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<any\>
