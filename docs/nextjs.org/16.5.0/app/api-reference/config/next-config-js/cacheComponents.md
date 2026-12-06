---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/cacheComponents
source_hash: sha256:e84355216b1c28c5373c0f7740b5475fc2922e97ba4ec508a6c988959cc04ff0
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# cacheComponents

Cache Components 通过 [`use cache`](../../directives/use-cache.md) 指令，在组件和函数级别启用缓存。数据获取默认是动态的，你可以选择在页面、组件或函数级别缓存什么。Next.js 会预渲染一个静态 HTML 外壳并立即提供，同时动态内容在就绪后流式传入，让你可以在单个路由中混合静态和动态内容。

## 用法

要启用 `cacheComponents` 标志，请在 `next.config.ts` 文件中把它设为 `true`，同时启用 [`partialPrefetching`](./partialPrefetching.md)：

```ts title="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  cacheComponents: true,
  partialPrefetching: true,
}

export default nextConfig
```

显式设置 `partialPrefetching`。不设置它会记录一条警告，因为 Cache Components 的第一个版本并不包含 Partial Prefetching。只有在[迁移一个在 Partial Prefetching 之前就已采用 Cache Components 的应用](../../../guides/adopting-partial-prefetching.md)时才把它设为 `false`。这两个功能将在下一个大版本中在所有环境中启用，相应选项会被移除。

> **Good to know:**
>
> Cache Components 需要 Node.js 运行时，并且不支持 [`runtime` 路由段配置](../../file-conventions/route-segment-config/runtime.md)。请移除所有 `runtime` 导出，包括 `runtime = 'nodejs'` 和已弃用的 `runtime = 'edge'`。其他服务端 JavaScript 运行时无法保证可用。参见[迁移到 Cache Components](../../../guides/migrating-to-cache-components.md#runtime--edge)。

启用 `cacheComponents` 后，你可以使用以下缓存函数和配置：

- [`use cache` 指令](../../directives/use-cache.md)
- 与 `use cache` 配合使用的 [`cacheLife` 函数](./cacheLife.md)
- [`cacheTag` 函数](../../functions/cacheTag.md)

> **Good to know:**
>
> 如果你使用过 `experimental.useCache` 或 `experimental.dynamicIO`，请参照[版本 16 升级指南](../../../guides/upgrading/version-16.md#experimentaldynamicio-and-experimentalusecache)进行迁移。要迁移路由段配置和其他缓存模式，参见[迁移到 Cache Components](../../../guides/migrating-to-cache-components.md)。

此外，`cacheComponents` 在 App Router 中把 **[部分预渲染（PPR）](../../../glossary.md#partial-prerendering-ppr)** 实现为默认行为。这意味着 `experimental.ppr` 配置标志和 `experimental_ppr` 路由段配置不再需要，并且已被移除。

阅读[预渲染](../../../getting-started/caching.md#prerendering)了解静态外壳与流式渲染如何配合。

> **Good to know:**
>
> 如果你在 Next.js 15 中使用过实验性的 PPR，迁移时请参阅版本 16 升级指南的[部分预渲染（PPR）](../../../guides/upgrading/version-16.md#partial-prerendering-ppr)章节。

## 使用 Activity 进行导航

启用 `cacheComponents` 后，Next.js 会使用 React 的 [`<Activity>`](https://react.dev/reference/react/Activity) 组件在客户端导航期间保留组件状态。

当你导航离开时，Next.js 不会卸载之前的路由，而是把 Activity 的模式设为 [`"hidden"`](https://react.dev/reference/react/Activity#activity)。这意味着：

- 在路由之间导航时保留组件状态
- 当你返回时，之前的路由会带着完整的状态重新出现
- 路由被隐藏时会清理副作用，再次可见时会重新创建

当用户在路由之间来回导航时，这种行为通过保持 UI 状态（表单输入或展开的区域）改善了导航体验。

> **Good to know:**
>
> Next.js 使用启发式规则把最近访问的几个路由保持为 `"hidden"`，同时把更早的路由从 DOM 中移除，以防 DOM 过度增长。

有些 UI 模式在组件保持挂载而不是卸载时会有不同表现。参见[保留 UI 状态指南](../../../guides/preserving-ui-state.md)了解如何处理下拉菜单、对话框和测试等常见模式。

## 版本历史

| 版本 | 变更                                                                                                                                                                                                                    |
| ------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 16.0.0  | `cacheComponents` 稳定，并从 `experimental.cacheComponents` 移至顶层 `cacheComponents` 选项。该标志以单一的统一配置控制 `ppr`、`useCache` 和 `dynamicIO` 标志。 |

- [缓存](../../../getting-started/caching.md)：了解如何在 Next.js 中缓存数据和 UI
- [使用 Cache Components 的 ISR](../../../guides/incremental-static-regeneration-cache-components.md)：了解如何预渲染一部分动态路由，为其余路由提供 App Shell，并在首次访问后升级它们。
- [use cache](../../directives/use-cache.md)：了解如何使用 "use cache" 指令在你的 Next.js 应用中缓存数据。
- [use cache: remote](../../directives/use-cache-remote.md)：了解如何使用 "use cache: remote" 指令，通过远程缓存处理器实现持久化的共享缓存。
