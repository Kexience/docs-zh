---
source_url: https://reactnative.dev/docs/boxshadowvalue
source_hash: sha256:5eb75bac735641b94b92b413a23d3ffcad0d812f66dd25973a2f5374412c5e80
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# BoxShadowValue 对象类型

`BoxShadowValue` 对象由 [`boxShadow`](./view-style-props.md#boxshadow) 样式 prop 使用。它由 2-4 个长度、一个可选颜色和一个可选的 `inset` 布尔值组成。这些值共同定义盒阴影的颜色、位置、尺寸和模糊程度。

## 示例

```js
{
  offsetX: 10,
  offsetY: -3,
  blurRadius: '15px',
  spreadDistance: '10px',
  color: 'red',
  inset: true,
}
```

## 键与值

### `offsetX`

x 轴上的偏移量。可以为正或负。正值表示向右，负值表示向左。

| 类型 | 可选 |
| ---------------- | -------- |
| number \| string | 否 |

### `offsetY`

y 轴上的偏移量。可以为正或负。正值表示向上，负值表示向下。

| 类型 | 可选 |
| ---------------- | -------- |
| number \| string | 否 |

### `blurRadius`

表示[高斯模糊](https://en.wikipedia.org/wiki/Gaussian_blur)算法中所用的半径。值越大阴影越模糊。仅非负值有效。默认值为 0。

| 类型 | 可选 |
| ---------------- | -------- |
| number \| string | 是 |

### `spreadDistance`

阴影扩大或缩小的幅度。正值会扩大阴影，负值会缩小阴影。

| 类型 | 可选 |
| ---------------- | -------- |
| number \| string | 是 |

### `color`

阴影的颜色。默认为 `black`。

| 类型 | 可选 |
| -------------------- | -------- |
| [color](./colors.md) | 是 |

### `inset`

阴影是否为内阴影。内阴影会出现在元素边框盒的内侧而不是外侧。

| 类型 | 可选 |
| ------- | -------- |
| boolean | 是 |

## 使用者

- [`boxShadow`](./view-style-props.md#boxshadow)
