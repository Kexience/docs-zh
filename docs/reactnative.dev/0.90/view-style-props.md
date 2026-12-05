---
source_url: https://reactnative.dev/docs/view-style-props
source_hash: sha256:6ddad50673e426cf4e1f1575f05effbf9a2f413ba978bcda771a55ce77a689db
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# View 样式属性

### 示例

```tsx
import {View, StyleSheet} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const App = () => (
  <SafeAreaProvider>
    <SafeAreaView style={styles.container}>
      <View style={styles.top} />
      <View style={styles.middle} />
      <View style={styles.bottom} />
    </SafeAreaView>
  </SafeAreaProvider>
);

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'space-between',
    padding: 20,
    margin: 10,
  },
  top: {
    flex: 0.3,
    backgroundColor: 'grey',
    borderWidth: 5,
    borderTopLeftRadius: 20,
    borderTopRightRadius: 20,
  },
  middle: {
    flex: 0.3,
    backgroundColor: 'beige',
    borderWidth: 5,
  },
  bottom: {
    flex: 0.3,
    backgroundColor: 'pink',
    borderWidth: 5,
    borderBottomLeftRadius: 20,
    borderBottomRightRadius: 20,
  },
});

export default App;
```

# 参考

## Props

### `backfaceVisibility`

| 类型                          |
| ----------------------------- |
| enum(`'visible'`, `'hidden'`) |

### `backgroundColor`

| 类型               |
| ------------------ |
| [color](./colors.md) |

### `backgroundImage`

`backgroundImage` 能够使用类似 Web 的语法绘制 [`linear-gradient()`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/linear-gradient) 和 [`radial-gradient()`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/radial-gradient)。

```tsx
// Simple usage:
<View style={{ backgroundImage: 'linear-gradient(45deg, blue, red)' }} />

<View style={{ backgroundImage: 'radial-gradient(ellipse farthest-corner at 30% 40%, red, blue)' }} />

// Also with PlatformColor:
<View
style={{
  backgroundImage: [
    {
      type: 'linear-gradient',
      direction: 'to bottom',
      colorStops: [
        {
          color: Platform.select({
            ios: PlatformColor('systemTealColor'),
            android: PlatformColor('@android:color/holo_purple'),
            default: 'blue',
          }),
          positions: ['0%'],
        },
        {color: 'green', positions: ['100%']},
      ],
    },
  ],
}}
/>
```

更复杂的用法示例可以在 RNTester 应用中找到（支持 `PlatformColor`）：

- <a href={`https://github.com/react/react-native/blob/${getCoreBranchNameForCurrentVersion()}/packages/rn-tester/js/examples/LinearGradient/LinearGradientExample.js`}>LinearGradientExample.js
- <a href={`https://github.com/react/react-native/blob/${getCoreBranchNameForCurrentVersion()}/packages/rn-tester/js/examples/RadialGradient/RadialGradientExample.js`}>RadialGradientExample.js

| 类型                                                                                                                                                                                               |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| string, array of objects: `{type: 'linear-gradient', direction: string, colorStops: object[] }`, `{type: 'radial-gradient', shape: string, position: object, size: string, colorStops: object[] }` |

### `backgroundPosition`

控制背景渐变在视图内的放置位置。当设置了 `backgroundImage`，而你希望偏移或居中它而不是填满整个区域时，这很有用。

```tsx
<View
  style={{
    backgroundImage: 'radial-gradient(circle, #ff6b6b, #4ecdc4)',
    backgroundPosition: 'center',
    backgroundRepeat: 'no-repeat',
    backgroundSize: '50px 50px',
  }}
/>
```

| 类型                                                                                    |
| --------------------------------------------------------------------------------------- |
| string \| array of objects `{top: string, left: string, right: string, bottom: string}` |

### `backgroundRepeat`

控制背景渐变是否重复以及如何重复。它与 `backgroundImage` 配合，在整个视图上平铺渐变。

```tsx
<View
  style={{
    backgroundImage: 'linear-gradient(45deg, #ff6b6b, #4ecdc4)',
    backgroundRepeat: 'repeat',
    backgroundSize: '20px 20px',
  }}
/>
```

| 类型                                                                                               |
| -------------------------------------------------------------------------------------------------- |
| enum(`'repeat'`, `'space'`, `'round'`, `'no-repeat'`) \| array of objects `{x: string, y: string}` |

### `backgroundSize`

控制背景渐变的尺寸。当设置了 `backgroundImage` 且渐变默认不应填满整个视图时，这最有用。

