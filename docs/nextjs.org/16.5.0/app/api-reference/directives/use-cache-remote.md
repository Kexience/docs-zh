---
source_url: https://nextjs.org/docs/app/api-reference/directives/use-cache-remote
source_hash: sha256:b440707bb5f0f90ff312f248eb02d804b64d8d5934282dd4c53517dbe28ce1d0
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# use cache: remote

虽然 `use cache` 指令足以满足大多数应用需求，但你可能会发现缓存操作的重新执行频率高于预期，或者上游服务（CMS、数据库、外部 API）承受的请求量超出预期。这可能是因为 `use cache` 把条目存在内存中，而内存有其固有局限：

- 缓存条目会被淘汰，以为新条目腾出空间
- 部署环境的内存限制
- 缓存无法跨请求或服务器重启持久保留

请注意，`use cache` 的价值不仅限于服务器端缓存：它还会告知 Next.js 哪些内容可以被预取，并为客户端导航定义 stale 时间。

`'use cache: remote'` 指令让你可以声明式地指定把缓存输出存储到远程缓存而不是内存中，从而提供在所有服务器实例之间共享的持久缓存。这也有代价：缓存查找期间的基础设施成本和网络延迟。

## 用法

要使用 `'use cache: remote'`，请在 `next.config.ts` 文件中启用 [`cacheComponents`](../config/next-config-js/cacheComponents.md) 标志：

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  cacheComponents: true,
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  cacheComponents: true,
}

