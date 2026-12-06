---
source_url: https://nextjs.org/docs/app/guides/keeping-pages-static
source_hash: sha256:095d1284df7fd44fa4b8d4966d7ce7c300a1c71f5fc89a2a2463fd2b13c7307e
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 让页面保持静态

在 [Cache Components](../api-reference/config/next-config-js/cacheComponents.md) 之前，诸如 [`dynamic = 'force-static'`](./caching-without-cache-components.md#dynamic)、`dynamic = 'force-dynamic'` 和 `dynamic = 'error'` 这样的路由段配置会为整条路由选择一种渲染模式。Cache Components 则允许一条路由同时组合预渲染的 UI、缓存内容以及在请求时渲染的请求特定内容。

这种灵活性对需要个性化的路由很有用。当路由的部分或全部必须避免请求时的服务器渲染、以获得可预测的性能和计算开销时，可以使用 [`ensureStatic`](../api-reference/file-conventions/route-segment-config/ensureStatic.md)。

## 判断哪些内容应保持静态

静态输出不依赖请求特定的数据。Next.js 可以在请求之前生成它，并在多个请求之间复用它。

使用 [Partial Prefetching](../api-reference/config/next-config-js/partialPrefetching.md) 时，路由输出会在三个[导航阶段](../glossary.md#navigation-stages)变得可用：

1. 默认的 `<Link>` 会加载 [App Shell](../glossary.md#app-shell)。
2. `<Link prefetch={true}>` 还可以加载该链接 URL 对应的内容。
3. 导航会渲染点击之后剩余的所有内容。

每个 `ensureStatic` 级别都会把静态要求扩展到这些阶段中的某一个。在下图中，灰色表示静态输出，蓝色表示可以在请求时渲染的内容：

![Shell、Prefetch 和 Navigation 三个阶段，条形图展示了每个 ensureStatic 值如何把静态要求扩展到这些阶段](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/ensure-static-visual.png)

根据哪个请求必须只使用静态输出，来选择级别：

- `'shell'`：由默认 `<Link>` 加载的 App Shell。
- `'prefetch'`：App Shell 加上 `<Link prefetch={true}>` 的[按链接预取](./optimizing-prefetching.md)，其中可以包含该链接的 [URL 数据](../glossary.md#url-data)对应的内容，例如 `params`。
- `'navigation'`：完整路由，包括用户导航之后返回的响应。

## 示例

下面的示例为一个在线商店的三个部分添加静态要求：共享的购物车、商品页面以及公开的购买指南。

```txt
app/
├── store/
│   ├── layout.tsx         # Shared layout with the cart
│   ├── page.tsx           # Product catalog
│   └── products/
│       └── [slug]/
│           └── page.tsx   # Product details and cart status
├── guides/
│   └── [id]/
│       └── page.tsx       # Editorial buying guides
└── ui/
    ├── cart.tsx
    └── product.tsx
lib/
└── guides.ts
```

启用 [Cache Components](../api-reference/config/next-config-js/cacheComponents.md) 和 [Partial Prefetching](../api-reference/config/next-config-js/partialPrefetching.md)：

```ts highlight={4,5} title="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  cacheComponents: true,
  partialPrefetching: true,
}

export default nextConfig
```

### 第 1 步：加载静态 App Shell

共享的商店布局会显示访客的购物车数量。`CartButton` 在服务器上从 cookie 读取该数量：

```tsx title="app/ui/cart.tsx"
import { cookies } from 'next/headers'

export async function CartButton() {
  const value = Number((await cookies()).get('cart-count')?.value ?? 0)
  return <button>Cart ({value})</button>
}
```

布局把 `CartButton` 放在 `<Suspense>` 内，这样在渲染当前数量时会提供一个静态 fallback：

```tsx title="app/store/layout.tsx"
import Link from 'next/link'
import { Suspense } from 'react'
import { CartButton } from '@/app/ui/cart'

export default function StoreLayout({ children }: LayoutProps<'/store'>) {
  return (
    <>
      <nav>
        <Link href="/store">Products</Link>
        <Link href="/guides">Buying guides</Link>
        <Suspense fallback={<button>Cart (0)</button>}>
          <CartButton />
        </Suspense>
      </nav>
      <main>{children}</main>
    </>
  )
}
```

导航和购物车 fallback 在所有访客之间共享。加载指向商店的链接时，不应该在用户点击之前就在服务器上渲染个性化的购物车数量。添加 `ensureStatic = 'shell'`，让默认 `<Link>` 请求只获取静态 App Shell：

```tsx highlight={5} title="app/store/layout.tsx"
import Link from 'next/link'
import { Suspense } from 'react'
import { CartButton } from '@/app/ui/cart'

export const ensureStatic = 'shell'

export default function StoreLayout({ children }: LayoutProps<'/store'>) {
  // ...
}
```

现在，默认的 `<Link>` 进入商店时会从静态输出加载导航和 `Cart (0)` fallback。服务器不会渲染当前购物车数量，直到后续的按链接预取或导航请求它。这样就避免了为用户可能永远不会点击的链接做请求时的服务器工作。

> **Good to know：**
>
> 如果只有 `CartButton` 需要从 App Shell 中推迟，你可以在该子树内调用 [`await prefetch()`](../api-reference/functions/prefetch.md)。而在这里，要求适用于整个商店 shell，包括未来的改动，因此布局使用了 `ensureStatic = 'shell'`。

### 第 2 步：预取静态商品详情

每个商品页面都把可在访客之间复用的详情与依赖当前访客的购物车操作组合在一起。`ProductDetails` 用 [`use cache`](../api-reference/directives/use-cache.md) 缓存其查询，而 `ProductCartStatus` 读取 cookie 来检查商品是否已在购物车中：

```tsx title="app/ui/product.tsx"
import { cookies } from 'next/headers'
import { db } from '@/lib/db'

type Params = Promise<{ slug: string }>

export async function ProductDetails({ params }: { params: Params }) {
  const { slug } = await params
  const product = await getProduct(slug)
  return <h1>{product.name}</h1>
}

export async function ProductCartStatus({ params }: { params: Params }) {
  const { slug } = await params
  const cart = (await cookies()).get('cart')?.value?.split(',') ?? []
  return (
    <button>{cart.includes(slug) ? 'Remove from cart' : 'Add to cart'}</button>
  )
}

async function getProduct(slug: string) {
  'use cache'
  return db.product.findUniqueOrThrow({ where: { slug } })
}
```

商品路由用 [`generateStaticParams()`](../api-reference/functions/generate-static-params.md) 预渲染目录中的商品 URL。分开的 `<Suspense>` 边界让商品详情可以带着静态的购物车 fallback 一起渲染：

```tsx title="app/store/products/[slug]/page.tsx"
import { Suspense } from 'react'
import { ProductCartStatus, ProductDetails } from '@/app/ui/product'

export function generateStaticParams() {
  return [{ slug: 'coffee-grinder' }]
}

export default function ProductPage({
  params,
}: PageProps<'/store/products/[slug]'>) {
  return (
    <>
      <Suspense fallback={<p>Loading product...</p>}>
        <ProductDetails params={params} />
      </Suspense>
      <Suspense fallback={<button>Add to cart</button>}>
        <ProductCartStatus params={params} />
      </Suspense>
    </>
  )
}
```

默认的商品链接会加载 App Shell，其中包含商品的 fallback。由于商品详情已经预渲染，目录可以在点击之前就把它们包含进来，只需设置 `prefetch={true}`：

```tsx title="app/store/page.tsx"
<Link href="/store/products/coffee-grinder" prefetch={true}>
  Coffee grinder
</Link>
```

每个可见的 `prefetch={true}` 链接都可能渲染 `ProductCartStatus`，从而为该商品个性化购物车操作。因此，一个显示 20 个商品的网格可能在用户点击某个商品之前触发 20 次请求时的服务器渲染。

添加 `ensureStatic = 'prefetch'`，让每次商品预取都只使用静态输出：

```tsx highlight={4} title="app/store/products/[slug]/page.tsx"
import { Suspense } from 'react'
import { ProductCartStatus, ProductDetails } from '@/app/ui/product'

export const ensureStatic = 'prefetch'

export default function ProductPage({
  params,
}: PageProps<'/store/products/[slug]'>) {
  // ...
}
```

现在每次商品预取都包含缓存的商品详情和静态的**加入购物车** fallback，而不会触发请求时的服务器渲染。当前购物车状态会在用户跟随链接之后渲染。

`ensureStatic` 的值覆盖整条路由，包括导出它的段之上的布局。在商品路由上，`'prefetch'` 也会让商店布局在按链接预取期间保持静态。

> **Good to know：**
>
> 如果只有 `ProductCartStatus` 需要从按链接预取中推迟，你可以在读取 cookie 之前调用 [`await navigation()`](../api-reference/functions/navigation.md)。而在这里，每次商品预取都必须避免请求时的服务器渲染，因此页面使用了 `ensureStatic = 'prefetch'`。

### 第 3 步：预渲染购买指南

商店还有公开的购买指南。每份指南都从数据库读取内容，并从 cookie 应用主题：

```tsx title="app/guides/[id]/page.tsx"
import { Suspense } from 'react'
import { cookies } from 'next/headers'
import { getGuide } from '@/lib/guides'

export default function GuidePage({ params }: PageProps<'/guides/[id]'>) {
  return (
    <Suspense fallback={<p>Loading guide...</p>}>
      <Guide params={params} />
    </Suspense>
  )
}

async function Guide({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params
  const guide = await getGuide(id)
  const theme = (await cookies()).get('theme')?.value
  return <article data-theme={theme}>{guide.content}</article>
}
```

现有的 `getGuide()` 辅助函数负责执行数据库查询：

```ts title="lib/guides.ts"
import { db } from '@/lib/db'

export async function getGuide(id: string) {
  return db.guide.findUniqueOrThrow({ where: { id } })
}
```

目前 `next build` 会为商店路由和购买指南生成部分预渲染结果：

```text title="Terminal"
Route (app)
├   /guides/[id]
│ └ ◐ /guides/[id]
├ ◐ /store
└   /store/products/[slug]
  ├ ◐ /store/products/[slug]
  └ ◐ /store/products/coffee-grinder

◐  (Partial Prerender)  prerendered as static HTML with dynamic server-streamed content
```

商店和商品路由出现部分输出是预期之内的，因为它们请求特定的购物车 UI 会在之后渲染。购买指南是公开的编辑内容页面，因此它们应当返回完整的静态输出，而不做请求时的服务器渲染。添加 `ensureStatic = 'navigation'`：

```diff title="app/guides/[id]/page.tsx"
  import { Suspense } from 'react'
  import { cookies } from 'next/headers'

+ export const ensureStatic = 'navigation'

  export default function GuidePage({ params }) {
    // ...
  }
```

再次运行 `next build` 时，Next.js 首先会报告该动态路由没有提供任何用于预渲染的参数值：

```bash title="Terminal"
Error: Page "/guides/[id]": `ensureStatic = "navigation"` requires an exported `generateStaticParams()` function.
Learn more: https://nextjs.org/docs/messages/generate-static-params#with-ensurestatic
    at ignore-listed frames
> Build error occurred
Error: Failed to collect page data for /guides/[id]
```

导出 `generateStaticParams()` 并返回至少一个购买指南 ID。Next.js 会在构建期间预渲染返回的 ID。其他允许的 ID 可以在其首次请求时生成，并把结果存储起来供后续请求使用。使用 `'navigation'` 时，该首次请求会等待完整的静态页面，而不是流式渲染一个 fallback。参见 [使用 Cache Components 的 ISR](./incremental-static-regeneration-cache-components.md#at-runtime)。

添加一个返回待预渲染指南 ID 的辅助函数：

```ts title="lib/guides.ts"
export async function getGuideIds() {
  const guides = await db.guide.findMany({ select: { id: true } })
  return guides.map(({ id }) => id)
}
```

```tsx highlight={3,7-10} title="app/guides/[id]/page.tsx"
import { Suspense } from 'react'
import { cookies } from 'next/headers'
import { getGuide, getGuideIds } from '@/lib/guides'

export const ensureStatic = 'navigation'

export async function generateStaticParams() {
  const ids = await getGuideIds()
  return ids.map((id) => ({ id }))
}

export default function GuidePage({ params }: PageProps<'/guides/[id]'>) {
  return (
    <Suspense fallback={<p>Loading guide...</p>}>
      <Guide params={params} />
    </Suspense>
  )
}

async function Guide({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params
  const guide = await getGuide(id)
  const theme = (await cookies()).get('theme')?.value
  return <article data-theme={theme}>{guide.content}</article>
}
```

`generateStaticParams()` 提供了参数值，但该指南仍然包含未缓存且请求特定的工作。下一次构建会报告该路由无法完全静态化：

```bash title="Terminal"
Error: Route "/guides/[id]": Next.js encountered uncached or runtime data on a route that must be fully static.

This route is configured to be fully static, but uncached or runtime data prevents it from being fully prerendered.

Ways to fix this:
  - [cache] For uncached data (`fetch`, database calls): cache the access with `"use cache"` (does not apply to `connection()`)
  - [remove] Remove the data access
  - [client] Read the data on the client

Learn more: https://nextjs.org/docs/messages/static-route-dynamic
    at Suspense (<anonymous>)
    at body (<anonymous>)
    at html (<anonymous>)
```

构建过程会指出受影响的路由，但其堆栈帧不包含数据访问的源码位置。为了在修复时获得经过源码映射的代码帧，请启动 `next dev` 并打开 `/guides/coffee`。如果只能运行构建，请使用 [`next build --debug-prerender`](./building.md#debug-prerender-errors)。

开发浮层首先指向未缓存的数据库查询：

```ts highlight={1} title="lib/guides.ts"
return db.guide.findUniqueOrThrow({ where: { id } })
```

它给出了三种处理未缓存数据的方式：

缓存：[缓存数据](https://nextjs.org/docs/messages/static-route-dynamic#cache-the-data)

```
async function getData() {
  "use cache"
  return await db.query(…)
```

移除：[移除数据访问](https://nextjs.org/docs/messages/static-route-dynamic#remove-the-data-access)

```
async function Page() {
- await connection()
  return <Content />
```

客户端：[在客户端读取数据](https://nextjs.org/docs/messages/static-route-dynamic#read-the-data-on-the-client)

```
'use client'
const data = useSWR('/api')
return <Content data={data} />
```

购买指南的内容可以在访客之间共享，因此**缓存**这一修复方式能保住页面的静态要求。为 `getGuide()` 添加 [`'use cache'` 指令](../api-reference/directives/use-cache.md)，让 Next.js 可以复用查询结果：

```ts highlight={9} title="lib/guides.ts"
import { db } from '@/lib/db'

export async function getGuideIds() {
  const guides = await db.guide.findMany({ select: { id: true } })
  return guides.map(({ id }) => id)
}

export async function getGuide(id: string) {
  'use cache'
  return db.guide.findUniqueOrThrow({ where: { id } })
}
```

查询被缓存之后，浮层会指向剩余的请求特定值：

```tsx highlight={1} title="app/guides/[id]/page.tsx"
const theme = (await cookies()).get('theme')?.value
```

现在浮层给出的是针对运行时数据的修复方式：

移除：[移除数据访问](https://nextjs.org/docs/messages/static-route-runtime#remove-the-data-access)

```
async function Page() {
- const store = await cookies()
  return <Content />
```

客户端：[在客户端读取数据](https://nextjs.org/docs/messages/static-route-runtime#read-the-data-on-the-client)

```
'use client'
use(browser('Read cookie'))
document.cookie.match(/cart=/)
```

购买指南不需要访客特定的主题，因此移除对 cookie 的访问：

```diff title="app/guides/[id]/page.tsx"
  import { Suspense } from 'react'
- import { cookies } from 'next/headers'
  import { getGuide, getGuideIds } from '@/lib/guides'

  // ...

  async function Guide({ params }) {
    const { id } = await params
    const guide = await getGuide(id)
-   const theme = (await cookies()).get('theme')?.value
-   return <article data-theme={theme}>{guide.content}</article>
+   return <article>{guide.content}</article>
  }
```

在数据库查询被缓存、请求特定的主题被移除之后，`next build` 会为列出的指南生成完整的静态页面：

```text title="Terminal"
Route (app)
├   /guides/[id]
│ ├ ◐ /guides/[id]
│ └ ○ /guides/coffee
├ ◐ /store
└   /store/products/[slug]
  ├ ◐ /store/products/[slug]
  └ ◐ /store/products/coffee-grinder

○  (Static)             prerendered as static content
◐  (Partial Prerender)  prerendered as static HTML with dynamic server-streamed content
```

现在列出的指南已完全预渲染。对于未列出的指南 ID，首次请求会等待 Next.js 生成并存储完整的静态页面。购买指南不再执行请求时的服务器渲染，而 `ensureStatic` 会报告未来任何会破坏该要求的改动。

现在，商店从静态 App Shell 加载共享导航，在按链接预取中包含缓存的商品详情而不会触发服务器，并为购买指南返回完整的静态输出。个性化的购物车数据仍然会在需要时渲染。

## 后续步骤

- [优化预取](./optimizing-prefetching.md#defer-work-to-a-later-stage)，以控制各个子树的渲染时机。
- [确保即时导航](./instant-navigation.md)，以验证进入商店的客户端导航能立即显示 UI。
- [迁移到 Cache Components](./migrating-to-cache-components.md)，以在现有应用中替换 `dynamic = 'force-static'` 这类路由级配置。

## API 参考

要求整条路由输出静态内容，或在某个子树内推迟工作。

- [ensureStatic](../api-reference/file-conventions/route-segment-config/ensureStatic.md)：通过 ensureStatic 路由段配置，要求所选路由输出保持静态，而不是按请求渲染。
- [prefetch](../api-reference/functions/prefetch.md)：使用 prefetch 函数，把运行时工作推迟到按链接预取或导航时。
- [navigation](../api-reference/functions/navigation.md)：使用 navigation 函数，把运行时工作推迟到用户导航时。
