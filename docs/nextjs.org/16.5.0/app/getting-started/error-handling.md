---
source_url: https://nextjs.org/docs/app/getting-started/error-handling
source_hash: sha256:07486ab8b6ec89bea1234899398910c3685218a1ffd00f503a1173e7f4008c66
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 错误处理

错误可以分为两类：[预期错误](#handling-expected-errors)和[未捕获的异常](#handling-uncaught-exceptions)。本页将带你了解如何在 Next.js 应用中处理这些错误。

## 处理预期错误

预期错误是那些在应用正常运行期间可能发生的错误，例如[服务端表单校验](../guides/forms.md)产生的错误或失败的请求。这类错误应当被显式处理并返回给客户端。

### 服务器函数

你可以使用 [`useActionState`](https://react.dev/reference/react/useActionState) hook 在[服务器函数](https://react.dev/reference/rsc/server-functions)中处理预期错误。

对于这些错误，避免使用 `try`/`catch` 代码块并抛出错误。相反，把预期错误建模为返回值。

**TypeScript**

```ts title="app/actions.ts" 
'use server'

export async function createPost(prevState: any, formData: FormData) {
  const title = formData.get('title')
  const content = formData.get('content')

  const res = await fetch('https://api.vercel.app/posts', {
    method: 'POST',
    body: { title, content },
  })
  const json = await res.json()

  if (!res.ok) {
    return { message: 'Failed to create post' }
  }
}
```

**JavaScript**

```js title="app/actions.js" 
'use server'

export async function createPost(prevState, formData) {
  const title = formData.get('title')
  const content = formData.get('content')

  const res = await fetch('https://api.vercel.app/posts', {
    method: 'POST',
    body: { title, content },
  })
  const json = await res.json()

  if (!res.ok) {
    return { message: 'Failed to create post' }
  }
}
```

你可以把 action 传给 `useActionState` hook，并使用返回的 `state` 显示错误信息。

**TypeScript**

```tsx highlight={11,19} title="app/ui/form.tsx" 
'use client'

import { useActionState } from 'react'
import { createPost } from '@/app/actions'

const initialState = {
  message: '',
}

export function Form() {
  const [state, formAction, pending] = useActionState(createPost, initialState)

  return (
    <form action={formAction}>
      <label htmlFor="title">Title</label>
      <input type="text" id="title" name="title" required />
      <label htmlFor="content">Content</label>
      <textarea id="content" name="content" required />
      {state?.message && <p aria-live="polite">{state.message}</p>}
      <button disabled={pending}>Create Post</button>
    </form>
  )
}
```

**JavaScript**

```jsx highlight={11,19} title="app/ui/form.js" 
'use client'

import { useActionState } from 'react'
import { createPost } from '@/app/actions'

const initialState = {
  message: '',
}

export function Form() {
  const [state, formAction, pending] = useActionState(createPost, initialState)

  return (
    <form action={formAction}>
      <label htmlFor="title">Title</label>
      <input type="text" id="title" name="title" required />
      <label htmlFor="content">Content</label>
      <textarea id="content" name="content" required />
      {state?.message && <p aria-live="polite">{state.message}</p>}
      <button disabled={pending}>Create Post</button>
    </form>
  )
}
```

### 服务器组件

在服务器组件内部获取数据时，你可以根据响应内容有条件地渲染错误信息或调用 [`redirect`](../api-reference/functions/redirect.md)。

**TypeScript**

```tsx title="app/page.tsx" 
export default async function Page() {
  const res = await fetch(`https://...`)
  const data = await res.json()

  if (!res.ok) {
    return 'There was an error.'
  }

  return '...'
}
```

**JavaScript**

```jsx title="app/page.js" 
export default async function Page() {
  const res = await fetch(`https://...`)
  const data = await res.json()

  if (!res.ok) {
    return 'There was an error.'
  }

  return '...'
}
```

### 未找到

你可以在某个路由段内调用 [`notFound`](../api-reference/functions/not-found.md) 函数，并使用 [`not-found.js`](../api-reference/file-conventions/not-found.md) 文件显示 404 UI。

**TypeScript**

```tsx title="app/blog/[slug]/page.tsx" 
import { notFound } from 'next/navigation'
import { getPostBySlug } from '@/lib/posts'

export default async function Page({
  params,
}: {
  params: Promise<{ slug: string }>
}) {
  const { slug } = await params
  const post = getPostBySlug(slug)

  if (!post) {
    notFound()
  }

  return <div>{post.title}</div>
}
```

```tsx title="app/blog/[slug]/not-found.tsx" 
export default function NotFound() {
  return <div>404 - Page Not Found</div>
}
```

**JavaScript**

```jsx title="app/blog/[slug]/page.js" 
import { notFound } from 'next/navigation'
import { getPostBySlug } from '@/lib/posts'

export default async function Page({ params }) {
  const { slug } = await params
  const post = getPostBySlug(slug)

  if (!post) {
    notFound()
  }

  return <div>{post.title}</div>
}
```

```jsx title="app/blog/[slug]/not-found.js" 
export default function NotFound() {
  return <div>404 - Page Not Found</div>
}
```

## 处理未捕获的异常

未捕获的异常是意外错误，表明出现了 bug 或不应在应用正常流程中发生的问题。这类错误应当通过抛出错误来处理，随后由错误边界捕获。

### 嵌套错误边界

Next.js 使用错误边界来处理未捕获的异常。错误边界会捕获其子组件中的错误，并显示回退 UI，而不是崩溃的组件树。

在路由段内添加 [`error.js`](../api-reference/file-conventions/error.md) 文件并导出一个 React 组件，即可创建错误边界：

**TypeScript**

```tsx title="app/dashboard/error.tsx" 
'use client' // Error boundaries must be Client Components

import { useEffect } from 'react'

export default function ErrorPage({
  error,
  retry,
}: {
  error: unknown
  retry: () => void
}) {
  useEffect(() => {
    // Log the error to an error reporting service
    console.error(error)
  }, [error])

  return (
    <div>
      <h2>Something went wrong!</h2>
      <button
        onClick={
          // Attempt to recover by re-fetching and re-rendering the segment
          () => retry()
        }
      >
        Try again
      </button>
    </div>
  )
}
```

**JavaScript**

```jsx title="app/dashboard/error.js" 
'use client' // Error boundaries must be Client Components

import { useEffect } from 'react'

export default function ErrorPage({ error, retry }) {
  useEffect(() => {
    // Log the error to an error reporting service
    console.error(error)
  }, [error])

  return (
    <div>
      <h2>Something went wrong!</h2>
      <button
        onClick={
          // Attempt to recover by re-fetching and re-rendering the segment
          () => retry()
        }
      >
        Try again
      </button>
    </div>
  )
}
```

错误会向上冒泡到最近的父级错误边界。通过在[路由层级](./project-structure.md#component-hierarchy)的不同层级放置 `error.tsx` 文件，可以实现细粒度的错误处理。

![嵌套错误组件层级](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/nested-error-component-hierarchy.png)

对于组件级的错误恢复，[`catchError`](../api-reference/functions/catchError.md) 函数让你可以创建能够包裹组件树任意部分的错误边界：

**TypeScript**

```tsx title="app/custom-error-boundary.tsx" 
'use client'

import { catchError, type ErrorInfo } from 'next/error'

function ErrorFallback(props: { title: string }, { error, retry }: ErrorInfo) {
  const message = error instanceof Error ? error.message : String(error)

  return (
    <div>
      <h2>{props.title}</h2>
      <p>{message}</p>
      <button onClick={() => retry()}>Try again</button>
    </div>
  )
}

export default catchError(ErrorFallback)
```

**JavaScript**

```jsx title="app/custom-error-boundary.js" 
'use client'

import { catchError } from 'next/error'

function ErrorFallback(props, { error, retry }) {
  const message = error instanceof Error ? error.message : String(error)

  return (
    <div>
      <h2>{props.title}</h2>
      <p>{message}</p>
      <button onClick={() => retry()}>Try again</button>
    </div>
  )
}

export default catchError(ErrorFallback)
```

然后在任何布局或页面中把返回的组件用作包裹层：

**TypeScript**

```tsx title="app/some-component.tsx" 
import ErrorBoundary from './custom-error-boundary'

export default function Component({ children }: { children: React.ReactNode }) {
  return <ErrorBoundary title="Dashboard Error">{children}</ErrorBoundary>
}
```

**JavaScript**

```jsx title="app/some-component.js" 
import ErrorBoundary from './custom-error-boundary'

export default function Component({ children }) {
  return <ErrorBoundary title="Dashboard Error">{children}</ErrorBoundary>
}
```

错误边界不会捕获事件处理器内部的错误。它们的设计目的是捕获[渲染期间](https://react.dev/reference/react/Component#static-getderivedstatefromerror)的错误，从而显示**回退 UI**，而不是让整个应用崩溃。

一般来说，事件处理器或异步代码中的错误不会被错误边界处理，因为它们在渲染之后运行。

要处理这些情况，请手动捕获错误并用 `useState` 或 `useReducer` 存储它，然后更新 UI 告知用户。

```tsx
'use client'

import { useState } from 'react'

export function Button() {
  const [error, setError] = useState(null)

  const handleClick = () => {
    try {
      // do some work that might fail
      throw new Error('Exception')
    } catch (reason) {
      setError(reason)
    }
  }

  if (error) {
    /* render fallback UI */
  }

  return (
    <button type="button" onClick={handleClick}>
      Click me
    </button>
  )
}
```

注意，来自 `useTransition` 的 `startTransition` 内部未处理的错误会向上冒泡到最近的错误边界。

```tsx
'use client'

import { useTransition } from 'react'

export function Button() {
  const [pending, startTransition] = useTransition()

  const handleClick = () =>
    startTransition(() => {
      throw new Error('Exception')
    })

  return (
    <button type="button" onClick={handleClick}>
      Click me
    </button>
  )
}
```

### 全局错误

虽然不太常见，但你可以使用位于根 app 目录中的 [`global-error.js`](../api-reference/file-conventions/error.md#global-error) 文件来处理根布局中的错误，即使在使用[国际化](../guides/internationalization.md)时也是如此。全局错误 UI 必须定义自己的 `<html>` 和 `<body>` 标签，因为它在激活时会替换根布局或模板。

**TypeScript**

```tsx title="app/global-error.tsx" 
'use client' // Error boundaries must be Client Components

export default function GlobalError({
  error,
  retry,
}: {
  error: unknown
  retry: () => void
}) {
  return (
    // global-error must include html and body tags
    <html>
      <body>
        <h2>Something went wrong!</h2>
        <button onClick={() => retry()}>Try again</button>
      </body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/global-error.js" 
'use client' // Error boundaries must be Client Components

export default function GlobalError({ error, retry }) {
  return (
    // global-error must include html and body tags
    <html>
      <body>
        <h2>Something went wrong!</h2>
        <button onClick={() => retry()}>Try again</button>
      </body>
    </html>
  )
}
```

## API 参考

阅读 API 参考以进一步了解本页提到的特性。

- [redirect](../api-reference/functions/redirect.md)：redirect 函数的 API 参考。
- [error.js](../api-reference/file-conventions/error.md)：error.js 特殊文件的 API 参考。
- [catchError](../api-reference/functions/catchError.md)：catchError 函数的 API 参考。
- [notFound](../api-reference/functions/not-found.md)：notFound 函数的 API 参考。
- [not-found.js](../api-reference/file-conventions/not-found.md)：not-found.js 文件的 API 参考。
