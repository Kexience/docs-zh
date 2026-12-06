---
source_url: https://nextjs.org/docs/app/api-reference/functions/use-router
source_hash: sha256:7995054472676c7319d21c6f6dabed589836c8b4bcfefd4e5d6c645ff1ce25cf
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# useRouter

`useRouter` 钩子让你在[客户端组件](../../getting-started/server-and-client-components.md)中以编程方式切换路由。

> **Recommendation:**
>
> 除非你有使用 `useRouter` 的特定需求，否则请使用 [`<Link>` 组件](../components/link.md)进行导航。

**TypeScript**

```tsx title="app/example-client-component.tsx" 
'use client'

import { useRouter } from 'next/navigation'

export default function Page() {
  const router = useRouter()

  return (
    <button type="button" onClick={() => router.push('/dashboard')}>
      Dashboard
    </button>
  )
}
```

**JavaScript**

```jsx title="app/example-client-component.js" 
'use client'

import { useRouter } from 'next/navigation'

export default function Page() {
  const router = useRouter()

  return (
    <button type="button" onClick={() => router.push('/dashboard')}>
      Dashboard
    </button>
  )
}
```

## `useRouter()`

### `router.push()`

```ts
router.push(href: string, {
  scroll: boolean
  transitionTypes: string[]
})
```

