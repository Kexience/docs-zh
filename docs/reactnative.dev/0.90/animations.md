---
source_url: https://reactnative.dev/docs/animations
source_hash: sha256:6b992222ab0c57a375b78dac707646aec725c9042879b65e3d071f4ed6eb1819
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 动画

动画对于创造出色的用户体验非常重要。静止的物体开始移动时必须克服惯性。运动中的物体具有动量，很少会立刻停下。动画让你能在界面中传达物理上可信的运动。

React Native 提供两个互补的动画系统：[`Animated`](./animations.md#animated-api)用于对特定值进行粒度和交互式的控制，[`LayoutAnimation`](./animations.md#layoutanimation-api)用于对全局布局变化做动画。

## `Animated` API

[`Animated`](./animated.md) API 旨在以非常高效的方式简洁地表达各种各样的动画和交互模式。`Animated` 专注于输入与输出之间的声明式关系，中间可以配有可配置的变换，并用 `start`/`stop` 方法控制基于时间的动画执行。

`Animated` 导出六种可动画化的组件类型：`View`、`Text`、`Image`、`ScrollView`、`FlatList` 和 `SectionList`，但你也可以使用 `Animated.createAnimatedComponent()` 创建自己的可动画组件。

例如，一个在挂载时淡入的容器视图可以写成这样：

#### JavaScript

```tsx
import {useEffect, useRef} from 'react';
import {Animated, Text, View} from 'react-native';

const FadeInView = props => {
  const fadeAnim = useRef(new Animated.Value(0)).current; // Initial value for opacity: 0

  useEffect(() => {
    Animated.timing(fadeAnim, {
      toValue: 1,
      duration: 10000,
      useNativeDriver: true,
    }).start();
  }, [fadeAnim]);

  return (
    <Animated.View // Special animatable View
      style={{
        ...props.style,
        opacity: fadeAnim, // Bind opacity to animated value
      }}>
      {props.children}
    </Animated.View>
  );
};

// You can then use your `FadeInView` in place of a `View` in your components:
export default () => {
  return (
    <View
      style={{
        flex: 1,
        alignItems: 'center',
        justifyContent: 'center',
      }}>
      <FadeInView
        style={{
          width: 250,
          height: 50,
          backgroundColor: 'powderblue',
        }}>
        <Text style={{fontSize: 28, textAlign: 'center', margin: 10}}>
          Fading in
        </Text>
      </FadeInView>
    </View>
  );
};
```

#### TypeScript

```tsx
import {useEffect, useRef, type PropsWithChildren, type FC} from 'react';
import {Animated, Text, View, type ViewStyle} from 'react-native';

type FadeInViewProps = PropsWithChildren<{style: ViewStyle}>;

const FadeInView: FC<FadeInViewProps> = props => {
  const fadeAnim = useRef(new Animated.Value(0)).current; // Initial value for opacity: 0

  useEffect(() => {
    Animated.timing(fadeAnim, {
      toValue: 1,
      duration: 10000,
      useNativeDriver: true,
    }).start();
  }, [fadeAnim]);

  return (
    <Animated.View // Special animatable View
      style={{
        ...props.style,
        opacity: fadeAnim, // Bind opacity to animated value
      }}>
      {props.children}
    </Animated.View>
  );
};

// You can then use your `FadeInView` in place of a `View` in your components:
export default () => {
  return (
    <View
      style={{
        flex: 1,
        alignItems: 'center',
        justifyContent: 'center',
      }}>
      <FadeInView
        style={{
          width: 250,
          height: 50,
          backgroundColor: 'powderblue',
        }}>
        <Text style={{fontSize: 28, textAlign: 'center', margin: 10}}>
          Fading in
        </Text>
      </FadeInView>
    </View>
  );
};
```

我们来拆解一下这里发生了什么。在 `FadeInView` 的渲染方法中，用 `useRef` 初始化了一个名为 `fadeAnim` 的新 `Animated.Value`。`View` 上的 opacity 属性被映射到该动画值。在幕后，数值会被提取出来用于设置 opacity。

组件挂载时，opacity 被设为 0。随后，在 `fadeAnim` 这个动画值上启动一个缓动动画，当该值向最终值 1 动画过渡时，每一帧都会更新它的所有依赖映射（在这个例子中只有 opacity）。

这是以一种经过优化的方式完成的，比调用 `setState` 并重新渲染更快。因为整个配置是声明式的，我们将来可以实现更多优化，把配置序列化并在高优先级线程上运行动画。

### 配置动画

动画的可配置性很强。自定义和预定义的缓动函数、延迟、时长、衰减系数、弹簧常量等等，都可以根据动画类型进行调整。

`Animated` 提供多种动画类型，其中最常用的是 [`Animated.timing()`](./animated.md#timing)。它支持使用各种预定义缓动函数之一（或你自己的缓动函数）让值随时间动画。缓动函数在动画中通常用于表达物体的逐渐加速和减速。

默认情况下，`timing` 会使用 easeInOut 曲线，即逐渐加速到全速，然后逐渐减速到停止。你可以通过传入 `easing` 参数来指定不同的缓动函数。也支持自定义 `duration`，甚至在动画开始前加一个 `delay`。

例如，如果我们想创建一个 2 秒长的动画，让物体在移动到最终位置前稍微后撤一下：

```tsx
Animated.timing(this.state.xPosition, {
  toValue: 100,
  easing: Easing.back(),
  duration: 2000,
  useNativeDriver: true,
}).start();
```

查看 `Animated` API 参考的[配置动画](./animated.md#configuring-animations)一节，了解更多内置动画支持的所有配置参数。

### 组合动画

动画可以组合起来，按顺序或并行播放。顺序动画可以在前一个动画结束后立即播放，也可以在指定的延迟后开始。`Animated` API 提供了多个方法，例如 `sequence()` 和 `delay()`，每个方法都接受一个要执行的动画数组，并在需要时自动调用 `start()`/`stop()`。

例如，下面的动画会先滑行到停止，然后在旋转的同时弹回：

```tsx
Animated.sequence([
  // decay, then spring to start and twirl
  Animated.decay(position, {
    // coast to a stop
    velocity: {x: gestureState.vx, y: gestureState.vy}, // velocity from gesture release
    deceleration: 0.997,
    useNativeDriver: true,
  }),
  Animated.parallel([
    // after decay, in parallel:
    Animated.spring(position, {
      toValue: {x: 0, y: 0}, // return to start
      useNativeDriver: true,
    }),
    Animated.timing(twirl, {
      // and twirl
      toValue: 360,
      useNativeDriver: true,
    }),
  ]),
]).start(); // start the sequence group
```

如果其中一个动画被停止或中断，那么该组中的所有其他动画也会被停止。`Animated.parallel` 有一个 `stopTogether` 选项，可以设成 `false` 来禁用此行为。

你可以在 `Animated` API 参考的[组合动画](./animated.md#composing-animations)一节中找到完整的组合方法列表。

### 组合动画值

你可以通过加法、乘法、除法或取模来[组合两个动画值](./animated.md#combining-animated-values)，生成一个新的动画值。

在有些情况下，一个动画值需要取另一个动画值的反值来进行计算。一个例子是对缩放值取反（2x --> 0.5x）：

```tsx
const a = new Animated.Value(1);
const b = Animated.divide(1, a);

Animated.spring(a, {
  toValue: 2,
  useNativeDriver: true,
}).start();
```

### 插值

每个属性都可以先经过一次插值。插值把输入范围映射到输出范围，通常使用线性插值，但也支持缓动函数。默认情况下，它会在给定范围之外外推曲线，但你也可以让它钳制输出值。

把 0-1 范围转换为 0-100 范围的基本映射如下：

```tsx
value.interpolate({
  inputRange: [0, 1],
  outputRange: [0, 100],
});
```

例如，你可能想把自己的 `Animated.Value` 看作从 0 到 1，但把位置从 150px 动画到 0px，把 opacity 从 0 动画到 1。这可以通过把上例中的 `style` 修改成下面这样来实现：

```tsx
  style={{
    opacity: this.state.fadeAnim, // Binds directly
    transform: [{
      translateY: this.state.fadeAnim.interpolate({
        inputRange: [0, 1],
        outputRange: [150, 0]  // 0 : 150, 0.5 : 75, 1 : 0
      }),
    }],
  }}
```

[`interpolate()`](./animatedvalue.md#interpolate)也支持多个范围区段，这在定义死区和其他一些巧妙技巧时很方便。例如，要得到在 -300 处为负值、在 -100 处变为 0、在 0 处回升到 1、在 100 处回落到 0，之后对超出该范围的一切保持 0 的死区关系，你可以这样写：

```tsx
value.interpolate({
  inputRange: [-300, -100, 0, 100, 101],
  outputRange: [300, 0, 1, 0, 0],
});
```

它映射结果如下：

```
Input | Output
------|-------
  -400|    450
  -300|    300
  -200|    150
  -100|      0
   -50|    0.5
     0|      1
    50|    0.5
   100|      0
   101|      0
   200|      0
```

`interpolate()` 也支持映射到字符串，让你既能动画化颜色，也能动画化带单位的值。例如，如果你想动画化旋转，可以这样写：

```tsx
value.interpolate({
  inputRange: [0, 360],
  outputRange: ['0deg', '360deg'],
});
```

`interpolate()` 还支持任意缓动函数，其中许多已在 [`Easing`](./easing.md) 模块中实现。`interpolate()` 对 `outputRange` 的外推行为也是可配置的。你可以通过设置 `extrapolate`、`extrapolateLeft` 或 `extrapolateRight` 选项来设置外推方式。默认值是 `extend`，但你可以使用 `clamp` 来防止输出值超出 `outputRange`。

### 跟踪动态值

动画值还可以跟踪其他值，方法是把动画的 `toValue` 设为另一个动画值而不是普通数字。例如，像 Android 上 Messenger 使用的“聊天头像”动画，可以用 `spring()` 绑定到另一个动画值来实现，也可以用 `timing()` 并配合时长为 0 的 `duration` 来实现刚性跟踪。它们也可以与插值组合使用：

```tsx
Animated.spring(follower, {toValue: leader}).start();
Animated.timing(opacity, {
  toValue: pan.x.interpolate({
    inputRange: [0, 300],
    outputRange: [1, 0],
  }),
  useNativeDriver: true,
}).start();
```

`leader` 和 `follower` 动画值会用 `Animated.ValueXY()` 实现。`ValueXY` 是处理二维交互（例如平移或拖拽）的便捷方式。它是一个基础包装器，内部包含两个 `Animated.Value` 实例以及一些调用它们的辅助函数，使 `ValueXY` 在很多情况下可以无缝替代 `Value`。它让我们能在上例中同时跟踪 x 和 y 值。

### 跟踪手势

手势（例如平移或滚动）以及其他事件，可以使用[`Animated.event`](./animated.md#event)直接映射到动画值。它通过一种结构化的映射语法实现，以便从复杂的事件对象中提取值。第一层是一个数组，用于在多个参数上做映射，该数组中包含嵌套对象。

例如，在处理水平滚动手势时，你会按下面的方式把 `event.nativeEvent.contentOffset.x` 映射到 `scrollX`（一个 `Animated.Value`）：

```tsx
onScroll={Animated.event(
  // scrollX = e.nativeEvent.contentOffset.x
  [{
    nativeEvent: {
      contentOffset: { x: scrollX }
    }
  }],
  {useNativeDriver: true}
)}
```

下面的示例实现了一个水平滚动轮播，其中滚动位置指示器使用 `ScrollView` 中使用的 `Animated.event` 来动画。

#### 带 Animated Event 的 ScrollView 示例

```tsx
import {
  ScrollView,
  Text,
  StyleSheet,
  View,
  Image,
  Animated,
  useWindowDimensions,
  useAnimatedValue,
} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const images = new Array(6).fill(
  'https://images.unsplash.com/photo-1556740749-887f6717d7e4',
);

const App = () => {
  const scrollX = useAnimatedValue(0);

  const {width: windowWidth} = useWindowDimensions();

  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.container}>
        <View style={styles.scrollContainer}>
          <ScrollView
            horizontal={true}
            pagingEnabled
            showsHorizontalScrollIndicator={false}
            onScroll={Animated.event(
              [
                {
                  nativeEvent: {
                    contentOffset: {
                      x: scrollX,
                    },
                  },
                },
              ],
              {useNativeDriver: true},
            )}
            scrollEventThrottle={1}>
            {images.map((image, imageIndex) => {
              return (
                <View
                  style={{width: windowWidth, height: 250}}
                  key={imageIndex}>
                  <View style={styles.card}>
                    <Image
                      source={{uri: image}}
                      style={StyleSheet.absoluteFill}
                    />
                    <View style={styles.textContainer}>
                      <Text style={styles.infoText}>
                        {'Image - ' + imageIndex}
                      </Text>
                    </View>
                  </View>
                </View>
              );
            })}
          </ScrollView>
          <View style={styles.indicatorContainer}>
            {images.map((image, imageIndex) => {
              const width = scrollX.interpolate({
                inputRange: [
                  windowWidth * (imageIndex - 1),
                  windowWidth * imageIndex,
                  windowWidth * (imageIndex + 1),
                ],
                outputRange: [8, 16, 8],
                extrapolate: 'clamp',
              });
              return (
                <Animated.View
                  key={imageIndex}
                  style={[styles.normalDot, {width}]}
                />
              );
            })}
          </View>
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
  scrollContainer: {
    height: 300,
    alignItems: 'center',
    justifyContent: 'center',
  },
  card: {
    flex: 1,
    marginVertical: 4,
    marginHorizontal: 16,
    borderRadius: 5,
    overflow: 'hidden',
    alignItems: 'center',
    justifyContent: 'center',
  },
  textContainer: {
    backgroundColor: 'rgba(0,0,0, 0.7)',
    paddingHorizontal: 24,
    paddingVertical: 8,
    borderRadius: 5,
  },
  infoText: {
    color: 'white',
    fontSize: 16,
    fontWeight: 'bold',
  },
  normalDot: {
    height: 8,
    width: 8,
    borderRadius: 4,
    backgroundColor: 'silver',
    marginHorizontal: 4,
  },
  indicatorContainer: {
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'center',
  },
});

export default App;
```

使用 `PanResponder` 时，可以用下面的代码从 `gestureState.dx` 和 `gestureState.dy` 中提取 x 和 y 位置。我们在数组的第一个位置使用了 `null`，因为我们只关心传给 `PanResponder` 处理器的第二个参数，也就是 `gestureState`。

```tsx
onPanResponderMove={Animated.event(
  [null, // ignore the native event
  // extract dx and dy from gestureState
  // like 'pan.x = gestureState.dx, pan.y = gestureState.dy'
  {dx: pan.x, dy: pan.y}
])}
```

#### 带 Animated Event 的 PanResponder 示例

```tsx
import {useRef} from 'react';
import {Animated, View, StyleSheet, PanResponder, Text} from 'react-native';

const App = () => {
  const pan = useRef(new Animated.ValueXY()).current;
  const panResponder = useRef(
    PanResponder.create({
      onMoveShouldSetPanResponder: () => true,
      onPanResponderMove: Animated.event([null, {dx: pan.x, dy: pan.y}], {
        useNativeDriver: false,
      }),
      onPanResponderRelease: () => {
        Animated.spring(pan, {
          toValue: {x: 0, y: 0},
          useNativeDriver: true,
        }).start();
      },
    }),
  ).current;

  return (
    <View style={styles.container}>
      <Text style={styles.titleText}>Drag & Release this box!</Text>
      <Animated.View
        style={{
          transform: [{translateX: pan.x}, {translateY: pan.y}],
        }}
        {...panResponder.panHandlers}>
        <View style={styles.box} />
      </Animated.View>
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    alignItems: 'center',
    justifyContent: 'center',
  },
  titleText: {
    fontSize: 14,
    lineHeight: 24,
    fontWeight: 'bold',
  },
  box: {
    height: 150,
    width: 150,
    backgroundColor: 'blue',
    borderRadius: 5,
  },
});

export default App;
```

### 响应当前动画值

你可能会注意到，动画过程中并没有明确的方式读取当前值。这是因为由于优化，该值可能只在原生运行时中可知。如果你需要针对当前值运行 JavaScript，有两种方式：

- `spring.stopAnimation(callback)` 会停止动画，并以最终值调用 `callback`。这在做手势过渡时很有用。
- `spring.addListener(callback)` 会在动画运行期间异步调用 `callback`，提供一个较新的值。这对于触发状态变化很有用，例如当用户把滑块拖得更近时将其吸附到新选项；因为与平移这类需要以 60 fps 运行的连续手势相比，这些较大的状态变化对几帧的延迟不那么敏感。

`Animated` 被设计为完全可序列化的，这样动画就能以高性能的方式运行，独立于常规的 JavaScript 事件循环。这确实会影响 API，所以当某些事情做起来比完全同步的系统稍微棘手时，请记住这一点。可以查看 `Animated.Value.addListener`，作为绕过其中某些限制的办法，但请谨慎使用，因为它在将来可能会有性能影响。

### 使用原生驱动

`Animated` API 被设计为可序列化的。通过使用[原生驱动](https://reactnative.dev/blog/2017/02/14/using-native-driver-for-animated)，我们在启动动画之前把关于动画的一切都发送到原生端，让原生代码能在 UI 线程上执行动画，而无需每帧都经过桥。动画一旦启动，即使 JS 线程被阻塞也不会影响动画。

对普通动画使用原生驱动，可以在启动动画时把 `useNativeDriver: true` 设置在动画配置中。没有 `useNativeDriver` 属性的动画出于历史原因默认为 false，但会发出警告（在 TypeScript 中还会有类型检查错误）。

```tsx
Animated.timing(this.state.animatedValue, {
  toValue: 1,
  duration: 500,
  useNativeDriver: true, // <-- Set this to true
}).start();
```

动画值只能与一个驱动兼容，所以如果你在某个值上启动动画时使用了原生驱动，请确保该值上的每个动画也都使用原生驱动。

原生驱动也能与 `Animated.event` 配合使用。这对于跟随滚动位置的动画尤其有用，因为如果没有原生驱动，由于 React Native 的异步特性，动画总是会比手势慢一帧。

```tsx
<Animated.ScrollView // <-- Use the Animated ScrollView wrapper
  onScroll={Animated.event(
    [
      {
        nativeEvent: {
          contentOffset: {y: this.state.animatedValue},
        },
      },
    ],
    {useNativeDriver: true}, // <-- Set this to true
  )}>
  {content}
</Animated.ScrollView>
```

你可以运行 [RNTester 应用](https://github.com/react/react-native/tree/main/packages/rn-tester)，然后加载 Native Animated Example 来查看原生驱动实际效果。你也可以查看[源码](https://github.com/react/react-native/blob/main/packages/rn-tester/js/examples/NativeAnimation/NativeAnimationsExample.js)了解这些示例是如何编写的。

#### 注意事项

原生驱动目前并不支持 `Animated` 能做的一切。主要限制是只能动画化非布局属性：`transform` 和 `opacity` 之类的会生效，但 Flexbox 和位置属性不会。使用 `Animated.event` 时，它只对直接事件生效，不对冒泡事件生效。这意味着它不能与 `PanResponder` 配合，但可以与 `ScrollView#onScroll` 之类的配合。

动画运行时，可能会阻止 `VirtualizedList` 组件渲染更多行。如果你需要在用户滚动列表时运行长时间或循环动画，可以在动画配置中使用 `isInteraction: false` 来避免这个问题。

### 注意事项

使用 `rotateY`、`rotateX` 等变换样式时，请确保变换样式 `perspective` 已就位。目前如果没有它，某些动画在 Android 上可能无法渲染。示例如下。

```tsx
<Animated.View
  style={{
    transform: [
      {scale: this.state.scale},
      {rotateY: this.state.rotateY},
      {perspective: 1000}, // without this line this Animation will not render on Android while working fine on iOS
    ],
  }}
/>
```

### 其他示例

RNTester 应用中有各种使用 `Animated` 的示例：

- [AnimatedGratuitousApp](https://github.com/react/react-native/tree/main/packages/rn-tester/js/examples/AnimatedGratuitousApp)
- [NativeAnimationsExample](https://github.com/react/react-native/blob/main/packages/rn-tester/js/examples/NativeAnimation/NativeAnimationsExample.js)

## `LayoutAnimation` API

`LayoutAnimation` 让你可以全局配置 `create` 和 `update` 动画，这些动画将用于下一次渲染/布局周期中的所有视图。这对于做 Flexbox 布局更新很有用，无需费心测量或计算具体属性来直接对它们做动画；当布局变化可能影响祖先元素时尤其有用，例如一个“查看更多”的展开同时会增大父元素尺寸并把下面的一行推下去，否则就需要各组件之间显式协调才能让它们同步动画。

请注意，尽管 `LayoutAnimation` 非常强大且相当有用，但它提供的控制远少于 `Animated` 和其他动画库，所以如果你无法让 `LayoutAnimation` 实现你想要的效果，可能需要换用其他方式。

请注意，要在 **Android** 上让它生效，需要通过 `UIManager` 设置以下标志：

```tsx
UIManager.setLayoutAnimationEnabledExperimental(true);
```

```tsx
import {useState} from 'react';
import {
  NativeModules,
  LayoutAnimation,
  Text,
  TouchableOpacity,
  StyleSheet,
  View,
} from 'react-native';

const {UIManager} = NativeModules;

UIManager.setLayoutAnimationEnabledExperimental &&
  UIManager.setLayoutAnimationEnabledExperimental(true);

export default function App() {
  const [state, setState] = useState({
    w: 100,
    h: 100,
  });

  const onPress = () => {
    // Animate the update
    LayoutAnimation.spring();
    setState({w: state.w + 15, h: state.h + 15});
  };

  return (
    <View style={styles.container}>
      <View style={[styles.box, {width: state.w, height: state.h}]} />
      <TouchableOpacity onPress={onPress}>
        <View style={styles.button}>
          <Text style={styles.buttonText}>Press me!</Text>
        </View>
      </TouchableOpacity>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    alignItems: 'center',
    justifyContent: 'center',
  },
  box: {
    width: 200,
    height: 200,
    backgroundColor: 'red',
  },
  button: {
    backgroundColor: 'black',
    paddingHorizontal: 20,
    paddingVertical: 15,
    marginTop: 15,
  },
  buttonText: {
    color: '#fff',
    fontWeight: 'bold',
  },
});
```

这个示例使用的是预设值，你可以按需自定义动画，更多信息请参见 [LayoutAnimation.js](https://github.com/react/react-native/blob/main/packages/react-native/Libraries/LayoutAnimation/LayoutAnimation.js)。

## 补充说明

### `requestAnimationFrame`

`requestAnimationFrame` 是浏览器提供的一个 polyfill，你可能对它有印象。它只接受一个函数作为参数，并在下一次重绘之前调用该函数。它是动画的基本构建模块，是所有基于 JavaScript 的动画 API 的基础。一般来说，你不应该需要自己调用它——动画 API 会为你管理帧更新。

### `setNativeProps`

正如[直接操作一节](legacy/direct-manipulation.md)所述，`setNativeProps` 让我们可以直接修改由原生支持的组件（即真正由原生视图支持的组件，与组合组件不同）的属性，而无需 `setState` 并重新渲染组件树。

我们可以在 Rebound 示例中使用它来更新缩放——如果我们要更新的组件嵌套很深且没有用 `shouldComponentUpdate` 做过优化，这可能会有所帮助。

如果你发现动画掉帧（表现低于 60 帧每秒），可以考虑使用 `setNativeProps` 或 `shouldComponentUpdate` 来优化它们。或者你可以[使用 useNativeDriver 选项](https://reactnative.dev/blog/2017/02/14/using-native-driver-for-animated)在 UI 线程而不是 JavaScript 线程上运行动画。你可能还想把任何计算密集的工作推迟到 JS 线程空闲时（例如使用 `requestIdleCallback`）。你可以使用应用内开发者菜单（Dev Menu）中的“FPS Monitor”工具监视帧率。
