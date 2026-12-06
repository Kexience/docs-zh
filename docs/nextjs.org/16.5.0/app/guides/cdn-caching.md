---
source_url: https://nextjs.org/docs/app/guides/cdn-caching
source_hash: sha256:ef63fb3d411035d9b3ad51e08ea7203e067d261bcca6d046dac6e3826c3cafc9
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 在 Next.js 中使用 CDN

Next.js 会设置标准的 `Cache-Control` 响应头，CDN 可以利用它们在边缘缓存响应。本文介绍目前哪些做法可行、CDN 缓存在哪些地方存在挑战，以及消除对自定义响应头依赖的演进方向。

## 目前可行的做法

### Cache-Control 响应头

Next.js 会根据每个路由的渲染策略设置 `Cache-Control` 响应头：

- **静态页面**（无重新验证）：`s-maxage=31536000`（一年）
- **ISR 页面**（基于时间的重新验证）：`s-maxage={revalidate}, stale-while-revalidate={expire - revalidate}`。默认 `expire` 为一年，因此响应头默认包含 `stale-while-revalidate`。你可以通过 [`cacheLife`](../api-reference/functions/cacheLife.md) 自定义。
- **动态页面**（不缓存）：`private, no-cache, no-store, max-age=0, must-revalidate`

遵循 `s-maxage` 和 `stale-while-revalidate` 的 CDN 可以在边缘缓存静态页面和 ISR 页面。不过，仅靠 CDN 层缓存并不支持按需重新验证（[`revalidateTag()`](../api-reference/functions/revalidateTag.md) / [`revalidatePath()`](../api-reference/functions/revalidatePath.md)）：这些调用会使 Next.js 服务端缓存失效，但 CDN 会继续提供其缓存副本，直到 `s-maxage` 的 TTL 过期。要把按需重新验证传播到 CDN，请在调用重新验证的同时触发 CDN 清除。常见的做法是：先调用 `revalidateTag()`/`revalidatePath()` 使 Next.js 服务端缓存失效，再对受影响的键（同时包括 HTML 和 RSC 变体）调用 CDN 的清除 API。

### 静态资源

从 `/_next/static/` 提供的静态资源（JavaScript、CSS、图片、字体）在文件名中包含内容哈希，并带有 1 年的 `max-age` 和 `immutable` 指令：`public, max-age=31536000, immutable`

你可以使用 [`assetPrefix`](../api-reference/config/next-config-js/assetPrefix.md) 从其他域名或 CDN 源提供静态资源。

### 静态预取（启用 PPR 的路由）

当某个路由启用了部分预渲染，且请求带有 `next-router-prefetch` 响应头（表示这是一次静态预取）时，响应是确定的：无论客户端的路由状态如何，都返回相同的预渲染内容。这类请求不会解析 `next-router-state-tree` 响应头，因此它不影响响应。

对于启用 PPR 的路由，CDN 可以缓存静态预取响应，前提是它：

1. 在缓存键中包含 `_rsc` 查询参数（以区分预取变体与 HTML 响应）。
2. 遵循 Next.js 在响应上设置的 `Cache-Control` 响应头。

> **Good to know:**
>
> 对于未启用 PPR 的路由，预取请求期间会读取 `next-router-state-tree` 响应头，以确定包含哪些段，这会随着传递当前路由状态而增加缓存的 `vary`。启用 Cache Components 后，段级预取已经使用基于路径名的路由（例如 `/page.segments/_tree.segment.rsc`），CDN 可以用标准的基于路径名的缓存键缓存它们。

## CDN 缓存存在挑战的地方

App Router 的响应可能因几个自定义请求头而变化。Next.js 会在响应上设置 `Vary` 响应头，以便向 CDN 传达这一点：

- `rsc` —— 请求是否应返回 React 服务器组件（RSC）负载而非 HTML
- `next-router-state-tree` —— 客户端当前的路由状态，用于动态导航期间的定向段更新
- `next-router-prefetch` —— 是否为预取请求
- `next-router-segment-prefetch` —— 正在预取的具体段
- `next-url` —— 仅为使用[拦截路由](../api-reference/file-conventions/intercepting-routes.md)的路由添加，携带被拦截的 URL

> **Good to know:**
>
> [`proxy.js`](../api-reference/file-conventions/proxy.md)（此前的 Middleware）应在 CDN 缓存之前运行，这样它才能继续作为鉴权、重定向和重写的权威来源。如果你的部署把 `proxy.js` 放在 CDN 之后，请配置缓存层，对依赖 `proxy.js` 决策的路由绕过缓存。

许多 CDN 在未做额外配置时不支持 `Vary`。Next.js 通过 `_rsc` 查询参数解决这一点：它是相关请求头值的哈希，充当缓存键，确保不同的响应变体获得不同的缓存键。即使 CDN 忽略 `Vary`，也能保证响应正确。

## 在 CDN 上处理响应头

### 可以安全忽略的内容

在特定情况下，这些响应头可以被省略而不会引发协议错误。服务器仍会返回可解析的响应，但可能更大，或对特定导航的针对性更弱：