以客户端导航跳转到提供的路由。会在[浏览器历史栈](https://developer.mozilla.org/docs/Web/API/History_API)中新增一条记录。可选的 `transitionTypes` 会在导航的 Transition 内传给 [`React.addTransitionType`](https://react.dev/reference/react/addTransitionType)。

### `router.replace()`

```ts
router.replace(href: string, {
  scroll: boolean
  transitionTypes: string[]
})
```

以客户端导航跳转到提供的路由，且不会在浏览器历史栈中新增记录。可选的 `transitionTypes` 会在导航的 Transition 内传给 [`React.addTransitionType`](https://react.dev/reference/react/addTransitionType)。

### `router.refresh()`

```ts
router.refresh()
```

刷新当前路由。向服务端发起新请求，重新获取数据请求，并重新渲染服务器组件。客户端会合并更新后的 React 服务器组件负载，同时不丢失未受影响的客户端 React 状态（例如 `useState`）或浏览器状态（例如滚动位置）。这会清除当前路由的[客户端缓存](../../glossary.md#client-cache)，但**不会**使服务端缓存失效。要使服务端缓存的数据失效，请使用 [`revalidatePath`](./revalidatePath.md) 或 [`revalidateTag`](./revalidateTag.md)。

### `router.prefetch()`

```ts
router.prefetch(
  href: string,
  options?: {
    kind?: 'auto' | 'shell' | 'full' | 'prefetch' | 'navigation'
    onInvalidate?: () => void
  }
)
```

[预取](../../getting-started/linking-and-navigating.md#prefetching)提供的路由，以实现更快的客户端跳转。可选的 `kind` 控制预取路由的范围大小。可选的 `onInvalidate` 回调会在[预取数据变为陈旧](../../guides/prefetching.md#extending-or-ejecting-link)时调用。

使用[部分预取](../config/next-config-js/partialPrefetching.md)时，每次 `router.prefetch()` 调用都对应一个 `<Link>` 预取选项：

| `router.prefetch()` 调用 | 等价的 `<Link>` |
| ----------------------------------------------- | ------------------------------------------ |
| `router.prefetch(href)`                         | `<Link href={href}>`                       |
| `router.prefetch(href, { kind: 'auto' })`       | `<Link href={href}>`                       |
| `router.prefetch(href, { kind: 'shell' })`      | `<Link href={href} prefetch="shell">`      |
| `router.prefetch(href, { kind: 'full' })`       | `<Link href={href} prefetch={true}>`       |
| `router.prefetch(href, { kind: 'prefetch' })`   | `<Link href={href} prefetch="prefetch">`   |
| `router.prefetch(href, { kind: 'navigation' })` | `<Link href={href} prefetch="navigation">` |

默认值、`'auto'` 和 `'shell'` 选项会预取路由的 [App Shell](../../glossary.md#app-shell)。`'full'` 和 `'prefetch'` 选项还会预取每个链接的阶段，包括 [`await prefetch()`](./prefetch.md) 以下的内容。

`'navigation'` 选项还会预取由 [`await navigation()`](./navigation.md) 延迟的内容。参见[为可能的导航预取延迟内容](./navigation.md#prefetching-deferred-content-for-a-likely-navigation)。

### `router.back()`

```ts
router.back()
```

在浏览器历史栈中后退到上一个路由。

### `router.forward()`

```ts
router.forward()
```

在浏览器历史栈中前进到下一个页面。

`router.back()` 和 `router.forward()` 不会触发视图过渡动画。参见[浏览器历史导航期间的视图过渡](../../guides/view-transitions.md#browser-history-navigation)。

### `router.bfcacheId`

一个作用域为当前路由段的不可读字符串标识符。当周围的段因 push 或 replace 导航而被新建时它会变化，而在前进/后退导航、`router.refresh()` 以及仅改变查询参数或 hash 的导航中保持不变。详情参见下方的 [`bfcacheId`](#bfcacheid)。

> **Good to know:**
>
> - 不得把不可信或未清洗的 URL 传给 `router.push` 或 `router.replace`，因为这可能使你的站点面临跨站脚本（XSS）漏洞。例如，传给 `router.push` 或 `router.replace` 的 `javascript:` URL 会在你的页面上下文中执行。
> - `<Link>` 组件会在路由进入视口时自动预取它们。
> - 如果 fetch 请求被缓存，`refresh()` 可能产生相同的结果。`cookies` 和 `headers` 等其他请求时 API 也可能改变响应。
> - `onInvalidate` 回调每次预取请求最多调用一次。它表示你可能想要为更新后的路由数据触发新的预取。

### 从 `next/router` 迁移

- 使用 App Router 时，`useRouter` 钩子应从 `next/navigation` 导入，而不是 `next/router`
- `pathname` 字符串已被移除，由 [`usePathname()`](./use-pathname.md) 替代
- `query` 对象已被移除，由 [`useSearchParams()`](./use-search-params.md) 替代
- `router.events` 已被替代。[见下文。](#router-events)

[查看完整迁移指南](../../guides/migrating/app-router-migration.md)。

## 示例

### 路由事件

你可以通过组合 `usePathname`、`useSearchParams` 等其他客户端组件钩子来监听页面变化。

```jsx title="app/components/navigation-events.js"
'use client'

import { useEffect } from 'react'
import { usePathname, useSearchParams } from 'next/navigation'

export function NavigationEvents() {
  const pathname = usePathname()
  const searchParams = useSearchParams()

  useEffect(() => {
    const url = `${pathname}?${searchParams}`
    console.log(url)
    // You can now use the current URL
    // ...
  }, [pathname, searchParams])

  return null
}
```

它可以被导入到布局中。

```jsx highlight={2,10-12} title="app/layout.js"
import { Suspense } from 'react'
import { NavigationEvents } from './components/navigation-events'

export default function Layout({ children }) {
  return (
    <html lang="en">
      <body>
        {children}

        <Suspense fallback={null}>
          <NavigationEvents />
        </Suspense>
      </body>
    </html>
  )
}
```

> **Good to know:**
>
> `<NavigationEvents>` 被包裹在 [`Suspense` 边界](../file-conventions/loading.md#examples)中，因为 [`useSearchParams()`](./use-search-params.md) 会在[预渲染](../../glossary.md#prerendering)期间导致客户端渲染一直持续到最近的 `Suspense` 边界。它使用[空回退内容](../../guides/streaming.md#choosing-a-fallback)，因为记录导航事件没有可见输出。[了解更多](./use-search-params.md#behavior)。

### 禁用滚动到顶部

默认情况下，导航到新路由时 Next.js 会滚动到页面顶部。你可以通过向 `router.push()` 或 `router.replace()` 传入 `scroll: false` 来禁用此行为。

**TypeScript**

```tsx title="app/example-client-component.tsx" 
'use client'

import { useRouter } from 'next/navigation'

export default function Page() {
  const router = useRouter()

  return (
    <button
      type="button"
      onClick={() => router.push('/dashboard', { scroll: false })}
    >
      Dashboard
    </button>
  )
}
```

**JavaScript**

```jsx title="app/example-client-component.jsx" 
'use client'

import { useRouter } from 'next/navigation'

export default function Page() {
  const router = useRouter()

  return (
    <button
      type="button"
      onClick={() => router.push('/dashboard', { scroll: false })}
    >
      Dashboard
    </button>
  )
}
```

### `bfcacheId`

`router.bfcacheId` 是一个作用域为当前路由段的不可读字符串标识符。当周围的段因 push 或 replace 导航而被新建时它会变化，而在前进/后退导航、`router.refresh()` 以及仅改变查询参数或 hash 的导航中保持不变。

推荐的用法是把它作为 React 的 `key` 传入，以便在全新导航时退出状态保留，同时在前进/后退导航期间仍然恢复状态：

```tsx title="app/example/page.tsx"
'use client'

import { useRouter } from 'next/navigation'

export default function Page() {
  const { bfcacheId } = useRouter()
  return <form key={bfcacheId}>{/* ... */}</form>
}
```

启用 `cacheComponents` 时，App Router 会使用 React `<Activity>` 在导航之间保留客户端组件状态。以 `bfcacheId` 作为组件的 key，可以在每次全新导航时重置该组件，同时在浏览器前进/后退导航期间仍然保留其状态。关于各模式推荐的复位方式，参见[保留 UI 状态](../../guides/preserving-ui-state.md)。

> **Good to know:**
>
> 相比 `bfcacheId`，更推荐在事件处理器中显式重置状态（例如 `onSubmit`），或者从你的数据中派生 key（例如来自服务端的草稿 id）。仅在别无他法时才使用 `bfcacheId`，例如迁移既有代码库时。

## 版本历史

| 版本 | 变更 |
| --------- | ---------------------------------------------------------------------------------------------------------------------------- |
| `v16.5.0` | 为 `router.prefetch` 新增 `kind` 选项，可取 `'auto'`、`'shell'`、`'full'`、`'prefetch'` 和 `'navigation'`。 |
| `v15.4.0` | 为 `router.prefetch` 新增可选的 `onInvalidate` 回调。                                                            |
| `v13.0.0` | 引入来自 `next/navigation` 的 `useRouter`。                                                                               |
