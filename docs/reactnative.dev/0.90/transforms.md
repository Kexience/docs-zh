---
source_url: https://reactnative.dev/docs/transforms
source_hash: sha256:e6328f279cddd04c5ad750896409747ab6f0d3887c739c5dd492e0f96abbe346
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 变换（Transforms）

变换是一类样式属性，借助它们你可以用 2D 或 3D 变换修改组件的外观和位置。不过，应用变换后，变换组件周围的布局保持不变，因此它可能与邻近组件重叠。你可以给变换后的组件或邻近组件加 margin，或者给容器加 padding，以避免这类重叠。

## 示例

```tsx
import {ScrollView, StyleSheet, Text, View} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const App = () => (
  <SafeAreaProvider>
    <SafeAreaView style={styles.container}>
      <ScrollView contentContainerStyle={styles.scrollContentContainer}>
        <View style={styles.box}>
          <Text style={styles.text}>Original Object</Text>
        </View>

        <View
          style={[
            styles.box,
            {
              transform: [{scale: 2}],
            },
          ]}>
          <Text style={styles.text}>Scale by 2</Text>
        </View>

        <View
          style={[
            styles.box,
            {
              transform: [{scaleX: 2}],
            },
          ]}>
          <Text style={styles.text}>ScaleX by 2</Text>
        </View>

        <View
          style={[
            styles.box,
            {
              transform: [{scaleY: 2}],
            },
          ]}>
          <Text style={styles.text}>ScaleY by 2</Text>
        </View>

        <View
          style={[
            styles.box,
            {
              transform: [{rotate: '45deg'}],
            },
          ]}>
          <Text style={styles.text}>Rotate by 45 deg</Text>
        </View>

        <View
          style={[
            styles.box,
            {
              transform: [{rotateX: '45deg'}, {rotateZ: '45deg'}],
            },
          ]}>
          <Text style={styles.text}>Rotate X&Z by 45 deg</Text>
        </View>

        <View
          style={[
            styles.box,
            {
              transform: [{rotateY: '45deg'}, {rotateZ: '45deg'}],
            },
          ]}>
          <Text style={styles.text}>Rotate Y&Z by 45 deg</Text>
        </View>

        <View
          style={[
            styles.box,
            {
              transform: [{skewX: '45deg'}],
            },
          ]}>
          <Text style={styles.text}>SkewX by 45 deg</Text>
        </View>

        <View
          style={[
            styles.box,
            {
              transform: [{skewY: '45deg'}],
            },
          ]}>
          <Text style={styles.text}>SkewY by 45 deg</Text>
        </View>

        <View
          style={[
            styles.box,
            {
              transform: [{skewX: '30deg'}, {skewY: '30deg'}],
            },
          ]}>
          <Text style={styles.text}>Skew X&Y by 30 deg</Text>
        </View>

        <View
          style={[
            styles.box,
            {
              transform: [{translateX: -50}],
            },
          ]}>
          <Text style={styles.text}>TranslateX by -50 </Text>
        </View>

        <View
          style={[
            styles.box,
            {
              transform: [{translateY: 50}],
            },
          ]}>
          <Text style={styles.text}>TranslateY by 50 </Text>
        </View>

        <View
          style={[
            styles.box,
            {
              transform: [
                {
                  matrix: [1, 0.5, 0, 0, 0.5, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1],
                },
              ],
            },
          ]}>
          <Text style={styles.text}>Matrix Transform</Text>
        </View>
      </ScrollView>
    </SafeAreaView>
  </SafeAreaProvider>
);

const styles = StyleSheet.create({
  container: {
    flex: 1,
  },
  scrollContentContainer: {
    alignItems: 'center',
    paddingBottom: 60,
  },
  box: {
    height: 100,
    width: 100,
    borderRadius: 5,
    marginVertical: 40,
    backgroundColor: '#61dafb',
    alignItems: 'center',
    justifyContent: 'center',
  },
  text: {
    fontSize: 14,
    fontWeight: 'bold',
    margin: 8,
    color: '#000',
    textAlign: 'center',
  },
});

export default App;
```

# 参考

## Transform

`transform` 接受一个变换对象数组，或以空格分隔的字符串值。每个对象以将被变换的属性为键，以变换中使用的值为值。对象不应该合并使用。每个对象只用一个键值对。

旋转类变换需要使用字符串，这样变换才能以角度（deg）或弧度（rad）表示。例如：

```js
{
  transform: [{rotateX: '45deg'}, {rotateZ: '0.785398rad'}],
}
```

用空格分隔的字符串也能实现同样的效果：

```js
{
  transform: 'rotateX(45deg) rotateZ(0.785398rad)',
}
```

斜切类变换需要使用字符串，这样变换才能以角度（deg）表示。例如：

```js
{
  transform: [{skewX: '45deg'}],
}
```

