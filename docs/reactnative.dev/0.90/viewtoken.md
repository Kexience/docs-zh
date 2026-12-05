---
source_url: https://reactnative.dev/docs/viewtoken
source_hash: sha256:c25570664b96d3e384d5906285889a2ae127bdc2a2bd1050668958607735ed29
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# ViewToken 对象类型

`ViewToken` 对象会作为 `onViewableItemsChanged` 回调中的属性之一返回（例如在 [FlatList](./flatlist.md) 组件中）。它由 [`ViewabilityHelper.js`](https://github.com/react/react-native/blob/main/packages/react-native/Libraries/Lists/ViewabilityHelper.js) 导出。

## 示例

```js
{
  item: {key: "key-12"},
  key: "key-12",
  index: 11,
  isViewable: true
}
```

## 键与值

### `index`

分配给数据元素的唯一数字标识。

当可见元素不是数据数组中的条目时，该属性可能为 `null`，例如 [`SectionList`](./sectionlist.md) 中的分节标题或分节页脚变为可见时。

| 类型   | 可选 |
| ------ | ---- |
| number | 是   |

### `isViewable`

指明列表元素是否至少有一部分在视口中可见。

| 类型    | 可选 |
| ------- | ---- |
| boolean | 否   |

### `item`

条目数据

| 类型 | 可选 |
| ---- | ---- |
| any  | 否   |

### `key`

分配给数据元素并被提取到顶层的键标识。

| 类型   | 可选 |
| ------ | ---- |
| string | 否   |

### `section`

与 `SectionList` 一起使用时，表示条目所属分节的数据。

| 类型 | 可选 |
| ---- | ---- |
| any  | 是   |

## 使用方

- [`FlatList`](./flatlist.md)
- [`SectionList`](./sectionlist.md)
- [`VirtualizedList`](./virtualizedlist.md)
