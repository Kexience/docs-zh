---
source_url: https://nextjs.org/docs/app/api-reference/functions/navigation
source_hash: sha256:2a32ec5d4b40a9a6888279ab748f85ce0805a8b786d288010afa7fda11252f05
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# navigation

调用 `await navigation()` 会让它下面的运行时工作不进入 [App Shell](../../glossary.md#app-shell) 和按链接的预取。这些工作在用户导航时运行，而最近的 [`<Suspense>`](https://react.dev/reference/react/Suspense) 边界的回退内容会出现在预取输出中。

当可复用的内容生成成本高、且应等到导航时再生成时，请使用 `navigation()`。静态预渲染仍然会把该内容包含在输出里，因此它也可能出现在静态预取中。

## 用法

该函数需要 [Cache Components](../config/next-config-js/cacheComponents.md)，未启用时会抛出错误。它面向使用 [Partial Prefetching](../config/next-config-js/partialPrefetching.md) 的路由，你可以全局启用，或通过[采用 Partial Prefetching](../../guides/adopting-partial-prefetching.md) 逐个路由启用。

```ts highlight={4,5} title="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  cacheComponents: true,
  partialPrefetching: true,
}

export default nextConfig
```

启用 Partial Prefetching 后，Next.js 会在客户端导航之前和进行期间分阶段加载服务器渲染的输出。这些是路由的[导航阶段](../../glossary.md#navigation-stages)：

1. 默认的 `<Link>` 加载 [App Shell](../../glossary.md#app-shell)，其中包含路由中不依赖 URL 的部分。
2. 可选的 [`<Link prefetch={true}>`](../components/link.md#prefetch) 还可以加载依赖链接 URL 的内容。
3. 当用户跟随链接时，导航会渲染路由的其余部分。

在运行时渲染期间，等待 `navigation()` 会让内容不进入 App Shell 和按链接的预取，因此它会在导航时渲染。静态预渲染仍可能包含该内容。要在特定链接的点击之前就加载它，参见[为可能的导航预取被推迟的内容](#prefetching-deferred-content-for-a-likely-navigation)。

未启用 Partial Prefetching 时，`navigation()` 仍会为默认的 `<Link>` 推迟内容，但 [`<Link prefetch={true}>`](../components/link.md#prefetch) 会抓取整个路由，包括被推迟的内容，与一次导航相同。

要既让内容不进入 App Shell，又仍把它包含在按链接的预取中，请使用 [`prefetch()`](./prefetch.md)。

> **Good to know:**
>
> `navigation()` 推迟的是一棵子树。若要求整个路由都有静态 App Shell 和静态的按链接预取，请使用 [`ensureStatic = 'prefetch'`](../file-conventions/route-segment-config/ensureStatic.md#prefetch)。完整示例参见[保持页面静态](../../guides/keeping-pages-static.md)。

`navigation()` 之上的内容都可以在 App Shell 或按链接的预取中渲染，而它下面的内容会等待导航。推迟的作用范围是等待它的组件及其下方的树：相邻分支保持原有行为。把它放在要推迟的代码之上，并用 [`<Suspense>`](https://react.dev/reference/react/Suspense) 包裹该组件：

**TypeScript**

```tsx highlight={20} title="app/post/[slug]/page.tsx" 
import { Suspense } from 'react'
import { cookies } from 'next/headers'
import { cacheLife, navigation } from 'next/cache'

export default function Page({ params }: PageProps<'/post/[slug]'>) {
  return (
    <>
      <Suspense fallback={<p>Loading post...</p>}>
        <PostBody params={params} /> {/* in a per-link prefetch */}
      </Suspense>
      <Suspense fallback={<p>Loading comments...</p>}>
        {/* the fallback is in the prefetch, the comments are not */}
        <Comments params={params} />
      </Suspense>
    </>
  )
}

async function Comments({ params }: { params: Promise<{ slug: string }> }) {
  await navigation() // runtime work below renders on navigation
  const { slug } = await params
  const sort = (await cookies()).get('comment-sort')?.value ?? 'newest'
  const items = await getComments(slug, sort)
  return <CommentList items={items} />
}

async function getComments(slug: string, sort: string) {
  'use cache'
  cacheLife('hours')
  return db.comments.list({ slug, sort })
}
```

**JavaScript**

```jsx highlight={20} title="app/post/[slug]/page.js" 
import { Suspense } from 'react'
import { cookies } from 'next/headers'
import { cacheLife, navigation } from 'next/cache'

export default function Page({ params }) {
  return (
    <>
      <Suspense fallback={<p>Loading post...</p>}>
        <PostBody params={params} /> {/* in a per-link prefetch */}
      </Suspense>
      <Suspense fallback={<p>Loading comments...</p>}>
        {/* the fallback is in the prefetch, the comments are not */}
        <Comments params={params} />
      </Suspense>
    </>
  )
}

async function Comments({ params }) {
  await navigation() // runtime work below renders on navigation
  const { slug } = await params
  const sort = (await cookies()).get('comment-sort')?.value ?? 'newest'
  const items = await getComments(slug, sort)
  return <CommentList items={items} />
}

async function getComments(slug, sort) {
  'use cache'
  cacheLife('hours')
  return db.comments.list({ slug, sort })
}
```

评论按 slug 抓取，所以预取它们会消耗一次按链接的预取。在该数据访问之前等待 `navigation()`，可以让评论不进入预取，因此它们会在用户导航时渲染。

slug 和 cookie 都在 `navigation()` 之下读取，并作为参数传入，因此 `getComments` 按文章和排序方式缓存，而不是按访问者缓存。被推迟的内容渲染时 URL 已经解析完毕，所以 `params` 在 `navigation()` 之下可用。

把该指令放在它下面调用的函数上，就像这里的 `getComments` 一样。不允许在缓存作用域（例如 [`use cache`](../directives/use-cache.md) 或 [`use cache: private`](../directives/use-cache-private.md)）内等待 `navigation()`。

## `navigation()` 与 `connection()` 的区别

[`connection()`](./connection.md) 函数等待真实的请求。其后的代码会被排除在预渲染和每次预取之外，因此永远不会出现在静态输出中。

等待 `navigation()` 只会改变其后代码的加载时机。静态预渲染仍会包含它，而 [`prefetch="navigation"`](#prefetching-deferred-content-for-a-likely-navigation) 的链接可以在点击之前加载它。

当工作必须为真实请求运行时，使用 `connection()`。当工作可复用但应等到用户导航时，使用 `navigation()`。

## 何时使用

当 `navigation()` 下面的内容生成成本高，且 App Shell 和按链接预取都不应生成它时，请使用它。

运行时的 App Shell 和运行时的按链接预取都不会运行那段代码，因此它的上游请求在用户导航之前不会发出。

把内容留在未缓存状态也能让它不进入预取，但会放弃它的缓存生命周期。

使用 `navigation()` 时，内容可以用 [`use cache`](../directives/use-cache.md) 缓存，设定生命周期，并推迟到导航时。给它设置五分钟或更长的 [`stale`](./cacheLife.md#stale) 时间，客户端路由会在用户首次导航进入该路由之后复用它。低于这个时长时，[较短的生命周期会让它不进入 App Shell](./cacheLife.md#prerendering-behavior)，因此每次导航都会重新抓取。

### 保持路由的预取为静态

当对 [`cookies()`](./cookies.md)、[`headers()`](./headers.md)、`params` 和 `searchParams` 的每一次读取都位于 `navigation()` 之下时，预取所触发的预渲染产出不会超过构建时已经生成的静态输出，因此预取会直接由该输出提供。这样塑造路由是一种可选的优化：静态响应可以缓存在 CDN 上，因此指向该路由的链接完全不消耗服务器 CPU。

```tsx highlight={17} title="app/feed/page.tsx"
import { Suspense } from 'react'
import { cookies } from 'next/headers'
import { navigation } from 'next/cache'

export default function Page() {
  return (
    <>
      <FeedHeader /> {/* static, and so is the whole prefetch */}
      <Suspense fallback={<p>Loading stories...</p>}>
        <Stories />
      </Suspense>
    </>
  )
}

async function Stories() {
  await navigation()
  const topic = (await cookies()).get('topic')?.value ?? 'all'
  return <StoryList items={await getStories(topic)} />
}
```

### 为可能的导航预取被推迟的内容

对大多数链接来说，App Shell 和按链接的预取就是合适的起点。在 `<Link>` 上设置 `prefetch="navigation"` 是一种按链接的细化，适用于已经用 `navigation()` 推迟工作的路由。对于用户很可能会跟随的链接（例如系列文章中的下一篇），可以用它在点击之前加载被推迟的内容：

**TypeScript**

```tsx title="app/post/[slug]/next-post.tsx" 
import Link from 'next/link'

export function NextPost({ slug }: { slug: string }) {
  return (
    <Link href={`/post/${slug}`} prefetch="navigation">
      Next post
    </Link>
  )
}
```

**JavaScript**

```jsx title="app/post/[slug]/next-post.js" 
import Link from 'next/link'

export function NextPost({ slug }) {
  return (
    <Link href={`/post/${slug}`} prefetch="navigation">
      Next post
    </Link>
  )
}
```

在文章页上，预取会越过 `navigation()`，但不会越过未缓存的数据：

**TypeScript**

```tsx highlight={7,10} title="app/post/[slug]/page.tsx" 
import { Suspense } from 'react'

export default function Page({ params }: PageProps<'/post/[slug]'>) {
  return (
    <>
      <Suspense fallback={<p>Loading comments...</p>}>
        <Comments params={params} /> {/* in the prefetch */}
      </Suspense>
      <Suspense fallback={<p>Loading views...</p>}>
        <ViewCount params={params} /> {/* renders on navigation */}
      </Suspense>
    </>
  )
}

async function ViewCount({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params
  const views = await getViewCount(slug)
  return <p>{views} views</p>
}

async function getViewCount(slug: string) {
  return db.views.count({ slug }) // uncached, read on every request
}
```

**JavaScript**

```jsx highlight={7,10} title="app/post/[slug]/page.js" 
import { Suspense } from 'react'

export default function Page({ params }) {
  return (
    <>
      <Suspense fallback={<p>Loading comments...</p>}>
        <Comments params={params} /> {/* in the prefetch */}
      </Suspense>
      <Suspense fallback={<p>Loading views...</p>}>
        <ViewCount params={params} /> {/* renders on navigation */}
      </Suspense>
    </>
  )
}

async function ViewCount({ params }) {
  const { slug } = await params
  const views = await getViewCount(slug)
  return <p>{views} views</p>
}

async function getViewCount(slug) {
  return db.views.count({ slug }) // uncached, read on every request
}
```

评论来自[上面的示例](#usage)中的 `Comments` 组件，它在读取数据之前等待 `navigation()`，因此评论在用户导航时立即出现。浏览量是未缓存的，所以它仍会在导航时渲染。

当被推迟的内容读取请求数据（例如 cookie 或未被预渲染的 param）时，这些预取中的每一个都是针对一个用户和一个链接的服务器渲染，因此请权衡用户跟随该链接的频率。

不读取任何请求数据的被推迟内容已经在构建的静态输出中，因此任何链接都能加载它，无需额外开启。要要求整个路由都如此，请设置 [`ensureStatic = 'navigation'`](../file-conventions/route-segment-config/ensureStatic.md#navigation)。

未启用 Partial Prefetching 时，`prefetch="navigation"` 的行为等同于 `prefetch={true}`。要从代码中发起同样的预取，请调用 [`router.prefetch(href, { kind: 'navigation' })`](./use-router.md#routerprefetch)。

## Good to know

- 该函数对页面的首次加载没有影响。
- 在 `navigation()` 之下读取 `cookies()` 或 `headers()` 并不会让 App Shell 或按链接的预取按请求渲染，因此它们仍可由静态输出提供。这些访问会被忽略，因为它们在预取中本来也不会解析。
- 在 `<Suspense>` 边界之外调用会在开发模式下触发 [Instant Insight](https://nextjs.org/docs/messages/instant-navigation-stage)。完全预渲染的路由不受影响，但该提示指出：如果该路由之后需要运行时渲染，这次调用会在没有回退内容的情况下推迟内容。
- 在 `use cache`、`use cache: private`、[`unstable_cache()`](./unstable_cache.md)、[`after()`](./after.md)、[`generateStaticParams`](./generate-static-params.md) 或客户端组件中调用它会抛出错误。

## 参考

### 类型

```ts
function navigation(): Promise<void>
```

### 参数

- 该函数不接受任何参数。

### 返回值

一个 `Promise<void>`。它不应该被消费。

## 版本历史

| 版本      | 变更                                                                                               |
| --------- | -------------------------------------------------------------------------------------------------- |
| `v16.4.0` | 引入 `navigation`，取代了早期 canary 版本中使用的 `unstable_navigation` 名称。                     |

- [优化预取](../../guides/optimizing-prefetching.md)：解析按链接的 URL 数据、把会话数据包含进 App Shell，或把成本高的工作推迟到更晚的导航阶段。
- [保持页面静态](../../guides/keeping-pages-static.md)：在应用变化时让选定的路由输出保持静态。
- [prefetch](./prefetch.md)：用 prefetch 函数把运行时工作推迟到按链接的预取或导航时。
- [connection](./connection.md)：connection 函数的 API 参考。
- [partialPrefetching](../config/next-config-js/partialPrefetching.md)：把默认的链接预取行为配置为只抓取每个路由的静态部分。
