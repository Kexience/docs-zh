---
source_url: https://nextjs.org/docs/app/api-reference/functions/use-selected-layout-segment
source_hash: sha256:09225be5184d0b160c7fee23b8193bd16019c71b5e2c805a60be6113b9729242
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# useSelectedLayoutSegment

`useSelectedLayoutSegment` 是一个**客户端组件**钩子，让你读取调用它的布局**下一层**的活跃路由段。

它适用于导航 UI，例如父布局中的标签页根据活跃的子段改变样式。

**TypeScript**

```tsx title="app/example-client-component.tsx" 
'use client'

import { useSelectedLayoutSegment } from 'next/navigation'

export default function ExampleClientComponent() {
  const segment = useSelectedLayoutSegment()

  return <p>Active segment: {segment}</p>
}
```

**JavaScript**

```jsx title="app/example-client-component.js" 
'use client'

import { useSelectedLayoutSegment } from 'next/navigation'

export default function ExampleClientComponent() {
  const segment = useSelectedLayoutSegment()

  return <p>Active segment: {segment}</p>
}
```

> **Good to know:**
>
> - 由于 `useSelectedLayoutSegment` 是[客户端组件](../../getting-started/server-and-client-components.md)钩子，而布局默认是[服务器组件](../../getting-started/server-and-client-components.md)，因此 `useSelectedLayoutSegment` 通常通过导入布局的客户端组件来调用。
> - `useSelectedLayoutSegment` 只返回下一层的段。要返回所有活跃段，参见 [`useSelectedLayoutSegments`](./use-selected-layout-segments.md)
> - 对于[捕获所有段](../file-conventions/dynamic-routes.md#catch-all-segments)路由，匹配的段会作为单个拼接后的字符串返回。例如，给定 `app/blog/[...slug]/page.js`，访问 `/blog/a/b/c` 时从 `app/blog/layout.js` 调用会返回 `'a/b/c'`。

## 参数

```tsx
const segment = useSelectedLayoutSegment(parallelRouteKey?: string)
```

`useSelectedLayoutSegment` *可选*接受一个 [`parallelRouteKey`](../file-conventions/parallel-routes.md#with-useselectedlayoutsegments)，让你读取该插槽内的活跃路由段。

## 返回值

`useSelectedLayoutSegment` 返回活跃段的字符串，如果不存在则返回 `null`。

例如，给定下面的布局和 URL，返回的段将是：

| 布局 | 访问的 URL | 返回的段 |
| ------------------------- | ------------------------------ | ---------------- |
| `app/layout.js`           | `/`                            | `null`           |
| `app/layout.js`           | `/dashboard`                   | `'dashboard'`    |
| `app/dashboard/layout.js` | `/dashboard`                   | `null`           |
| `app/dashboard/layout.js` | `/dashboard/settings`          | `'settings'`     |
| `app/dashboard/layout.js` | `/dashboard/analytics`         | `'analytics'`    |
| `app/dashboard/layout.js` | `/dashboard/analytics/monthly` | `'analytics'`    |

对于捕获所有路由（`[...slug]`），返回的段包含所有匹配的路径段，拼接为一个字符串：

| 布局 | 访问的 URL | 返回的段 |
| -------------------- | ------------- | ---------------- |
| `app/blog/layout.js` | `/blog/a/b/c` | `'a/b/c'`        |

## 行为

### Cache Components

启用 [`cacheComponents`](../config/next-config-js/cacheComponents.md) 时，`useSelectedLayoutSegment` 可能需要一个 [`Suspense`](https://react.dev/reference/react/Suspense) 边界。这取决于活跃段能否在预渲染期间解析。

- **静态路由以及使用 [`generateStaticParams`](./generate-static-params.md) 的路由**：每个路由段（包括动态参数）在构建时都是已知的。活跃段可以在预渲染期间解析，因此 `useSelectedLayoutSegment` 在服务端解析，不需要 `Suspense` 边界。
- **带有 `generateStaticParams` 未覆盖的动态参数的路由**：该参数是[回退参数](./generate-static-params.md#all-paths-at-build-time)，要到请求时才已知。活跃段无法在预渲染期间解析，因此 `useSelectedLayoutSegment` 会挂起。请用 `Suspense` 边界包裹该组件（或其父组件），以便在预渲染期间渲染其回退内容；否则构建会失败。

即使调用 `useSelectedLayoutSegment` 的组件本身是静态的，这也同样适用。例如，在父布局中渲染的标签栏，在其下方任何具有未知动态参数的页面上都会挂起。为了让布局的其余部分保持预渲染，请用带回退内容的 `Suspense` 边界包裹调用 `useSelectedLayoutSegment` 的组件（或其父组件）。

关于完整的修复选项和取舍，参见 [Next.js 在 Suspense 之外的客户端组件中遇到了 URL 数据](https://nextjs.org/docs/messages/blocking-prerender-client-hook)。

## 示例

### 创建活跃链接组件

你可以使用 `useSelectedLayoutSegment` 创建一个活跃链接组件，根据活跃段改变样式。例如，博客侧边栏中的精选文章列表：

**TypeScript**

```tsx title="app/blog/blog-nav-link.tsx" 
'use client'

import Link from 'next/link'
import { useSelectedLayoutSegment } from 'next/navigation'

// This *client* component will be imported into a blog layout
export default function BlogNavLink({
  slug,
  children,
}: {
  slug: string
  children: React.ReactNode
}) {
  // Navigating to `/blog/hello-world` will return 'hello-world'
  // for the selected layout segment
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
// Import the Client Component into a parent Layout (Server Component)
import BlogNavLink from './blog-nav-link'
import getFeaturedPosts from './get-featured-posts'

export default async function Layout({
  children,
}: {
  children: React.ReactNode
}) {
  const featuredPosts = await getFeaturedPosts()
  return (
    <div>
      {featuredPosts.map((post) => (
        <div key={post.id}>
          <BlogNavLink slug={post.slug}>{post.title}</BlogNavLink>
        </div>
      ))}
      <div>{children}</div>
    </div>
  )
}
```

**JavaScript**

```jsx title="app/blog/blog-nav-link.js" 
'use client'

import Link from 'next/link'
import { useSelectedLayoutSegment } from 'next/navigation'

// This *client* component will be imported into a blog layout
export default function BlogNavLink({ slug, children }) {
  // Navigating to `/blog/hello-world` will return 'hello-world'
  // for the selected layout segment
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

```jsx title="app/blog/layout.js" 
// Import the Client Component into a parent Layout (Server Component)
import BlogNavLink from './blog-nav-link'
import getFeaturedPosts from './get-featured-posts'

export default async function Layout({ children }) {
  const featuredPosts = await getFeaturedPosts()
  return (
    <div>
      {featuredPosts.map((post) => (
        <div key={post.id}>
          <BlogNavLink slug={post.slug}>{post.title}</BlogNavLink>
        </div>
      ))}
      <div>{children}</div>
    </div>
  )
}
```

## 版本历史

| 版本 | 变更 |
| --------- | -------------------------------------- |
| `v13.0.0` | `useSelectedLayoutSegment` introduced. |
