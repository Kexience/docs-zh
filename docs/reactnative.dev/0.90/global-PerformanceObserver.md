---
source_url: https://reactnative.dev/docs/global-PerformanceObserver
source_hash: sha256:b25e205f082cc68d10989786809e3b47660bd38f766e6d87dfe17c9906df2300
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# PerformanceObserver

全局 [`PerformanceObserver`](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserver) 类，定义见 Web 规范。

## 示例

```ts
const observer = new PerformanceObserver(
  (list, observer, options) => {
    for (const entry of list.getEntries()) {
      console.log(
        'Received entry with type',
        entry.entryType,
        'and name',
        entry.name,
        'that started at',
        entry.startTime,
        'and took',
        entry.duration,
        'ms',
      );
    }
  },
);

observer.observe({entryTypes: ['mark', 'measure']});
```

# 参考

## 构造函数

### `PerformanceObserver()`

见 [MDN 文档](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserver/PerformanceObserver)。

## 静态属性

### `supportedEntryTypes`

见 [MDN 文档](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserver/supportedEntryTypes)。

返回 `['mark', 'measure', 'event', 'longtask', 'resource']`。

## 实例方法

### `observe()`

见 [MDN 文档](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserver/observe)。

### `disconnect()`

见 [MDN 文档](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserver/disconnect)。
