---
source_url: https://nextjs.org/docs/app/guides/client-side-data-fetching/tanstack-query
source_hash: sha256:ae627fbcf5a4ec3e7b2d1278f9b7915f41ab9e8c8d922dcdf3c5443cc3dd5a64
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何使用 TanStack Query 获取客户端数据

使用 [TanStack Query](https://tanstack.com/query) 在客户端组件中获取数据、从服务器组件提供初始数据，并把浏览器端的变更与服务端缓存数据协调起来。参考[客户端数据获取](../client-side-data-fetching.md)选择合适的模式。

## 设置提供者

把使用 TanStack Query 的路由包裹在 `QueryClientProvider` 中。为每次服务端渲染创建新的 query client，而在浏览器中复用一个 query client：

```tsx title="app/products/providers.tsx"
'use client'

import type { ReactNode } from 'react'
import { QueryClient, QueryClientProvider } from '@tanstack/react-query'

let browserQueryClient: QueryClient | undefined

function getQueryClient() {
  // Keep server requests isolated and preserve the browser cache across renders.
  if (typeof window === 'undefined') return new QueryClient()
  browserQueryClient ??= new QueryClient()
  return browserQueryClient
}

export function Providers({ children }: { children: ReactNode }) {
  return (
    <QueryClientProvider client={getQueryClient()}>
      {children}
    </QueryClientProvider>
  )
}
```

从最近的共享布局中渲染该提供者：

```tsx title="app/products/layout.tsx"
import { Providers } from './providers'

export default function Layout({ children }: LayoutProps<'/products'>) {
  return <Providers>{children}</Providers>
}
```

参见[示例源码中完整的提供者设置](https://github.com/nextjs/next-spa-patterns/tree/main/app/react-query)，或在 [TanStack Query Advanced SSR 指南](https://tanstack.com/query/latest/docs/framework/react/guides/advanced-ssr)中了解提供者选项。

## 在客户端获取数据

当初始视图可以等水合之后由浏览器发起请求时，TanStack Query 完全可以只在浏览器中获取数据。根据加载 UI 应当出现的位置，选择[内联加载状态或 Suspense 加载状态](../client-side-data-fetching.md#choose-a-client-fetching-pattern)。在这些示例中，`query` 初始为空，水合后由客户端状态更新。

当组件需要自己渲染加载状态和错误状态时，使用 `useQuery`。`enabled` 选项会把请求推迟到交互提供输入之后：

```tsx title="app/product-autocomplete.tsx"
'use client'

import { useQuery } from '@tanstack/react-query'

type Product = { id: string; name: string }

async function searchProducts(query: string): Promise<Product[]> {
  const response = await fetch(
    `/api/products?query=${encodeURIComponent(query)}`
  )
  if (!response.ok) throw new Error('Failed to fetch products')
  return response.json()
}

export function ProductAutocomplete({ query }: { query: string }) {
  const {
    data = [],
    error,
    isPending,
  } = useQuery({
    queryKey: ['product-search', query],
    queryFn: () => searchProducts(query),
    enabled: query.length > 0,
  })

  if (!query) return null
  if (error) return <p>Failed to load products.</p>
  if (isPending) return <p>Loading products...</p>

  return (
    <ul>
      {data.map((product) => (
        <li key={product.id}>{product.name}</li>
      ))}
    </ul>
  )
}
```

了解更多：[TanStack Query 查询](https://tanstack.com/query/latest/docs/framework/react/guides/queries)。

## 使用 Suspense 加载客户端数据

当希望由最近的 Suspense 边界定义加载 UI 时，使用 `useSuspenseQuery`。把可交互的外壳放在边界之外，这样在结果加载期间它仍然可用：

```tsx title="app/product-autocomplete.tsx"
'use client'

import { useSuspenseQuery } from '@tanstack/react-query'
import { Suspense } from 'react'

type Product = { id: string; name: string }

async function searchProducts(query: string): Promise<Product[]> {
  const response = await fetch(
    `/api/products?query=${encodeURIComponent(query)}`
  )
  if (!response.ok) throw new Error('Failed to fetch products')
  return response.json()
}

export function ProductAutocomplete({ query }: { query: string }) {
  if (!query) return null

  return (
    <Suspense fallback={<p>Loading products...</p>}>
      <ProductResults query={query} />
    </Suspense>
  )
}

function ProductResults({ query }: { query: string }) {
  const { data } = useSuspenseQuery({
    queryKey: ['product-search', query],
    queryFn: () => searchProducts(query),
  })

  return (
    <ul>
      {data.map((product) => (
        <li key={product.id}>{product.name}</li>
      ))}
    </ul>
  )
}
```

如果初始请求失败，`useSuspenseQuery` 会把错误向上传播到最近的[错误边界](../../getting-started/error-handling.md#nested-error-boundaries)。

查询有了数据之后，同一查询后续的重新获取会保持缓存数据继续渲染，而不会再次显示 Suspense 回退内容。用 `isFetching` 提供后台刷新的反馈。

如果初始视图就需要数据，请按下文所述从服务器组件提供。

> **Good to know:**
>
> 同一个组件中的多个 `useSuspenseQuery` 调用会串行执行。请把相互独立的查询放在兄弟组件中，或使用 [`useSuspenseQueries`](https://tanstack.com/query/latest/docs/framework/react/reference/useSuspenseQueries)。了解更多关于[请求瀑布](https://tanstack.com/query/latest/docs/framework/react/guides/request-waterfalls)的内容。

## 从服务器组件提供初始数据

当初始渲染就需要数据，并且之后仍应由 TanStack Query 在浏览器中继续管理时，使用[服务器提供数据的模式](../client-side-data-fetching.md#choose-a-client-fetching-pattern)。服务器组件可以在客户端接管之前提供初始查询数据。

TanStack Query 5.40.0 或更高版本可以脱水（dehydrate）处于待处理状态的查询。启动 `prefetchQuery` 时不要 await 它，然后把脱水后的状态传给 `<HydrationBoundary>`。在服务端要覆盖 `queryFn`，因为路由处理器的相对 URL 只能在浏览器中解析：

**TypeScript**

```tsx title="app/products/[id]/page.tsx" 
import { Suspense } from 'react'
import {
  defaultShouldDehydrateQuery,
  dehydrate,
  HydrationBoundary,
  QueryClient,
} from '@tanstack/react-query'
import { getProduct } from './data'
import { productCache } from './product-cache'
import { ProductView } from './product-view'

export default function Page({ params }: PageProps<'/products/[id]'>) {
  return (
    <Suspense fallback={<p>Loading…</p>}>
      {params.then(({ id }) => (
        <ProductData id={id} />
      ))}
    </Suspense>
  )
}

function ProductData({ id }: { id: string }) {
  const queryClient = new QueryClient()

  // Not awaited, so rendering is not blocked.
  void queryClient.prefetchQuery({
    ...productCache.options(id),
    queryFn: () => getProduct(id),
  })

  return (
    <HydrationBoundary
      state={dehydrate(queryClient, {
        shouldDehydrateQuery: (query) =>
          defaultShouldDehydrateQuery(query) ||
          query.state.status === 'pending',
      })}
    >
      <ProductView id={id} />
    </HydrationBoundary>
  )
}
```

**JavaScript**

```jsx title="app/products/[id]/page.js" 
import { Suspense } from 'react'
import {
  defaultShouldDehydrateQuery,
  dehydrate,
  HydrationBoundary,
  QueryClient,
} from '@tanstack/react-query'
import { getProduct } from './data'
import { productCache } from './product-cache'
import { ProductView } from './product-view'

export default function Page({ params }) {
  return (
    <Suspense fallback={<p>Loading…</p>}>
      {params.then(({ id }) => (
        <ProductData id={id} />
      ))}
    </Suspense>
  )
}

function ProductData({ id }) {
  const queryClient = new QueryClient()

  // Not awaited, so rendering is not blocked.
  void queryClient.prefetchQuery({
    ...productCache.options(id),
    queryFn: () => getProduct(id),
  })

  return (
    <HydrationBoundary
      state={dehydrate(queryClient, {
        shouldDehydrateQuery: (query) =>
          defaultShouldDehydrateQuery(query) ||
          query.state.status === 'pending',
      })}
    >
      <ProductView id={id} />
    </HydrationBoundary>
  )
}
```

服务端与客户端组件必须使用相同的查询 key。把 key 和查询选项放在一起，让两处调用共享同一个标识：

**TypeScript**

```ts title="app/products/[id]/product-cache.ts" 
import { queryOptions } from '@tanstack/react-query'

export type Product = { id: string; name: string }

export const productCache = {
  key: (id: string) => ['product', id] as const,
  options: (id: string) =>
    queryOptions({
      queryKey: productCache.key(id),
      queryFn: async (): Promise<Product> => {
        const res = await fetch(`/api/products/${id}`)
        if (!res.ok) throw new Error('Failed to fetch product')
        return res.json()
      },
      staleTime: 30_000,
    }),
}
```

**JavaScript**

```js title="app/products/[id]/product-cache.js" 
import { queryOptions } from '@tanstack/react-query'

export const productCache = {
  key: (id) => ['product', id],
  options: (id) =>
    queryOptions({
      queryKey: productCache.key(id),
      queryFn: async () => {
        const res = await fetch(`/api/products/${id}`)
        if (!res.ok) throw new Error('Failed to fetch product')
        return res.json()
      },
      staleTime: 30_000,
    }),
}
```

查询函数获取的是[路由处理器](../../api-reference/file-conventions/route.md)，这样它才能在客户端运行。`staleTime` 让水合的数据在 30 秒内保持新鲜，从而避免客户端立即重新获取。请根据数据变化的快慢选择时长。

较大的功能可以把查询选项放在单独的、面向客户端的模块中，只要每个调用方都从同一个缓存契约导入 key。了解更多关于 [TanStack Query 默认值](https://tanstack.com/query/latest/docs/framework/react/guides/important-defaults)的内容。

与 SWR 一样，`params.then()` 在 `<Suspense>` 内解析出 `id`，而 `ProductData` 在边界之下进行预取。

客户端组件用 `useSuspenseQuery` 读取相同的查询 key（若想内联渲染 `isPending` 和 `error` 状态，则用 `useQuery`）：

**TypeScript**

```tsx title="app/products/[id]/product-view.tsx" 
'use client'

import { useSuspenseQuery } from '@tanstack/react-query'
import { productCache } from './product-cache'

export function ProductView({ id }: { id: string }) {
  const { data } = useSuspenseQuery(productCache.options(id))

  return <h1>{data.name}</h1>
}
```

**JavaScript**

```jsx title="app/products/[id]/product-view.js" 
'use client'

import { useSuspenseQuery } from '@tanstack/react-query'
import { productCache } from './product-cache'

export function ProductView({ id }) {
  const { data } = useSuspenseQuery(productCache.options(id))

  return <h1>{data.name}</h1>
}
```

了解更多：[TanStack Query Advanced SSR](https://tanstack.com/query/latest/docs/framework/react/guides/advanced-ssr)。

## 使用 Cache Components 缓存服务器提供的数据

使用此模式前，先在 `next.config.ts` 中启用 [`cacheComponents`](../../api-reference/config/next-config-js/cacheComponents.md)。之后你就可以缓存提供给 TanStack Query 的服务端数据。添加 [`use cache`](../../api-reference/directives/use-cache.md)、选择 [`cacheLife`](../../api-reference/functions/cacheLife.md) 配置，并应用 [`cacheTag`](../../api-reference/functions/cacheTag.md)，以便变更操作可以让它失效：

**TypeScript**

```ts title="app/products/[id]/data.ts" 
import { cacheLife, cacheTag } from 'next/cache'
import type { Product } from './product-cache'

export async function getProduct(id: string): Promise<Product> {
  'use cache'
  cacheLife('max')
  cacheTag(`product:${id}`)

  const product = await db.product.findUnique({ where: { id } })
  if (!product) throw new Error('Product not found')
  return product
}
```

**JavaScript**

```js title="app/products/[id]/data.js" 
import { cacheLife, cacheTag } from 'next/cache'

export async function getProduct(id) {
  'use cache'
  cacheLife('max')
  cacheTag(`product:${id}`)

  const product = await db.product.findUnique({ where: { id } })
  if (!product) throw new Error('Product not found')
  return product
}
```

这个示例使用 `cacheLife('max')`，因为写入会使产品标签失效。在缓存配置中，`stale` 控制 Next.js 客户端缓存可以复用预取载荷的时长，而 `revalidate` 和 `expire` 控制服务器缓存。如果服务端的值应随时间刷新，请选择更短的配置。

TanStack Query 拥有独立的浏览器缓存，因此它的 `staleTime` 不必与 `cacheLife` 匹配。

启用 Cache Components 后，Next.js 也会预渲染客户端组件。把初始渲染期间需要使用的查询放在 [Suspense](../../getting-started/fetching-data.md#streaming) 之后。TanStack Query 在创建活动查询状态时可能会读取当前时间，而边界让 Next.js 可以推迟这项工作，而不是抛出[当前时间预渲染错误](https://nextjs.org/docs/messages/blocking-prerender-current-time-client)。

当同一次变更既要更新浏览器缓存又要让缓存的服务端数据失效时，可以在一个共享契约中定义这两个标识：

```diff title="app/products/[id]/product-cache.ts"
 export const productCache = {
   key: (id: string) => ['product', id] as const,
+  tag: (id: string) => `product:${id}`,
   // ...
 }
```

```diff title="app/products/[id]/product-cache.js"
 export const productCache = {
   key: (id) => ['product', id],
+  tag: (id) => `product:${id}`,
   // ...
 }
```

服务器函数随后可以调用 `cacheTag(productCache.tag(id))`。请让这个契约不包含仅限服务端或仅限客户端的导入，以便两层缓存都能复用它。

> **Good to know:**
>
> TanStack Query 的 `dehydrate()` 会在 Cache Components 预渲染期间读取当前时间。对于缓存初始数据，请使用[可预渲染的水合辅助函数](#build-a-prerenderable-hydration-state)。

## 变更之后协调服务端与客户端缓存

水合提供客户端缓存的初始值。水合之后，TanStack Query 拥有浏览器端的副本及其重新验证。对于被复用的数据，请把查询 key 和服务端标签放在同一个缓存契约中：

**TypeScript**

```ts title="app/activity/activity-cache.ts" 
export const activityCache = {
  key: ['activity', 'unread'] as const,
  tag: (userId: string) => `activity:${userId}`,
}
```

**JavaScript**

```js title="app/activity/activity-cache.js" 
export const activityCache = {
  key: ['activity', 'unread'],
  tag: (userId) => `activity:${userId}`,
}
```

执行变更时，使用 `useMutation` 的 [`onMutate`](https://tanstack.com/query/latest/docs/framework/react/guides/optimistic-updates) 回调立即更新缓存，并在写入失败时于 `onError` 中恢复先前的值。下面的示例在操作成功后保留乐观值，因为最终值是已知的：

**TypeScript**

```tsx title="app/activity/mark-read-button.tsx" 
'use client'

import { useMutation, useQueryClient } from '@tanstack/react-query'
import { markActivityReadAction } from './actions'
import { activityCache } from './activity-cache'

export function MarkReadButton() {
  const queryClient = useQueryClient()
  const queryKey = activityCache.key

  const markRead = useMutation({
    mutationFn: markActivityReadAction,
    onMutate: async () => {
      await queryClient.cancelQueries({ queryKey })
      const previous = queryClient.getQueryData(queryKey)
      queryClient.setQueryData(queryKey, { count: 0 })
      return { previous }
    },
    onError: (_error, _variables, context) => {
      queryClient.setQueryData(queryKey, context?.previous)
    },
  })

  return <button onClick={() => markRead.mutate()}>Mark read</button>
}
```

**JavaScript**

```jsx title="app/activity/mark-read-button.js" 
'use client'

import { useMutation, useQueryClient } from '@tanstack/react-query'
import { markActivityReadAction } from './actions'
import { activityCache } from './activity-cache'

export function MarkReadButton() {
  const queryClient = useQueryClient()
  const queryKey = activityCache.key

  const markRead = useMutation({
    mutationFn: markActivityReadAction,
    onMutate: async () => {
      await queryClient.cancelQueries({ queryKey })
      const previous = queryClient.getQueryData(queryKey)
      queryClient.setQueryData(queryKey, { count: 0 })
      return { previous }
    },
    onError: (_error, _variables, context) => {
      queryClient.setQueryData(queryKey, context?.previous)
    },
  })

  return <button onClick={() => markRead.mutate()}>Mark read</button>
}
```

服务器操作写入数据库，并通过 [`updateTag`](../../api-reference/functions/updateTag.md) 使带标签的服务端数据过期。给缓存的服务端查询打上 [`cacheTag`](../../api-reference/functions/cacheTag.md) 标签，使标签与之匹配：

**TypeScript**

```ts title="app/activity/actions.ts" 
'use server'

import { updateTag } from 'next/cache'
import {
  getCurrentUserId,
  markActivityRead as markActivityReadInDatabase,
} from './data'
import { activityCache } from './activity-cache'

export async function markActivityReadAction() {
  const userId = await getCurrentUserId()
  await markActivityReadInDatabase(userId)
  updateTag(activityCache.tag(userId))
}
```

**JavaScript**

```js title="app/activity/actions.js" 
'use server'

import { updateTag } from 'next/cache'
import {
  getCurrentUserId,
  markActivityRead as markActivityReadInDatabase,
} from './data'
import { activityCache } from './activity-cache'

export async function markActivityReadAction() {
  const userId = await getCurrentUserId()
  await markActivityReadInDatabase(userId)
  updateTag(activityCache.tag(userId))
}
```

乐观的查询值会更新当前屏幕。`updateTag` 确保下一次缓存的服务端读取返回最新的活动数据。

> **Good to know:**
>
> 当服务器操作修改了一处必须立即反映写入的缓存读取时，请调用 `updateTag`。未缓存的读取没有可更新的服务端标签。其他失效行为参见[客户端数据获取](../client-side-data-fetching.md#coordinate-mutations)。

## 构建可预渲染的水合状态

上面介绍的 TanStack Query 模式使用 `dehydrate()` 创建水合状态。在 Cache Components 下，`dehydrate()` 会在预渲染期间读取当前时间（`Date.now()`），从而触发[当前时间预渲染错误](https://nextjs.org/docs/messages/blocking-prerender-current-time)。

替代做法是只缓存这个时间戳，并手动构建脱水状态。用 [`use cache`](../../api-reference/directives/use-cache.md) 包裹时间读取，并使用与数据读取相同的标签。当变更使这些标签失效时，数据及其时间戳会一起推进，因此 `<HydrationBoundary>` 会在下一次导航时覆盖客户端的查询：

**TypeScript**

```tsx title="app/lib/hydrate.ts" 
import 'server-only'

import { cacheLife, cacheTag } from 'next/cache'
import {
  defaultShouldDehydrateQuery,
  QueryClient,
  type DehydratedState,
  type QueryKey,
} from '@tanstack/react-query'

type HydratedQuery = {
  queryKey: QueryKey
  data: unknown
}

type HydrationOptions = {
  tags: string[]
}

async function getHydrationUpdatedAt(tags: string[]) {
  'use cache'
  cacheTag(...tags)
  cacheLife('max')
  return Date.now()
}

export async function dehydrate(
  queries: HydratedQuery[],
  options: HydrationOptions
): Promise<DehydratedState> {
  const updatedAt = await getHydrationUpdatedAt(options.tags)

  const queryClient = new QueryClient()

  for (const query of queries) {
    queryClient.setQueryData(query.queryKey, query.data, { updatedAt })
  }

  return {
    mutations: [],
    queries: queryClient
      .getQueryCache()
      .getAll()
      .filter((query) => defaultShouldDehydrateQuery(query))
      .map((query) => ({
        dehydratedAt: updatedAt,
        queryHash: query.queryHash,
        queryKey: query.queryKey,
        state: query.state,
        ...(query.meta ? { meta: query.meta } : {}),
      })),
  }
}
```

**JavaScript**

```js title="app/lib/hydrate.js" 
import 'server-only'

import { cacheLife, cacheTag } from 'next/cache'
import { defaultShouldDehydrateQuery, QueryClient } from '@tanstack/react-query'

async function getHydrationUpdatedAt(tags) {
  'use cache'
  cacheTag(...tags)
  cacheLife('max')
  return Date.now()
}

export async function dehydrate(queries, options) {
  const updatedAt = await getHydrationUpdatedAt(options.tags)

  const queryClient = new QueryClient()

  for (const query of queries) {
    queryClient.setQueryData(query.queryKey, query.data, { updatedAt })
  }

  return {
    mutations: [],
    queries: queryClient
      .getQueryCache()
      .getAll()
      .filter((query) => defaultShouldDehydrateQuery(query))
      .map((query) => ({
        dehydratedAt: updatedAt,
        queryHash: query.queryHash,
        queryKey: query.queryKey,
        state: query.state,
        ...(query.meta ? { meta: query.meta } : {}),
      })),
  }
}
```

在拥有该数据的段中 await 该辅助函数，传入数据以及底层 `getProduct` 读取所用的相同标签。然后把结果交给 `ProductData` 里的 `<HydrationBoundary>`：

**TypeScript**

```tsx title="app/products/[id]/page.tsx" 
import { HydrationBoundary } from '@tanstack/react-query'
import { dehydrate } from '@/app/lib/hydrate'
import { getProduct } from './data'
import { productCache } from './product-cache'
import { ProductView } from './product-view'

async function ProductData({ id }: { id: string }) {
  const product = await getProduct(id)
  const state = await dehydrate(
    [{ queryKey: productCache.key(id), data: product }],
    { tags: [productCache.tag(id)] }
  )

  return (
    <HydrationBoundary state={state}>
      <ProductView id={id} />
    </HydrationBoundary>
  )
}
```

**JavaScript**

```jsx title="app/products/[id]/page.js" 
import { HydrationBoundary } from '@tanstack/react-query'
import { dehydrate } from '@/app/lib/hydrate'
import { getProduct } from './data'
import { productCache } from './product-cache'
import { ProductView } from './product-view'

async function ProductData({ id }) {
  const product = await getProduct(id)
  const state = await dehydrate(
    [{ queryKey: productCache.key(id), data: product }],
    { tags: [productCache.tag(id)] }
  )

  return (
    <HydrationBoundary state={state}>
      <ProductView id={id} />
    </HydrationBoundary>
  )
}
```

> **Good to know:**
>
> 每当水合的数据发生变化，时间戳都必须推进。该辅助函数适用于标签驱动的服务端数据，因为二者使用相同的标签。对于时间驱动的服务端数据，请从同一个缓存快照中派生数据和更新时间戳，而不要维护彼此无关的时间窗口。

查看[在线 `next-spa-patterns` 示例](https://next-spa-patterns.labs.vercel.dev/react-query)及其[源代码](https://github.com/nextjs/next-spa-patterns/tree/main/app/react-query)。了解更多关于 [TanStack Query 乐观更新](https://tanstack.com/query/latest/docs/framework/react/guides/optimistic-updates)和 [TanStack Query 文档](https://tanstack.com/query/latest/docs/framework/react/overview)的内容。

相关指南与参考。

- [获取数据](../../getting-started/fetching-data.md)：了解如何获取数据并流式渲染依赖数据的内容。
- [SPA](../single-page-applications.md)：Next.js 完全支持构建单页应用（SPA）。
- [缓存](../../getting-started/caching.md)：了解如何在 Next.js 中缓存数据和 UI
- [use cache](../../api-reference/directives/use-cache.md)：了解如何使用 "use cache" 指令在你的 Next.js 应用中缓存数据。
- [route.js](../../api-reference/file-conventions/route.md)：route.js 特殊文件的 API 参考。
- [updateTag](../../api-reference/functions/updateTag.md)：updateTag 函数的 API 参考。
