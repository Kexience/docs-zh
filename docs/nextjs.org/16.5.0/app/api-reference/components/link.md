---
source_url: https://nextjs.org/docs/app/api-reference/components/link
source_hash: sha256:b222bded53bf65f9884b3a78f0bfe87f1cd577808c12c4081e9fc8eec73cb9ea
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# Link 组件

`<Link>` 是一个 React 组件，它扩展了 HTML `<a>` 元素，以提供[预取](../../getting-started/linking-and-navigating.md#prefetching)和路由之间的客户端导航。它是在 Next.js 中在路由之间导航的主要方式。

基本用法：

**TypeScript**

```tsx title="app/page.tsx" 
import Link from 'next/link'

export default function Page() {
  return <Link href="/dashboard">Dashboard</Link>
}
```

**JavaScript**

```jsx title="app/page.js" 
import Link from 'next/link'

export default function Page() {
  return <Link href="/dashboard">Dashboard</Link>
}
```

## 参考

以下 props 可以传递给 `<Link>` 组件：

| Prop                                  | 示例                             | 类型                                                                | 是否必填 |
| ------------------------------------- | -------------------------------- | ------------------------------------------------------------------- | -------- |
| [`href`](#href-required)              | `href="/dashboard"`              | String or Object                                                    | 是       |
| [`replace`](#replace)                 | `replace={false}`                | Boolean                                                             | -        |
| [`scroll`](#scroll)                   | `scroll={false}`                 | Boolean                                                             | -        |
| [`prefetch`](#prefetch)               | `prefetch={false}`               | 布尔值，可取 `"auto"`、`"shell"`、`"prefetch"`、`"navigation"` 或 null | -        |
| [`onNavigate`](#onnavigate)           | `onNavigate={(e) => {}}`         | Function                                                            | -        |
| [`transitionTypes`](#transitiontypes) | `transitionTypes={['slide-in']}` | `string[]`                                                          | -        |

> **Good to know:**
>
> `<a>` 标签的属性（例如 `className` 或 `target="_blank"`）可以作为 props 添加到 `<Link>` 上，并会被传递给底层的 `<a>` 元素。

### `href`（必填）

要导航到的路径或 URL。

**TypeScript**

```tsx title="app/page.tsx" 
import Link from 'next/link'

// Navigate to /about?name=test
export default function Page() {
  return (
    <Link
      href={{
        pathname: '/about',
        query: { name: 'test' },
      }}
    >
      About
    </Link>
  )
}
```

**JavaScript**

```jsx title="app/page.js" 
import Link from 'next/link'

// Navigate to /about?name=test
export default function Page() {
  return (
    <Link
      href={{
        pathname: '/about',
        query: { name: 'test' },
      }}
    >
      About
    </Link>
  )
}
```

### `replace`

**默认为 `false`。** 当为 `true` 时，`next/link` 会替换当前的历史状态，而不是向[浏览器历史](https://developer.mozilla.org/docs/Web/API/History_API)栈中添加新的 URL。

**TypeScript**

```tsx title="app/page.tsx" 
import Link from 'next/link'

export default function Page() {
  return (
    <Link href="/dashboard" replace>
      Dashboard
    </Link>
  )
}
```

**JavaScript**

```jsx title="app/page.js" 
import Link from 'next/link'

export default function Page() {
  return (
    <Link href="/dashboard" replace>
      Dashboard
    </Link>
  )
}
```

### `scroll`

**默认为 `true`。** 在 Next.js 中，`<Link>` 的默认滚动行为**是保持滚动位置**，类似浏览器处理前进和后退导航的方式。当你导航到新的[页面](../file-conventions/page.md)时，只要该页面在视口中可见，滚动位置就会保持不变。但是，如果页面在视口中不可见，Next.js 会滚动到第一个页面元素的顶部。

当 `scroll = {false}` 时，Next.js 不会尝试滚动到第一个页面元素。

> **Good to know:**
>
> Next.js 在管理滚动行为之前会检查 `scroll: false`。如果启用了滚动，它会识别用于导航的相关 DOM 节点，并检查每个顶层元素。所有不可滚动的元素以及没有渲染 HTML 的元素都会被跳过，这包括粘性定位或固定定位的元素，以及诸如通过 `getBoundingClientRect` 计算为不可见的元素。然后 Next.js 继续检查同级元素，直到识别出在视口中可见的可滚动元素。

**TypeScript**

```tsx title="app/page.tsx" 
import Link from 'next/link'

export default function Page() {
  return (
    <Link href="/dashboard" scroll={false}>
      Dashboard
    </Link>
  )
}
```

**JavaScript**

```jsx title="app/page.js" 
import Link from 'next/link'

export default function Page() {
  return (
    <Link href="/dashboard" scroll={false}>
      Dashboard
    </Link>
  )
}
```

### `prefetch`

当 `<Link />` 组件进入用户视口（初始显示或通过滚动）时，就会发生预取。Next.js 会在后台预取并加载链接的路由（由 `href` 表示）及其数据，以提升客户端导航的性能。如果用户将鼠标悬停在 `<Link />` 上时预取的数据已过期，Next.js 会尝试再次预取。**预取仅在生产环境中启用**。

以下值可以传给 `prefetch` prop：

- **`"auto"`、`"shell"` 或 `null`（默认）**：预取行为取决于路由是静态还是动态的。对于静态路由，将预取完整路由（包括其所有数据）。对于动态路由，将预取到最近带有 [`loading.js`](../file-conventions/loading.md#instant-loading-states) 边界的段为止的部分路由。
- **`true` 或 `"prefetch"`**：对于静态路由和动态路由，都会预取完整路由。启用[部分预取](../../guides/adopting-partial-prefetching.md)后，预取内容包括 [App Shell](../../glossary.md#app-shell) 以及依赖该链接 URL 数据的缓存内容。参见[优化预取](../../guides/optimizing-prefetching.md)。
- **`"navigation"`**：启用部分预取后，预取还会渲染通过 [`navigation()`](../functions/navigation.md) 延迟的内容，使该内容在用户导航时立即出现。当该内容读取请求数据（例如 cookie）时，每次预取都是针对一个用户和一个链接的服务器渲染。未启用部分预取时，其行为如同 `true`。参见[为可能的导航预取延迟内容](../functions/navigation.md#prefetching-deferred-content-for-a-likely-navigation)。
- `false`：无论进入视口还是悬停，都不会发生预取。

`"shell"` 和 `"prefetch"` 值是默认值和 `true` 的别名。每个名称都对应预取所加载的[导航阶段](../../glossary.md#navigation-stages)，与 [`prefetch()`](../functions/prefetch.md) 和 [`navigation()`](../functions/navigation.md) 函数类似。只有 `"navigation"` 增加了新行为。

> **启用部分预取时**（[`partialPrefetching: true`](../config/next-config-js/partialPrefetching.md)）：默认行为会改变。`auto` 会预取每个路由的 [App Shell](../../glossary.md#app-shell)（该路由的静态和缓存内容），而不是完整页面。完整的行为变化参见[采用部分预取](../../guides/adopting-partial-prefetching.md)。

**TypeScript**

```tsx title="app/page.tsx" 
import Link from 'next/link'

export default function Page() {
  return (
    <Link href="/dashboard" prefetch={false}>
      Dashboard
    </Link>
  )
}
```

**JavaScript**

```jsx title="app/page.js" 
import Link from 'next/link'

export default function Page() {
  return (
    <Link href="/dashboard" prefetch={false}>
      Dashboard
    </Link>
  )
}
```

### `onNavigate`

在客户端导航期间调用的事件处理器。该处理器接收一个事件对象，其中包含 `preventDefault()` 方法，允许你在需要时取消导航。

**TypeScript**

```tsx title="app/page.tsx" 
import Link from 'next/link'

export default function Page() {
  return (
    <Link
      href="/dashboard"
      onNavigate={(e) => {
        // Only executes during SPA navigation
        console.log('Navigating...')

        // Optionally prevent navigation
        // e.preventDefault()
      }}
    >
      Dashboard
    </Link>
  )
}
```

**JavaScript**

```jsx title="app/page.js" 
import Link from 'next/link'

export default function Page() {
  return (
    <Link
      href="/dashboard"
      onNavigate={(e) => {
        // Only executes during SPA navigation
        console.log('Navigating...')

        // Optionally prevent navigation
        // e.preventDefault()
      }}
    >
      Dashboard
    </Link>
  )
}
```

> **Good to know:**
>
> 虽然 `onClick` 和 `onNavigate` 看起来相似，但它们用途不同。`onClick` 会对所有点击事件执行，而 `onNavigate` 只在客户端导航期间运行。一些关键区别：
>
> - 使用修饰键（`Ctrl`/`Cmd` + 点击）时，`onClick` 会执行，但 `onNavigate` 不会，因为 Next.js 会阻止在新标签页中打开时的默认导航。
> - 外部 URL 不会触发 `onNavigate`，因为它仅用于客户端和同源导航。
> - 带有 `download` 属性的链接会与 `onClick` 配合工作，但不会与 `onNavigate` 配合工作，因为浏览器会将链接的 URL 视为下载。

### `transitionTypes`

要应用到导航的过渡类型列表。这些类型会在导航过渡内部传递给 [`React.addTransitionType`](https://react.dev/reference/react/addTransitionType)，使 [`<ViewTransition>`](https://react.dev/reference/react/ViewTransition) 组件能够根据导航类型应用不同的动画。

这些类型在跟随链接时应用。通过浏览器后退或前进返回不会触发视图过渡动画。参见[浏览器历史导航期间的视图过渡](../../guides/view-transitions.md#browser-history-navigation)。

**TypeScript**

```tsx title="app/page.tsx" 
import Link from 'next/link'

export default function Page() {
  return (
    <Link href="/about" transitionTypes={['slide-in']}>
      About
    </Link>
  )
}
```

**JavaScript**

```jsx title="app/page.js" 
import Link from 'next/link'

export default function Page() {
  return (
    <Link href="/about" transitionTypes={['slide-in']}>
      About
    </Link>
  )
}
```

## 示例

以下示例演示如何在不同场景中使用 `<Link>` 组件。

### 链接到动态路由段

在链接到[动态段](../file-conventions/dynamic-routes.md)时，你可以使用[模板字符串和插值](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Template_literals)生成链接列表。例如，生成一组博客文章链接：

**TypeScript**

```tsx title="app/blog/post-list.tsx" 
import Link from 'next/link'

interface Post {
  id: number
  title: string
  slug: string
}

export default function PostList({ posts }: { posts: Post[] }) {
  return (
    <ul>
      {posts.map((post) => (
        <li key={post.id}>
          <Link href={`/blog/${post.slug}`}>{post.title}</Link>
        </li>
      ))}
    </ul>
  )
}
```

**JavaScript**

```jsx title="app/blog/post-list.js" 
import Link from 'next/link'

export default function PostList({ posts }) {
  return (
    <ul>
      {posts.map((post) => (
        <li key={post.id}>
          <Link href={`/blog/${post.slug}`}>{post.title}</Link>
        </li>
      ))}
    </ul>
  )
}
```

### 检查活动链接

你可以使用 [`usePathname()`](../functions/use-pathname.md) 判断链接是否处于活动状态。例如，要为活动链接添加类名，可以检查当前 `pathname` 是否与链接的 `href` 匹配：

**TypeScript**

```tsx title="app/ui/nav-links.tsx" 
'use client'

import { usePathname } from 'next/navigation'
import Link from 'next/link'

export function Links() {
  const pathname = usePathname()

  return (
    <nav>
      <Link className={`link ${pathname === '/' ? 'active' : ''}`} href="/">
        Home
      </Link>

      <Link
        className={`link ${pathname === '/about' ? 'active' : ''}`}
        href="/about"
      >
        About
      </Link>
    </nav>
  )
}
```

**JavaScript**

```jsx title="app/ui/nav-links.js" 
'use client'

import { usePathname } from 'next/navigation'
import Link from 'next/link'

export function Links() {
  const pathname = usePathname()

  return (
    <nav>
      <Link className={`link ${pathname === '/' ? 'active' : ''}`} href="/">
        Home
      </Link>

      <Link
        className={`link ${pathname === '/about' ? 'active' : ''}`}
        href="/about"
      >
        About
      </Link>
    </nav>
  )
}
```

### 滚动到某个 `id`

如果你希望在导航时滚动到特定的 `id`，可以在 URL 后附加 `#` 哈希链接，或者直接将哈希链接传给 `href` prop。这是可行的，因为 `<Link>` 会渲染为 `<a>` 元素。

```jsx
<Link href="/dashboard#settings">Settings</Link>

// Output
<a href="/dashboard#settings">Settings</a>
```

> **Good to know:**
>
> - 如果导航时[页面](../file-conventions/page.md)在视口中不可见，Next.js 会滚动到该页面。

### 替换 URL 而不是 push

`Link` 组件的默认行为是将新 URL `push` 到 `history` 栈中。你可以使用 `replace` prop 阻止添加新条目，如下例所示：

**TypeScript**

```tsx title="app/page.tsx" 
import Link from 'next/link'

export default function Page() {
  return (
    <Link href="/about" replace>
      About us
    </Link>
  )
}
```

**JavaScript**

```jsx title="app/page.js" 
import Link from 'next/link'

export default function Page() {
  return (
    <Link href="/about" replace>
      About us
    </Link>
  )
}
```

### 禁用滚动到页面顶部

在 Next.js 中，`<Link>` 的默认滚动行为**是保持滚动位置**，类似浏览器处理前进和后退导航的方式。当你导航到新的[页面](../file-conventions/page.md)时，只要该页面在视口中可见，滚动位置就会保持不变。

但是，如果页面在视口中不可见，Next.js 会滚动到第一个页面元素的顶部。如果你想禁用此行为，可以向 `<Link>` 组件传递 `scroll={false}`，或向 `router.push()` 或 `router.replace()` 传递 `scroll: false`。

**TypeScript**

```tsx title="app/page.tsx" 
import Link from 'next/link'

export default function Page() {
  return (
    <Link href="/#hashid" scroll={false}>
      Disables scrolling to the top
    </Link>
  )
}
```

**JavaScript**

```jsx title="app/page.js" 
import Link from 'next/link'

export default function Page() {
  return (
    <Link href="/#hashid" scroll={false}>
      Disables scrolling to the top
    </Link>
  )
}
```

使用 `router.push()` 或 `router.replace()`：

```jsx
// useRouter
import { useRouter } from 'next/navigation'

const router = useRouter()

router.push('/dashboard', { scroll: false })
```

### 粘性头部下的滚动偏移

因为 Next.js 在寻找滚动目标时会跳过粘性和固定定位的元素，导航后内容可能最终位于粘性头部后面。例如，如果你的布局有一个粘性头部：

**TypeScript**

```tsx title="app/layout.tsx" 
import './globals.css'

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body>
        <header className="sticky top-0 h-16 bg-white">
          {/* Navigation */}
        </header>
        {children}
      </body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/layout.js" 
import './globals.css'

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>
        <header className="sticky top-0 h-16 bg-white">
          {/* Navigation */}
        </header>
        {children}
      </body>
    </html>
  )
}
```

你可以通过滚动容器上的 [`scroll-padding-top`](https://developer.mozilla.org/en-US/docs/Web/CSS/scroll-padding-top) 来为其高度留出空间：

```css title="app/globals.css"
html {
  scroll-padding-top: 64px; /* Match the height of your sticky header */
}
```

这是一个偏移基于滚动的定位的浏览器 CSS 属性。每当 Next.js 使用原生 [`scrollIntoView()`](https://developer.mozilla.org/en-US/docs/Web/API/Element/scrollIntoView) API 时（包括哈希片段（`#id`）导航）它都会生效。或者，你也可以在单个目标元素上使用 [`scroll-margin-top`](https://developer.mozilla.org/en-US/docs/Web/CSS/scroll-margin-top)，而不是设置全局偏移。

### 在 Proxy 中预取链接

使用 [Proxy](../file-conventions/proxy.md) 进行身份验证或其他涉及将用户重写到不同页面的用途是很常见的。为了让 `<Link />` 组件正确处理通过 Proxy 重写的链接预取，你需要同时告诉 Next.js 要显示的 URL 和要预取的 URL。这是必要的，可以避免向 proxy 发起不必要的请求以获知要预取的正确路由。

例如，如果你想提供一个包含已认证视图和访客视图的 `/dashboard` 路由，可以在 Proxy 中添加以下内容，将用户重定向到正确的页面：

**TypeScript**

```ts title="proxy.ts" 
import { NextResponse } from 'next/server'
import type { NextRequest } from 'next/server'

export function proxy(request: NextRequest) {
  const nextUrl = request.nextUrl
  if (nextUrl.pathname === '/dashboard') {
    if (request.cookies.has('authToken')) {
      return NextResponse.rewrite(new URL('/auth/dashboard', request.url))
    } else {
      return NextResponse.rewrite(new URL('/public/dashboard', request.url))
    }
  }
}
```

**JavaScript**

```js title="proxy.js" 
import { NextResponse } from 'next/server'

export function proxy(request) {
  const nextUrl = request.nextUrl
  if (nextUrl.pathname === '/dashboard') {
    if (request.cookies.has('authToken')) {
      return NextResponse.rewrite(new URL('/auth/dashboard', request.url))
    } else {
      return NextResponse.rewrite(new URL('/public/dashboard', request.url))
    }
  }
}
```

在这种情况下，你需要在 `<Link />` 组件中使用以下代码：

**TypeScript**

```tsx title="app/page.tsx" 
'use client'

import Link from 'next/link'
import useIsAuthed from './hooks/useIsAuthed' // Your auth hook

export default function Page() {
  const isAuthed = useIsAuthed()
  const path = isAuthed ? '/auth/dashboard' : '/public/dashboard'
  return (
    <Link as="/dashboard" href={path}>
      Dashboard
    </Link>
  )
}
```

**JavaScript**

```jsx title="app/page.js" 
'use client'

import Link from 'next/link'
import useIsAuthed from './hooks/useIsAuthed' // Your auth hook

export default function Page() {
  const isAuthed = useIsAuthed()
  const path = isAuthed ? '/auth/dashboard' : '/public/dashboard'
  return (
    <Link as="/dashboard" href={path}>
      Dashboard
    </Link>
  )
}
```

### 阻止导航

当满足某些条件时（例如表单有未保存的更改），你可以使用 `onNavigate` prop 阻止导航。当你需要跨应用中的多个组件阻止导航（例如在编辑表单时阻止从任何链接进行导航）时，React Context 提供了一种干净的方式来共享此阻止状态。首先，创建一个用于跟踪导航阻止状态的 context：

**TypeScript**

```tsx title="app/contexts/navigation-blocker.tsx" 
'use client'

import { createContext, useState, useContext } from 'react'

interface NavigationBlockerContextType {
  isBlocked: boolean
  setIsBlocked: (isBlocked: boolean) => void
}

export const NavigationBlockerContext =
  createContext<NavigationBlockerContextType>({
    isBlocked: false,
    setIsBlocked: () => {},
  })

export function NavigationBlockerProvider({
  children,
}: {
  children: React.ReactNode
}) {
  const [isBlocked, setIsBlocked] = useState(false)

  return (
    <NavigationBlockerContext.Provider value={{ isBlocked, setIsBlocked }}>
      {children}
    </NavigationBlockerContext.Provider>
  )
}

export function useNavigationBlocker() {
  return useContext(NavigationBlockerContext)
}
```

**JavaScript**

```jsx title="app/contexts/navigation-blocker.js" 
'use client'

import { createContext, useState, useContext } from 'react'

export const NavigationBlockerContext = createContext({
  isBlocked: false,
  setIsBlocked: () => {},
})

export function NavigationBlockerProvider({ children }) {
  const [isBlocked, setIsBlocked] = useState(false)

  return (
    <NavigationBlockerContext.Provider value={{ isBlocked, setIsBlocked }}>
      {children}
    </NavigationBlockerContext.Provider>
  )
}

export function useNavigationBlocker() {
  return useContext(NavigationBlockerContext)
}
```

创建一个使用该 context 的表单组件：

**TypeScript**

```tsx title="app/components/form.tsx" 
'use client'

import { useNavigationBlocker } from '../contexts/navigation-blocker'

export default function Form() {
  const { setIsBlocked } = useNavigationBlocker()

  return (
    <form
      onSubmit={(e) => {
        e.preventDefault()
        setIsBlocked(false)
      }}
      onChange={() => setIsBlocked(true)}
    >
      <input type="text" name="name" />
      <button type="submit">Save</button>
    </form>
  )
}
```

**JavaScript**

```jsx title="app/components/form.js" 
'use client'

import { useNavigationBlocker } from '../contexts/navigation-blocker'

export default function Form() {
  const { setIsBlocked } = useNavigationBlocker()

  return (
    <form
      onSubmit={(e) => {
        e.preventDefault()
        setIsBlocked(false)
      }}
      onChange={() => setIsBlocked(true)}
    >
      <input type="text" name="name" />
      <button type="submit">Save</button>
    </form>
  )
}
```

创建一个阻止导航的自定义 Link 组件：

**TypeScript**

```tsx title="app/components/custom-link.tsx" 
'use client'

import Link from 'next/link'
import { useNavigationBlocker } from '../contexts/navigation-blocker'

interface CustomLinkProps extends React.ComponentProps<typeof Link> {
  children: React.ReactNode
}

export function CustomLink({ children, ...props }: CustomLinkProps) {
  const { isBlocked } = useNavigationBlocker()

  return (
    <Link
      onNavigate={(e) => {
        if (
          isBlocked &&
          !window.confirm('You have unsaved changes. Leave anyway?')
        ) {
          e.preventDefault()
        }
      }}
      {...props}
    >
      {children}
    </Link>
  )
}
```

**JavaScript**

```jsx title="app/components/custom-link.js" 
'use client'

import Link from 'next/link'
import { useNavigationBlocker } from '../contexts/navigation-blocker'

export function CustomLink({ children, ...props }) {
  const { isBlocked } = useNavigationBlocker()

  return (
    <Link
      onNavigate={(e) => {
        if (
          isBlocked &&
          !window.confirm('You have unsaved changes. Leave anyway?')
        ) {
          e.preventDefault()
        }
      }}
      {...props}
    >
      {children}
    </Link>
  )
}
```

创建一个导航组件：

**TypeScript**

```tsx title="app/components/nav.tsx" 
'use client'

import { CustomLink as Link } from './custom-link'

export default function Nav() {
  return (
    <nav>
      <Link href="/">Home</Link>
      <Link href="/about">About</Link>
    </nav>
  )
}
```

**JavaScript**

```jsx title="app/components/nav.js" 
'use client'

import { CustomLink as Link } from './custom-link'

export default function Nav() {
  return (
    <nav>
      <Link href="/">Home</Link>
      <Link href="/about">About</Link>
    </nav>
  )
}
```

最后，在根布局中用 `NavigationBlockerProvider` 包裹你的应用，并在页面中使用这些组件：

**TypeScript**

```tsx title="app/layout.tsx" 
import { NavigationBlockerProvider } from './contexts/navigation-blocker'

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body>
        <NavigationBlockerProvider>{children}</NavigationBlockerProvider>
      </body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/layout.js" 
import { NavigationBlockerProvider } from './contexts/navigation-blocker'

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>
        <NavigationBlockerProvider>{children}</NavigationBlockerProvider>
      </body>
    </html>
  )
}
```

然后，在页面中使用 `Nav` 和 `Form` 组件：

**TypeScript**

```tsx title="app/page.tsx" 
import Nav from './components/nav'
import Form from './components/form'

export default function Page() {
  return (
    <div>
      <Nav />
      <main>
        <h1>Welcome to the Dashboard</h1>
        <Form />
      </main>
    </div>
  )
}
```

**JavaScript**

```jsx title="app/page.js" 
import Nav from './components/nav'
import Form from './components/form'

export default function Page() {
  return (
    <div>
      <Nav />
      <main>
        <h1>Welcome to the Dashboard</h1>
        <Form />
      </main>
    </div>
  )
}
```

当用户在表单有未保存更改时尝试通过 `CustomLink` 离开，会提示其确认后再离开。

### 链接到路由处理器和下载

`<Link>` 假定 `href` 指向一个页面。当它指向[路由处理器](../file-conventions/route.md)时，Next.js 可能在[预取](#prefetch)期间以及点击导航之前请求该 URL，从而运行该处理器。对于文件下载，这可能导致处理器被运行多次。对于有副作用的处理器（例如登出），副作用可能发生在用户点击之前。

对于路由处理器、文件下载以及其他不是页面的 URL，请使用普通的 `<a>` 元素：

**TypeScript**

```tsx title="app/page.tsx" 
export default function Page() {
  return (
    <a href="/reports/export" download>
      Download CSV
    </a>
  )
}
```

**JavaScript**

```jsx title="app/page.js" 
export default function Page() {
  return (
    <a href="/reports/export" download>
      Download CSV
    </a>
  )
}
```

> **Good to know:**
>
> - 如果 `<Link>` 带有 `download` 属性，点击它会跳过客户端导航，让浏览器下载文件。
> - 用于 `GET` 请求的路由处理器应当能够安全地在任何时候运行。对于登出之类的操作，请使用 `POST` 请求，例如从表单调用的[服务器操作](../../getting-started/mutating-data.md)。

## 版本历史

| 版本      | 变更                                                                                                                                                                         |
| --------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `v16.5.0` | 在 App Router 中为 `prefetch` 添加 `"shell"`、`"prefetch"` 和 `"navigation"` 值。                                                                                            |
| `v16.2.0` | 添加 `transitionTypes` prop。                                                                                                                                                |
| `v15.4.0` | 添加 `auto` 作为默认 `prefetch` 行为的别名。                                                                                                                                 |
| `v15.3.0` | 添加 `onNavigate` API                                                                                                                                                        |
| `v13.0.0` | 不再需要子 `<a>` 标签。提供了 [codemod](../../guides/upgrading/codemods.md#remove-a-tags-from-link-components) 来自动更新你的代码库。                                       |
| `v10.0.0` | 指向动态路由的 `href` props 会被自动解析，不再需要 `as` prop。                                                                                                               |
| `v8.0.0`  | 改进预取性能。                                                                                                                                                               |
| `v1.0.0`  | 引入 `next/link`。                                                                                                                                                           |
