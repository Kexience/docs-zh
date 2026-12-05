---
source_url: https://reactnative.dev/docs/global-intersectionobserverentry
source_hash: sha256:e5544e49270152621d74bca61e311d079b8a1cd41b1d2988b6f8aacbc920eb37
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# IntersectionObserverEntry 🧪

:::tip[Canary 🧪]

**该 API 目前仅在 React Native 的 Canary 和 Experimental 渠道中可用。**

如果你想试用，请在应用中[启用 Canary 渠道](./release-levels.md)。

:::

Web 规范中定义的 [`IntersectionObserverEntry`](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry) 接口。它描述在某个特定变化时刻，目标元素与其根容器之间的相交情况。

`IntersectionObserverEntry` 的实例会通过 `entries` 参数传递给 [`IntersectionObserver`](./global-intersectionobserver.md) 回调。

# 参考

## 实例属性

### `boundingClientRect`

见 [MDN 中的文档](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/boundingClientRect)。

以 `DOMRectReadOnly` 形式返回目标元素的边界矩形。

### `intersectionRatio`

见 [MDN 中的文档](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/intersectionRatio)。

返回 `intersectionRect` 与 `boundingClientRect` 的比值。

### `intersectionRect`

见 [MDN 中的文档](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/intersectionRect)。

返回一个表示目标可见区域的 `DOMRectReadOnly`。

### `isIntersecting`

见 [MDN 中的文档](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/isIntersecting)。

一个布尔值，如果目标元素与相交观察器的根相交则为 `true`。如果为 `true`，那么该 `IntersectionObserverEntry` 描述的是进入相交状态的转变；如果为 `false`，那么你就知道这次转变是从相接到不相交。

### `rnRootIntersectionRatio` ⚠️

:::warning[非标准]
这是 React Native 特有的扩展。
:::

返回 `intersectionRect` 与 `rootBounds` 的比值。

```ts
get rnRootIntersectionRatio(): number;
```

这类似于 `intersectionRatio`，但它是相对于根的边界框而不是目标的边界框计算的。它对应 `rnRootThreshold` 选项，让你可以确定目标元素覆盖了根区域的多大比例。

### `rootBounds`

见 [MDN 中的文档](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/rootBounds)。

返回相交观察器根元素的 `DOMRectReadOnly`。

### `target`

见 [MDN 中的文档](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/target)。

与根的相交状态发生了变化的那个 `Element`。

### `time`

见 [MDN 中的文档](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/time)。

一个 `DOMHighResTimeStamp`，表示记录该相交情况的时间，相对于 `IntersectionObserver` 的时间原点。
