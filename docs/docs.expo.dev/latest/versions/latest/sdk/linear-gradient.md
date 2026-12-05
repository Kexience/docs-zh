---
source_url: https://docs.expo.dev/versions/latest/sdk/linear-gradient
source_hash: sha256:5996292204e9786f4ac90ede376e8db59a903f2bf57864156aa9b11f9244a853
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo LinearGradient

一个渲染渐变视图的通用 React 组件。

Android、iOS、tvOS、Web，已包含在 Expo Go 中

推荐版本：~58.0.4

`expo-linear-gradient` 提供一个原生 React 视图，可按线性方向在多种颜色之间过渡。

> React Native 也在 `View` 组件（Android、iOS 和 web）上提供了 [`backgroundImage`](https://reactnative.dev/docs/view-style-props#backgroundimage) 样式属性，它支持 [`linear-gradient()`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/linear-gradient) 和 [`radial-gradient()`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/radial-gradient) 等 CSS 渐变语法。这可以作为一种不引入额外依赖就能实现渐变背景的替代方案。

## 安装

```sh
# npm
npx expo install expo-linear-gradient

# yarn
yarn expo install expo-linear-gradient

# pnpm
pnpm expo install expo-linear-gradient

# bun
bun expo install expo-linear-gradient
```

如果你要在[现有 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 用法

```tsx Linear Gradient
import { StyleSheet, Text, View } from 'react-native';
import { LinearGradient } from 'expo-linear-gradient';

export default function App() {
  return (
    <View style={styles.container}>
      <LinearGradient
        // Background Linear Gradient
        colors={['rgba(0,0,0,0.8)', 'transparent']}
        style={styles.background}
      />
      <LinearGradient
        // Button Linear Gradient
        colors={['#4c669f', '#3b5998', '#192f6a']}
        style={styles.button}>
        <Text style={styles.text}>Sign in with Facebook</Text>
      </LinearGradient>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    alignItems: 'center',
    justifyContent: 'center',
    backgroundColor: 'orange',
  },
  background: {
    position: 'absolute',
    left: 0,
    right: 0,
    top: 0,
    height: 300,
  },
  button: {
    padding: 15,
    alignItems: 'center',
    borderRadius: 5,
  },
  text: {
    backgroundColor: 'transparent',
    fontSize: 15,
    color: '#fff',
  },
});
```

## API

```js
import { LinearGradient } from 'expo-linear-gradient';
```

## 组件

### `LinearGradient`

支持的平台：Android、iOS、tvOS、Web。

类型：React.[Component](https://react.dev/reference/react/Component)<[LinearGradientProps](./linear-gradient.md#lineargradientprops)\>

渲染一个原生视图，可按线性方向在多种颜色之间过渡。

LinearGradientProps

### `colors`

支持的平台：Android、iOS、tvOS、Web。

类型：readonly \[[ColorValue](https://reactnative.dev/docs/colors), [ColorValue](https://reactnative.dev/docs/colors), ...[ColorValue[]](https://reactnative.dev/docs/colors)\]

一个只读颜色数组，表示渐变中的各色标位置。至少需要两种颜色（单色背景请使用 `View` 组件上的 `style.backgroundColor` 属性）。

要让 TypeScript 知道所提供的数组含 2 个或更多值，应“内联”提供，或将其类型标注为 `as const`。

### `dither`

支持的平台：Android。

可选 • 类型：`boolean` • 默认值：`true`

启用或禁用绘制抖动。抖动可以减轻渐变中的色带问题。设为 `false` 可能提升渐变渲染性能。

### `end`

支持的平台：Android、iOS、tvOS、Web。

可选 • 字面量类型：`union`

例如 `{ x: 0.1, y: 0.2 }` 表示渐变将从左侧 `10%`、距底部 `20%` 的位置结束。

**在 web 上**，这只会改变渐变的角度，因为 CSS 渐变不支持改变结束位置。

可接受的值为：[LinearGradientPoint](./linear-gradient.md#lineargradientpoint) | `null`

### `locations`

支持的平台：Android、iOS、tvOS、Web。

可选 • 字面量类型：`union` • 默认值：`[]`

一个只读数组，包含从 `0` 到 `1`（含两端）的 `number`，长度与 `colors` 属性相同。每个数值表示一个色标位置，即对应颜色应处的位置。如果未指定，各颜色会在整个渐变中均匀分布。

例如 `[0.5, 0.8]` 会渲染出：

-   从渐变视图起点到 50%（中点）为纯色的第一种颜色；

-   从 50% 处到 80% 处，由第一种颜色到第二种颜色的渐变；

-   从 80% 处到渐变视图末尾为纯色的第二种颜色。

> 色标位置必须从小到大递增。

可接受的值为：`readonly [number, number, ...number[]]` | `null`

### `start`

支持的平台：Android、iOS、tvOS、Web。

可选 • 字面量类型：`union`

例如 `{ x: 0.1, y: 0.2 }` 表示渐变将从左侧 `10%`、距顶部 `20%` 的位置开始。

**在 web 上**，这只会改变渐变的角度，因为 CSS 渐变不支持改变起始位置。

可接受的值为：[LinearGradientPoint](./linear-gradient.md#lineargradientpoint) | `null`

#### 继承的属性

-   [ViewProps](https://reactnative.dev/docs/view#props)

## 类型

### `LinearGradientPoint`

支持的平台：Android、iOS、tvOS、Web。

一个对象 `{ x: number; y: number }` 或数组 `[x, y]`，表示渐变开始或结束的位置，以渐变整体尺寸的比例表示，范围为 `0` 到 `1`（含两端）。

类型：[NativeLinearGradientPoint](./linear-gradient.md#nativelineargradientpoint)，或形如下表的 `object`：

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| x | `number` | 一个从 `0` 到 `1` 的数值，表示渐变变换的位置。 |
| y | `number` | 一个从 `0` 到 `1` 的数值，表示渐变变换的位置。 |

### `NativeLinearGradientPoint`

支持的平台：Android、iOS、tvOS、Web。

一个元组 `[x, y]`，表示渐变开始或结束的位置，以渐变整体尺寸的比例表示，范围为 `0` 到 `1`（含两端）。

元组：`[x: number, y: number]`
