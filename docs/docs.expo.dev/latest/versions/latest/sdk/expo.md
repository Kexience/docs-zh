---
source_url: https://docs.expo.dev/versions/latest/sdk/expo
source_hash: sha256:57515c88ea9b11d7267b9fe73e6669aacd2f8accdcfa727b811e9ebabb536a63
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo

Expo 及相关包的一组通用方法与类型。

Android、iOS、tvOS、Web，已包含在 Expo Go 中

## 安装

```sh
# npm
npx expo install expo

# yarn
yarn expo install expo

# pnpm
pnpm expo install expo

# bun
bun expo install expo
```

## API

```tsx
import * as Expo from 'expo';
```

### `expo/fetch` API

`expo/fetch` 提供一个[符合 WinterCG 规范的 Fetch API](https://fetch.spec.whatwg.org/)，在 Web 与移动环境中行为一致，从而确保 Expo 应用内获得标准化、跨平台的 fetch 体验。

```ts Streaming fetch
import { fetch } from 'expo/fetch';

const resp = await fetch('https://httpbin.org/drip?numbytes=512&duration=2', {
  headers: { Accept: 'text/event-stream' },
});
const reader = resp.body.getReader();
const chunks = [];
while (true) {
  const { done, value } = await reader.read();
  if (done) {
    break;
  }
  chunks.push(value);
}
const buffer = new Uint8Array(chunks.reduce((acc, chunk) => acc + chunk.length, 0));
console.log(buffer.length); // 512
```

> **注意：** 在 Android 和 iOS 上，`expo/fetch` 也会作为全局 `fetch` 安装。这意味着任何未从 `expo/fetch` 导入的 `fetch(...)` 调用都会使用同一套符合 WinterCG 规范的实现。若要保留 React Native 内置的 `fetch` 作为全局实现，请在你的[环境变量](https://docs.expo.dev/guides/environment-variables.md)中设置 `EXPO_PUBLIC_USE_RN_FETCH=1`。无论该标志如何设置，从 `expo/fetch` 具名导入的用法都继续有效。

### 编码 API

`TextEncoder` 和 `TextDecoder` 是内置 API，提供了以各种字符编码对文本进行编码和解码的方式。它们在所有平台上都可用。Web 和 Node.js 的支持情况参见[浏览器与服务端运行时支持](https://caniuse.com/textencoder)。

```ts TextEncoder and TextDecoder
// [104, 101, 108, 108, 111]
const hello = new TextEncoder().encode('hello');

// "hello"
const text = new TextDecoder().decode(hello);
```

`TextEncoder` API 由 Hermes 提供；从 SDK 58 和 React Native 0.88 起，`TextDecoder` API 也由 Hermes 提供。参见 Hermes GitHub 仓库中的源码 [TextEncoder.cpp](https://github.com/facebook/hermes/blob/9e2bbf8eda15936ee00aee4f8e024ceaa7cd800d/lib/VM/JSLib/TextEncoder.cpp#L1) 和 [TextDecoder.cpp](https://github.com/facebook/hermes/blob/4188b63f24026ca62b79dc81d95db122a59c6089/API/hermes/extensions/contrib/TextDecoder.cpp)。`TextDecoder` 支持 UTF-8、UTF-16，以及 `windows-1252`（又称 `latin1`）等传统单字节编码。如果你使用自定义的 JavaScript 运行时，它必须在 Expo 初始化之前提供 `TextDecoder`。

这些 API 的流式对应版本 `TextEncoderStream` 和 `TextDecoderStream` 在所有平台上也可用。它们让你能以流式方式编码和解码文本，这在处理大量数据而无需一次性全部载入内存时很有用。

```ts TextEncoderStream
const encoder = new TextEncoderStream();
const stream = new ReadableStream({
  start(controller) {
    controller.enqueue('Hello');
    controller.enqueue('World');
    controller.close();
  },
});
const reader = stream.pipeThrough(encoder).getReader();
reader.read().then(({ done, value }) => {
  console.log(value); // Uint8Array [72, 101, 108, 108, 111]
});
```

### Streams API

原生平台上也支持标准 Web streams，以与 Web 和服务端平台的行为保持一致。特定的 Web 和 Node.js 支持情况参见[浏览器与服务端运行时支持](https://caniuse.com/streams)。Expo Hosting 服务端运行时同样包含对标准 Web streams API 的支持。

全局可访问 `ReadableStream`、`WritableStream` 和 `TransformStream` 类。

```js ReadableStream
const stream = new ReadableStream({
  start(controller) {
    controller.enqueue('Hello');
    controller.enqueue('World');
    controller.close();
  },
});
const reader = stream.getReader();
reader.read().then(({ done, value }) => {
  console.log(value); // Hello
});
reader.read().then(({ done, value }) => {
  console.log(value); // World
});
```

### URL API

`URL` 在所有平台上提供标准 API。

在原生平台上，内置的 `URL` 和 `URLSearchParams` 实现取代了 `react-native` 中的 shim。Web 和 Node.js 的支持情况参见[浏览器与服务端运行时支持](https://caniuse.com/url)。

```ts URL and URLSearchParams
const url = new URL('https://expo.dev');

const params = new URLSearchParams();
```

Expo 内置的 `URL` 支持力求完全[符合规范](https://developer.mozilla.org/en-US/docs/Web/API/URL)。唯一尚未支持的例外是原生平台目前不支持主机名中的[非 ASCII 字符](https://unicode.org/reports/tr46/)。

```ts Non-ASCII characters
console.log(new URL('http://🥓').toString());

// This outputs the following:
// - Web, Node.js: http://xn--pr9h/
// - Android, iOS: http://🥓/
```

### `structuredClone`

`structuredClone` 是一个内置函数，允许你创建值的深拷贝，包括 `Map`、`Set` 和 `ArrayBuffer` 等复杂对象。它在所有平台上都可用。

```ts
const original = { name: 'Expo', date: new Date() };
const clone = structuredClone(original);
console.log(clone); // { name: 'Expo', date: Date }
```

`ArrayBuffer` 和 `TypedArray` 的 `transfer` 选项尚未实现。

请移除 `structuredClone` 的任何自定义 polyfill，以避免体积膨胀。更多信息参见关于[结构化克隆算法](https://developer.mozilla.org/en-US/docs/Web/API/Window/structuredClone)的标准文档。

## 常量

### `Platform`

支持的平台：Android、iOS、tvOS、Web。

类型：`{ canUseEventListeners: boolean, canUseViewport: boolean, isAsyncDebugging: boolean, isDOMAvailable: boolean, isQuest: boolean, OS: string, select: PlatformSelect }`

### `SharedRef`

支持的平台：Android、iOS、tvOS、Web。

类型：`SharedRef`

### `uuid`

支持的平台：Android、iOS、tvOS、Web。

类型：[UUID](./expo.md#uuid)

## Hooks

### `useEvent(eventEmitter, eventName, initialValue)`

支持的平台：Android、iOS、tvOS、Web。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `eventEmitter` | [EventEmitter](https://docs.expo.dev/versions/v58.0.0/sdk/expo.md#eventemittertype)<TEventsMap\> | 一个会发出事件的对象。例如原生模块、共享对象，或 [`EventEmitter`](./expo.md#eventemittertype) 的实例。 |
| `eventName` | `TEventName` | 要监听的事件名称。 |
| `initialValue`（可选） | `TInitialValue \| null` | 在事件首次被调用之前使用的事件参数。默认值：`null` |

  

一个 React hook，用于监听给定对象发出的事件。返回的值是一个事件参数，每当有新事件派发时它就会被更新。

返回：`InferEventParameter<TEventListener, TInitialValue>`

事件监听器的参数。

示例

```tsx
import { useEvent } from 'expo';
import { VideoPlayer } from 'expo-video';

export function PlayerStatus({ videoPlayer }: { videoPlayer: VideoPlayer }) {
  const { status } = useEvent(videoPlayer, 'statusChange', { status: videoPlayer.status });

  return <Text>{`Player status: ${status}`}</Text>;
}
```

### `useEventListener(eventEmitter, eventName, listener)`

支持的平台：Android、iOS、tvOS、Web。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `eventEmitter` | [EventEmitter](https://docs.expo.dev/versions/v58.0.0/sdk/expo.md#eventemittertype)<TEventsMap\> | 一个会发出事件的对象。例如原生模块、共享对象，或 [`EventEmitter`](./expo.md#eventemittertype) 的实例。 |
| `eventName` | `TEventName` | 要监听的事件名称。 |
| `listener` | `TEventListener` | 事件派发时要调用的函数。 |

  

一个 React hook，用于监听给定对象发出的事件，并在每次派发新事件时调用监听函数。事件监听器会在首次渲染时自动添加，并在组件卸载时移除。

返回：`void`

示例

```tsx
import { useEventListener } from 'expo';
import { useVideoPlayer, VideoView } from 'expo-video';

export function VideoPlayerView() {
  const player = useVideoPlayer(videoSource);

  useEventListener(player, 'playingChange', ({ isPlaying }) => {
    console.log('Player is playing:', isPlaying);
  });

  return <VideoView player={player} />;
}
```

### `useReleasingSharedObject(factory, dependencies)`

支持的平台：Android、iOS、tvOS、Web。

| 参数 | 类型 |
| --- | --- |
| `factory` | `() => TSharedObject` |
| `dependencies` | `DependencyList` |

  

返回一个共享对象，在组件卸载时会自动清理。

返回：`TSharedObject`

### `useReleasingSharedObjectWithLifecycle(lifecycle, dependencies)`

支持的平台：Android、iOS、tvOS、Web。

| 参数 | 类型 |
| --- | --- |
| `lifecycle` | [ReleasingSharedObjectLifecycle](./expo.md#releasingsharedobjectlifecycle)<TSharedObject\> |
| `dependencies` | `DependencyList` |

  

返回一个共享对象，并把依赖变化委托给生命周期回调处理。

返回：`TSharedObject`

## 类

### `CodedError`

支持的平台：Android、iOS、tvOS、Web。

类型：类，继承自 [Error](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error)

一个通用错误类，应被用于 Expo 模块中的所有错误。它保证带有 `code` 字段，可用于区分不同类型的错误，而无需进一步继承 Error。

CodedError Properties

### `code`

支持的平台：Android、iOS、tvOS、Web。

类型：`string`

### `info`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`any`

### `UnavailabilityError`

支持的平台：Android、iOS、tvOS、Web。

类型：类，继承自 `CodedError`

一个用于在访问当前运行平台上不可用、不受支持或尚未实现的属性时抛出的错误类。

UnavailabilityError Properties

### `code`

支持的平台：Android、iOS、tvOS、Web。

类型：`string`

### `info`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`any`

### `EventEmitterType`

支持的平台：Android、iOS、tvOS、Web。

一个提供一致的事件发出与监听 API 的类。它与其他的 emitter API（例如 Node 的 EventEmitter 和 `fbemitter`）共享许多概念。当事件被发出时，附加到该特定事件上的所有函数都会被**同步**调用。被调用监听器返回的任何值都会被**忽略**并丢弃。它的实现由 C++ 编写，在所有平台上通用。

EventEmitterType Methods

### `addListener(eventName, listener)`

支持的平台：Android、iOS、tvOS、Web。

| 参数 | 类型 |
| --- | --- |
| `eventName` | `EventName` |
| `listener` | `TEventsMap[EventName]` |

  

为给定的事件名称添加一个监听器。

返回：`EventSubscription`

### `emit(eventName, ...args)`

支持的平台：Android、iOS、tvOS、Web。

| 参数 | 类型 |
| --- | --- |
| `eventName` | `EventName` |
| `...args` | `Parameters<TEventsMap[EventName]>` |

  

同步调用附加到该特定事件上的所有监听器。事件可以包含任意数量的参数，这些参数会传递给监听器。

返回：`void`

### `listenerCount(eventName)`

支持的平台：Android、iOS、tvOS、Web。

| 参数 | 类型 |
| --- | --- |
| `eventName` | `EventName` |

  

返回添加到给定事件的监听器数量。

返回：`number`

### `removeAllListeners(eventName)`

支持的平台：Android、iOS、tvOS、Web。

| 参数 | 类型 |
| --- | --- |
| `eventName` | `keyof TEventsMap` |

  

移除给定事件名称的所有监听器。

返回：`void`

### `removeListener(eventName, listener)`

支持的平台：Android、iOS、tvOS、Web。

| 参数 | 类型 |
| --- | --- |
| `eventName` | `EventName` |
| `listener` | `TEventsMap[EventName]` |

  

移除给定事件名称的一个监听器。

返回：`void`

### `startObserving(eventName)`

支持的平台：Android、iOS、tvOS、Web。

| 参数 | 类型 |
| --- | --- |
| `eventName` | `EventName` |

  

当给定名称的事件的第一个监听器被添加时，该函数会被自动调用。在子类中覆写它，可在事件开始被观察后执行一些额外的设置。

返回：`void`

### `stopObserving(eventName)`

支持的平台：Android、iOS、tvOS、Web。

| 参数 | 类型 |
| --- | --- |
| `eventName` | `EventName` |

  

当给定名称的事件的最后一个监听器被移除时，该函数会被自动调用。在子类中覆写它，可在事件不再被观察后执行一些额外的清理。

返回：`void`

### `NativeModuleType`

支持的平台：Android、iOS、tvOS、Web。

类型：类，继承自 [EventEmitter](https://docs.expo.dev/versions/v58.0.0/sdk/expo.md#eventemittertype)<TEventsMap\>

所有原生模块的类。继承自 [`EventEmitter`](./expo.md#eventemittertype) 类。

### `SharedObjectType`

支持的平台：Android、iOS、tvOS、Web。

类型：类，继承自 [EventEmitter](https://docs.expo.dev/versions/v58.0.0/sdk/expo.md#eventemittertype)<TEventsMap\> 并实现 [EventEmitter](https://docs.expo.dev/versions/v58.0.0/sdk/expo.md#eventemittertype)<TEventsMap\>

所有共享对象的基类，继承自 [`EventEmitter`](./expo.md#eventemittertype) 类。其实现由 C++ 编写，通过 JSI 安装，在移动平台上通用。

SharedObjectType Methods

### `release()`

支持的平台：Android、iOS、tvOS、Web。

一个把 JS 对象与原生对象分离的函数，让原生对象能在 JS 对象被 JS 垃圾回收器回收之前先释放。此后对该对象原生函数的任何调用都会抛出错误，因为它已不再与自己的原生对应物关联。

在大多数情况下你都不需要使用该函数，只有某些性能关键的场景例外——这些场景下手动内存管理是合理的，并且已知该原生对象独占保留了某些原生内存（例如二进制数据或图片位图）。在调用该函数之前，你应确保之后没有其他东西会使用该对象。由 React hook 创建的共享对象通常会在 effect 的清理阶段自动释放，例如 `expo-video` 中的 `useVideoPlayer()` 和 `expo-image` 中的 `useImage()`。

返回：`void`

### `SharedRefType`

支持的平台：Android、iOS、tvOS、Web。

类型：类，继承自 [SharedObject](https://docs.expo.dev/versions/v58.0.0/sdk/expo.md#sharedobjecttype)<TEventsMap\> 并实现 [SharedObject](https://docs.expo.dev/versions/v58.0.0/sdk/expo.md#sharedobjecttype)<TEventsMap\>

一个持有任意原生对象引用的 [`SharedObject`](./expo.md#sharedobjecttype)。它允许在不同的独立库之间传递对原生实例的引用。

例如，`expo-image` 中的 `ImageRef` 在 Android 上引用一个 [`Drawable`](https://developer.android.com/reference/android/graphics/drawable/Drawable)，在 iOS 上引用一个 [`UIImage`](https://developer.apple.com/documentation/uikit/uiimage)。由于这两种类型在这些平台上都很常见，不同的原生模块可以互相使用它们而无需彼此依赖。特别是，这使得 `expo-image-manipulator` 可以把处理后的图片直接传给 `expo-image` 的图片视图，而无需对文件系统做任何额外的读写。

SharedRefType Properties

### `nativeRefType`

支持的平台：Android、iOS、tvOS、Web。

类型：`string`

原生引用的类型。

## 方法

### `createPermissionHook(methods)`

支持的平台：Android、iOS、tvOS、Web。

| 参数 | 类型 |
| --- | --- |
| `methods` | `PermissionHookMethods<Permission, Options>` |

  

创建新的、内置权限方法的权限 hook。可用于在每个模块中快速创建特定的权限 hook。

返回：`(options: PermissionHookOptions<Options>) => [Permission | null, RequestPermissionMethod<Permission>, GetPermissionMethod<Permission>]`

### `createSnapshotFriendlyRef()`

支持的平台：Android、iOS、tvOS、Web。

创建一个对快照友好的 React ref 对象。它在快照中会表示为 `[React.ref]`。

返回：`RefObject<T | null>`

一个 React ref 对象。

### `installOnUIRuntime(uiRuntimeHolder)`

支持的平台：Android、iOS、tvOS、Web。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `uiRuntimeHolder` | `object` | 来自 `react-native-worklets` 中 `getUIRuntimeHolder()` 的 UI 运行时持有者。 |

  

把 Expo Modules 安装到 UI worklet 运行时上，使 worklet 回调与可序列化的 SharedObject 也能在其中工作。

返回：`void`

### `isRunningInExpoGo()`

支持的平台：Android、iOS、tvOS、Web。

返回一个布尔值，表示应用是否运行在 Expo Go 中。

返回：`boolean`

### `registerRootComponent(component)`

支持的平台：Android、iOS、tvOS、Web。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `component` | `ComponentType<P>` | 渲染应用其余部分的 React 组件类。 |

  

设置在 Android、iOS、tvOS 和 Web 上原生渲染于应用根 React Native 视图中的初始 React 组件。

该方法会做以下事情：

-   调用 React Native 的 `AppRegistry.registerComponent`。
-   在 Web 上调用 React Native web 的 `AppRegistry.runApplication`，渲染到根 `index.html` 文件。
-   全局 polyfill `process.nextTick` 函数。

该方法还会添加以下仅在开发中可用、在生产 bundle 中会被移除的特性。

-   为应用添加 Fast Refresh 与 bundle 拆分指示器。
-   在 `expo-updates` 包配置错误时触发断言。
-   在浏览器中运行时，如果 `react-native` 没有别名为 `react-native-web`，则触发断言。

返回：`void`

> **参见：** 关于如何在已有的（bare）React Native 应用中设置 `registerRootComponent`，参见下文的[常见问题](./expo.md#rootregistercomponent-setup-for-existing-react-native-projects)。

### `registerWebModule(moduleImplementation, moduleName)`

支持的平台：Android、iOS、tvOS、Web。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `moduleImplementation` | `ModuleType` | 一个继承自 `NativeModule` 的类。该类会注册到 `globalThis.expo.modules[className]` 下。 |
| `moduleName` | `string` | 用于在 `globalThis.expo.modules[className]` 下注册该模块的名称。 |

  

注册一个 Web 模块。

返回：`InstanceType<ModuleType>`

传入参数的类的单例实例。

### `reloadAppAsync(reason)`

支持的平台：Android、iOS、tvOS、Web。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `reason`（可选） | `string` | 重载应用的原因。仅在某些平台上使用。默认值：`'Reloaded from JS call'` |

  

重载应用。该方法在 release 与 debug 构建中都有效。

与 [`Updates.reloadAsync()`](./updates.md#updatesreloadasyncoptions) 不同，即使有新的更新可用，该函数也不会使用新更新。它只是使用当前正在运行的同一个 JavaScript bundle 重载应用。

返回：`Promise<void>`

### `requireNativeModule(moduleName)`

支持的平台：Android、iOS、tvOS、Web。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `moduleName` | `string` | 所请求的原生模块名称。 |

  

导入以给定名称注册的原生模块。它首先尝试加载通过 JSI host object 安装的模块，然后回退到 bridge proxy 模块。注意，从 proxy 加载的模块可能不支持同步函数等某些特性。

返回：`ModuleType`

表示该原生模块的对象。

### `requireNativeView(moduleName, viewName)`

支持的平台：Android、iOS、tvOS、Web。

| 参数 | 类型 |
| --- | --- |
| `moduleName` | `string` |
| `viewName`（可选） | `string` |

  

`requireNativeComponent` 的直接替代品。

返回：`ComponentType<P>`

### `requireOptionalNativeModule(moduleName)`

支持的平台：Android、iOS、tvOS、Web。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `moduleName` | `string` | 所请求的原生模块名称。 |

  

导入以给定名称注册的原生模块。与 `requireNativeModule` 相同，但当找不到该模块时返回 `null`，而不是抛出错误。

返回：`ModuleType | null`

表示该原生模块的对象，找不到时为 `null`。

## 事件订阅

### `useEventListener(eventEmitter, eventName, listener)`

支持的平台：Android、iOS、tvOS、Web。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `eventEmitter` | [EventEmitter](https://docs.expo.dev/versions/v58.0.0/sdk/expo.md#eventemittertype)<TEventsMap\> | 一个会发出事件的对象。例如原生模块、共享对象，或 [`EventEmitter`](./expo.md#eventemittertype) 的实例。 |
| `eventName` | `TEventName` | 要监听的事件名称。 |
| `listener` | `TEventListener` | 事件派发时要调用的函数。 |

  

一个 React hook，用于监听给定对象发出的事件，并在每次派发新事件时调用监听函数。事件监听器会在首次渲染时自动添加，并在组件卸载时移除。

返回：`void`

示例

```tsx
import { useEventListener } from 'expo';
import { useVideoPlayer, VideoView } from 'expo-video';

export function VideoPlayerView() {
  const player = useVideoPlayer(videoSource);

  useEventListener(player, 'playingChange', ({ isPlaying }) => {
    console.log('Player is playing:', isPlaying);
  });

  return <VideoView player={player} />;
}
```

## 接口

### `EventSubscription`

支持的平台：Android、iOS、tvOS、Web。

一个订阅对象，便于从 emitter 上移除事件监听器。

EventSubscription Methods

### `remove()`

支持的平台：Android、iOS、tvOS、Web。

移除为该订阅创建的事件监听器。调用该函数后，监听器将不再从 emitter 接收任何事件。

返回：`void`

## 类型

### `EventEmitter`

支持的平台：Android、iOS、tvOS、Web。

类型：`ExpoEventEmitter<TEventsMap>`

### `FloatBasedTypedArray`

支持的平台：Android、iOS、tvOS、Web。

字面量类型：`union`

所有基于浮点数的 [`TypedArray` 对象](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/TypedArray#typedarray_objects)的联合类型。

可接受的值为：[Float32Array](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Float32Array) | [Float64Array](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Float64Array)

### `IntBasedTypedArray`

支持的平台：Android、iOS、tvOS、Web。

字面量类型：`union`

所有基于整数的 [`TypedArray` 对象](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/TypedArray#typedarray_objects)的联合类型。

可接受的值为：[Int8Array](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Int8Array) | [Int16Array](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Int16Array) | [Int32Array](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Int32Array)

### `PermissionExpiration`

支持的平台：Android、iOS、tvOS、Web。

字面量类型：`union`

权限过期时间。目前所有权限都是永久授予的。

可接受的值为：`'never'` | `number`

### `PermissionHookOptions`

支持的平台：Android、iOS、tvOS、Web。

字面量类型：`union`

可接受的值为：`PermissionHookBehavior` | `Options`

### `PermissionResponse`

支持的平台：Android、iOS、tvOS、Web。

由权限获取与请求函数返回的对象。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| canAskAgain | `boolean` | 表示是否可以再次向用户请求该特定权限。如果不可以，应引导用户前往"设置"应用来启用或禁用该权限。 |
| expires | `PermissionExpiration` | 决定权限何时过期。 |
| granted | `boolean` | 一个便利的布尔值，表示权限是否已授予。 |
| status | [PermissionStatus](./expo.md#permissionstatus) | 决定权限的状态。 |

### `ReleasingSharedObjectLifecycle`

支持的平台：Android、iOS、tvOS、Web。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| factory | `() => TSharedObject` | 在 hook 初始化或依赖要求新对象时创建该共享对象。 |
| release(optional) | `(object: TSharedObject) => void` | 在对象被替换之后或组件卸载时释放对象。省略时会调用对象的 `release` 方法。 |
| shouldRecreate(optional) | (object: TSharedObject, context: [ReleasingSharedObjectLifecycleContext](./expo.md#releasingsharedobjectlifecyclecontext)) => boolean | 在渲染期间依赖变化时调用，用于决定是否替换对象。返回 `false` 可保留当前对象，并用 `update` 函数处理依赖变化。省略或返回 `true` 时，依赖变化会重建对象，与 `useReleasingSharedObject` 一致。它必须是纯函数、没有副作用——它会在渲染阶段被调用，React 可能用相同输入多次调用它。 |
| update(optional) | (object: TSharedObject, context: [ReleasingSharedObjectLifecycleContext](./expo.md#releasingsharedobjectlifecyclecontext)) => void \| [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<void\> | 在提交之后、依赖已变化且 `shouldRecreate` 返回了 `false` 时调用。除非提供了 `shouldRecreate` 且对发生变化的依赖返回 `false`，否则它没有任何效果。如果返回的 `Promise` 被拒绝，该错误会通过 `console.error` 记录。如果需要特定的错误处理，请在 `update` 内部处理错误。如果后续的依赖变化或卸载要求释放对象，而异步更新仍在进行中，释放会推迟到它们全部完成之后。 |

### `ReleasingSharedObjectLifecycleContext`

支持的平台：Android、iOS、tvOS、Web。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| dependencies | `DependencyList` | 当前渲染的依赖值。 |
| previousDependencies | `DependencyList` | 上一次已提交的对象生命周期决策时的依赖值。 |

### `TypedArray`

支持的平台：Android、iOS、tvOS、Web。

字面量类型：`union`

[`TypedArray`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/TypedArray) 描述对底层二进制数据缓冲区的类数组视图。

可接受的值为：[IntBasedTypedArray](./expo.md#intbasedtypedarray) | [UintBasedTypedArray](./expo.md#uintbasedtypedarray) | [FloatBasedTypedArray](./expo.md#floatbasedtypedarray)

### `UintBasedTypedArray`

支持的平台：Android、iOS、tvOS、Web。

字面量类型：`union`

所有基于无符号整数的 [`TypedArray` 对象](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/TypedArray#typedarray_objects)的联合类型。

可接受的值为：[Uint8Array](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array) | [Uint8ClampedArray](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint8ClampedArray) | [Uint16Array](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint16Array) | [Uint32Array](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint32Array)

## 枚举

### `PermissionStatus`

支持的平台：Android、iOS、tvOS、Web。

#### `DENIED`

`PermissionStatus.DENIED = "denied"`

用户拒绝了该权限。

#### `GRANTED`

`PermissionStatus.GRANTED = "granted"`

用户授予了该权限。

#### `UNDETERMINED`

`PermissionStatus.UNDETERMINED = "undetermined"`

用户尚未授予或拒绝该权限。

## 常见问题

关于在项目中使用 `expo` 包的一些常见问题。

#### 在已有 React Native 项目中设置 rootRegisterComponent

如果你是手动管理 React Native 工程的 native 目录（**android** 和 **ios**），则需要按以下说明设置 `registerRootComponent` 函数。这对 Expo 模块正常工作来说是必要的。

**Android**

更新 **android/app/src/main/your-package/MainActivity.java** 文件，在 `getMainComponentName` 函数中使用名称 `main`。

```diff android/app/src/main/your-package/MainActivity.java
  @Override
  protected String getMainComponentName() {
+    return "main";
  }
```

**iOS**

更新 iOS 的 **ios/your-project/AppDelegate.(m|mm|swift)** 文件，在 `application:didFinishLaunchingWithOptions:` 函数的 `createRootViewWithBridge:bridge moduleName:@"main" initialProperties:initProps` 一行中使用 **moduleName** `main`。

#### 如果我想把主应用文件命名为 App.js 或 app/_layout.tsx 之外的名字怎么办？

**对于不使用 [Expo Router](../../../router/introduction.md) 的项目**，你可以把 **package.json** 中的 `"main"` 设为工程内的任意文件。如果这样做，你就需要使用 `registerRootComponent`。如果你使用自定义入口文件，`export default` 不会让该组件成为应用的根。

例如，假设你想把 **src/main.jsx** 作为应用的入口文件——也许你不喜欢在工程根目录放 JavaScript 文件。首先，在 **package.json** 中这样设置：

```json package.json
{
  "main": "src/main.jsx"
}
```

然后，在 **src/main.jsx** 中确保调用 `registerRootComponent`，并传入你想在应用根部渲染的组件：

```jsx src/main.jsx
import { registerRootComponent } from 'expo';
import { View } from 'react-native';

function App() {
  return <View />;
}

registerRootComponent(App);
```

**对于使用 [Expo Router](../../../router/introduction.md) 的项目**，你可以按照 [Expo Router 安装指南](../../../router/installation.md#custom-entry-point-to-initialize-and-load)中的这些步骤创建自定义入口点。要在 Expo Router 项目中使用顶层的 **src** 目录，参见 [src 目录参考](https://docs.expo.dev/router/reference/src-directory.md)了解更多信息。
