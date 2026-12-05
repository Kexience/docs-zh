---
source_url: https://reactnative.dev/docs/global-console
source_hash: sha256:f3a8a1d90bca46262c6f7539950a4f18008e33f8b0eee4a743b99fcd642eba46
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# console

:::warning
🚧 本页面仍在建设中，因此更多信息请参考 [MDN 文档](https://developer.mozilla.org/en-US/docs/Web/API/console)。
:::

Web 规范中定义的全局 `console` 对象。

## 方法

### `timeStamp()`

```tsx
console.timeStamp(
  label: string,
  start?: string | number,
  end?: string | number,
  trackName?: string,
  trackGroup?: string,
  color?: DevToolsColor
): void;
```

`console.timeStamp` API 允许你在 Performance 面板的时间线中添加自定义的时间记录。

**参数：**

| 名称       | 类型               | 是否必填 | 描述                                                                                                                                                                                                                                                                               |
| ---------- | ------------------ | -------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| label      | `string`           | Yes      | 该时间记录的标签。                                                                                                                                                                                                                                                                 |
| start      | `string \| number` | No       | 如果是字符串，则为之前用 `console.timeStamp` 记录的时间戳名称。如果是数字，则为 [DOMHighResTimeStamp](https://developer.mozilla.org/en-US/docs/Web/API/DOMHighResTimeStamp)，例如来自 `performance.now()`。如果未定义，则使用当前时间。                                            |
| end        | `string \| number` | No       | 如果是字符串，则为之前用 `console.timeStamp` 记录的时间戳名称。如果是数字，则为 [DOMHighResTimeStamp](https://developer.mozilla.org/en-US/docs/Web/API/DOMHighResTimeStamp)，例如来自 `performance.now()`。如果未定义，则使用当前时间。                                            |
| trackName  | `string`           | No       | 自定义轨道的名称。                                                                                                                                                                                                                                                                 |
| trackGroup | `string`           | No       | 轨道组的名称。                                                                                                                                                                                                                                                                     |
| color      | `DevToolsColor`    | No       | 该记录的颜色。                                                                                                                                                                                                                                                                     |

```tsx
type DevToolsColor =
  | 'primary'
  | 'primary-light'
  | 'primary-dark'
  | 'secondary'
  | 'secondary-light'
  | 'secondary-dark'
  | 'tertiary'
  | 'tertiary-light'
  | 'tertiary-dark'
  | 'warning'
  | 'error';
```
