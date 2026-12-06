---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/partialPrefetching
source_hash: sha256:15a53d821d3fb26d8e192bb1de266e074a43520d157a6a35da661062cccf71ed
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# partialPrefetching

`partialPrefetching` 在应用级别启用部分预取（Partial Prefetching）。框架默认会预取每个路由的静态部分；在单个链接上设置 `prefetch={true}` 可使用[按链接预取](../../../guides/optimizing-prefetching.md)并获取更多内容。

## 用法

**TypeScript**

```ts highlight={5} title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  cacheComponents: true,
  partialPrefetching: true,
}

export default nextConfig
```

**JavaScript**

```js highlight={3} title="next.config.js" 
module.exports = {
  cacheComponents: true,
  partialPrefetching: true,
}
```

`partialPrefetching` 需要 [`cacheComponents`](./cacheComponents.md)。没有它，`next dev` 和 `next build` 会在配置校验时抛错。

## 参考

| 值   | 描述                                                                                                            |
| ------- | ---------------------------------------------------------------------------------------------------------------------- |
| `true`  | 在整个应用中启用部分预取。                                                                            |
| `false` | 保持之前的预取行为，适用于在 Partial Prefetching 可用之前就已采用 Cache Components 的应用。 |

不设置该选项时行为等同于 `false`，并且当 `cacheComponents` 启用时会记录一条警告。这两个功能将在下一个大版本中在所有环境中启用，相应选项会被移除。

## 预取如何解析

在部分预取之前，Next.js 是按可见链接预取的：一个有 N 个链接指向 N 个路由的页面，在这些链接进入视口时会产生约 N 次路由预取。

使用 `partialPrefetching: true` 时，Next.js 改为每个路由预取一个可复用的 [App Shell](../../../glossary.md#app-shell)。App Shell 包含不依赖链接 URL 的渲染输出。依赖 URL 的内容，包括依赖 `params` 或 `searchParams` 的内容，默认在导航之后解析。App Shell 会缓存在客户端，因此指向同一路由的多个链接会复用同一次预取。

这种模式类似于单页应用中的按路由代码分割：每个路由一个产物，由指向它的每个链接共享。

> **Good to know:**
>
> 读取 `cookies()` 或 `headers()` 的路由会产生包含会话数据的 App Shell。框架会自动检测这一点，并在客户端按会话缓存该外壳。

链接可以通过 [`<Link prefetch={true}>`](../../components/link.md#prefetch) 请求比 App Shell 更多的内容。该预取还会解析 `params`、`searchParams` 和完整 URL 等 URL 数据，以及其背后的缓存内容。参见[优化预取](../../../guides/optimizing-prefetching.md)。

> **Good to know:**
>
> 如果你对尚未启用部分预取的路由使用 `<Link prefetch={true}>`，开发控制台会报错，建议在整个应用启用 `partialPrefetching`，或在该段上设置 `prefetch = 'partial'`。[开发警告 Insight](https://nextjs.org/docs/messages/instant-link-prefetch-partial)详细说明了每种修复方式。

## 按段覆盖

导出了显式 [`prefetch`](../../file-conventions/route-segment-config/prefetch.md) 值的段会覆盖该路由的应用级默认值。

## 版本历史

| 版本 | 变更                                                                     |
| ------- | -------------------------------------------------------------------------- |
| 16.3.0  | 引入 `partialPrefetching`。需要启用 `cacheComponents`。 |

## 相关内容

查看相关 API 参考和指南。

- [cacheComponents](./cacheComponents.md)：了解如何在 Next.js 中启用 cacheComponents 标志。
- [prefetch 配置](../../file-conventions/route-segment-config/prefetch.md)：配置客户端导航期间某个路由段的预取方式。
- [Link 组件](../../components/link.md)：使用内置的 `next/link` 组件实现快速的客户端导航。
- [优化预取](../../../guides/optimizing-prefetching.md)：解析按链接的 URL 数据、在 App Shell 中包含会话数据，或把开销大的工作推迟到后续导航阶段。
