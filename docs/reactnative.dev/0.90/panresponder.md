---
source_url: https://reactnative.dev/docs/panresponder
source_hash: sha256:fec8395ed67e28c06aa5c957d0f51797e0b9f1955328c841f9916ed33ff289e4
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# PanResponder

`PanResponder` 把多个触摸协调为单个手势。它让单点触摸手势对额外的触摸具有韧性，也可以用来识别基本的多点触摸手势。

默认情况下，`PanResponder` 持有一个交互句柄，以阻止长时间运行的 JS 事件打断正在进行的手势。

它提供了对[手势响应者系统](./gesture-responder-system.md)所提供的响应者处理器的可预测包装。对于每个处理器，它在原生事件对象之外还提供一个新的 `gestureState` 对象：

```
onPanResponderMove: (event, gestureState) => {}
```

原生事件是一个合成触摸事件，形式为 [PressEvent](./pressevent.md)。

`gestureState` 对象包含以下内容：

- `stateID` - gestureState 的 ID，只要屏幕上至少有一个触摸就保持不变
- `moveX` - 最近移动的触摸的最新屏幕坐标
- `moveY` - 最近移动的触摸的最新屏幕坐标
- `x0` - 响应者授权（grant）时的屏幕坐标
- `y0` - 响应者授权（grant）时的屏幕坐标
- `dx` - 自触摸开始以来手势累积的距离
- `dy` - 自触摸开始以来手势累积的距离
- `vx` - 手势的当前速度
- `vy` - 手势的当前速度
- `numberActiveTouches` - 当前屏幕上的触摸数量

## 使用模式

```tsx
const ExampleComponent = () => {
  const panResponder = useRef(
    PanResponder.create({
      // Ask to be the responder:
      onStartShouldSetPanResponder: (evt, gestureState) => true,
      onStartShouldSetPanResponderCapture: (evt, gestureState) =>
        true,
      onMoveShouldSetPanResponder: (evt, gestureState) => true,
      onMoveShouldSetPanResponderCapture: (evt, gestureState) =>
        true,

      onPanResponderGrant: (evt, gestureState) => {
        // The gesture has started. Show visual feedback so the user knows
        // what is happening!
        // gestureState.d{x,y} will be set to zero now
      },
      onPanResponderMove: (evt, gestureState) => {
        // The most recent move distance is gestureState.move{X,Y}
        // The accumulated gesture distance since becoming responder is
        // gestureState.d{x,y}
      },
      onPanResponderTerminationRequest: (evt, gestureState) =>
        true,
      onPanResponderRelease: (evt, gestureState) => {
        // The user has released all touches while this view is the
        // responder. This typically means a gesture has succeeded
      },
      onPanResponderTerminate: (evt, gestureState) => {
        // Another component has become the responder, so this gesture
        // should be cancelled
      },
      onShouldBlockNativeResponder: (evt, gestureState) => {
        // Returns whether this component should block native components from becoming the JS
        // responder. Returns true by default. Is currently only supported on android.
        return true;
      },
    }),
  ).current;

  return <View {...panResponder.panHandlers} />;
};
```

## 示例

`PanResponder` 可与 `Animated` API 配合，帮助在 UI 中构建复杂手势。下面的示例包含一个可以在屏幕上自由拖拽的动画 `View` 组件

```tsx
import {useRef} from 'react';
import {Animated, View, StyleSheet, PanResponder, Text} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const App = () => {
  const pan = useRef(new Animated.ValueXY()).current;

  const panResponder = useRef(
    PanResponder.create({
      onMoveShouldSetPanResponder: () => true,
      onPanResponderMove: Animated.event([null, {dx: pan.x, dy: pan.y}], {
        useNativeDriver: false,
      }),
      onPanResponderRelease: () => {
        pan.extractOffset();
      },
    }),
  ).current;

  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.container}>
        <Text style={styles.titleText}>Drag this box!</Text>
        <Animated.View
          style={{
            transform: [{translateX: pan.x}, {translateY: pan.y}],
          }}
          {...panResponder.panHandlers}>
          <View style={styles.box} />
        </Animated.View>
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

试试 [RNTester 中的 PanResponder 示例](https://github.com/react/react-native/blob/main/packages/rn-tester/js/examples/PanResponder/PanResponderExample.js)。

# 参考

## 方法

### `create()`

```tsx
static create(config: PanResponderCallbacks): PanResponderInstance;
```

**参数：**

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| config Required | object | 见下文 |

`config` 对象提供了所有响应者回调的增强版本，它们不仅提供 [`PressEvent`](./pressevent.md)，还提供 `PanResponder` 手势 state，做法是在每个典型的 `onResponder*` 回调中把 `Responder` 这个词替换为 `PanResponder`。例如，`config` 对象看起来会是：

- `onMoveShouldSetPanResponder: (e, gestureState) => {...}`
- `onMoveShouldSetPanResponderCapture: (e, gestureState) => {...}`
- `onStartShouldSetPanResponder: (e, gestureState) => {...}`
- `onStartShouldSetPanResponderCapture: (e, gestureState) => {...}`
- `onPanResponderReject: (e, gestureState) => {...}`
- `onPanResponderGrant: (e, gestureState) => {...}`
- `onPanResponderStart: (e, gestureState) => {...}`
- `onPanResponderEnd: (e, gestureState) => {...}`
- `onPanResponderRelease: (e, gestureState) => {...}`
- `onPanResponderMove: (e, gestureState) => {...}`
- `onPanResponderTerminate: (e, gestureState) => {...}`
- `onPanResponderTerminationRequest: (e, gestureState) => {...}`
- `onShouldBlockNativeResponder: (e, gestureState) => {...}`

一般来说，对于有捕获等价物的事件，我们会在捕获阶段更新一次 gestureState，并在冒泡阶段也使用它。

请小心使用 `onStartShould*` 回调。它们只反映冒泡/捕获到该节点的 start/end 事件更新后的 `gestureState`。一旦该节点成为响应者，你就可以依赖每个 start/end 事件都被该手势处理，且 `gestureState` 会被相应地更新。(numberActiveTouches) 可能不完全准确，除非你就是响应者。