```tsx
<View
  style={{
    backgroundImage: 'linear-gradient(90deg, #a8edea, #fed6e3)',
    backgroundRepeat: 'no-repeat',
    backgroundSize: '100px 100px',
  }}
/>
```

| 类型                                                |
| --------------------------------------------------- |
| string \| array of objects `{x: number, y: number}` |

### `borderBottomColor`

| 类型               |
| ------------------ |
| [color](./colors.md) |

### `borderBlockColor`

| 类型               |
| ------------------ |
| [color](./colors.md) |

### `borderBlockEndColor`

| 类型               |
| ------------------ |
| [color](./colors.md) |

### `borderBlockStartColor`

| 类型               |
| ------------------ |
| [color](./colors.md) |

### `borderBottomEndRadius`

| 类型                              |
| --------------------------------- |
| number, string (percentage value) |

### `borderBottomLeftRadius`

| 类型                              |
| --------------------------------- |
| number, string (percentage value) |

### `borderBottomRightRadius`

| 类型                              |
| --------------------------------- |
| number, string (percentage value) |

### `borderBottomStartRadius`

| 类型                              |
| --------------------------------- |
| number, string (percentage value) |

### `borderStartEndRadius`

| 类型                              |
| --------------------------------- |
| number, string (percentage value) |

### `borderStartStartRadius`

| 类型                              |
| --------------------------------- |
| number, string (percentage value) |

### `borderEndEndRadius`

| 类型                              |
| --------------------------------- |
| number, string (percentage value) |

### `borderEndStartRadius`

| 类型                              |
| --------------------------------- |
| number, string (percentage value) |

### `borderBottomWidth`

| 类型   |
| ------ |
| number |

### `borderColor`

| 类型               |
| ------------------ |
| [color](./colors.md) |

### `borderCurve` （iOS）

在 iOS 13+ 上，可以更改边框的圆角曲线。

| 类型                               |
| ---------------------------------- |
| enum(`'circular'`, `'continuous'`) |

### `borderEndColor`

| 类型               |
| ------------------ |
| [color](./colors.md) |

### `borderLeftColor`

| 类型               |
| ------------------ |
| [color](./colors.md) |

### `borderLeftWidth`

| 类型   |
| ------ |
| number |

### `borderRadius`

如果圆角边框不可见，可以尝试同时应用 `overflow: 'hidden'`。

| 类型                              |
| --------------------------------- |
| number, string (percentage value) |

### `borderRightColor`

| 类型               |
| ------------------ |
| [color](./colors.md) |

### `borderRightWidth`

| 类型   |
| ------ |
| number |

### `borderStartColor`

| 类型               |
| ------------------ |
| [color](./colors.md) |

### `borderStyle`

| 类型                                    |
| --------------------------------------- |
| enum(`'solid'`, `'dotted'`, `'dashed'`) |

### `borderTopColor`

| 类型               |
| ------------------ |
| [color](./colors.md) |

### `borderTopEndRadius`

| 类型                              |
| --------------------------------- |
| number, string (percentage value) |

### `borderTopLeftRadius`

| 类型                              |
| --------------------------------- |
| number, string (percentage value) |

### `borderTopRightRadius`

| 类型                              |
| --------------------------------- |
| number, string (percentage value) |

### `borderTopStartRadius`

| 类型                              |
| --------------------------------- |
| number, string (percentage value) |

### `borderTopWidth`

| 类型                              |
| --------------------------------- |
| number, string (percentage value) |

### `borderWidth`

| 类型   |
| ------ |
| number |

### `boxShadow`

:::note
`boxShadow` 仅在[新架构](architecture/landing-page.md)上可用。外阴影仅在 **Android 9+** 上支持。内阴影仅在 **Android 10+** 上支持。
:::