module.exports = nextConfig
```

然后在你判断确实需要远程缓存的函数或组件中添加 `'use cache: remote'`。处理器实现通过 [`cacheHandlers`](../config/next-config-js/cacheHandlers.md) 配置，不过托管服务商通常会自动提供。如果你是自托管，请参阅 `cacheHandlers` 配置参考来设置缓存存储。

### 何时应避免远程缓存

- 如果你已经有一个包装数据层的服务器端缓存键值存储，那么 `use cache` 可能就足以把数据纳入静态外壳，无需再增加一层缓存
- 如果由于就近访问或本地访问，操作本来就很快（\< 50ms），远程缓存查找未必能提升性能
- 如果缓存键在每次请求中大多都是唯一值（搜索过滤条件、价格区间、用户特定参数），缓存利用率会接近于零
- 如果数据变化频繁（以秒到分钟计），缓存命中会很快过期，导致频繁未命中和等待上游重新验证

### 何时适合远程缓存

当内容被推迟到请求时（静态外壳之外）时，远程缓存的价值最大。这通常发生在组件访问 [`cookies()`](../functions/cookies.md)、[`headers()`](../functions/headers.md) 或 [`searchParams`](../file-conventions/page.md#searchparams-optional) 等请求值，因而被放进 Suspense 边界内的时候。在这种情况下：

- 每次请求都会执行该组件并查找缓存
- 在 serverless 环境中，每个实例都有自己临时的内存，缓存命中率很低
- 远程缓存提供跨所有实例的共享缓存，可提高命中率并减轻后端负载

适合使用 `'use cache: remote'` 的典型场景：

- **有速率限制的 API**：上游服务有速率限制或请求配额，你有可能触及上限
- **保护缓慢的后端**：数据库或 API 在高流量下成为瓶颈
- **开销高昂的操作**：反复运行代价很高的数据库查询或计算
- **不稳定或不可靠的服务**：偶尔失败或存在可用性问题的外部服务

在这些情况下，远程缓存的成本和延迟换来的是避免更糟的结果（速率限制错误、后端过载、高昂的计算账单或用户体验下降）。

对于静态外壳内容，`use cache` 通常就够用。如果上游数据源无法处理并发的重新验证请求（例如有速率限制的 CMS），`use cache: remote` 可以作为共享缓存层。这与在数据库前面放一个键值存储是同样的模式，只不过是在代码中声明的。

### `use cache: remote` 与 `use cache`、`use cache: private` 有何不同

Next.js 提供三种缓存指令，分别针对不同的使用场景：

| 特性                                 | `use cache`                     | `'use cache: remote'`             | `'use cache: private'` |
| --------------------------------------- | ------------------------------- | --------------------------------- | ---------------------- |
| **服务器端缓存**                 | 内存或缓存处理器      | 远程缓存处理器              | 无                   |
| **缓存作用域**                         | 所有用户共享         | 所有用户共享           | 按客户端（浏览器）   |
| **可直接访问 cookies/headers** | 否（必须作为参数传入）     | 否（必须作为参数传入）       | 是                    |
| **服务器缓存利用率**            | 在静态外壳之外可能较低 | 高（跨实例共享）    | 不适用                    |
| **额外成本**                    | 无            | 基础设施（存储、网络） | 无                   |
| **延迟影响**                      | 无            | 缓存处理器查找              | 无                   |
| **跨部署持久化**             | 使用持久缓存处理器时    | 使用持久缓存处理器时      | 不适用                    |

### 跨部署的持久化

当存储缓存条目的[缓存处理器](../config/next-config-js/cacheHandlers.md)是持久的时，缓存条目可以跨部署保留。在使用 Turbopack 的生产构建中，缓存键由被缓存函数的代码、Next.js 版本以及该代码在运行时读取的环境变量推导而来，因此只要这些输入不变且条目未过期或失效，新的部署就会复用该条目。完整的键构成请参阅[缓存键](./use-cache.md#cache-keys)。

持久处理器是 `use cache: remote` 的常见情形——托管服务商提供处理器，或者由你自行配置。每个 `use cache` 函数的缓存键都按同样方式构建，所以如果你为 `use cache` 配置了持久处理器，同样的规则也适用。而使用内存处理器时，条目不会存活到部署之后。

如果某次部署改变了上述输入之一，就会产生新的键，先前的条目不再可达。重构被缓存的函数、升级 CMS 客户端或更换依赖，都可能产生与新代码预期不匹配的值，因此这些条目会被重新计算。

#### 条目何时不会被复用

只有在 Next.js 知道被缓存代码读取的每一个环境变量时，它才会跨部署复用条目。否则缓存键会包含构建 ID，该函数的条目在每次部署后都会重新计算。这出现在两种情况：

- **动态 `process.env` 访问**：被缓存函数的模块或其导入的某个模块以无法静态分析的方式读取 `process.env`。任何变量都可能影响结果，因此 Next.js 无法判断上一次部署的条目是否仍然有效。
- **webpack 构建**：缓存键始终包含构建 ID。

要在跨部署时保持条目可复用，请在缓存代码中按名称读取环境变量：

```ts title="lib/config.ts"
// Reusable across deploys, the variable name is known at build time
const apiUrl = process.env.API_URL

// Not reusable across deploys, any variable could be read
const region = process.env[regionKey]
const settings = loadSettings(process.env)
```

对于在这些情况下必须跨部署持久保留的数据，请对非 `fetch` 函数使用 [`unstable_cache`](../functions/unstable_cache.md)，或依赖 [`fetch`](../functions/fetch.md) 缓存。

### 结合运行时数据缓存

`use cache` 和 `'use cache: remote'` 都无法直接访问 cookies 或 search params 这类运行时值。你可以把这些值提取出来，作为参数传给缓存函数。这种模式请参阅[结合运行时数据](../../getting-started/caching.md#working-with-runtime-apis)。

> **Good to know:**
>
> `use cache` 把条目存在内存中。在 serverless 环境中，内存不在实例之间共享，并且通常在处理完一个请求后就被销毁，导致运行时缓存频繁未命中。

### 缓存键的注意事项

请慎重考虑把哪些值纳入缓存键。每个唯一值都会创建一个单独的缓存条目，降低缓存利用率。看看下面这个带搜索过滤条件的示例：

```tsx title="app/products/[category]/page.tsx"
import { Suspense } from 'react'

