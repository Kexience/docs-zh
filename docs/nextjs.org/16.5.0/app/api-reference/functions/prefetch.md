---
source_url: https://nextjs.org/docs/app/api-reference/functions/prefetch
source_hash: sha256:b06023404ab08193e9dcab890c0b70991da0a7071573c99024d663f8663839c1
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# prefetch

调用 `await prefetch()` 会让它下面的运行时工作不进入路由的 [App Shell](../../glossary.md#app-shell)。该工作可以在按链接的预取或导航期间运行，而最近的 [`<Suspense>`](https://react.dev/reference/react/Suspense) 边界的回退内容会渲染在外壳中。

当 App Shell 本来会渲染某内容、但该内容生成成本很高时，请使用 `prefetch()`。静态预渲染仍然会把该内容包含在输出中。

## 用法

该函数需要 [Cache Components](../config/next-config-js/cacheComponents.md)，未启用时会抛出错误。没有 [Partial Prefetching](../config/next-config-js/partialPrefetching.md) 时路由没有 App Shell，因此该函数没有效果。你可以全局启用 Partial Prefetching，或通过[采用 Partial Prefetching](../../guides/adopting-partial-prefetching.md) 逐个路由启用。

```ts highlight={4,5} title="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  cacheComponents: true,
  partialPrefetching: true,
}

export default nextConfig
```

启用 Partial Prefetching 后，Next.js 会在客户端导航之前和进行期间分阶段加载服务器渲染的输出。这些是路由的[导航阶段](../../glossary.md#navigation-stages)：

1. 默认的 `<Link>` 加载 App Shell，其中包含路由中不依赖 URL 的部分。
2. 可选的 [`<Link prefetch={true}>`](../components/link.md#prefetch) 或 [`router.prefetch(href, { kind: 'full' })`](./use-router.md) 还可以加载依赖链接 URL 的内容。
3. 当用户跟随链接时，导航会渲染路由的其余部分。

在运行时渲染期间，等待 `prefetch()` 会让内容不进入 App Shell，因此它会在按链接的预取或导航期间渲染。静态预渲染仍可能包含该内容。

在 Partial Prefetching 下，调用 `router.prefetch(href)` 时不传 `kind`，或传 `'auto'`、`'shell'`，只会请求 App Shell。它不会渲染 `await prefetch()` 下面的内容。

要同时让内容不进入按链接的预取，使内容等到导航时再渲染，请使用 [`navigation()`](./navigation.md)。

> **Good to know:**
>
> `prefetch()` 推迟的是一棵子树。若要求整个路由都有静态 App Shell，请使用 [`ensureStatic = 'shell'`](../file-conventions/route-segment-config/ensureStatic.md#shell)。完整示例参见[保持页面静态](../../guides/keeping-pages-static.md)。

`prefetch()` 之上的内容都在 App Shell 中渲染，它下面的内容则在按链接的预取或导航时渲染。推迟的作用范围是等待它的组件及其下方的树：相邻分支照旧在外壳中渲染。把它放在要推迟的工作之上，并用 [`<Suspense>`](https://react.dev/reference/react/Suspense) 包裹该组件：

**TypeScript**

```tsx highlight={25} title="app/dashboard/page.tsx" 
import { Suspense } from 'react'
import { cookies } from 'next/headers'
import { cacheLife, prefetch } from 'next/cache'

export default function Page() {
  return (
    <>
      <Suspense fallback={<p>Loading greeting...</p>}>
        <Greeting /> {/* in the App Shell */}
      </Suspense>
      <Suspense fallback={<p>Loading recommendations...</p>}>
        {/* the fallback is in the App Shell, the recommendations are not */}
        <Recommendations />
      </Suspense>
    </>
  )
}

async function Greeting() {
  const session = (await cookies()).get('session')?.value
  return <p>{session ? 'Welcome back' : 'Welcome'}</p>
}

async function Recommendations() {
  await prefetch() // runtime work below renders on a per-link prefetch or navigation
  const items = await getRecommendations()
  return <List items={items} />
}

async function getRecommendations() {
  'use cache: private'
  cacheLife('hours')
  const session = (await cookies()).get('session')?.value
  return db.recommendations.rank({ session })
}
```

**JavaScript**

```jsx highlight={25} title="app/dashboard/page.js" 
import { Suspense } from 'react'
import { cookies } from 'next/headers'
import { cacheLife, prefetch } from 'next/cache'

export default function Page() {
  return (
    <>
      <Suspense fallback={<p>Loading greeting...</p>}>
        <Greeting /> {/* in the App Shell */}
      </Suspense>
      <Suspense fallback={<p>Loading recommendations...</p>}>
        {/* the fallback is in the App Shell, the recommendations are not */}
        <Recommendations />
      </Suspense>
    </>
  )
}

async function Greeting() {
  const session = (await cookies()).get('session')?.value
  return <p>{session ? 'Welcome back' : 'Welcome'}</p>
}

async function Recommendations() {
  await prefetch() // runtime work below renders on a per-link prefetch or navigation
  const items = await getRecommendations()
  return <List items={items} />
}

async function getRecommendations() {
  'use cache: private'
  cacheLife('hours')
  const session = (await cookies()).get('session')?.value
  return db.recommendations.rank({ session })
}
```

问候语读取会话，因而留在 App Shell 中。推荐内容在 `getRecommendations` 里也读取会话，所以那次读取会连同排名一起被推迟。去掉 `prefetch()` 后，它们就会成为每个指向该路由的链接都要加载的 App Shell 的一部分。

把该指令放在它下面调用的函数上，就像这里的 `getRecommendations` 一样。不允许在缓存作用域（例如 [`use cache`](../directives/use-cache.md) 或 [`use cache: private`](../directives/use-cache-private.md)）内等待 `prefetch()`。

## `prefetch()` 与 `connection()` 的区别

[`connection()`](./connection.md) 函数等待真实的请求。它把其后的代码排除在预渲染和预取之外，使那部分工作依赖请求。

等待 `prefetch()` 则把其后的代码排除在 App Shell 之外。它可以在按链接的预取中解析，而不使那部分工作依赖请求。因此，在 `await prefetch()` 之后调用的函数可以使用 [`"use cache"`](../directives/use-cache.md)，并保留其缓存生命周期，而无需为每个指向该路由的链接生成结果。

当工作必须为真实请求运行时，使用 `connection()`。当工作可复用、但只应在选定的按链接预取或导航时运行时，使用 `prefetch()`。

## 何时使用

当 `prefetch()` 下面的内容生成成本很高，且不应在每个指向该路由的 `<Link>` 都会加载的 App Shell 中生成时，请使用它。

生成 App Shell 时不会运行那段代码，因此它的上游请求在按链接的预取或导航之前不会发出。

把内容留在未缓存状态也能让它不进入外壳，但会放弃它的缓存生命周期，也无法让它在按链接的预取期间可用。使用 `prefetch()` 时，内容可以用 [`use cache`](../directives/use-cache.md) 或 [`use cache: private`](../directives/use-cache-private.md) 缓存，设定生命周期，并推迟到按链接的预取或导航时。

未缓存的读取、[`stale`](./cacheLife.md#stale) 时间较短的值，以及位于 `params` 或 `searchParams` 之后的内容，本身就已经不在外壳中。

### 保持 App Shell 为静态

当对 [`cookies()`](./cookies.md) 和 [`headers()`](./headers.md) 的每一次读取都位于 `prefetch()` 之下时，外壳预取所触发的预渲染产出不会超过构建时已经生成的静态输出，因此外壳会直接由该输出提供。这样塑造路由是一种可选的优化：静态响应可以缓存在 CDN 上，因此指向该路由的默认 `<Link>` 完全不消耗服务器 CPU。如果路由要解析 `params` 或 `searchParams`，则会改为触发那次预渲染，上面的示例也是如此：它的问候语在外壳中读取会话，因此外壳按访客渲染一次，只有推荐内容被推迟。

## Good to know

- 该函数对页面的首次加载没有影响。
- 与 [`connection()`](./connection.md) 不同，它不会把子树标记为依赖请求。`await prefetch()` 下面的内容仍完全可缓存，可以包在 [`use cache`](../directives/use-cache.md) 中。
- 在 `<Suspense>` 边界之外调用会在开发模式下触发 [Instant Insight](https://nextjs.org/docs/messages/instant-navigation-stage)。完全预渲染的路由不受影响，但该提示指出：如果该路由之后需要运行时渲染，这次调用会在没有回退内容的情况下推迟内容。
- 在 `use cache`、`use cache: private`、[`unstable_cache()`](./unstable_cache.md)、[`after()`](./after.md)、[`generateStaticParams`](./generate-static-params.md) 或客户端组件中调用它会抛出错误。
- 在设置了 [`prefetch` 路由段配置](../file-conventions/route-segment-config/prefetch.md)的 `page` 或 `layout` 中，请用另一个名称导入该函数，例如 `import { prefetch as prefetchStage } from 'next/cache'`，因为两者的名称都是 `prefetch`。

## 参考

### 类型

```ts
function prefetch(): Promise<void>
```

### 参数

- 该函数不接受任何参数。

### 返回值

一个 `Promise<void>`。它不应该被消费。

## 版本历史

| 版本      | 变更                                                                                             |
| --------- | ------------------------------------------------------------------------------------------------ |
| `v16.4.0` | 引入 `prefetch`，取代了早期 canary 版本中使用的 `unstable_prefetch` 名称。                       |

- [优化预取](../../guides/optimizing-prefetching.md)：解析按链接的 URL 数据、把会话数据包含进 App Shell，或把成本高的工作推迟到更晚的导航阶段。
- [保持页面静态](../../guides/keeping-pages-static.md)：在应用变化时让选定的路由输出保持静态。
- [navigation](./navigation.md)：用 navigation 函数把运行时工作推迟到用户导航时。
- [connection](./connection.md)：connection 函数的 API 参考。
- [partialPrefetching](../config/next-config-js/partialPrefetching.md)：把默认的链接预取行为配置为只抓取每个路由的静态部分。
