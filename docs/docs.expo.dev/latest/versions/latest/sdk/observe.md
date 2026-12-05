---
source_url: https://docs.expo.dev/versions/latest/sdk/observe
source_hash: sha256:fd8012b17ccd0f292d7e547f932da64b40ac51ea7a577aaf1da4be35748ff058
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Observe

一个收集应用性能指标和用户自定义事件，并分发给 Expo Observe 的库。

Android、iOS、tvOS

推荐版本：~58.1.0

> Expo Observe 在免费方案中每月包含 100,000 个事件，在付费方案中为 500,000 个，大致相当于 10,000 和 50,000 月活用户。超出后按用量计费。详情请参阅[价格](https://expo.dev/pricing)。

`expo-observe` 是一个从应用中收集性能指标和用户自定义事件，并把它们分发给 [Expo Observe](https://docs.expo.dev/eas/observe/introduction.md)（Expo 提供的性能监控服务）或你首选的支持 OpenTelemetry（OTEL）的后端的库。它衡量生产环境中运行的应用的真实启动性能，例如[首次渲染时间（TTR）](https://docs.expo.dev/eas/observe/reference/metrics.md#time-to-first-render-ttr)和[可交互时间（TTI）](https://docs.expo.dev/eas/observe/reference/metrics.md#time-to-interactive-tti)。

除了应用启动指标，该库还可以：

-   结合 [Expo Router](https://docs.expo.dev/eas/observe/integrations/expo-router.md) 或 [React Navigation](https://docs.expo.dev/eas/observe/integrations/react-navigation.md) 集成收集按路由划分的导航指标。
-   用 `Observe.logEvent` 记录[用户自定义事件](https://docs.expo.dev/eas/observe/events.md)。
-   自动追踪 [Expo Update 下载时间](https://docs.expo.dev/eas/observe/eas-update.md)。
-   用 `ObserveErrorBoundary` 和 `Observe.reportError` 记录 [JavaScript 错误](https://docs.expo.dev/eas/observe/errors.md)，并在 Expo Observe 仪表盘中用符号化后的堆栈跟踪查看这些错误（处于[预览](https://docs.expo.dev/more/release-statuses.md#preview)阶段）。
-   让第三方包通过 `Observe.registerIntegration` [注册自己的集成](https://docs.expo.dev/eas/observe/integrations/third-party.md)。

> `expo-observe` 在 Expo Go 中不可用。要使用它，请创建[开发构建](https://docs.expo.dev/develop/development-builds/introduction.md)。

## 安装

```sh
# npm
npx expo install expo-observe

# yarn
yarn expo install expo-observe

# pnpm
pnpm expo install expo-observe

# bun
bun expo install expo-observe
```

如果你要在[现有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 配置

在发布构建中，只需安装 `expo-observe` 库，就足以让该库开始发送启动指标（不过你仍需按下面的用法说明调用 `markInteractive` 来追踪 TTI）。该库在调试构建中不会分发事件，但你可以通过 `Observe.configure({})` 调用改变这一点以及其他配置选项，例如采样率、环境名称和启用集成。全部可用选项请参阅 [Expo Observe 配置指南](https://docs.expo.dev/eas/observe/configuration.md)。

## 用法

用 `ObserveRoot` 包裹根布局，即可自动测量首次渲染时间。然后在你准备好接受用户交互时调用 `markInteractive`，记录可交互时间：

```tsx src/app/_layout.tsx
import { ObserveRoot, useObserve } from 'expo-observe';
import { Stack } from 'expo-router';
import { useEffect } from 'react';

function RootLayout() {
  const { markInteractive } = useObserve();

  useEffect(() => {
    // Replace this effect with your own readiness signal: only call
    // markInteractive() after initialization work behind the splash screen
    // (such as loading initial data) completes.
    markInteractive();
  }, [markInteractive]);

  return <Stack />;
}

export default ObserveRoot.wrap(RootLayout);
```

分步说明（包括完整的启动屏示例，以及如何处理有多个入口屏幕的应用）请参阅 [Expo Observe 入门指南](https://docs.expo.dev/eas/observe/get-started.md)。要从应用发送自定义事件，请参阅[用户自定义事件](https://docs.expo.dev/eas/observe/events.md)。

## API

```ts
import { Observe, ObserveRoot, useObserve } from 'expo-observe';
```

## 组件

### `ObserveErrorBoundary`

支持平台：Android、iOS、tvOS。

类型：React.[Component](https://react.dev/reference/react/Component)<[AppMetricsErrorBoundaryProps](./observe.md#appmetricserrorboundaryprops), State\>

一个 React 错误边界，把渲染阶段发生的错误记录为非致命的 `js.exception` 日志事件（带 React 组件堆栈），并在抛出错误的子树位置渲染 `fallback`。

渲染阶段发生的错误不会到达 `global.ErrorUtils`，因此错误边界是唯一能连同组件堆栈一起捕获它们的方式。可以在任意子树外面放一个，或者让 `AppMetricsRoot` 通过它的 `errorBoundaryFallback` 属性挂载一个。

### `ObserveInteractiveMarker`

支持平台：Android、iOS、tvOS。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[ObserveInteractiveMarkerProps](./observe.md#observeinteractivemarkerprops)\>

围绕 `useObserve().markInteractive(...)` 的声明式封装。它不渲染任何内容，只在首次挂载时调用一次 `markInteractive`，标记屏幕变为可交互的时刻（用于计算 `tti` 指标）。在屏幕准备好接受用户交互时渲染它——例如在它的初始数据加载完成之后。

由于 `markInteractive` 只在挂载时发送，该标记只触发一次：在首次渲染之后修改 `params` 不会生效，并会在开发环境中给出警告。如果你需要附加稍后才知道的属性，请改为命令式地调用 `useObserve().markInteractive(...)`。

示例

```tsx
import { ObserveInteractiveMarker } from 'expo-observe';

function Feed({ items }) {
  if (!items) return <Spinner />;
  return (
    <>
      <FeedList items={items} />
      <ObserveInteractiveMarker params={{ cacheHit: true }} />
    </>
  );
}
```

ObserveInteractiveMarkerProps

### `params`

支持平台：Android、iOS、tvOS。

可选 • 类型：`MetricAttributes[params]`

附加到 TTI 指标上的自定义参数，会转发给 `markInteractive`。值可以是字符串、数字、布尔值或其他可 JSON 序列化的值。

### `ObserveRoot`

支持平台：Android、iOS、tvOS。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[AppMetricsRootProps](./observe.md#appmetricsrootprops) & { children: [ReactNode](https://reactnative.dev/docs/react-node) }\>

## 静态方法

### `getDerivedStateFromError(error)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `error` | `unknown` |

  

返回：`State`

## 组件方法

### `wrap(Component)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `Component` | `ComponentType<P>` |

  

返回：`ComponentType<P>`

## Hooks

### `useObserve()`

支持平台：Android、iOS、tvOS。

返回：`{ markInteractive: (attributes: MetricAttributes) => void }`

## 接口

### `ExpoAppMetricsModuleType`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| NetworkRequestObserver | `NetworkRequestObserver` | 用于订阅原生网络拦截器观测到的 HTTP 请求的类。构造实例即可开始接收 `requestStarted`/`requestCompleted` 事件；释放该实例（丢弃所有引用）即可停止。 |

ExpoAppMetricsModuleType 方法

### `clearStoredEntries()`

支持平台：Android、iOS、tvOS。

返回：`Promise<void>`

### `logEvent(name, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `name` | `string` | 事件名称。映射到 OpenTelemetry 的 `event.name` 属性。 |
| `options`(optional) | [LogEventOptions](./observe.md#logeventoptions) | 可选的正文、属性和严重级别覆盖值。 |

  

针对当前主会话记录一个日志事件。该事件会持久化到本地，并在下一次 `dispatchEvents()` 刷新时作为 OpenTelemetry 日志记录发送到 `/v1/logs` 端点。

未提供时，严重级别默认为 `"info"`。

返回：`void`

### `markFirstRender()`

支持平台：Android、iOS、tvOS。

返回：`void`

### `markInteractive(attributes)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `attributes`(optional) | [MetricAttributes](./observe.md#metricattributes) |

  

返回：`void`

### `setGlobalAttributes(attributes)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `attributes`(optional) | Record<string, [LogAttributeValue](./observe.md#logattributevalue)\> \| null |

  

设置会合并进后续每个指标和日志事件的属性。发生键冲突时，单条记录中的键优先。传入 `null`、`undefined` 或空对象可清除。

返回：`void`

示例

```ts
AppMetrics.setGlobalAttributes({
  subscription_tier: 'pro',
  experiment_variant: 'B',
});
```

### `ObserveIntegrationsConfig`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| expo-router(optional) | boolean \| [ObserveNavigationIntegrationConfig](./observe.md#observenavigationintegrationconfig) | 启用 `expo-router` 集成，它会根据路由状态变化记录导航指标（`cold_ttr`、`warm_ttr`、`tti`）。需要安装 `expo-router`。传入对象可过滤导出的路由/查询参数。默认：`false` |
| react-native-reanimated(optional) | boolean \| [ObserveReanimatedIntegrationConfig](./observe.md#observereanimatedintegrationconfig) | 启用 `react-native-reanimated` 集成，它会把 Reanimated 错误作为名为 `reanimated.error` 的错误上报给 Observe。若还要把 Reanimated 警告作为名为 `reanimated.warning` 的事件上报，请设置 `reportWarnings`。Reanimated 仍会把错误和警告打印到控制台。该集成对每条不同的消息最多每 15 分钟上报一次。在任意 15 分钟的时间窗口内，它最多上报 20 条不同的错误和 20 条不同的警告。需要安装 4.7.0 或更高版本的 `react-native-reanimated`。该集成会通过 `configureReanimatedLogger` 配置 Reanimated 的 logger。要设置 logger 的 `level` 和 `strict` 选项，请在这里传入对象。不要在你的应用中调用 `configureReanimatedLogger`。后续调用会移除该集成的回调，并且该集成会替换先前调用设置的 `level` 和 `strict` 选项。默认：`false` |
| react-navigation(optional) | boolean \| [ObserveNavigationIntegrationConfig](./observe.md#observenavigationintegrationconfig) | 启用 `@react-navigation/native` 集成，它会记录导航指标（`cold_ttr`、`warm_ttr`、`tti`）。需要安装 `@react-navigation/native`，并且应用树要包裹在 `<ObserveNavigationContainer>` 中，而不是原版的 `<NavigationContainer>`。传入对象可过滤导出的路由/查询参数。默认：`false` |

### `ObserveModule`

支持平台：Android、iOS、tvOS。

继承：[NativeModule](https://docs.expo.dev/versions/v58.0.0/sdk/expo.md#nativemoduletype)<[ObserveModuleEvents](./observe.md#observemoduleevents)\>

| Property | Type | Description |
| --- | --- | --- |
| clientId | `string \| null` | 支持平台：Android、iOS。Expo Services 客户端 id：本应用安装的一个随机、匿名的标识符，由所有 Expo Services 客户端库共享。Observe 会在每个指标和日志事件上以 `expo.eas_client.id` 属性的形式记录它，因此可以用它把 Observe 数据与其他服务的数据关联起来。该 id 存储在原生首选项中，在应用启动和应用更新之间保持稳定。它会随应用数据被清除或应用被重新安装而变化，不过备份恢复可能把之前的 id 带过来。它标识的是一次安装，而不是某个用户或某台设备。在 web 上为 `null`，因为 web 上没有 Expo Services 客户端 id。示例见表格下方的示例 1。 |

`clientId` 的示例 1：

```ts
import { Observe } from 'expo-observe';

// Attach the same id to data you send elsewhere to line it up with Observe.
await fetch('https://example.com/events', {
  method: 'POST',
  body: JSON.stringify({ easClientId: Observe.clientId }),
});
```

ObserveModule 方法

### `configure(config)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `config` | [ObserveConfig](./observe.md#observeconfig) | 要应用的可观测性设置。 |

  

配置运行时如何收集和分发可观测性事件，例如环境标签、分发行为、采样和集成。

返回：`void`

示例

```ts
import { Observe } from 'expo-observe';

Observe.configure({
  environment: 'production',
  dispatchingEnabled: true,
});
```

### `dispatchEvents()`

支持平台：Android、iOS、tvOS。

立即把待处理的事件分发到服务器。

当应用进入后台时，事件会自动分发。在 Android 上，后台 worker 会在网络连通后分发事件。在 iOS 上，分发发生在应用放弃活跃状态或即将终止时。调用此方法可手动刷新事件，例如在测试期间，或为了确保事件在某个特定时点之前发出。

返回：`Promise<void>`

一个 promise，在事件分发完成后 resolve。若在另一次分发进行期间调用，它会先等待那次分发结束。

示例

```ts
import { Observe } from 'expo-observe';

await Observe.dispatchEvents();
```

### `getIntegrations()`

支持平台：Android、iOS、tvOS。

返回最近一次 `configure(...)` 调用中的 `integrations` 配置；如果 `configure` 尚未运行，则返回空对象。

返回：`ObserveIntegrationsConfig`

### `logEvent(name, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `name` | `string` | 事件名称。 |
| `options`(optional) | [LogEventOptions](./observe.md#logeventoptions) | 可选的正文、属性和严重级别覆盖值。 |

  

针对当前主会话记录一个日志事件。该事件会持久化到本地，并在下一次 `dispatchEvents()` 刷新时分发。

未提供时，严重级别默认为 `"info"`。

返回：`void`

### `markFirstRender()`

支持平台：Android、iOS、tvOS。

标记应用的首次渲染。用于计算 `cold_ttr` 和 `warm_ttr` 指标。

返回：`void`

### `markInteractive(attributes)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `attributes`(optional) | [MetricAttributes](./observe.md#metricattributes) |

  

标记应用变为可交互的时刻。用于计算 `tti` 指标。可以通过 `attributes` 附加自定义的 `routeName` 和 `params`。

> 注意：当 `expo-router` 或 `@react-navigation/native` 集成处于启用状态时，优先使用 `useObserve().markInteractive(...)`——hook 会从当前路由填充 `routeName`，而这种直接调用不会。

返回：`void`

### `recordSpan(name, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `name` | `string` | 该操作的简短、稳定的名称。当名称为空、以保留前缀 `expo.` 开头或长度超过 256 个字符时，Observe 不会记录该 span。 |
| `options` | [RecordSpanOptions](./observe.md#recordspanoptions) | 以 Unix 纪元毫秒表示的起止时间（两者都必需）、可选属性和可选的父 span |

  

为你已经测量完成的操作记录一个 span。结果等同于用你提供的时间先调用 `startSpan` 再立即调用 `end()`。

当 `startTime` 或 `endTime` 缺失，或不是 Unix 纪元毫秒时，Observe 不会记录该 span。`endTime` 早于 `startTime` 时同样如此。这些情况下，Observe 都会记录一条警告。`performance.now()` 返回的值不是 Unix 纪元时间，因此请使用 `Date.now()`。此方法从不抛出异常。

返回：`void`

示例

```ts
import { Observe } from 'expo-observe';

const startTime = Date.now();
decodeImage();
Observe.recordSpan('image-decode', { startTime, endTime: Date.now() });
```

### `registerIntegration(name, callback)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `name` | `K` | 集成名称。 |
| `callback` | `(config: ObserveIntegrationsConfig[K]) => void` | 用集成配置调用的函数。 |

  

当指定名称的集成配置可用时，调用一次回调。

返回：`void`

示例

```ts
Observe.registerIntegration('expo-router', config => {
  console.log(config);
});
```

### `reportError(error)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `error` | `unknown` | 捕获到的值。优先使用 `Error`，但任何被抛出的值都可接受。 |

  

上报你的代码捕获并处理过的错误，记录为非致命的 `exception` 事件。可用它来保持对你已从中恢复的失败的可见性——这些失败不会到达自动的全局处理器，也不会到达错误边界。

被抛出的值会被规范化：`Error` 的 `name`、`message` 和 `stack` 会被捕获；其他任何值（字符串、普通对象）会被转换成字符串作为消息。

返回：`void`

示例

```ts
try {
  await syncCart();
} catch (error) {
  Observe.reportError(error);
}
```

### `setBundleDefaults(defaults)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `defaults` | `{ environment: string, isJsDev: boolean }` |

  

把由 JS bundle 派生的事实（`process.env.NODE_ENV`、`__DEV__`）推入原生存储。包首次被导入时会自动调用一次；宿主应用不应直接调用它。

返回：`void`

### `setGlobalAttributes(attributes)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `attributes`(optional) | [ObserveAttributes](./observe.md#observeattributes) \| null |

  

设置会合并进后续每个指标和日志事件的属性。发生键冲突时，单条记录中的键优先。传入 `null`、`undefined` 或空对象可清除。

返回：`void`

示例

```ts
Observe.setGlobalAttributes({
  subscription_tier: 'pro',
  experiment_variant: 'B',
});
```

### `startSpan(name, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `name` | `string` | 该操作的简短、稳定的名称，例如 `'checkout'`。当名称为空、以保留前缀 `expo.` 开头或长度超过 256 个字符时，Observe 不会记录该 span。 |
| `options`(optional) | [StartSpanOptions](./observe.md#startspanoptions) | 初始属性、父 span 和可选的开始时间 |

  

为一个正在进行中的操作启动 trace span，并返回该 span。该 span 会立即获得自己的 trace ID 和 span ID，因此你可以在它结束前把它作为 `parent` 传给其他 span。

当你调用 `end()` 时，Observe 会保存该 span，并在下一次分发时作为当前会话的一部分发送。如果你从未调用 `end()`，Observe 永远不会发送该 span。

此方法从不抛出异常。当它无法记录 span 时，会记录一条警告。它返回的 span 仍然接受所有调用。

返回：`Span`

该 span。操作结束时请对它调用 `end()`。

示例

```ts
import { Observe } from 'expo-observe';

const span = Observe.startSpan('checkout', { attributes: { 'cart.items': 3 } });
span.addEvent('cart-validated');
span.end();
```

### `withSpan(name, callback, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `name` | `string` | 该操作的简短、稳定的名称。当名称为空、以保留前缀 `expo.` 开头或长度超过 256 个字符时，Observe 不会记录该 span，但回调仍会执行。 |
| `callback` | (span: [Span](./observe.md#span)) => T \| [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<T\> | 要测量的操作。它可以是同步的，也可以是异步的。 |
| `options`(optional) | [StartSpanOptions](./observe.md#startspanoptions) | 初始属性、父 span 和可选的开始时间 |

  

在一个 span 内运行 `callback`。span 先开始，在回调返回或其 promise 结算时结束。

当回调抛出异常或其 promise 被拒绝时，span 以 `'error'` 状态和错误消息结束。返回的 promise 随后会以同一个错误被拒绝，因此你自己的错误处理仍然有效。Observe 内部出现的错误不会改变结果：返回的 promise 的结算方式与回调一致。

回调会收到该 span。可以用这个 span 添加属性和事件，并把它作为 `parent` 传给嵌套 span。Observe 不会自动嵌套 span。在回调内部启动但没有指定 `parent` 的 span 会开启自己的 trace。

返回：`Promise<T>`

一个以回调结果兑现的 promise

示例

```ts
import { Observe } from 'expo-observe';

const receipt = await Observe.withSpan('checkout', async (span) => {
  await Observe.withSpan('validate-cart', () => validateCart(), { parent: span });
  span.addEvent('cart-validated');
  return submitOrder();
});
```

### `Span`

支持平台：Android、iOS、tvOS。

继承：[SharedObject](https://docs.expo.dev/versions/v58.0.0/sdk/expo.md#sharedobjecttype)

表示你测量的一个操作。`startSpan` 返回一个 span，`withSpan` 则把一个 span 传给它的回调。操作运行期间，span 会收集属性和事件。把该 span 作为 `parent` 传入可启动嵌套 span。

调用 `end()` 会保存该 span。如果你从未调用 `end()`，Observe 永远不会发送该 span。

| Property | Type | Description |
| --- | --- | --- |
| spanId | `string` | Span ID，为 16 个小写十六进制字符 |
| traceId | `string` | Trace ID，为 32 个小写十六进制字符。以该 span 作为 `parent` 启动的 span 共享它。 |

Span 方法

### `addEvent(name, options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `name` | `string` | 事件名称，例如 `'cart-validated'` |
| `options`(optional) | [SpanEventOptions](./observe.md#spaneventoptions) | 事件属性和可选的事件时间 |

  

向 span 添加一个时间点事件，例如在被测量操作内部的检查点。当事件名称为空、以保留前缀 `expo.` 开头或长度超过 256 个字符时，Observe 会丢弃该事件并记录一条警告。一个 span 最多有 32 个事件会到达服务器。

调用 `end()` 后无效。

返回：`void`

示例

```ts
span.addEvent('cart-validated', { attributes: { 'cart.items': 3 } });
```

### `end(options)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `options`(optional) | [SpanEndOptions](./observe.md#spanendoptions) | 可选的状态、用于 `'error'` 状态的错误消息，以及可选的结束时间 |

  

结束该 span 并保存它。Observe 会在下一次分发时发送该 span。只有第一次调用有效。后续调用会记录一条警告，不做任何事。

返回：`void`

示例

```ts
try {
  await submitOrder();
  span.end();
} catch (error) {
  span.end({ status: 'error', message: String(error) });
  throw error;
}
```

### `setAttributes(attributes)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `attributes` | Record<string, [LogAttributeValue](./observe.md#logattributevalue)\> | 属性名到值的映射。值可以是字符串、数字、布尔值、数组或嵌套对象。 |

  

向 span 添加属性。再次设置同一个键会替换它的值。属性会经过与 `logEvent` 属性相同的校验：Observe 会丢弃空键和保留的 `expo.*` 命名空间中的键，并记录一条警告。

调用 `end()` 后无效。

返回：`void`

示例

```ts
span.setAttributes({ 'cart.items': 3, 'payment.method': 'card' });
```

## 类型

### `AppMetricsErrorBoundaryFallbackProps`

支持平台：Android、iOS、tvOS。

传给 `fallback` 渲染函数的参数。

| Property | Type | Description |
| --- | --- | --- |
| error | `unknown` | 子树抛出的值。通常是 `Error`，但任何值都可能被抛出。 |
| resetError | `() => void` | 清除已捕获的错误并重新渲染子节点。可用它提供"重试"操作；子节点会重新挂载，因此从干净的状态开始。 |

### `AppMetricsErrorBoundaryProps`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| children | `React.ReactNode` | - |
| fallback | React.ReactElement \| null \| (props: [AppMetricsErrorBoundaryFallbackProps](./observe.md#appmetricserrorboundaryfallbackprops)) => React.ReactNode | 捕获错误后用来替代该子树渲染的内容。提供以下之一：要原样渲染的 React 元素；接收 `error` 和 `resetError` 回调的函数（用于展示详情并提供重试）；`null` 表示什么都不渲染。错误边界无法通过重新抛出来复现 React Native 的默认崩溃，因此它总是渲染上述之一；不存在只捕获不渲染的模式。没有被任何边界捕获的错误仍会由全局 `ErrorUtils` 处理器记录。 |

### `AppMetricsRootProps`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| children | `React.ReactNode` | - |
| errorBoundaryFallback(optional) | `AppMetricsErrorBoundaryProps[fallback]` | 设置后，应用会被包裹在一个使用该 `fallback` 的 `AppMetricsErrorBoundary` 中，在根部捕获 React 渲染阶段的错误。省略它则不会挂载任何边界，渲染错误保持 React Native 的默认行为（它们仍会由全局 `ErrorUtils` 处理器记录，只是没有组件堆栈）。传入 `null` 可以捕获但不渲染任何内容。要把边界放在树的更深处，请直接使用 `AppMetricsErrorBoundary`。 |

### `LogAttributeValue`

支持平台：Android、iOS、tvOS。

日志事件 `attributes` 映射中可接受的值类型。字符串、数字和布尔值以带类型的原始值存储；数组和嵌套映射保留其结构。其他 JS 值（函数、`Date`、`undefined` 等）不受支持，可能被下游消费者丢弃。

类型：`string` 或 `number` 或 `boolean` 或如下形式的 `object`：

| Property | Type | Description |
| --- | --- | --- |
| key[(index signature)](https://www.typescriptlang.org/docs/handbook/2/objects.html#index-signatures) | [LogAttributeValue](./observe.md#logattributevalue) | - |

### `LogEventOptions`

支持平台：Android、iOS、tvOS。

`logEvent` 接受的可选配置。事件名称作为第一个位置参数传入，因为它是必需的，也是大多数调用方唯一设置的字段。

| Property | Type | Description |
| --- | --- | --- |
| attributes(optional) | Record<string, [LogAttributeValue](./observe.md#logattributevalue)\> \| null | 附加到事件上的自定义属性。每个条目都保留其原始值类型——支持的形式见 `LogAttributeValue`。 |
| body(optional) | `string \| null` | 描述事件的可选自由格式消息。 |
| displayName(optional) | `string \| null` | 事件的可选人类友好标签。与 `name`（稳定的机器标识符）不同，它用于在仪表盘中展示，不受命名方案限制。 |
| severity(optional) | [LogSeverity](./observe.md#logseverity) \| null | 事件的严重级别。默认：`"info"` |

### `LogSeverity`

支持平台：Android、iOS、tvOS。

字面量类型：`string`

日志事件的严重级别，从最轻到最严重排列：

-   `"trace"` — 细粒度追踪，通常只在复现特定问题时有帮助。
-   `"debug"` — 开发期间有用的诊断细节；通常在生产环境中被过滤掉。
-   `"info"` — 记录正常应用行为的常规、预期事件。
-   `"warn"` — 意外但可恢复、值得调查的状况。
-   `"error"` — 某个操作失败；应用继续运行，但处于降级状态。
-   `"fatal"` — 严重失败，通常紧接着应用终止。

可接受的值为：`'trace'` | `'debug'` | `'info'` | `'warn'` | `'error'` | `'fatal'`

### `MetricAttributes`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| params(optional) | `Record<string, unknown>` | 要附加到指标上的自定义参数。 |
| routeName(optional) | `string \| null` | 与指标关联的路由名称。省略时，某些指标会用合理的默认值填充它——例如 TTI 指标会回退到从路由器检测到的初始路由名称。 |

### `ObserveAttribute`

支持平台：Android、iOS、tvOS。

类型：[LogAttributeValue](./observe.md#logattributevalue)

在 `setGlobalAttributes` 和其他 Observe API 中可作为属性值接受的值类型。字符串、数字和布尔值以带类型的原始值存储；数组和嵌套映射保留其结构。

### `ObserveAttributes`

支持平台：Android、iOS、tvOS。

类型：Record<string, [ObserveAttribute](./observe.md#observeattribute)\>

属性键到值的映射，`setGlobalAttributes` 以及其他接受自由格式属性载荷的 Observe API 都接受这种形式。

### `ObserveConfig`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| dispatchInDebug(optional) | `boolean` | 是否分发在宿主应用的调试构建中收集的指标。为 `false` 时，调试构建产生的指标会被标记为已发送但不会被分发。为 `true` 时，调试构建的指标会与发布构建的指标一起分发。对发布构建无效。如果 `dispatchingEnabled` 为 `false`，无论 `dispatchInDebug` 如何都不会分发任何内容。`sampleRate` 和 `errorSampleRate` 在调试构建中也同样适用。默认：`false` |
| dispatchingEnabled(optional) | `boolean` | 是否把可观测性事件分发到服务器。为 `false` 时，任何待处理的指标都会被标记为已发送但不会被分发，并且在此项重新设为 `true` 之前不会再分发任何指标。默认：`true` |
| environment(optional) | `string` | 可观测性事件的环境。默认：`process.env.NODE_ENV` |
| errorHandlingEnabled(optional) | `boolean` | 是否把未处理的 JavaScript 错误记录为 `exception` 日志事件。为 `false` 时，未处理的错误不再被记录。React Native 自身的处理方式不受影响：开发环境中的红屏和生产环境中的致命终止仍然会发生。你用 `reportError` 自行上报的错误，以及由 `ObserveErrorBoundary` 捕获的渲染阶段错误，同样不受影响。注意：该处理器在包首次被导入时安装，比任何 configure 调用都早。因此在 configure 运行之前抛出的错误仍然会被记录。默认：`true` |
| errorSampleRate(optional) | `number` | 应分发错误的安装比例，取值为 `[0, 1]`。超出该范围的值会被钳制。可用它来比其他事件保留更多错误，例如 `sampleRate: 0.03` 配合 `errorSampleRate: 1`。错误包括未处理的 JavaScript 错误、来自 `reportError` 和 `ObserveErrorBoundary` 的错误，以及原生崩溃报告。其他所有事件都遵循 `sampleRate`。`errorSampleRate` 是一个下限：对 `sampleRate` 在采样内的安装始终会发送错误。更低的值不会生效，并且 `configure()` 会打印一条警告。未设置的 `sampleRate` 按 `1` 计算。`dispatchingEnabled` 和 `dispatchInDebug` 对错误的作用与其他事件相同。默认：`` undefined - errors follow `sampleRate` `` |
| integrations(optional) | [ObserveIntegrationsConfig](./observe.md#observeintegrationsconfig) | 选择启用按集成的行为。参见 [Expo Router](https://docs.expo.dev/eas/observe/integrations/expo-router.md) 和 [React Navigation](https://docs.expo.dev/eas/observe/integrations/react-navigation.md) 集成，或[集成你自己的包](https://docs.expo.dev/eas/observe/integrations/third-party.md)。 |
| networkTraces(optional) | boolean \| [ObserveNetworkTracesConfig](./observe.md#observenetworktracesconfig) | 网络请求是否被记录为 trace span。传 `true` 记录每个请求，或传对象只记录匹配过滤条件的请求。默认关闭，因为每个被记录的 span 都会计入你的事件配额。这控制的是记录，而不只是导出：被关闭或被过滤掉的请求永远不会进入本地数据库。它只对之后的请求生效，因此本次启动中更早记录的内容仍会被发送。该设置在多次启动之间保持。默认：`false` |
| sampleRate(optional) | `number` | 应分发指标的安装比例，取值为 `[0, 1]`。超出该范围的值会被钳制。该决策**按安装确定**——对于给定比例，一台设备要么永久在采样内，要么永久在采样外，因此该选择在多次应用启动之间保持稳定。与 `dispatchingEnabled` 的交互：如果 `dispatchingEnabled` 为 `false`，指标永远不会被分发。如果 `dispatchingEnabled` 为 `true`（或未设置），则仅当该设备在采样内时分发指标。设置了更高的 `errorSampleRate` 时，错误遵循它。注意：最终落在采样之外的设备会丢弃待处理的指标，而不是累积它们。默认：`undefined - metrics from all devices are sent` |

### `ObserveModuleEvents`

支持平台：Android、iOS、tvOS。

由原生 `ExpoObserve` 模块发出的事件。

| Property | Type | Description |
| --- | --- | --- |
| configure | (payload: { integrations: [ObserveIntegrationsConfig](./observe.md#observeintegrationsconfig) }) => void | 在每次 `configure(...)` 调用时触发，携带解析后的 `integrations` 配置 |

### `ObserveNavigationIntegrationConfig`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| filteredParams(optional) | `string[]` | 要从导出的导航指标 `routeParams` 中移除的路由参数或查询参数键。当某个已配置的参数从指标中被移除时，导出的解析后 URL/路径会被替换为 `urlHidden: true`。不影响 `routeName`。 |

### `ObserveNetworkTracesConfig`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| enabled(optional) | `boolean` | 是否记录网络请求。设为 `false` 可在保留已配置过滤器的情况下不记录任何内容。默认：`true` |
| filter(optional) | `NetworkRequestFilter \| null` | 只记录匹配该过滤器的请求。省略某个字段表示匹配所有请求；空数组表示不匹配任何请求。 |

### `ObserveReanimatedIntegrationConfig`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| level(optional) | `'1' \| '2'` | Reanimated 打印和上报的最低日志级别。传入 `react-native-reanimated` 中的 `ReanimatedLogLevel` 值：`ReanimatedLogLevel.warn`（`1`）或 `ReanimatedLogLevel.error`（`2`）。默认：`ReanimatedLogLevel.warn` |
| reportWarnings(optional) | `boolean` | 该集成是否也把 Reanimated 警告作为名为 `reanimated.warning` 的事件上报给 Observe。无论是否如此，Reanimated 都会把警告打印到控制台。默认：`false` |
| strict(optional) | `boolean` | Reanimated 是否也打印和上报它的严格模式警告。默认：`true` |

### `RecordSpanOptions`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| attributes(optional) | Record<string, [LogAttributeValue](./observe.md#logattributevalue)\> \| null | 附加到 span 上的属性。值会经过与 `logEvent` 属性相同的校验。 |
| endTime | `number` | 被测量操作结束时的 Unix 纪元毫秒时间戳，例如 `Date.now()` 返回的值。 |
| parent(optional) | [Span](./observe.md#span) \| null | 该 span 嵌套于其下的 span。被记录的 span 会延续父级的 trace 并引用它的 span id。省略则得到一个开启自己 trace 的根 span。 |
| startTime | `number` | 被测量操作开始时的 Unix 纪元毫秒时间戳，例如 `Date.now()` 返回的值。 |

### `SpanEndOptions`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| endTime(optional) | `number \| null` | 用 Unix 纪元毫秒覆盖作为 span 结束时间的"当前时间"。来自 `performance.now()` 的值，或以秒、微秒为单位的值，会被忽略并给出警告，span 立即结束。 |
| message(optional) | `string \| null` | 解释 `'error'` 状态的自由文本细节，例如失败的消息。对其他任何状态都会被忽略：OpenTelemetry 只允许在错误状态下提供状态描述。 |
| status(optional) | [SpanStatus](./observe.md#spanstatus) \| null | `'error'` 标记该操作失败；`'ok'` 显式标记成功。省略则保持状态未设置，这是成功 span 的通常选择。其他任何值都会被忽略并给出警告。 |

### `SpanEventOptions`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| attributes(optional) | Record<string, [LogAttributeValue](./observe.md#logattributevalue)\> \| null | 附加到事件上的属性。值会经过与 `logEvent` 属性相同的校验。 |
| time(optional) | `number \| null` | 用 Unix 纪元毫秒覆盖事件时间。未提供时，事件在 `addEvent` 运行时打上当前时间戳。来自 `performance.now()` 的值，或以秒、微秒为单位的值，会被忽略并给出警告。 |

### `SpanStatus`

支持平台：Android、iOS、tvOS。

字面量类型：`string`

已完成的 span 的状态。按照 OpenTelemetry 的约定，省略状态会使它保持未设置，这是成功操作的通常选择。

可接受的值为：`'ok'` | `'error'`

### `StartSpanOptions`

支持平台：Android、iOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| attributes(optional) | Record<string, [LogAttributeValue](./observe.md#logattributevalue)\> \| null | 在启动时附加到 span 上的属性。值会经过与 `logEvent` 属性相同的校验。 |
| parent(optional) | [Span](./observe.md#span) \| null | 该 span 嵌套于其下的 span。子级会延续父级的 trace 并引用它的 span id。省略则得到一个开启自己 trace 的根 span。不存在隐式的父子关系。 |
| startTime(optional) | `number \| null` | 用 Unix 纪元毫秒覆盖作为 span 开始时间的"当前时间"，适用于开始时间在调用之前就已测量的操作。请从 `Date.now()` 取值：来自 `performance.now()` 的值，或以秒、微秒为单位的值，会被忽略并给出警告，span 立即开始。 |
