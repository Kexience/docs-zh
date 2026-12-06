---
source_url: https://nextjs.org/docs/app/guides/how-revalidation-works
source_hash: sha256:34b7bbaaf768a55def9c99602e54eb538dcb21b5f7a906a0cd3acb4a6a13a90d
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# Next.js 中的重新验证工作机制

[缓存](../getting-started/caching.md)页面介绍了如何使用 `use cache`、`cacheTag` 和 `cacheLife`。本页面向需要理解系统内部以实现[自定义缓存处理器](../api-reference/config/next-config-js/cacheHandlers.md)或调试重新验证行为的平台工程师和高级用户，解释**重新验证在内部是如何工作的**。

## 重新验证模型

Next.js 中的大多数路由都可以按需重新验证。这包括 App Router 路由，以及会产生 ISR/预渲染缓存条目的 Pages Router 路由。会被自动静态优化（纯静态输出）的 Pages Router 路由不会按需重新验证。无需重新部署即可更新缓存内容，是 Next.js [渲染模型](./rendering-philosophy.md)的核心部分。

重新验证有两种类型：

- **基于时间的重新验证**使用 stale-while-revalidate 模式。缓存内容会立即返回，当内容的存在时间超过 [`cacheLife`](../api-reference/functions/cacheLife.md)或 `revalidate` 时长时，会触发后台重新生成。在最新内容就绪之前，会继续返回陈旧内容。
- **按需重新验证**通过调用 [`revalidateTag()`](../api-reference/functions/revalidateTag.md)或 [`revalidatePath()`](../api-reference/functions/revalidatePath.md)显式使缓存内容失效。对该内容的下一次请求会触发一次全新渲染。

> **Good to know:**
>
> Pages Router 的按需 ISR API（例如 `res.revalidate()` 和 `x-prerender-revalidate` 流程）仍然受支持，并使用服务器缓存处理器（`cacheHandler`，单数）。`cacheHandlers` 选项（复数）用于 `'use cache'` 指令。

## 哪些内容会被重新验证

当路由被重新验证时，Next.js 会从同一棵 React 组件树重新生成 **HTML 响应和 RSC 载荷（React 服务器组件载荷）两者**。这两份产物一起存储在同一条缓存条目中。

这种一致性很重要，因为 RSC 载荷用于客户端导航。浏览器导航和客户端导航应当持有相同的内容。

### 如果它们不同步会发生什么

如果平台的缓存提供的一次渲染的 HTML 与另一次渲染的 RSC 载荷，用户在客户端导航期间可能会看到陈旧或不匹配的内容。主要的缓解方式是把 HTML 和 RSC 响应用相同的 TTL 和失效策略一起缓存，并遵守 Next.js 设置的 [`Vary` 头](./cdn-caching.md)。详情参见 [CDN 缓存](./cdn-caching.md)。

另一个相关但不同的问题是**跨部署偏移**：在滚动部署期间，用部署 A 构建的客户端可能会收到运行部署 B 的服务器的响应。[`deploymentId`](../api-reference/config/next-config-js/deploymentId.md)可缓解这一点：当客户端检测到与服务器不同的部署 ID 时，它会触发一次硬导航以获取一致的内容。

## 标签系统架构

Next.js 使用基于标签的系统来跟踪哪些缓存内容需要失效。标签有两种类型：

### 显式标签

显式标签由开发者使用 [`cacheTag()`](../api-reference/functions/cacheTag.md)在 `use cache` 函数内设置，或通过 `fetch` 调用上的 `next: { tags: [...] }` 设置。调用 [`revalidateTag('my-tag', 'max')`](../api-reference/functions/revalidateTag.md)时，所有带有该标签的缓存条目都会失效。

### 软标签

软标签由 Next.js 根据路由路径自动生成，带有 `_N_T_` 前缀。例如路由 `/blog/hello` 会生成 `_N_T_/layout`、`_N_T_/blog/layout`、`_N_T_/blog/hello/layout` 和 `_N_T_/blog/hello` 等软标签。路径中的每个段都会得到一个布局标签，再加上叶子路由本身。

软标签使 [`revalidatePath()`](../api-reference/functions/revalidatePath.md)能够通过同一套基于标签的系统工作。调用 `revalidatePath('/blog/hello')` 时，会使与该路径的叶子路由标签及其祖先布局软标签关联的缓存条目失效（例如 `_N_T_/layout`、`_N_T_/blog/layout`、`_N_T_/blog/hello/layout` 和 `_N_T_/blog/hello`）。

