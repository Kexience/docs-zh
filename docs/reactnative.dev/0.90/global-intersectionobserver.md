---
source_url: https://reactnative.dev/docs/global-intersectionobserver
source_hash: sha256:00b7722d8567eda0fc457f3f71149afe5fc8aebe5cf55d531b3038cb2d02f3d5
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# IntersectionObserver 🧪

:::tip[Canary 🧪]

**此 API 目前仅在 React Native 的 Canary 和 Experimental 渠道中可用。**

如果你想试用它，请在应用中[启用 Canary 渠道](./release-levels.md)。

:::

全局的 [`IntersectionObserver`](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver) 接口，定义见 Web 规范。它提供了一种方式，用于异步观察目标元素与其祖先元素或顶级文档视口的交集变化。

# 参考

## 构造函数

### `IntersectionObserver()`

见 [MDN 文档](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/IntersectionObserver)。

创建一个新的 `IntersectionObserver` 对象，当它检测到目标元素的可见性跨越了一个或多个 `threshold` 或 `rnRootThreshold` 值时，会执行指定的回调函数。

```ts
new IntersectionObserver(callback, options?)
```

#### 参数

**`callback`**

当目标元素的可见百分比跨越某个阈值时调用的函数。该回调接收两个参数：

- `entries`：由 [`IntersectionObserverEntry`](./global-intersectionobserverentry.md) 对象组成的数组，每个对象代表一个被跨越的阈值，即变得比该阈值指定的百分比更可见或更不可见。
- `observer`：调用该回调的 `IntersectionObserver` 实例。

**`options`**（可选）

一个可选对象，具有以下属性：

| 名称                 | 类型                             | 说明                                                                                                                                                                                                              |
| -------------------- | -------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `root`               | [Element](./element-nodes.md) \| null | 作为目标祖先的元素，其边界矩形会被视为视口。如果未指定或为 `null`，则默认为根视口。                                                                                                                              |
| `rootMargin`         | string                           | 一个字符串，指定在计算交集时要加到根的边界盒上的一组偏移量。默认为 `"0px 0px 0px 0px"`。                                                                                                                        |
| `scrollMargin`       | string                           | 一个字符串，指定在计算交集时要加到根与目标之间每个滚动容器的裁剪盒上的一组偏移量。默认为 `"0px 0px 0px 0px"`。                                                                                                    |
| `threshold`          | number \| number[]               | 单个数字或 0.0 到 1.0 之间的数字数组，指定被观察目标的交集面积与总边界盒面积之比。如果未设置 `rnRootThreshold`，默认为 `[0]`。                                                                                    |
| `rnRootThreshold` ⚠️ | number \| number[]               | **React Native 特有。** 单个数字或 0.0 到 1.0 之间的数字数组，指定交集面积与总根面积之比。                                                                                                                        |

## 实例属性

### `root`

见 [MDN 文档](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/root)。

在测试交集时，其边界被用作边界盒的那个元素或文档。

### `rootMargin`

见 [MDN 文档](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/rootMargin)。

计算交集时应用到根的边界盒上的偏移矩形。

### `rnRootThresholds` ⚠️

:::warning[非标准]
这是 React Native 特有的扩展。
:::

一个根阈值列表，按数值递增排序，其中每个阈值都是交集面积与指定根视图（默认为视口）边界盒面积之比。

当某个目标的 `rnRootThresholds` 或 `thresholds` 中指定的任一阈值被跨越时，就会为该目标生成通知。

```ts
get rnRootThresholds(): ReadonlyArray<number> | null;
```

### `scrollMargin`

见 [MDN 文档](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/scrollMargin)。

计算交集时应用到根与目标之间每个滚动容器裁剪盒上的偏移矩形。与 `rootMargin` 不同，它不改变根的边界盒，因此不影响所报告的 `rootBounds`。

### `thresholds`

见 [MDN 文档](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/thresholds)。

一个阈值列表，按数值递增排序，其中每个阈值都是被观察目标的交集面积与边界盒面积之比。

当某个目标的 `rnRootThresholds` 或 `thresholds` 中指定的任一阈值被跨越时，就会为该目标生成通知。

## 实例方法

### `disconnect()`

见 [MDN 文档](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/disconnect)。

停止该 `IntersectionObserver` 对象对所有目标的观察。

### `observe()`

见 [MDN 文档](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/observe)。

告诉 `IntersectionObserver` 开始观察某个目标元素。

### `takeRecords()`

见 [MDN 文档](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/takeRecords)。

返回由 `IntersectionObserverEntry` 对象组成的数组，包含所有被观察的目标。

### `unobserve()`

见 [MDN 文档](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/unobserve)。

告诉 `IntersectionObserver` 停止观察某个特定的目标元素。
