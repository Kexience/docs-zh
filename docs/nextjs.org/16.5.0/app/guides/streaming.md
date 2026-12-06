---
source_url: https://nextjs.org/docs/app/guides/streaming
source_hash: sha256:5cd7b17152bc405124dae90f6145ae89fb0060c86efcbd9f0431e5335c31352f
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 流式渲染

## 什么是流式渲染？

在传统的服务端渲染中，服务器会先产出完整的 HTML 文档，然后才开始发送任何内容。一次缓慢的数据库查询或 API 调用就可能阻塞整个页面。流式渲染通过[分块传输编码](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Transfer-Encoding)改变了这一点：响应就绪多少就发送多少。服务器仍在生成其余内容时，浏览器就已经开始渲染 HTML。

对于同时包含快速静态内容（页头、导航、布局）与较慢动态内容（个性化数据、分析、推荐）的页面，这种方式影响尤其明显。静态部分可以预渲染并由 CDN 提供，瞬间完成绘制；动态部分则在就绪时从服务器流式送达。

React 的服务端渲染器会按 `<Suspense>` 边界对齐分块产出 HTML。Next.js 把它集成进 App Router，因此流式渲染无需额外配置即可生效。

## 示例

配套的[流式渲染演示](https://streaming-demo.labs.vercel.dev/)（[源码](https://github.com/nextjs/streaming-demo)）让你可以亲眼看到本指南中的每个概念：

- 使用 `loading.tsx` 的页面级流式渲染（骨架屏立即出现，内容在约 2 秒后流式送达）
- 使用可独立解析的兄弟 `<Suspense>` 边界的细粒度流式渲染
- 水合对比：单次阻塞式水合与使用 Suspense 边界的拆分水合
- 路由处理器中的原始 HTML 流式输出，以及提前的 CSS 发现
- 一个可配置的 `ReadableStream` API 端点，用于试验分块大小和浏览器缓冲行为

## App Router 如何交付页面

当浏览器请求页面时，在初始页面加载期间有两个流协同工作：

### HTML 流

React 的服务端渲染器产出渐进式的 HTML 分块。页面的静态部分（布局、导航、Suspense 回退内容）会先渲染并立即发送。当某个 `<Suspense>` 边界的内容就绪时，例如某个异步[服务器组件](../glossary.md#server-component)解析完成，React 会把已完成的 HTML 连同内联 `<script>` 标签一起流式发送：一个把回退内容的 DOM 节点替换为新内容，另一个携带[组件负载](#the-component-payload)，以便 React 之后对它进行水合。浏览器会立即执行替换，无需等待页面的 JavaScript bundle 加载完成或水合完成。这正是用户*看到*的：页面一段一段地逐步绘制。

### 组件负载

组件负载是组件树的序列化表示，React 用它来[水合](../glossary.md#hydration)页面并处理客户端更新。在初始加载时，它嵌入在 HTML 流中送达（如上所述）。在**客户端导航**时，只会获取组件负载（请求头带 `rsc: 1`），完全不传输 HTML。React 用它就地更新组件树。

### 静态外壳

在任何异步工作解析之前就已渲染的所有内容称为**静态外壳**：你的布局、导航，以及 `<Suspense>` 边界定义的回退 UI。它会立即发送，让用户在动态内容流式送达的同时能看到并操作一些东西。使用 [Cache Components](../getting-started/caching.md) 时，静态外壳在构建时预渲染，并从边缘即时提供。

![配合流式渲染的服务器渲染工作方式](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/server-rendering-with-streaming.png)

每个 `<Suspense>` 边界都是一个独立的流式渲染点。不同边界内的组件各自独立解析并流式送达，彼此不阻塞。

## 使用 `loading.js` 的页面级流式渲染

添加流式渲染最简单的方式是使用 `loading.js` 文件。把它和 `page.js` 放在一起，Next.js 就会自动把页面内容包裹进一个 `<Suspense>` 边界，并用你的 loading 组件作为回退内容。

![loading.js 特殊文件](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/loading-special-file.png)

**TypeScript**

```tsx title="app/dashboard/loading.tsx" 
export default function Loading() {
  return (
    <div className="animate-pulse">
      <div className="h-8 w-48 bg-gray-200 rounded mb-4" />
      <div className="h-4 w-full bg-gray-200 rounded mb-2" />
      <div className="h-4 w-full bg-gray-200 rounded mb-2" />
      <div className="h-4 w-2/3 bg-gray-200 rounded" />
    </div>
  )
}
```

**JavaScript**

```jsx title="app/dashboard/loading.js" 
export default function Loading() {
  return (
    <div className="animate-pulse">
      <div className="h-8 w-48 bg-gray-200 rounded mb-4" />
      <div className="h-4 w-full bg-gray-200 rounded mb-2" />
      <div className="h-4 w-full bg-gray-200 rounded mb-2" />
      <div className="h-4 w-2/3 bg-gray-200 rounded" />
    </div>
  )
}
```

在底层，`loading.js` 嵌套在 `layout.js` 中，并把 `page.js` 包裹进一个 `<Suspense>` 边界：

![loading.js 概览](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/loading-overview.png)

这意味着：

- 布局作为静态外壳的一部分立即渲染。
- 加载骨架作为 Suspense 回退内容立即显示。
- 当页面组件加载完成时，它的 HTML 会替换骨架。

当页面数据解析之前没有有意义的内容可展示时，`loading.js` 很有用。如果页面必须先等待数据才能渲染任何东西，那么整页骨架就是一个合理的回退方案。

更多细节请参阅 [`loading.js` API 参考](../api-reference/file-conventions/loading.md)。

## 使用 `<Suspense>` 的细粒度流式渲染

`<Suspense>` 让你精确控制页面的哪些部分独立流式渲染。与整页骨架不同，你可以把回退内容下沉到具体的区块，让静态外壳包含更多真实内容。

### 选择回退内容

添加 `<Suspense>` 边界意味着接受：内容未就绪时 React 可能会显示回退内容。请选择一个你愿意展示的回退内容，即使你认为它不会用到。

对于可见内容，请提供显式的 `fallback`，其中包含与最终布局相匹配的加载提示或骨架。省略 `fallback` 或设为 `fallback={null}` 会在加载期间让该区域留空，内容出现时可能导致[布局偏移](#cls-cumulative-layout-shift)。

当"什么也不显示"是有意为之的时候，使用 `fallback={null}`。这适合分析、隐藏输入或元数据标记等非视觉工作。如果周围 UI 仍然可用，并为指示器预留了所需空间，那么可选的装饰性指示器也可以使用空回退内容。

对于围绕文档正文的边界，空回退内容意味着接受初始加载时为空白状态。只有在整个文档都必须等待请求时数据（例如[动态视口](../api-reference/functions/generate-viewport.md#with-cache-components)）且该延迟可以接受时，才这样使用。对于可以独立加载的内容，请保持周围外壳可见，并给加载区域自己的回退内容。

### 使用兄弟边界并行流式渲染

当多个组件执行异步工作（获取数据、读取数据库）时，请把每个组件分别包裹在自己的 `<Suspense>` 边界中。每个边界在其异步工作完成时独立流式渲染，完成顺序不限，彼此不阻塞：

**TypeScript**

```tsx title="app/dashboard/page.tsx" 
import { Suspense } from 'react'
import { Revenue } from './revenue'
import { RecentOrders } from './recent-orders'
import { Recommendations } from './recommendations'

export default function Dashboard() {
  return (
    <div>
      <h1>Dashboard</h1>
      <div className="grid grid-cols-2 gap-4">
        <Suspense fallback={<p>Loading revenue...</p>}>
          <Revenue />
        </Suspense>
        <Suspense fallback={<p>Loading orders...</p>}>
          <RecentOrders />
        </Suspense>
      </div>
      <Suspense fallback={<p>Loading recommendations...</p>}>
        <Recommendations />
      </Suspense>
    </div>
  )
}
```

**JavaScript**

```jsx title="app/dashboard/page.js" 
import { Suspense } from 'react'
import { Revenue } from './revenue'
import { RecentOrders } from './recent-orders'
import { Recommendations } from './recommendations'

export default function Dashboard() {
  return (
    <div>
      <h1>Dashboard</h1>
      <div className="grid grid-cols-2 gap-4">
        <Suspense fallback={<p>Loading revenue...</p>}>
          <Revenue />
        </Suspense>
        <Suspense fallback={<p>Loading orders...</p>}>
          <RecentOrders />
        </Suspense>
      </div>
      <Suspense fallback={<p>Loading recommendations...</p>}>
        <Recommendations />
      </Suspense>
    </div>
  )
}
```

在这个例子中，如果 `Revenue` 在 200ms 内解析完成，`RecentOrders` 需要 1 秒，`Recommendations` 需要 3 秒，用户会看到每个区块在数据就绪时立即出现。

### 用嵌套边界实现渐进式细节

你可以嵌套 `<Suspense>` 边界，营造有层次的加载体验。例如，产品页可能先立即流式输出页头，然后输出产品详情，最后输出评论：

**TypeScript**

```tsx title="app/product/[id]/page.tsx" 
import { Suspense } from 'react'
import { ProductDetails } from './product-details'
import { Reviews } from './reviews'

export async function generateStaticParams() {
  const products = await getTopProducts()
  return products.map((product) => ({ id: product.id }))
}

export default async function ProductPage({
  params,
}: {
  params: Promise<{ id: string }>
}) {
  const { id } = await params

  return (
    <div>
      <h1>Product</h1>
      <Suspense fallback={<p>Loading product details...</p>}>
        <ProductDetails id={id} />
        <Suspense fallback={<p>Loading reviews...</p>}>
          <Reviews productId={id} />
        </Suspense>
      </Suspense>
    </div>
  )
}
```

**JavaScript**

```jsx title="app/product/[id]/page.js" 
import { Suspense } from 'react'
import { ProductDetails } from './product-details'
import { Reviews } from './reviews'

export async function generateStaticParams() {
  const products = await getTopProducts()
  return products.map((product) => ({ id: product.id }))
}

export default async function ProductPage({ params }) {
  const { id } = await params

  return (
    <div>
      <h1>Product</h1>
      <Suspense fallback={<p>Loading product details...</p>}>
        <ProductDetails id={id} />
        <Suspense fallback={<p>Loading reviews...</p>}>
          <Reviews productId={id} />
        </Suspense>
      </Suspense>
    </div>
  )
}
```

外层边界在 `ProductDetails` 解析完成前显示"Loading product details..."。它解析完成后，内层边界变为可见，显示"Loading reviews..."，直到 `Reviews` 解析完成。这样就形成了渐进式呈现。

### 把动态访问下沉

要最大化即时流式渲染的内容，关键在于把动态数据访问推迟到真正需要它的组件。这适用于 `params`、`searchParams`、`cookies()`、`headers()` 以及数据获取。如果你在布局或页面顶部 `await` 其中任何一项，那么该位置以下的所有内容都会变为动态，无法作为静态外壳预渲染。

取而代之，把 promise 向下传递，让消费它的组件在 `<Suspense>` 边界内解析：

**TypeScript**

```tsx title="app/dashboard/layout.tsx" 
import { Suspense } from 'react'
import { Nav } from './nav'
import { UserMenu } from './user-menu'
import { cookies } from 'next/headers'

export default function DashboardLayout({
  children,
}: {
  children: React.ReactNode
}) {
  const cookieStore = cookies() // Start the work, but don't await

  return (
    <div>
      <Nav>
        <Suspense fallback={<p>Loading user...</p>}>
          <UserMenu cookiePromise={cookieStore} />
        </Suspense>
      </Nav>
      {children}
    </div>
  )
}
```

**JavaScript**

```jsx title="app/dashboard/layout.js" 
import { Suspense } from 'react'
import { Nav } from './nav'
import { UserMenu } from './user-menu'
import { cookies } from 'next/headers'

export default function DashboardLayout({ children }) {
  const cookieStore = cookies() // Start the work, but don't await

  return (
    <div>
      <Nav>
        <Suspense fallback={<p>Loading user...</p>}>
          <UserMenu cookiePromise={cookieStore} />
        </Suspense>
      </Nav>
      {children}
    </div>
  )
}
```

在这个例子中，`<Nav>` 和 `{children}` 作为静态外壳的一部分渲染，因为布局中没有任何 await。只有 `<UserMenu>` 在解析 cookie promise 时挂起。如果布局在顶部调用 `await cookies()`，整个布局及其所有子级都会被阻止预渲染。

同样的原则适用于 `params` 和 `searchParams`。与其在页面层面解构它们，不如把 promise 传给需要该值的组件：

**TypeScript**

```tsx title="app/shop/[category]/page.tsx" 
import { Suspense } from 'react'
import { Hero } from './hero'
import { ProductGrid } from './product-grid'

export async function generateStaticParams() {
  const categories = await getCategories()
  return categories.map((c) => ({ category: c.slug }))
}

export default function ShopPage({
  params,
}: {
  params: Promise<{ category: string }>
}) {
  return (
    <div>
      <Hero />
      <Suspense fallback={<p>Loading products...</p>}>
        <ProductGrid paramsPromise={params} />
      </Suspense>
    </div>
  )
}
```

**JavaScript**

```jsx title="app/shop/[category]/page.js" 
import { Suspense } from 'react'
import { Hero } from './hero'
import { ProductGrid } from './product-grid'

export async function generateStaticParams() {
  const categories = await getCategories()
  return categories.map((c) => ({ category: c.slug }))
}

export default function ShopPage({ params }) {
  return (
    <div>
      <Hero />
      <Suspense fallback={<p>Loading products...</p>}>
        <ProductGrid paramsPromise={params} />
      </Suspense>
    </div>
  )
}
```

`<Hero />` 作为静态外壳的一部分绘制。`<ProductGrid>` 在需要分类时解析 `params`，只在自己的边界内挂起。

你也可以用 `.then()` 就地解开 promise，让子组件收到普通值而不是 promise：

**TypeScript**

```tsx title="app/shop/[category]/page.tsx" 
<Suspense fallback={<p>Loading products...</p>}>
  {params.then(({ category }) => (
    <ProductGrid category={category} />
  ))}
</Suspense>
```

**JavaScript**

```jsx title="app/shop/[category]/page.js" 
<Suspense fallback={<p>Loading products...</p>}>
  {params.then(({ category }) => (
    <ProductGrid category={category} />
  ))}
</Suspense>
```

这样既让 `ProductGrid` 保持简单（它接收 `string` 而不是 `Promise`），又把 `params` 的访问推迟到 Suspense 边界内部。

### 何时用 `loading.js`、何时用 `<Suspense>`

|  | `loading.js` | `<Suspense>` |
| -------------- | -------------------------- | ----------------------- |
| **范围**       | 整个页面                   | 任意组件                |
| **配置**       | 放入一个文件               | 显式包裹组件            |
| **导航**       | 作为即时回退内容被预取     | 默认不预取              |
| **最适合**     | 没有数据就什么都渲染不出的页面 | 大多数页面，用于细粒度控制 |

优先在靠近动态访问的位置使用显式的 `<Suspense>` 边界。预渲染器遇到动态工作时，会沿树向上寻找最近的 Suspense 边界。如果找不到，构建就会以[阻塞路由错误](https://nextjs.org/docs/messages/blocking-prerender-dynamic)失败。位于树较高位置的 `loading.js` 是有效边界，框架会找到它并停下，但此时整个页面会回退为整页骨架，而不是细粒度流式渲染。

### 流式输出中途的错误处理

如果某个组件在流式渲染开始后抛出错误，最近的 [`error.js`](../api-reference/file-conventions/error.md) 边界会捕获它，并在出错组件的位置渲染错误 UI。页面其余部分保持完好，只有出错的区块被替换。

由于 HTTP 状态码（`200 OK`）已随第一个分块发送出去，无法再改成 `4xx` 或 `5xx`。错误完全在流式输出的 HTML 内部处理。关于这一约束的更多说明见[HTTP 契约](#the-http-contract)。

## 把数据流式传给客户端

你可以在[服务器组件](../glossary.md#server-component)中发起获取，并把尚未解析的 promise 作为 prop 传给[客户端组件](../glossary.md#client-component)。promise 可以按需穿过任意多层。只有调用 React [`use`](https://react.dev/reference/react/use) API 读取该值的组件，才需要在外面包一个 `<Suspense>` 边界：

**TypeScript**

```tsx title="app/dashboard/page.tsx" 
import { Suspense } from 'react'
import { StatsChart } from './stats-chart'

type Stats = { revenue: number; orders: number }

async function getStats(): Promise<Stats> {
  const res = await fetch('https://api.example.com/stats')
  return res.json()
}

export default function Dashboard() {
  // Start the fetch during server render, don't await it
  const statsPromise = getStats()

  return (
    <Suspense fallback={<p>Loading chart...</p>}>
      <StatsChart dataPromise={statsPromise} />
    </Suspense>
  )
}
```

```tsx title="app/dashboard/stats-chart.tsx" 
'use client'

import { use } from 'react'

type Stats = { revenue: number; orders: number }

export function StatsChart({ dataPromise }: { dataPromise: Promise<Stats> }) {
  const stats = use(dataPromise)

  return <div>{/* render chart with stats */}</div>
}
```

**JavaScript**

```jsx title="app/dashboard/page.js" 
import { Suspense } from 'react'
import { StatsChart } from './stats-chart'

async function getStats() {
  const res = await fetch('https://api.example.com/stats')
  return res.json()
}

export default function Dashboard() {
  // Start the fetch during server render, don't await it
  const statsPromise = getStats()

  return (
    <Suspense fallback={<p>Loading chart...</p>}>
      <StatsChart dataPromise={statsPromise} />
    </Suspense>
  )
}
```

```jsx title="app/dashboard/stats-chart.js" 
'use client'

import { use } from 'react'

export function StatsChart({ dataPromise }) {
  const stats = use(dataPromise)

  return <div>{/* render chart with stats */}</div>
}
```

回退内容会随静态外壳立即发送。promise 解析后，React 把已完成的 HTML 流式写入页面。

### 在组件树中共享 promise

当多个组件需要同一份数据时，只发起一次获取，并通过 context provider 传递 promise，这样子级树中任何组件都能用 `use()` 解析它：

```tsx title="app/layout.tsx"
import { getUser } from '@/lib/data'
// Stores the promise in React context for the subtree
import { UserProvider } from './user-provider'

export default function Layout({ children }: { children: React.ReactNode }) {
  const userPromise = getUser()

  return <UserProvider userPromise={userPromise}>{children}</UserProvider>
}
```

完整模式请参阅[在 Context Provider 中使用 React 的 `use`](./single-page-applications.md#using-reacts-use-within-a-context-provider)。

## 在路由处理器中流式输出

上面的模式依赖 React 和 Suspense 来流式输出 UI。在 React 渲染之外，[路由处理器](../api-reference/file-conventions/route.md)可以使用 Web Streams API 流式输出原始响应。这适用于 Server-Sent Events、大文件生成，或任何你希望数据逐步到达的响应：

**TypeScript**

```ts title="app/api/stream/route.ts" 
export async function GET() {
  const encoder = new TextEncoder()

  const stream = new ReadableStream({
    async start(controller) {
      for (let i = 0; i < 10; i++) {
        controller.enqueue(encoder.encode(`Chunk ${i + 1}\n`))
        await new Promise((resolve) => setTimeout(resolve, 200))
      }
      controller.close()
    },
  })

  return new Response(stream, {
    headers: {
      'Content-Type': 'text/plain; charset=utf-8',
      'X-Content-Type-Options': 'nosniff',
    },
  })
}
```

**JavaScript**

```js title="app/api/stream/route.js" 
export async function GET() {
  const encoder = new TextEncoder()

  const stream = new ReadableStream({
    async start(controller) {
      for (let i = 0; i < 10; i++) {
        controller.enqueue(encoder.encode(`Chunk ${i + 1}\n`))
        await new Promise((resolve) => setTimeout(resolve, 200))
      }
      controller.close()
    },
  })

  return new Response(stream, {
    headers: {
      'Content-Type': 'text/plain; charset=utf-8',
      'X-Content-Type-Options': 'nosniff',
    },
  })
}
```

在浏览器中直接访问该路由，或用 `curl` 访问它，就能看到分块逐个到达：

```bash
curl http://localhost:3000/api/stream
```

你也可以流式输出文件，而无需把它们完整加载到内存中。使用 `FileHandle.readableWebStream()` 直接从文件获取 Web `ReadableStream`：

**TypeScript**

```ts title="app/api/download/route.ts" 
import { open } from 'node:fs/promises'

export async function GET() {
  const file = await open('/path/to/large-file.csv')

  return new Response(file.readableWebStream(), {
    headers: {
      'Content-Type': 'text/csv',
      'Content-Disposition': 'attachment; filename="data.csv"',
    },
  })
}
```

**JavaScript**

```js title="app/api/download/route.js" 
import { open } from 'node:fs/promises'

export async function GET() {
  const file = await open('/path/to/large-file.csv')

  return new Response(file.readableWebStream(), {
    headers: {
      'Content-Type': 'text/csv',
      'Content-Disposition': 'attachment; filename="data.csv"',
    },
  })
}
```

关于构建流式端点的更多细节，请参阅[路由处理器 API 参考](../api-reference/file-conventions/route.md)。

## 流式渲染与 Web Vitals

[Web Vitals](https://web.dev/articles/vitals) 是 Google 用来衡量用户体验的指标。流式渲染会直接影响其中若干项。

### TTFB 与 FCP

没有流式渲染时，服务器要等所有数据就绪才发送任何 HTML，因此 TTFB 等于最慢的那次查询。使用流式渲染时，服务器在静态外壳就绪后立即发送它，TTFB 缩短为渲染布局和回退内容所需的时间。浏览器立即绘制静态外壳，因此 FCP 与数据获取时间解耦。

### LCP（最大内容绘制）

如果你的 LCP 元素（主视觉图片、主标题、产品照片）位于某个 Suspense 边界内，那么在该边界的内容被替换进来之前，它无法绘制。这个元素于是取决于服务器为渲染它所做的工作，而不是初始的服务器响应时间。在客户端展示它也有代价，因为 React 会随边界的 HTML 一起流式发送一小段内联脚本，内容只有在该脚本执行后才会出现。

数据获取并不是边界延迟 LCP 元素的唯一原因。React 也会因为发送 HTML 需要时间而推迟较大的边界。参见[什么会激活 Suspense 边界](https://react.dev/reference/react/Suspense#what-activates-a-suspense-boundary)。

> **Good to know:**
>
> 经验法则是：只要存在 Suspense 边界，React 就可能使用它。在网络缓慢或 CPU 繁忙时，并发渲染甚至会在你没预料到的情况下退回到它。添加边界意味着接受这一点，所以不要添加用不到的边界。

要让 LCP 保持快速：

- 把 LCP 元素放在 Suspense 边界的**外部**或**上方**，让它们作为静态外壳的一部分渲染。
- 对于需要在浏览器发现其 `<img>` 元素之前就开始加载的已知 LCP 图片，使用 `next/image` 的 [`preload`](../api-reference/components/image.md#preload) prop。请参阅[图片加载指引](../api-reference/components/image.md#preload)，在预加载、尽早加载和 fetch 优先级之间做选择。预加载控制的是图片何时被获取，而不是何时被绘制。位于边界内的图片仍然要等待替换。
- 对于非图片的 LCP 元素（文本、标题），把它们渲染在 Suspense 边界之外。

### CLS（累积布局偏移）

当 Suspense 回退内容被解析后的内容替换时，浏览器会重新排版页面。如果回退内容和解析后的内容尺寸不同，周围布局就会偏移。要把 CLS 降到最低：

- 设计骨架回退内容时，让它**与所代表内容的尺寸相匹配**。与最终卡片网格高度和宽度相同的骨架可以防止偏移。
- 在 Suspense 边界周围使用固定高度或 min-height 容器，以便在内容到达前预留空间。

### INP（交互到下一次绘制）

流式渲染支持[选择性水合](https://react.dev/reference/react-dom/client/hydrateRoot)：React 会在组件流式送达时独立地对它们水合，并优先水合用户正在交互的内容。每个 `<Suspense>` 边界都是一个水合单元。没有它们，React 会以一次阻塞式的方式水合整个页面。有了它们，水合被拆成更小的任务，并让出主线程给浏览器，从而保持主线程可响应。[配套演示](https://streaming-demo.labs.vercel.dev/hydration-single)让你可以对比单次阻塞式水合与使用 Suspense 边界的[拆分水合](https://streaming-demo.labs.vercel.dev/hydration-split)。

### 提前发现资源

静态外壳在第一个 HTML 分块中就包含 `<link>` 和 `<script>` 标签。浏览器会立即发现并开始获取 CSS、JavaScript 和字体，此时服务器仍在生成内容。资源是在服务器的思考时间内被获取的，而不是在其之后。

在上面这个[仪表盘示例](#parallel-streaming-with-sibling-boundaries)中，`<h1>` 在外壳中渲染（有利于 LCP），每个数据区块在自己的 Suspense 边界后面独立流式渲染（有利于 INP，因为水合被拆分），骨架回退内容预留了空间（有利于 CLS）。

## HTTP 契约

一旦开始流式输出，HTTP 响应头（包括状态码）就已经发送给客户端了。**流式输出开始后，你无法再更改状态码或响应头。**本节的所有内容都源自这一根本性约束。

### 状态码

当 `<Suspense>` 回退内容渲染或某个组件挂起时，服务器必须确定使用 `200 OK` 才能开始发送 HTML 流。如果在流式输出中途触发 [`notFound()`](../api-reference/functions/not-found.md)，Next.js 无法回头把状态改为 `404`。作为替代，它会向流式输出的 HTML 中注入 `<meta name="robots" content="noindex">`，让搜索引擎不要索引该页面。同样，流式输出中途的 [`redirect()`](../api-reference/functions/redirect.md) 会变成客户端重定向，而不是 HTTP 重定向响应头。

### 流式渲染何时开始？

当 Suspense 回退内容开始渲染（例如 `loading.tsx`），或某个组件在 `<Suspense>` 边界下挂起时，响应体就开始流式输出。要返回 `404`，请把 `notFound()` 放在边界之前：

**TypeScript**

```tsx title="app/post/[slug]/page.tsx" 
import { Suspense } from 'react'
import { notFound } from 'next/navigation'
import { PostContent } from './post-content'

export async function generateStaticParams() {
  const posts = await getPublishedPosts()
  return posts.map((post) => ({ slug: post.slug }))
}

export default async function PostPage({
  params,
}: {
  params: Promise<{ slug: string }>
}) {
  const { slug } = await params
  const exists = await checkSlugExists(slug) // Fast existence check
  if (!exists) notFound() // Returns a 404 before streaming starts

  return (
    <Suspense fallback={<p>Loading post...</p>}>
      <PostContent slug={slug} />
    </Suspense>
  )
}
```

**JavaScript**

```jsx title="app/post/[slug]/page.js" 
import { Suspense } from 'react'
import { notFound } from 'next/navigation'
import { PostContent } from './post-content'

export async function generateStaticParams() {
  const posts = await getPublishedPosts()
  return posts.map((post) => ({ slug: post.slug }))
}

export default async function PostPage({ params }) {
  const { slug } = await params
  const exists = await checkSlugExists(slug) // Fast existence check
  if (!exists) notFound() // Returns a 404 before streaming starts

  return (
    <Suspense fallback={<p>Loading post...</p>}>
      <PostContent slug={slug} />
    </Suspense>
  )
}
```

> **Good to know:**
>
> 使用 [Cache Components](../getting-started/caching.md) 时，Next.js 会发送预渲染的外壳以及预加载 CSS、字体和图片的响应头，同时执行请求时检查。即使外壳没有可见 UI，或路由设置了 `instant = false`，这也会启动一个 `200` 响应。稍后的 `notFound()` 仍会渲染 not-found UI 并添加 `noindex`。
>
> 要返回请求时的 `404`，请在页面渲染前使用[代理](../api-reference/file-conventions/proxy.md)。代理还可以在渲染开始前重定向、重写或直接返回响应。在 [`next.config.js`](../api-reference/config/next-config-js/redirects.md) 中配置的重定向同样在页面渲染前执行。

### 机器人与爬虫

只能处理 HTML 的机器人和爬虫需要元数据出现在初始 HTML 的 `<head>` 中。Next.js 通过 user agent 识别它们，并等待 [`generateMetadata`](../api-reference/functions/generate-metadata.md) 解析完成后再流式输出页面内容。完整的浏览器和支持 DOM 的爬虫则可以随页面内容一起接收[流式元数据](../api-reference/functions/generate-metadata.md#streaming-metadata)。

你可以用 [`htmlLimitedBots`](../api-reference/config/next-config-js/htmlLimitedBots.md) 配置项自定义哪些机器人接收阻塞式元数据。更多细节请参阅 [`loading.js` 的 SEO 章节](../api-reference/file-conventions/loading.md#seo)。

#### Cache Components

使用 [Cache Components](../getting-started/caching.md) 时，访客和支持 DOM 的爬虫会立即收到预渲染的外壳，动态内容在解析完成时流式送入。只能处理 HTML 的机器人会跳过预渲染外壳，动态渲染页面，以便把元数据放进 `<head>`。元数据解析完成后，页面其余内容仍可继续流式输出。

当你的预渲染外壳依赖只在预渲染期间才存在的输入时，请留意这一点，例如构建时数据或请求时环境中无法获取的值。访客和支持 DOM 的爬虫会直接收到外壳，不会重新执行那段代码，而只能处理 HTML 的机器人会动态重新渲染，因此对人能正常加载的页面，对爬虫可能渲染失败。请确保外壳依赖的任何数据在请求时也可用。

## 什么会影响流式渲染

服务器与客户端之间任何会缓冲响应的层，都可能削弱流式渲染的效果。HTML 在服务器上也许是逐步生成的，但如果代理、CDN 甚至客户端自身要在渲染前收集所有分块，用户看到的仍是一次延迟后的响应，而不是渐进式渲染。

### 反向代理

Nginx 及类似的反向代理默认会缓冲响应。把 `X-Accel-Buffering` 响应头设为 `no` 可禁用缓冲：

```js title="next.config.js"
module.exports = {
  async headers() {
    return [
      {
        source: '/:path*{/}?',
        headers: [
          {
            key: 'X-Accel-Buffering',
            value: 'no',
          },
        ],
      },
    ]
  },
}
```

### CDN

内容分发网络可能会在转发给客户端之前缓冲整个响应。请查阅你的 CDN 提供商的文档了解流式支持情况。有些需要特定配置或套餐层级才能透传分块响应。

### Serverless 平台

并非所有 serverless 环境都支持流式渲染。例如，AWS Lambda 需要显式启用[响应流式模式](https://docs.aws.amazon.com/lambda/latest/dg/configuration-response-streaming.html)（它不是默认行为）。Vercel 原生支持流式渲染。

### 压缩

Gzip 和 Brotli 压缩在内部可能先缓冲分块再输出，因为压缩算法需要足够的数据才能高效压缩。这会为第一个可见分块增加延迟。如果你发现流式渲染有延迟，请检查压缩层是否足够积极地把数据刷出。

### 客户端

客户端也会缓冲。[Safari/WebKit](https://bugs.webkit.org/show_bug.cgi?id=252413) 会缓冲流式响应，直到接收到 1024 字节，因此非常小的响应会一次性绘制完，而不是渐进式显示。真实应用（布局、样式、脚本）很容易超过这个阈值，所以它只影响极简的演示或很小的路由处理器响应。

`curl` 等命令行工具默认也会缓冲。`-N` 参数可禁用输出缓冲，但 `curl` 仍依赖换行符才能把行刷到终端。一个发送分块却不含换行符的流，即使加上 `-N` 也可能看起来像是卡住了。

### 验证流式渲染是否生效

本节讲的是确认 HTTP 响应确实通过你的基础设施以分块形式到达。关于如何设计有意义的加载状态、有效放置 Suspense 边界，请参阅[使用 `<Suspense>` 的细粒度流式渲染](#granular-streaming-with-suspense)和 [Cache Components](../getting-started/caching.md) 指南。

**查看网络面板。**在 Chrome DevTools 中选择该文档请求，查看"计时"分解。较长的"内容下载"阶段配合较早的"首字节时间"，说明响应是在流式传输，而不是一次性到达。

**观察原始分块。**要确切看到服务器何时发送了什么，可以使用一个小脚本以流的方式读取响应。对于观察带时间戳的分块，它比 `curl` 更可靠，因为 `curl` 有自己的缓冲行为：

```js title="stream-observer.mjs"
const res = await fetch(
  'https://streaming-demo.labs.vercel.dev/suspense-demo',
  {
    headers: { 'Accept-Encoding': 'identity' },
  }
)

const reader = res.body.getReader()
const decoder = new TextDecoder()
let i = 0
const start = Date.now()

while (true) {
  const { done, value } = await reader.read()
  if (done) break
  console.log(`\nchunk ${i++} (+${Date.now() - start}ms)\n`)
  console.log(decoder.decode(value))
}
```

用 `node stream-observer.mjs` 运行。对于一个包含两个兄弟 Suspense 边界的页面（例如[配套演示的 Suspense 页面](https://streaming-demo.labs.vercel.dev/suspense-demo)），你会看到类似下面的输出：

```text title="Terminal"
chunk 0 (+0ms)    # Static shell: <head>, CSS, nav, fallback skeletons,
                  # <template id="B:0"> and <template id="B:1"> placeholders,
                  # bootstrap scripts
chunk 1 (+170ms)  # Component payload (self.__next_f.push) for hydration
chunk 2 (+1000ms) # Weather widget: payload + <div hidden id="S:0"> (swaps B:0)
chunk 3 (+3000ms) # Analytics dashboard: payload + <div hidden id="S:1"> (swaps B:1)
```

`<template id="B:0">` 标记是 Suspense 回退内容的占位符。当某个边界解析完成时，React 会流式发送一个包含已完成 HTML 的 `<div hidden id="S:0">`，以及一段把它替换进页面的脚本。时间戳显示了每个边界各自独立解析。

> **Good to know:**
>
> `Accept-Encoding: identity` 响应头会禁用压缩，因此分块不会被压缩层缓冲。

**对比一次机器人请求。**用 `headers: { 'User-Agent': 'Twitterbot/1.0', 'Accept-Encoding': 'identity' }` 给同一个脚本加上机器人 user agent。此时 `await fetch()` 本身会阻塞，直到整个渲染完成（对这个页面约 3 秒），因为服务器会等到文档完成后才返回响应。随后响应体会一次性到达，没有任何错开的 `+1000ms` / `+3000ms` 时间戳：

```text title="Terminal"
chunk 0 (+0ms) # Entire document in a single burst, after fetch() already waited
```

这就是[机器人与爬虫](#bots-and-crawlers)的行为：服务器等待完整渲染，然后发送一个完整成形的 HTML 文档，而不是流式输出。

### 平台支持

| 部署选项                                                            | 是否支持         |
| ------------------------------------------------------------------- | ---------------- |
| [Node.js 服务器](../getting-started/deploying.md#nodejs-server) | 支持             |
| [Docker 容器](../getting-started/deploying.md#docker)           | 支持             |
| [静态导出](../getting-started/deploying.md#static-export)       | 不支持           |
| [适配器](../getting-started/deploying.md#adapters)              | 取决于平台       |

详细配置说明请参阅[自托管指南](./self-hosting.md#streaming-and-suspense)。

## 小结

触发器是**你的代码**：异步工作、非确定性输出或运行时数据。当框架遇到这些情况时，会沿树向上寻找可用的 `<Suspense>` 边界作为回退。这些边界之上的所有内容构成[静态外壳](#the-static-shell)，并会被立即发送。每个边界解析完成时，React 就把结果流式写入页面。

关键决策是**缓存什么**以及**在哪里放置 Suspense 边界**。用 [`"use cache"`](../api-reference/directives/use-cache.md)尽可能多地缓存，以扩大静态外壳。把动态访问下沉到需要它的组件，并用 `<Suspense>` 包裹这些组件。其余一切都会成为外壳的一部分。

关于把这些模式应用到现有路由的分步流程，请参阅[优化静态外壳](./optimizing-the-static-shell.md)。

## 延伸阅读

- [RSC Explorer](https://rscexplorer.dev/) - 交互式工具，用于探索组件负载格式，并查看 React 如何从流式分块重建组件树
- [web.dev 上的 Streams API](https://web.dev/articles/streams) - 介绍支撑路由处理器流式渲染的 Web Streams API
- [分块传输编码（MDN）](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Transfer-Encoding) - 实现流式响应的 HTTP/1.1 机制
- [browser.engineering](https://browser.engineering/) - 深入探讨浏览器如何处理网络响应、渲染和渐进式显示
- [防止水合前闪烁](./preventing-flash-before-hydration.md) - 如何在浏览器绘制之前用客户端专属值（语言、主题、持久化状态）更新服务端渲染的 HTML

相关 API 参考与指南。

- [loading.js](../api-reference/file-conventions/loading.md)：loading.js 文件的 API 参考。
- [获取数据](../getting-started/fetching-data.md)：了解如何获取数据，并流式输出依赖数据的内容。
- [链接与导航](../getting-started/linking-and-navigating.md)：了解内置导航优化的工作原理，包括预取、预渲染和客户端导航，以及如何为动态路由和慢速网络优化导航。
- [自托管](./self-hosting.md)：了解如何在 Node.js 服务器、Docker 镜像或静态 HTML 文件（静态导出）上自托管 Next.js 应用。
- [渲染哲学](./rendering-philosophy.md)：了解 Next.js 如何在组件层面把静态渲染和动态渲染视为一个连续谱，以及这对部署意味着什么。
