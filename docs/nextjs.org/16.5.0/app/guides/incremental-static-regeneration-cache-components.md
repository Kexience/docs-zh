---
source_url: https://nextjs.org/docs/app/guides/incremental-static-regeneration-cache-components
source_hash: sha256:b8907ebf0f3abeca5b2fbb4d084a66dc6725d257365641c13ba90cf6fd485ee8
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 配合 Cache Components 使用增量静态再生

[增量静态再生（ISR）](../glossary.md#incremental-static-regeneration-isr)配合 [`cacheComponents`](../api-reference/config/next-config-js/cacheComponents.md)和 [Partial Prefetching](../api-reference/config/next-config-js/partialPrefetching.md)，让每个路由的首次访问都是即时的，即使该 URL 未包含在构建中。

在构建期间，Partial Prerendering 会把每次渲染拆成两部分：

- **App Shell**：页面中通用的、可复用的部分，不依赖 URL 数据
- 其余可静态渲染的内容：为你在 [`generateStaticParams`](../api-reference/functions/generate-static-params.md)中列出的 URL 进行的特定于参数的预渲染

对于参数包含在 `generateStaticParams` 中的 URL，Next.js 会从缓存提供完整预渲染的页面。对于参数不在其中的 URL，Next.js 会立即提供 App Shell，然后在后台用此时已知的参数对其进行升级。之后对该 URL 的访问会从缓存得到升级后的结果，完全跳过 App Shell。

如果你在 Pages Router 中使用过 [ISR](./incremental-static-regeneration.md)或 [`fallback: true`](https://nextjs.org/docs/pages/api-reference/functions/get-static-paths#fallback-true)，这就是 Cache Components 中的等价物。

在 `next.config` 中同时启用 [`cacheComponents`](../api-reference/config/next-config-js/cacheComponents.md)和 [`partialPrefetching`](../api-reference/config/next-config-js/partialPrefetching.md)。按路由导出的 [`prefetch = 'partial'`](../api-reference/file-conventions/route-segment-config/prefetch.md)会改变指向该路由的链接的预取方式，但它不会升级 App Shell。

Cache Components 会预渲染一个可包含回退 UI 的静态 shell。对于 `generateStaticParams` 未返回的路径，Next.js 可以按需渲染该路径，并把完成的结果存入 ISR 缓存。

Partial Prefetching 决定在特定于 URL 的渲染完成前是否先提供回退：

- **启用 Partial Prefetching：** 你可以在 `<Suspense>` 内 await `params`。Next.js 可以立即为未列出的路径提供回退，渲染该 URL 专属内容，并把完成的结果存入 ISR 缓存。
- **未启用 Partial Prefetching：** 对未列出路径的首次请求必须等待特定于 URL 的渲染完成。请在任意 `<Suspense>` 边界（包括由 [`loading.tsx`](../api-reference/file-conventions/loading.md)创建的边界）之外 await `params`，这样 Next.js 才会为该 URL 创建 ISR 条目。

> **Good to know:**
>
> 未启用 Partial Prefetching 时，在 `<Suspense>` 内 await `params` 会导致 Next.js 持续提供共享回退，而不是创建 URL 专属的 ISR 条目。该路由获取的数据仍然可以被独立缓存。

```ts highlight={4-5} title="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  cacheComponents: true,
  partialPrefetching: true,
}

export default nextConfig
```

## 示例

我们将使用 [Recipe API](https://next-recipe-api.vercel.dev/)构建一个带分类布局和商品详情页的商品目录。你可以在下面找到本示例用到的资源：

- [演示](https://partial-fallbacks.labs.vercel.dev/)
- [代码](https://github.com/nextjs/partial-fallbacks)

### 准备路由

使用 [`generateStaticParams`](../api-reference/functions/generate-static-params.md)定义要预渲染的参数值。渲染这些路由时，参数值在构建时是已知的。预渲染过程会构建静态 shell，直到遇到[请求时 API](../glossary.md#request-time-apis)或未缓存的数据。详情参见[预渲染](../getting-started/caching.md#prerendering)。

分类布局会预渲染两个分类：

```tsx highlight={5-8} title="app/[category]/layout.tsx"
import Link from 'next/link'
import { Suspense } from 'react'
import { getCategory, getTopCategories } from '../lib/data'

export async function generateStaticParams() {
  const categories = await getTopCategories()
  return categories.map((c) => ({ category: c.slug }))
}

async function CategoryHeader({
  params,
}: Pick<LayoutProps<'/[category]'>, 'params'>) {
  const { category } = await params
  const data = await getCategory(category)

  return (
    <div>
      <Link href="/">&larr; All categories</Link>
      <h1>{data?.name ?? 'Category'}</h1>
      {data?.description && <p>{data.description}</p>}
    </div>
  )
}

export default function CategoryLayout(props: LayoutProps<'/[category]'>) {
  return (
    <div>
      <Suspense fallback={<div>Loading...</div>}>
        <CategoryHeader params={props.params} />
      </Suspense>
      {props.children}
    </div>
  )
}
```

注意 `CategoryLayout` 自己并没有 `await props.params`。相反，它把 `params` promise 传给 `<Suspense>` 内的 `CategoryHeader`。`await` 发生在边界内部，因此对于未知分类，Next.js 仍然可以生成 App Shell。即使在 `generateStaticParams` 覆盖的分类上，也要把读取保持在边界内部。静态已知的参数仍然只属于一个 URL，因此在该 Suspense 边界之上 await 它，会让这个布局的 App Shell 与该 URL 绑定。关于这样组织路由的方式，参见[即时导航](./instant-navigation.md)。

商品页面为每个分类预渲染一个商品。`generateStaticParams` 会接收父级 `category` 参数：

```tsx highlight={5-12} title="app/[category]/[product]/page.tsx"
import { Suspense } from 'react'
import Link from 'next/link'
import { getProduct, getPopularProducts } from '../../lib/data'

export async function generateStaticParams({
  params,
}: {
  params: { category: string }
}) {
  const products = await getPopularProducts(params.category)
  return products.map((p) => ({ product: p.slug }))
}

async function ProductDetails(props: PageProps<'/[category]/[product]'>) {
  const { category, product } = await props.params
  const data = await getProduct(category, product)

  if (!data) {
    return <p>Product not found.</p>
  }

  return (
    <>
      <Link href={`/${category}`} prefetch={true}>
        &larr; Back to products
      </Link>
      <h2>{data.name}</h2>
      <p>${data.price}</p>
      <p>{data.description}</p>
    </>
  )
}

export default function ProductPage(props: PageProps<'/[category]/[product]'>) {
  return (
    <div>
      <Suspense fallback={<div>Loading product...</div>}>
        <ProductDetails {...props} />
      </Suspense>
    </div>
  )
}
```

> **Good to know:**
>
> 你也可以在 JSX 中使用 [`loading.tsx`](../api-reference/file-conventions/loading.md)文件代替 `<Suspense>`。`loading.tsx` 把边界放在段边缘，而内联 `<Suspense>` 让你可以把它放在树中的任意位置。

数据辅助函数在模块层级使用 `'use cache'`，因此所有导出的函数都会被缓存。这使它们的结果可以被包含进静态 shell：

```ts highlight={1} title="app/lib/data.ts"
'use cache'

const API = 'https://next-recipe-api.vercel.dev'

export async function getCategory(slug: string) {
  const res = await fetch(`${API}/categories/${slug}`)
  if (!res.ok) return null
  return res.json()
}

export async function getProduct(category: string, slug: string) {
  const res = await fetch(`${API}/products/${category}/${slug}`)
  if (!res.ok) return null
  return res.json()
}

export async function getTopCategories() {
  const res = await fetch(`${API}/categories`)
  const categories = await res.json()
  return categories.slice(0, 2)
}

export async function getPopularProducts(category: string) {
  const res = await fetch(`${API}/products?category=${category}`)
  const products = await res.json()
  return products.slice(0, 1)
}
```

如果某个组件访问 `cookies()` 或 `headers()` 之类的请求时 API，请用 `<Suspense>` 包裹它。在预渲染期间，Next.js 会把最近的回退包含进静态 shell。若还想让该组件不进入 `<Link prefetch={true}>`，请在访问请求时 API 之前 await [`navigation()`](../api-reference/functions/navigation.md)。参见[保持预取为静态](./optimizing-prefetching.md#keep-the-prefetch-static)。

### 构建时

运行 `next build` 时，Next.js 会为每个已知分类（`tops`、`shorts`）预渲染该布局，外加一次 `await params` 挂起的渲染，从而生成 `[category]` 的 App Shell。

它还会为每个分类下的每个已知商品（`tops` 下的 `tee`，`shorts` 下的 `joggers`）预渲染页面，外加一次 `await params` 挂起的渲染，从而生成 `[product]` 的 App Shell。

这些结果组合成：

- `/tops/tee`、`/shorts/joggers`：完全静态的页面，两个参数都已知
- `/tops/[product]`、`/shorts/[product]`：分类页头已渲染，商品显示回退
- `/[category]/[product]`：两者都显示回退

shell 的未知参数总是排在最后，顺序与路由一致。URL 中间不可能有未知段，因此不存在 `/[category]/tee` 这样的 shell。访问未列出的分类会得到 `/[category]/[product]`，无论商品是什么。

### 运行时

一位访客导航到 `/tops/tee`。两个参数都已预渲染。他们得到完全静态的页面。

首次访问 `/tops/overshirt`。商品 `overshirt` 未知，但分类 `tops` 已预渲染。Next.js 提供 `/tops/[product]` 的 App Shell，且分类页头已渲染。商品以流式方式传入。

首次访问 `/shoes/basketball-shoes`。两个参数都未预渲染。Next.js 提供 `/[category]/[product]` 的通用 App Shell。分类和商品都以流式方式传入。

首次访问之后，Next.js 会用此时已知的参数在后台渲染这些路由。下一位访问相同 URL 的访客会得到升级后的结果。

当指向未列出 URL 的 [`<Link prefetch={true}>`](../api-reference/components/link.md#prefetch)进入视口时，Next.js 会在点击之前就启动后台升级，就像首次访问那样，因此导航会落在升级后的结果上。

指向这些页面的链接需要使用 `prefetch={true}`。默认的 `<Link>` 只预取 App Shell，而指向同一路由的链接共享同一个 App Shell。

> **Good to know:**
>
> 未列出参数的 App Shell 从 Next.js 16.3 起提供。更早的版本会在发送响应前等待完整的服务器渲染。

### 等待完整的静态输出

对于未列出的参数，[`ensureStatic = 'navigation'`](../api-reference/file-conventions/route-segment-config/ensureStatic.md#navigation)会让首次请求等待完整的静态页面。没有这个要求时，Next.js 可以在后台生成页面的同时返回预渲染回退。Next.js 会为后续请求存储完成后的页面。

### 升级会产生什么

首次访问之后，Next.js 会用已知参数在后台渲染页面，并尽量把静态边界往组件树更深处推：

- 如果所有数据访问都被缓存且所有参数都已解析，升级会产生**完全静态的页面**。
- 如果所有参数都已解析，但渲染仍会触及包裹在 `<Suspense>` 边界中的未缓存数据或请求时 API（`cookies()`、`headers()`），升级会产生**带这些回退的缓存页面**。未缓存或请求专属的部分会在请求时以流式传入。

## 选择要预渲染的内容

并非每个路由都需要预渲染。你预渲染的每个页面都会增加构建工作量，并产生需要存储和部署的输出。许多路由在下一次部署之前可能从未被访问，这让那些工作变得不必要。

因此，请使用 [`generateStaticParams`](../api-reference/functions/generate-static-params.md)预渲染那些最能从提前就绪中受益的路由，例如热门页面或可预测的内容。访问频率较低的路由会按需生成，并在首次访问后升级，这样你就不会把构建时间和存储花在可能永远不会被请求的页面上。

## 从 Pages Router 迁移而来

如果你正从 Pages Router 迁移：

- `getStaticPaths` 中的 `fallback: true` 对应 Cache Components 加 Partial Prefetching。访客会立即得到 `<Suspense>` 回退，Next.js 会为后续访问存储完成后的路由。
- [`fallback: 'blocking'`](https://nextjs.org/docs/pages/api-reference/functions/get-static-paths#fallback-blocking)对应不带 Partial Prefetching 的 Cache Components。在 `<Suspense>` 之外 await `params`，让首次请求等待完成后的路由，然后 Next.js 会为后续访问存储它。
- 不需要 `router.isFallback`。预渲染步骤会生成静态 shell，你还可以用 `'use cache'` 进一步扩展它。
- 带 `revalidate` 的 `getStaticProps` 对应 `'use cache'` 搭配 [`cacheLife`](../api-reference/functions/cacheLife.md)。
- `getStaticPaths` 对应 [`generateStaticParams`](../api-reference/functions/generate-static-params.md)。

## 下一步

- [使用 Cache Components 缓存](../getting-started/caching.md)，了解完整的缓存模型
- [`generateStaticParams`](../api-reference/functions/generate-static-params.md)，用于控制哪些参数组合会被预渲染
- [`loading.tsx`](../api-reference/file-conventions/loading.md)，用于在 App Shell 中提供骨架 UI
- [流式渲染](./streaming.md)，了解如何随数据就绪逐步渲染 UI
- [自托管](./self-hosting.md#caching-and-isr)，在保留现有 ISR [`cacheHandler`](../api-reference/config/next-config-js/incrementalCacheHandlerPath.md)的同时，为 `'use cache'` 使用 [`cacheHandlers`](../api-reference/config/next-config-js/cacheHandlers.md)

* [cacheComponents](../api-reference/config/next-config-js/cacheComponents.md)：了解如何在 Next.js 中启用 cacheComponents 标志。
* [generateStaticParams](../api-reference/functions/generate-static-params.md)：generateStaticParams 函数的 API 参考。
* [loading.js](../api-reference/file-conventions/loading.md)：loading.js 文件的 API 参考。
* [缓存](../getting-started/caching.md)：了解如何在 Next.js 中缓存数据和 UI
