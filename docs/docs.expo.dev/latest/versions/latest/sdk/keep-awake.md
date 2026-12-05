---
source_url: https://docs.expo.dev/versions/latest/sdk/keep-awake
source_hash: sha256:d5ae14eaacecb8a919f55ed813c9adf0294b3bca62dd34aa50986882586503cb
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo KeepAwake

一个渲染后阻止屏幕休眠的 React 组件。

Android、iOS、tvOS、Web，已包含在 Expo Go 中

推荐版本：~58.0.4

`expo-keep-awake` 提供一个防止屏幕休眠的 React hook，以及一对以命令式方式启用该行为的函数。

## 安装

```sh
# npm
npx expo install expo-keep-awake

# yarn
yarn expo install expo-keep-awake

# pnpm
pnpm expo install expo-keep-awake

# bun
bun expo install expo-keep-awake
```

如果你要在[现有 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 用法

### 示例：hook

```jsx Keep Awake hook
import { useKeepAwake } from 'expo-keep-awake';
import React from 'react';
import { Text, View } from 'react-native';

export default function KeepAwakeExample() {
  useKeepAwake();
  return (
    <View style={{ flex: 1, alignItems: 'center', justifyContent: 'center' }}>
      <Text>This screen will never sleep!</Text>
    </View>
  );
}
```

### 示例：函数

```jsx Keep Awake functions
import { activateKeepAwake, deactivateKeepAwake } from 'expo-keep-awake';
import React from 'react';
import { Button, View } from 'react-native';

export default class KeepAwakeExample extends React.Component {
  render() {
    return (
      <View style={{ flex: 1, alignItems: 'center', justifyContent: 'center' }}>
        <Button onPress={this._activate} title="Activate" />
        <Button onPress={this._deactivate} title="Deactivate" />
      </View>
    );
  }

  _activate = () => {
    activateKeepAwake();
    alert('Activated!');
  };

  _deactivate = () => {
    deactivateKeepAwake();
    alert('Deactivated!');
  };
}
```

## API

```js
import * as KeepAwake from 'expo-keep-awake';
```

## 常量

### `KeepAwake.ExpoKeepAwakeTag`

支持的平台：Android、iOS、tvOS、Web。

类型：`'ExpoKeepAwakeDefaultTag'`

默认标签，在保持唤醒的调用中未指定标签时使用。

## Hook

### `useKeepAwake(tag, options)`

支持的平台：Android、iOS、tvOS、Web。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `tag`（可选） | `string` | 用于锁定阻止屏幕休眠的标签。未提供时，使用归拥有组件唯一的 ID。 |
| `options`（可选） | [KeepAwakeOptions](./keep-awake.md#keepawakeoptions) | 保持唤醒 hook 的额外选项。 |

  

一个 React hook，在拥有它的组件挂载期间保持屏幕唤醒。可选提供的 `tag` 参数用于激活和停用保持唤醒功能。如果未指定，则使用归拥有组件唯一的 ID。关于 `tag` 参数的更多说明，见下文 `activateKeepAwakeAsync` 的文档。

返回：`void`

## 方法

> **已废弃：** 请改用 `activateKeepAwakeAsync`。

### `KeepAwake.activateKeepAwake(tag)`

支持的平台：Android、iOS、tvOS、Web。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `tag`（可选） | `string` | 用于锁定阻止屏幕休眠的标签。未提供时使用默认标签。默认值：`ExpoKeepAwakeTag` |

  

阻止屏幕休眠，直到用相同的 `tag` 值调用 `deactivateKeepAwake`。

如果指定了 `tag` 参数，屏幕将不会休眠，直到你用以相同 `tag` 参数调用 `deactivateKeepAwake`。当使用多个 `tag` 进行激活时，你必须逐个停用它们，才能重新启用屏幕休眠。如果未指定 tag，则使用默认 `tag`。

Web 支持[有限](https://caniuse.com/wake-lock)。

返回：`Promise<void>`

### `KeepAwake.activateKeepAwakeAsync(tag)`

支持的平台：Android、iOS、tvOS、Web。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `tag`（可选） | `string` | 用于锁定阻止屏幕休眠的标签。未提供时使用默认标签。默认值：`ExpoKeepAwakeTag` |

  

阻止屏幕休眠，直到用相同的 `tag` 值调用 `deactivateKeepAwake`。

如果指定了 `tag` 参数，屏幕将不会休眠，直到你用以相同 `tag` 参数调用 `deactivateKeepAwake`。当使用多个 `tag` 进行激活时，你必须逐个停用它们，才能重新启用屏幕休眠。如果未指定 tag，则使用默认 `tag`。

Web 支持[有限](https://caniuse.com/wake-lock)。

返回：`Promise<void>`

### `KeepAwake.deactivateKeepAwake(tag)`

支持的平台：Android、iOS、tvOS、Web。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `tag`（可选） | `string` | 用于释放阻止屏幕休眠锁定的标签。未提供时使用默认标签。默认值：`ExpoKeepAwakeTag` |

  

释放与给定 `tag` 值关联的阻止屏幕休眠锁定。如果未指定 `tag`，则默认为 `activateKeepAwake` 所使用的同一个默认标签。

返回：`Promise<void>`

### `KeepAwake.isAvailableAsync()`

支持的平台：Android、iOS、tvOS、Web。

返回：`Promise<boolean>`

在除[不支持的 web 浏览器](https://caniuse.com/wake-lock)之外的所有平台上都为 `true`。

## 事件订阅

### `KeepAwake.addListener(tagOrListener, listener)`

支持的平台：Web。

| 参数 | 类型 |
| --- | --- |
| `tagOrListener` | string \| [KeepAwakeListener](./keep-awake.md#keepawakelistenerevent) |
| `listener`（可选） | [KeepAwakeListener](./keep-awake.md#keepawakelistenerevent) |

  

观察保持唤醒计时器的变化。在 web 上，当离开活动窗口或标签页时该值会变化。在原生平台上不做任何事。

返回：`EventSubscription`

示例

```ts
KeepAwake.addListener(({ state }) => {
  // ...
});
```

## 类型

### `KeepAwakeEvent`

支持的平台：Android、iOS、tvOS、Web。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| state | [KeepAwakeEventState](./keep-awake.md#keepawakeeventstate) | 保持唤醒状态。 |

### `KeepAwakeListener(event)`

支持的平台：Web。

| 参数 | 类型 |
| --- | --- |
| `event` | [KeepAwakeEvent](./keep-awake.md#keepawakeevent) |

返回：

`void`

### `KeepAwakeOptions`

支持的平台：Android、iOS、tvOS、Web。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| listener(optional) | [KeepAwakeListener](./keep-awake.md#keepawakelistenerevent) | 支持的平台：Web。保持唤醒状态变化时调用的回调。 |
| suppressDeactivateWarnings(optional) | `boolean` | 当原始 Activity 已销毁或停用时，该调用会在 Android 上抛出未处理的 Promise rejection。把该值设为 `true` 可抑制这个未捕获的异常。 |

## 枚举

### `KeepAwakeEventState`

支持的平台：Android、iOS、tvOS、Web。

#### `RELEASE`

`KeepAwakeEventState.RELEASE = "release"`
