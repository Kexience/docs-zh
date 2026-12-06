---
source_url: https://nextjs.org/docs/app/guides/prefetching
source_hash: sha256:c543b35feda34d010834080ddfbc316b40273a0811eb3e2e1e567818ba99d7b3
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 预取

预取让路由之间的导航感觉是即时的。默认情况下，Next.js 会根据应用代码中的链接预取路由。

本指南说明预取如何工作、Next.js 会为你预取什么，以及如何控制它：

- [预取如何工作？](#how-does-prefetching-work)
- [Next.js 会自动预取什么](#what-nextjs-prefetches-automatically)
- [控制预取](#controlling-prefetching)
- [故障排查](#troubleshooting)

> **正在使用 Partial Prefetching？** 启用 [`partialPrefetching`](../api-reference/config/next-config-js/partialPrefetching.md) 后，`<Link>` 默认预取每条路由的 [App Shell](../glossary.md#app-shell)，而不是整个页面。参见下文的 [Partial Prefetching](#partial-prefetching) 以及[采用 Partial Prefetching](./adopting-partial-prefetching.md) 了解接入路径。

## 预取如何工作？

在路由之间导航时，浏览器会请求页面的资源，例如 HTML 和 JavaScript 文件。预取就是在你导航到新路由*之前*提前获取这些资源的过程。

Next.js 会自动按路由把你的应用拆分成更小的 JavaScript 分块。不同于传统 SPA 一开始就加载全部代码，这里只加载当前路由需要的代码。这缩短了初始加载时间，同时应用的其他部分在后台加载。等到你点击链接时，新路由的资源早已加载进浏览器缓存。

导航到新页面时，不会有整页刷新，也没有浏览器的加载转圈。相反，Next.js 执行一次[客户端过渡](../getting-started/linking-and-navigating.md#client-side-transitions)，让页面导航感觉是即时的。

## Next.js 会自动预取什么

Next.js 在生产环境中会自动预取。当每个 `<Link>` 进入视口时，Next.js 预取它背后的路由，并对任务进行调度，避免一个满是链接的页面把网络打满。为每条路由预取多少内容，取决于该路由是静态还是动态，并且在启用 [Partial Prefetching](#partial-prefetching) 后会发生变化。

### 预取静态路由与动态路由

在没有 Cache Components 的情况下，静态路由会被完整预取，而动态路由会被跳过，除非它有 [`loading.js`](../api-reference/file-conventions/loading.md) 边界。

|                                                         | **静态页面**    | **动态页面**                                                                            |
| ------------------------------------------------------- | --------------- | --------------------------------------------------------------------------------------- |
| **是否预取**                                            | 是，完整路由    | 否，除非有 [`loading.js`](../api-reference/file-conventions/loading.md)             |
| [**客户端缓存 TTL**](../glossary.md#client-cache)   | 5 分钟（默认）  | 关闭，除非[启用](../api-reference/config/next-config-js/staleTimes.md)              |
| **点击时的服务端往返**                                  | 否              | 是，在[外壳](../getting-started/caching.md)之后流式传输                              |

> **Good to know:**
>
> 在首次导航期间，浏览器会获取 HTML、JavaScript 和 React 服务器组件（RSC）Payload。在后续导航中，浏览器会获取服务器组件的 RSC Payload 和客户端组件的 JS bundle。

### 自动预取

**TypeScript**

```tsx title="app/ui/nav-link.tsx" 
import Link from 'next/link'

export default function NavLink() {
  return <Link href="/about">About</Link>
}
```

**JavaScript**

```jsx title="app/ui/nav-link.js" 
import Link from 'next/link'

export default function NavLink() {
  return <Link href="/about">About</Link>
}
```

| **场景**          | **预取的 payload**               | **客户端缓存 TTL**                                                                                |
| ----------------- | -------------------------------- | ------------------------------------------------------------------------------------------------- |
| 没有 `loading.js` | 整个页面                         | 5 分钟（[`staleTimes.static`](../api-reference/config/next-config-js/staleTimes.md)）         |
| 有 `loading.js`   | 布局到第一个 loading 边界        | 默认关闭（[`staleTimes.dynamic`](../api-reference/config/next-config-js/staleTimes.md)）       |

自动预取只在生产环境中运行。可以用 `prefetch={false}` 禁用，或使用[禁用预取](#disabled-prefetch)中的包装组件。

### 预取调度

Next.js 维护一个小型任务队列，按以下顺序预取：

1. 视口内的链接
2. 表现出用户意图（悬停或触摸）的链接
3. 较新的链接替换较旧的链接
4. 已经滚出屏幕的链接会被丢弃

调度器会优先处理可能发生的导航，同时尽量减少无用的下载。

> **Good to know:**
>
> 启用**实验性**的 [`useOffline`](./offline-support.md) 配置后，当应用从连接中断中恢复时，待处理的预取会通过这个队列继续执行。

### 客户端缓存

Next.js 将预取的 React 服务器组件 payload 存在内存中，以路由段为键。在兄弟路由之间导航时（例如 `/dashboard/settings` → `/dashboard/analytics`），Next.js 会复用父布局，只获取更新后的叶子页面。

### Partial Prefetching

通过 [`partialPrefetching`](../api-reference/config/next-config-js/partialPrefetching.md) 配置（需要 [Cache Components](../getting-started/caching.md)）启用 [Partial Prefetching](../glossary.md#partial-prefetching) 后，预取会从上面这种全有或全无的模式，转变为按路由预取 [App Shell](../glossary.md#app-shell)：

- **每条路由一个外壳，在链接之间共享。** `<Link>` 预取该路由的 App Shell，其中包含它的静态输出和会话输出。指向同一路由的任意数量链接都会复用这一个外壳，在第一个链接进入视口时获取一次，因此一个包含许多链接的页面发出的预取请求比逐个完整预取每条路由更少。
- **其余内容随后流入。** 未缓存的数据在导航之后流入，位于外壳的 `<Suspense>` 边界之后。链接也可以在预取时用 [`prefetch={true}`](./optimizing-prefetching.md) 解析它的 URL 数据（`searchParams`、`params`）。
- **即时失效会清除预取。** 来自服务器操作的数据失效（`updateTag`、`revalidatePath` 或立即过期的 `revalidateTag`）会清除已预取的路由。各种重新验证 API 之间的差异参见[客户端缓存行为](../api-reference/functions/cacheLife.md#client-cache-behavior)。

行为变化与推荐的接入路径参见[采用 Partial Prefetching](./adopting-partial-prefetching.md)。想在导航前用 `prefetch={true}` 解析缓存的 URL 相关内容，参见[优化预取](./optimizing-prefetching.md)。

## 控制预取

Next.js 使用默认值进行预取；当这些默认值不适合你的资源预算或导航模式时，你可以按链接调整。

### 手动预取

要手动预取，从 `next/navigation` 导入 `useRouter` hook，然后调用 `router.prefetch()` 来预热视口外的路由，或根据分析、悬停、滚动来预热。

在 [Partial Prefetching](#partial-prefetching) 下，`router.prefetch(href)` 请求的 App Shell 与默认的 `<Link>` 相同。传入 `{ kind: 'full' }` 还会请求按链接的那一阶段，与 `<Link prefetch={true}>` 一致。按链接的阶段可以包含 [`await prefetch()`](../api-reference/functions/prefetch.md) 之下的可缓存内容。传入 `{ kind: 'navigation' }` 还会请求 [`await navigation()`](../api-reference/functions/navigation.md) 之下的内容，与 [`<Link prefetch="navigation">`](../api-reference/components/link.md#prefetch) 一致。

```tsx
'use client'

import { useRouter } from 'next/navigation'
import { CustomLink } from '@components/link'

export function PricingCard() {
  const router = useRouter()

  return (
    <div onMouseEnter={() => router.prefetch('/pricing', { kind: 'full' })}>
      {/* other UI elements */}
      <CustomLink href="/pricing">View Pricing</CustomLink>
    </div>
  )
}
```

如果要在组件加载时预取某个 URL，参见[扩展或替换链接](#extending-or-ejecting-link)。

### 悬停触发的预取

> **请谨慎操作：**
>
> 扩展 `Link` 意味着你需要自行维护预取、缓存失效和可访问性相关问题。只有在默认行为不够用时才这样做。

默认情况下，`<Link>` 在进入视口时预取。如果只想预取用户可能访问的链接，可以把预取推迟到用户悬停在该链接上时：

```tsx
'use client'

import Link from 'next/link'
import { useState } from 'react'

export function HoverPrefetchLink({
  href,
  children,
}: {
  href: string
  children: React.ReactNode
}) {
  const [active, setActive] = useState(false)

  return (
    <Link
      href={href}
      prefetch={active ? null : false}
      onMouseEnter={() => setActive(true)}
    >
      {children}
    </Link>
  )
}
```

用户表现出意图后，`prefetch={null}` 会恢复默认的预取行为。

在 [Partial Prefetching](./adopting-partial-prefetching.md) 下，改用 `prefetch={active ? true : 'auto'}`。`'auto'` 值会在用户表现出意图之前保持共享 App Shell 的预取，而 `true` 会在用户表现出意图之后、导航之前解析缓存的 URL 相关内容。在用户表现出意图之前使用 `false` 会禁用 App Shell 预取。

如果该路由用 [`navigation()`](../api-reference/functions/navigation.md) 延迟了某些内容，可以用 `'navigation'` 代替 `true`，以便在用户表现出意图后也加载那部分内容。当那部分内容读取请求数据（例如 cookie）时，每次这样的预取都是针对一个用户、一个链接的服务端渲染。

### 扩展或替换链接

你可以扩展 `<Link>` 组件，创建自己的预取策略。例如使用 [ForesightJS](https://foresightjs.com/docs/integrations/nextjs) 库，它通过预测用户光标的方向来预取链接。

或者，你可以用 [`useRouter`](../api-reference/functions/use-router.md) 重建一部分原生 `<Link>` 的行为。但要注意，这意味着你需要自行维护预取和缓存失效。

```tsx
'use client'

import { useRouter } from 'next/navigation'
import { useEffect } from 'react'

function ManualPrefetchLink({
  href,
  children,
}: {
  href: string
  children: React.ReactNode
}) {
  const router = useRouter()

  useEffect(() => {
    let cancelled = false
    const poll = () => {
      if (!cancelled) router.prefetch(href, { onInvalidate: poll })
    }
    poll()
    return () => {
      cancelled = true
    }
  }, [href, router])

  return (
    <a
      href={href}
      onClick={(event) => {
        event.preventDefault()
        router.push(href)
      }}
    >
      {children}
    </a>
  )
}
```

当 Next.js 怀疑缓存数据已过期时会调用 [`onInvalidate`](../api-reference/functions/use-router.md#userouter)，这样你就可以刷新预取。

> **Good to know:**
>
> `a` 标签会触发整页导航。用 `onClick` 阻止它，然后调用 `router.push` 在客户端导航。

### 禁用预取

你可以对特定路由完全禁用预取，以便更细粒度地控制资源消耗。

```tsx
'use client'

import Link, { LinkProps } from 'next/link'

function NoPrefetchLink({
  prefetch,
  ...rest
}: LinkProps & { children: React.ReactNode }) {
  return <Link {...rest} prefetch={false} />
}
```

例如，你可能仍希望在应用中一致地使用 `<Link>`，但页脚中的链接在进入视口时可能不需要预取。

## 故障排查

### 在预取期间触发意外的副作用

如果你的布局或页面不是[纯函数](https://react.dev/learn/keeping-components-pure#purity-components-as-formulas)，并且带有副作用（例如统计埋点），Next.js 可能会在路由被预取时执行它们，而不是在用户访问页面时执行。

要避免这种情况，请把副作用移到 `useEffect` hook 中，或移到由客户端组件触发的服务器操作中。

**之前**：

**TypeScript**

```tsx title="app/dashboard/layout.tsx" 
import { trackPageView } from '@/lib/analytics'

export default function Layout({ children }: { children: React.ReactNode }) {
  // This runs during prefetch
  trackPageView()

  return <div>{children}</div>
}
```

**JavaScript**

```jsx title="app/dashboard/layout.js" 
import { trackPageView } from '@/lib/analytics'

export default function Layout({ children }) {
  // This runs during prefetch
  trackPageView()

  return <div>{children}</div>
}
```

**之后**：

**TypeScript**

```tsx title="app/ui/analytics-tracker.tsx" 
'use client'

import { useEffect } from 'react'
import { trackPageView } from '@/lib/analytics'

export function AnalyticsTracker() {
  useEffect(() => {
    trackPageView()
  }, [])

  return null
}
```

```tsx title="app/dashboard/layout.tsx" 
import { AnalyticsTracker } from '@/app/ui/analytics-tracker'

export default function Layout({ children }: { children: React.ReactNode }) {
  return (
    <div>
      <AnalyticsTracker />
      {children}
    </div>
  )
}
```

**JavaScript**

```jsx title="app/ui/analytics-tracker.js" 
'use client'

import { useEffect } from 'react'
import { trackPageView } from '@/lib/analytics'

export function AnalyticsTracker() {
  useEffect(() => {
    trackPageView()
  }, [])

  return null
}
```

```jsx title="app/dashboard/layout.js" 
import { AnalyticsTracker } from '@/app/ui/analytics-tracker'

export default function Layout({ children }) {
  return (
    <div>
      <AnalyticsTracker />
      {children}
    </div>
  )
}
```

### 防止预取路由处理器

`<Link>` 会把它的 `href` 当作页面。如果它指向一个[路由处理器](../api-reference/file-conventions/route.md)，预取会请求该 URL 并运行处理器，即使使用者从未点击链接。对于带副作用的处理器，例如会登出用户的 `GET` 处理器，这会提前触发副作用。

要链接到路由处理器、文件下载以及其他不是页面的 URL，请使用普通的 `<a>` 元素；对于登出这类操作，请使用 `POST` 请求。参见[链接到路由处理器和下载](../api-reference/components/link.md#linking-to-route-handlers-and-downloads)。

### 防止过多的预取

使用 `<Link>` 组件时，Next.js 会自动预取视口内的链接。

你可能想阻止这种行为以避免不必要的资源消耗，例如渲染大量链接列表时（如无限滚动的表格）。

你可以把 `<Link>` 组件的 `prefetch` 属性设为 `false` 来禁用预取。

```tsx title="app/ui/no-prefetch-link.tsx" 
<Link prefetch={false} href={`/blog/${post.id}`}>
  {post.title}
</Link>
```

不过，这意味着静态路由只会在点击时获取，动态路由则需要等服务端渲染完成后才能导航。

要在不完全禁用预取的前提下减少资源消耗，可以把预取推迟到用户悬停在链接上时。这样只针对用户可能访问的链接。

**TypeScript**

```tsx title="app/ui/hover-prefetch-link.tsx" 
'use client'

import Link from 'next/link'
import { useState } from 'react'

export function HoverPrefetchLink({
  href,
  children,
}: {
  href: string
  children: React.ReactNode
}) {
  const [active, setActive] = useState(false)

  return (
    <Link
      href={href}
      prefetch={active ? null : false}
      onMouseEnter={() => setActive(true)}
    >
      {children}
    </Link>
  )
}
```

**JavaScript**

```jsx title="app/ui/hover-prefetch-link.js" 
'use client'

import Link from 'next/link'
import { useState } from 'react'

export function HoverPrefetchLink({ href, children }) {
  const [active, setActive] = useState(false)

  return (
    <Link
      href={href}
      prefetch={active ? null : false}
      onMouseEnter={() => setActive(true)}
    >
      {children}
    </Link>
  )
}
```
