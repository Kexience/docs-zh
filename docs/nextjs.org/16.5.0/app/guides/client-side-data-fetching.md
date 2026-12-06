---
source_url: https://nextjs.org/docs/app/guides/client-side-data-fetching
source_hash: sha256:aaa7ca36f3c0c384c9ecc52a8ceacc0ec61fae7e89525506ce495d199c06fe26
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 客户端数据获取

许多应用无需客户端数据获取库即可实现响应式的交互。如果某个客户端组件只需要读取一次服务端数据，可以[把一个 Promise 传给它，并用 React 的 `use()` 解包](../getting-started/fetching-data.md#streaming-data-with-the-use-api)。

这样就不必为从不在客户端重新验证的数据额外引入一个库。使用服务器函数、过渡、乐观 UI 和等待反馈等模式的示例，请参阅[构建交互式应用](./interactive-apps.md)。

当客户端组件需要共享的浏览器缓存时，可以使用 [SWR](https://swr.vercel.app)、[TanStack Query](https://tanstack.com/query) 或 [Apollo Client](https://www.apollographql.com/docs/react) 之类的客户端数据获取库。这些库可以为跨组件添加焦点重新验证、轮询、请求去重或乐观更新。

## 选择客户端获取模式

首先要决定：初始视图是需要来自服务端的数据，还是可以等到水合后由浏览器发起请求。客户端数据获取库支持三种常见模式：

| 模式             | SWR                            | TanStack Query        | 数据何时可用                |
| ---------------- | ------------------------------ | --------------------- | --------------------------- |
| 内联加载状态     | `useSWR`                       | `useQuery`            | 水合后由浏览器发起请求      |
| Suspense 加载状态 | `useSWR` 配合 `suspense: true` | `useSuspenseQuery`    | 水合后由浏览器发起请求      |
| 由服务端提供     | `<SWRConfig fallback>`         | `<HydrationBoundary>` | 初次渲染，或从服务端流式传输 |

当每个组件都应渲染各自的加载界面时，使用内联加载状态。使用 [Suspense](../getting-started/fetching-data.md#streaming) 在某个边界上定义加载界面，并协调界面中哪些部分一起显示或逐步显示。对于仅在客户端获取的情况，选择与期望的加载体验相匹配的模式。Suspense 协调渲染，而数据获取库和组件结构决定请求何时开始。

对于自动补全这类由浏览器驱动的交互，两种仅客户端模式都可以使用。首次结果需要等待水合和浏览器请求，对于在交互发生前并不需要的数据，这通常是个合适的取舍。

当服务端知道初次渲染需要什么时，可以从[服务器组件](../getting-started/server-and-client-components.md)提供初始数据。该值可以包含在初次渲染中，也可以通过 Suspense 流式传输。该库会在 React 服务器组件负载中收到它，并可以继续在浏览器中管理它。

## 使用 Cache Components 缓存服务端数据（可选）

提供初始数据与在服务端缓存数据是两个独立的决定。当服务端的读取或渲染结果应当被复用时，添加 Cache Components。二者都启用时，三个缓存层可以保存相关数据：

| 层                  | 存储内容                                       | 新鲜度控制                                                                          |
| ------------------- | ---------------------------------------------- | ----------------------------------------------------------------------------------- |
| Next.js 服务端缓存  | 缓存的数据和服务端组件输出                     | [`cacheLife`](../api-reference/functions/cacheLife.md) 的 `revalidate` 和 `expire` |
| Next.js 客户端缓存  | 已访问和已预取路由的 React 服务器组件负载      | [`cacheLife`](../api-reference/functions/cacheLife.md) 的 `stale`               |
| 客户端数据获取库    | 按 SWR key 或 TanStack query key 存储的浏览器数据 | 该库的重新验证选项和变更操作                                                      |

Next.js 的[预取](./prefetching.md)可以在导航之前把某个路由的 React 服务器组件负载放入客户端缓存。

这些缓存层各自保持独立的新鲜度策略，时长无需一致。缓存的标识和变更操作的失效处理必须在各层之间保持协调。

## 协调变更操作

服务器组件、数据获取库和变更操作分别管理数据流的不同部分：

- **服务器组件**提供初始数据，其作用域由拥有它的段决定。
- **数据获取库**在共享的缓存标识下存储浏览器中的值。
- **变更操作**可以立即更新浏览器缓存，并使已缓存的服务端数据失效，以便下次渲染能读到最新值。

如果写入失败，乐观更新应恢复之前的浏览器值。如果服务端读取未被缓存，就没有可失效的服务端标签。

在一次变更之后，使任何提供过初始数据的已缓存服务端读取失效：

| 方法                                                                                   | 适用场景                                 | 下次服务端读取         |
| -------------------------------------------------------------------------------------- | ---------------------------------------- | ---------------------- |
| [`updateTag(tag)`](../api-reference/functions/updateTag.md)                        | 服务器操作必须立即使其更新可见           | 等待新鲜数据           |
| [`revalidateTag(tag, 'max')`](../api-reference/functions/revalidateTag.md)         | 更新是被动的，或可接受陈旧数据           | 在重新验证的同时返回陈旧数据 |
| [`revalidateTag(tag, { expire: 0 })`](../api-reference/functions/revalidateTag.md) | Webhook 或外部系统要求立即过期           | 等待新鲜数据           |

## 用 SWR 或 TanStack Query 应用这些模式

- [使用 SWR 进行客户端数据获取](client-side-data-fetching/swr.md)
- [使用 TanStack Query 进行客户端数据获取](client-side-data-fetching/tanstack-query.md)

可以在在线的 [`next-spa-patterns` 演示](https://next-spa-patterns.labs.vercel.dev)及其[源代码](https://github.com/nextjs/next-spa-patterns)中查看这两种模式。

相关指南与参考。

- [获取数据](../getting-started/fetching-data.md)：了解如何获取数据并流式传输依赖这些数据的内容。
- [SPA](./single-page-applications.md)：Next.js 完全支持构建单页应用（SPA）。
- [交互式应用](./interactive-apps.md)：了解如何用服务器函数、过渡、乐观 UI 和等待反馈构建响应式交互。
- [缓存](../getting-started/caching.md)：了解如何在 Next.js 中缓存数据和 UI
