---
source_url: https://nextjs.org/docs/app/guides/client-side-data-fetching/swr
source_hash: sha256:b85b89874abbfdeb92f19bb4a3fafdb5ad85b3690f1c13659d0761337c24512c
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何使用 SWR 获取客户端数据

使用 [SWR](https://swr.vercel.app) 在客户端组件中获取数据、从服务器组件提供初始数据，并把浏览器端的变更与服务端缓存数据协调起来。参考[客户端数据获取](../client-side-data-fetching.md)选择合适的模式。

## 在客户端获取数据

当初始视图可以等水合之后由浏览器发起请求时，SWR 完全可以只在浏览器中获取数据。根据加载 UI 应当出现的位置，选择[内联加载状态或 Suspense 加载状态](../client-side-data-fetching.md#choose-a-client-fetching-pattern)。在这些示例中，`query` 初始为空，水合后由客户端状态更新。

当组件需要自己渲染加载状态和错误状态时，使用 `useSWR`。条件化的 key 会把请求推迟到交互提供输入之后：

```tsx title="app/product-autocomplete.tsx"
'use client'

import useSWR from 'swr'

type Product = { id: string; name: string }

async function fetcher(url: string): Promise<Product[]> {
  const response = await fetch(url)
  if (!response.ok) throw new Error('Failed to fetch products')
  return response.json()
}

export function ProductAutocomplete({ query }: { query: string }) {
  const {
    data = [],
    error,
    isLoading,
  } = useSWR(
    query ? `/api/products?query=${encodeURIComponent(query)}` : null,
    fetcher
  )

  if (!query) return null
  if (error) return <p>Failed to load products.</p>
  if (isLoading) return <p>Loading products...</p>

  return (
    <ul>
      {data.map((product) => (
        <li key={product.id}>{product.name}</li>
      ))}
    </ul>
  )
}
```

## 使用 Suspense 加载客户端数据

当希望由最近的 Suspense 边界定义加载 UI 时，使用 `suspense: true`。把可交互的外壳放在边界之外，这样在结果加载期间它仍然可用：

```tsx title="app/product-autocomplete.tsx"
'use client'

import { Suspense } from 'react'
import useSWR from 'swr'

type Product = { id: string; name: string }

async function fetcher(url: string): Promise<Product[]> {
  const response = await fetch(url)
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
  const { data } = useSWR(
    `/api/products?query=${encodeURIComponent(query)}`,
    fetcher,
    { suspense: true }
  )

  return (
    <ul>
      {data.map((product) => (
        <li key={product.id}>{product.name}</li>
      ))}
    </ul>
  )
}
```

使用无条件 key 时，SWR 在 Suspense 解析之后才定义 `data`。请求错误交给最近的[错误边界](../../getting-started/error-handling.md#nested-error-boundaries)处理。

当请求正在进行且没有已加载的数据可显示时，`isLoading` 为 `true`。只要请求在进行中（包括后台重新验证），`isValidating` 就为 `true`。

SWR 的 key 中应使用稳定的请求输入。渲染期间生成的值，例如 `Date.now()` 或 `new Date()`，会在重新挂载后产生新的缓存条目。如果需要滚动的时间范围，请按预期的刷新间隔更新 key。

使用 `suspense: true` 时，初始无数据的状态由 Suspense 处理。之后同一 key 的重新验证会保持当前数据继续渲染，而不会再次显示 Suspense 回退内容。用 `isValidating` 提供后台刷新的反馈。了解更多关于 [SWR 加载状态](https://swr.vercel.app/docs/advanced/understanding#combining-with-isloading-and-isvalidating-for-better-ux)的内容。

了解更多：[SWR 数据获取](https://swr.vercel.app/docs/data-fetching)。

> **Good to know:**
>
> 相互独立的 Suspense 读取渲染在兄弟组件中时可以并行开始。同一个组件中的多个 Suspense 读取会串行执行。了解更多关于[网络瀑布](../migrating/from-create-react-app.md#network-waterfalls)和 [SWR Suspense](https://swr.vercel.app/docs/suspense)的内容。

## 从服务器组件提供初始数据

当初始渲染就需要数据，并且之后仍应由 SWR 在浏览器中继续管理时，使用[服务器提供数据的模式](../client-side-data-fetching.md#choose-a-client-fetching-pattern)。在 SWR 2.3.0 和 React 19 中，服务器组件可以在客户端接管之前提供回退数据。

把 `<SWRConfig>` 的作用域限定在拥有该数据的路由段内。这样提供者能让 `fallback` 靠近其使用方，避免把功能数据加到共享布局中：

**TypeScript**

```tsx title="app/products/[id]/page.tsx" 
import { Suspense } from 'react'
import { SWRConfig } from 'swr'
import { getProduct } from './data' // some server-side function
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
  return (
    <SWRConfig
      value={{
        fallback: {
          // Not awaited: only components that read this key suspend
          [productCache.key(id)]: getProduct(id),
        },
      }}
    >
      <ProductView id={id} />
    </SWRConfig>
  )
}
```

**JavaScript**

```jsx title="app/products/[id]/page.js" 
import { Suspense } from 'react'
import { SWRConfig } from 'swr'
import { getProduct } from './data' // some server-side function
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
  return (
    <SWRConfig
      value={{
        fallback: {
          // Not awaited: only components that read this key suspend
          [productCache.key(id)]: getProduct(id),
        },
      }}
    >
      <ProductView id={id} />
    </SWRConfig>
  )
}
```

回退数据与客户端组件必须使用相同的 SWR key。把 key 定义一次，让两处调用共享同一个标识：

**TypeScript**

```ts title="app/products/[id]/product-cache.ts" 
export const productCache = {
  key: (id: string) => `/api/products/${id}`,
}
```

**JavaScript**

```js title="app/products/[id]/product-cache.js" 
export const productCache = {
  key: (id) => `/api/products/${id}`,
}
```

在页面的示例中，`params.then()` 返回的 Promise 会让回退数据保持可见，直到路由参数解析完成。随后 `ProductData` 会为 SWR 的 `fallback` 创建一个独立的、未被 await 的 `getProduct(id)` Promise。React 会通过 React 服务器组件载荷传递该 Promise，读取匹配 key 的组件会挂起，直到数据解析完成。

客户端组件使用相同的 key 通过 `useSWR` 读取数据：

**TypeScript**

```tsx title="app/products/[id]/product-view.tsx" 
'use client'

import useSWR from 'swr'
import { productCache } from './product-cache'

type Product = { id: string; name: string }

async function fetcher(url: string): Promise<Product> {
  const response = await fetch(url)
  if (!response.ok) throw new Error('Failed to fetch product')
  return response.json()
}

export function ProductView({ id }: { id: string }) {
  const { data } = useSWR(productCache.key(id), fetcher, { suspense: true })

  return <h1>{data.name}</h1>
}
```

**JavaScript**

```jsx title="app/products/[id]/product-view.js" 
'use client'

import useSWR from 'swr'
import { productCache } from './product-cache'

async function fetcher(url) {
  const response = await fetch(url)
  if (!response.ok) throw new Error('Failed to fetch product')
  return response.json()
}

export function ProductView({ id }) {
  const { data } = useSWR(productCache.key(id), fetcher, { suspense: true })

  return <h1>{data.name}</h1>
}
```

> **Good to know:**
>
> `fallback` 的 key 与 `useSWR` 的 key 必须完全一致。如果二者不一致，SWR 会忽略回退值并在客户端发起获取。

`fallback` 提供该 hook 的初始值。默认情况下，SWR 会把回退数据视为陈旧数据，并在水合之后启动浏览器端重新验证。

SWR 不为回退数据提供基于时间的新鲜度窗口。设置 `revalidateIfStale: false` 可以在 hook 携带缓存数据挂载时跳过重新验证。与 TanStack Query 的 `staleTime` 不同，这个设置对每次挂载都生效。

聚焦、重连、轮询和 `mutate` 仍然可以重新验证该 key。如需按计划刷新，请设置 [`refreshInterval`](https://swr.vercel.app/docs/revalidation#revalidate-on-interval)。

SWR 的 key 指向一个提供 `GET` 方法的[路由处理器](../../api-reference/file-conventions/route.md)。路由处理器可以调用提供回退数据的同一个 `getProduct` 函数，而浏览器则使用该 URL 进行重新验证和轮询。

了解更多：[SWR 参数与 key](https://swr.vercel.app/docs/arguments)以及[在 Next.js App Router 中使用 SWR](https://swr.vercel.app/docs/with-nextjs)。

## 使用 Cache Components 缓存服务器提供的数据

使用此模式前，先在 `next.config.ts` 中启用 [`cacheComponents`](../../api-reference/config/next-config-js/cacheComponents.md)。之后你就可以缓存用作 SWR 回退数据的服务端数据。添加 [`use cache`](../../api-reference/directives/use-cache.md)、选择 [`cacheLife`](../../api-reference/functions/cacheLife.md) 配置，并应用 [`cacheTag`](../../api-reference/functions/cacheTag.md)，以便变更操作可以让它失效：

**TypeScript**

```ts title="app/products/[id]/data.ts" 
import { cacheLife, cacheTag } from 'next/cache'

export async function getProduct(id: string) {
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

SWR 拥有独立的浏览器缓存，因此它的重新验证选项不必与 `cacheLife` 匹配。

当同一次变更既要更新浏览器缓存又要让缓存的服务端数据失效时，可以在一个共享契约中定义这两个标识：

```diff title="app/products/[id]/product-cache.ts"
 export const productCache = {
   key: (id: string) => `/api/products/${id}`,
+  tag: (id: string) => `product:${id}`,
 }
```

```diff title="app/products/[id]/product-cache.js"
 export const productCache = {
   key: (id) => `/api/products/${id}`,
+  tag: (id) => `product:${id}`,
 }
```

服务器函数随后可以调用 `cacheTag(productCache.tag(id))`。请让这个契约不包含仅限服务端或仅限客户端的导入，以便两层缓存都能复用它。

## 变更之后协调服务端与客户端缓存

回退数据提供初始值。水合之后，由 SWR 管理浏览器缓存和重新验证。对于被复用的数据，请把 SWR key 和服务端标签放在同一个缓存契约中：

**TypeScript**

```ts title="app/activity/activity-cache.ts" 
export const activityCache = {
  key: '/api/activity/unread',
  tag: (userId: string) => `activity:${userId}`,
}
```

**JavaScript**

```js title="app/activity/activity-cache.js" 
export const activityCache = {
  key: '/api/activity/unread',
  tag: (userId) => `activity:${userId}`,
}
```

回退数据、客户端组件读取和变更都要使用同一个 key。使用 SWR 时，把写入操作交给 [`mutate`](https://swr.vercel.app/docs/mutation) 并提供 `optimisticData`。SWR 会立即显示乐观值，并在写入失败时回滚。下面的示例在操作成功后保留乐观值，因为最终值是已知的：

**TypeScript**

```tsx title="app/activity/mark-read-button.tsx" 
'use client'

import { useSWRConfig } from 'swr'
import { markActivityReadAction } from './actions'
import { activityCache } from './activity-cache'

export function MarkReadButton() {
  const { mutate } = useSWRConfig()

  function markRead() {
    return mutate(
      activityCache.key,
      async () => {
        await markActivityReadAction()
        return { count: 0 }
      },
      {
        optimisticData: { count: 0 },
        revalidate: false,
        rollbackOnError: true,
        throwOnError: false,
      }
    )
  }

  return <button onClick={markRead}>Mark read</button>
}
```

**JavaScript**

```jsx title="app/activity/mark-read-button.js" 
'use client'

import { useSWRConfig } from 'swr'
import { markActivityReadAction } from './actions'
import { activityCache } from './activity-cache'

export function MarkReadButton() {
  const { mutate } = useSWRConfig()

  function markRead() {
    return mutate(
      activityCache.key,
      async () => {
        await markActivityReadAction()
        return { count: 0 }
      },
      {
        optimisticData: { count: 0 },
        revalidate: false,
        rollbackOnError: true,
        throwOnError: false,
      }
    )
  }

  return <button onClick={markRead}>Mark read</button>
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

SWR 的乐观值会更新当前屏幕。`updateTag` 确保下一次缓存的服务端读取返回最新的活动数据。

> **Good to know:**
>
> 当服务器操作修改了一处必须立即反映写入的缓存读取时，请调用 `updateTag`。未缓存的读取没有可更新的服务端标签。其他失效行为参见[客户端数据获取](../client-side-data-fetching.md#coordinate-mutations)。

查看[在线 `next-spa-patterns` 示例](https://next-spa-patterns.labs.vercel.dev/swr)及其[源代码](https://github.com/nextjs/next-spa-patterns/tree/main/app/swr)。了解更多关于 [SWR 变更与乐观更新](https://swr.vercel.app/docs/mutation)和 [SWR 文档](https://swr.vercel.app/docs/getting-started)的内容。

相关指南与参考。

- [获取数据](../../getting-started/fetching-data.md)：了解如何获取数据并流式渲染依赖数据的内容。
- [SPA](../single-page-applications.md)：Next.js 完全支持构建单页应用（SPA）。
- [缓存](../../getting-started/caching.md)：了解如何在 Next.js 中缓存数据和 UI
- [use cache](../../api-reference/directives/use-cache.md)：了解如何使用 "use cache" 指令在你的 Next.js 应用中缓存数据。
- [route.js](../../api-reference/file-conventions/route.md)：route.js 特殊文件的 API 参考。
- [updateTag](../../api-reference/functions/updateTag.md)：updateTag 函数的 API 参考。
