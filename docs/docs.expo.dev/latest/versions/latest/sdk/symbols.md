---
source_url: https://docs.expo.dev/versions/latest/sdk/symbols
source_hash: sha256:11e2476d5585d23dbfd6822a09ac9ee164a1f6a14737e3e897ba3111b5286b2a
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Symbols

一个提供原生符号库访问能力的库。

Android、iOS、tvOS、Web，已包含在 Expo Go 中

推荐版本：~58.0.5

`expo-symbols` 提供跨平台的原生符号库访问能力。在 iOS 和 tvOS 上使用 [SF Symbols](https://developer.apple.com/sf-symbols/)。在 Android 和 web 上使用 [Material Symbols](https://fonts.google.com/icons)。

图片：在 iOS 设备上显示的 Expo Symbols 中的一组符号。

## 安装

```sh
# npm
npx expo install expo-symbols

# yarn
yarn expo install expo-symbols

# pnpm
pnpm expo install expo-symbols

# bun
bun expo install expo-symbols
```

如果你是在[已有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保先在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 用法

### 跨平台符号

传入一个带各平台符号名称的对象，即可在所有平台上渲染符号。可在 [Apple SF Symbols 应用](https://developer.apple.com/sf-symbols/)中浏览可用的 iOS 符号，在 [Google Material Symbols](https://fonts.google.com/icons) 中浏览 Android/web 符号。

```jsx App.js
import { SymbolView } from 'expo-symbols';
import { StyleSheet, View } from 'react-native';

export default function App() {
  return (
    <View style={styles.container}>
      <SymbolView
        name={{ ios: 'info.circle', android: 'info', web: 'info' }}
        tintColor="#007AFF"
        size={35}
      />
      <SymbolView
        name={{
          ios: 'pencil.tip.crop.circle.badge.plus',
          android: 'home_and_garden',
          web: 'home_and_garden',
        }}
        style={styles.symbol}
      />
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#fff',
    alignItems: 'center',
    justifyContent: 'center',
  },
  symbol: {
    width: 35,
    height: 35,
    margin: 5,
  },
});
```

如果你只传入一个字符串，它会被当作 SF Symbol 名称，仅在 iOS 上渲染。在 Android 和 web 上不会渲染任何内容，除非你提供 `fallback`：

```jsx
{
  /* iOS-only: pass an SF Symbol name directly */
}
<SymbolView name="airpods.chargingcase" style={styles.symbol} type="hierarchical" />;

{
  /* Use fallback for platforms where the symbol is not defined */
}
<SymbolView name={{}} fallback={<Text>?</Text>} />;
```

### 字重

在 iOS 上直接传入字重字符串。在 Android 上，从 `expo-symbols/androidWeights` 导入字重对象：

```jsx
import bold from 'expo-symbols/androidWeights/bold';

<SymbolView
  name={{ ios: 'star.fill', android: 'star', web: 'star' }}
  weight={{ ios: 'bold', android: bold }}
  tintColor="gold"
  size={35}
/>;
```

可用的字重导入项：`bold`、`semiBold`、`medium`、`regular`、`light`、`extraLight`、`thin`。

## API

```js
import { SymbolView } from 'expo-symbols';
```

## 组件

### `SymbolView`

支持的平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[SymbolViewProps](./symbols.md#symbolviewprops)\>

SymbolViewProps

### `animationSpec`

支持的平台：iOS。

可选 • 类型：[AnimationSpec](./symbols.md#animationspec)

要应用到该符号的动画配置。

### `colors`

支持的平台：iOS。

可选 • 字面量类型：`union`

当 [`SymbolType`](./symbols.md#symboltype) 为 `palette` 时使用的颜色数组。

可接受的值为：[ColorValue](https://reactnative.dev/docs/colors) | [ColorValue[]](https://reactnative.dev/docs/colors)

### `fallback`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`React.ReactNode`

当给定平台的符号未定义时渲染的备用内容。

### `name`

支持的平台：Android、iOS、tvOS、Web。

字面量类型：`union`

符号的名称。iOS 符号可在 [Apple SF Symbols 应用](https://developer.apple.com/sf-symbols/)中查看。

可接受的值为：[SFSymbol](https://github.com/nandorojo/sf-symbols-typescript) | { android: AndroidSymbol, ios: [SFSymbol](https://github.com/nandorojo/sf-symbols-typescript), web: AndroidSymbol }

### `resizeMode`

支持的平台：iOS。

可选 • 类型：[ContentMode](./symbols.md#contentmode) • 默认：`'scaleAspectFit'`

决定图片如何调整尺寸以适配其容器。

### `scale`

支持的平台：iOS。

可选 • 类型：[SymbolScale](./symbols.md#symbolscale) • 默认：`'unspecified'`

要渲染的符号的缩放比例。

### `size`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`number` • 默认：`24`

符号的大小。

### `tintColor`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：[ColorValue](https://reactnative.dev/docs/colors)

要应用到该符号的着色颜色。

### `type`

支持的平台：iOS。

可选 • 类型：[SymbolType](./symbols.md#symboltype) • 默认：`'monochrome'`

决定要使用的符号变体。

### `weight`

支持的平台：Android、iOS、tvOS、Web。

可选 • 字面量类型：`union` • 默认：`'unspecified'`

要渲染的符号的字重。在 Android 和 web 上从 `expo-symbols/androidWeights/{weight}` 导入。

可接受的值为：[SymbolWeight](./symbols.md#symbolweight) | { android: AndroidSymbolWeight, ios: [SymbolWeight](./symbols.md#symbolweight) }

#### 继承的 props

-   [ViewProps](https://reactnative.dev/docs/view#props)

## 方法

### `Symbol.unstable_getMaterialSymbolSourceAsync(symbol, size, color)`

支持的平台：Android。

| 参数 | 类型 |
| --- | --- |
| `symbol` | `See description for available values.` |
| `size` | `number` |
| `color` | `string` |

  

把一个 Material Symbol 渲染为图片源。适用于需要 `ImageSourcePropType` 而非组件的 API，例如标签栏图标。

返回：`Promise<ImageSourcePropType | null>`

## 类型

### `AnimationEffect`

支持的平台：Android、iOS、tvOS、Web。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| direction(optional) | `'up' \| 'down'` | 动画的方向。 |
| type | [AnimationType](./symbols.md#animationtype) | 要应用到该符号的动画类型。 |
| wholeSymbol(optional) | `boolean` | 是整个符号做动画，还是仅单个图层做动画。默认：`false` |

### `AnimationSpec`

支持的平台：Android、iOS、tvOS、Web。

要应用到该符号的动画配置。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| effect(optional) | [AnimationEffect](./symbols.md#animationeffect) | 要应用到该符号的效果。 |
| repeatCount(optional) | `number` | 动画应重复的次数。 |
| repeating(optional) | `boolean` | 动画是否应重复。 |
| speed(optional) | `number` | 动画的持续时间，单位为秒。 |
| variableAnimationSpec(optional) | [VariableAnimationSpec](./symbols.md#variableanimationspec) | 一个对象，指定符号的各图层应如何做动画。 |

### `AnimationType`

支持的平台：Android、iOS、tvOS、Web。

字面量类型：`string`

要应用到该符号的动画类型。

可接受的值为：`'bounce'` | `'pulse'` | `'scale'`

### `ContentMode`

支持的平台：Android、iOS、tvOS、Web。

字面量类型：`string`

决定图片如何调整尺寸以适配其容器。

可接受的值为：`'scaleToFill'` | `'scaleAspectFit'` | `'scaleAspectFill'` | `'redraw'` | `'center'` | `'top'` | `'bottom'` | `'left'` | `'right'` | `'topLeft'` | `'topRight'` | `'bottomLeft'` | `'bottomRight'`

### `SymbolScale`

支持的平台：Android、iOS、tvOS、Web。

字面量类型：`string`

要渲染的符号的缩放比例。

可接受的值为：`'default'` | `'unspecified'` | `'small'` | `'medium'` | `'large'`

### `SymbolType`

支持的平台：Android、iOS、tvOS、Web。

字面量类型：`string`

决定要使用的符号变体。

-   `'monochrome'` - 创建一种颜色配置，指定该符号图片使用其单色变体。
    
-   `'hierarchical'` - 创建一种颜色配置，其配色方案源自单一颜色。
    
-   `'palette'` - 创建一种颜色配置，其配色方案来自包含多种颜色的调色板。
    
-   `'multicolor'` - 创建一种颜色配置，指定该符号图片使用其多色变体（如果存在）。
    

可接受的值为：`'monochrome'` | `'hierarchical'` | `'palette'` | `'multicolor'`

### `SymbolWeight`

支持的平台：Android、iOS、tvOS、Web。

字面量类型：`string`

要渲染的符号的字重。

可接受的值为：`'unspecified'` | `'ultraLight'` | `'thin'` | `'light'` | `'regular'` | `'medium'` | `'semibold'` | `'bold'` | `'heavy'` | `'black'`

### `VariableAnimationSpec`

支持的平台：Android、iOS、tvOS、Web。

可变颜色动画通过改变符号各图层的不透明度来吸引对符号的注意。你可以选择以累积方式或迭代方式把该效果应用到图层上。对于累积动画，每个图层的不透明度会一直保持改变状态，直到动画周期结束。对于迭代动画，每个图层的不透明度会短暂改变，然后恢复原状。这些效果会叠加，每个设为 `true` 的值都会额外增加一种效果。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| cumulative(optional) | `boolean` | 该效果会依次启用各个可变图层，且图层会一直保持启用状态直到动画周期结束。该效果会取消迭代变体。 |
| dimInactiveLayers(optional) | `boolean` | 一种使符号的非活动图层变暗的效果。该效果以降低但非零的不透明度绘制非活动图层。 |
| hideInactiveLayers(optional) | `boolean` | 一种隐藏符号非活动图层的效果。该效果会完全隐藏非活动图层，而不是以降低但非零的不透明度绘制它们。 |
| iterative(optional) | `boolean` | 一种依次短暂启用符号各图层的效果。 |
| nonReversing(optional) | `boolean` | 一种每次重复时不反向的效果。 |
| reversing(optional) | `boolean` | 一种每次重复时反向的效果。 |
