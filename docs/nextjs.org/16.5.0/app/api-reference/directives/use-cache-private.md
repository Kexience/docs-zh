---
source_url: https://nextjs.org/docs/app/api-reference/directives/use-cache-private
source_hash: sha256:29f455033021f87e52476a23cecc5f1251ad335e88335d6315050e12ea7c8528
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# use cache: private

`'use cache: private'` 指令允许函数在缓存作用域内访问 `cookies()`、`headers()` 和 `searchParams` 等运行时请求 API。在生产环境中，同一次请求内的相同调用可以复用相同的结果，但 Next.js 不会在跨请求的服务器缓存中存储它。在开发环境中，Next.js 会把它存到内存中，以请求的 cookies 和 headers 为键，并在后台生成新结果的同时把它提供给下一次匹配的请求。

客户端路由可以把渲染输出保存在浏览器内存中，时长由 `cacheLife` 配置的 [`stale` 时间](../functions/cacheLife.md#client-cache-behavior)决定。这个客户端缓存不会在页面重新加载后保留。

在以下情况下使用 `'use cache: private'`：

- 你想缓存一个已经在访问运行时数据的函数，而重构代码以[把运行时访问移到外部并传值作为参数](../../getting-started/caching.md#working-with-runtime-apis)并不现实。
- 你需要让请求特定的数据不被存入在生产请求之间持久化的服务器缓存。

私有缓存函数在请求时运行，并被排除在[静态外壳](../../getting-started/caching.md#prerendering)生成之外。要在组件需要结果之前提前启动私有缓存函数，请参阅[预加载数据](../../getting-started/fetching-data.md#preloading-data)。

`'use cache: private'` **无法**配置自定义缓存处理器。

关于不同缓存指令的对比，请参阅 [`use cache: remote` 与 `use cache` 及 `use cache: private` 的区别](./use-cache-remote.md#how-use-cache-remote-differs-from-use-cache-and-use-cache-private)。

## 用法

要使用 `'use cache: private'`，请在 `next.config.ts` 文件中启用 [`cacheComponents`](../config/next-config-js/cacheComponents.md) 标志：

**TypeScript**

```tsx title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  cacheComponents: true,
}

export default nextConfig
```

**JavaScript**

```jsx title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  cacheComponents: true,
}

module.exports = nextConfig
```

然后在函数中添加 `'use cache: private'` 以及 `cacheLife` 配置。

### 基础示例

在下面的示例中，我们演示了可以在 `'use cache: private'` 作用域内访问 cookies：

**TypeScript**

```tsx title="app/product/[id]/page.tsx" 
import { Suspense } from 'react'
import { cookies } from 'next/headers'
import { cacheLife, cacheTag } from 'next/cache'

export async function generateStaticParams() {
  return [{ id: '1' }]
}

export default async function ProductPage({
  params,
}: {
  params: Promise<{ id: string }>
}) {
  const { id } = await params

  return (
    <div>
      <ProductDetails id={id} />
      <Suspense fallback={<div>Loading recommendations...</div>}>
        <Recommendations productId={id} />
      </Suspense>
    </div>
  )
}

async function Recommendations({ productId }: { productId: string }) {
  const recommendations = await getRecommendations(productId)

  return (
    <div>
      {recommendations.map((rec) => (
        <ProductCard key={rec.id} product={rec} />
      ))}
    </div>
  )
}

async function getRecommendations(productId: string) {
  'use cache: private'
  cacheTag(`recommendations-${productId}`)
  cacheLife({ stale: 60 })

  // Access cookies within private cache functions
  const sessionId = (await cookies()).get('session-id')?.value || 'guest'

  return getPersonalizedRecommendations(productId, sessionId)
}
```

**JavaScript**

```jsx title="app/product/[id]/page.js" 
import { Suspense } from 'react'
import { cookies } from 'next/headers'
import { cacheLife, cacheTag } from 'next/cache'

export async function generateStaticParams() {
  return [{ id: '1' }]
}

export default async function ProductPage({ params }) {
  const { id } = await params

  return (
    <div>
      <ProductDetails id={id} />
      <Suspense fallback={<div>Loading recommendations...</div>}>
        <Recommendations productId={id} />
      </Suspense>
    </div>
  )
}

async function Recommendations({ productId }) {
  const recommendations = await getRecommendations(productId)

  return (
    <div>
      {recommendations.map((rec) => (
        <ProductCard key={rec.id} product={rec} />
      ))}
    </div>
  )
}

async function getRecommendations(productId) {
  'use cache: private'
  cacheTag(`recommendations-${productId}`)
  cacheLife({ stale: 60 })

  // Access cookies within private cache functions
  const sessionId = (await cookies()).get('session-id')?.value || 'guest'

  return getPersonalizedRecommendations(productId, sessionId)
}
```

> **Good to know:**
>
> 要让按链接预取生效，`stale` 时间必须至少为 30 秒；要让内容被纳入路由的 [App Shell](../../glossary.md#app-shell)，则必须至少为 5 分钟。详情请参阅 [`cacheLife` 预渲染行为](../functions/cacheLife.md#prerendering-behavior)。

### 配置客户端 stale 时间

私有缓存函数会把它自己的 `stale` 时间贡献给路由的[客户端缓存](../../glossary.md#client-cache)。如果某个函数只需要请求范围内的去重，请使用 `cacheLife({ stale: Infinity })`，以免它拉低路由的 stale 时间。

Next.js 会取路由各缓存条目中最短的 stale 时间，因此其他缓存或路由设置仍可能将其设为有限值。把 `stale` 设为 `Infinity` 并不会让私有结果在生产环境的跨请求服务器存储中出现。当客户端路由应当在已知间隔后重新验证个性化输出时，请使用有限值。

## 私有缓存中允许使用的请求 API

以下请求特定 API 可以在 `'use cache: private'` 函数中使用：

| API            | 可在 `use cache` 中使用 | 可在 `'use cache: private'` 中使用 |
| -------------- | ---------------------- | --------------------------------- |
| `cookies()`    | 否                     | 是                               |
| `headers()`    | 否                     | 是                               |
| `searchParams` | 否                     | 是                               |
| `connection()` | 否                     | 否                                |

> **Note:**
>
> [`connection()`](../functions/connection.md) API 在 `use cache` 和 `'use cache: private'` 中都被禁止，因为它提供的是与连接相关的信息，无法被安全地缓存。

## 版本历史

| 版本   | 变更                                                              |
| --------- | -------------------------------------------------------------------- |
| `v16.0.0` | `"use cache: private"` 随 Cache Components 特性启用。 |

## 相关

查看相关 API 参考。

- [use cache](./use-cache.md)：了解如何使用 "use cache" 指令在 Next.js 应用中缓存数据。
- [cacheComponents](../config/next-config-js/cacheComponents.md)：了解如何在 Next.js 中启用 cacheComponents 标志。
- [cacheLife](../functions/cacheLife.md)：了解如何使用 cacheLife 函数设置被缓存函数或组件的缓存过期时间。
- [cacheTag](../functions/cacheTag.md)：了解如何使用 cacheTag 函数管理 Next.js 应用中的缓存失效。
