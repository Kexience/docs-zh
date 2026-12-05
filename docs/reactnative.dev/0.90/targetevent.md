---
source_url: https://reactnative.dev/docs/targetevent
source_hash: sha256:1b7c8d008e768b5ac7ea48ee75850b3f232f7bbc7ae5531bcfd3c905aae88588
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# TargetEvent 对象类型

`TargetEvent` 对象会作为焦点变化的结果在回调中返回，例如 [TextInput](./textinput.md) 组件中的 `onFocus` 或 `onBlur`。

## 示例

```
{
    target: 1127
}
```

## 键与值

### `target`

接收该 TargetEvent 的元素的节点 id。

| 类型                        | 可选 |
| --------------------------- | ---- |
| number、`null`、`undefined` | 否   |

## 使用方

- [`TextInput`](./textinput.md)
- [`TouchableWithoutFeedback`](./touchablewithoutfeedback.md)
