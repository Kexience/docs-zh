---
source_url: https://nextjs.org/docs/app/api-reference/file-conventions/dynamic-routes
source_hash: sha256:271de435ccd2d9167dd7d7f0b84f6272193a40d0ec97c48a3bb06805c248f87a
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 动态路由段

URL 路径是一系列路径段。在 App Router 中，一个段可以是**静态**的（精确匹配的字面值）或**动态**的（从 URL 中捕获值的占位符）。当你事先不知道某个段的值时，可以定义动态段来根据动态数据创建路由。Next.js 会通过路径 `params` prop 将捕获的值传递给你的页面，这些值要么在请求时填充，要么在构建时预渲染。

> **Good to know:**
>
> 动态段常被称为 path params、route params 或 URL params。

## 约定

可以通过将文件夹名包裹在方括号中来创建动态段：`[folderName]`。例如，一个博客可以包含以下路由 `app/blog/[slug]/page.js`，其中 `[slug]` 是博客文章的动态段。

**TypeScript**

```tsx title="app/blog/[slug]/page.tsx" 
export default async function Page({
  params,
}: {
  params: Promise<{ slug: string }>
}) {
  const { slug } = await params
  return <div>My Post: {slug}</div>
}
```

**JavaScript**

```jsx title="app/blog/[slug]/page.js" 
export default async function Page({ params }) {
  const { slug } = await params
  return <div>My Post: {slug}</div>
}
```

