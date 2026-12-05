---
source_url: https://docs.expo.dev/versions/latest/sdk/hinge
source_hash: sha256:1fe7f6dc33d00d32d37bfe1d04e5f8a22ca86e7400b4d22687f72980c74a3f6f
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Hinge

一个在 Android 折叠设备和 iPhone Duo 上提供设备铰链角度与状态的库。

Android、iOS

推荐版本：~58.0.2

`expo-hinge` 把可折叠设备（例如 Android 折叠设备或 iPhone Duo）的铰链信息暴露给整个应用。它会报告以度为单位的角度，以及铰链是闭合、部分展开还是完全展开。在 Android 上，角度由铰链角度传感器提供，状态由 Jetpack WindowManager 的 [`FoldingFeature`](https://developer.android.com/reference/androidx/window/layout/FoldingFeature) 提供。在 iOS 上，则由应用窗口上的 [`UIHingeInteraction`](https://developer.apple.com/documentation/uikit/uihingeinteraction) 提供这些值。如果只想在某个 SwiftUI 视图中响应铰链变化，请改用 `@expo/ui` 提供的 [`onHingeChange`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/modifiers.md#onhingechangehandler) 修饰符。

> 在 Android 上，铰链更新需要 Android 11（API 级别 30）或更高版本。在 iOS 上，需要 iOS 27.1 或更高版本，并且是用 Xcode 27.1 或更高版本构建的应用。在更旧的构建与系统上，以及在没有铰链的设备上，铰链为 `null`。铰链状态应用于交互和效果，不要用于布局。

## 在 Android 上的状态

Android 没有可报告铰链已闭合的公开 API，因此在 Android 上状态永远不会是 `closed`。Android 仅在应用窗口跨越折叠处时才报告铰链状态。其他情况下（例如在已闭合设备的外屏上），状态为 `unknown`，但 Android 仍会报告角度。要在 Android 上检测设备已闭合，可检查角度是否接近 `0`。请选择适合你应用的阈值，因为各设备厂商定义的取值范围各不相同。

## 安装

```sh
# npm
npx expo install expo-hinge

# yarn
yarn expo install expo-hinge

# pnpm
pnpm expo install expo-hinge

# bun
bun expo install expo-hinge
```

如果你是在[已有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保先在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 用法

```tsx
import { useHinge } from 'expo-hinge';
import { StyleSheet, Text, View } from 'react-native';

export default function App() {
  const hinge = useHinge();

  return (
    <View style={styles.container}>
      <Text>{hinge ? `${hinge.status} at ${Math.round(hinge.angle)}°` : 'No hinge'}</Text>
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

### 与 Reanimated 一起使用

`expo-hinge/reanimated` 入口以 [Reanimated](https://docs.swmansion.com/react-native-reanimated/) 共享值的形式提供铰链。UI 线程会在每次铰链变化时更新该值，不需要等待 JavaScript 线程。读取它的动画会与铰链保持同步，即使 JavaScript 线程繁忙也不会错位。该入口需要 [`react-native-reanimated`](https://docs.swmansion.com/react-native-reanimated/) 和 [`react-native-worklets`](https://docs.swmansion.com/react-native-worklets/)。

```tsx
import { useAnimatedHinge } from 'expo-hinge/reanimated';
import Animated, { useAnimatedStyle } from 'react-native-reanimated';

export default function Lid() {
  const hinge = useAnimatedHinge();
  const style = useAnimatedStyle(() => ({
    transform: [{ rotate: `${(hinge.get()?.angle ?? 180) - 180}deg` }],
  }));

  return <Animated.View style={[{ width: 120, height: 8, backgroundColor: 'gray' }, style]} />;
}
```

## API

```ts
import * as Hinge from 'expo-hinge';
```

## Hooks

### `useAnimatedHinge()`

支持的平台：Android、iOS。

返回一个带实时铰链状态的 Reanimated 共享值。UI 线程更新它时无需往返 JS 线程，因此读取它的动画在 JS 线程繁忙时也能跟上铰链变化。请从 `expo-hinge/reanimated` 导入，该入口需要 `react-native-reanimated` 和 `react-native-worklets`。

返回：`SharedValue<Hinge | null>`

示例

```tsx
const hinge = useAnimatedHinge();
const style = useAnimatedStyle(() => ({
  transform: [{ rotate: `${hinge.get()?.angle ?? 180}deg` }],
}));
```

### `useHinge()`

支持的平台：Android、iOS。

返回实时铰链状态，并在每次变化时重新渲染。由于原生模块会缓存该值，首次渲染时就已经是当前值。

返回：`Hinge | null`

示例

```tsx
const hinge = useHinge();
return <Text>{hinge ? `${hinge.status} at ${hinge.angle}°` : 'No hinge'}</Text>;
```

## 方法

### `getHinge()`

支持的平台：Android、iOS。

同步返回当前铰链状态；当该 API 不可用、设备没有铰链，或应用窗口不提供铰链更新时，返回 `null`。

返回：`Hinge | null`

示例

```ts
Hinge.getHinge();
// { angle: 120, status: 'partiallyOpen' }
```

### `isAvailable()`

支持的平台：Android、iOS。

返回当前构建与操作系统能否报告铰链：Android 11（API 级别 30）或更高版本，或 iOS 27.1 或更高版本且使用 iOS 27.1 SDK 构建。这并不意味着设备有铰链，后者要看 [`getHinge()`](./hinge.md#gethinge) 是否返回非 `null` 值。在 web 上始终为 `false`。

返回：`boolean`

## 事件订阅

### `addHingeListener(listener)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `listener` | (event: [HingeChangeEvent](./hinge.md#hingechangeevent)) => void | 一个会被调用并收到 [`HingeChangeEvent`](./hinge.md#hingechangeevent) 的回调。 |

  

订阅铰链变化。每次角度或状态变化时都会调用该监听器；当窗口不再提供铰链更新时，会以 `null` 铰链调用。铰链状态应用于交互和效果，不要用于布局。

返回：`EventSubscription`

一个 `EventSubscription`，调用其 `remove()` 可取消订阅该监听器。

### `addHingeWorkletListener(worklet)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `worklet` | (event: [HingeChangeEvent](./hinge.md#hingechangeevent)) => void | 一个会被调用并收到 [`HingeChangeEvent`](./hinge.md#hingechangeevent) 的 worklet。 |

  

把一个 worklet 订阅到铰链变化。该 worklet 在 UI 线程上运行，与原生变化同步，永不等待 JS 线程。与 [`addHingeListener`](./hinge.md#addhingelistenerlistener) 不同，它在订阅之后还会立即以当前铰链运行一次。当 `worklet` 不是 worklet 时会抛出错误。请从 `expo-hinge/reanimated` 导入，该入口需要 `react-native-reanimated` 和 `react-native-worklets`。

返回：`EventSubscription`

一个 `EventSubscription`，调用其 `remove()` 可取消订阅该 worklet。

## 类型

### `ExpoHingeModuleEvents`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| hingeChange | (event: [HingeChangeEvent](./hinge.md#hingechangeevent)) => void | - |

### `Hinge`

支持的平台：Android、iOS。

设备铰链的状态。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| angle | `number` | 铰链当前的角度（度），其中 `0` 表示闭合，`180` 表示平展。角度更新的频率与粒度由系统策略决定，因此不要依赖特定的更新频率或精度。如果你只需要知道铰链是闭合、部分展开还是完全展开，优先使用 `status`，但在 Android 上例外，因为那里的 `status` 永远不会是 `closed`。在 Android 上，角度由铰链角度传感器提供。 |
| status | [HingeStatus](./hinge.md#hingestatus) | 铰链当前的状态，由系统根据角度与设备方向判定。 |

### `HingeChangeEvent`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| hinge | [Hinge](./hinge.md#hinge) \| null | 当前铰链；当设备没有铰链、应用窗口不提供铰链更新，或在 Android 上设备没有铰链角度传感器时，为 `null`。 |

### `HingeStatus`

支持的平台：Android、iOS。

字面量类型：`string`

设备铰链的状态，在 Android 上由 Jetpack WindowManager 的 `FoldingFeature` 状态报告，在 iOS 上由 UIKit 的 `UIHinge.Status` 报告。Android 没有用于表示铰链闭合的公开 API，因此永远不会报告 `closed`。当应用窗口未跨越折叠处时（例如已闭合设备的外屏上），它报告 `unknown`。要在 Android 上检测设备已闭合，可用适合你应用的阈值检查 `angle` 是否接近 `0`。

可接受的值为：`'closed'` | `'partiallyOpen'` | `'fullyOpen'` | `'unknown'`
