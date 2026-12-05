---
source_url: https://reactnative.dev/docs/animatedvaluexy
source_hash: sha256:27688927ad793d9a529eba5ae9cb649556ba185aa98bd26cd9a12a88c85bd476
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# Animated.ValueXY

用于驱动 2D 动画（例如平移手势）的 2D 值。API 与普通的 [`Animated.Value`](./animatedvalue.md) 几乎相同，但支持多路复用。底层包含两个常规的 `Animated.Value`。

## 示例

```tsx
import {useRef} from 'react';
import {Animated, PanResponder, StyleSheet} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const DraggableView = () => {
  const pan = useRef(new Animated.ValueXY()).current;

  const panResponder = PanResponder.create({
    onStartShouldSetPanResponder: () => true,
    onPanResponderMove: Animated.event(
      [
        null,
        {
          dx: pan.x, // x,y are Animated.Value
          dy: pan.y,
        },
      ],
      {useNativeDriver: false},
    ),
    onPanResponderRelease: () => {
      Animated.spring(
        pan, // Auto-multiplexed
        {toValue: {x: 0, y: 0}, useNativeDriver: true}, // Back to zero
      ).start();
    },
  });

  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.container}>
        <Animated.View
          {...panResponder.panHandlers}
          style={[pan.getLayout(), styles.box]}
        />
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
  },
  box: {
    backgroundColor: '#61dafb',
    width: 80,
    height: 80,
    borderRadius: 4,
  },
});

export default DraggableView;
```

# 参考

## 方法

### `setValue()`

```tsx
setValue(value: {x: number; y: number});
```

直接设置该值。这会停止在该值上运行的任何动画，并更新所有绑定的属性。

**参数：**

| 名称  | 类型                     | 是否必填 | 说明   |
| ----- | ------------------------ | -------- | ------ |
| value | `{x: number; y: number}` | 是       | 值     |

### `setOffset()`

```tsx
setOffset(offset: {x: number; y: number});
```

设置一个偏移量，它会在所设置的任何值之上生效，无论该值来自 `setValue`、动画还是 `Animated.event`。适用于补偿平移手势起点这类情况。

**参数：**

| 名称   | 类型                     | 是否必填 | 说明       |
| ------ | ------------------------ | -------- | ---------- |
| offset | `{x: number; y: number}` | 是       | 偏移量值   |

### `flattenOffset()`

```tsx
flattenOffset();
```

把偏移量值合并到基础值中，并把偏移量重置为零。该值的最终输出不变。

### `extractOffset()`

```tsx
extractOffset();
```

把偏移量值设为基础值，并把基础值重置为零。该值的最终输出不变。

### `addListener()`

```tsx
addListener(callback: (value: {x: number; y: number}) => void);
```

给该值添加一个异步监听器，以便观察来自动画的更新。这很有用，因为无法同步读取该值 —— 它可能由原生侧驱动。

返回一个字符串，作为该监听器的标识符。

**参数：**

| 名称     | 类型     | 是否必填 | 说明                                                       |
| -------- | -------- | -------- | ---------------------------------------------------------- |
| callback | function | 是       | 回调函数，会收到一个对象，其中 `value` 键被设为新的值。    |

### `removeListener()`

```tsx
removeListener(id: string);
```

注销一个监听器。`id` 参数应与之前 `addListener()` 返回的标识符一致。

**参数：**

| 名称 | 类型   | 是否必填 | 说明                       |
| ---- | ------ | -------- | -------------------------- |
| id   | string | 是       | 要移除的监听器的 id。      |

### `removeAllListeners()`

```tsx
removeAllListeners();
```

移除所有已注册的监听器。

### `stopAnimation()`

```tsx
stopAnimation(callback?: (value: {x: number; y: number}) => void);
```

停止任何正在运行的动画或跟踪。停止动画后，`callback` 会以最终值被调用，这对于更新 state 使动画位置与布局一致很有用。

**参数：**

| 名称     | 类型     | 是否必填 | 说明                           |
| -------- | -------- | -------- | ------------------------------ |
| callback | function | 否       | 会收到最终值的函数。           |

### `resetAnimation()`

```tsx
resetAnimation(callback?: (value: {x: number; y: number}) => void);
```

停止任何动画并把该值重置为原始值。

**参数：**

| 名称     | 类型     | 是否必填 | 说明                           |
| -------- | -------- | -------- | ------------------------------ |
| callback | function | 否       | 会收到原始值的函数。           |

### `getLayout()`

```tsx
getLayout(): {left: Animated.Value, top: Animated.Value};
```

把 `{x, y}` 转换为 `{left, top}` 以便在样式中使用，例如

```tsx
style={this.state.anim.getLayout()}
```

### `getTranslateTransform()`

```tsx
getTranslateTransform(): [
  {translateX: Animated.Value},
  {translateY: Animated.Value},
];
```

把 `{x, y}` 转换为可用的平移变换，例如

```tsx
style={{
  transform: this.state.anim.getTranslateTransform()
}}
```