export default async function ProductsPage({
  params,
  searchParams,
}: {
  params: Promise<{ category: string }>
  searchParams: Promise<{ minPrice?: string }>
}) {
  return (
    <Suspense fallback={<div>Loading...</div>}>
      <ProductList params={params} searchParams={searchParams} />
    </Suspense>
  )
}

async function ProductList({
  params,
  searchParams,
}: {
  params: Promise<{ category: string }>
  searchParams: Promise<{ minPrice?: string }>
}) {
  const { category } = await params

  const { minPrice } = await searchParams

  // Cache only on category (few unique values)
  // Don't include price filter (many unique values)
  const products = await getProductsByCategory(category)

  // Filter price in memory instead of creating cache entries
  // for every price value
  const filtered = minPrice
    ? products.filter((p) => p.price >= parseFloat(minPrice))
    : products

  return <div>{/* render filtered products */}</div>
}

async function getProductsByCategory(category: string) {
  'use cache: remote'
  // Only category is part of the cache key
  // Much better utilization than caching every price filter value
  return db.products.findByCategory(category)
}
```

在这个示例中，远程处理器为每个缓存条目存储更多数据（某个分类下的所有产品），以获得更好的缓存命中率。当缓存未命中的代价（访问后端）超过较大条目的存储成本时，这样做是值得的。

同样的原则也适用于用户特定的数据。与其直接按用户缓存数据，不如用用户偏好来决定缓存哪些共享数据。

例如，如果用户的会话中有语言偏好，就提取该偏好并用它来缓存共享内容：

- 不要远程缓存 `getUserProfile(sessionID)`，因为这会为每个用户创建一个条目
- 而是远程缓存 `getCMSContent(language)`，为每种语言创建一个条目

```tsx title="app/components/welcome-message.tsx"
import { cookies } from 'next/headers'
import { cacheLife } from 'next/cache'

export async function WelcomeMessage() {
  // Extract the language preference (not unique per user)
  const language = (await cookies()).get('language')?.value || 'en'

  // Cache based on language (few unique values: en, es, fr, de, etc.)
  // All users who prefer 'en' share the same cache entry
  const content = await getCMSContent(language)

  return <div>{content.welcomeMessage}</div>
}

async function getCMSContent(language: string) {
  'use cache: remote'
  cacheLife({ expire: 3600 })
  // Creates ~10-50 cache entries (one per language)
  // instead of thousands (one per user)
  return cms.getHomeContent(language)
}
```

这样，所有偏好同一语言的用户就共享同一个缓存条目，从而提高缓存利用率并减轻 CMS 的负载。

两个示例中的模式是相同的：找出唯一值更少的维度（分类 vs. 价格、语言 vs. 用户 ID），在该维度上缓存，其余的在内存中过滤或选取。

如果 `getUserProfile` 使用的服务无法随前端负载扩展，你仍可以使用 `use cache` 指令配合较短的 `cacheLife` 进行内存缓存。不过对于大多数用户数据，你可能希望直接从数据源获取（如上文指南所述，该数据源可能已经包装在键值存储中）。

只有在有合规要求，或者无法改造代码把运行时数据作为参数传递时，才使用 [`'use cache: private'`](./use-cache-private.md)。

### 嵌套规则

远程缓存有特定的嵌套规则：

- 远程缓存**可以**嵌套在其他远程缓存（`'use cache: remote'`）中
- 远程缓存**可以**嵌套在常规缓存（`'use cache'`）中
- 远程缓存**不能**嵌套在私有缓存（`'use cache: private'`）中
- 私有缓存**不能**嵌套在远程缓存中

```tsx
// VALID: Remote inside remote
async function outerRemote() {
  'use cache: remote'
  const result = await innerRemote()
  return result
}

