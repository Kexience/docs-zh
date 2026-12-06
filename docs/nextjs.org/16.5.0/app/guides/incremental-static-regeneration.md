---
source_url: https://nextjs.org/docs/app/guides/incremental-static-regeneration
source_hash: sha256:711c47af64c9702e0f4a65affa759e1d632a717a6e1abe4f0e2014cb31f64352
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何实现增量静态再生（ISR）

**示例**

- [Next.js Commerce](https://vercel.com/templates/next.js/nextjs-commerce)
- [On-Demand ISR](https://on-demand-isr.vercel.app)
- [Next.js Forms](https://github.com/vercel/next.js/tree/canary/examples/next-forms)

> **Good to know:**
>
> 本指南介绍的是未启用 Cache Components 的 ISR。如果你使用 [`cacheComponents`](../api-reference/config/next-config-js/cacheComponents.md)，请改看[配合 Cache Components 使用 ISR](./incremental-static-regeneration-cache-components.md)。

增量静态再生（ISR）让你能够：

- 无需重建整个站点即可更新静态内容
- 通过为大多数请求提供预渲染的静态页面来降低服务器负载
- 确保自动为页面添加正确的 `cache-control` 头
- 处理大量内容页面而无需长时间的 `next build`

下面是一个最小示例：

**TypeScript**

```tsx title="app/blog/[id]/page.tsx" 
interface Post {
  id: string
  title: string
  content: string
}

// Next.js will invalidate the cache when a
// request comes in, at most once every 60 seconds.
export const revalidate = 60

export async function generateStaticParams() {
  const posts: Post[] = await fetch('https://api.vercel.app/blog').then((res) =>
    res.json()
  )
  return posts.map((post) => ({
    id: String(post.id),
  }))
}

export default async function Page({
  params,
}: {
  params: Promise<{ id: string }>
}) {
  const { id } = await params
  const post: Post = await fetch(`https://api.vercel.app/blog/${id}`).then(
    (res) => res.json()
  )
  return (
    <main>
      <h1>{post.title}</h1>
      <p>{post.content}</p>
    </main>
  )
}
```

**JavaScript**

```jsx title="app/blog/[id]/page.jsx" 
// Next.js will invalidate the cache when a
// request comes in, at most once every 60 seconds.
export const revalidate = 60

export async function generateStaticParams() {
  const posts = await fetch('https://api.vercel.app/blog').then((res) =>
    res.json()
  )
  return posts.map((post) => ({
    id: String(post.id),
  }))
}

export default async function Page({ params }) {
  const { id } = await params
  const post = await fetch(`https://api.vercel.app/blog/${id}`).then((res) =>
    res.json()
  )
  return (
    <main>
      <h1>{post.title}</h1>
      <p>{post.content}</p>
    </main>
  )
}
```

这个示例的工作方式如下：

1. [`generateStaticParams`](../api-reference/functions/generate-static-params.md)通过返回要预渲染的文章列表，为该动态路由启用 ISR
2. 在 `next build` 期间，会为每篇文章预渲染一个页面
3. 对这些页面的所有请求（例如 `/blog/1`）都会被缓存并即时返回
4. 60 秒过去后，下一次请求仍会返回缓存的（此时已陈旧的）页面
5. 缓存失效，页面新版本开始在后台生成
6. 成功生成后，下一次请求会返回更新后的页面，并为其缓存以服务后续请求
7. 如果请求 `/blog/26` 且它存在，该页面会按需生成。可以通过使用不同的 [dynamicParams](../api-reference/file-conventions/route-segment-config/dynamicParams.md)值来改变这一行为。不过，如果文章不存在，则返回 404。

## 参考

### 路由段配置

- [`revalidate`](./caching-without-cache-components.md#route-segment-config-revalidate)
- [`dynamicParams`](../api-reference/file-conventions/route-segment-config/dynamicParams.md)

### 函数

- [`generateStaticParams`](../api-reference/functions/generate-static-params.md)
- [`revalidatePath`](../api-reference/functions/revalidatePath.md)
- [`revalidateTag`](../api-reference/functions/revalidateTag.md)

## 示例

### 基于时间的重新验证

下面的示例在 /blog 上获取并显示博客文章列表。一小时过去后，下一位访客仍会立即收到页面缓存的（陈旧）版本，从而获得快速响应。同时，Next.js 会在后台触发新版本的生成。新版本成功生成后，它会替换缓存版本，后续访客将收到更新后的内容。

**TypeScript**

```tsx title="app/blog/page.tsx" 
interface Post {
  id: string
  title: string
  content: string
}

export const revalidate = 3600 // invalidate every hour

export default async function Page() {
  const data = await fetch('https://api.vercel.app/blog')
  const posts: Post[] = await data.json()
  return (
    <main>
      <h1>Blog Posts</h1>
      <ul>
        {posts.map((post) => (
          <li key={post.id}>{post.title}</li>
        ))}
      </ul>
    </main>
  )
}
```

**JavaScript**

```jsx title="app/blog/page.js" 
export const revalidate = 3600 // invalidate every hour

export default async function Page() {
  const data = await fetch('https://api.vercel.app/blog')
  const posts = await data.json()
  return (
    <main>
      <h1>Blog Posts</h1>
      <ul>
        {posts.map((post) => (
          <li key={post.id}>{post.title}</li>
        ))}
      </ul>
    </main>
  )
}
```

我们建议设置较长的重新验证时间。例如用 1 小时而不是 1 秒。如果你需要更高的精度，可以考虑按需重新验证。如果你需要实时数据，可以考虑改用[动态渲染](../glossary.md#dynamic-rendering)。

### 使用 `revalidatePath` 按需重新验证

若需要更精确的重新验证方式，可以使用 `revalidatePath` 函数按需使缓存页面失效。

例如，在添加新文章后会调用这个服务器操作。无论你的服务器组件如何获取数据，是使用 `fetch` 还是连接数据库，这都会使整个路由的缓存失效。对该路由的下一次请求会触发重新生成并返回最新数据，随后这些数据会被缓存以服务后续请求。

> **Note:**
>
> `revalidatePath` 会使缓存条目失效，但重新生成发生在下一次请求时。如果你想立即主动重新生成缓存条目，而不是等待下一次请求，可以使用 Pages Router 的 [`res.revalidate`](https://nextjs.org/docs/pages/guides/incremental-static-regeneration#on-demand-validation-with-resrevalidate)方法。我们正在添加新方法，以为 App Router 提供主动重新生成能力。

**TypeScript**

```ts title="app/actions.ts" 
'use server'

import { revalidatePath } from 'next/cache'

export async function createPost() {
  // Invalidate the cache for the /posts route
  revalidatePath('/posts')
}
```

**JavaScript**

```js title="app/actions.js" 
'use server'

import { revalidatePath } from 'next/cache'

export async function createPost() {
  // Invalidate the cache for the /posts route
  revalidatePath('/posts')
}
```

[查看演示](https://on-demand-isr.vercel.app)并[浏览源码](https://github.com/nextjs/on-demand-isr)。

### 使用 `revalidateTag` 按需重新验证

大多数用例下，优先重新验证整个路径。如果你需要更细粒度的控制，可以使用 `revalidateTag` 函数。例如，你可以为单个 `fetch` 调用打标签：

**TypeScript**

```tsx title="app/blog/page.tsx" 
export default async function Page() {
  const data = await fetch('https://api.vercel.app/blog', {
    next: { tags: ['posts'] },
  })
  const posts = await data.json()
  // ...
}
```

**JavaScript**

```jsx title="app/blog/page.js" 
export default async function Page() {
  const data = await fetch('https://api.vercel.app/blog', {
    next: { tags: ['posts'] },
  })
  const posts = await data.json()
  // ...
}
```

如果你使用 ORM 或连接数据库，可以使用 `unstable_cache`：

**TypeScript**

```tsx title="app/blog/page.tsx" 
import { unstable_cache } from 'next/cache'
import { db, posts } from '@/lib/db'

const getCachedPosts = unstable_cache(
  async () => {
    return await db.select().from(posts)
  },
  ['posts'],
  { revalidate: 3600, tags: ['posts'] }
)

export default async function Page() {
  const posts = getCachedPosts()
  // ...
}
```

**JavaScript**

```jsx title="app/blog/page.js" 
import { unstable_cache } from 'next/cache'
import { db, posts } from '@/lib/db'

const getCachedPosts = unstable_cache(
  async () => {
    return await db.select().from(posts)
  },
  ['posts'],
  { revalidate: 3600, tags: ['posts'] }
)

export default async function Page() {
  const posts = getCachedPosts()
  // ...
}
```

然后你可以在[服务器操作](../getting-started/mutating-data.md)或[路由处理器](../api-reference/file-conventions/route.md)中使用 `revalidateTag`：

**TypeScript**

```ts title="app/actions.ts" 
'use server'

import { revalidateTag } from 'next/cache'

export async function createPost() {
  // Invalidate all data tagged with 'posts'
  revalidateTag('posts', 'max')
}
```

**JavaScript**

```js title="app/actions.js" 
'use server'

import { revalidateTag } from 'next/cache'

export async function createPost() {
  // Invalidate all data tagged with 'posts'
  revalidateTag('posts', 'max')
}
```

### 处理未捕获的异常

如果在尝试重新验证数据时抛出错误，最后一次成功生成的数据会继续从缓存中提供。在下一次请求时，Next.js 会重试重新验证数据。[了解更多关于错误处理的内容](../getting-started/error-handling.md)。

### 自定义缓存位置

如果你想把缓存的页面和数据持久化到持久存储，或在多个容器或 Next.js 应用实例之间共享缓存，可以配置 Next.js 的缓存位置。[了解更多](./self-hosting.md#caching-and-isr)。

## 故障排查

### 在本地开发中调试缓存数据

如果你使用 `fetch` API，可以添加额外日志来了解哪些请求被缓存、哪些未被缓存。[了解更多关于 `logging` 选项的内容](../api-reference/config/next-config-js/logging.md)。

```jsx title="next.config.js"
module.exports = {
  logging: {
    fetches: {
      fullUrl: true,
    },
  },
}
```

### 验证生产环境的正确行为

要验证页面在生产环境中是否被正确缓存和重新验证，你可以在本地运行 `next build`，然后运行 `next start` 启动生产版 Next.js 服务器进行测试。

这会让你能像在生产环境中一样测试 ISR 行为。如需进一步调试，请把以下环境变量添加到你的 `.env` 文件：

```bash title=".env"
NEXT_PRIVATE_DEBUG_CACHE=1
```

这会让 Next.js 服务器控制台记录 ISR 缓存的命中与未命中。你可以检查输出，了解 `next build` 期间生成了哪些页面，以及按需访问路径时页面是如何更新的。

## 注意事项

- ISR 仅在使用 Node.js 运行时（默认）时受支持。
- 创建[静态导出](./static-exports.md)时不支持 ISR。
- 如果预渲染路由中有多个 `fetch` 请求，且各有不同的 `revalidate` 频率，ISR 会使用其中最短的时间。不过，那些重新验证频率仍会被[缓存](../getting-started/caching.md)遵守。
- 如果路由上使用的任何 `fetch` 请求的 `revalidate` 时间为 `0`，或有显式的 `no-store`，该路由会被动态渲染。
- 按需 ISR 请求不会执行代理，这意味着代理中的任何路径重写或逻辑都不会应用。请确保重新验证的是确切路径。例如用 `/post/1`，而不是被重写后的 `/post-1`。
- 运行多个实例时，默认的文件系统缓存是每个实例独立的。按需重新验证只会使收到调用的实例失效。使用共享的[自定义缓存处理器](../api-reference/config/next-config-js/incrementalCacheHandlerPath.md)在实例间协调。完整架构参见[重新验证工作机制](./how-revalidation-works.md)。
- 后台重新生成（stale-while-revalidate）在收到触发请求的实例上运行。在按请求计费的平台上，这类后台工作会计入额外计算量。
- 你可以使用 `x-nextjs-cache` 响应头观察缓存行为。取值为 `HIT`（从缓存提供）、`STALE`（从缓存提供，正在后台重新验证）、`MISS`（不在缓存中，重新渲染）或 `REVALIDATED`（通过按需重新验证重新生成）。

## 平台支持

| 部署选项                                                            | 是否支持         |
| ------------------------------------------------------------------- | ---------------- |
| [Node.js 服务器](../getting-started/deploying.md#nodejs-server) | 是               |
| [Docker 容器](../getting-started/deploying.md#docker)           | 是               |
| [静态导出](../getting-started/deploying.md#static-export)       | 否               |
| [适配器](../getting-started/deploying.md#adapters)              | 视平台而定       |

了解在自托管 Next.js 时如何[配置 ISR](./self-hosting.md#caching-and-isr)。

## 版本历史

| 版本      | 变更                                                                                |
| --------- | ----------------------------------------------------------------------------------- |
| `v14.1.0` | 自定义 `cacheHandler` 稳定。                                                        |
| `v13.0.0` | 引入 App Router。                                                                   |
| `v12.2.0` | Pages Router：按需 ISR 稳定                                                         |
| `v12.0.0` | Pages Router：[感知机器人的 ISR 回退](https://nextjs.org/blog/next-12#bot-aware-isr-fallback)已添加。 |
| `v9.5.0`  | Pages Router：[稳定版 ISR 引入](https://nextjs.org/blog/next-9-5)。                                   |