动态段会作为 `params` prop 传递给 [`layout`](./layout.md)、[`page`](./page.md)、[`route`](./route.md) 和 [`generateMetadata`](../functions/generate-metadata.md#generatemetadata-function) 函数。

| 路由                      | 示例 URL    | `params`        |
| ------------------------- | ----------- | --------------- |
| `app/blog/[slug]/page.js` | `/blog/a`   | `{ slug: 'a' }` |
| `app/blog/[slug]/page.js` | `/blog/b`   | `{ slug: 'b' }` |
| `app/blog/[slug]/page.js` | `/blog/c`   | `{ slug: 'c' }` |

出现在[根布局](./layout.md#root-layout)之前的动态段是**根参数**，此外还可以通过 [`next/root-params`](../functions/next-root-params.md) 在任何服务器组件中读取它们。

### 在客户端组件中

在客户端组件**页面**中，可以使用 [`use`](https://react.dev/reference/react/use) API 访问来自 props 的动态段。

**TypeScript**

```tsx title="app/blog/[slug]/page.tsx" 
'use client'
import { use } from 'react'

export default function BlogPostPage({
  params,
}: {
  params: Promise<{ slug: string }>
}) {
  const { slug } = use(params)

  return (
    <div>
      <p>{slug}</p>
    </div>
  )
}
```

**JavaScript**

```jsx title="app/blog/[slug]/page.js" 
'use client'
import { use } from 'react'

export default function BlogPostPage({ params }) {
  const { slug } = use(params)

  return (
    <div>
      <p>{slug}</p>
    </div>
  )
}
```

或者，客户端组件可以使用 [`useParams`](../functions/use-params.md) hook 在客户端组件树的任何位置访问 `params`。

### 全捕获段

通过在方括号内添加省略号 `[...folderName]`，动态段可以扩展为**全捕获**后续段。

例如，`app/shop/[...slug]/page.js` 会匹配 `/shop/clothes`，也会匹配 `/shop/clothes/tops`、`/shop/clothes/tops/t-shirts` 等。

| 路由                         | 示例 URL      | `params`                    |
| ---------------------------- | ------------- | --------------------------- |
| `app/shop/[...slug]/page.js` | `/shop/a`     | `{ slug: ['a'] }`           |
| `app/shop/[...slug]/page.js` | `/shop/a/b`   | `{ slug: ['a', 'b'] }`      |
| `app/shop/[...slug]/page.js` | `/shop/a/b/c` | `{ slug: ['a', 'b', 'c'] }` |

### 可选全捕获段

通过用双方括号包含参数，可以将全捕获段变为**可选**：`[[...folderName]]`。

例如，`app/shop/[[...slug]]/page.js` 除了匹配 `/shop/clothes`、`/shop/clothes/tops`、`/shop/clothes/tops/t-shirts` 之外，**还会**匹配 `/shop`。

**全捕获**段与**可选全捕获**段的区别在于，使用可选形式时，不带参数的路由也会被匹配（上例中的 `/shop`）。

| 路由                           | 示例 URL      | `params`                    |
| ------------------------------ | ------------- | --------------------------- |
| `app/shop/[[...slug]]/page.js` | `/shop`       | `{ slug: undefined }`       |
| `app/shop/[[...slug]]/page.js` | `/shop/a`     | `{ slug: ['a'] }`           |
| `app/shop/[[...slug]]/page.js` | `/shop/a/b`   | `{ slug: ['a', 'b'] }`      |
| `app/shop/[[...slug]]/page.js` | `/shop/a/b/c` | `{ slug: ['a', 'b', 'c'] }` |

### TypeScript

使用 TypeScript 时，你可以根据配置的路由段为 `params` 添加类型——使用 [`PageProps<'/route'>`](./page.md#page-props-helper)、[`LayoutProps<'/route'>`](./layout.md#layout-props-helper) 或 [`RouteContext<'/route'>`](./route.md#route-context-helper) 分别来为 `page`、`layout` 和 `route` 中的 `params` 标注类型。

路由 `params` 的值被标注为 `string`、`string[]` 或 `undefined`（用于可选全捕获段），因为它们的值直到运行时才知道。用户可以在地址栏中输入任何 URL，这些宽泛的类型有助于确保你的应用代码能够处理所有这些可能的情况。

| 路由                                | `params` 类型定义                        |
| ----------------------------------- | ---------------------------------------- |
| `app/blog/[slug]/page.js`           | `{ slug: string }`                       |
| `app/shop/[...slug]/page.js`        | `{ slug: string[] }`                     |
| `app/shop/[[...slug]]/page.js`      | `{ slug?: string[] }`                    |
| `app/[categoryId]/[itemId]/page.js` | `{ categoryId: string, itemId: string }` |

如果你所处理的路由中 `params` 只能取固定数量的有效值（例如具有一组已知语言代码的 `[locale]` 参数），你可以使用运行时校验来处理用户可能输入的任何无效参数，并让应用的其他部分使用你已知集合中的更窄类型。

```tsx title="/app/[locale]/page.tsx"
import { notFound } from 'next/navigation'
import type { Locale } from '@i18n/types'
import { isValidLocale } from '@i18n/utils'

function assertValidLocale(value: string): asserts value is Locale {
  if (!isValidLocale(value)) notFound()
}

export default async function Page(props: PageProps<'/[locale]'>) {
  const { locale } = await props.params // locale is typed as string
  assertValidLocale(locale)
  // locale is now typed as Locale
}
```

## 行为

- 由于 `params` prop 是一个 promise。你必须使用 `async`/`await` 或 React 的 use 函数来访问这些值。
  - 在版本 14 及更早版本中，`params` 是一个同步 prop。为了向后兼容，你仍然可以在 Next.js 15 中同步访问它，但此行为将来会被弃用。

### 配合缓存组件

在[缓存组件](../../getting-started/caching.md)与动态路由段一起使用时，如何处理 params 取决于你是否使用 [`generateStaticParams`](../functions/generate-static-params.md)。

不使用 `generateStaticParams` 时，param 值在预渲染期间是未知的，因此 params 属于运行时数据。你必须将 param 访问包裹在 `<Suspense>` 边界中，以提供后备 UI。

使用 `generateStaticParams` 时，你提供可在构建时使用的示例 param 值。构建过程会验证动态内容和其他运行时 API 是否被正确处理，然后为这些示例生成静态 HTML 文件。使用运行时 params 渲染的页面会在首次请求成功后保存到磁盘。

下面的小节演示了这两种模式。

#### 不使用 `generateStaticParams`

所有 params 都是运行时数据。param 访问必须由 Suspense 后备 UI 包裹。Next.js 会在构建时生成静态外壳，内容在每次请求时加载。

> **Good to know:**
>
> - 你也可以使用 [`loading.tsx`](./loading.md) 作为页面级的后备 UI。
> - 在布局中，避免在顶层 await `params`。这样做会导致布局无法被预渲染。相反，应将 params promise 向下传递给需要它的组件，并在那里 await。示例参见[最大化静态外壳](../../getting-started/caching.md#maximizing-the-static-shell)。

```tsx title="app/blog/[slug]/page.tsx"
import { Suspense } from 'react'

export default function Page({ params }: PageProps<'/blog/[slug]'>) {
  return (
    <div>
      <h1>Blog Post</h1>
      <Suspense fallback={<div>Loading...</div>}>
        {params.then(({ slug }) => (
          <Content slug={slug} />
        ))}
      </Suspense>
    </div>
  )
}

async function Content({ slug }: { slug: string }) {
  const res = await fetch(`https://api.vercel.app/blog/${slug}`)
  const post = await res.json()

  return (
    <article>
      <h2>{post.title}</h2>
      <p>{post.content}</p>
    </article>
  )
}
```

#### 使用 `generateStaticParams`

提前提供 params，以便在构建时预渲染页面。你可以根据需要预渲染所有路由或其中一部分。

在构建过程中，路由会使用每个示例 param 执行，以收集 HTML 结果。如果动态内容或运行时数据被错误地访问，构建将会失败。

```tsx highlight={3-5,8,19} title="app/blog/[slug]/page.tsx"
import { Suspense } from 'react'

export async function generateStaticParams() {
  return [{ slug: '1' }, { slug: '2' }, { slug: '3' }]
}

export default async function Page({ params }: PageProps<'/blog/[slug]'>) {
  const { slug } = await params

  return (
    <div>
      <h1>Blog Post</h1>
      <Content slug={slug} />
    </div>
  )
}

async function Content({ slug }: { slug: string }) {
  const post = await getPost(slug)
  return (
    <article>
      <h2>{post.title}</h2>
      <p>{post.content}</p>
    </article>
  )
}

async function getPost(slug: string) {
  'use cache'
  const res = await fetch(`https://api.vercel.app/blog/${slug}`)
  return res.json()
}
```

构建时校验只覆盖使用示例 params 执行的代码路径。如果你的路由有条件逻辑，会针对不在示例中的某些 param 值访问运行时 API，这些分支在构建时不会被校验：

```tsx title="app/blog/[slug]/page.tsx"
import { cookies } from 'next/headers'

export async function generateStaticParams() {
  return [{ slug: 'public-post' }, { slug: 'hello-world' }]
}

export default async function Page({ params }: PageProps<'/blog/[slug]'>) {
  const { slug } = await params

  if (slug.startsWith('private-')) {
    // This branch is never executed at build time
    // Runtime requests for 'private-*' slugs will error
    return <PrivatePost slug={slug} />
  }

  return <PublicPost slug={slug} />
}

async function PrivatePost({ slug }: { slug: string }) {
  const token = (await cookies()).get('token')
  // ... fetch and render private post using token for auth
}
```

对于 `generateStaticParams` 未返回的运行时 params，校验会在首次请求时进行。在上面的示例中，以 `private-` 开头的 slug 请求将会失败，因为 `PrivatePost` 在没有 Suspense 边界的情况下访问了 `cookies()`。其他不会进入条件分支的运行时 params 会成功渲染，并保存到磁盘以供后续请求使用。

要解决这个问题，请用 Suspense 包裹 `PrivatePost`：

```tsx highlight={13-15} title="app/blog/[slug]/page.tsx"
import { Suspense } from 'react'
import { cookies } from 'next/headers'

export async function generateStaticParams() {
  return [{ slug: 'public-post' }, { slug: 'hello-world' }]
}

export default async function Page({ params }: PageProps<'/blog/[slug]'>) {
  const { slug } = await params

  if (slug.startsWith('private-')) {
    return (
      <Suspense fallback={<div>Loading...</div>}>
        <PrivatePost slug={slug} />
      </Suspense>
    )
  }

  return <PublicPost slug={slug} />
}

async function PrivatePost({ slug }: { slug: string }) {
  const token = (await cookies()).get('token')
  // ... fetch and render private post using token for auth
}
```

## 示例

### 使用 `generateStaticParams`

[`generateStaticParams`](../functions/generate-static-params.md) 函数可用于在构建时[静态生成](../../glossary.md#prerendering)路由，而不是在请求时按需生成。

**TypeScript**

```tsx title="app/blog/[slug]/page.tsx" 
export async function generateStaticParams() {
  const posts = await fetch('https://.../posts').then((res) => res.json())

  return posts.map((post) => ({
    slug: post.slug,
  }))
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
```

在 `generateStaticParams` 函数内部使用 `fetch` 时，请求会被[自动去重](../../glossary.md#memoization)。这避免了布局、页面和其他 `generateStaticParams` 函数为相同数据发起多次网络调用，从而加快构建速度。

### 使用 `generateStaticParams` 的动态 GET 路由处理器

`generateStaticParams` 也可以与动态[路由处理器](./route.md)配合使用，在构建时静态生成 API 响应：

**TypeScript**

```ts title="app/api/posts/[id]/route.ts" 
export async function generateStaticParams() {
  const posts: { id: number }[] = await fetch(
    'https://api.vercel.app/blog'
  ).then((res) => res.json())

  return posts.map((post) => ({
    id: `${post.id}`,
  }))
}

export async function GET(
  request: Request,
  { params }: RouteContext<'/api/posts/[id]'>
) {
  const { id } = await params
  const res = await fetch(`https://api.vercel.app/blog/${id}`)

  if (!res.ok) {
    return Response.json({ error: 'Post not found' }, { status: 404 })
  }

  const post = await res.json()
  return Response.json(post)
}
```

**JavaScript**

```js title="app/api/posts/[id]/route.js" 
export async function generateStaticParams() {
  const posts = await fetch('https://api.vercel.app/blog').then((res) =>
    res.json()
  )

  return posts.map((post) => ({
    id: `${post.id}`,
  }))
}

export async function GET(request, { params }) {
  const { id } = await params
  const res = await fetch(`https://api.vercel.app/blog/${id}`)

  if (!res.ok) {
    return Response.json({ error: 'Post not found' }, { status: 404 })
  }

  const post = await res.json()
  return Response.json(post)
}
```

在此示例中，`generateStaticParams` 返回的所有博客文章 ID 的路由处理器都会在构建时静态生成。对其他 ID 的请求将在请求时动态处理。

## 后续步骤

关于接下来可以做什么，我们推荐以下章节

- [generateStaticParams](../functions/generate-static-params.md)：generateStaticParams 函数的 API 参考。