async function innerRemote() {
  'use cache: remote'
  return getData()
}

// VALID: Remote inside regular cache
async function outerCache() {
  'use cache'
  // The inner remote cache will work when deferred to request time
  const result = await innerRemote()
  return result
}

async function innerRemote() {
  'use cache: remote'
  return getData()
}

// INVALID: Remote inside private
async function outerPrivate() {
  'use cache: private'
  const result = await innerRemote() // Error!
  return result
}

async function innerRemote() {
  'use cache: remote'
  return getData()
}

// INVALID: Private inside remote
async function outerRemote() {
  'use cache: remote'
  const result = await innerPrivate() // Error!
  return result
}

async function innerPrivate() {
  'use cache: private'
  return getData()
}
```

## 示例

下面的示例展示了使用 `'use cache: remote'` 的常见模式。关于 `cacheLife` 参数（`stale`、`revalidate`、`expire`）的详情，请参阅 [`cacheLife` API 参考](../functions/cacheLife.md)。

### 结合用户偏好

根据用户的货币偏好缓存商品价格。由于货币存储在 cookie 中，这个组件会在请求时渲染。远程缓存在这里很有价值，因为所有使用同一货币的用户共享缓存的价格，而且在 serverless 环境中，所有实例共享同一个远程缓存。

**TypeScript**

```tsx title="app/product/[id]/page.tsx" 
import { Suspense } from 'react'
import { cookies } from 'next/headers'
import { cacheTag, cacheLife } from 'next/cache'

export async function generateStaticParams() {
  return [{ id: '1' }, { id: '2' }, { id: '3' }]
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
      <Suspense fallback={<div>Loading price...</div>}>
        <ProductPrice productId={id} />
      </Suspense>
    </div>
  )
}

function ProductDetails({ id }: { id: string }) {
  return <div>Product: {id}</div>
}

async function ProductPrice({ productId }: { productId: string }) {
  // Reading cookies defers this component to request time
  const currency = (await cookies()).get('currency')?.value ?? 'USD'

  // Cache the price per product and currency combination
  // All users with the same currency share this cache entry
  const price = await getProductPrice(productId, currency)

  return (
    <div>
      Price: {price} {currency}
    </div>
  )
}

async function getProductPrice(productId: string, currency: string) {
  'use cache: remote'
  cacheTag(`product-price-${productId}`)
  cacheLife({ expire: 3600 }) // 1 hour

  // Cached per (productId, currency) - few currencies means high cache utilization
  return db.products.getPrice(productId, currency)
}
```

**JavaScript**

```jsx title="app/product/[id]/page.js" 
import { Suspense } from 'react'
import { cookies } from 'next/headers'
import { cacheTag, cacheLife } from 'next/cache'

export async function generateStaticParams() {
  return [{ id: '1' }, { id: '2' }, { id: '3' }]
}

export default async function ProductPage({ params }) {
  const { id } = await params

  return (
    <div>
      <ProductDetails id={id} />
      <Suspense fallback={<div>Loading price...</div>}>
        <ProductPrice productId={id} />
      </Suspense>
    </div>
  )
}

function ProductDetails({ id }) {
  return <div>Product: {id}</div>
}

async function ProductPrice({ productId }) {
  // Reading cookies defers this component to request time
  const currency = (await cookies()).get('currency')?.value ?? 'USD'

  // Cache the price per product and currency combination
  // All users with the same currency share this cache entry
  const price = await getProductPrice(productId, currency)

  return (
    <div>
      Price: {price} {currency}
    </div>
  )
}

