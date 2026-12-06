---
source_url: https://nextjs.org/docs/app/guides/public-static-pages
source_hash: sha256:1279adfcf0238e09a24a8d9a908a2e59d554ce625444982d965b6be05c9ab3a4
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 构建公共页面

公共页面向每个用户展示相同的内容。常见的例子包括落地页、营销页和产品页。

由于数据是共享的，这类页面可以提前[预渲染](../glossary.md#prerendering)并复用。这会带来更快的页面加载和更低的服务器成本。

本指南将展示如何构建在用户之间共享数据的公共页面。

## 示例

作为示例，我们来构建一个产品列表页。

我们先从一个静态页头开始，然后添加一个带异步外部数据的产品列表，并学习如何在不阻塞响应的情况下渲染它。最后，我们再添加一个针对具体用户的促销横幅，而不把整个页面切换为[动态渲染](../glossary.md#dynamic-rendering)。

你可以在下面找到本示例用到的资源：

- [视频](https://youtu.be/F6romq71KtI)
- [演示](https://cache-components-public-pages.labs.vercel.dev/)
- [代码](https://github.com/nextjs/cache-components-public-pages)

### 第 1 步：添加一个简单的页头

我们先从一个简单的页头开始。

```tsx title="app/products/page.tsx"
// Static component
function Header() {
  return <h1>Shop</h1>
}

export default async function Page() {
  return (
    <>
      <Header />
    </>
  )
}
```

#### 静态组件

`<Header />` 组件不依赖任何在请求之间会变化的输入，例如：外部数据、请求头、路由参数、当前时间或随机值。

> **Good to know:**
>
> 如果你需要显示能感知语言环境的日期或时间，又不希望出现可见的闪烁，参见[防止水合前的内容闪烁](./preventing-flash-before-hydration.md)。

由于它的输出永不变化、可以提前确定，这类组件被称为**静态**组件。由于没有理由等待请求，Next.js 可以在[构建时](../glossary.md#build-time)安全地**预渲染**该页面。

我们可以通过运行 [`next build`](../api-reference/cli/next.md#next-build-options) 来确认这一点。

```bash title="Terminal"
Route (app)      Revalidate  Expire
┌ ○ /products           15m      1y
└ ○ /_not-found

○  (Static)  prerendered as static content
```

注意，尽管我们没有添加任何显式配置，产品路由仍被标记为静态。

### 第 2 步：添加产品列表

现在，我们来获取并渲染产品列表。

```tsx title="app/products/page.tsx"
import db from '@/db'
import { List } from '@/app/products/ui'

function Header() {}

// Dynamic component
async function ProductList() {
  const products = await db.product.findMany()
  return <List items={products} />
}

export default async function Page() {
  return (
    <>
      <Header />
      <ProductList />
    </>
  )
}
```

与页头不同，产品列表依赖外部数据。

#### 动态组件

由于这些数据**可能**随时间变化，渲染输出不再保证稳定。这使产品列表成为一个**动态**组件。

在没有额外指示的情况下，框架假定你希望在每次用户请求时获取**最新**数据。这一设计选择反映了标准 Web 行为：新的服务器请求会重新渲染页面。

不过，如果这个组件在请求时渲染，获取它的数据会延迟**整个**路由的响应。如果我们刷新页面，就能看到这种情况发生。

尽管页头是立即渲染的，但在产品列表完成获取之前，它无法被发送到浏览器。

为了保护我们免于这种性能悬崖，当我们第一次 **await** 这份未缓存的数据时，Next.js 会显示一个[警告](https://nextjs.org/docs/messages/blocking-prerender-dynamic)：在 `<Suspense>` 之外访问未缓存的数据会阻止路由被预渲染。

此时，我们必须决定如何**解除**响应的阻塞。有两种选择：

- [**缓存**](../glossary.md#cache-components)这个组件，让它变得**稳定**，并能与页面其余部分一起被预渲染。
- [**流式渲染**](../glossary.md#streaming)这个组件，让它变得**非阻塞**，页面其余部分不必等它。

在我们的场景中，产品目录在所有用户之间共享，所以缓存是正确的选择。

### 缓存组件

我们可以用 [`'use cache'`](../api-reference/directives/use-cache.md) 指令把函数标记为可缓存。

```tsx title="app/products/page.tsx"
import db from '@/db'
import { List } from '@/app/products/ui'

function Header() {}

// Cache component
async function ProductList() {
  'use cache'
  const products = await db.product.findMany()
  return <List items={products} />
}

export default async function Page() {
  return (
    <>
      <Header />
      <ProductList />
    </>
  )
}
```

这把它变成一个[缓存组件](../glossary.md#cache-components)。它第一次运行时，返回的内容会被缓存并复用。

如果缓存组件的输入在请求到达**之前**就已可用，它就能像静态组件一样被预渲染。

如果我们再次刷新，就能看到页面瞬间加载，因为缓存组件不会阻塞响应。而且，如果我们再运行一次 `next build`，就能确认页面仍然是静态的：

```bash title="Terminal"
Route (app)      Revalidate  Expire
┌ ○ /products           15m      1y
└ ○ /_not-found

○  (Static)  prerendered as static content
```

但是，页面很少能永远保持静态。

### 第 3 步：添加动态促销横幅

早晚有一天，即使简单的页面也需要一些动态内容。为演示这一点，我们来添加一个促销横幅：

```tsx title="app/products/page.tsx"
import db from '@/db'
import { List, Promotion } from '@/app/products/ui'
import { getPromotion } from '@/app/products/data'

function Header() {}

async function ProductList() {}

// Dynamic component
async function PromotionContent() {
  const promotion = await getPromotion()
  return <Promotion data={promotion} />
}

export default async function Page() {
  return (
    <>
      <PromotionContent />
      <Header />
      <ProductList />
    </>
  )
}
```

同样，它一开始是动态的。和之前一样，引入阻塞行为会触发 Next.js 的警告。

上一次，数据是共享的，所以可以缓存。这一次，促销内容依赖请求特定的输入，比如用户所在位置和 A/B 测试，因此我们无法通过缓存来摆脱阻塞行为。

### 部分预渲染

添加动态内容并不意味着我们必须回到完全阻塞的渲染方式。我们可以用流式渲染来解除响应的阻塞。

Next.js 默认支持流式渲染。我们可以用 [Suspense 边界](../glossary.md#suspense-boundary)告诉框架在哪里把流式响应切分成*块*，以及在内容加载期间显示什么回退 UI。

```tsx title="app/products/page.tsx"
import { Suspense } from 'react'
import db from '@/db'
import { List, Promotion, PromotionSkeleton } from '@/app/products/ui'
import { getPromotion } from '@/app/products/data'

function Header() {}

async function ProductList() {}

// Dynamic component (streamed)
async function PromotionContent() {
  const promotion = await getPromotion()
  return <Promotion data={promotion} />
}

export default async function Page() {
  return (
    <>
      <Suspense fallback={<PromotionSkeleton />}>
        <PromotionContent />
      </Suspense>
      <Header />
      <ProductList />
    </>
  )
}
```

回退会与其余静态和缓存内容一起被预渲染。内部组件稍后在其异步工作完成后流入。

有了这个改动，Next.js 就能把可预渲染的工作与请求时的工作分开，路由也就变成了[部分预渲染](../glossary.md#partial-prerendering-ppr)。

同样，我们可以通过运行 `next build` 来确认：

```bash title="Terminal"
Route (app)      Revalidate  Expire
┌ ◐ /products    15m      1y
└ ◐ /_not-found

◐  (Partial Prerender)  Prerendered as static HTML with dynamic server-streamed content
```

在[**构建时**](../glossary.md#build-time)，页面的大部分内容（包括页头、产品列表和促销回退）会被渲染、缓存并推送到内容分发网络。

在[**请求时**](../glossary.md#dynamic-rendering)，预渲染的部分会从靠近用户的 CDN 节点立即送出。

与此同时，针对具体用户的促销内容在服务端渲染，流式传输到客户端，并替换到回退所在的位置。

如果我们最后再刷新一次页面，就能看到页面的大部分内容瞬间加载，而动态部分在就绪后流入。

### 下一步

我们已经学会了如何构建整体静态、但包含少量动态内容的页面。

我们从静态页面开始，添加了异步工作，并通过缓存可预渲染的内容、流式传输不可预渲染的内容来解除阻塞行为。接下来，你可以：

- 在应用变化时[保持选定路由的输出静态](./keeping-pages-static.md)。
- [重新验证预渲染的页面或缓存的数据](./incremental-static-regeneration-cache-components.md)。
- [用路由参数创建变体](../api-reference/functions/generate-static-params.md)。
- [为 Cache Components 应用添加身份验证](./authentication-with-cache-components.md)。

* [保持页面静态](./keeping-pages-static.md)：在应用变化时保持选定路由的输出静态。
* [使用 Cache Components 的 ISR](./incremental-static-regeneration-cache-components.md)：了解如何预渲染一部分动态路由，为其余路由提供 App Shell，并在首次访问后升级它们。
