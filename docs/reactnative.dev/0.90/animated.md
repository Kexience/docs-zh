---
source_url: https://reactnative.dev/docs/animated
source_hash: sha256:85789cd8985ed7ad1277fac5e75b40daac85efb329db5a13f9a5a591c1adccc7
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# Animated

`Animated` 库旨在让动画的构建与维护变得流畅、强大且轻松。`Animated` 专注于输入与输出之间的声明式关系、两者之间可配置的变换，以及用于控制基于时间的动画执行的 `start`/`stop` 方法。

创建动画的核心工作流是：创建一个 `Animated.Value`，把它连接到某个动画组件的一个或多个样式属性上，然后通过 `Animated.timing()` 等动画来驱动更新。

:::note
不要直接修改动画值。你可以使用 [`useRef` Hook](https://react.dev/reference/react/useRef) 返回一个可变的 ref 对象。该 ref 对象的 `current` 属性会初始化为给定参数，并在组件的整个生命周期中保持不变。
:::

## 示例

下面的示例包含一个 `View`，它会根据动画值 `fadeAnim` 淡入和淡出

```tsx
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';
import {
  Animated,
  Text,
  View,
  StyleSheet,
  Button,
  useAnimatedValue,
} from 'react-native';

const App = () => {
  // fadeAnim will be used as the value for opacity. Initial Value: 0
  const fadeAnim = useAnimatedValue(0);

  const fadeIn = () => {
    // Will change fadeAnim value to 1 in 5 seconds
    Animated.timing(fadeAnim, {
      toValue: 1,
      duration: 5000,
      useNativeDriver: true,
    }).start();
  };

  const fadeOut = () => {
    // Will change fadeAnim value to 0 in 3 seconds
    Animated.timing(fadeAnim, {
      toValue: 0,
      duration: 3000,
      useNativeDriver: true,
    }).start();
  };

  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.container}>
        <Animated.View
          style={[
            styles.fadingContainer,
            {
              // Bind opacity to animated value
              opacity: fadeAnim,
            },
          ]}>
          <Text style={styles.fadingText}>Fading View!</Text>
        </Animated.View>
        <View style={styles.buttonRow}>
          <Button title="Fade In View" onPress={fadeIn} />
          <Button title="Fade Out View" onPress={fadeOut} />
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
  fadingContainer: {
    padding: 20,
    backgroundColor: 'powderblue',
  },
  fadingText: {
    fontSize: 28,
  },
  buttonRow: {
    flexBasis: 100,
    justifyContent: 'space-evenly',
    marginVertical: 16,
  },
});

export default App;
```

关于 `Animated` 实际用法的更多示例，请参阅[动画](./animations.md#animated-api)指南。

## 概览

`Animated` 支持两种值类型：

- [`Animated.Value()`](./animated.md#value) 用于单值
- [`Animated.ValueXY()`](./animated.md#valuexy) 用于向量

`Animated.Value` 可以绑定到样式属性或其他 props，也可以进行插值。单个 `Animated.Value` 可以驱动任意数量的属性。

### 配置动画

`Animated` 提供三种动画类型。每种动画类型都提供一种特定的动画曲线，用于控制你的值如何从初始值动画到最终值：

- [`Animated.decay()`](./animated.md#decay) 以初始速度开始，并逐渐减速直至停止。
- [`Animated.spring()`](./animated.md#spring) 提供基础的弹簧物理模型。
- [`Animated.timing()`](./animated.md#timing) 使用[缓动函数](./easing.md)让值随时间变化。

大多数情况下，你会使用 `timing()`。默认情况下它使用对称的 easeInOut 曲线，表现物体逐渐加速到全速，最后逐渐减速至停止。

### 使用动画

动画通过在你的动画上调用 `start()` 来启动。`start()` 接受一个完成回调，在动画结束时被调用。如果动画正常执行完毕，完成回调会以 `{finished: true}` 被调用。如果动画是因为在完成之前被调用了 `stop()` 而结束（例如被手势或其他动画打断），那么它会收到 `{finished: false}`。

```tsx
Animated.timing({}).start(({finished}) => );
```

### 使用原生驱动

通过使用原生驱动，我们会在启始动画之前把与动画相关的所有内容发送到原生侧，让原生代码可以在 UI 线程上执行动画，而无需每帧都经过桥。动画一旦开始，即使 JS 线程被阻塞也不会影响动画。

你可以在动画配置中指定 `useNativeDriver: true` 来使用原生驱动。更多信息请参阅[动画](./animations.md#using-the-native-driver)指南。

### 可动画组件

只有可动画组件才能做动画。这些特殊的组件负责把动画值绑定到属性的魔法，并进行有针对性的原生更新，以避免每帧都走一遍 React 渲染和协调过程的开销。它们还会在卸载时处理清理工作，因此默认就是安全的。

- [`createAnimatedComponent()`](./animated.md#createanimatedcomponent) 可用于让组件变得可动画。

`Animated` 使用上述包装器导出了以下可动画组件：

- `Animated.Image`
- `Animated.ScrollView`
- `Animated.Text`
- `Animated.View`
- `Animated.FlatList`
- `Animated.SectionList`

### 组合动画

动画也可以用组合函数以复杂的方式结合：

- [`Animated.delay()`](./animated.md#delay) 在给定延迟之后启动动画。
- [`Animated.parallel()`](./animated.md#parallel) 同时启动多个动画。
- [`Animated.sequence()`](./animated.md#sequence) 按顺序启动动画，等待每个动画完成后才启动下一个。
- [`Animated.stagger()`](./animated.md#stagger) 按顺序并并行地启动动画，但带有依次递增的延迟。

动画还可以通过把一个动画的 `toValue` 设为另一个 `Animated.Value` 来串联起来。参见动画指南中的[追踪动态值](./animations.md#tracking-dynamic-values)。

默认情况下，如果某个动画被停止或打断，那么该组中的其他动画也会一并停止。

### 合并动画值

你可以通过加、减、乘、除或取模来合并两个动画值，从而得到一个新的动画值：

- [`Animated.add()`](./animated.md#add)
- [`Animated.subtract()`](./animated.md#subtract)
- [`Animated.divide()`](./animated.md#divide)
- [`Animated.modulo()`](./animated.md#modulo)
- [`Animated.multiply()`](./animated.md#multiply)

### 插值

`interpolate()` 函数允许把输入区间映射到不同的输出区间。默认情况下，它会在给定区间之外外推曲线，但你也可以让它钳制输出值。它默认使用线性插值，同时也支持缓动函数。

- [`interpolate()`](./animatedvalue.md#interpolate)

在[动画](./animations.md#interpolation)指南中阅读更多关于插值的内容。

### 处理手势和其他事件

手势（例如平移或滚动）以及其他事件可以通过 `Animated.event()` 直接映射到动画值。这通过结构化的映射语法完成，以便从复杂的事件对象中提取值。第一层是数组，以便跨多个参数进行映射，该数组中包含嵌套对象。

- [`Animated.event()`](./animated.md#event)

例如，在处理水平滚动手势时，你可以这样做，把 `event.nativeEvent.contentOffset.x` 映射到 `scrollX`（一个 `Animated.Value`）：

```tsx
 onScroll={Animated.event(
   // scrollX = e.nativeEvent.contentOffset.x
   [{nativeEvent: {
        contentOffset: {
          x: scrollX
        }
      }
    }],
    {useNativeEvent: true}
 )}
```

# 参考

## 方法

当给定值是 ValueXY 而不是 Value 时，每个配置项都可以是形如 `{x: ..., y: ...}` 的向量，而不是标量。

### `decay()`

```tsx
static decay(value, config): CompositeAnimation;
```

基于衰减系数让值从初始速度动画到零。

Config 是一个可能包含以下选项的对象：

- `velocity`：初始速度。必填。
- `deceleration`：衰减速率。默认 0.997。
- `isInteraction`：该动画是否创建"交互句柄"。默认 true。
- `useNativeDriver`：为 true 时使用原生驱动。必填。

### `timing()`

```tsx
static timing(value, config): CompositeAnimation;
```

让值沿基于时间的缓动曲线动画。[`Easing`](./easing.md) 模块有大量预定义曲线，你也可以使用自己的函数。

Config 是一个可能包含以下选项的对象：

- `duration`：动画时长（毫秒）。默认 500。
- `easing`：用于定义曲线的缓动函数。默认是 `Easing.inOut(Easing.ease)`。
- `delay`：延迟多久后启动动画（毫秒）。默认 0。
- `isInteraction`：该动画是否创建"交互句柄"。默认 true。
- `useNativeDriver`：为 true 时使用原生驱动。必填。

### `spring()`

```tsx
static spring(value, config): CompositeAnimation;
```

根据基于[阻尼谐振子](https://en.wikipedia.org/wiki/Harmonic_oscillator#Damped_harmonic_oscillator)的解析式弹簧模型让值动画。它会追踪速度状态，以便在 `toValue` 更新时产生流畅的运动，并且可以串联起来。

Config 是一个可能包含以下选项的对象。

注意你只能在 bounciness/speed、tension/friction 或 stiffness/damping/mass 中定义一组，不能定义多于一组：

friction/tension 或 bounciness/speed 选项与 [`Facebook Pop`](https://github.com/facebookarchive/pop)、[Rebound](https://github.com/facebookarchive/rebound) 和 [Origami](https://origami.design/) 中的弹簧模型一致。

- `friction`：控制"弹性"/过冲。默认 7。
- `tension`：控制速度。默认 40。
- `speed`：控制动画速度。默认 12。
- `bounciness`：控制弹性。默认 8。

把 stiffness/damping/mass 作为参数指定，会让 `Animated.spring` 使用基于[阻尼谐振子](https://en.wikipedia.org/wiki/Harmonic_oscillator#Damped_harmonic_oscillator)运动方程的解析式弹簧模型。这种行为对弹簧动力学背后的物理略微更精确、更忠实，并与 iOS 中 CASpringAnimation 的实现十分接近。

- `stiffness`：弹簧刚度系数。默认 100。
- `damping`：定义弹簧运动应如何因摩擦力而衰减。默认 10。
- `mass`：连接在弹簧末端的物体质量。默认 1。

其他配置选项如下：

- `velocity`：连接在弹簧上的物体的初始速度。默认 0（物体处于静止状态）。
- `overshootClamping`：布尔值，表示弹簧是否应被钳制而不回弹。默认 false。
- `restDisplacementThreshold`：静止位移阈值，低于该位移时弹簧应被视为静止。默认 0.001。
- `restSpeedThreshold`：弹簧被视为静止的速度，单位为像素每秒。默认 0.001。
- `delay`：延迟多久后启动动画（毫秒）。默认 0。
- `isInteraction`：该动画是否创建"交互句柄"。默认 true。
- `useNativeDriver`：为 true 时使用原生驱动。必填。

### `add()`

```tsx
static add(a: Animated, b: Animated): AnimatedAddition;
```

创建一个由两个 Animated 值相加组成的新的 Animated 值。

### `subtract()`

```tsx
static subtract(a: Animated, b: Animated): AnimatedSubtraction;
```

创建一个由第一个 Animated 值减去第二个 Animated 值组成的新的 Animated 值。

### `divide()`

```tsx
static divide(a: Animated, b: Animated): AnimatedDivision;
```

创建一个由第一个 Animated 值除以第二个 Animated 值组成的新的 Animated 值。

### `multiply()`

```tsx
static multiply(a: Animated, b: Animated): AnimatedMultiplication;
```

创建一个由两个 Animated 值相乘组成的新的 Animated 值。

### `modulo()`

```tsx
static modulo(a: Animated, modulus: number): AnimatedModulo;
```

创建一个新的 Animated 值，它是对所提供 Animated 值取（非负）模的结果

### `diffClamp()`

```tsx
static diffClamp(a: Animated, min: number, max: number): AnimatedDiffClamp;
```

创建一个限制在两个值之间的新的 Animated 值。它使用与上一个值的差值，因此即使当前值离边界很远，当值再次开始靠近时它就会开始变化。（`value = clamp(value + diff, min, max)`）。

例如，这对滚动事件很有用，可以在向上滚动时显示导航栏、向下滚动时隐藏它。

### `delay()`

```tsx
static delay(time: number): CompositeAnimation;
```

在给定延迟之后启动动画。

### `sequence()`

```tsx
static sequence(animations: CompositeAnimation[]): CompositeAnimation;
```

按顺序启动一组动画，等待每个动画完成后才启动下一个。如果当前正在运行的动画被停止，后续动画将不会被启动。

### `parallel()`

```tsx
static parallel(
  animations: CompositeAnimation[],
  config?: ParallelConfig
): CompositeAnimation;
```

同时启动一组动画。默认情况下，如果其中一个动画被停止，它们会全部停止。你可以用 `stopTogether` 标志覆盖这一行为。

### `stagger()`

```tsx
static stagger(
  time: number,
  animations: CompositeAnimation[]
): CompositeAnimation;
```

一组动画可以并行（重叠）运行，但会按顺序以依次递增的延迟启动。很适合做拖尾效果。

### `loop()`

```tsx
static loop(
  animation: CompositeAnimation[],
  config?: LoopAnimationConfig
): CompositeAnimation;
```

让给定动画持续循环，每次到达末尾时重置并从头开始。如果子动画设置了 `useNativeDriver: true`，循环不会阻塞 JS 线程。此外，动画运行期间，循环可能会阻止基于 `VirtualizedList` 的组件渲染更多行。你可以在子动画配置中传入 `isInteraction: false` 来修复这一点。

Config 是一个可能包含以下选项的对象：

- `iterations`：动画应循环的次数。默认 `-1`（无限）。

### `event()`

```tsx
static event(
  argMapping: Mapping[],
  config?: EventConfig
): (...args: any[]) => void;
```

接受一组映射，相应地从中提取每个参数的值，然后对映射的输出调用 `setValue`。例如

```tsx
onScroll={Animated.event(
  [{nativeEvent: {contentOffset: {x: this._scrollX}}}],
  {listener: (event: ScrollEvent) => console.log(event)}, // Optional async listener
)}
 ...
onPanResponderMove: Animated.event(
  [
    null, // raw event arg ignored
    {dx: this._panX},
  ], // gestureState arg
  {
    listener: (
      event: GestureResponderEvent,
      gestureState: PanResponderGestureState
    ) => console.log(event, gestureState),
  } // Optional async listener
);
```

Config 是一个可能包含以下选项的对象：

- `listener`：可选的异步监听器。
- `useNativeDriver`：为 true 时使用原生驱动。必填。

### `forkEvent()`

```jsx
static forkEvent(event: AnimatedEvent, listener: Function): AnimatedEvent;
```

用于窥探通过 props 传入的动画事件的高级命令式 API。它允许为已有的 `AnimatedEvent` 添加一个新的 JavaScript 监听器。如果 `animatedEvent` 是 JavaScript 监听器，它会把两个监听器合并为一个；如果 `animatedEvent` 为 null/undefined，它会直接把该 JavaScript 监听器赋值上去。尽可能直接使用值。

### `unforkEvent()`

```jsx
static unforkEvent(event: AnimatedEvent, listener: Function);
```

### `start()`

```tsx
static start(callback?: (result: {finished: boolean}) => void);
```

动画通过在你的动画上调用 start() 来启动。start() 接受一个完成回调，在动画完成时被调用，或者当动画是因为在完成之前被调用了 stop() 而结束时被调用。

**参数：**

| 名称 | 类型 | 必填 | 描述 |
| -------- | --------------------------------------- | -------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| callback | `(result: {finished: boolean}) => void` | 否 | 在动画正常执行完毕后被调用的函数，或当动画是因为在完成之前被调用了 stop() 而结束时被调用的函数 |

带回调的 start 示例：

```tsx
Animated.timing({}).start(({finished}) => );
```

### `stop()`

```tsx
static stop();
```

停止任何正在运行的动画。

### `reset()`

```tsx
static reset();
```

停止任何正在运行的动画，并把值重置为初始值。

## 属性

### `Value`

用于驱动动画的标准值类。通常用 `useAnimatedValue(0);` 初始化，在类组件中则用 `new Animated.Value(0);`。

关于 `Animated.Value` API，你可以在单独的[页面](./animatedvalue.md)上了解更多。

### `ValueXY`

用于驱动 2D 动画（例如平移手势）的二维值类。

关于 `Animated.ValueXY` API，你可以在单独的[页面](./animatedvaluexy.md)上了解更多。

### `Interpolation`

导出以便在 flow 中使用 Interpolation 类型。

### `Node`

导出以便于类型检查。所有动画值都派生自该类。

### `createAnimatedComponent`

让任何 React 组件变得可动画。用于创建 `Animated.View` 等。

### `attachNativeEvent`

把一个动画值附加到视图上某个事件的命令式 API。如果可能，优先使用带 `useNativeDriver: true` 的 `Animated.event`。
