---
source_url: https://reactnative.dev/docs/animatedvalue
source_hash: sha256:25653c1ecf0fcebbaf2e1e8e0bec4aaafac402a3b13417b48164a93ca233e0a9
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# Animated.Value

用于驱动动画的标准值。一个 `Animated.Value` 可以以同步的方式驱动多个属性，但同一时间只能由一个机制驱动。使用新机制（例如开始一个新动画，或调用 `setValue`）会停止之前的所有机制。

通常在类组件中用 `useAnimatedValue(0);` 或 `new Animated.Value(0);` 初始化。

# 参考

## 方法

### `setValue()`

```tsx
setValue(value: number);
```

直接设置该值。这会停止在该值上运行的所有动画，并更新所有绑定的属性。

**参数：**

| 名称  | 类型   | 是否必填 | 描述 |
| ----- | ------ | -------- | ---- |
| value | number | Yes      | 值   |

### `setOffset()`

```tsx
setOffset(offset: number);
```

设置一个偏移量，它会被叠加到所设置的任何值之上，无论是通过 `setValue`、动画还是 `Animated.event`。这对于补偿诸如平移手势的起点之类的场景很有用。

**参数：**

| 名称   | 类型   | 是否必填 | 描述     |
| ------ | ------ | -------- | -------- |
| offset | number | Yes      | 偏移值   |

### `flattenOffset()`

```tsx
flattenOffset();
```

把偏移值合并到基础值中，并把偏移重置为零。该值的最终输出保持不变。

### `extractOffset()`

```tsx
extractOffset();
```

把偏移值设为基础值，并把基础值重置为零。该值的最终输出保持不变。

### `addListener()`

```tsx
addListener(callback: (state: {value: number}) => void): string;
```

为该值添加一个异步监听器，以便你能观察来自动画的更新。这很有用，因为无法同步读取该值，因为它可能由原生驱动。

返回一个字符串，作为该监听器的标识符。

**参数：**

| 名称     | 类型     | 是否必填 | 描述                                                                                   |
| -------- | -------- | -------- | -------------------------------------------------------------------------------------- |
| callback | function | Yes      | 回调函数，它会收到一个对象，其中的 `value` 键被设为新的值。                            |

### `removeListener()`

```tsx
removeListener(id: string);
```

取消注册一个监听器。`id` 参数应与之前由 `addListener()` 返回的标识符一致。

**参数：**

| 名称 | 类型   | 是否必填 | 描述                       |
| ---- | ------ | -------- | -------------------------- |
| id   | string | Yes      | 正在移除的监听器的 Id。    |

### `removeAllListeners()`

```tsx
removeAllListeners();
```

移除所有已注册的监听器。

### `stopAnimation()`

```tsx
stopAnimation(callback?: (value: number) => void);
```

停止任何正在运行的动画或跟踪。`callback` 会在停止动画后以最终值被调用，这对于更新 state 以使动画位置与布局匹配很有用。

**参数：**

| 名称     | 类型     | 是否必填 | 描述                             |
| -------- | -------- | -------- | -------------------------------- |
| callback | function | No       | 会收到最终值的函数。             |

### `resetAnimation()`

```tsx
resetAnimation(callback?: (value: number) => void);
```

停止任何动画并把该值重置为其原始值。

**参数：**

| 名称     | 类型     | 是否必填 | 描述                             |
| -------- | -------- | -------- | -------------------------------- |
| callback | function | No       | 会收到原始值的函数。             |

### `interpolate()`

```tsx
interpolate(config: InterpolationConfigType);
```

在更新属性之前对该值进行插值，例如把 0-1 映射为 0-10。

见 `AnimatedInterpolation.js`

**参数：**

| 名称   | 类型   | 是否必填 | 描述       |
| ------ | ------ | -------- | ---------- |
| config | object | Yes      | 见下文。   |

`config` 对象由以下键组成：

- `inputRange`：一个数字数组
- `outputRange`：一个数字或字符串数组
- `easing`（可选）：一个函数，给定一个输入数字返回一个数字
- `extrapolate`（可选）：一个字符串，例如 'extend'、'identity' 或 'clamp'
- `extrapolateLeft`（可选）：一个字符串，例如 'extend'、'identity' 或 'clamp'
- `extrapolateRight`（可选）：一个字符串，例如 'extend'、'identity' 或 'clamp'

### `animate()`

```tsx
animate(animation, callback);
```

通常只在内部使用，但也可以由自定义的 Animation 类使用。

**参数：**

| 名称      | 类型      | 是否必填 | 描述                |
| --------- | --------- | -------- | ------------------- |
| animation | Animation | Yes      | 见 `Animation.js`。 |
| callback  | function  | Yes      | 回调函数。          |