在[缓存处理器 API](../api-reference/config/next-config-js/cacheHandlers.md)中，软标签作为 `softTags` 参数传给 `get()` 方法。你的处理器应检查是否有软标签在缓存条目的时间戳之后被失效。`getExpiration()` 方法返回所有传入标签中最近的重新验证时间戳，如果没有标签被重新验证则返回 `0`。它也可以返回 `Infinity`，表示软标签应改为传给 `get()` 并在那里检查过期。如果返回的时间戳比条目自身的时间戳更新，你的处理器应把该条目视为陈旧。完整语义参见[缓存处理器 API 参考](../api-reference/config/next-config-js/cacheHandlers.md#getexpiration)。

## 多实例注意事项

在负载均衡器后面运行多个 Next.js 实例时，重新验证事件默认是本地的。在实例 A 上调用 `revalidateTag()` 只会使该实例上的缓存失效。其他实例会继续提供陈旧内容，直到它们得知该失效事件。

缓存处理器 API 提供两个用于分布式协调的钩子：

- **`updateTags()`** 在调用 `revalidateTag()` 时被调用。你的处理器应把失效事件写入共享存储（例如 Redis 或数据库），以便其他实例能发现它。
- **`refreshTags()`** 会被定期调用，但总是在开始新请求之前调用。你的处理器应检查共享存储中近期的失效事件，并相应更新其本地标签状态。

实现细节和 Redis 示例参见[自定义缓存处理器](../api-reference/config/next-config-js/cacheHandlers.md)。

## 平台实现模式

### 单实例

默认的文件系统缓存会自动处理一致性。缓存写入在本地文件系统上是原子的，标签状态保存在内存中。无需额外配置。

### 使用共享缓存的多实例

如果没有协调，每个实例都只使用本地缓存独立地提供内容并处理重新验证。不同用户可能根据自己的请求落在哪个实例上而看到不同内容，按需重新验证也只在收到调用的实例上生效。

要缩小这个窗口并确保重新验证跨实例传播：

1. 把标签失效时间戳存储到共享服务中（Redis、DynamoDB 或简单的 HTTP API）。
2. 实现 `updateTags()` 写入该共享服务。
3. 实现 `refreshTags()` 从该共享服务读取。你的处理器必须捕获 `refreshTags()` 中的错误：如果它抛出异常，该异常会作为请求失败传播出去。捕获错误可让请求以最后已知的本地标签状态继续，返回可能陈旧的内容，直到连接恢复。
4. 把缓存条目（HTML + RSC 载荷）存储到共享存储中。原子写入能进一步缩小不匹配窗口，但并非正确性的必要条件。

### CDN 集成

如果 CDN 缓存 Next.js 响应，它应遵守 `Vary` 头和 Next.js 设置的 `Cache-Control` 指令。不要用不同的 TTL 分别缓存 HTML 和 RSC 载荷响应。详情参见 [CDN 缓存](./cdn-caching.md)。

## 优雅降级

重新验证系统优先考虑可用性而非严格一致性。即使基础设施保证无法完全满足，内容也始终会被提供：

- **缓存写入失败**：由于写入是异步的，响应仍会返回给用户。该缓存条目丢失，下一次请求会触发一次全新渲染。
- **缓存读取失败**：你的处理器应捕获内部错误并返回 `undefined`（缓存未命中的信号）。随后该路由会在服务器上重新渲染。抛出的错误不会被视为缓存未命中；它会作为渲染错误传播，因此始终返回 `undefined` 来表示未命中。
- **HTML/RSC 缓存不一致**：如果 CDN 用不同的 TTL 或失效时机缓存 HTML 和 RSC 响应，用户在客户端导航期间可能会看到不匹配的内容。把它们一起缓存并遵守 `Vary` 头即可避免。
- **跨部署偏移**：在滚动部署期间，配置 [`deploymentId`](../api-reference/config/next-config-js/deploymentId.md)，使构建 ID 变化时触发一次硬导航以获取一致的内容。

缓存失败会导致性能下降（陈旧内容、额外渲染），而不会让应用无法运行。

相关的指南与参考。

- [缓存](../getting-started/caching.md)：了解如何在 Next.js 中缓存数据和 UI
- [ISR](./incremental-static-regeneration.md)：了解如何通过增量静态再生在运行时创建或更新静态页面。
- [cacheHandlers](../api-reference/config/next-config-js/cacheHandlers.md)：为 Next.js 中的 use cache 指令配置自定义缓存处理器。
- [revalidateTag](../api-reference/functions/revalidateTag.md)：revalidateTag 函数的 API 参考。
