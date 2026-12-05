---
source_url: https://reactnative.dev/docs/image-style-props
source_hash: sha256:144aecfc8a9db093e81e8b9156a09d8cb0fe4edd5eb15b64798092095844492a
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 图片样式 Props

## 示例

### 图片缩放模式

```tsx
import {View, Image, Text, StyleSheet, ScrollView} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const asset = require('@expo/snack-static/react-native-logo.png');

const DisplayAnImageWithStyle = () => (
  <SafeAreaProvider>
    <SafeAreaView style={styles.container} edges={['top']}>
      <ScrollView style={styles.scrollView}>
        <View>
          <Image style={[styles.image, {resizeMode: 'cover'}]} source={asset} />
          <Text style={styles.text}>resizeMode : cover</Text>
        </View>
        <View>
          <Image
            style={[styles.image, {resizeMode: 'contain'}]}
            source={asset}
          />
          <Text style={styles.text}>resizeMode : contain</Text>
        </View>
        <View>
          <Image
            style={[styles.image, {resizeMode: 'stretch'}]}
            source={asset}
          />
          <Text style={styles.text}>resizeMode : stretch</Text>
        </View>
        <View>
          <Image
            style={[styles.image, {resizeMode: 'repeat'}]}
            source={asset}
          />
          <Text style={styles.text}>resizeMode : repeat</Text>
        </View>
        <View>
          <Image
            style={[styles.image, {resizeMode: 'center'}]}
            source={asset}
          />
          <Text style={styles.text}>resizeMode : center</Text>
        </View>
      </ScrollView>
    </SafeAreaView>
  </SafeAreaProvider>
);

const styles = StyleSheet.create({
  container: {
    flex: 1,
  },
  scrollView: {
    padding: 12,
    alignItems: 'center',
    gap: 16,
  },
  image: {
    borderWidth: 1,
    borderColor: 'red',
    height: 100,
    width: 200,
  },
  text: {
    textAlign: 'center',
    marginBottom: 12,
  },
});

export default DisplayAnImageWithStyle;
```

### 图片边框

```tsx
import {Image, StyleSheet, Text} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const DisplayAnImageWithStyle = () => (
  <SafeAreaProvider>
    <SafeAreaView style={styles.container}>
      <Image
        style={{
          borderColor: 'red',
          borderWidth: 5,
          height: 100,
          width: 200,
        }}
        source={require('@expo/snack-static/react-native-logo.png')}
      />
      <Text>borderColor & borderWidth</Text>
    </SafeAreaView>
  </SafeAreaProvider>
);

const styles = StyleSheet.create({
  container: {
    flex: 1,
    flexDirection: 'column',
    justifyContent: 'center',
    alignItems: 'center',
  },
});

export default DisplayAnImageWithStyle;
```

### 图片圆角

```tsx
import {View, Image, StyleSheet, Text, ScrollView} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const asset = require('@expo/snack-static/react-native-logo.png');

const DisplayAnImageWithStyle = () => (
  <SafeAreaProvider>
    <SafeAreaView style={styles.container}>
      <ScrollView style={styles.scrollView}>
        <View>
          <Image
            style={[styles.image, {borderTopRightRadius: 20}]}
            source={asset}
          />
          <Text>borderTopRightRadius</Text>
        </View>
        <View>
          <Image
            style={[styles.image, {borderBottomRightRadius: 20}]}
            source={asset}
          />
          <Text>borderBottomRightRadius</Text>
        </View>
        <View>
          <Image
            style={[styles.image, {borderBottomLeftRadius: 20}]}
            source={asset}
          />
          <Text>borderBottomLeftRadius</Text>
        </View>
        <View>
          <Image
            style={[styles.image, {borderTopLeftRadius: 20}]}
            source={asset}
          />
          <Text>borderTopLeftRadius</Text>
        </View>
      </ScrollView>
    </SafeAreaView>
  </SafeAreaProvider>
);

const styles = StyleSheet.create({
  container: {
    flex: 1,
  },
  scrollView: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
  },
  image: {
    borderWidth: 1,
    borderColor: 'red',
    height: 100,
    width: 200,
  },
});

export default DisplayAnImageWithStyle;
```

