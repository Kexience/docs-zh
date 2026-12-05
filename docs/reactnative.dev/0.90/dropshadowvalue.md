---
source_url: https://reactnative.dev/docs/dropshadowvalue
source_hash: sha256:5e9dc566fcd5fb0e5cc67fcb147cc5b93c372a626bcb5101279506b59f61e099
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# DropShadowValue 对象类型

`DropShadowValue` 对象由 [`filter`](./view-style-props.md#filter) 样式 prop 用于 `dropShadow` 函数。它由 2 个或 3 个长度值以及一个可选的颜色组成。这些值共同定义了投影的颜色、位置和模糊程度。

## 示例

```js
{
  offsetX: 10,
  offsetY: -3,
  standardDeviation: '15px',
  color: 'blue',
}
```

## 键与值

### `offsetX`

x 轴上的偏移量。可以为正或负。正值表示向右，负值表示向左。

| 类型             | 是否可选 |
| ---------------- | -------- |
| number \| string | No       |

### `offsetY`

y 轴上的偏移量。可以为正或负。正值表示向上，负值表示向下。

| 类型             | 是否可选 |
| ---------------- | -------- |
| number \| string | No       |

### `standardDeviation`

表示 [高斯模糊](https://en.wikipedia.org/wiki/Gaussian_blur)算法中使用的标准差。值越大，阴影越模糊。只有非负值有效。默认值为 0。

| 类型             | 是否可选 |
| ---------------- | -------- |
| number \| string | Yes      |

### `color`

阴影的颜色。默认值为 `black`。

| 类型                 | 是否可选 |
| -------------------- | -------- |
| [color](./colors.md) | Yes      |

## 使用者

- [`filter`](./view-style-props.md#filter)
