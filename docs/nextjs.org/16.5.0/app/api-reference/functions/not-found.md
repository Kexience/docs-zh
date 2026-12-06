---
source_url: https://nextjs.org/docs/app/api-reference/functions/not-found
source_hash: sha256:a46868d0b8268acb4511551156988e2132e110aea3818bbf46dd9e82b78d71a8
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# notFound

`notFound` 函数会抛出一个错误，从而渲染未找到的 UI。它适合处理应用中缺失的资源。你可以用 [`not-found.js` 文件](../file-conventions/not-found.md)自定义该 UI。

调用 `notFound()` 会抛出 `NEXT_HTTP_ERROR_FALLBACK;404` 错误并终止抛出所在路由段的渲染。Next.js 还会注入 `<meta name="robots" content="noindex" />` 标签，使页面不被索引。由于它的工作原理是抛出错误，请在渲染路径中调用它：即在组件中，或在组件 `await` 的函数中。若调用留在一个未被 await 的 promise 中，它会抛出而无人捕获，也就不会渲染任何未找到 UI（开发模式下服务器会记录 `⨯ unhandledRejection: NEXT_HTTP_ERROR_FALLBACK;404`）。

`notFound()` 可以在[服务器组件](../../getting-started/server-and-client-components.md)、[服务器函数](../../getting-started/mutating-data.md)和[路由处理器](../file-conventions/route.md)中调用。

**TypeScript**

```tsx title="app/user/[id]/page.tsx" 
import { notFound } from 'next/navigation'

async function fetchUser(id: string) {
  const res = await fetch('https://...')
  if (!res.ok) return undefined
  return res.json()
}

export default async function Profile({
  params,
}: {
  params: Promise<{ id: string }>
}) {
  const { id } = await params
  const user = await fetchUser(id)

  if (!user) {
    notFound()
  }

  // ...
}
```

**JavaScript**

```jsx title="app/user/[id]/page.js" 
import { notFound } from 'next/navigation'

async function fetchUser(id) {
  const res = await fetch('https://...')
  if (!res.ok) return undefined
  return res.json()
}

export default async function Profile({ params }) {
  const { id } = await params
  const user = await fetchUser(id)

  if (!user) {
    notFound()
  }

  // ...
}
```

## Good to know

