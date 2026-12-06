---
source_url: https://nextjs.org/docs/app/getting-started/linking-and-navigating
source_hash: sha256:c80fdfebc5b990bb429df08ec4b3b07a8604b40c88e36e5b696d133e1e2c23ce
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 链接与导航

在 Next.js 中，路由默认在服务器上渲染。这通常意味着客户端必须等待服务器响应后才能显示新路由。Next.js 内置了[预取](#prefetching)、[流式渲染](#streaming)和[客户端过渡](#client-side-transitions)，确保导航保持快速和响应灵敏。

本指南说明 Next.js 中导航的工作方式，以及如何针对[动态路由](#dynamic-routes-without-loadingtsx)和[慢速网络](#slow-networks)进行优化。

## 导航的工作方式

要理解 Next.js 中的导航，先熟悉以下概念会很有帮助：

- [服务器渲染](#server-rendering)
- [预取](#prefetching)
- [流式渲染](#streaming)
- [客户端过渡](#client-side-transitions)

### 服务器渲染

在 Next.js 中，[布局与页面](./layouts-and-pages.md)默认是[React 服务器组件](https://react.dev/reference/rsc/server-components)。在首次导航和后续导航中，[服务器组件负载](./server-and-client-components.md#how-do-server-and-client-components-work-in-nextjs)都在服务器上生成，然后发送到客户端。

根据发生*时间*的不同，服务器渲染分为两种：

- **预渲染**发生在构建时或[重新验证](./revalidating.md)期间，结果会被缓存。
- **动态渲染**发生在请求时，响应客户端请求。

服务器渲染的代价是客户端必须等待服务器响应后才能显示新路由。Next.js 通过[预取](#prefetching)用户可能访问的路由并执行[客户端过渡](#client-side-transitions)来应对这一延迟。

> **Good to know:**
>
> 首次访问时也会生成 HTML。

### 预取

预取是在用户导航到某个路由之前，在后台加载该路由的过程。这让你应用中的路由导航感觉是即时的，因为当用户点击链接时，渲染下一个路由所需的数据已经在客户端就绪。

当与 [`<Link>` 组件](../api-reference/components/link.md)关联的路由进入用户视口时，Next.js 会自动预取它们。

**TypeScript**

```tsx title="app/layout.tsx" 
import Link from 'next/link'

export default function Layout({ children }: { children: React.ReactNode }) {
  return (
    <html>
      <body>
        <nav>
          {/* Prefetched when the link is hovered or enters the viewport */}
          <Link href="/blog">Blog</Link>
          {/* No prefetching */}
          <a href="/contact">Contact</a>
        </nav>
        {children}
      </body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/layout.js" 
import Link from 'next/link'

export default function Layout({ children }) {
  return (
    <html>
      <body>
        <nav>
          {/* Prefetched when the link is hovered or enters the viewport */}
          <Link href="/blog">Blog</Link>
          {/* No prefetching */}
          <a href="/contact">Contact</a>
        </nav>
        {children}
      </body>
    </html>
  )
}
```

预取路由的多少取决于它是静态还是动态的：

- **静态路由**：预取整个路由。
- **动态路由**：跳过预取；如果存在 [`loading.tsx`](../api-reference/file-conventions/loading.md)，则部分预取该路由。

通过跳过或部分预取动态路由，Next.js 避免在服务器上为用户可能永远不会访问的路由做无用功。然而，在导航前等待服务器响应会给用户留下应用无响应的印象。

![没有流式渲染的服务器渲染](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/server-rendering-without-streaming.png)

> **Good to know:**
>
> 完整行为参见[预取指南](../guides/prefetching.md)，包括如何按链接控制预取，以及采用[部分预取](../guides/adopting-partial-prefetching.md)后它会如何变化。要在链接的预取中包含依赖 URL 的内容，参见[优化预取](../guides/optimizing-prefetching.md)。

要改善动态路由的导航体验，你可以使用[流式渲染](#streaming)。

### 流式渲染

流式渲染允许服务器在动态路由的各个部分就绪时立即发送给客户端，而不必等待整个路由渲染完成。这意味着即使用户在页面部分内容仍在加载时也能更早看到内容。深入了解 Next.js 中流式渲染的工作方式，请参见[流式渲染指南](../guides/streaming.md)。

对于动态路由，这意味着它们可以被**部分预取**。也就是说，共享布局和加载骨架屏可以提前请求。

![带流式渲染的服务器渲染工作方式](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/server-rendering-with-streaming.png)

要使用流式渲染，请在你的路由文件夹中创建一个 `loading.tsx`：

![loading.js 特殊文件](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/loading-special-file.png)

**TypeScript**

```tsx title="app/dashboard/loading.tsx" 
export default function Loading() {
  // Add fallback UI that will be shown while the route is loading.
  return <LoadingSkeleton />
}
```

**JavaScript**

```jsx title="app/dashboard/loading.js" 
export default function Loading() {
  // Add fallback UI that will be shown while the route is loading.
  return <LoadingSkeleton />
}
```

在幕后，Next.js 会自动将 `page.tsx` 的内容包裹在 `<Suspense>` 边界中。路由加载期间会展示预取的回退 UI，就绪后再替换为实际内容。

> **Good to know:**
>
> 你也可以使用 [`<Suspense>`](https://react.dev/reference/react/Suspense) 为嵌套组件创建加载 UI。

`loading.tsx` 的好处：

- 为用户提供即时导航和视觉反馈。
- 共享布局保持可交互，导航可被中断。
- 改善 Core Web Vitals：[TTFB](https://web.dev/articles/ttfb)、[FCP](https://web.dev/articles/fcp) 和 [TTI](https://web.dev/articles/tti)。

为进一步改善导航体验，Next.js 会通过 `<Link>` 组件执行[客户端过渡](#client-side-transitions)。

### 客户端过渡

传统上，导航到服务器渲染的页面会触发整页加载。这会清空状态、重置滚动位置，并阻塞交互。

Next.js 通过 `<Link>` 组件的客户端过渡避免了这一点。它不会重新加载页面，而是通过以下方式动态更新内容：

- 保留所有共享布局和 UI。
- 用已预取的加载状态或新页面（如果可用）替换当前页面。

客户端过渡让服务器渲染的应用*感觉*像客户端渲染的应用。与[预取](#prefetching)和[流式渲染](#streaming)配合使用时，即使对动态路由也能实现快速过渡。

Next.js 在客户端过渡期间还会处理[滚动到页面顶部](../api-reference/components/link.md#scroll)。如果导航后内容滚动到吸顶或固定页头之下，你可以使用 CSS 的 [`scroll-padding-top`](../api-reference/components/link.md#scroll-offset-with-sticky-headers) 修复。

## 什么会让过渡变慢？

这些 Next.js 优化让导航快速且响应灵敏。不过，在某些情况下，过渡仍然会*感觉*很慢。以下是一些常见原因以及改善用户体验的方法：

### 没有 `loading.tsx` 的动态路由

导航到动态路由时，客户端必须等待服务器响应后才能显示结果。这会给用户留下应用无响应的印象。

我们建议为动态路由添加 `loading.tsx`，以启用部分预取、触发即时导航，并在路由渲染期间显示加载 UI。

**TypeScript**

```tsx title="app/blog/[slug]/loading.tsx" 
export default function Loading() {
  return <LoadingSkeleton />
}
```

**JavaScript**

```jsx title="app/blog/[slug]/loading.js" 
export default function Loading() {
  return <LoadingSkeleton />
}
```

> **Good to know:**
>
> 在开发模式下，你可以使用 Next.js Devtools 判断路由是静态还是动态。更多信息参见 [`devIndicators`](../api-reference/config/next-config-js/devIndicators.md)。

### 没有 `generateStaticParams` 的动态段

如果某个[动态段](../api-reference/file-conventions/dynamic-routes.md)本可以预渲染，却因为缺少 [`generateStaticParams`](../api-reference/functions/generate-static-params.md) 而没有预渲染，那么该路由会在请求时回退到动态渲染。

通过添加 `generateStaticParams` 确保该路由在构建时静态生成：

**TypeScript**

```tsx title="app/blog/[slug]/page.tsx" 
export async function generateStaticParams() {
  const posts = await fetch('https://.../posts').then((res) => res.json())

  return posts.map((post) => ({
    slug: post.slug,
  }))
}

export default async function Page({
  params,
}: {
  params: Promise<{ slug: string }>
}) {
  const { slug } = await params
  // ...
}
```

**JavaScript**

```jsx title="app/blog/[slug]/page.js" 
export async function generateStaticParams() {
  const posts = await fetch('https://.../posts').then((res) => res.json())

  return posts.map((post) => ({
    slug: post.slug,
  }))
}

export default async function Page({ params }) {
  const { slug } = await params
  // ...
}
```

### 慢速网络

在缓慢或不稳定的网络上，预取可能在用户点击链接之前尚未完成。这会影响静态路由和动态路由。在这种情况下，`loading.js` 回退可能不会立即出现，因为它还没有被预取。

要改善感知性能，你可以使用 [`useLinkStatus` Hook](../api-reference/functions/use-link-status.md)在过渡进行期间显示即时反馈。

**TypeScript**

```tsx title="app/ui/loading-indicator.tsx" 
'use client'

import { useLinkStatus } from 'next/link'

export default function LoadingIndicator() {
  const { pending } = useLinkStatus()
  return (
    <span aria-hidden className={`link-hint ${pending ? 'is-pending' : ''}`} />
  )
}
```

**JavaScript**

```jsx title="app/ui/loading-indicator.js" 
'use client'

import { useLinkStatus } from 'next/link'

export default function LoadingIndicator() {
  const { pending } = useLinkStatus()
  return (
    <span aria-hidden className={`link-hint ${pending ? 'is-pending' : ''}`} />
  )
}
```

你可以通过添加初始动画延迟（例如 100ms）并以不可见状态（例如 `opacity: 0`）开始来"防抖"这一提示。这意味着只有当导航耗时超过指定延迟时才会显示加载指示器。CSS 示例参见 [`useLinkStatus` 参考](../api-reference/functions/use-link-status.md#gracefully-handling-fast-navigation)。

> **Good to know:**
>
> 一个**实验性**的 [`useOffline`](../api-reference/config/next-config-js/useOffline.md) Hook 可以在网络中断期间让已预取的路由保持可导航。参见[离线支持指南](../guides/offline-support.md)。

> **Good to know:**
>
> 你可以使用其他视觉反馈模式，例如进度条。查看[示例](https://github.com/vercel/react-transition-progress)。

### 禁用预取

你可以通过在 `<Link>` 组件上将 `prefetch` prop 设为 `false` 来退出预取。这在渲染大量链接列表（例如无限滚动表格）时，有助于避免不必要的资源占用。

```tsx
<Link prefetch={false} href="/blog">
  Blog
</Link>
```

然而，禁用预取也有代价：

- **静态路由**只有在用户点击链接时才会被获取。
- **动态路由**需要先在服务器上渲染，客户端才能导航到它。

要在不完全禁用预取的情况下减少资源占用，你可以仅在悬停时预取。这样只会预取用户更*可能*访问的路由，而不是视口中的所有链接。

**TypeScript**

```tsx title="app/ui/hover-prefetch-link.tsx" 
'use client'

import Link from 'next/link'
import { useState } from 'react'

function HoverPrefetchLink({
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

function HoverPrefetchLink({ href, children }) {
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

### 水合尚未完成

`<Link>` 是客户端组件，必须先完成水合才能预取路由。首次访问时，较大的 JavaScript 包会延迟水合，使预取无法立即开始。

React 通过选择性水合缓解了这一问题，你还可以通过以下方式进一步改善：

- 使用 [`@next/bundle-analyzer`](../guides/package-bundling.md#nextbundle-analyzer-for-webpack) 插件识别并移除大型依赖来减小包体积。
- 尽可能将逻辑从客户端移到服务器。相关指导参见[服务器组件与客户端组件](./server-and-client-components.md)文档。

## 示例

### 原生 History API

Next.js 允许你使用原生的 [`window.history.pushState`](https://developer.mozilla.org/en-US/docs/Web/API/History/pushState) 和 [`window.history.replaceState`](https://developer.mozilla.org/en-US/docs/Web/API/History/replaceState) 方法在不重新加载页面的情况下更新浏览器的历史堆栈。

Next.js 会将 `pushState` 和 `replaceState` 调用集成到路由中，因此使用 [`usePathname`](../api-reference/functions/use-pathname.md) 或 [`useSearchParams`](../api-reference/functions/use-search-params.md) 渲染的组件会在 URL 变化时更新。当组件只在事件处理器中需要 URL 时，请在该处理器中读取 `window.location`，而不要调用 `usePathname` 或 `useSearchParams`。这两个 Hook 都会影响[预渲染](../api-reference/functions/use-search-params.md#prerendering)。

> **Good to know:**
>
> `pushState` 和 `replaceState` 会同步更新 `window.location`，而 Next.js 会在 [React Transition](https://react.dev/reference/react/startTransition) 中调度对 `usePathname` 和 `useSearchParams` 的更新。同一次事件处理器中的本地状态更新可能会先出现在屏幕上，之后这些 Hook 才反映新的 URL。

#### `window.history.pushState`

用它向浏览器历史堆栈添加一条新记录。用户可以导航回上一个状态。例如，要对商品列表排序：

**TypeScript**

```tsx title="app/ui/sort-products.tsx" 
'use client'

export default function SortProducts() {
  function updateSorting(sortOrder: string) {
    const params = new URLSearchParams(window.location.search)
    params.set('sort', sortOrder)
    window.history.pushState(null, '', `?${params.toString()}`)
  }

  return (
    <>
      <button onClick={() => updateSorting('asc')}>Sort Ascending</button>
      <button onClick={() => updateSorting('desc')}>Sort Descending</button>
    </>
  )
}
```

**JavaScript**

```jsx title="app/ui/sort-products.js" 
'use client'

export default function SortProducts() {
  function updateSorting(sortOrder) {
    const params = new URLSearchParams(window.location.search)
    params.set('sort', sortOrder)
    window.history.pushState(null, '', `?${params.toString()}`)
  }

  return (
    <>
      <button onClick={() => updateSorting('asc')}>Sort Ascending</button>
      <button onClick={() => updateSorting('desc')}>Sort Descending</button>
    </>
  )
}
```

#### `window.history.replaceState`

用它替换浏览器历史堆栈中的当前记录。用户无法导航回上一个状态。例如，要切换应用的区域设置：

**TypeScript**

```tsx title="app/ui/locale-switcher.tsx" 
'use client'

export function LocaleSwitcher() {
  function switchLocale(locale: string) {
    // e.g. '/en/about' or '/fr/contact'
    const newPath = `/${locale}${window.location.pathname}`
    window.history.replaceState(null, '', newPath)
  }

  return (
    <>
      <button onClick={() => switchLocale('en')}>English</button>
      <button onClick={() => switchLocale('fr')}>French</button>
    </>
  )
}
```

**JavaScript**

```jsx title="app/ui/locale-switcher.js" 
'use client'

export function LocaleSwitcher() {
  function switchLocale(locale) {
    // e.g. '/en/about' or '/fr/contact'
    const newPath = `/${locale}${window.location.pathname}`
    window.history.replaceState(null, '', newPath)
  }

  return (
    <>
      <button onClick={() => switchLocale('en')}>English</button>
      <button onClick={() => switchLocale('fr')}>French</button>
    </>
  )
}
```

- [Link 组件](../api-reference/components/link.md)：使用内置的 `next/link` 组件实现快速的客户端导航。
- [loading.js](../api-reference/file-conventions/loading.md)：loading.js 文件的 API 参考。
- [优化预取](../guides/optimizing-prefetching.md)：解析每个链接的 URL 数据、将会话数据纳入 App Shell，或将昂贵的工作推迟到后续导航阶段。
- [预取](../guides/prefetching.md)：了解如何在 Next.js 中配置预取
