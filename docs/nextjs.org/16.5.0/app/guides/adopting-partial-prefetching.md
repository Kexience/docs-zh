---
source_url: https://nextjs.org/docs/app/guides/adopting-partial-prefetching
source_hash: sha256:2d98d58a9b02e8464b3512851d76cf94fbeace2a4f7246b140488b393efcb601
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 采用 Partial Prefetching

[Partial Prefetching](../glossary.md#partial-prefetching) 改变了 `<Link>` 为 Cache Components 路由下载的内容。启用 Partial Prefetching 后，`<Link>` 会预取该路由的 [App Shell](../glossary.md#app-shell)：它的静态内容以及不依赖 URL 的缓存内容。Next.js 为每个路由构建一个 App Shell，并对指向该路由的每个链接复用它，而不是像以前那样分别预取每个链接。

要预取 App Shell 之外的内容，链接可以通过 [`<Link prefetch={true}>`](../api-reference/components/link.md#prefetch) 选择启用[按链接预取](./optimizing-prefetching.md)。此时预取可以解析依赖 `params`、`searchParams` 或完整 URL 的缓存 URL 专属内容。

在此过程中，Next.js 会在开发环境中给出[即时导航](./instant-navigation.md)提示，指明需要修改的链接或路由。

> **Good to know:**
>
> Partial Prefetching 仅在启用 [`cacheComponents`](../api-reference/config/next-config-js/cacheComponents.md) 时生效。

## 使用采用技能（推荐）

[`next-partial-prefetching-adoption`](./ai-agents.md#next-partial-prefetching-adoption) 技能会借助编码代理完成这项采用工作。它会检查你的 `<Link prefetch={true}>` 调用，在有生产测试环境可用时，用 [`instant()` 测试](#verify-prefetched-ui-with-tests)捕获需要保留的预取 UI，然后启用该标志并检查每个路由是否出现本指南提到的提示。

安装该技能：

```bash title="Terminal"
npx skills add vercel/next.js --skill next-partial-prefetching-adoption
```

然后给代理以下提示词：

在本项目中使用 next-partial-prefetching-adoption 技能采用 Partial Prefetching。

## 或者手动采用

要手动采用已有应用：

1. [检查现有的完整预取](#migrate-existing-full-prefetches)，并为每个目标选择哪一部分应继续被预取。你可以使用 [`instant()` 测试](#verify-prefetched-ui-with-tests)来增加回归覆盖。
2. [启用 `partialPrefetching`](#enable-partial-prefetching)。对于较大的迁移，你可以保持全局标志关闭并[逐步采用](#adopting-incrementally)。[预取期间的动态数据](https://nextjs.org/docs/messages/instant-link-prefetch-partial)提示会指出每个仍在使用旧版完整预取的目标。
3. [把 URL 数据移到 Suspense 之后](#move-url-data-behind-suspense)，消除 [URL 数据位于 Suspense 之外](https://nextjs.org/docs/messages/instant-shell-url-data)提示。
4. 可选：在跳转后流式传入不能满足需求的路由上[预取 URL 数据](#prefetching-url-data)。

这两个提示都仅在开发环境出现，绝不会阻塞构建。它们会出现在开发浮层中，并附带修复卡片，链接到每个修复对应的文档页。如果某个路由还没准备好采用，可从其页面或布局导出 [`instant = false`](../api-reference/file-conventions/route-segment-config/instant.md)，让该路由退出即时导航校验，之后再回来处理。

## 启用 Partial Prefetching

> **Good to know:**
>
> 在已有应用中，启用 Partial Prefetching 之前请先检查 [`<Link prefetch={true}>`](#migrate-existing-full-prefetches)所交付的 UI。这些链接使用旧版完整预取，启用 Partial Prefetching 会改变它们的行为。

在 `next.config.ts` 中启用 [`partialPrefetching`](../api-reference/config/next-config-js/partialPrefetching.md)：

```ts highlight={5} title="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  cacheComponents: true,
  partialPrefetching: true,
}

export default nextConfig
```

启用该标志后，使用默认行为、`prefetch="auto"` 或 `prefetch={true}` 的链接会预取目标的 App Shell。使用 `prefetch={true}` 的链接还可以解析缓存的 URL 专属内容，但它不再包含旧版完整预取中的未缓存动态内容。新项目无需这项审计即可启用该标志，因为它们没有需要迁移的旧版完整预取。

> **Good to know:**
>
> 启用 `cacheComponents` 但未提供 `partialPrefetching` 值时，Next.js 会输出一条警告，要求你把它设为 `true` 或 `false`。仅在你按本指南推进期间需要保留原有预取行为时才设为 `false`。这两个特性将在下一个主版本中在所有场景下默认启用，相关选项也会被移除。

## `<Link>` 的变化

| `<Link>` 属性                       | 之前（Cache Components 默认行为）                              | 启用 Partial Prefetching 之后                                                                                                                              |
| ----------------------------------- | -------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `<Link href="/x">`                  | 预取缓存的页面渲染结果。                             | 预取 `/x` 共享的 App Shell。                                                                                                              |
| `<Link href="/x" prefetch>`         | 预取缓存的页面渲染结果**以及**任何动态内容。 | 预取 App Shell，并且当 `/x` 读取 URL 数据时，通过[按链接预取](./optimizing-prefetching.md)预取缓存的 URL 专属内容。 |
| `<Link href="/x" prefetch={false}>` | 为此链接禁用预取。                            | 不变。仍然禁用。                                                                                                                             |

App Shell 在指向某个路由的所有链接之间共享，与动态参数无关，因此渲染许多指向同一目标的 `<Link>` 不会成倍增加工作量。

## 迁移现有的完整预取

在 Partial Prefetching 之前，有效 `prefetch` 值为 `true` 的 `<Link>` 会预取完整的目标，包括未缓存的动态内容。这包括 `prefetch={true}`、裸 `prefetch` 属性，以及解析为 `true` 的包装或条件属性。默认值、`prefetch="auto"` 和 `prefetch={false}` 不使用旧版完整预取。

旧版完整预取可能包含超出导航所需的 UI。大多数情况下，目标顶部的主要内容应在导航前就可用，而次要内容或频繁变化的内容可以随后流式传入。

> **Good to know:**
>
> `cookies()` 和 `headers()` 不会把预取绑定到 URL。它们按会话变化，而不是按链接变化，因此 App Shell 仍然会携带会话内容。只有 `params` 和 `searchParams` 属于 [URL 数据](../glossary.md#url-data)，它们按链接变化，无法包含在共享的 App Shell 中。

### 用测试验证预取的 UI

要以编程方式验证迁移，[`instant()`](testing/playwright.md#testing-instant-navigations) 测试可以捕获应当继续从现有完整预取中可用的 UI。请测试确切的源链接，因为指向同一目标的不同链接可能使用不同的预取设置：

```ts highlight={7-16} title="e2e/product-navigation.test.ts"
import { expect, test } from '@playwright/test'
import { instant } from '@next/playwright'

test('preserves the prefetched product summary', async ({ page }) => {
  await page.goto('/products')

  await instant(page, async () => {
    const link = page.getByRole('link', { name: 'Baseball Cap' })
    await expect(link).toBeVisible()
    await link.click()
    await page.waitForURL((url) => url.pathname === '/products/baseball-cap')

    await expect(
      page.getByRole('heading', { name: 'Baseball Cap' })
    ).toBeVisible()
    await expect(page.getByTestId('product-summary')).toBeVisible()
  })
})
```

在禁用 `partialPrefetching` 的生产构建上运行这个基线测试，因为自动预取在 `next dev` 中不会运行。然后在采用目标之后重新运行同一个测试。如果测试失败，说明所选 UI 不再被预取。缓存那些应当继续可用的可复用数据或子树，然后保留通过的测试作为回归覆盖。

### 静态或缓存的内容

输出已经在 App Shell 中。移除现在多余的 `prefetch={true}`：

```tsx title="app/nav.tsx"
// Before
<Link href="/about" prefetch={true}>About</Link>
// After
<Link href="/about">About</Link>
```

### 未缓存的内容

用 `use cache` 缓存它，使其被包含进 App Shell，然后从链接中移除 `prefetch={true}`：

**TypeScript**

```tsx title="app/products/page.tsx" 
// Before
export default async function Page() {
  const res = await fetch('https://api.example.com/products')
  return <ProductList products={await res.json()} />
}
```

```tsx title="app/products/page.tsx" 
// After - cached, so the App Shell carries it
async function getProducts() {
  'use cache'
  const res = await fetch('https://api.example.com/products')
  return res.json()
}

export default async function Page() {
  return <ProductList products={await getProducts()} />
}
```

**JavaScript**

```jsx title="app/products/page.js" 
// Before
export default async function Page() {
  const res = await fetch('https://api.example.com/products')
  return <ProductList products={await res.json()} />
}
```

```jsx title="app/products/page.js" 
// After - cached, so the App Shell carries it
async function getProducts() {
  'use cache'
  const res = await fetch('https://api.example.com/products')
  return res.json()
}

export default async function Page() {
  return <ProductList products={await getProducts()} />
}
```

> **Good to know:**
>
> App Shell 会携带 [`stale`](../api-reference/functions/cacheLife.md#stale) 时间至少为 5 分钟的缓存内容，这对上面使用的 `default` 配置以及除 `seconds` 之外的每个预设都成立。生命周期更短的内容会在导航后流式传入。请参阅[预渲染行为](../api-reference/functions/cacheLife.md#prerendering-behavior)。

### 会话内容

位于 [`cookies()`](../api-reference/functions/cookies.md) 或 [`headers()`](../api-reference/functions/headers.md) 之后的内容按会话变化，而不是按链接变化，并且[会话数据在 App Shell 中解析](./optimizing-prefetching.md#include-session-data-in-the-shell)，因此缓存的会话内容仍会被包含。在缓存函数之外读取会话值并传入，然后从链接中移除 `prefetch={true}`：

**TypeScript**

```tsx title="app/dashboard/page.tsx" 
// Before
import { Suspense } from 'react'
import { cookies } from 'next/headers'

async function TeamTopics() {
  const team = (await cookies()).get('team')?.value
  const topics = await db.topics.forTeam(team)
  return <TopicList topics={topics} />
}

export default function Page() {
  return (
    <Suspense fallback={<Skeleton />}>
      <TeamTopics />
    </Suspense>
  )
}
```

```tsx title="app/dashboard/page.tsx" 
// After - the lookup is cached behind the session value
import { Suspense } from 'react'
import { cookies } from 'next/headers'

async function getTopics(team: string | undefined) {
  'use cache'
  return db.topics.forTeam(team)
}

async function TeamTopics() {
  const team = (await cookies()).get('team')?.value
  return <TopicList topics={await getTopics(team)} />
}

export default function Page() {
  return (
    <Suspense fallback={<Skeleton />}>
      <TeamTopics />
    </Suspense>
  )
}
```

**JavaScript**

```jsx title="app/dashboard/page.js" 
// Before
import { Suspense } from 'react'
import { cookies } from 'next/headers'

async function TeamTopics() {
  const team = (await cookies()).get('team')?.value
  const topics = await db.topics.forTeam(team)
  return <TopicList topics={topics} />
}

export default function Page() {
  return (
    <Suspense fallback={<Skeleton />}>
      <TeamTopics />
    </Suspense>
  )
}
```

```jsx title="app/dashboard/page.js" 
// After - the lookup is cached behind the session value
import { Suspense } from 'react'
import { cookies } from 'next/headers'

async function getTopics(team) {
  'use cache'
  return db.topics.forTeam(team)
}

async function TeamTopics() {
  const team = (await cookies()).get('team')?.value
  return <TopicList topics={await getTopics(team)} />
}

export default function Page() {
  return (
    <Suspense fallback={<Skeleton />}>
      <TeamTopics />
    </Suspense>
  )
}
```

### URL 数据

[URL 数据](../glossary.md#url-data)（`params`、`searchParams`）按链接变化，因此依赖它的内容无法包含在共享的 App Shell 中，而会在导航后从其 `<Suspense>` 边界之后流式传入。这些链接保留 `prefetch={true}`，而[预取 URL 数据](#prefetching-url-data)介绍了如何在点击前预取内容。

### 实时内容

对实时内容的预取到点击时已经过期，因此没有需要保留的内容。移除 `prefetch={true}`，让内容从其 `<Suspense>` 边界之后流式传入。

| 目标                                                                       | 建议                                                            |
| --------------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| [完全静态，或内容已被缓存](#static-or-cached-content)              | 移除现在多余的 `prefetch={true}`。                               |
| [交付了你希望在点击前保留的未缓存内容](#uncached-content)  | 用 `use cache` 缓存它，然后移除 `prefetch={true}`。                 |
| [交付了依赖 `cookies()` 或 `headers()` 的内容](#session-content)  | 在会话值之后缓存该查询，然后移除 `prefetch={true}`。 |
| [读取 URL 数据，或有依赖它的缓存内容](#url-data)             | 保留 `prefetch={true}`，以便在点击前解析内容。         |
| [交付了必须每次请求都保持最新的实时内容](#real-time-content) | 移除 `prefetch={true}`，让内容流式传入。                   |

## 逐步采用

采用不必一次完成。[`prefetch = 'partial'`](../api-reference/file-conventions/route-segment-config/prefetch.md) 会改变指向某个路由的链接的预取方式，因此在全局标志仍关闭的情况下，你可以逐个采用并部署每个目标。

在某个目标选择启用 Partial Prefetching 之前，`prefetch={true}` 执行的是旧版完整预取。在开发环境中通过这些链接之一导航时，会出现[预取期间的动态数据](https://nextjs.org/docs/messages/instant-link-prefetch-partial)提示，指出该目标并给出修复方式：

升级：[选择启用 Partial Prefetching](https://nextjs.org/docs/messages/instant-link-prefetch-partial#opt-into-partial-prefetching)

```
// page.tsx or layout.tsx
export const prefetch = 'partial'
```

禁用：[使用默认预取](https://nextjs.org/docs/messages/instant-link-prefetch-partial#use-the-default-prefetch)

```
<Link href="/dashboard">
  Dashboard
</Link>
```

每张卡片都可点击，会打开一个包含模式、代码示例和取舍说明的页面。

1. 从一个目标开始。保留预期的预取 UI，并用[上述模式](#migrate-existing-full-prefetches)更新它的 `prefetch={true}` 链接。然后在其页面或布局中添加 `export const prefetch = 'partial'`，这会清除指向该路由的每个链接的提示：

   **TypeScript**

   ```tsx title="app/dashboard/page.tsx" 
   // Before
   export default function Page() {
     return <Dashboard />
   }
   ```

   ```tsx title="app/dashboard/page.tsx" 
   // After - adopted without the global flag
   export const prefetch = 'partial'

   export default function Page() {
     return <Dashboard />
   }
   ```

   **JavaScript**

   ```jsx title="app/dashboard/page.js" 
   // Before
   export default function Page() {
     return <Dashboard />
   }
   ```

   ```jsx title="app/dashboard/page.js" 
   // After - adopted without the global flag
   export const prefetch = 'partial'

   export default function Page() {
     return <Dashboard />
   }
   ```

   > **Good to know:**
   >
   > 如果该页面或布局已经调用了 [`prefetch()`](../api-reference/functions/prefetch.md)，请以其他名称导入它，例如 `import { prefetch as prefetchStage } from 'next/cache'`，以免与 `prefetch` 导出冲突。

2. 部署该改动。指向已采用目标的链接会加载 App Shell，而提示会继续为尚未处理的目标出现。

3. 重复此过程，直到作用域内的每个目标都被采用，然后[启用该标志](#enable-partial-prefetching)。

   > **Good to know:**
   >
   > 启用该标志还会开始[为未列出的参数升级 App Shell](./incremental-static-regeneration-cache-components.md)，而按路由的导出不会做这件事。在带有 `generateStaticParams` 的路由上，首次访问它未返回的每个 URL 会触发一次后台渲染和一次 ISR 缓存写入。

现在，按路由的 `prefetch = 'partial'` 导出已经多余。用 [`remove-partial-prefetch`](upgrading/codemods.md#remove-partial-prefetch) codemod 一次性移除它们，该 codemod 会从每个 `page` 和 `layout` 中删除 `export const prefetch = 'partial'`：

```bash title="Terminal"
npx @next/codemod@canary remove-partial-prefetch ./app
```

> **Good to know:**
>
> 在 `src/` 项目中传入 `./src/app`。路径错误时会报告 `0 ok` 而不是失败，因此请检查文件计数。

该 codemod 只移除 `'partial'` 值，保留 `prefetch = 'force-disabled'` 等其他值不变。

## 把 URL 数据移到 Suspense 之后

启用该标志后，Next.js 会在你于开发环境中导航时校验每个 App Shell。App Shell 在指向某个路由的所有链接之间共享，因此不能包含属于单个 URL 的数据。在 [`<Suspense>`](https://react.dev/reference/react/Suspense) 边界之外读取 [`params`](../api-reference/file-conventions/page.md#params-optional) 或 [`searchParams`](../api-reference/file-conventions/page.md#searchparams-optional) 会把外壳绑定到链接的 URL，并给出 [URL 数据位于 Suspense 之外](https://nextjs.org/docs/messages/instant-shell-url-data)提示，指出该路由并给出修复方式：

流式渲染：[包裹在 Suspense 中或移入 Suspense 内](https://nextjs.org/docs/messages/instant-shell-url-data#wrap-in-or-move-into-suspense)

```
<Suspense fallback={…}>
  <Details params={params} />
</Suspense>
```

阻塞：[允许阻塞路由](https://nextjs.org/docs/messages/instant-shell-url-data#allow-blocking-route)

```
// page.tsx or layout.tsx
export const instant = false
```

该提示绝不会阻塞构建，因此这一步可以在启用标志之后的任何时间进行。在 `next dev` 中加载每个路由来检查它。

修复方法是把路由中与 URL 无关的部分留在边界之外，并把 `params` 或 `searchParams` 的读取移入一个用 `<Suspense>` 包裹的子组件：

**TypeScript**

```tsx title="app/products/[slug]/page.tsx" 
// Before - awaiting params at the top ties the App Shell to one URL
export default async function Page({ params }: PageProps<'/products/[slug]'>) {
  const { slug } = await params
  const product = await getProduct(slug)
  return (
    <ProductLayout>
      <Details product={product} />
    </ProductLayout>
  )
}
```

```tsx title="app/products/[slug]/page.tsx" 
// After - pass the promise down without awaiting it
import { Suspense } from 'react'
import { ProductDetails } from './product-details'

export default function Page({ params }: PageProps<'/products/[slug]'>) {
  return (
    <ProductLayout>
      <Suspense fallback={<DetailsSkeleton />}>
        <ProductDetails params={params} />
      </Suspense>
    </ProductLayout>
  )
}
```

**JavaScript**

```jsx title="app/products/[slug]/page.js" 
// Before - awaiting params at the top ties the App Shell to one URL
export default async function Page({ params }) {
  const { slug } = await params
  const product = await getProduct(slug)
  return (
    <ProductLayout>
      <Details product={product} />
    </ProductLayout>
  )
}
```

```jsx title="app/products/[slug]/page.js" 
// After - pass the promise down without awaiting it
import { Suspense } from 'react'
import { ProductDetails } from './product-details'

export default function Page({ params }) {
  return (
    <ProductLayout>
      <Suspense fallback={<DetailsSkeleton />}>
        <ProductDetails params={params} />
      </Suspense>
    </ProductLayout>
  )
}
```

子组件在边界内部 await 该 promise：

**TypeScript**

```tsx title="app/products/[slug]/product-details.tsx" 
export async function ProductDetails({
  params,
}: Pick<PageProps<'/products/[slug]'>, 'params'>) {
  const { slug } = await params
  const product = await getProduct(slug)
  return <Details product={product} />
}
```

**JavaScript**

```jsx title="app/products/[slug]/product-details.js" 
export async function ProductDetails({ params }) {
  const { slug } = await params
  const product = await getProduct(slug)
  return <Details product={product} />
}
```

边界之外的一切都留在共享的 App Shell 中，只有 URL 专属区域会随每次导航渲染。再次加载或导航到该路由，确认提示已消失且页面仍能渲染有意义的 UI。

> **Good to know:**
>
> 在 [`generateMetadata`](../api-reference/functions/generate-metadata.md) 内部读取 `params` 或 `searchParams` 时，会显示为 [`generateMetadata()` 中的 URL 数据](https://nextjs.org/docs/messages/blocking-prerender-metadata-runtime)提示。

## 预取 URL 数据

依赖 [URL 数据](../glossary.md#url-data)（`params`、`searchParams`）的内容无法包含在共享的 App Shell 中，因此会在导航后流式传入。[按链接预取](./optimizing-prefetching.md)会为带 `prefetch={true}` 的链接在点击前解析这些内容，代价是每个可预取的链接都需要一次服务端调用。为了让内容在预取时可以解析，请用 [`use cache`](../api-reference/directives/use-cache.md)把它缓存在读取之后。例如，对于一个读取 `searchParams` 的搜索页面：

**TypeScript**

```tsx title="app/search/page.tsx" 
// Before - the results stream in after navigation
import { Suspense } from 'react'

async function getResults(query: string) {
  const res = await fetch(`https://api.example.com/search?q=${query}`)
  return res.json()
}

async function Results({
  searchParams,
}: Pick<PageProps<'/search'>, 'searchParams'>) {
  const { q } = await searchParams
  return <ResultList results={await getResults(q)} />
}

export default function Page({ searchParams }: PageProps<'/search'>) {
  return (
    <Suspense fallback={<Skeleton />}>
      <Results searchParams={searchParams} />
    </Suspense>
  )
}
```

```tsx title="app/search/page.tsx" 
// After - the results are cached and prefetched behind the resolved searchParams
import { Suspense } from 'react'

async function getResults(query: string) {
  'use cache'
  const res = await fetch(`https://api.example.com/search?q=${query}`)
  return res.json()
}

async function Results({
  searchParams,
}: Pick<PageProps<'/search'>, 'searchParams'>) {
  const { q } = await searchParams
  return <ResultList results={await getResults(q)} />
}

export default function Page({ searchParams }: PageProps<'/search'>) {
  return (
    <Suspense fallback={<Skeleton />}>
      <Results searchParams={searchParams} />
    </Suspense>
  )
}
```

**JavaScript**

```jsx title="app/search/page.js" 
// Before - the results stream in after navigation
import { Suspense } from 'react'

async function getResults(query) {
  const res = await fetch(`https://api.example.com/search?q=${query}`)
  return res.json()
}

async function Results({ searchParams }) {
  const { q } = await searchParams
  return <ResultList results={await getResults(q)} />
}

export default function Page({ searchParams }) {
  return (
    <Suspense fallback={<Skeleton />}>
      <Results searchParams={searchParams} />
    </Suspense>
  )
}
```

```jsx title="app/search/page.js" 
// After - the results are cached and prefetched behind the resolved searchParams
import { Suspense } from 'react'

async function getResults(query) {
  'use cache'
  const res = await fetch(`https://api.example.com/search?q=${query}`)
  return res.json()
}

async function Results({ searchParams }) {
  const { q } = await searchParams
  return <ResultList results={await getResults(q)} />
}

export default function Page({ searchParams }) {
  return (
    <Suspense fallback={<Skeleton />}>
      <Results searchParams={searchParams} />
    </Suspense>
  )
}
```

[优化预取指南](./optimizing-prefetching.md)介绍了这种代价何时划算，以及运行时读取背后的缓存模式。

## 后续步骤

进一步了解预取与即时导航。

- [即时导航](./instant-navigation.md)：了解如何组织应用以预取和预渲染更多内容，从而实现即时的页面加载和客户端导航。
- [优化预取](./optimizing-prefetching.md)：解析按链接的 URL 数据、把会话数据包含进 App Shell，或把开销大的工作推迟到后续导航阶段。
- [partialPrefetching](../api-reference/config/next-config-js/partialPrefetching.md)：配置默认的链接预取行为，只获取每个路由的静态部分。
- [prefetch 配置](../api-reference/file-conventions/route-segment-config/prefetch.md)：配置路由段在客户端导航期间如何被预取。
