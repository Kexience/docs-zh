---
source_url: https://reactnative.dev/docs/appregistry
source_hash: sha256:4e9158b36bb14242cec5e643a5cd79d66dc7cc47b122cc523f6dc507e99297ec
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# AppRegistry

### 需要原生代码的项目
  如果你使用的是 Expo 托管工作流，那么只有唯一一个入口组件注册到 `AppRegistry`，它会被自动处理（或通过 [registerRootComponent](https://docs.expo.dev/versions/latest/sdk/expo/#registerrootcomponentcomponent) 处理）。你不需要使用该 API。

`AppRegistry` 是运行所有 React Native 应用的 JS 入口点。应用根组件应通过 `AppRegistry.registerComponent` 自行注册，然后原生系统可以加载应用的 bundle，并在准备好时通过调用 `AppRegistry.runApplication` 真正运行应用。

```tsx
import {Text, AppRegistry} from 'react-native';

const App = () => (
  <View>
    <Text>App1</Text>
  </View>
);

AppRegistry.registerComponent('Appname', () => App);
```

当某个视图应被销毁时，要"停止"应用，请用传给 `runApplication` 的 tag 调用 `AppRegistry.unmountApplicationComponentAtRootTag`。这两个调用应始终成对使用。

`AppRegistry` 应在 `require` 序列中尽早 require，以确保在引入其他模块之前 JS 执行环境已经设置好。

# 参考

## 方法

### `getAppKeys()`

```tsx
static getAppKeys(): string[];
```

返回一个字符串数组。

### `getRegistry()`

```tsx
static getRegistry(): {sections: string[]; runnables: Runnable[]};
```

返回一个 [Registry](./appregistry.md#registry) 对象。

### `getRunnable()`

```tsx
static getRunnable(appKey: string): : Runnable | undefined;
```

返回一个 [Runnable](./appregistry.md#runnable) 对象。

**参数：**

| 名称 | 类型 |
| ----------------------------------------------------------- | ------ |
| appKey Required | string |

### `getSectionKeys()`

```tsx
static getSectionKeys(): string[];
```

返回一个字符串数组。

### `getSections()`

```tsx
static getSections(): Record<string, Runnable>;
```

返回一个 [Runnables](./appregistry.md#runnables) 对象。

### `registerCancellableHeadlessTask()`

```tsx
static registerCancellableHeadlessTask(
  taskKey: string,
  taskProvider: TaskProvider,
  taskCancelProvider: TaskCancelProvider,
);
```

注册一个可取消的无界面任务。无界面任务是一段在没有 UI 的情况下运行的代码。

**参数：**

| 名称 | 类型 | 描述 |
| ------------------------------------------------------------------------------------- | ---------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| taskKey<br />Required | string | 该任务实例的原生 id，与调用 startHeadlessTask 时使用的一致。 |
| taskProvider<br />Required | [TaskProvider](./appregistry.md#taskprovider) | 一个返回 promise 的函数，它以原生侧传入的某些数据作为唯一参数。当该 promise 被 resolve 或 reject 时，原生侧会收到该事件的通知，并可能决定销毁 JS 上下文。 |
| taskCancelProvider<br />Required | [TaskCancelProvider](./appregistry.md#taskcancelprovider) | 一个不返回值的函数，不接收参数；当请求取消时，taskProvider 正在执行的函数应尽快收尾并返回。 |

### `registerComponent()`

```tsx
static registerComponent(
  appKey: string,
  getComponentFunc: ComponentProvider,
  section?: boolean,
): string;
```

**参数：**

| 名称 | 类型 |
| ---------------------------------------------------------------------- | ----------------- |
| appKey Required | string |
| componentProvider Required | ComponentProvider |
| section | boolean |

### `registerConfig()`

```tsx
static registerConfig(config: AppConfig[]);
```

**参数：**

| 名称 | 类型 |
| ----------------------------------------------------------- | ------------------------------------ |
| config Required | [AppConfig](./appregistry.md#appconfig)[] |

### `registerHeadlessTask()`

```tsx
static registerHeadlessTask(
  taskKey: string,
  taskProvider: TaskProvider,
);
```

注册一个无界面任务。无界面任务是一段在没有 UI 的情况下运行的代码。

这是在应用处于后台时在 JavaScript 中运行任务的一种方式。例如，可用它来同步最新数据、处理推送通知或播放音乐。

**参数：**

| 名称 | 类型 | 描述 |
| --------------------------------------------------------------------------- | ---------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| taskKey Required | string | 该任务实例的原生 id，与调用 startHeadlessTask 时使用的一致。 |
| taskProvider Required | [TaskProvider](./appregistry.md#taskprovider) | 一个返回 promise 的函数，它以原生侧传入的某些数据作为唯一参数。当该 promise 被 resolve 或 reject 时，原生侧会收到该事件的通知，并可能决定销毁 JS 上下文。 |

### `registerRunnable()`

```tsx
static registerRunnable(appKey: string, func: Runnable): string;
```

**参数：**

| 名称 | 类型 |
| ----------------------------------------------------------- | -------- |
| appKey Required | string |
| run Required | function |

### `registerSection()`

```tsx
static registerSection(
  appKey: string,
  component: ComponentProvider,
);
```

**参数：**

| 名称 | 类型 |
| -------------------------------------------------------------- | ----------------- |
| appKey Required | string |
| component Required | ComponentProvider |

### `runApplication()`

```tsx
static runApplication(appKey: string, appParameters: any): void;
```

加载 JavaScript bundle 并运行应用。

**参数：**

| 名称 | 类型 |
| ------------------------------------------------------------------ | ------ |
| appKey Required | string |
| appParameters Required | any |

### `setComponentProviderInstrumentationHook()`

```tsx
static setComponentProviderInstrumentationHook(
  hook: ComponentProviderInstrumentationHook,
);
```

**参数：**

| 名称 | 类型 |
| --------------------------------------------------------- | -------- |
| hook Required | function |

有效的 `hook` 函数接受以下参数：

| 名称 | 类型 |
| ---------------------------------------------------------------------------- | ------------------ |
| component Required | ComponentProvider |
| scopedPerformanceLogger Required | IPerformanceLogger |

该函数还必须返回一个 React 组件。

### `setWrapperComponentProvider()`

```tsx
static setWrapperComponentProvider(
  provider: WrapperComponentProvider,
);
```

**参数：**

| 名称 | 类型 |
| ------------------------------------------------------------- | ----------------- |
| provider Required | ComponentProvider |

### `startHeadlessTask()`

```tsx
static startHeadlessTask(
  taskId: number,
  taskKey: string,
  data: any,
);
```

仅由原生代码调用。启动一个无界面任务。

**参数：**

| 名称 | 类型 | 描述 |
| ------------------------------------------------------------ | ------ | -------------------------------------------------------------------- |
| taskId Required | number | 该任务实例的原生 id，用于追踪其执行情况。 |
| taskKey Required | string | 要启动的任务的 key。 |
| data Required | any | 要传给任务的数据。 |

### `unmountApplicationComponentAtRootTag()`

```tsx
static unmountApplicationComponentAtRootTag(rootTag: number);
```

当某个视图应被销毁时停止应用。

**参数：**

| 名称 | 类型 |
| ------------------------------------------------------------ | ------ |
| rootTag Required | number |

## 类型定义

### AppConfig

`registerConfig` 方法的应用配置。

| 类型 |
| ------ |
| object |

**属性：**

| 名称 | 类型 |
| ----------------------------------------------------------- | ----------------- |
| appKey Required | string |
| component | ComponentProvider |
| run | function |
| section | boolean |

:::note
每个 config 都应设置 `component` 或 `run` 函数之一。
:::

### Registry

| 类型 |
| ------ |
| object |

**属性：**

| 名称 | 类型 |
| --------- | ------------------------------------------ |
| runnables | array of [Runnables](./appregistry.md#runnable) |
| sections | array of strings |

### Runnable

| 类型 |
| ------ |
| object |

**属性：**

| 名称 | 类型 |
| --------- | ----------------- |
| component | ComponentProvider |
| run | function |

### Runnables

一个对象，key 为 `appKey`，值的类型为 [`Runnable`](./appregistry.md#runnable)。

| 类型 |
| ------ |
| object |

### Task

`Task` 是一个函数，接受任意数据作为参数，并返回一个 resolve 为 `undefined` 的 Promise。

| 类型 |
| -------- |
| function |

### TaskCanceller

`TaskCanceller` 是一个不接受参数、返回 void 的函数。

| 类型 |
| -------- |
| function |

### TaskCancelProvider

有效的 `TaskCancelProvider` 是一个返回 [`TaskCanceller`](./appregistry.md#taskcanceller) 的函数。

| 类型 |
| -------- |
| function |

### TaskProvider

有效的 `TaskProvider` 是一个返回 [`Task`](./appregistry.md#task) 的函数。

| 类型 |
| -------- |
| function |
