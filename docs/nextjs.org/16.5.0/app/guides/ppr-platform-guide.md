---
source_url: https://nextjs.org/docs/app/guides/ppr-platform-guide
source_hash: sha256:b749daf54fe0197472fbb262a457b68230189dc4ba13c7d67a42d234cd454260
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 在你的平台上实现 Partial Prerendering

Partial Prerendering（PPR）在单个路由中结合了静态渲染和动态渲染。在构建时，Next.js 会为每个启用 PPR 的路由生成静态 HTML 外壳和一个 `postponedState` 数据块。在请求时，外壳会立即被送出，动态部分则渲染并流式传输给客户端。

本页说明平台可以在不同复杂度层级上如何实现 PPR 支持。

## PPR 的工作原理

### 构建时

对于每个 PPR 路由，Next.js 会产出：

- 一个**静态 HTML 外壳**，包含所有可预渲染的内容，并在动态内容出现的位置放置 [Suspense](./streaming.md#what-is-streaming) 回退。
- 一个 **`postponedState`** 值：一个序列化字符串。把它当作不透明数据：原样传递，不要解析或修改它。改动 `postponedState` 会产生错误的动态渲染输出。
- 一份用于页面静态部分的 **RSC payload**。

### 请求时

当针对 PPR 路由的请求到达时：

1. 服务器立即将静态 HTML 外壳发送给客户端。
2. 服务器使用 postponed state 恢复渲染动态部分。
3. 动态内容被流式传输给客户端，使 React 能够水合被延迟的 Suspense 边界。

客户端立即看到静态外壳，随后动态内容在解析完成后出现。

## 存储 PPR 产物

每个 PPR 路由都需要两个产物一起存储：

1. 静态 HTML 外壳。
2. `postponedState` 数据块。

它们必须原子性地存储与更新。当 PPR 路由被重新验证时（通过[基于时间](./incremental-static-regeneration.md)或[按需重新验证](../api-reference/functions/revalidateTag.md)），Next.js 会同时重新生成外壳和 postponed state。用新的外壳配旧的 postponed state，或反过来，都会产生错误的动态内容。

在你的适配器中使用 [`requestMeta.onCacheEntryV2`](../api-reference/adapters/implementing-ppr-in-an-adapter.md) 来观察缓存更新，并将它们传播到你的存储后端。

## 仅源站实现

**这是最简单的方式，适用于所有支持流式 HTTP 响应的平台。**

所有请求都直接发往 Next.js 服务器。服务器从本地缓存读取外壳，发送它，然后渲染并流式传输动态内容。这正是 `next start` 的默认行为。

不需要额外的基础设施。如果你的平台支持流式 HTTP 响应，它就支持 PPR。

## CDN 外壳 + 源站计算

为了获得更好的 TTFB，静态 HTML 外壳可以缓存在 CDN 边缘。当请求到达时：

1. CDN 立即送出缓存的外壳（边缘延迟）。
2. CDN 向源站服务器发送一个续传请求（最好与流式传输外壳并行）。
3. 源站服务器只渲染动态部分，并将它们流式传回。
4. CDN 把外壳和动态内容拼接成一个单一的流式响应发送给客户端。

这要求 CDN 支持在单个流式响应中合并缓存内容和动态内容。静态外壳的 TTFB 降到边缘延迟，而动态内容仍从源站流式传输。

要获得尽可能低的延迟，外壳可以从边缘存储（例如在 `onBuildComplete` 期间写入的 KV 存储）提供，而不是从 CDN 缓存提供。这属于平台架构层面的决策，不需要对 Next.js 应用做任何改动。

## 续传协议

**续传协议（resume protocol）**告诉 Next.js 处理器跳过外壳、只渲染动态部分。它被 CDN 到源站的架构，以及单独提供外壳的基于适配器的部署方式所使用。

在标准的 `next start` 中，服务器会自动在一次处理中同时完成外壳和动态渲染。

### CDN 到源站

当 CDN 向独立的 Next.js 源站发起 HTTP 请求时：

- 向该路由发送一个 **POST** 请求，并带上请求头 `next-resume: 1`。
- 将 `postponedState` 数据块作为**请求体**。
- 服务器将只渲染被延迟的 Suspense 边界并流式传输结果。

> **Good to know:**
>
> 当 POST 请求同时包含服务器操作和 PPR 续传时，请求体先是 postponed state，随后是 action 请求体。`x-next-resume-state-length` 请求头携带 postponed state 前缀的字节长度，以便处理器能把两者分开。对于纯 PPR 续传（常见情况），整个请求体就是 postponed state，不需要这个请求头。

### 基于适配器

当平台直接调用处理器函数时：

- 调用入口处理器，将 `req.method` 设为 `'POST'`，在请求上带 `next-resume: 1` 请求头，并把 `postponedState` 作为请求体。（你也可以把 `requestMeta: { postponed: postponedState }` 作为第三个参数传给处理器调用，效果相同，但完全绕过 HTTP 层。）
- 处理器只渲染被延迟的 Suspense 边界，并将结果流式传输到 `res`。
- 不需要 HTTP 往返：处理器是在同一进程内被调用的。

### 在构建产物中查找 PPR 路由

在[适配器输出](../api-reference/adapters/output-types.md)中，PPR 路由通过 prerenders 数组中的 `renderingMode: 'PARTIALLY_STATIC'` 标识。遍历 `outputs.prerenders` 找到这些条目，并读取 `fallback.postponedState`。

`pprChain.headers` 包含续传协议所需的请求头：`{ 'next-resume': '1' }`。

带代码示例的详细实现请参阅[在适配器中实现 PPR](../api-reference/adapters/implementing-ppr-in-an-adapter.md)。

## 实现清单

1. **在构建时读取 PPR 输出。** 在适配器的 `onBuildComplete` 中，找出 `renderingMode: 'PARTIALLY_STATIC'` 的 prerender。把外壳 HTML 和 `postponedState` 存入你的缓存。

2. **在请求时提供外壳。** 对于发往 PPR 路由的请求，立即送出缓存的外壳并开始流式传输。

3. **恢复动态渲染。** CDN 到源站方式：向 Next.js 处理器发送一个 POST 请求，带 `next-resume: 1` 请求头和作为请求体的 postponed state。基于适配器方式：直接用 POST 方法和请求体中的 postponed state 调用处理器（或者把 `requestMeta: { postponed: postponedState }` 传给处理器）。把响应流式传回客户端。

4. **处理缓存更新。** 使用 `requestMeta.onCacheEntryV2` 在重新验证后捕获新的外壳 + postponed state 组合，并原子性地更新你的缓存。

5. **支持优雅降级。** 如果 postponed state 不可用或已过期，回退到完整的服务端渲染。用户会得到一个完整页面，只是没有外壳优先的优化。

完整的适配器 API 参考和实现示例，请参阅[部署适配器 API](../api-reference/config/next-config-js/adapterPath.md)。

相关指南和参考。

- [渲染理念](./rendering-philosophy.md)：了解 Next.js 如何在组件层面把静态渲染和动态渲染视为一个连续谱，以及这对部署意味着什么。
- [流式渲染](./streaming.md)：了解 Next.js 中流式渲染的工作原理，以及如何用它随数据就绪逐步渲染 UI。
- [部署到平台](./deploying-to-platforms.md)：了解哪些 Next.js 功能需要特定的平台能力，以及如何选择合适的部署目标。
- [adapterPath](../api-reference/config/next-config-js/adapterPath.md)：为 Next.js 配置自定义适配器以接入构建流程。