**`next-router-state-tree`**：在非预取的 RSC 请求中被省略时，服务器会返回完整负载，而不是定向的段更新。

**`next-router-segment-prefetch`**：在预取请求中被省略时，服务器会退回到范围更广的预取负载，而不是针对特定段的负载。

**`next-url`**：用于[拦截路由](../api-reference/file-conventions/intercepting-routes.md)，以根据来源页面改变响应。如果省略，拦截路由将不受支持，因为服务器不知道要匹配哪个原始路径。省略 `next-url` 时返回的是常规导航的响应：用户看到的是目标页面，而不是被拦截的目标页面。

### 必须保留的内容

**`rsc` 响应头**必须从客户端转发到服务器。该响应头告诉服务器返回 RSC 负载而非 HTML。如果 CDN 把它剥离，服务器会在客户端路由期望 RSC 数据时返回 HTML，从而破坏客户端导航，导致实际发生浏览器导航。`Vary` 响应头和 `_rsc` 参数的存在，正是为了防止 CDN 把缓存的 HTML 响应返回给 RSC 请求（或反之）。

**当存在 `next-router-prefetch` 时，要同时保留预取响应头和 `_rsc` 查询参数。** 在预取流程中，`_rsc` 是必需的缓存区分标识，应视为强制项。

**`_rsc` 查询参数**必须包含在缓存键中。它用于区分响应变体（HTML 与 RSC、不同的预取类型）。请确保你的 CDN 不会从缓存键中剥离查询参数，因为有些 CDN 默认会这样做。默认情况下，当 RSC 请求到达时没有带正确的 `_rsc` 值，服务器会返回 **307 重定向**，指向带有正确哈希的 URL。把 `experimental.validateRSCRequestHeaders` 设为 `false` 可以禁用该行为。CDN 应跟随这个重定向。在上游计算哈希的平台可以在转发前重写请求以加入正确的 `_rsc`，从而避免多一次往返。

> **Good to know:**
>
> 目前，即使在静态预取期间，`next-url` 也会被计入 `_rsc` 哈希。这意味着在当前方案下你无法安全地忽略它，否则可能出现缓存未命中。下文描述的基于路径名的方向将解决这一缺口。

## 方向：基于路径名的缓存键

Next.js 团队正在把所有影响缓存的输入移入 URL 路径名，从而不再需要针对自定义响应头使用 `Vary`，也移除了 `_rsc` 查询参数。这将解决上述 CDN 缓存挑战。

### 工作方式

该方案扩展了 [`output: 'export'`](./static-exports.md) 和段预取目前已在使用的路由方案。路径名中的文件扩展名用于标识响应类型：

- **整页 RSC**：`/my/page.rsc` 返回整个页面的 RSC 负载
- **段 RSC**：`/my/page.segments/path/to/segment.segment.rsc` 返回特定段的 RSC 负载

在此模型下：

- **路径名决定缓存键。** 路径名中的任何内容都会影响返回哪个响应变体。
- **查询参数可以安全丢弃**，不影响返回的响应。
- **标准 HTTP 缓存响应头**（`Cache-Control`、`max-age` 等）照常被遵循。
- **CDN 无需支持 `Vary`**。

CDN 只需以路径名作为缓存键来缓存 Next.js 响应，忽略查询参数，并遵循标准的 `Cache-Control` 响应头。无需理解 `Vary`、无需检查自定义响应头，也无需编写边缘逻辑。

### 拦截路由会有什么变化

在当前方案下，`next-url` 会计入 `_rsc` 哈希，因此丢弃它会导致缓存未命中。在基于路径名的方案下，拦截的可变性会被编码进查询参数（而不是路径名）：

- 如果 CDN 保留查询参数，拦截功能正常工作。
- 如果 CDN 丢弃查询参数，拦截功能不受支持。此时会平滑降级为非拦截页面，客户端导航不会中断。

这使拦截路由支持成为 CDN 的可选能力，而不再是硬性要求。

### 当前状态

这一方向扩展了代码库中已经运行的若干模式（段预取路径、`output: 'export'` 模式）。目前处于积极设计阶段。

## CDN 功能兼容性

关于每个主流 CDN 上可用基础设施原语（边缘计算、键值存储、blob 存储、PPR 恢复）的完整表格，请参阅[部署到平台](./deploying-to-platforms.md#cdn-infrastructure-compatibility)。

相关指南与参考。

- [部署到平台](./deploying-to-platforms.md)：了解哪些 Next.js 功能需要特定的平台能力，以及如何选择合适的部署目标。
- [自托管](./self-hosting.md)：了解如何在 Node.js 服务器、Docker 镜像或静态 HTML 文件（静态导出）上自托管你的 Next.js 应用。
- [流式渲染](./streaming.md)：了解流式渲染在 Next.js 中的工作方式，以及如何用它随数据就绪逐步渲染 UI。
- [assetPrefix](../api-reference/config/next-config-js/assetPrefix.md)：了解如何使用 assetPrefix 配置项来配置 CDN。
