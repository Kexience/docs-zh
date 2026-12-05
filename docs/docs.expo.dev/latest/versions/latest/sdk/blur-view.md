---
source_url: https://docs.expo.dev/versions/latest/sdk/blur-view
source_hash: sha256:855b364071f1065df553cb0fb9a08ccf3c4b1805d989a64f2ca55d429ea22b77
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo BlurView

一个能模糊其视图下方所有内容的 React 组件。

Android、iOS、tvOS、Web，已包含在 Expo Go 中

推荐版本：~58.0.6

一个能模糊其视图下方所有内容的 React 组件。常见用途是导航栏、标签栏和模态框。

> 在 SDK 55 及更高版本中，`expo-blur` 在 Android 上已稳定，但需要做少量代码改动 `BlurView` 才能工作。详见 [Android 支持](./blur-view.md#android-support)一节。

## 已知问题

如果在动态内容（例如用 `FlatList` 渲染的内容）之前渲染 `BlurView`，模糊效果不会更新。要解决此问题，请确保在动态内容组件之后渲染 `BlurView`。例如：

```jsx
<View>
  <FlatList />
  <BlurView />
</View>
```

## 安装

```sh
# npm
npx expo install expo-blur

# yarn
yarn expo install expo-blur

# pnpm
pnpm expo install expo-blur

# bun
bun expo install expo-blur
```

如果你要在[现有 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 用法

#### 仅在 iOS 和 web 上可用的基础 BlurView 用法

这是创建 `BlurView` 的传统方式，只会在 iOS 上产生模糊效果。在 Android 上，这样做的结果是一个带半透明背景的视图。

```jsx Basic iOS-only BlurView usage
import { Text, StyleSheet, View } from 'react-native';
import { BlurView } from 'expo-blur';

export default function App() {
  const text = 'Hello, my container is blurring contents underneath!';
  return (
    <View style={styles.container}>
      <View style={styles.background}>
        {[...Array(20).keys()].map(i => (
          <View
            key={`box-${i}`}
            style={[styles.box, i % 2 === 1 ? styles.boxOdd : styles.boxEven]}
          />
        ))}
      </View>
      <BlurView intensity={100} style={styles.blurContainer}>
        <Text style={styles.text}>{text}</Text>
      </BlurView>
      <BlurView intensity={80} tint="light" style={styles.blurContainer}>
        <Text style={styles.text}>{text}</Text>
      </BlurView>
      <BlurView intensity={90} tint="dark" style={styles.blurContainer}>
        <Text style={[styles.text, { color: '#fff' }]}>{text}</Text>
      </BlurView>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
  },
  blurContainer: {
    flex: 1,
    padding: 20,
    margin: 16,
    textAlign: 'center',
    justifyContent: 'center',
    overflow: 'hidden',
    borderRadius: 20,
  },
  background: {
    flex: 1,
    flexWrap: 'wrap',
    ...StyleSheet.absoluteFill,
  },
  box: {
    width: '25%',
    height: '20%',
  },
  boxEven: {
    backgroundColor: 'orangered',
  },
  boxOdd: {
    backgroundColor: 'gold',
  },
  text: {
    fontSize: 24,
    fontWeight: '600',
  },
});
```

#### 支持 Android 的基础 BlurView 用法

要在 Android 上模糊视图的背景，请把要模糊的内容包在 `BlurTargetView` 组件里，并把它的 ref 传给 `BlurView`。

> **注意：** 注意，只要所有 `BlurView` 都位于单个 `BlurTargetView` 的范围内，你就可以把同一个 `BlurTargetView` 用于多个 `BlurView`。这比创建多个 `BlurTargetView` 更高效。

```tsx Basic BlurView usage with Android support
import { BlurView, BlurTargetView } from 'expo-blur';
import { useRef } from 'react';
import { Text, StyleSheet, View } from 'react-native';

export default function App() {
  const targetRef = useRef<View | null>(null);
  const text = 'Hello, my container is blurring contents underneath!';

  return (
    <View style={styles.container}>
      <BlurTargetView ref={targetRef} style={styles.background}>
        {[...Array(20).keys()].map(i => (
          <View
            key={`box-${i}`}
            style={[styles.box, i % 2 === 1 ? styles.boxOdd : styles.boxEven]}
          />
        ))}
      </BlurTargetView>
      <BlurView
        blurTarget={targetRef}
        intensity={100}
        style={styles.blurContainer}
        blurMethod="dimezisBlurView">
        <Text style={styles.text}>{text}</Text>
      </BlurView>
      <BlurView
        blurTarget={targetRef}
        intensity={80}
        tint="light"
        style={styles.blurContainer}
        blurMethod="dimezisBlurView">
        <Text style={styles.text}>{text}</Text>
      </BlurView>
      <BlurView
        blurTarget={targetRef}
        intensity={90}
        tint="dark"
        style={styles.blurContainer}
        blurMethod="dimezisBlurView">
        <Text style={[styles.text, { color: '#fff' }]}>{text}</Text>
      </BlurView>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
  },
  blurContainer: {
    flex: 1,
    padding: 20,
    margin: 16,
    textAlign: 'center',
    justifyContent: 'center',
    overflow: 'hidden',
    borderRadius: 20,
  },
  background: {
    flex: 1,
    flexWrap: 'wrap',
    ...StyleSheet.absoluteFill,
  },
  box: {
    width: '25%',
    height: '20%',
  },
  boxEven: {
    backgroundColor: 'orangered',
  },
  boxOdd: {
    backgroundColor: 'gold',
  },
  text: {
    fontSize: 24,
    fontWeight: '600',
  },
});
```

## Android 支持

模糊特性在 Android 上已稳定。迁移时有几点需要注意：

### API

要在 Android 上模糊视图的背景，请把要模糊的内容包在 `BlurTargetView` 组件里，并把它的 ref 传给 `BlurView`。你可以在[用法](./blur-view.md#basic-blurview-usage-with-android-support)一节看到示例。

### 性能

只有使用 Android SDK 31（Android 12.0）引入的 [RenderNode](https://developer.android.com/reference/android/graphics/RenderNode) Android API，才能高效实现模糊。因此，在较旧版本的 Android 上，`expo-blur` 会使用效率低得多的 [RenderScript](https://developer.android.com/guide/topics/renderscript/compute) API。如果你希望避免旧平台上的性能损耗，可以使用 `dimezisBlurViewSdk31Plus` [BlurMethod](./blur-view.md#blurmethod-1)，它只会在较新版本的 Android 上模糊，在较旧版本上回退到 [`none`](./blur-view.md#blurmethod-1)。

## API

```js
import { BlurView } from 'expo-blur';
```

## 组件

### `BlurView`

支持的平台：Android、iOS、tvOS、Web。

类型：React.[Component](https://react.dev/reference/react/Component)<[BlurViewProps](./blur-view.md#blurviewprops), BlurViewState\>

BlurViewProps

### `blurMethod`

支持的平台：Android。

可选 • 类型：[BlurMethod](./blur-view.md#blurmethod) • 默认值：`'none'`

在 Android 上使用的模糊方法。

### `blurReductionFactor`

支持的平台：Android。

可选 • 类型：`number` • 默认值：`4`

在 Android 上用于除模糊强度的数值。

在 Android 上使用实验性模糊方法时，在不同强度级别下，感知到的模糊强度可能与 iOS 不同。可以用此属性在 Android 上做细致调整，使其更接近 iOS。

### `blurTarget`

支持的平台：Android。

可选 • 类型：[RefObject](https://react.dev/reference/react/useRef)<[View](https://reactnative.dev/docs/view) | null\>

指向 BlurTargetView 的 ref，该 BlurView 会把它作为背景进行模糊。

### `intensity`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`number` • 默认值：`50`

一个从 `1` 到 `100` 的数值，用于控制模糊效果的强度。

你可以用 `react-native-reanimated` 为此属性添加动画。

### `tint`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：[BlurTint](./blur-view.md#blurtint) • 默认值：`'default'`

应用到视图上的色调模式。

> **注意：** 每种色调都会在模糊之上叠加一层半透明颜色。任何取值都不会单独呈现模糊。

#### 继承的属性

-   [ViewProps](https://reactnative.dev/docs/view#props)

### `BlurTargetView`

支持的平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[BlurTargetViewProps](./blur-view.md#blurtargetviewprops)\>

BlurTargetViewProps

### `ref`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：[RefObject](https://react.dev/reference/react/useRef)<[View](https://reactnative.dev/docs/view) | null\>

#### 继承的属性

-   [ViewProps](https://reactnative.dev/docs/view#props)

## 类型

### `BlurMethod`

支持的平台：Android。

字面量类型：`string`

在 Android 上使用的模糊方法。

-   `'none'` - 渲染一个半透明视图，而不是渲染模糊效果。

-   `'dimezisBlurView'` - 使用基于 [BlurView](https://github.com/Dimezis/BlurView) 库的原生模糊视图实现。此方法在 Android SDK 30 及更低版本上可能导致性能下降。

-   `'dimezisBlurViewSdk31Plus'` - 在 Android SDK 31 及更高版本上使用基于 [BlurView](https://github.com/Dimezis/BlurView) 库的原生模糊视图实现，在较旧版本的 Android 上回退到 'none'。这是由于较旧版本 Android 的性能限制，详见[性能](./blur-view.md#performance)一节。

可接受的值为：`'none'` | `'dimezisBlurView'` | `'dimezisBlurViewSdk31Plus'`

### `BlurTint`

支持的平台：Android、iOS、tvOS、Web。

字面量类型：`string`

可接受的值为：`'light'` | `'dark'` | `'default'` | `'extraLight'` | `'regular'` | `'prominent'` | `'systemUltraThinMaterial'` | `'systemThinMaterial'` | `'systemMaterial'` | `'systemThickMaterial'` | `'systemChromeMaterial'` | `'systemUltraThinMaterialLight'` | `'systemThinMaterialLight'` | `'systemMaterialLight'` | `'systemThickMaterialLight'` | `'systemChromeMaterialLight'` | `'systemUltraThinMaterialDark'` | `'systemThinMaterialDark'` | `'systemMaterialDark'` | `'systemThickMaterialDark'` | `'systemChromeMaterialDark'`

## 在 `BlurView` 上使用 `borderRadius`

在 Android 和 iOS 上使用 `BlurView` 时，显式提供的 `borderRadius` 属性不会生效。要解决此问题，可以使用 `overflow: 'hidden'` 样式，因为 `BlurView` 会继承 `<View>` 的属性。示例见[用法](./blur-view.md#usage)。