async function getProductPrice(productId, currency) {
  'use cache: remote'
  cacheTag(`product-price-${productId}`)
  cacheLife({ expire: 3600 }) // 1 hour

  // Cached per (productId, currency) - few currencies means high cache utilization
  return db.products.getPrice(productId, currency)
}
```

### 减轻数据库负载

缓存开销高昂的数据库查询，减轻数据库负载。在这个示例中，我们没有访问 `cookies()`、`headers()` 或 `searchParams`。如果我们有要求不能把这些统计数据纳入静态外壳，可以使用 [`connection()`](../functions/connection.md) 显式推迟到请求时：

```tsx title="app/dashboard/page.tsx"
import { Suspense } from 'react'
import { connection } from 'next/server'
import { cacheLife, cacheTag } from 'next/cache'

export default function DashboardPage() {
  return (
    <Suspense fallback={<div>Loading stats...</div>}>
      <DashboardStats />
    </Suspense>
  )
}

async function DashboardStats() {
  // Defer to request time
  await connection()

  const stats = await getGlobalStats()

  return <StatsDisplay stats={stats} />
}

async function getGlobalStats() {
  'use cache: remote'
  cacheTag('global-stats')
  cacheLife({ expire: 60 }) // 1 minute

  // This expensive database query is cached and shared across all users,
  // reducing load on your database
  const stats = await db.analytics.aggregate({
    total_users: 'count',
    active_sessions: 'count',
    revenue: 'sum',
  })

  return stats
}
```

采用这种设置后，无论有多少用户访问仪表盘，上游数据库每分钟最多只会收到一次请求。

### 流式渲染上下文中的 API 响应

缓存在流式渲染期间或动态操作之后获取的 API 响应：

```tsx title="app/feed/page.tsx"
import { Suspense } from 'react'
import { connection } from 'next/server'
import { cacheLife, cacheTag } from 'next/cache'

export default async function FeedPage() {
  return (
    <div>
      <Suspense fallback={<Skeleton />}>
        <FeedItems />
      </Suspense>
    </div>
  )
}

async function FeedItems() {
  // Defer to request time
  await connection()

  const items = await getFeedItems()

  return items.map((item) => <FeedItem key={item.id} item={item} />)
}

async function getFeedItems() {
  'use cache: remote'
  cacheTag('feed-items')
  cacheLife({ expire: 120 }) // 2 minutes

  // This API call is cached, reducing requests to your external service
  const response = await fetch('https://api.example.com/feed')
  return response.json()
}
```

### 动态检查之后计算的数据

缓存在动态安全性检查或功能检查之后执行的开销高昂的计算：

```tsx title="app/reports/page.tsx"
import { connection } from 'next/server'
import { cacheLife } from 'next/cache'

export default async function ReportsPage() {
  // Defer to request time (for security check)
  await connection()

  const report = await generateReport()

  return <ReportViewer report={report} />
}

async function generateReport() {
  'use cache: remote'
  cacheLife({ expire: 3600 }) // 1 hour

  // This expensive computation is cached and shared across all authorized users,
  // avoiding repeated calculations
  const data = await db.transactions.findMany()

  return {
    totalRevenue: calculateRevenue(data),
    topProducts: analyzeProducts(data),
    trends: calculateTrends(data),
  }
}
```

### 混合缓存策略

结合静态缓存、远程缓存和私有缓存以获得最佳性能：

```tsx title="app/product/[id]/page.tsx"
import { Suspense } from 'react'
import { connection } from 'next/server'
import { cookies } from 'next/headers'
import { cacheLife, cacheTag } from 'next/cache'

// Static product data - prerendered at build time
async function getProduct(id: string) {
  'use cache'
  cacheTag(`product-${id}`)

  // This is cached at build time and shared across all users
  return db.products.find({ where: { id } })
}

// Shared pricing data - cached at runtime in remote handler
async function getProductPrice(id: string) {
  'use cache: remote'
  cacheTag(`product-price-${id}`)
  cacheLife({ expire: 300 }) // 5 minutes

  // This is cached at runtime and shared across all users
  return db.products.getPrice({ where: { id } })
}

