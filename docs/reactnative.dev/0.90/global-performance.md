---
source_url: https://reactnative.dev/docs/global-performance
source_hash: sha256:dac03ac70c212d90e10229c8a6abb145850d4010885c1356422c351d48003885
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# performance

全局 [`performance`](https://developer.mozilla.org/en-US/docs/Web/API/Window/performance) 对象，如 Web 规范中所定义。

# 参考

## 实例属性

### `eventCounts`

参见 [MDN 中的文档](https://developer.mozilla.org/en-US/docs/Web/API/Performance/eventCounts)。

### `memory`

参见 [MDN 中的文档](https://developer.mozilla.org/en-US/docs/Web/API/Performance/memory)。

### `rnStartupTiming` ⚠️

:::warning[非标准]
这是 React Native 特有的扩展。
:::

提供应用启动时间的信息。

```ts
get rnStartupTiming(): ReactNativeStartupTiming;
```

`ReactNativeStartupTiming` 接口提供以下字段：

| 名称 | 类型 | 描述 |
| ---------------------------------------- | -------------- | --------------------------------------------------------- |
| `startTime` | number \| void | React Native 运行时初始化开始的时间。 |
| `executeJavaScriptBundleEntryPointStart` | number \| void | 应用 bundle 开始执行的时间。 |
| `endTime` | number \| void | React Native 运行时完全初始化完成的时间。 |

### `timeOrigin`

:::warning[部分支持]
提供的是从 UNIX 纪元到系统启动的毫秒数，而不是从 UNIX 纪元到应用启动的毫秒数。
:::

参见 [MDN 中的文档](https://developer.mozilla.org/en-US/docs/Web/API/Performance/timeOrigin)。

## 实例方法

### `clearMarks()`

参见 [MDN 中的文档](https://developer.mozilla.org/en-US/docs/Web/API/Performance/clearMarks)。

### `clearMeasures()`

参见 [MDN 中的文档](https://developer.mozilla.org/en-US/docs/Web/API/Performance/clearMeasures)。

### `getEntries()`

参见 [MDN 中的文档](https://developer.mozilla.org/en-US/docs/Web/API/Performance/getEntries)。

### `getEntriesByName()`

参见 [MDN 中的文档](https://developer.mozilla.org/en-US/docs/Web/API/Performance/getEntriesByName)。

### `getEntriesByType()`

参见 [MDN 中的文档](https://developer.mozilla.org/en-US/docs/Web/API/Performance/getEntriesByType)。

### `mark()`

参见 [MDN 中的文档](https://developer.mozilla.org/en-US/docs/Web/API/Performance/mark)。

### `measure()`

参见 [MDN 中的文档](https://developer.mozilla.org/en-US/docs/Web/API/Performance/measure)。

### `now()`

:::warning[部分支持]
提供的是从系统启动开始的毫秒数，而不是从应用启动开始的毫秒数。
:::

参见 [MDN 中的文档](https://developer.mozilla.org/en-US/docs/Web/API/Performance/now)。
