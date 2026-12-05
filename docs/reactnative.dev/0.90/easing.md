---
source_url: https://reactnative.dev/docs/easing
source_hash: sha256:51ec4852e966977a07022be309c2ce5ed3d2022dbff999b25bce190e6fd6d711
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# Easing

`Easing` 模块实现了常见的缓动函数。该模块被 [`Animated.timing()`](./animated.md#timing) 使用，以在动画中传达符合物理直觉的运动。

你可以在 https://easings.net/ 上找到一些常见缓动函数的可视化效果。

### 预定义动画

`Easing` 模块通过以下方法提供了几种预定义动画：

- [`back`](./easing.md#back) 提供一个基础动画，物体在向前移动之前会稍微后退一点
- [`bounce`](./easing.md#bounce) 提供一个弹跳动画
- [`ease`](./easing.md#ease) 提供一个基础的惯性动画
- [`elastic`](./easing.md#elastic) 提供一个基础的弹簧交互

### 标准函数

提供了三种标准缓动函数：

- [`linear`](./easing.md#linear)
- [`quad`](./easing.md#quad)
- [`cubic`](./easing.md#cubic)

[`poly`](./easing.md#poly) 函数可用于实现四次、五次以及其他更高次幂的函数。

### 其他函数

以下方法提供了额外的数学函数：

- [`bezier`](./easing.md#bezier) 提供三次贝塞尔曲线
- [`circle`](./easing.md#circle) 提供圆函数
- [`sin`](./easing.md#sin) 提供正弦函数
- [`exp`](./easing.md#exp) 提供指数函数

以下辅助函数用于修改其他缓动函数。

- [`in`](./easing.md#in) 正向运行一个缓动函数
- [`inOut`](./easing.md#inout) 使任意缓动函数成为对称的
- [`out`](./easing.md#out) 反向运行一个缓动函数

## 示例

#### JavaScript

```tsx
import {useRef} from 'react';
import {
  Animated,
  Easing,
  SectionList,
  StatusBar,
  StyleSheet,
  Text,
  TouchableOpacity,
  View,
} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const App = () => {
  const opacity = useRef(new Animated.Value(0)).current;

  const animate = easing => {
    opacity.setValue(0);
    Animated.timing(opacity, {
      toValue: 1,
      duration: 1200,
      easing,
      useNativeDriver: false,
    }).start();
  };

  const size = opacity.interpolate({
    inputRange: [0, 1],
    outputRange: [0, 80],
  });

  const animatedStyles = [
    styles.box,
    {
      opacity,
      width: size,
      height: size,
    },
  ];

  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.container} edges={['right', 'top', 'left']}>
        <StatusBar hidden={true} />
        <Text style={styles.title}>
          Press rows below to preview the Easing!
        </Text>
        <View style={styles.boxContainer}>
          <Animated.View style={animatedStyles} />
        </View>
        <SectionList
          style={styles.list}
          sections={SECTIONS}
          keyExtractor={item => item.title}
          renderItem={({item}) => (
            <TouchableOpacity
              onPress={() => animate(item.easing)}
              style={styles.listRow}>
              <Text>{item.title}</Text>
            </TouchableOpacity>
          )}
          renderSectionHeader={({section: {title}}) => (
            <Text style={styles.listHeader}>{title}</Text>
          )}
        />
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

const SECTIONS = [
  {
    title: 'Predefined animations',
    data: [
      {title: 'Bounce', easing: Easing.bounce},
      {title: 'Ease', easing: Easing.ease},
      {title: 'Elastic', easing: Easing.elastic(4)},
    ],
  },
  {
    title: 'Standard functions',
    data: [
      {title: 'Linear', easing: Easing.linear},
      {title: 'Quad', easing: Easing.quad},
      {title: 'Cubic', easing: Easing.cubic},
    ],
  },
  {
    title: 'Additional functions',
    data: [
      {
        title: 'Bezier',
        easing: Easing.bezier(0, 2, 1, -1),
      },
      {title: 'Circle', easing: Easing.circle},
      {title: 'Sin', easing: Easing.sin},
      {title: 'Exp', easing: Easing.exp},
    ],
  },
  {
    title: 'Combinations',
    data: [
      {
        title: 'In + Bounce',
        easing: Easing.in(Easing.bounce),
      },
      {
        title: 'Out + Exp',
        easing: Easing.out(Easing.exp),
      },
      {
        title: 'InOut + Elastic',
        easing: Easing.inOut(Easing.elastic(1)),
      },
    ],
  },
];

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#20232a',
  },
  title: {
    marginTop: 10,
    textAlign: 'center',
    color: '#61dafb',
  },
  boxContainer: {
    height: 160,
    alignItems: 'center',
  },
  box: {
    marginTop: 32,
    borderRadius: 4,
    backgroundColor: '#61dafb',
  },
  list: {
    backgroundColor: '#fff',
  },
  listHeader: {
    paddingHorizontal: 8,
    paddingVertical: 4,
    backgroundColor: '#f4f4f4',
    color: '#999',
    fontSize: 12,
    textTransform: 'uppercase',
  },
  listRow: {
    padding: 8,
  },
});

export default App;
```

#### TypeScript

```tsx
import {useRef} from 'react';
import {
  Animated,
  Easing,
  SectionList,
  StatusBar,
  StyleSheet,
  Text,
  TouchableOpacity,
  View,
  type EasingFunction,
} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const App = () => {
  const opacity = useRef(new Animated.Value(0)).current;

  const animate = (easing: EasingFunction) => {
    opacity.setValue(0);
    Animated.timing(opacity, {
      toValue: 1,
      duration: 1200,
      easing,
      useNativeDriver: false,
    }).start();
  };

  const size = opacity.interpolate({
    inputRange: [0, 1],
    outputRange: [0, 80],
  });

  const animatedStyles = [
    styles.box,
    {
      opacity,
      width: size,
      height: size,
    },
  ];

  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.container} edges={['right', 'top', 'left']}>
        <StatusBar hidden={true} />
        <Text style={styles.title}>
          Press rows below to preview the Easing!
        </Text>
        <View style={styles.boxContainer}>
          <Animated.View style={animatedStyles} />
        </View>
        <SectionList
          style={styles.list}
          sections={SECTIONS}
          keyExtractor={item => item.title}
          renderItem={({item}) => (
            <TouchableOpacity
              onPress={() => animate(item.easing)}
              style={styles.listRow}>
              <Text>{item.title}</Text>
            </TouchableOpacity>
          )}
          renderSectionHeader={({section: {title}}) => (
            <Text style={styles.listHeader}>{title}</Text>
          )}
        />
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

const SECTIONS = [
  {
    title: 'Predefined animations',
    data: [
      {title: 'Bounce', easing: Easing.bounce},
      {title: 'Ease', easing: Easing.ease},
      {title: 'Elastic', easing: Easing.elastic(4)},
    ],
  },
  {
    title: 'Standard functions',
    data: [
      {title: 'Linear', easing: Easing.linear},
      {title: 'Quad', easing: Easing.quad},
      {title: 'Cubic', easing: Easing.cubic},
    ],
  },
  {
    title: 'Additional functions',
    data: [
      {
        title: 'Bezier',
        easing: Easing.bezier(0, 2, 1, -1),
      },
      {title: 'Circle', easing: Easing.circle},
      {title: 'Sin', easing: Easing.sin},
      {title: 'Exp', easing: Easing.exp},
    ],
  },
  {
    title: 'Combinations',
    data: [
      {
        title: 'In + Bounce',
        easing: Easing.in(Easing.bounce),
      },
      {
        title: 'Out + Exp',
        easing: Easing.out(Easing.exp),
      },
      {
        title: 'InOut + Elastic',
        easing: Easing.inOut(Easing.elastic(1)),
      },
    ],
  },
];

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#20232a',
  },
  title: {
    marginTop: 10,
    textAlign: 'center',
    color: '#61dafb',
  },
  boxContainer: {
    height: 160,
    alignItems: 'center',
  },
  box: {
    marginTop: 32,
    borderRadius: 4,
    backgroundColor: '#61dafb',
  },
  list: {
    backgroundColor: '#fff',
  },
  listHeader: {
    paddingHorizontal: 8,
    paddingVertical: 4,
    backgroundColor: '#f4f4f4',
    color: '#999',
    fontSize: 12,
    textTransform: 'uppercase',
  },
  listRow: {
    padding: 8,
  },
});

export default App;
```

# 参考

## 方法

### `step0()`

```tsx
static step0(n: number);
```

一个阶梯函数，对任何正的 `n` 值都返回 1。

### `step1()`

```tsx
static step1(n: number);
```

一个阶梯函数，如果 `n` 大于或等于 1 则返回 1。

### `linear()`

```tsx
static linear(t: number);
```

一个线性函数，`f(t) = t`。位置与经过的时间一一对应。

https://cubic-bezier.com/#0,0,1,1

### `ease()`

```tsx
static ease(t: number);
```

一个基础的惯性交互，类似于物体缓慢加速到某个速度。

https://cubic-bezier.com/#.42,0,1,1

### `quad()`

```tsx
static quad(t: number);
```

一个二次函数，`f(t) = t * t`。位置等于经过时间的平方。

https://easings.net/#easeInQuad

### `cubic()`

```tsx
static cubic(t: number);
```

一个三次函数，`f(t) = t * t * t`。位置等于经过时间的立方。

https://easings.net/#easeInCubic

### `poly()`

```tsx
static poly(n: number);
```

一个幂函数。位置等于经过时间的 N 次幂。

n = 4: https://easings.net/#easeInQuart n = 5: https://easings.net/#easeInQuint

### `sin()`

```tsx
static sin(t: number);
```

一个正弦函数。

https://easings.net/#easeInSine

### `circle()`

```tsx
static circle(t: number);
```

一个圆函数。

https://easings.net/#easeInCirc

### `exp()`

```tsx
static exp(t: number);
```

一个指数函数。

https://easings.net/#easeInExpo

### `elastic()`

```tsx
static elastic(bounciness: number);
```

一个基础的弹性交互，类似于弹簧来回振荡。

默认的弹跳度是 1，会稍微过冲一次。弹跳度为 0 时完全不过冲，而 N > 1 的弹跳度会大约过冲 N 次。

https://easings.net/#easeInElastic

### `back()`

```tsx
static back(s)
```

与 `Animated.parallel()` 配合使用，可创建一种基础效果：动画开始时物体先稍微往回移动。

### `bounce()`

```tsx
static bounce(t: number);
```

提供一个基础的弹跳效果。

https://easings.net/#easeInBounce

### `bezier()`

```tsx
static bezier(x1: number, y1: number, x2: number, y2: number);
```

提供三次贝塞尔曲线，等价于 CSS Transitions 的 `transition-timing-function`。

一个可视化三次贝塞尔曲线的实用工具可在 https://cubic-bezier.com/ 找到

### `in()`

```tsx
static in(easing: number);
```

正向运行一个缓动函数。

### `out()`

```tsx
static out(easing: number);
```

反向运行一个缓动函数。

### `inOut()`

```tsx
static inOut(easing: number);
```

使任意缓动函数成为对称的。该缓动函数会先在前半个时长内正向运行，然后在剩余时长内反向运行。
