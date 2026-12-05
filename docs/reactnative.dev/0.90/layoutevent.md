---
source_url: https://reactnative.dev/docs/layoutevent
source_hash: sha256:19d651b23df169b4bfd42982d43a016dde2167930f1bc3042dc5d9fdc5bb8403
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# LayoutEvent 对象类型

`LayoutEvent` 对象会作为组件布局变化的结果在回调中返回，例如 [View](./view.md) 组件中的 `onLayout`。

## 示例

```js
{
    layout: {
        width: 520,
        height: 70.5,
        x: 0,
        y: 42.5
    },
    target: 1127
}
```

## 键与值

### `height`

布局变化后组件的高度。

| 类型   | 可选 |
| ------ | ---- |
| number | 否   |

### `width`

布局变化后组件的宽度。

| 类型   | 可选 |
| ------ | ---- |
| number | 否   |

### `x`

组件在父组件内部的 X 坐标。

| 类型   | 可选 |
| ------ | ---- |
| number | 否   |

### `y`

组件在父组件内部的 Y 坐标。

| 类型   | 可选 |
| ------ | ---- |
| number | 否   |

### `target`

接收该 LayoutEvent 的元素的节点 id。

| 类型                        | 可选 |
| --------------------------- | ---- |
| number、`null`、`undefined` | 否   |

## 使用方

- [`Image`](./image.md)
- [`Pressable`](./pressable.md)
- [`ScrollView`](./scrollview.md)
- [`Text`](./text.md)
- [`TextInput`](./textinput.md)
- [`TouchableWithoutFeedback`](./touchablewithoutfeedback.md)
- [`View`](./view.md)
