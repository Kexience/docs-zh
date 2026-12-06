---
source_url: https://nextjs.org/docs/app/api-reference/file-conventions/layout
source_hash: sha256:02f16ef1e6b879965e5dbb5a5d894c2a8bf46fa0f84f6ace96dc72624fd96bcf
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# layout.js

`layout` 文件用于在 Next.js 应用中定义布局。

**TypeScript**

```tsx title="app/dashboard/layout.tsx" 
export default function DashboardLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return <section>{children}</section>
}
```

**JavaScript**

```jsx title="app/dashboard/layout.js" 
export default function DashboardLayout({ children }) {
  return <section>{children}</section>
}
```

在[组件层级](../../getting-started/project-structure.md#component-hierarchy)中，`layout.js` 是某个路由段中最外层的组件。它包裹 `template.js`、`error.js`、`loading.js`、`not-found.js` 和 `page.js`。

**根布局**是根 `app` 目录中最顶层的布局。它用于定义 `<html>` 和 `<body>` 标签以及其他全局共享的 UI。

**TypeScript**

```tsx title="app/layout.tsx" 
export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/layout.js" 
export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}
```

## 参考

### Props

#### `children`（必需）

布局组件应当接收并使用 `children` prop。渲染期间，`children` 会被填入该布局所包裹的路由段。这些主要是子级[布局](./layout.md)（如果存在）或[页面](./page.md)的组件，但在适用时也可能是其他特殊文件，例如[加载](./loading.md)或[错误](../../getting-started/error-handling.md)。

#### `params`（可选）

一个 promise，解析为一个包含[动态路由参数](./dynamic-routes.md)对象的对象，其范围从根段一直到该布局。

**TypeScript**

```tsx title="app/dashboard/[team]/layout.tsx" 
export default async function Layout({
  children,
  params,
}: {
  children: React.ReactNode
  params: Promise<{ team: string }>
}) {
  const { team } = await params
}
```

**JavaScript**

```jsx title="app/dashboard/[team]/layout.js" 
export default async function Layout({ children, params }) {
  const { team } = await params
}
```

| 示例路由                          | URL            | `params`                           |
| --------------------------------- | -------------- | ---------------------------------- |
| `app/dashboard/[team]/layout.js`  | `/dashboard/1` | `Promise<{ team: '1' }>`           |
| `app/shop/[tag]/[item]/layout.js` | `/shop/1/2`    | `Promise<{ tag: '1', item: '2' }>` |
| `app/blog/[...slug]/layout.js`    | `/blog/1/2`    | `Promise<{ slug: ['1', '2'] }>`    |

- 由于 `params` prop 是一个 promise，你必须使用 `async/await` 或 React 的 [`use`](https://react.dev/reference/react/use) 函数来访问这些值。
  - 在 14 及更早版本中，`params` 是同步 prop。为了帮助向后兼容，在 Next.js 15 中你仍可以同步访问它，但这一行为将在未来废弃。

### 布局 Props 辅助类型

你可以用 `LayoutProps` 为布局标注类型，从而获得强类型的 `params`，以及根据目录结构推断出的命名插槽。`LayoutProps` 是全局可用的辅助类型。

```tsx title="app/dashboard/layout.tsx"
export default function Layout(props: LayoutProps<'/dashboard'>) {
  return (
    <section>
      {props.children}
      {/* If you have app/dashboard/@analytics, it appears as a typed slot: */}
      {/* {props.analytics} */}
    </section>
  )
}
```

> **Good to know:**
>
> - 类型在 `next dev`、`next build` 或 `next typegen` 期间生成。
> - 类型生成后，`LayoutProps` 辅助类型即全局可用，无需导入。
> - 路由字面量不包含[路由组](./route-groups.md)文件夹。`app/(marketing)/layout.tsx` 处的布局应写作 `LayoutProps<'/'>`，`app/dashboard/(details)/layout.tsx` 处的布局应写作 `LayoutProps<'/dashboard'>`。

### 根布局

`app` 目录**必须**包含一个**根布局**，即根 `app` 目录中最顶层的布局。通常根布局是 `app/layout.js`。

**TypeScript**

```tsx title="app/layout.tsx" 
export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html>
      <body>{children}</body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/layout.js" 
export default function RootLayout({ children }) {
  return (
    <html>
      <body>{children}</body>
    </html>
  )
}
```

- 根布局**必须**定义 `<html>` 和 `<body>` 标签。
  - 你**不应**手动向根布局添加 `<title>` 和 `<meta>` 这类 `<head>` 标签。而应使用 [Metadata API](../../getting-started/metadata-and-og-images.md)，它会自动处理流式渲染、`<head>` 元素去重等高级需求。
- 你可以创建**多个根布局**。任何上方没有 `layout.js` 的布局都是根布局。两种常见做法：
  - 使用[路由组](./route-groups.md)，例如 `app/(shop)/layout.js` 和 `app/(marketing)/layout.js`
  - 省略 `app/layout.js`，让 `app/dashboard/layout.js` 和 `app/blog/layout.js` 这类子目录中的布局各自成为其所在目录的根布局。
  - **跨多个根布局**导航会触发**整页加载**（而非客户端导航）。
- 根布局可以位于**动态段**之下，例如用 `app/[lang]/layout.js` 实现[国际化](../../guides/internationalization.md)时。根布局之前的动态段是**根参数**，可以通过 [`next/root-params`](../functions/next-root-params.md) 在任何服务器组件中读取。

## 注意事项

### 请求对象

布局在导航期间会在客户端缓存，以避免不必要的服务器请求。

[布局](./layout.md)不会重新渲染。它们可以被缓存并复用，从而在页面之间导航时避免不必要的计算。通过限制布局访问原始请求，Next.js 可以防止在布局内执行可能缓慢或昂贵的用户代码，这类代码会负面影响性能。

要访问请求对象，你可以在[服务器组件](../../getting-started/server-and-client-components.md)和函数中使用 [`headers`](../functions/headers.md) 和 [`cookies`](../functions/cookies.md) API。

**TypeScript**

```tsx title="app/shop/layout.tsx" 
import { cookies } from 'next/headers'

export default async function Layout({ children }) {
  const cookieStore = await cookies()
  const theme = cookieStore.get('theme')
  return '...'
}
```

**JavaScript**

```jsx title="app/shop/layout.js" 
import { cookies } from 'next/headers'

export default async function Layout({ children }) {
  const cookieStore = await cookies()
  const theme = cookieStore.get('theme')
  return '...'
}
```

### 查询参数

布局在导航时不会重新渲染，因此无法访问搜索参数，否则这些参数会变得过期。

要访问更新后的查询参数，你可以使用页面的 [`searchParams`](./page.md#searchparams-optional) prop，或者在客户端组件中用 [`useSearchParams`](../functions/use-search-params.md) hook 读取。由于客户端组件在导航时会重新渲染，它们能访问最新的查询参数。

**TypeScript**

```tsx title="app/ui/search.tsx" 
'use client'

import { useSearchParams } from 'next/navigation'

export default function Search() {
  const searchParams = useSearchParams()

  const search = searchParams.get('search')

  return '...'
}
```

```tsx title="app/shop/layout.tsx" 
import Search from '@/app/ui/search'

export default function Layout({ children }) {
  return (
    <>
      <Search />
      {children}
    </>
  )
}
```

**JavaScript**

```jsx title="app/ui/search.js" 
'use client'

import { useSearchParams } from 'next/navigation'

export default function Search() {
  const searchParams = useSearchParams()

  const search = searchParams.get('search')

  return '...'
}
```

```jsx title="app/shop/layout.js" 
import Search from '@/app/ui/search'

export default function Layout({ children }) {
  return (
    <>
      <Search />
      {children}
    </>
  )
}
```

### 路径名

布局在导航时不会重新渲染，因此不会访问路径名，否则路径名会变得过期。

要访问当前路径名，你可以在客户端组件中用 [`usePathname`](../functions/use-pathname.md) hook 读取。由于客户端组件在导航期间会重新渲染，它们能访问最新的路径名。

**TypeScript**

```tsx title="app/ui/breadcrumbs.tsx" 
'use client'

import { usePathname } from 'next/navigation'

// Simplified breadcrumbs logic
export default function Breadcrumbs() {
  const pathname = usePathname()
  const segments = pathname.split('/')

  return (
    <nav>
      {segments.map((segment, index) => (
        <span key={index}>
          {' > '}
          {segment}
        </span>
      ))}
    </nav>
  )
}
```

```tsx title="app/docs/layout.tsx" 
import { Breadcrumbs } from '@/app/ui/Breadcrumbs'

export default function Layout({ children }) {
  return (
    <>
      <Breadcrumbs />
      <main>{children}</main>
    </>
  )
}
```

**JavaScript**

```jsx title="app/ui/breadcrumbs.js" 
'use client'

import { usePathname } from 'next/navigation'

// Simplified breadcrumbs logic
export default function Breadcrumbs() {
  const pathname = usePathname()
  const segments = pathname.split('/')

  return (
    <nav>
      {segments.map((segment, index) => (
        <span key={index}>
          {' > '}
          {segment}
        </span>
      ))}
    </nav>
  )
}
```

```jsx title="app/docs/layout.js" 
import { Breadcrumbs } from '@/app/ui/Breadcrumbs'

export default function Layout({ children }) {
  return (
    <>
      <Breadcrumbs />
      <main>{children}</main>
    </>
  )
}
```

### 与 `loading.js` 的交互

由于在[组件层级](../../getting-started/project-structure.md#component-hierarchy)中 `loading.js` 位于 `layout.js` 之下，它无法为布局自身中未缓存或运行时的数据访问（例如调用 [`cookies()`](../functions/cookies.md)、[`headers()`](../functions/headers.md)，或执行未缓存的 fetch）显示 fallback。

具体行为取决于是否启用了[缓存组件](../../getting-started/caching.md)：

- **未启用缓存组件：** 导航会一直阻塞到布局渲染完成，`loading.js` 的 fallback 不会显示。
- **启用缓存组件：** `loading.js` 被视为普通的 `<Suspense>` 边界，而不再是特殊的预取标记。布局中未缓存或运行时的数据访问必须显式包裹在自己的 `<Suspense>` 边界中，否则 Next.js 会在构建时通过错误给出指引。静态外壳会立即流式输出，未缓存的内容在解析完成后替换进来。

在两种情况下，要确保即时导航，可以：

- 在布局中用带 fallback 的 `<Suspense>` 边界包裹运行时数据访问。
- 把未缓存的数据获取从 `layout.js` 移到 `page.js`，这样 `loading.js` 就能显示 fallback。

**TypeScript**

```tsx highlight={8-10} title="app/dashboard/layout.tsx" 
import { Suspense } from 'react'
import { NavSkeleton } from './nav-skeleton'
import { DashboardNav } from './dashboard-nav'

export default function Layout({ children }: { children: React.ReactNode }) {
  return (
    <>
      <Suspense fallback={<NavSkeleton />}>
        <DashboardNav />
      </Suspense>
      <main>{children}</main>
    </>
  )
}
```

**JavaScript**

```jsx highlight={8-10} title="app/dashboard/layout.js" 
import { Suspense } from 'react'
import { NavSkeleton } from './nav-skeleton'
import { DashboardNav } from './dashboard-nav'

export default function Layout({ children }) {
  return (
    <>
      <Suspense fallback={<NavSkeleton />}>
        <DashboardNav />
      </Suspense>
      <main>{children}</main>
    </>
  )
}
```

### 获取数据

布局无法向 `children` 传递数据。不过，你可以在一个路由中多次获取相同的数据，并使用 React 的 [`cache`](https://react.dev/reference/react/cache) 去重请求，而不影响性能。

另外，在 Next.js 中使用 [`fetch`](../functions/fetch.md)时，请求会自动去重。

**TypeScript**

```tsx title="app/lib/data.ts" 
export async function getUser(id: string) {
  const res = await fetch(`https://.../users/${id}`)
  return res.json()
}
```

```tsx title="app/dashboard/layout.tsx" 
import { getUser } from '@/app/lib/data'
import { UserName } from '@/app/ui/user-name'

export default async function Layout({ children }) {
  const user = await getUser('1')

  return (
    <>
      <nav>
        {/* ... */}
        <UserName user={user.name} />
      </nav>
      {children}
    </>
  )
}
```

```tsx title="app/dashboard/page.tsx" 
import { getUser } from '@/app/lib/data'
import { UserName } from '@/app/ui/user-name'

export default async function Page() {
  const user = await getUser('1')

  return (
    <div>
      <h1>Welcome {user.name}</h1>
    </div>
  )
}
```

**JavaScript**

```jsx title="app/dashboard/layout.js" 
import { getUser } from '@/app/lib/data'
import { UserName } from '@/app/ui/user-name'

export default async function Layout({ children }) {
  const user = await getUser('1')

  return (
    <>
      <nav>
        {/* ... */}
        <UserName user={user.name} />
      </nav>
      {children}
    </>
  )
}
```

```jsx title="app/dashboard/page.js" 
import { getUser } from '@/app/lib/data'
import { UserName } from '@/app/ui/user-name'

export default async function Page() {
  const user = await getUser('1')

  return (
    <div>
      <h1>Welcome {user.name}</h1>
    </div>
  )
}
```

### 访问子级段

布局无法访问自身之下的路由段。要访问所有路由段，你可以在客户端组件中使用 [`useSelectedLayoutSegment`](../functions/use-selected-layout-segment.md) 或 [`useSelectedLayoutSegments`](../functions/use-selected-layout-segments.md)。

**TypeScript**

```tsx title="app/ui/nav-link.tsx" 
'use client'

import Link from 'next/link'
import { useSelectedLayoutSegment } from 'next/navigation'

export default function NavLink({
  slug,
  children,
}: {
  slug: string
  children: React.ReactNode
}) {
  const segment = useSelectedLayoutSegment()
  const isActive = slug === segment

  return (
    <Link
      href={`/blog/${slug}`}
      // Change style depending on whether the link is active
      style={{ fontWeight: isActive ? 'bold' : 'normal' }}
    >
      {children}
    </Link>
  )
}
```

```tsx title="app/blog/layout.tsx" 
import NavLink from '@/app/ui/nav-link'
import getPosts from './get-posts'

export default async function Layout({
  children,
}: {
  children: React.ReactNode
}) {
  const featuredPosts = await getPosts()
  return (
    <div>
      {featuredPosts.map((post) => (
        <div key={post.id}>
          <NavLink slug={post.slug}>{post.title}</NavLink>
        </div>
      ))}
      <div>{children}</div>
    </div>
  )
}
```

**JavaScript**

```jsx title="app/ui/nav-link.js" 
'use client'

import Link from 'next/link'
import { useSelectedLayoutSegment } from 'next/navigation'

export default function NavLink({ slug, children }) {
  const segment = useSelectedLayoutSegment()
  const isActive = slug === segment

  return (
    <Link
      href={`/blog/${slug}`}
      style={{ fontWeight: isActive ? 'bold' : 'normal' }}
    >
      {children}
    </Link>
  )
}
```

```jsx title="app/blog/layout.js" 
import NavLink from '@/app/ui/nav-link'
import getPosts from './get-posts'

export default async function Layout({ children }) {
  const featuredPosts = await getPosts()
  return (
    <div>
      {featuredPosts.map((post) => (
        <div key={post.id}>
          <NavLink slug={post.slug}>{post.title}</NavLink>
        </div>
      ))}
      <div>{children}</div>
    </div>
  )
}
```

## 示例

### 元数据

你可以使用 [`metadata` 对象](../functions/generate-metadata.md#the-metadata-object)或 [`generateMetadata` 函数](../functions/generate-metadata.md#generatemetadata-function)修改 `title`、`meta` 这类 `<head>` HTML 元素。

**TypeScript**

```tsx title="app/layout.tsx" 
import type { Metadata } from 'next'

export const metadata: Metadata = {
  title: 'Next.js',
}

export default function Layout({ children }: { children: React.ReactNode }) {
  return '...'
}
```

**JavaScript**

```jsx title="app/layout.js" 
export const metadata = {
  title: 'Next.js',
}

export default function Layout({ children }) {
  return '...'
}
```

> **Good to know:**
>
> 你**不应**手动向根布局添加 `<title>` 和 `<meta>` 这类 `<head>` 标签。而应使用 [Metadata API](../functions/generate-metadata.md)，它会自动处理流式渲染、`<head>` 元素去重等高级需求。

### 活跃的导航链接

你可以使用 [`usePathname`](../functions/use-pathname.md) hook 判断某个导航链接是否处于活跃状态。

由于 `usePathname` 是客户端 hook，你需要把导航链接抽到客户端组件中，再将其导入布局：

**TypeScript**

```tsx title="app/ui/nav-links.tsx" 
'use client'

import { usePathname } from 'next/navigation'
import Link from 'next/link'

export function NavLinks() {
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

```tsx title="app/layout.tsx" 
import { NavLinks } from '@/app/ui/nav-links'

export default function Layout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>
        <NavLinks />
        <main>{children}</main>
      </body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/ui/nav-links.js" 
'use client'

import { usePathname } from 'next/navigation'
import Link from 'next/link'

export function NavLinks() {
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

```jsx title="app/layout.js" 
import { NavLinks } from '@/app/ui/nav-links'

export default function Layout({ children }) {
  return (
    <html lang="en">
      <body>
        <NavLinks />
        <main>{children}</main>
      </body>
    </html>
  )
}
```

### 根据 `params` 显示内容

借助[动态路由段](./dynamic-routes.md)，你可以根据 `params` prop 显示或获取特定内容。

**TypeScript**

```tsx title="app/dashboard/layout.tsx" 
export default async function DashboardLayout({
  children,
  params,
}: {
  children: React.ReactNode
  params: Promise<{ team: string }>
}) {
  const { team } = await params

  return (
    <section>
      <header>
        <h1>Welcome to {team}'s Dashboard</h1>
      </header>
      <main>{children}</main>
    </section>
  )
}
```

**JavaScript**

```jsx title="app/dashboard/layout.js" 
export default async function DashboardLayout({ children, params }) {
  const { team } = await params

  return (
    <section>
      <header>
        <h1>Welcome to {team}'s Dashboard</h1>
      </header>
      <main>{children}</main>
    </section>
  )
}
```

### 在客户端组件中读取 `params`

要在客户端组件（不能是 `async`）中使用 `params`，你可以用 React 的 [`use`](https://react.dev/reference/react/use) 函数读取该 promise：

**TypeScript**

```tsx title="app/page.tsx" 
'use client'

import { use } from 'react'

export default function Page({
  params,
}: {
  params: Promise<{ slug: string }>
}) {
  const { slug } = use(params)
}
```

**JavaScript**

```js title="app/page.js" 
'use client'

import { use } from 'react'

export default function Page({ params }) {
  const { slug } = use(params)
}
```

## 版本历史

| 版本         | 变更                                                                   |
| ------------ | ---------------------------------------------------------------------- |
| `v15.0.0-RC` | `params` 现在是一个 promise。提供了[改造工具（codemod）](../../guides/upgrading/codemods.md#150)。 |
| `v13.0.0`    | 引入 `layout`。                                                        |
