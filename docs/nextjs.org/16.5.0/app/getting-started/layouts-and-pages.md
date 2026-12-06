---
source_url: https://nextjs.org/docs/app/getting-started/layouts-and-pages
source_hash: sha256:4e8e4901afb16bf9824df3da3e213d220cb068ae01d059e9205307e3fa041b4e
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 布局与页面

Next.js 使用**基于文件系统的路由**，这意味着你可以用文件夹和文件来定义路由。本页将引导你了解如何创建布局和页面，以及在它们之间建立链接。

## 创建页面

**页面**是在特定路由上渲染的 UI。要创建页面，请在 `app` 目录中添加一个 [`page` 文件](../api-reference/file-conventions/page.md)并默认导出一个 React 组件。例如，要创建一个首页（`/`）：

![page.js 特殊文件](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/page-special-file.png)

**TypeScript**

```tsx title="app/page.tsx" 
export default function Page() {
  return <h1>Hello Next.js!</h1>
}
```

**JavaScript**

```jsx title="app/page.js" 
export default function Page() {
  return <h1>Hello Next.js!</h1>
}
```

## 创建布局

布局是在多个页面之间**共享**的 UI。导航时，布局会保留状态、保持可交互，并且不会重新渲染。

你可以从 [`layout` 文件](../api-reference/file-conventions/layout.md)默认导出一个 React 组件来定义布局。该组件应接受一个 `children` prop，它可以是页面或另一个[布局](#nesting-layouts)。

例如，要创建一个以首页为子级的布局，请在 `app` 目录中添加一个 `layout` 文件：

![layout.js 特殊文件](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/layout-special-file.png)

**TypeScript**

```tsx title="app/layout.tsx" 
export default function DashboardLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body>
        {/* Layout UI */}
        {/* Place children where you want to render a page or nested layout */}
        <main>{children}</main>
      </body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/layout.js" 
export default function DashboardLayout({ children }) {
  return (
    <html lang="en">
      <body>
        {/* Layout UI */}
        {/* Place children where you want to render a page or nested layout */}
        <main>{children}</main>
      </body>
    </html>
  )
}
```

上面的布局被称为[根布局](../api-reference/file-conventions/layout.md#root-layout)，因为它定义在 `app` 目录的根下。根布局是**必需的**，并且必须包含 `html` 和 `body` 标签。

## 创建嵌套路由

嵌套路由是由多个 URL 段组成的路由。例如，`/blog/[slug]` 路由由三个段组成：

- `/`（根段）
- `blog`（段）
- `[slug]`（叶段）

在 Next.js 中：

- **文件夹**用于定义映射到 URL 段的路由段。
- **文件**（如 `page` 和 `layout`）用于创建为某个段展示的 UI。

要创建嵌套路由，你可以将文件夹相互嵌套。例如，要为 `/blog` 添加路由，请在 `app` 目录中创建一个名为 `blog` 的文件夹。然后，为了让 `/blog` 可公开访问，添加一个 `page.tsx` 文件：

![展示 blog 文件夹和 page.js 文件的文件层级](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/blog-nested-route.png)

**TypeScript**

```tsx title="app/blog/page.tsx" 
// Dummy imports
import { getPosts } from '@/lib/posts'
import { Post } from '@/ui/post'

export default async function Page() {
  const posts = await getPosts()

  return (
    <ul>
      {posts.map((post) => (
        <Post key={post.id} post={post} />
      ))}
    </ul>
  )
}
```

**JavaScript**

```jsx title="app/blog/page.js" 
// Dummy imports
import { getPosts } from '@/lib/posts'
import { Post } from '@/ui/post'

export default async function Page() {
  const posts = await getPosts()

  return (
    <ul>
      {posts.map((post) => (
        <Post key={post.id} post={post} />
      ))}
    </ul>
  )
}
```

你可以继续嵌套文件夹来创建嵌套路由。例如，要为某篇博客文章创建路由，请在 `blog` 内创建一个新的 `[slug]` 文件夹并添加一个 `page` 文件：

![展示包含嵌套 slug 文件夹的 blog 文件夹和 page.js 文件的文件层级](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/blog-post-nested-route.png)

**TypeScript**

```tsx title="app/blog/[slug]/page.tsx" 
export function generateStaticParams() {}

export default function Page() {
  return <h1>Hello, Blog Post Page!</h1>
}
```

**JavaScript**

```jsx title="app/blog/[slug]/page.js" 
export function generateStaticParams() {}

export default function Page() {
  return <h1>Hello, Blog Post Page!</h1>
}
```

将文件夹名用方括号包裹（例如 `[slug]`）会创建一个[动态路由段](../api-reference/file-conventions/dynamic-routes.md)，用于从数据生成多个页面，例如博客文章、商品页面等。

## 嵌套布局

默认情况下，文件夹层级中的布局也会嵌套，这意味着它们会通过 `children` prop 包裹子布局。你可以通过在特定路由段（文件夹）内添加 `layout` 来嵌套布局。

例如，要为 `/blog` 路由创建布局，请在 `blog` 文件夹内添加一个新的 `layout` 文件。

![展示根布局包裹 blog 布局的文件层级](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/nested-layouts.png)

**TypeScript**

```tsx title="app/blog/layout.tsx" 
export default function BlogLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return <section>{children}</section>
}
```

**JavaScript**

```jsx title="app/blog/layout.js" 
export default function BlogLayout({ children }) {
  return <section>{children}</section>
}
```

如果把上面的两个布局结合起来，根布局（`app/layout.js`）会包裹 blog 布局（`app/blog/layout.js`），而 blog 布局又会包裹博客页（`app/blog/page.js`）和博客文章页（`app/blog/[slug]/page.js`）。

## 创建动态段

[动态段](../api-reference/file-conventions/dynamic-routes.md)允许你创建从数据生成的路由。例如，你可以创建一个动态段来根据博客文章数据生成路由，而不必为每篇博客文章手动创建路由。

要创建动态段，请将段（文件夹）名用方括号包裹：`[segmentName]`。例如，在 `app/blog/[slug]/page.tsx` 路由中，`[slug]` 就是动态段。

**TypeScript**

```tsx title="app/blog/[slug]/page.tsx" 
export default async function BlogPostPage({
  params,
}: {
  params: Promise<{ slug: string }>
}) {
  const { slug } = await params
  const post = await getPost(slug)

  return (
    <div>
      <h1>{post.title}</h1>
      <p>{post.content}</p>
    </div>
  )
}
```

**JavaScript**

```jsx title="app/blog/[slug]/page.js" 
export default async function BlogPostPage({ params }) {
  const { slug } = await params
  const post = await getPost(slug)

  return (
    <div>
      <h1>{post.title}</h1>
      <p>{post.content}</p>
    </div>
  )
}
```

进一步了解[动态段](../api-reference/file-conventions/dynamic-routes.md)和 [`params`](../api-reference/file-conventions/page.md#params-optional) props。

[动态段内的嵌套布局](../api-reference/file-conventions/layout.md#params-optional)也可以访问 `params` props。

## 使用搜索参数渲染

在服务器组件**页面**中，你可以使用 [`searchParams`](../api-reference/file-conventions/page.md#searchparams-optional) prop 访问搜索参数：

**TypeScript**

```tsx title="app/page.tsx" 
export default async function Page({
  searchParams,
}: {
  searchParams: Promise<{ [key: string]: string | string[] | undefined }>
}) {
  const filters = (await searchParams).filters
}
```

**JavaScript**

```jsx title="app/page.jsx" 
export default async function Page({ searchParams }) {
  const filters = (await searchParams).filters
}
```

使用 `searchParams` 会让你的页面进入[**动态渲染**](../glossary.md#dynamic-rendering)，因为它需要传入请求来读取搜索参数。

客户端组件可以使用 [`useSearchParams`](../api-reference/functions/use-search-params.md) Hook 读取搜索参数。

进一步了解 `useSearchParams` 在[预渲染](../api-reference/functions/use-search-params.md#prerendering)和[动态渲染](../api-reference/functions/use-search-params.md#dynamic-rendering)路由中的用法。

### 该用哪个以及何时使用

- 当你需要搜索参数来**为页面加载数据**时（例如分页、从数据库过滤），使用 `searchParams` prop。
- 当搜索参数**仅在客户端**使用时（例如过滤已通过 props 加载的列表），使用 `useSearchParams`。
- 作为一个小优化，你可以在**回调或事件处理器**中使用 `new URLSearchParams(window.location.search)` 读取搜索参数，而不会触发重新渲染。

## 在页面之间建立链接

你可以使用 [`<Link>` 组件](../api-reference/components/link.md)在路由之间导航。`<Link>` 是 Next.js 内置的组件，它扩展了 HTML 的 `<a>` 标签，提供[预取](./linking-and-navigating.md#prefetching)和[客户端导航](./linking-and-navigating.md#client-side-transitions)。

例如，要生成博客文章列表，请从 `next/link` 导入 `<Link>` 并向组件传入 `href` prop：

**TypeScript**

```tsx highlight={1,2,11} title="app/ui/post.tsx" 
import Link from 'next/link'
import { getPosts } from '@/lib/posts'

export default async function Posts() {
  const posts = await getPosts()

  return (
    <ul>
      {posts.map((post) => (
        <li key={post.slug}>
          <Link href={`/blog/${post.slug}`}>{post.title}</Link>
        </li>
      ))}
    </ul>
  )
}
```

**JavaScript**

```jsx highlight={1,2,11} title="app/ui/post.js" 
import Link from 'next/link'
import { getPosts } from '@/lib/posts'

export default async function Posts() {
  const posts = await getPosts()

  return (
    <ul>
      {posts.map((post) => (
        <li key={post.slug}>
          <Link href={`/blog/${post.slug}`}>{post.title}</Link>
        </li>
      ))}
    </ul>
  )
}
```

> **Good to know:**
>
> `<Link>` 是在 Next.js 中在路由之间导航的主要方式。你也可以使用 [`useRouter` Hook](../api-reference/functions/use-router.md)进行更高级的导航。

## 路由 Props 辅助类型

Next.js 提供实用类型，可从你的路由结构推断 `params` 和命名插槽：

- [**PageProps**](../api-reference/file-conventions/page.md#page-props-helper)：`page` 组件的 props，包括 `params` 和 `searchParams`。
- [**LayoutProps**](../api-reference/file-conventions/layout.md#layout-props-helper)：`layout` 组件的 props，包括 `children` 以及任何命名插槽（例如 `@analytics` 这类文件夹）。

这些是全局可用的辅助类型，在运行 `next dev`、`next build` 或 [`next typegen`](../api-reference/cli/next.md#next-typegen-options) 时生成。

```tsx title="app/blog/[slug]/page.tsx"
export default async function Page(props: PageProps<'/blog/[slug]'>) {
  const { slug } = await props.params
  return <h1>Blog post: {slug}</h1>
}
```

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
> - 静态路由会将 `params` 解析为 `{}`。
> - `PageProps`、`LayoutProps` 是全局辅助类型——无需导入。
> - 类型在 `next dev`、`next build` 或 `next typegen` 期间生成。

## API 参考

阅读 API 参考，进一步了解本页提到的功能。

- [链接与导航](./linking-and-navigating.md)：了解内置导航优化的工作原理，包括预取、预渲染和客户端导航，以及如何针对动态路由和慢速网络优化导航。
- [layout.js](../api-reference/file-conventions/layout.md)：layout.js 文件的 API 参考。
- [page.js](../api-reference/file-conventions/page.md)：page.js 文件的 API 参考。
- [Link 组件](../api-reference/components/link.md)：使用内置的 `next/link` 组件实现快速的客户端导航。
- [动态段](../api-reference/file-conventions/dynamic-routes.md)：使用动态段读取 URL 路径参数并从动态数据生成路由。