你不需要写 `return notFound()`。只要调用它就够了，因为它会抛出异常从而停止函数执行。TypeScript 会从它的 [`never`](https://www.typescriptlang.org/docs/handbook/2/functions.html#never) 返回类型理解这一点，因此你先前检查过的值之后仍保持收窄后的类型：

```tsx
// fetchUser resolves to a user object, or undefined
const user = await fetchUser(id)

if (!user) {
  notFound()
}

// user is defined here
return <Profile user={user} />
```

与任何异常一样，它会沿着调用栈向上传播，直到被某处捕获。在调用外包裹 `try/catch` 会抑制它，未找到的 UI 就不会渲染。如果你需要在调用附近捕获错误，请先用 [`unstable_rethrow`](./unstable_rethrow.md) 让这个中断透传出去。

## 示例

### 在流式渲染开始后调用 `notFound()`

为了让页面的外壳和加载 UI 在数据加载期间保持可见，请把存在性检查放在一个用 [`<Suspense>`](https://react.dev/reference/react/Suspense) 包裹的组件里，而不是阻塞整个路由。进行这种检查的惯用位置是数据访问函数本身，由需要数据的组件来 await 它：

**TypeScript**

```tsx highlight={8} title="app/blog/[slug]/page.tsx" 
import { Suspense } from 'react'
import Link from 'next/link'
import { notFound } from 'next/navigation'

async function getPost(slug: string) {
  const res = await fetch(`https://api.example.com/posts/${slug}`)
  if (res.status === 404) {
    notFound()
  }
  if (!res.ok) {
    throw new Error(`Failed to load post: ${res.status}`)
  }
  return res.json()
}

async function Article({ slug }: { slug: string }) {
  const post = await getPost(slug)
  return (
    <article>
      <h1>{post.title}</h1>
      <p>{post.content}</p>
    </article>
  )
}

export default async function PostPage({ params }: PageProps<'/blog/[slug]'>) {
  const { slug } = await params

  return (
    <section>
      <Link href="/blog">Blog</Link>
      <Suspense fallback={<p>Loading...</p>}>
        <Article slug={slug} />
      </Suspense>
    </section>
  )
}
```

**JavaScript**

```jsx highlight={8} title="app/blog/[slug]/page.js" 
import { Suspense } from 'react'
import Link from 'next/link'
import { notFound } from 'next/navigation'

async function getPost(slug) {
  const res = await fetch(`https://api.example.com/posts/${slug}`)
  if (res.status === 404) {
    notFound()
  }
  if (!res.ok) {
    throw new Error(`Failed to load post: ${res.status}`)
  }
  return res.json()
}

async function Article({ slug }) {
  const post = await getPost(slug)
  return (
    <article>
      <h1>{post.title}</h1>
      <p>{post.content}</p>
    </article>
  )
}

export default async function PostPage({ params }) {
  const { slug } = await params

  return (
    <section>
      <Link href="/blog">Blog</Link>
      <Suspense fallback={<p>Loading...</p>}>
        <Article slug={slug} />
      </Suspense>
    </section>
  )
}
```

当文章不存在时，`getPost` 会调用 `notFound()`，从而抛出错误。由于这发生在渲染期间，异常会传播到最近的 [`not-found`](../file-conventions/not-found.md) 边界，由它替代流式传入的内容进行渲染，即使页面外壳已经发送出去了。

在该路由旁添加一个 `not-found.tsx` 来定义这个 UI。如果没有，就会渲染最近的父级 `not-found` 边界，最终回退到 Next.js 的默认 404 页面：

**TypeScript**

```tsx title="app/blog/[slug]/not-found.tsx" 
export default function NotFound() {
  return (
    <section>
      <h1>Post not found</h1>
      <p>The post you're looking for doesn't exist.</p>
    </section>
  )
}
```

**JavaScript**

```jsx title="app/blog/[slug]/not-found.js" 
export default function NotFound() {
  return (
    <section>
      <h1>Post not found</h1>
      <p>The post you're looking for doesn't exist.</p>
    </section>
  )
}
```

响应会在 `notFound()` 运行之前就从 `<Suspense>` 边界开始流式发送，因此会保持 `200` 状态。Next.js 会添加 `noindex` 标签。

如果 `notFound()` 在响应开始之前运行（包括在预渲染期间），它会返回 `404`。参见[状态码](../file-conventions/loading.md#status-codes)。

### 从路由处理器返回 404

`notFound()` 在[路由处理器](../file-conventions/route.md)中同样可用，在那里它会向调用方返回 `404`。

**TypeScript**

```tsx title="app/api/posts/[slug]/route.ts" 
import { NextResponse } from 'next/server'
import { notFound } from 'next/navigation'

export async function GET(
  request: Request,
  { params }: RouteContext<'/api/posts/[slug]'>
) {
  const { slug } = await params
  const res = await fetch(`https://api.example.com/posts/${slug}`)
  if (!res.ok) {
    notFound()
  }
  return NextResponse.json(await res.json())
}
```

**JavaScript**

```jsx title="app/api/posts/[slug]/route.js" 
import { NextResponse } from 'next/server'
import { notFound } from 'next/navigation'

export async function GET(request, { params }) {
  const { slug } = await params
  const res = await fetch(`https://api.example.com/posts/${slug}`)
  if (!res.ok) {
    notFound()
  }
  return NextResponse.json(await res.json())
}
```

## 版本历史

| 版本      | 变更                    |
| --------- | ----------------------- |
| `v13.0.0` | 引入 `notFound`。       |

- [not-found.js](../file-conventions/not-found.md)：not-found.js 文件的 API 参考。
- [forbidden](./forbidden.md)：forbidden 函数的 API 参考。
- [unauthorized](./unauthorized.md)：unauthorized 函数的 API 参考。