### 图片着色

```tsx
import {Image, StyleSheet, Text} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const DisplayAnImageWithStyle = () => (
  <SafeAreaProvider>
    <SafeAreaView style={styles.container}>
      <Image
        style={{
          tintColor: '#000000',
          resizeMode: 'contain',
          height: 100,
          width: 200,
        }}
        source={require('@expo/snack-static/react-native-logo.png')}
      />
      <Text>tintColor</Text>
    </SafeAreaView>
  </SafeAreaProvider>
);

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
  },
});

export default DisplayAnImageWithStyle;
```

# 参考

## Props

### `backfaceVisibility`

该属性定义旋转后图片的背面是否可见。

| 类型 | 默认值 |
| ----------------------------- | ----------- |
| enum(`'visible'`, `'hidden'`) | `'visible'` |

### `backgroundColor`

| 类型 |
| ------------------ |
| [color](./colors.md) |

### `borderBottomLeftRadius`

| 类型 |
| ------ |
| number |

### `borderBottomRightRadius`

| 类型 |
| ------ |
| number |

### `borderColor`

| 类型 |
| ------------------ |
| [color](./colors.md) |

### `borderRadius`

| 类型 |
| ------ |
| number |

### `borderTopLeftRadius`

| 类型 |
| ------ |
| number |

### `borderTopRightRadius`

| 类型 |
| ------ |
| number |

### `borderWidth`

| 类型 |
| ------ |
| number |

### `opacity`

为图片设置不透明度值。该数字应在 `0.0` 到 `1.0` 范围内。

| 类型 | 默认值 |
| ------ | ------- |
| number | `1.0` |

### `overflow`

| 类型 | 默认值 |
| ----------------------------- | ----------- |
| enum(`'visible'`, `'hidden'`) | `'visible'` |

### `overlayColor` （Android）

当图片有圆角时，指定 overlayColor 会让圆角处的剩余空间被填充为纯色。这在不被 Android 圆角实现支持的情况下很有用：

- 某些缩放模式，例如 `'contain'`
- 动态 GIF

使用该 prop 的典型方式是把图片显示在纯色背景上，并把 `overlayColor` 设为与背景相同的颜色。

关于其在底层如何工作，详见 [Fresco 文档](https://frescolib.org/docs/rounded-corners-and-circles.html)。

| 类型 |
| ------ |
| string |

### `resizeMode`

决定当框架与原始图片尺寸不匹配时如何调整图片大小。默认为 `cover`。

- `cover`：等比例缩放图片（保持图片的宽高比），使得：
  - 图片的两个维度（宽度和高度）都等于或大于视图相应维度（减去内边距）
  - 缩放后图片的至少一个维度等于视图的相应维度（减去内边距）

- `contain`：等比例缩放图片（保持图片的宽高比），使得图片的两个维度（宽度和高度）都等于或小于视图的相应维度（减去内边距）。

- `stretch`：独立地缩放宽度和高度，这可能改变 src 的宽高比。

- `repeat`：重复图片以覆盖视图的框架。图片会保持其尺寸和宽高比，除非它大于视图，此时会等比例缩小以容纳在视图中。

- `center`：在两个维度上都把图片居中于视图。如果图片大于视图，则等比例缩小以容纳在视图中。

| 类型 | 默认值 |
| ----------------------------------------------------------------- | --------- |
| enum(`'cover'`, `'contain'`, `'stretch'`, `'repeat'`, `'center'`) | `'cover'` |

### `objectFit`

决定当框架与原始图片尺寸不匹配时如何调整图片大小。

| 类型 | 默认值 |
| ------------------------------------------------------ | --------- |
| enum(`'cover'`, `'contain'`, `'fill'`, `'scale-down'`) | `'cover'` |

### `tintColor`

把所有非透明像素的颜色改为 tintColor。

| 类型 |
| ------------------ |
| [color](./colors.md) |