// User-specific recommendations - private cache per user
async function getRecommendations(productId: string) {
  'use cache: private'
  cacheLife({ expire: 60 }) // 1 minute

  const sessionId = (await cookies()).get('session-id')?.value

  // This is cached per-user and never shared
  return db.recommendations.findMany({
    where: { productId, sessionId },
  })
}

export default async function ProductPage({ params }) {
  const { id } = await params

  // Static product data
  const product = await getProduct(id)

  return (
    <div>
      <ProductDetails product={product} />

      {/* Dynamic shared price */}
      <Suspense fallback={<PriceSkeleton />}>
        <ProductPriceComponent productId={id} />
      </Suspense>

      {/* Dynamic personalized recommendations */}
      <Suspense fallback={<RecommendationsSkeleton />}>
        <ProductRecommendations productId={id} />
      </Suspense>
    </div>
  )
}

function ProductDetails({ product }) {
  return (
    <div>
      <h1>{product.name}</h1>
      <p>{product.description}</p>
    </div>
  )
}

async function ProductPriceComponent({ productId }) {
  // Defer to request time
  await connection()

  const price = await getProductPrice(productId)
  return <div>Price: ${price}</div>
}

async function ProductRecommendations({ productId }) {
  const recommendations = await getRecommendations(productId)
  return <RecommendationsList items={recommendations} />
}

function PriceSkeleton() {
  return <div>Loading price...</div>
}

function RecommendationsSkeleton() {
  return <div>Loading recommendations...</div>
}

function RecommendationsList({ items }) {
  return (
    <ul>
      {items.map((item) => (
        <li key={item.id}>{item.name}</li>
      ))}
    </ul>
  )
}
```

> **Good to know:**
>
> - 远程缓存存储在服务器端缓存处理器中，并在所有用户之间共享
> - `'use cache: remote'` 在静态外壳之外也能工作，而那里 [`use cache`](./use-cache.md) 可能无法带来服务器端缓存命中
> - 使用 [`cacheTag()`](../functions/cacheTag.md) 和 [`revalidateTag()`](../functions/revalidateTag.md) 按需使远程缓存失效
> - 使用 [`cacheLife()`](../functions/cacheLife.md) 配置缓存过期
> - 对于用户特定的数据，请使用 [`'use cache: private'`](./use-cache-private.md) 而不是 `'use cache: remote'`
> - 远程缓存在服务器端存储计算或获取的数据，从而减轻源站负载

## 平台支持

| 部署选项                                                   | 是否支持 |
| ------------------------------------------------------------------- | --------- |
| [Node.js 服务器](../../getting-started/deploying.md#nodejs-server) | 是       |
| [Docker 容器](../../getting-started/deploying.md#docker)      | 是       |
| [静态导出](../../getting-started/deploying.md#static-export)  | 否        |
| [适配器](../../getting-started/deploying.md#adapters)            | 是       |

## 版本历史

| 版本   | 变更                                                             |
| --------- | ------------------------------------------------------------------- |
| `v16.0.0` | `"use cache: remote"` 随 Cache Components 特性启用。 |

## 相关

查看相关 API 参考。

- [use cache](./use-cache.md)：了解如何使用 "use cache" 指令在 Next.js 应用中缓存数据。
- [use cache: private](./use-cache-private.md)：了解如何使用 "use cache: private" 指令缓存访问运行时请求 API 的函数。
- [cacheComponents](../config/next-config-js/cacheComponents.md)：了解如何在 Next.js 中启用 cacheComponents 标志。
- [cacheHandlers](../config/next-config-js/cacheHandlers.md)：为 Next.js 中的 use cache 指令配置自定义缓存处理器。
- [cacheLife](../functions/cacheLife.md)：了解如何使用 cacheLife 函数设置被缓存函数或组件的缓存过期时间。
- [cacheTag](../functions/cacheTag.md)：了解如何使用 cacheTag 函数管理 Next.js 应用中的缓存失效。
- [connection](../functions/connection.md)：connection 函数的 API 参考。