平移类变换（`translateX` 和 `translateY`）接受数字（点）或百分比字符串（例如 `'50%'`、`'100%'`）。使用百分比时，偏移量相对于元素的宽度（对 `translateX`）或高度（对 `translateY`）。百分比平移在[新架构](architecture/landing-page.md)上受支持。例如：

```js
{
  transform: [{translateX: '50%'}, {translateY: 100}],
}
```

### 矩阵变换

`matrix` 变换接受一个 4x4 变换矩阵，形式为 16 个数字组成的数组。借此你可以一次性应用平移、旋转、缩放和斜切的复杂组合变换。

矩阵按列主序指定：

```js
{
  transform: [
    {
      matrix: [
        scaleX,
        skewY,
        0,
        0,
        skewX,
        scaleY,
        0,
        0,
        0,
        0,
        1,
        0,
        translateX,
        translateY,
        0,
        1,
      ],
    },
  ];
}
```

例如，要同时应用缩放和斜切：

```js
{
  transform: [
    {
      matrix: [
        1, 0.5, 0, 0, 0.5, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1,
      ],
    },
  ];
}
```

:::note
当你需要应用预先算好的变换矩阵时，矩阵变换很有用，例如来自动画库的矩阵，或在构建 UI 编辑器类应用时。对于基础变换，建议使用单独的变换属性（scale、rotate、translate 等），因为它们可读性更好。
:::

| 类型                                                                                                                                                                                                                                                                                                                             | 是否必填 |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- |
| 对象数组：`{matrix: number[]}`、`{perspective: number}`、`{rotate: string}`、`{rotateX: string}`、`{rotateY: string}`、`{rotateZ: string}`、`{scale: number}`、`{scaleX: number}`、`{scaleY: number}`、`{translateX: number \| string}`、`{translateY: number \| string}`、`{skewX: string}`、`{skewY: string}`，或字符串 | 否       |

### 🗑️ `decomposedMatrix`、`rotation`、`scaleX`、`scaleY`、`transformMatrix`、`translateX`、`translateY`

:::warning[已弃用]
请改用 [`transform`](./transforms.md#transform) prop。
:::

## 变换原点

`transformOrigin` 属性设置视图变换的原点。变换原点即变换围绕其应用的那个点。默认情况下，变换的原点是 `center`。

# 示例

```tsx
import {useEffect, useRef} from 'react';
import {Animated, View, StyleSheet, Easing} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const App = () => {
  const rotateAnim = useRef(new Animated.Value(0)).current;

  useEffect(() => {
    Animated.loop(
      Animated.timing(rotateAnim, {
        toValue: 1,
        duration: 5000,
        easing: Easing.linear,
        useNativeDriver: true,
      }),
    ).start();
  }, [rotateAnim]);

  const spin = rotateAnim.interpolate({
    inputRange: [0, 1],
    outputRange: ['0deg', '360deg'],
  });

  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.container}>
        <View style={styles.transformOriginWrapper}>
          <Animated.View
            style={[
              styles.transformOriginView,
              {
                transform: [{rotate: spin}],
              },
            ]}
          />
        </View>
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    alignItems: 'center',
    justifyContent: 'center',
  },
  transformOriginWrapper: {
    borderWidth: 1,
    borderColor: 'rgba(0, 0, 0, 0.5)',
  },
  transformOriginView: {
    backgroundColor: 'pink',
    width: 100,
    height: 100,
    transformOrigin: 'top',
  },
});

export default App;
```

### 取值

变换原点支持 `px`、`percentage` 以及关键字 `top`、`left`、`right`、`bottom`、`center` 等取值。

`transformOrigin` 属性可以用一个、两个或三个值指定，每个值代表一个偏移量。

#### 单值语法：

- 该值必须是 `px`、`percentage`，或关键字 `left`、`center`、`right`、`top`、`bottom` 之一。

```js
{
  transformOrigin: '20px',
  transformOrigin: 'bottom',
}
```

#### 两值语法：

- 第一个值（x 轴偏移）必须是 `px`、`percentage`，或关键字 `left`、`center`、`right` 之一。
- 第二个值（y 轴偏移）必须是 `px`、`percentage`，或关键字 `top`、`center`、`bottom` 之一。

```js
{
  transformOrigin: '10px 2px',
  transformOrigin: 'left top',
  transformOrigin: 'top right',
}
```

#### 三值语法：

- 前两个值与两值语法相同。
- 第三个值（z 轴偏移）必须是 `px`。它始终代表 Z 轴偏移。

```js
{
  transformOrigin: '2px 30% 10px',
  transformOrigin: 'right bottom 20px',
}
```

#### 数组语法

`transformOrigin` 也支持数组语法。这样便于和 Animated API 配合使用，同时也避免了字符串解析，因此应该更高效。

```js
{
  // Using numeric values
  transformOrigin: [10, 30, 40],
  // Mixing numeric and percentage values
  transformOrigin: [10, '20%', 0],
}
```

更多信息可参阅 MDN 的[变换原点](https://developer.mozilla.org/en-US/docs/Web/CSS/transform-origin)指南。
