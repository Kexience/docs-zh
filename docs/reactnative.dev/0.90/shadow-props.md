---
source_url: https://reactnative.dev/docs/shadow-props
source_hash: sha256:34c00e3310d6d574abcc517d7d00a938348952b6311157ea4647d830d0a62bf7
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 阴影 Props

#### JavaScript

```tsx
import {useState} from 'react';
import {Text, View, StyleSheet} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';
import Slider from '@react-native-community/slider';

const ShadowPropSlider = ({label, value, ...props}) => {
  return (
    <>
      <Text>
        {label} ({value.toFixed(2)})
      </Text>
      <Slider step={1} value={value} {...props} />
    </>
  );
};

const App = () => {
  const [shadowOffsetWidth, setShadowOffsetWidth] = useState(0);
  const [shadowOffsetHeight, setShadowOffsetHeight] = useState(0);
  const [shadowRadius, setShadowRadius] = useState(0);
  const [shadowOpacity, setShadowOpacity] = useState(0.1);

  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.container}>
        <View
          style={[
            styles.square,
            {
              shadowOffset: {
                width: shadowOffsetWidth,
                height: -shadowOffsetHeight,
              },
              shadowOpacity,
              shadowRadius,
            },
          ]}
        />
        <View style={styles.controls}>
          <ShadowPropSlider
            label="shadowOffset - X"
            minimumValue={-50}
            maximumValue={50}
            value={shadowOffsetWidth}
            onValueChange={setShadowOffsetWidth}
          />
          <ShadowPropSlider
            label="shadowOffset - Y"
            minimumValue={-50}
            maximumValue={50}
            value={shadowOffsetHeight}
            onValueChange={setShadowOffsetHeight}
          />
          <ShadowPropSlider
            label="shadowRadius"
            minimumValue={0}
            maximumValue={100}
            value={shadowRadius}
            onValueChange={setShadowRadius}
          />
          <ShadowPropSlider
            label="shadowOpacity"
            minimumValue={0}
            maximumValue={1}
            step={0.05}
            value={shadowOpacity}
            onValueChange={val => setShadowOpacity(val)}
          />
        </View>
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'space-around',
    backgroundColor: '#ecf0f1',
    padding: 8,
  },
  square: {
    alignSelf: 'center',
    backgroundColor: 'white',
    borderRadius: 4,
    height: 150,
    shadowColor: 'black',
    width: 150,
  },
  controls: {
    paddingHorizontal: 12,
  },
});

export default App;
```

#### TypeScript

```tsx
import {useState} from 'react';
import {Text, View, StyleSheet} from 'react-native';
import Slider, {SliderProps} from '@react-native-community/slider';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

type ShadowPropSliderProps = SliderProps & {
  label: string;
};

const ShadowPropSlider = ({label, value, ...props}: ShadowPropSliderProps) => {
  return (
    <>
      <Text>
        {label} ({value?.toFixed(2)})
      </Text>
      <Slider step={1} value={value} {...props} />
    </>
  );
};

const App = () => {
  const [shadowOffsetWidth, setShadowOffsetWidth] = useState(0);
  const [shadowOffsetHeight, setShadowOffsetHeight] = useState(0);
  const [shadowRadius, setShadowRadius] = useState(0);
  const [shadowOpacity, setShadowOpacity] = useState(0.1);

  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.container}>
        <View
          style={[
            styles.square,
            {
              shadowOffset: {
                width: shadowOffsetWidth,
                height: -shadowOffsetHeight,
              },
              shadowOpacity,
              shadowRadius,
            },
          ]}
        />
        <View style={styles.controls}>
          <ShadowPropSlider
            label="shadowOffset - X"
            minimumValue={-50}
            maximumValue={50}
            value={shadowOffsetWidth}
            onValueChange={setShadowOffsetWidth}
          />
          <ShadowPropSlider
            label="shadowOffset - Y"
            minimumValue={-50}
            maximumValue={50}
            value={shadowOffsetHeight}
            onValueChange={setShadowOffsetHeight}
          />
          <ShadowPropSlider
            label="shadowRadius"
            minimumValue={0}
            maximumValue={100}
            value={shadowRadius}
            onValueChange={setShadowRadius}
          />
          <ShadowPropSlider
            label="shadowOpacity"
            minimumValue={0}
            maximumValue={1}
            step={0.05}
            value={shadowOpacity}
            onValueChange={val => setShadowOpacity(val)}
          />
        </View>
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'space-around',
    backgroundColor: '#ecf0f1',
    padding: 8,
  },
  square: {
    alignSelf: 'center',
    backgroundColor: 'white',
    borderRadius: 4,
    height: 150,
    shadowColor: 'black',
    width: 150,
  },
  controls: {
    paddingHorizontal: 12,
  },
});

export default App;
```

# 参考

React Native 中有 3 组阴影 API：

- `boxShadow`：一个 View 样式属性，也是[同名 Web 样式属性](https://developer.mozilla.org/en-US/docs/Web/CSS/box-shadow)的符合规范的实现。
- `dropShadow`：一个特定的滤镜函数，作为 [`filter`](./view-style-props.md#filter) View 样式属性的一部分提供。
- 各种 `shadow` props（`shadowColor`、`shadowOffset`、`shadowOpacity`、`shadowRadius`）：它们直接映射到平台级 API 暴露的原生对应项。

`dropShadow` 与 `boxShadow` 的区别如下：

- `dropShadow` 作为 `filter` 的一部分存在，而 `boxShadow` 是独立的样式属性。
- `dropShadow` 是一个 alpha 遮罩，因此只有 alpha 值为正的像素才会"投射"阴影。`boxShadow` 无论元素内容如何都会围绕元素的边框盒投射（除非是 inset）。
- `dropShadow` 仅在 Android 上可用，`boxShadow` 在 iOS 和 Android 上都可用。
- `dropShadow` 不能像 `boxShadow` 那样设为 inset。
- `dropShadow` 没有 `boxShadow` 那样的 `spreadDistance` 参数。

`boxShadow` 和 `dropShadow` 通常都比 `shadow` props 更能干。不过 `shadow` props 映射到原生的平台级 API，所以如果你只需要简单的阴影，推荐使用这些 props。注意只有 `shadowColor` 在 Android 和 iOS 上都能工作，其他所有 `shadow` props 只在 iOS 上有效。

## Props

### `boxShadow`

参见 [View 样式属性](./view-style-props.md#boxshadow)。

### `dropShadow` （Android）

参见 [View 样式属性](./view-style-props.md#filter)。

### `shadowColor`

设置投影颜色。

该属性仅在 Android API 28 及以上可用。要在更低的 Android API 上实现类似效果，请使用 [`elevation` 属性](./view-style-props.md#elevation-android)。

| 类型               |
| ------------------ |
| [color](./colors.md) |

### `shadowOffset` （iOS）

设置投影偏移量。

| 类型                                     |
| ---------------------------------------- |
| object：`{width: number,height: number}` |

### `shadowOpacity` （iOS）

设置投影不透明度（会与颜色的 alpha 分量相乘）。

| 类型   |
| ------ |
| number |

### `shadowRadius` （iOS）

设置投影的模糊半径。

| 类型   |
| ------ |
| number |
