---
source_url: https://nextjs.org/docs/app/guides/instant-navigation
source_hash: sha256:50be11a962d475b680aea1803ae92c10f33968120c3474193f49af5cd814c4db
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 确保即时导航

本指南将带你理解即时导航，编写一个能即时导航的路由，可视化初始 UI 中的内容，并用端到端测试把该行为固定下来。

## “即时”的含义

当浏览器能在用户点击的那一刻就开始渲染新页面，静态、缓存和回退内容立即出现，同时服务器把其余内容流式传入各自的回退时，这次导航就是**即时的**。

> **Good to know:**
>
> 这个定义假设缓存是预热的。冷缓存仍需要服务器计算一次缓存结果，因此对某个路由的首次导航可能仍需等待。

直接访问和客户端导航到同一路由可能产生不同的初始 UI。**直接访问**得到的是作为 HTML 的[**静态 shell**](../glossary.md#static-shell)，通常来自 CDN。**客户端导航**只会重新渲染当前路由与目标路由共享布局之下的部分，因此位于该位置之上的 `<Suspense>` 边界所定义的回退 UI 无法在过渡期间使用。

新页面是否即时出现，取决于共享布局之下的 `<Suspense>` 边界和缓存。

**为什么页面加载与客户端导航会产生不同的初始 UI**

在页面加载时，整个页面从文档根开始渲染。每个组件都在服务器上运行，任何挂起的内容都会被完整树中最近的 `<Suspense>` 边界捕获。

在 `/store/shoes` 与 `/store/hats` 之间的客户端导航中，只有 `/store` 布局之下的组件会重新渲染。根布局中的 `<Suspense>` 边界在页面加载时覆盖所有内容，但在这类导航中，它位于重新渲染范围之上，不会触发。

这也是客户端 Hook 行为不同的原因。`useSearchParams()` 在预渲染期间会挂起，因为构建时无法获得搜索参数。但在客户端导航中，路由器已经从 URL 获得了参数，该 Hook 会同步解析。同一个组件在客户端导航中可以立即渲染，但在页面加载时可能位于回退之后。

使用 `prefetch={true}` 时，按链接预取会在导航前解析链接的 URL 数据（`searchParams` 和 `params`）。首先要让路由凭借其 App Shell 实现即时导航。按链接预取无法修复一个不加它就会阻塞的路由。相关模式参见[优化预取](./optimizing-prefetching.md)。

## 快速开始

要充分利用即时导航，需要启用 [Cache Components](./migrating-to-cache-components.md)和 [Partial Prefetching](./adopting-partial-prefetching.md)，然后按出现的[校验错误](#validate-instant-navigation)逐项处理：

```ts title="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  cacheComponents: true,
  partialPrefetching: true,
}

export default nextConfig
```

为了帮你用代理自动化这个过程，每个部分都有对应的 Skill：[next-cache-components-adoption](https://www.skills.sh/vercel/next.js/next-cache-components-adoption)和 [next-partial-prefetching-adoption](https://www.skills.sh/vercel/next.js/next-partial-prefetching-adoption)。如果你想一次启用全部内容，可以把下面的提示词交给代理：

在这个应用中采用 Cache Components 和 Partial Prefetching，让导航变得即时。每个迁移都有对应的 Skill。

1\. 在你做任何改动之前，用通俗的语言向我解释什么是即时导航，以及采用它会带来哪些变化。

2\. 安装你需要的 Skill，然后在推进过程中用 next-dev-loop 和 agent-browser 针对运行中的开发服务器验证你的改动：
&#x20;  \- next-cache-components-adoption: https\://www\.skills.sh/vercel/next.js/next-cache-components-adoption
&#x20;  \- next-partial-prefetching-adoption: https\://www\.skills.sh/vercel/next.js/next-partial-prefetching-adoption
&#x20;  \- next-dev-loop: https\://www\.skills.sh/vercel/next.js/next-dev-loop

3\. 每个 Skill 都会把决策留给我，例如每个拉取请求要完成多少工作。请把这些疑问提给我并等待我的答复，而不是替我决定。先采用 Cache Components，再采用 Partial Prefetching，并遵循每个 Skill 给出的工作流。不要急着追求构建通过。

4\. 每完成一步，给我一张表格，列出你改动过的路由以及每条路由的变化，并向我说明这对应用意味着什么。只讲结果，不讲实现细节。

本指南的其余部分将介绍这些迁移所用的工具，演示一个从阻塞到即时的导航，检查初始 UI 中会出现什么，并用端到端测试把结果固定下来。

## 工具

### 构建静态 shell

使用 Cache Components 时，**缓存指令**（`"use cache"` 及其变体）为异步函数的结果赋予生命周期，这正是 Next.js 能把它包含进静态 shell 的原因。

> **Good to know:**
>
> [`"use cache: private"`](../api-reference/directives/use-cache-private.md)是用于缓存会读取 `cookies()`、`headers()` 等运行时 API 的函数的变体。结果只在浏览器中缓存，不在服务器上缓存。**它不能成为静态 shell 的一部分。** 关于它如何与预取配合，参见优化预取指南中的 [`"use cache: private"`](./optimizing-prefetching.md#use-cache-private)。

**`<Suspense>`** 为树中读取未缓存数据或 `cookies()`、`headers()` 等运行时 API 的部分声明回退 UI；内容解析后会流式传入该回退。

> **Good to know:**
>
> 回退本身可以访问 `cookies()`、`headers()` 或完整 URL。在构建时，该回退自身会挂起，需要在树中更靠上的位置再有一个 `<Suspense>` 边界。对于带 `prefetch={true}` 的链接，[按链接预取](./optimizing-prefetching.md)会在导航前提供 URL 数据，因此该回退可以成为预取 UI 的一部分。时间戳或数据获取之类的缓存值可以直接放在回退内部。

Next.js 还可以为每个路由生成一个[**App Shell**](../glossary.md#app-shell)，它在客户端导航期间渲染，而其余内容以流式传入。Partial Prefetching 把 App Shell 用作默认的 `<Link>` 预取内容。带 `prefetch={true}` 的链接还可以解析依赖该链接 URL 数据的缓存内容。

### 为链接预取 URL 数据

在 [Partial Prefetching](./adopting-partial-prefetching.md)下，每个可见的 `<Link>` 默认预取目标的 App Shell。指向同一路由的链接共享同一个 App Shell，而不会为每个链接触发单独的 App Shell 请求。

要为特定链接在预取 shell 的同时预取页面内容，请设置 [`prefetch={true}`](../api-reference/components/link.md#prefetch)：

```tsx
<Link href="/checkout" prefetch>
  Checkout
</Link>
```

启用 Partial Prefetching 后，`prefetch={true}` 还会让该链接加入[按链接预取](./optimizing-prefetching.md)，在点击之前解析按链接的 URL 数据（`params`、`searchParams`、完整 URL）。

### 校验即时导航

**默认情况下**（`validationLevel: 'warning'`），Cache Components 应用会在开发环境中校验每个 Page 段和 Default 段。校验会揭示哪些因素会让进入某个段的导航无法即时完成——哪些导航会阻塞、哪里缺少 `<Suspense>` 边界，以及哪些数据未缓存就到达用户。

要退出自动校验、只校验显式导出 `instant` 的段，请把 [`validationLevel`](../api-reference/file-conventions/route-segment-config/instant.md#configuring-validation-defaults)设置为 `'manual-warning'`：

```ts highlight={7} title="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  cacheComponents: true,
  experimental: {
    instantInsights: {
      validationLevel: 'manual-warning',
    },
  },
}

export default nextConfig
```

**校验如何模拟不同的导航**

对于每个被校验的路由，Next.js 会在路由层级的不同位置分别检查初始页面加载和客户端导航。

对于 `/shop/[slug]` 这样的路由，校验会检查：

- **页面加载**：整棵树从根开始渲染。根布局的 `<Suspense>` 会捕获所有内容。
- **客户端导航**（例如从 `/shop/shoes` 到 `/shop/hats`）：`/shop` 布局已经挂载，只有其下的页面会重新渲染。根布局中的 `<Suspense>` 边界不会覆盖这次导航。

每种情况都独立校验。覆盖一条导航路径的 `<Suspense>` 边界可能不会覆盖另一条。这就是为什么一个页面可能通过页面加载检查，却在客户端导航中失败，也是为什么随着路由数量增长，手工发现这些问题很困难。

### 在 CI 中测试

`@next/playwright` 包提供了一个 [`instant()`](testing/playwright.md#testing-instant-navigations)辅助函数，它把你的断言限定在导航时立即可用的 UI 上，从而让回归在 CI 中暴露。相关模式参见[用 e2e 测试防止回归](#prevent-regressions-with-e2e-tests)。

### 检查加载状态

Next.js DevTools 中的 **Navigation Inspector** 会把页面冻结在其初始加载状态，直接访问时显示静态 shell，客户端导航时显示预取的目标。使用该检查器查看有多少有意义的内容进入了 shell。

配合 React DevTools 的 Suspense 面板，可以看到具体哪个边界覆盖页面的哪一部分。工作流参见[用 Next.js DevTools 可视化加载状态](#visualize-loading-states-with-the-nextjs-devtools)。

关于减少回退覆盖范围、让更多已完成的 UI 立即可用的模式，参见[优化静态 shell](./optimizing-the-static-shell.md)。

## 一个能即时导航的页面

为了看到这些基础构件如何运作，我们来看一个小型商店应用。每个商品在 `/store/[slug]` 都有自己的页面，可以从首页以及其他商品页面到达。目标是导航到商品页以及在商品之间导航都是即时的。

商品页面获取两部分数据：商品详情（名称、价格）和实时库存。

- 没有 `generateStaticParams`，意味着 `slug` 只在请求时才知道
- 两个组件都 await `params` 来获取 `slug`，这会挂起。每个组件都有自己的 `<Suspense>` 边界
- **商品信息**很少变化，通过缓存函数从数据库查询
- **库存**在每次请求时都必须是新的。该数据库查询位于 `<Suspense>` 边界内

```tsx highlight={7-12,31} title="app/store/[slug]/page.tsx"
import { Suspense } from 'react'
import { db } from '@/lib/db'

export default function ProductPage(props: PageProps<'/store/[slug]'>) {
  return (
    <div>
      <Suspense fallback={<p>Loading product...</p>}>
        <ProductInfo params={props.params} />
      </Suspense>
      <Suspense fallback={<p>Checking availability...</p>}>
        <Inventory params={props.params} />
      </Suspense>
    </div>
  )
}

type Params = PageProps<'/store/[slug]'>['params']

async function ProductInfo({ params }: { params: Params }) {
  const { slug } = await params
  const product = await getProduct(slug)
  return (
    <>
      <h1>{product.name}</h1>
      <p>${product.price}</p>
    </>
  )
}

async function getProduct(slug: string) {
  'use cache'
  return db.products.findBySlug(slug)
}

async function Inventory({ params }: { params: Params }) {
  const { slug } = await params
  const item = await db.inventory.findBySlug(slug)
  return <p>{item.count} in stock</p>
}
```

Cache Components 会在开发环境中自动校验这个路由。如果有东西会阻塞导航，开发浮层会显示一条 **blocking-route** 洞察，指出有问题的组件并指向以下修复方式：

Cache：[缓存该组件或数据](https://nextjs.org/docs/messages/blocking-prerender-dynamic#cache-the-component-or-data)

```
async function Posts() {
  "use cache"
  return <List items={…} />
```

Stream：[包装进 Suspense 或移入 Suspense](https://nextjs.org/docs/messages/blocking-prerender-dynamic#wrap-in-or-move-into-suspense)

```
<Suspense fallback={…}>
  <DataChild />
</Suspense>
```

> **Good to know:**
>
> 每张修复卡片都链接到一份详细演练，包含模式、代码示例和取舍。点击卡片即可深入阅读，或使用 **Copy prompt** 把修复交给你的代理。相关循环参见 [AI 工作流](#ai-workflow)。

校验会在每次页面加载时使用来自浏览器的真实请求运行，因此 `[slug]` 之类的动态参数会按你导航时的实际值进行检查。

### 客户端组件页面

一次软导航进入顶部带 `"use client"` 的页面时，行为类似单页应用过渡，导航时没有服务器渲染，因此它是即时的。开发浮层不会把这一项放进修复卡片，因为它比推荐的做法影响更大，而推荐做法会让页面保持在服务器组件模型中。当页面完全交互式且必须是客户端组件时，才选择 `"use client"`。

> **Good to know:**
>
> `"use client"` 不会跳过对静态 shell 的校验。`useSearchParams()` 之类的 Hook 仍然需要 `<Suspense>` 边界。

## 用 Next.js DevTools 可视化加载状态

使用 Next.js DevTools 中的 **Navigation Inspector**，可以在动态数据流式传入之前，查看页面加载和客户端导航期间会出现什么。预览加载状态，检查哪些内容会立即出现，以及 `<Suspense>` 边界应放在哪里。

> **Good to know:**
>
> 当 `next dev`[绕过服务器缓存](https://nextjs.org/docs/messages/cache-bypass-in-dev)时，它会跳过即时导航校验。你不会看到该请求的校验错误或洞察。关于 Playwright 测试，参见[开发环境中的请求拦截](testing/playwright.md#request-interception-in-development)。

如果指示器遮住了应用的某部分，请[移动徽标](./devtools.md#move-the-badge)到另一个角落。

[React DevTools 的 Suspense 面板](https://react.dev/learn/react-developer-tools)可以与之互补：它列出树中的 `<Suspense>` 边界，并让你在回退状态和已解析状态之间切换每个边界，从而清楚看到哪个边界覆盖页面的哪一部分。

启用 Cache Components 时，Navigation Inspector 可用：

```ts highlight={4} title="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  cacheComponents: true,
}

export default nextConfig
```

打开 Next.js DevTools 并选择 **Navigation Inspector**，然后开启 **Pause on navigations**。面板会显示 **Waiting for navigation...**。开启该开关后，下一次刷新或点击链接会冻结页面，以便你检查 shell。

刷新商品页面。检查器会显示标记为 **Page load** 的 **Loading shell** 以及目标 URL。两个回退都会出现：“Loading product...”和“Checking availability...”。这个路由没有 `generateStaticParams`，因此即使重复访问，静态 shell 也不包含商品详情。

![Navigation Inspector 面板显示标记为 “Page load” 的 “Loading shell” 以及目标 URL](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/inspector-load.png)

页面刷新之后。

点击 **Resume** 可看到商品详情和库存。

现在从 `/store/shoes` 点击一个带 `prefetch={true}` 的链接到 `/store/hats`。商品名称和价格可见，同时库存仍显示“Checking availability...”。检查器会把捕获的客户端导航标记为 **Client nav**，并列出其源路由和目标路由。

![Navigation Inspector 面板显示标记为 “Client nav” 的 “Loading shell” 以及源路由和目标路由](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/inspector-client.png)

一次客户端导航之后。

如果点击链接后面板关闭了，请重新打开 **Navigation Inspector**。关闭 **Pause on navigations** 以加载库存，并停止暂停后续导航。如果面板显示的是 **Waiting for navigation...** 而不是 **Resume**，这个方法同样有效。

> **Good to know:**
>
> 页面加载和客户端导航可能产生不同的 shell。`useSearchParams` 之类的客户端 Hook 在页面加载时会挂起（构建时不知道搜索参数），但在客户端导航时会同步解析（路由器已经持有参数）。

### 用浏览器自动化检查加载状态

启用 Cache Components 后，你可以在运行中的 `next dev` 服务器上使用 [`@next/playwright` 提供的 `instant()`](testing/playwright.md#testing-instant-navigations)。它会像检查器那样暂停同一次导航，并在回调结束后恢复。

要检查客户端导航，请先打开源页面，然后在 `instant()` 内点击它的链接。Next.js 会等待该链接的预取完成。在商店示例中，Hats 链接在启用 Partial Prefetching 的情况下使用 `prefetch={true}`，因此库存仍在加载时商品名称和价格就可见了。指向同一路由的默认 `<Link>` 会显示两个回退。若在回调内改为调用 `page.goto('/store/hats')`，检查的则是页面加载时的静态 shell。

这展示了在预取完成后该链接能显示什么。要衡量预取是否真的在用户点击前完成，请在不暂停导航的生产测试构建中观察该链接。

## 用 e2e 测试防止回归

校验会在开发期间发现结构性问题，但随着代码库增长，结构检查只能告诉你 shell 存在。它们无法告诉你其中是否是正确的内容。E2E 测试填补了这一空白：它们对导航完成时用户实际看到的内容做断言，在回归上线前捕获它们。

使用 [`@next/playwright` 提供的 `instant()`](testing/playwright.md#testing-instant-navigations)来测试上面的商品路由。

一个路由可以通过两种方式到达，而一个 `<Suspense>` 边界可能覆盖其中一种而不覆盖另一种：

- **初始页面加载**：使用 `page.goto()` 测试文档响应中的静态 UI。
- **客户端导航**：点击 `<Link>` 测试目标预取的 UI。[按链接预取](./optimizing-prefetching.md)可以为该 UI 添加请求专属内容。

```typescript highlight={6-18,29-41} title="e2e/navigation.test.ts"
import { test, expect } from '@playwright/test'
import { instant } from '@next/playwright'

test.describe('Product page (/store/[slug])', () => {
  test('is instant on an initial page load', async ({ page, baseURL }) => {
    await instant(
      page,
      async () => {
        await page.goto('/store/hats')
        await expect(
          page.getByText('Loading product...').filter({ visible: true })
        ).toBeVisible()
        await expect(
          page.getByText('In stock').filter({ visible: true })
        ).toHaveCount(0)
      },
      { baseURL }
    )
    await expect(page.getByRole('heading', { level: 1 })).toContainText(
      'Baseball Cap'
    )
    await expect(
      page.getByText('In stock').filter({ visible: true })
    ).toBeVisible()
  })

  test('is instant on a client navigation', async ({ page }) => {
    await page.goto('/store/shoes')
    await instant(page, async () => {
      await page
        .locator('a[href="/store/hats"]')
        .filter({ visible: true })
        .click()
      await page.waitForURL((url) => url.pathname === '/store/hats')
      await expect(page.getByRole('heading', { level: 1 })).toContainText(
        'Baseball Cap'
      )
      await expect(
        page.getByText('In stock').filter({ visible: true })
      ).toHaveCount(0)
    })
    await expect(
      page.getByText('In stock').filter({ visible: true })
    ).toBeVisible()
  })
})
```

示例路由没有 `generateStaticParams`，因此其商品标题不在初始静态 shell 中。在初始加载作用域内检查商品回退，并在其完成后检查标题。在客户端导航中，按链接预取会让商品标题在该作用域内可用。

关于[安装](testing/playwright.md#installing-the-helper)、[生产环境设置](testing/playwright.md#production-builds)和[搜索参数更新](testing/playwright.md#search-parameter-updates)，参见 Playwright 指南。

## 修复阻塞的导航

考虑另一个路由 `/products/[slug]`，它从公开 API 获取商品数据，并在旁边显示一个精选列表：

```tsx title="app/products/[slug]/page.tsx"
export default async function ProductPage(
  props: PageProps<'/products/[slug]'>
) {
  const featured = await getFeatured()
  const { slug } = await props.params
  const res = await fetch(`https://next-recipe-api.vercel.dev/products/${slug}`)
  const product = await res.json()

  return (
    <div>
      <FeaturedSection items={featured} />
      <h1>{product.name}</h1>
      <p>${product.price}</p>
      <p>{product.description}</p>
    </div>
  )
}

async function getFeatured() {
  const res = await fetch('https://next-recipe-api.vercel.dev/products?limit=3')
  return res.json()
}
```

两个 `fetch()` 调用在顶层阻塞：一个未缓存的精选列表获取，以及一个按 slug 获取商品（它还会 await `params`）。两者都会以即时校验错误的形式出现，一次一个。

### 第 1 步：把依赖 slug 的工作移入 Suspense

校验会先暴露按 slug 获取商品的问题。

![针对 blocking-route 的开发浮层洞察，显示 app/products/\[slug\]/page.tsx 上的未缓存数据访问，带有 Stream、Cache 和 Block 修复卡片](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/instant-insight.png)

把依赖 slug 的工作抽取到一个子组件中，并用 `<Suspense>` 包裹：

```tsx highlight={21-23} title="app/products/[slug]/page.tsx"
import { Suspense } from 'react'

async function ProductInfo({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params
  const res = await fetch(`https://next-recipe-api.vercel.dev/products/${slug}`)
  const product = await res.json()
  return (
    <>
      <h1>{product.name}</h1>
      <p>${product.price}</p>
      <p>{product.description}</p>
    </>
  )
}

export default async function ProductPage(
  props: PageProps<'/products/[slug]'>
) {
  const featured = await getFeatured()
  return (
    <div>
      <FeaturedSection items={featured} />
      <Suspense fallback={<p>Loading product...</p>}>
        <ProductInfo params={props.params} />
      </Suspense>
    </div>
  )
}
```

现在 `await props.params` 和商品获取会一起挂起。商品获取的错误消失了，校验继续处理下一个阻塞点。

### 第 2 步：缓存精选内容的获取

现在校验会在 `getFeatured()` 上触发。

![针对未缓存 getFeatured() 获取的开发浮层洞察，带有 Stream、Cache 和 Block 修复卡片](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/instant-insight-4.png)

为获取函数添加 `"use cache"` 指令：

```tsx title="app/products/[slug]/page.tsx"
async function getFeatured() {
  'use cache'
  const res = await fetch('https://next-recipe-api.vercel.dev/products?limit=3')
  return res.json()
}
```

结果在 fetch 层级被缓存。精选列表随 App Shell 一起下发。

> **Good to know:**
>
> 在无服务器部署中，使用 `"use cache"` 的内存缓存不会跨实例持久化。考虑使用 [`"use cache: remote"`](../api-reference/directives/use-cache-remote.md)进行持久化缓存。

校验通过了。打开 DevTools 并尝试一次客户端导航。精选区域会立即出现，**“Loading product...”**会显示商品详情将在哪里流式传入。

### 迭代加载状态

校验通过意味着导航是即时的。它并不意味着加载状态很好。放在树中较高位置的 `<Suspense>` 边界（比如包裹整个页面）也许能通过校验，但它会在每次导航时用单个回退替换页面的大部分内容。

最好的加载状态会尽可能保留真实、已缓存的内容可见，只在数据真正传输中时才显示回退。一个让页头、图片和描述保持可见、只有价格和库存位于回退之后的商品页面，即使总加载时间相同，也会比整页骨架感觉更快。

使用 [DevTools](#visualize-loading-states-with-the-nextjs-devtools)查看用户实际看到的内容，或参见 [AI 工作流](#ai-workflow)了解如何用代理自动化这一循环。

## AI 工作流

从高层看，代理会这样优化单次导航：

- **观察**：阅读校验洞察，选择应当立即出现的具体导航和 UI。
- **测试**：确认目标 UI 正常渲染，然后编写一个 `instant()` 测试，并在改动路由之前验证它会失败。
- **修复**：校验错误会指出具体组件并建议修复方式（`use cache` 或 `<Suspense>`）。代理应用修复并重新运行校验。
- **验证**：针对类生产构建运行测试，并把通过的测试保留为回归防线。

代理不需要理解完整的缓存模型，只需跟随洞察和错误直到它们消失。不过它确实需要你特定的应用意图。告诉它什么应当立即出现、什么可以流式传入、什么必须保持最新。当缓存决策不明确时，把数据放在 `<Suspense>` 之后保持最新，而不是猜测缓存生命周期。

对于[迭代加载状态](#iterate-on-loading-states)，“最大化我的内容，并减少需要放在 spinner 后面的部分”这样的提示词很适合用来把边界往下推。

处理 Cache Components 路由的代理通常会用三个杠杆：

- **向下推**：把 I/O 抽取到被 Suspense 包裹的子组件中，让父组件保持静态，静态兄弟组件则被提升进 shell。
- **缓存**：把 `'use cache'` 与 [`cacheLife`](../api-reference/functions/cacheLife.md)搭配，分配新鲜度配置。
- **按链接预取**（仅导航）：当路由读取 URL 数据（`searchParams` 或 `params`）时，让它加入[按链接预取](./optimizing-prefetching.md)，以便框架在链接预取时解析该数据。来自 `cookies()` 或 `headers()` 的会话数据不加它就已经会进入 App Shell。

每次重构都应配合改动前后的截图验证，确认改动确实生效。看起来完全相同的截图意味着重构没有起作用。

要让代理看到它们的改动实际渲染出什么，可以配合 [agent-browser](https://github.com/vercel-labs/agent-browser)。启用 React DevTools 后，它会报告组件树以及哪些 `<Suspense>` 边界仍在挂起，因此代理可以做出改动、对 shell 截图、检查落地情况并调整。设置参见 AI 代理指南中的[运行时可见性](./ai-agents.md#runtime-visibility)。

[`next-cache-components-optimizer`](./ai-agents.md#next-cache-components-optimizer)Skill 把这套循环打包了起来。它会确认目标 UI 正常渲染，编写一个在修复前会失败的 `instant()` 测试，然后针对类生产构建把它调到通过，并作为回归防线交付。你可以用它处理初始加载（硬导航）、客户端导航（软导航）或两者。

## 退出校验

并非每个布局或页面都能或都应该即时。当结构性修复不值得投入，或某个路由不是即时导航的优先事项时，可以在两个范围之一调整校验。

开发浮层会在每条洞察旁把它显示为 **Block** 修复：

Block：[允许阻塞路由](https://nextjs.org/docs/messages/blocking-prerender-dynamic#allow-blocking-route)

```
// page.tsx or layout.tsx
export const instant = false
```

在页面或布局文件上设置 `instant = false`。这会让该段退出校验反馈。如果其结构支持，该段仍可能即时导航；只是框架不再为它显示洞察。其下方同级段之间的导航仍然会被校验。

```tsx title="app/dashboard/layout.tsx"
export const instant = false
```

在 `/dashboard/layout.tsx` 上设置 `false` 后，校验不再标记从外部进入 `/dashboard` 的导航；而 `/dashboard/a` 与 `/dashboard/b` 之间的导航仍会被检查。

子页面默认仍会被校验。要让某个子页面退出，请从该页面导出 `instant = false`。如果它是客户端组件，请使用[服务器组件页面包装器](../api-reference/file-conventions/route-segment-config/instant.md#client-component-pages)。

对于退出的段，导航会在服务器上阻塞。如果内容依赖 cookie 或 header，但有已知的缓存生命周期，用 [`use cache: private`](../api-reference/directives/use-cache-private.md)缓存它，可以让 App Shell 在点击之前就带上它，而不必退出校验，只要它的 [`stale`](../api-reference/functions/cacheLife.md#stale)时间至少为 5 分钟。

## 下一步

- [采用 Partial Prefetching](./adopting-partial-prefetching.md)，了解推荐的 `<Link>` 默认行为和分步采用路径
- [`instant` API 参考](../api-reference/file-conventions/route-segment-config/instant.md)，了解完整配置
- [优化预取](./optimizing-prefetching.md)，当路由的部分内容依赖 URL 数据（`searchParams` 或 `params`）并应在导航前解析时
- [缓存](../getting-started/caching.md)，了解 `use cache`、Suspense 和 Partial Prerendering 的背景
- [重新验证](../getting-started/revalidating.md)，了解如何用 `cacheLife` 和 `updateTag` 让缓存数据过期

## 了解更多

探索完整的 instant API、缓存和重新验证。

- [instant](../api-reference/file-conventions/route-segment-config/instant.md)：为路由段配置即时导航校验。
- [Playwright](testing/playwright.md)：了解如何为 Next.js 设置 Playwright 进行端到端（E2E）测试。
- [DevTools](./devtools.md)：使用 Next.js DevTools 检查诊断、预览加载状态，并在开发指示器遮住应用时移动或隐藏它。
- [优化预取](./optimizing-prefetching.md)：解析按链接的 URL 数据、把会话数据包含进 App Shell，或把昂贵的工作推迟到更晚的导航阶段。
- [缓存](../getting-started/caching.md)：了解如何在 Next.js 中缓存数据和 UI
- [重新验证](../getting-started/revalidating.md)：了解如何使用基于时间和按需策略重新验证缓存数据。
- [预取](./prefetching.md)：了解如何在 Next.js 中配置预取