为元素添加阴影效果，可以控制阴影的位置、颜色、尺寸和模糊程度。该阴影会出现在元素边框盒的外部或内部，具体取决于阴影是否为_内阴影_。这是与 [Web 上同名样式属性](https://developer.mozilla.org/en-US/docs/Web/CSS/box-shadow)规范一致的实现。阅读 [BoxShadowValue](./boxshadowvalue.md) 文档了解所有可用参数的更多信息。

这些阴影可以组合在一起，因此单个 `boxShadow` 可以由多个不同的阴影构成。

`boxShadow` 接受一个仿照[Web 语法](https://developer.mozilla.org/en-US/docs/Web/CSS/box-shadow#syntax)的字符串，或者一个 [BoxShadowValue](./boxshadowvalue.md) 对象数组。

| 类型                                      |
| ----------------------------------------- |
| array of BoxShadowValue objects \| string |

### `cursor` （iOS）

在 iOS 17+ 上，设为 `pointer` 允许当指针（例如 iOS 上的触控板或手写笔，或 visionOS 上用户的视线）位于视图上时产生悬停效果。

| 类型                        |
| --------------------------- |
| enum(`'auto'`, `'pointer'`) |

### `elevation` （Android）

使用 Android 底层的 [elevation API](https://developer.android.com/develop/ui/views/theming/shadows-clipping#Elevation)设置视图的高度（elevation）。这会给项目添加投影，并影响重叠视图的 z 轴顺序。仅在 Android 5.0+ 上支持，在更早的版本上无效。

| 类型   |
| ------ |
| number |

### `filter`

:::note
`filter` 仅在[新架构](architecture/landing-page.md)上可用
:::

为 `View` 添加图形滤镜。此滤镜由任意数量的_滤镜函数_组成，每个函数代表对 `View` 图形组合的某种原子改动。有效的滤镜函数完整列表定义如下。`filter` 将应用于 `View` 的后代以及 `View` 本身。`filter` 隐含 `overflow: hidden`，因此后代将被裁剪以适配 `View` 的边界。

以下滤镜函数在所有平台上都可用：

- `brightness`：改变 `View` 的亮度。接受非负数字或百分比。
- `opacity`：改变 `View` 的不透明度（alpha）。接受非负数字或百分比。

:::note
由于性能和规范一致性方面的问题，这是 iOS 上唯一可用的两个滤镜函数。有计划探索使用 SwiftUI 而非 UIKit 来实现的一些潜在变通方案。
:::

Android

以下滤镜函数仅在 Android 上可用：

- `blur`：用[高斯模糊](https://en.wikipedia.org/wiki/Gaussian_blur)对 `View` 进行模糊，其中指定的长度代表模糊算法中使用的半径。任何非负 DIP 值都有效（不支持百分比）。值越大，结果越模糊。
- `contrast`：改变 `View` 的对比度。接受非负数字或百分比。
- `dropShadow`：在 `View` 的 alpha 蒙版周围添加阴影（只有 `View` 中 alpha 非零的像素才会投下阴影）。接受一个可选的颜色（表示阴影颜色）以及 2 或 3 个长度。如果指定 2 个长度，它们被解释为 `offsetX` 和 `offsetY`，分别在 X 和 Y 方向平移阴影。如果给出第 3 个长度，它被解释为用于阴影的高斯模糊的标准差——因此值越大会让阴影越模糊。在 [DropShadowValue](./dropshadowvalue.md) 中了解这些参数的更多信息。
- `grayscale`：按指定量把 `View` 转换为[灰度](https://en.wikipedia.org/wiki/Grayscale)。接受非负数字或百分比，其中 `1` 或 `100%` 表示完全灰度。
- `hueRotate`：改变 View 的[色相](https://en.wikipedia.org/wiki/Hue)。该函数的参数定义了色轮上色相旋转的角度，因此例如 `360deg` 不会产生任何效果。该角度可以使用 `deg` 或 `rad` 单位。
- `invert`：反转 `View` 中的颜色。接受非负数字或百分比，其中 `1` 或 `100%` 表示完全反转。
- `sepia`：把 `View` 转换为[棕褐色](https://reactnative.dev/docs/<https:/en.wikipedia.org/wiki/Sepia_(color)>)。接受非负数字或百分比，其中 `1` 或 `100%` 表示完全棕褐色。
- `saturate`：改变 `View` 的[饱和度](https://en.wikipedia.org/wiki/Colorfulness)。接受非负数字或百分比。

:::note
`blur` 和 `dropShadow` 仅在 **Android 12+** 上支持
:::

`filter` 接受一个由上述滤镜函数组成的对象数组，或者一个仿照[Web 语法](https://developer.mozilla.org/en-US/docs/Web/CSS/filter#syntax)的字符串。

| 类型                                                                                                                                                                                                                                                                                                                                        |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| array of objects: `{brightness: number\|string}`, `{opacity: number\|string}`, `{blur: number\|string}`, `{contrast: number\|string}`, `{dropShadow: DropShadowValue\|string}`, `{grayscale: number\|string}`, `{hueRotate: number\|string}`, `{invert: number\|string}`, `{sepia: number\|string}`, `{saturate: number\|string}` or string |

### `mixBlendMode`

:::note
`mixBlendMode` 仅在[新架构](architecture/landing-page.md)和 **Android 10+** 上可用
:::

控制 `View` 如何将其颜色与其**堆叠上下文**中的其他元素混合。查看 [MDN 文档](https://developer.mozilla.org/en-US/docs/Web/CSS/mix-blend-mode)了解每种混合函数的完整概览。

要更精细地控制哪些内容应一起混合，请参见 [isolation](./layout-props.md#isolation)。

##### mixBlendMode 取值

- `normal`：元素绘制在其背景之上，不进行混合。
- `multiply`：源颜色与目标颜色相乘，并替换目标颜色。
- `screen`：将背景色值与源色值的补色相乘，然后对结果取补色。
- `overlay`：根据背景色值对颜色进行相乘或滤色。
- `darken`：在背景色和源色中选择较暗的一个。
- `lighten`：在背景色和源色中选择较亮的一个。
- `color-dodge`：提亮背景色以反映源色。用黑色绘制不会产生任何变化。
- `color-burn`：压暗背景色以反映源色。用白色绘制不会产生变化。
- `hard-light`：根据源色值对颜色进行相乘或滤色。效果类似于用强烈的聚光灯照射背景。
- `soft-light`：根据源色值对颜色进行压暗或提亮。效果类似于用柔和的散射光照亮背景。
- `difference`：从较亮的颜色中减去两个组成颜色中较暗的一个。
- `exclusion`：产生与 Difference 模式相似但对比度更低的效果。
- `hue`：创建一种颜色，具有源色的色相以及背景色的饱和度和明度。
- `saturation`：创建一种颜色，具有源色的饱和度以及背景色的色相和明度。
- `color`：创建一种颜色，具有源色的色相和饱和度以及背景色的明度。这会保留背景的灰度级，适用于为单色图像着色或为彩色图像着色。
- `luminosity`：创建一种颜色，具有源色的明度以及背景色的色相和饱和度。这产生的效果与 Color 模式相反。
- `plus-lighter`：将源颜色通道与目标颜色通道相加，每个通道的上限限制在最大值。

| 类型                                                                                                                                                                                                                                                   |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| enum(`'normal'`, `'multiply'`, `'screen'`, `'overlay'`, `'darken'`, `'lighten'`, `'color-dodge'`, `'color-burn'`, `'hard-light'`, `'soft-light'`, `'difference'`, `'exclusion'`, `'hue'`, `'saturation'`, `'color'`, `'luminosity'`, `'plus-lighter'`) |

### `opacity`

| 类型   |
| ------ |
| number |

### `outlineColor`

:::note
`outlineColor` 仅在[新架构](architecture/landing-page.md)上可用
:::

设置元素轮廓的颜色。更多细节请参见 [Web 文档](https://developer.mozilla.org/en-US/docs/Web/CSS/outline-color)。

| 类型               |
| ------------------ |
| [color](./colors.md) |

### `outlineOffset`

:::note
`outlineOffset` 仅在[新架构](architecture/landing-page.md)上可用
:::

设置轮廓与元素边界之间的间距。不影响布局。更多细节请参见 [Web 文档](https://developer.mozilla.org/en-US/docs/Web/CSS/outline-offset)。

| 类型   |
| ------ |
| number |

### `outlineStyle`

:::note
`outlineStyle` 仅在[新架构](architecture/landing-page.md)上可用
:::

设置元素轮廓的样式。更多细节请参见 [Web 文档](https://developer.mozilla.org/en-US/docs/Web/CSS/outline-style)。

| 类型                                    |
| --------------------------------------- |
| enum(`'solid'`, `'dotted'`, `'dashed'`) |

### `outlineWidth`

:::note
`outlineWidth` 仅在[新架构](architecture/landing-page.md)上可用
:::

围绕元素、在边框之外绘制的轮廓宽度。不影响布局。更多细节请参见 [Web 文档](https://developer.mozilla.org/en-US/docs/Web/CSS/outline-width)。

| 类型   |
| ------ |
| number |

### `pointerEvents`

控制 `View` 是否可以成为触摸事件的目标。

- `'auto'`：View 可以成为触摸事件的目标。
- `'none'`：View 永远不会成为触摸事件的目标。
- `'box-none'`：View 永远不会成为触摸事件的目标，但其子视图可以。
- `'box-only'`：View 可以成为触摸事件的目标，但其子视图不可以。

| 类型                                                  |
| ----------------------------------------------------- |
| enum(`'auto'`, `'box-none'`, `'box-only'`, `'none'` ) |
