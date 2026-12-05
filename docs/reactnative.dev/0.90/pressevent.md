---
source_url: https://reactnative.dev/docs/pressevent
source_hash: sha256:d30e49aeb1eb644e09a2b4b4284936c8faae4f3872f8a50802dbec76c3fd1994
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# PressEvent 对象类型

用户按下交互后，回调中会返回 `PressEvent` 对象，例如 [Button](./button.md) 组件中的 `onPress`。

## 示例

```js
{
    changedTouches: [PressEvent],
    identifier: 1,
    locationX: 8,
    locationY: 4.5,
    pageX: 24,
    pageY: 49.5,
    target: 1127,
    timestamp: 85131876.58868201,
    touches: []
}
```

## 键与值

### `changedTouches`

自上一个事件以来所有发生变化的 PressEvent 组成的数组。

| 类型                | 是否可选 |
| ------------------- | -------- |
| PressEvents 数组    | 否       |

### `force` （iOS）

3D Touch 按下时使用的力度大小。返回 `0.0` 到 `1.0` 范围内的浮点值。

| 类型   | 是否可选 |
| ------ | -------- |
| number | 是       |

### `identifier`

分配给该事件的唯一数字标识符。

| 类型   | 是否可选 |
| ------ | -------- |
| number | 否       |

### `locationX`

触摸原点在可触摸区域内的 X 坐标（相对于该元素）。

| 类型   | 是否可选 |
| ------ | -------- |
| number | 否       |

### `locationY`

触摸原点在可触摸区域内的 Y 坐标（相对于该元素）。

| 类型   | 是否可选 |
| ------ | -------- |
| number | 否       |

### `pageX`

触摸原点在屏幕上的 X 坐标（相对于根视图）。

| 类型   | 是否可选 |
| ------ | -------- |
| number | 否       |

### `pageY`

触摸原点在屏幕上的 Y 坐标（相对于根视图）。

| 类型   | 是否可选 |
| ------ | -------- |
| number | 否       |

### `target`

接收该 PressEvent 的元素的节点 id。

| 类型                        | 是否可选 |
| --------------------------- | -------- |
| number、`null`、`undefined` | 否       |

### `timestamp`

PressEvent 发生时的时间戳值。该值以毫秒为单位。

| 类型   | 是否可选 |
| ------ | -------- |
| number | 否       |

### `touches`

当前屏幕上所有 PressEvent 组成的数组。

| 类型                | 是否可选 |
| ------------------- | -------- |
| PressEvents 数组    | 否       |

## 使用方

- [`Button`](./button.md)
- [`PanResponder`](./panresponder.md)
- [`Pressable`](./pressable.md)
- [`ScrollView`](./scrollview.md)
- [`Text`](./text.md)
- [`TextInput`](./textinput.md)
- [`TouchableHighlight`](./touchablenativefeedback.md)
- [`TouchableOpacity`](./touchablewithoutfeedback.md)
- [`TouchableNativeFeedback`](./touchablenativefeedback.md)
- [`TouchableWithoutFeedback`](./touchablewithoutfeedback.md)
- [`View`](./view.md)
