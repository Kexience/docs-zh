---
source_url: https://nextjs.org/docs/app/guides/optimizing-prefetching
source_hash: sha256:6e1c0a71448e4a9c0151e268078c539db7d3897d6d945f39dc505e0b206ecb37
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 优化预取

预取会在用户导航到某个路由之前就下载该路由的 JavaScript、CSS 和 RSC 载荷，因此路由器可以在渲染下一个路由时无需等待一次往返。[预取指南](./prefetching.md)介绍了 App Router 默认预取的内容。

配合 [Cache Components](../getting-started/caching.md) 和[部分预取](../api-reference/config/next-config-js/partialPrefetching.md)，Next.js 会在客户端导航之前和期间分阶段加载服务器渲染的输出。这些阶段就是路由的[导航阶段](../glossary.md#navigation-stages)：

1. 默认的 [`<Link>`](../api-reference/components/link.md) 会加载路由的 [**App Shell**](../glossary.md#app-shell)。它承载路由的静态输出；对于读取 [`cookies()`](../api-reference/functions/cookies.md) 或 [`headers()`](../api-reference/functions/headers.md) 的路由，还承载其会话专属的 UI。指向同一路由的链接共享该 App Shell。
2. [`<Link prefetch={true}>`](../api-reference/components/link.md#prefetch) 或 [`router.prefetch(href, { kind: 'full' })`](../api-reference/functions/use-router.md) 还会加载依赖该链接 [URL 数据](../glossary.md#url-data)的静态或缓存内容，例如共享的 shell 无法包含的 [`searchParams`](../api-reference/file-conventions/page.md#searchparams-optional) 和 [`params`](../api-reference/file-conventions/page.md#params-optional)。
3. 当用户跟随该链接时，导航会渲染路由的其余部分。

使用 [`prefetch()`](../api-reference/functions/prefetch.md) 和 [`navigation()`](../api-reference/functions/navigation.md) 可以把开销较大的工作推到更晚的阶段。如果要在整个路由范围内要求某个阶段保持静态，请参阅[保持页面静态](./keeping-pages-static.md)。

## 使用优化器 skill（推荐）

[`next-partial-prefetching-optimizer`](./ai-agents.md#next-partial-prefetching-optimizer) skill 会结合编码代理来应用本指南。它定义在 [`instant()` 测试](testing/playwright.md#testing-instant-navigations)中针对所选链接应当就绪的 UI，证明当前行为，并让测试最终通过。

安装该 skill：

```bash title="Terminal"
npx skills add vercel/next.js --skill next-partial-prefetching-optimizer
```

然后告诉代理源页面、目标页面以及应当立即可用的 UI：

让从 / 导航到 /search?q=react 时搜索结果立即可见。使用 next-partial-prefetching-optimizer Skill。

在应用这些优化之前，先启用 [Cache Components](../getting-started/caching.md) 和 [`partialPrefetching`](../api-reference/config/next-config-js/partialPrefetching.md)：

```ts highlight={4,5} title="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  cacheComponents: true,
  partialPrefetching: true,
}

export default nextConfig
```

如果路由尚未按即时导航的要求组织好结构，请从[即时导航指南](./instant-navigation.md)开始，验证其缓存结构。

## 在预取时解析 URL 数据

设置 `<Link prefetch={true}>`，可以在导航之前解析该链接的 URL 数据。目标路由必须使用[部分预取](../api-reference/config/next-config-js/partialPrefetching.md)，可通过 `partialPrefetching` 全局启用，或用 [`prefetch = 'partial'`](../api-reference/file-conventions/route-segment-config/prefetch.md#partial) 按段启用。

对于自定义链接，调用 `router.prefetch(href, { kind: 'full' })` 可以请求相同的按链接阶段。不带 `kind` 选项调用 `router.prefetch(href)` 只会请求 App Shell。

位于 `/` 的用户会看到指向 `/search?q=react` 和 `/search?q=next` 的链接，每个链接都通过 `prefetch={true}` 选择了按链接预取：

```tsx title="app/page.tsx"
import Link from 'next/link'

export default function Home() {
  return (
    <nav>
      <Link href="/search?q=react" prefetch={true}>
        React
      </Link>
      <Link href="/search?q=next" prefetch={true}>
        Next.js
      </Link>
    </nav>
  )
}
```

`'auto'` 等同于省略 `prefetch` 或传入 `undefined`。在条件表达式中，对应当保留默认 App Shell 预取的链接返回 `'auto'`：

```tsx title="app/page.tsx"
<Link href={href} prefetch={isFeatured ? true : 'auto'} />
```

只有在你想为某个链接禁用预取时，才使用 `prefetch={false}`。

`/search` 页面会渲染一个静态标题和一个基于查询的 `<Results>` 列表。`search()` 函数按查询缓存结果，因此后续请求可以复用它。

```tsx title="app/search/page.tsx"
import { Suspense } from 'react'

export default function SearchPage({ searchParams }: PageProps<'/search'>) {
  return (
    <>
      <h1>Search</h1>
      <Suspense fallback={<ResultsSkeleton />}>
        <Results searchParams={searchParams} />
      </Suspense>
    </>
  )
}

async function Results({
  searchParams,
}: {
  searchParams: PageProps<'/search'>['searchParams']
}) {
  const { q } = await searchParams
  return <ResultList items={await search(q)} />
}

async function search(q: string) {
  'use cache'
  return db.search(q)
}
```

如果不使用 `prefetch={true}`，App Shell 会渲染 `<h1>` 并显示 `<Results>` 的兜底内容。查询在点击之后才解析，并以流式方式送达结果。

如果链接上带有 `prefetch={true}`，路由器会请求按链接的预取，在点击之前就解析出 `<Results>`。`q` 的值来自链接的 URL，而该值在预取时是已知的，缓存的 `search(q)` 调用则提供了结果。当用户点击时，结果立即渲染，不会显示兜底内容。

Next.js 会把静态和缓存内容纳入预取，直到遇到未缓存的读取为止。之后它会纳入外层 `<Suspense>` 边界的兜底内容。该边界已通过[为即时导航组织路由结构](./instant-navigation.md)准备好。

生成按链接预取的代价是**每个可预取链接一次服务器调用**，因此它需要按链接选择启用。在内容全部可静态渲染的页面上，Next.js 会改为从静态缓存提供预取结果。访问非静态数据的页面会针对每次预取生成，除非该访问被[推迟到导航时](#keep-the-prefetch-static)。

> **Good to know：**
>
> 冷缓存（首次访问，或缓存过期之后）意味着服务器仍需计算缓存结果。用户可能会在第一次导航时看到加载中的转圈指示器。只要缓存是热的，后续导航都是即时的。

与 `searchParams` 一样，`params` 也需要一个 `<Suspense>` 边界，即使其值已由 [`generateStaticParams`](../api-reference/functions/generate-static-params.md) 预定义。静态已知的参数仍然属于某一个 URL。带 `prefetch={true}` 的按链接预取会解析 `generateStaticParams` 未覆盖的那些值。

## 在 shell 中包含会话数据

`prefetch={true}` 解析的是 URL 数据。会话数据则单独处理。读取 `cookies()` 或 `headers()` 的路由（包括通过 `"use cache: private"` 读取），其 App Shell 会包含会话数据，在客户端按会话缓存，并在导航时就绪，无需按链接预取。

基于会话数据的查询需要缓存生命周期，就像前面 `search(q)` 对 URL 所做的那样。以一个仪表盘导航为例，它读取 cookie，然后据此查找内容：

```tsx title="app/dashboard/layout.tsx"
import { Suspense } from 'react'

export default function DashboardLayout({
  children,
}: LayoutProps<'/dashboard'>) {
  return (
    <div>
      <Suspense fallback={<nav>Loading...</nav>}>
        <UserNav />
      </Suspense>
      <main>{children}</main>
    </div>
  )
}
```

App Shell 的渲染可以读取会话数据。但 `"use cache"` 不能在缓存函数内部调用 `cookies()`，因此可以使用以下模式之一：

- 当查询结果在多个会话之间共享时，采用**提取并传入**。
- 当它只与单个会话绑定时，采用 **`"use cache: private"`**。

### 提取并传入

在缓存函数之外读取 cookie，并把值作为参数传入。`cookies()` 调用留在缓存作用域之外，参数跨越边界，缓存函数因此具有确定性的签名。缓存条目以该参数为键，共享该值的会话也共享该条目。

```tsx title="app/dashboard/user-nav.tsx"
import { cookies } from 'next/headers'

async function UserNav() {
  const team = (await cookies()).get('team')?.value
  const topics = await getTopics(team)
  return (
    <nav>
      {topics.map((topic) => (
        <a key={topic.id} href={topic.href}>
          {topic.label}
        </a>
      ))}
    </nav>
  )
}

async function getTopics(team: string | undefined) {
  'use cache'
  return db.topics.forTeam(team)
}
```

在直接访问时，`<UserNav>` 会显示兜底内容，直到查询解析完成。在导航时，App Shell 已经解析完毕，因为 team cookie 是 shell 可以读取的会话数据。由于同一团队的会话共享缓存条目，对底层数据的访问量随团队数量增长，而不是随会话数量增长。

任何没有缓存指令的内容仍会在导航之后以流式方式送达。shell 只承载导航之前能够准备好的内容，而不是整个页面。它只能推进到缓存结构所允许的程度。

### `"use cache: private"`

当查询只与单个会话绑定时，使用 [`"use cache: private"`](../api-reference/directives/use-cache-private.md)。它为直接读取 cookies、headers 或其他运行时数据的函数赋予缓存生命周期。结果仅缓存在浏览器中，作用域限于该会话。

```tsx title="app/dashboard/user-nav.tsx"
import { cookies } from 'next/headers'

async function UserNav() {
  const user = await getUser()
  return <nav>{user.name}</nav>
}

async function getUser() {
  'use cache: private'
  const session = (await cookies()).get('session')?.value
  return db.users.findBySession(session)
}
```

这里 `cookies()` 位于缓存函数内部，这只在 `"use cache: private"` 下才可行。当运行时数据无法在调用处提取时，使用同样的模式。例如，认证辅助函数可能需要比较 `Date.now()` 与 token 的过期时间，或者会话辅助函数可能在自己的代码中读取 cookie。

作用域内的所有内容共享相同的生命周期。请把 `"use cache: private"` 尽可能放在靠近运行时数据访问的位置。

## 把工作推迟到更晚的阶段

App Shell 由指向某个路由的各个链接共享。按链接预取会针对可见的 `<Link prefetch={true}>` 或手动的 `router.prefetch(href, { kind: 'full' })` 调用执行，而导航在用户点击时才运行。开销较大的工作如果只用于用户永远不会跟随的链接，可能并不值得生成。

未缓存的工作本来就不会进入预取。对于可缓存的工作，`next/cache` 导出的函数可以把每个调用之下的代码推迟执行：

- [`prefetch()`](../api-reference/functions/prefetch.md) 把代码推迟到按链接预取或导航时。
- [`navigation()`](../api-reference/functions/navigation.md) 把代码推迟到导航时。

在下图中，灰色虚线轮廓标记 Suspense 兜底内容，蓝色标记推迟的工作在渲染之后的状态：

![Shell、Prefetch 和 Navigation 三个阶段，条形图显示 prefetch() 之下的工作在按链接预取时开始渲染，navigation() 之下的工作仅在导航期间渲染，而更早的阶段显示 Suspense 兜底内容](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/navigation-stage-visual.png)

这两个函数仅在运行时渲染期间生效，因此不会改变完全静态的路由。每次调用都会推迟 await 它的那个组件及其后代。更早的阶段会渲染最近的 [`<Suspense>`](https://react.dev/reference/react/Suspense) 兜底内容，当推迟的子树所在阶段运行时，该子树会替换掉兜底内容。与 [`connection()`](../api-reference/functions/connection.md) 不同，这两个函数都不会把该子树排除在静态预渲染之外。参见 [`navigation()` 与 `connection()` 的区别](../api-reference/functions/navigation.md#how-navigation-differs-from-connection)。

### 将开销较大的会话数据排除在 App Shell 之外

再看一下仪表盘。以会话为键的排名开销较大，而每个指向仪表盘的默认 `<Link>` 都会为 shell 生成它。把 `prefetch()` await 放在排名之上，这样只有 `<Link prefetch={true}>` 才会在点击之前解析它：

```tsx highlight={6} title="app/dashboard/recommendations.tsx"
import { cookies } from 'next/headers'
import { prefetch } from 'next/cache'

async function Recommendations() {
  const session = (await cookies()).get('session')?.value
  await prefetch()
  const items = await rank(session)
  return <List items={items} />
}

async function rank(session?: string) {
  'use cache: private'
  return db.recommendations.rank({ session })
}
```

会话在 `prefetch()` 之上读取，因此它仍会在 shell 中解析。App Shell 不会生成排名。默认的 `<Link>` 包含 `<Suspense>` 兜底内容，排名会在导航期间替换它。`<Link prefetch={true}>` 会在点击之前解析排名。两种情况下 `rank` 都保留其缓存生命周期。

这两个函数都不能在缓存作用域内部被 await，因此指令要加在它下面调用的函数上，就像这里的 `rank` 一样。

### 等到导航时再加载

想象一个收件箱，其中每个可见的会话线程都使用 `<Link prefetch={true}>`。预取应当包含线程主题，但在用户打开之前就获取每条消息正文会造成浪费。

把最新消息渲染在它自己的 `<Suspense>` 边界中，并在加载之前 await `navigation()`：

```tsx highlight={19} title="app/inbox/[threadId]/thread.tsx"
import { Suspense } from 'react'
import { navigation } from 'next/cache'
import { getLatestMessage, getThreadSummary } from '@/lib/mail'

export async function Thread({ threadId }: { threadId: string }) {
  const thread = await getThreadSummary(threadId)

  return (
    <article>
      <h1>{thread.subject}</h1>
      <Suspense fallback={<p>Loading message...</p>}>
        <LatestMessage threadId={threadId} />
      </Suspense>
    </article>
  )
}

async function LatestMessage({ threadId }: { threadId: string }) {
  await navigation()
  const message = await getLatestMessage(threadId)
  return <p>{message.body}</p>
}
```

两个查询都保持缓存：

```ts title="lib/mail.ts"
import { db } from '@/lib/db'

export async function getThreadSummary(threadId: string) {
  'use cache'
  return db.thread.findUniqueOrThrow({
    select: { subject: true },
    where: { id: threadId },
  })
}

export async function getLatestMessage(threadId: string) {
  'use cache'
  return db.message.findFirstOrThrow({
    orderBy: { sentAt: 'desc' },
    select: { body: true },
    where: { threadId },
  })
}
```

按链接预取包含缓存的主题和消息的兜底内容。缓存的消息正文会在用户打开该线程时加载，之后在后续访问中仍然可用。

如果还想为用户即将打开的线程加载消息正文，可以在悬停时用 `prefetch={active ? 'navigation' : true}` 升级该链接，遵循[悬停触发预取](./prefetching.md#hover-triggered-prefetch)模式。当该线程依赖请求数据（例如未被预渲染的线程 ID）时，每次升级预取都是针对一个用户和一个链接的服务器渲染。参见[为可能的导航预取被推迟的内容](../api-reference/functions/navigation.md#prefetching-deferred-content-for-a-likely-navigation)。

让该子树保持未缓存也能把它排除在预取之外，但它在导航时也会失去缓存生命周期。对于 `use cache` 内容，[`stale`](../api-reference/functions/cacheLife.md#stale) 时间为五分钟或更长可以让客户端路由器在首次导航之后复用它。低于该值，每次导航都会重新获取。

### 让预取保持静态

当对 `cookies()`、`headers()`、`params` 和 `searchParams` 的每次读取都位于 `navigation()` 之下时，运行时预取产生的输出会与构建时相同。因此 Next.js 可以从静态输出提供预取结果。CDN 可以缓存该输出，于是指向该路由的链接不需要任何服务器计算。

仪表盘无法采用这种形态，因为 `<UserNav>` 在 shell 中读取 team cookie。而带有静态头部的信息流则可以：

```tsx highlight={17} title="app/feed/page.tsx"
import { Suspense } from 'react'
import { cookies } from 'next/headers'
import { navigation } from 'next/cache'

export default function Page() {
  return (
    <>
      <FeedHeader /> {/* static, and so is the whole prefetch */}
      <Suspense fallback={<p>Loading stories...</p>}>
        <Stories />
      </Suspense>
    </>
  )
}

async function Stories() {
  await navigation()
  const topic = (await cookies()).get('topic')?.value ?? 'all'
  return <StoryList items={await getStories(topic)} />
}
```

在 `navigation()` 之下读取 cookie 不会让按链接预取变成按请求渲染，因为该读取在预取期间本来也不会解析。`prefetch()` 和 App Shell 也是同样的道理。当对 `cookies()` 和 `headers()` 的每次读取都位于 `prefetch()` 之下时，shell 就从静态输出提供。读取 `params` 或 `searchParams` 并不要求运行时 shell。URL 数据被排除在共享 shell 之外，但它可能使按链接预取在运行时渲染，除非它位于 `navigation()` 之下。

每次调用推迟一个子树。如果要在整个路由范围内要求静态输出（以免后续改动重新引入请求时渲染），可以设置 [`ensureStatic`](../api-reference/file-conventions/route-segment-config/ensureStatic.md)。[保持页面静态](./keeping-pages-static.md)指南逐层介绍了每种做法。

## 测试预取和推迟的内容

使用 [`instant()`](testing/playwright.md#testing-instant-navigations) 检查目标页面的预取 UI。Playwright 指南涵盖了安装、测试配置以及导航方面的注意事项。

在[采用部分预取](./adopting-partial-prefetching.md#verify-prefetched-ui-with-tests)时，请在启用该功能之前运行此测试，并在启用之后重新运行相同的断言。这样可以在实现迁移到 App Shell 或按链接预取的同时，保留原先从完整预取中选定的 UI。

在回调内部，点击链接、等待目标 URL，并断言哪些内容可用。在回调释放导航之后，断言被推迟的内容最终会渲染：

```ts highlight={8-15,18} title="e2e/product-navigation.test.ts"
import { expect, test } from '@playwright/test'
import { instant } from '@next/playwright'

test('prefetches the product summary but not reviews', async ({ page }) => {
  await page.goto('/products')

  await instant(page, async () => {
    await page.click('a[href="/products/baseball-cap"]')
    await page.waitForURL((url) => url.pathname === '/products/baseball-cap')

    await expect(
      page.getByRole('heading', { name: 'Baseball Cap' })
    ).toBeVisible()
    await expect(page.getByTestId('product-summary')).toBeVisible()
    await expect(page.getByTestId('reviews')).toHaveCount(0)
  })

  await expect(page.getByTestId('reviews')).toBeVisible()
})
```

当 `instant()` 回调运行期间，动态内容会暂停。在本例中，产品摘要是预取 UI 的一部分，而评论要等到导航时才加载。最后的断言确认在暂停释放之后评论会渲染。

在开发环境中，位于 `<Suspense>` 之外的 `prefetch()` 或 `navigation()` 调用会显示一个 [Instant Insight](https://nextjs.org/docs/messages/instant-navigation-stage)。完全预渲染的路由不受影响，但该提示指出：如果该路由之后需要运行时渲染，这些调用将在没有兜底内容的情况下推迟内容。[`generateMetadata()`](https://nextjs.org/docs/messages/instant-navigation-stage-metadata) 和 [`generateViewport()`](https://nextjs.org/docs/messages/instant-navigation-stage-viewport) 中的调用有各自的提示。

## 权衡

在以下路由上使用 `prefetch={true}`：

- 组件树的一部分依赖 URL 数据：完整 URL、`searchParams`，或未被 [`generateStaticParams`](../api-reference/functions/generate-static-params.md) 解析的 `params`
- 该部分组件树具有已知的缓存生命周期（可以用 `"use cache"` 或 `"use cache: private"` 表达）
- 流量足以抵偿按链接的服务器调用开销

预取缓存数据不会改变其新鲜度行为。如果修改操作可能更新数据，请[为缓存结果打标签并使其失效](../getting-started/revalidating.md)。

如果预取无法产生比 App Shell 更好的 UI，就跳过它。每个可见的 `<Link prefetch={true}>` 都可能唤醒服务器，而只有当点击之前有更多页面内容准备就绪时，这笔开销才划算：

- 该路由对 URL 数据的依赖很少或没有。App Shell 已经让导航变得即时。
- 依赖的内容必须在每次请求时都是最新的。预渲染会停在同一个 `<Suspense>` 兜底内容处，因此用户两种方式看到的 UI 相同。
- 该路由很少被导航到。你按可见链接付费，与点击率无关。

按链接预取是尽力而为的。它只对那些在点击之前完成预取的导航有帮助。在慢速连接下、在有很多链接的信息流中，或在直接访问时，用户导航时它可能尚未就绪，此时导航会回退到 App Shell。

当指向某个路由的许多链接同时可见时（例如卡片网格），每个 `<Link prefetch={true}>` 都会在进入视口时预取该链接的内容，因此该网格会为每张卡片发起一次这样的服务器请求。应改为基于意图进行预取。[悬停触发预取](./prefetching.md#hover-triggered-prefetch)只获取用户可能点击的链接。默认的 `<Link>`（不带 `prefetch={true}`）只加载 App Shell，因此不承担这笔开销。

|         | App Shell                                                                                 | 带 `prefetch={true}` 的按链接预取                                                                          | 导航                                           |
| ------- | ----------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- | ---------------------------------------------------- |
| 范围    | 每个路由一个                                                                              | 每个可见的 `<Link prefetch={true}>` 一个                                                          | 每次点击一个                                         |
| 内容    | 路由的渲染输出，减去按链接的数据以及 `prefetch()` 或 `navigation()` 之下的工作             | App Shell 加上按链接的 URL 数据以及 `prefetch()` 之下的工作，不含 `navigation()` 之下的工作        | 其余所有内容，包括 `navigation()` 之下的工作         |
| 开销    | 受路由数量约束                                                                            | 受可见链接数量约束                                                                                | 受导航次数约束                                       |
| 作用    | 默认预取                                                                                  | 在点击之前渲染更多内容                                                                            | 完成该路由                                           |

[推迟工作](#defer-work-to-a-later-stage)可以避免为可能永远不会被使用的预取生成内容。代价是导航时可能会在推迟的内容渲染期间显示最近的 `<Suspense>` 兜底内容。

## 后续步骤

- [采用部分预取](./adopting-partial-prefetching.md)，了解在新模型下 `<Link>` 的行为以及如何迁移现有应用。
- [`prefetch()`](../api-reference/functions/prefetch.md) 和 [`navigation()`](../api-reference/functions/navigation.md)，了解每个导航阶段 API 的完整行为。
- [保持页面静态](./keeping-pages-static.md)，了解如何用 `ensureStatic` 要求静态的 App Shell、预取或完整路由。
- [即时导航指南](./instant-navigation.md)，了解如何验证路由的缓存结构。

## 了解更多

进一步了解本指南中用到的 API 和概念。

- [保持页面静态](./keeping-pages-static.md)：在应用变化时保持所选路由输出为静态。
- [partialPrefetching](../api-reference/config/next-config-js/partialPrefetching.md)：配置默认的链接预取行为，使其只获取每个路由的静态部分。
- [prefetch](../api-reference/functions/prefetch.md)：用 prefetch 函数把运行时工作推迟到按链接预取或导航时。
- [navigation](../api-reference/functions/navigation.md)：用 navigation 函数把运行时工作推迟到用户导航时。
