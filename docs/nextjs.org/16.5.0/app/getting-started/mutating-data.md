---
source_url: https://nextjs.org/docs/app/getting-started/mutating-data
source_hash: sha256:55c476078f172eb77c0078d627f0cedb02a6924eab7d42c8e6d9c0eae2386f0f
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 变更数据

你可以使用 [React 服务器函数](https://react.dev/reference/rsc/server-functions)在 Next.js 中变更数据。本页将介绍如何[创建](#creating-server-functions)和[调用](#invoking-server-functions)服务器函数。关于 Next.js 特有的行为（单次往返响应、顺序派发、安全、部署），参见[服务器操作与变更](../guides/server-actions.md)。

## 什么是服务器函数？

**服务器函数**是在服务器上运行的异步函数。你可以通过网络请求从客户端调用它们，这也是它们必须是异步的原因。

在 `action` 或变更上下文中，它们也被称为**服务器操作**。

按约定，服务器操作是与 [`startTransition`](https://react.dev/reference/react/startTransition) 一起使用的异步函数。当函数处于以下情况时，这会自动发生：

- 通过 `action` prop 传给 `<form>`。
- 通过 `formAction` prop 传给 `<button>`。

当操作被调用时，Next.js 可以在一次服务器往返中同时返回更新后的 UI 和新数据。

在幕后，操作使用 `POST` 方法，并且只有这一 HTTP 方法可以调用它们。

> **警告：**
>
> 服务器函数可以通过直接的 POST 请求访问，而不仅仅是通过应用的 UI。请始终在每个服务器函数内部校验认证和授权。推荐模式参见[数据安全指南](../guides/data-security.md#authentication-and-authorization)。

> **Good to know:**
>
> 服务器操作是以特定方式（用于处理表单提交和变更）使用的服务器函数。服务器函数是更宽泛的术语。

## 创建服务器函数

可以通过 [`use server`](https://react.dev/reference/rsc/use-server) 指令定义服务器函数。你可以将该指令放在**异步**函数的顶部，将函数标记为服务器函数，或放在单独文件的顶部，将该文件的所有导出标记为服务器函数。

**TypeScript**

```ts title="app/lib/actions.ts" 
import { auth } from '@/lib/auth'

export async function createPost(formData: FormData) {
  'use server'
  const session = await auth()
  if (!session?.user) {
    throw new Error('Unauthorized')
  }

  const title = formData.get('title')
  const content = formData.get('content')

  // Mutate data
  // Revalidate cache
}

export async function deletePost(formData: FormData) {
  'use server'
  const session = await auth()
  if (!session?.user) {
    throw new Error('Unauthorized')
  }

  const id = formData.get('id')

  // Verify the user owns this resource before deleting
  // Mutate data
  // Revalidate cache
}
```

**JavaScript**

```js title="app/lib/actions.js" 
import { auth } from '@/lib/auth'

export async function createPost(formData) {
  'use server'
  const session = await auth()
  if (!session?.user) {
    throw new Error('Unauthorized')
  }

  const title = formData.get('title')
  const content = formData.get('content')

  // Mutate data
  // Revalidate cache
}

export async function deletePost(formData) {
  'use server'
  const session = await auth()
  if (!session?.user) {
    throw new Error('Unauthorized')
  }

  const id = formData.get('id')

  // Verify the user owns this resource before deleting
  // Mutate data
  // Revalidate cache
}
```

### 服务器组件

通过在函数体顶部添加 `"use server"` 指令，服务器函数可以内联在服务器组件中：

**TypeScript**

```tsx title="app/page.tsx" 
export default function Page() {
  // Server Action
  async function createPost(formData: FormData) {
    'use server'
    // ...
  }

  return <></>
}
```

**JavaScript**

```jsx title="app/page.js" 
export default function Page() {
  // Server Action
  async function createPost(formData) {
    'use server'
    // ...
  }

  return <></>
}
```

> **Good to know:**
>
> 服务器组件默认支持渐进增强，这意味着调用服务器操作的表单即使在 JavaScript 尚未加载或已被禁用时也会被提交。

### 客户端组件

不能在客户端组件中定义服务器函数。不过，你可以从顶部带有 `"use server"` 指令的文件中导入它们，从而在客户端组件中调用：

**TypeScript**

```ts title="app/actions.ts" 
'use server'

export async function createPost() {}
```

```tsx title="app/ui/button.tsx" 
'use client'

import { createPost } from '@/app/actions'

export function Button() {
  return <button formAction={createPost}>Create</button>
}
```

**JavaScript**

```js title="app/actions.js" 
'use server'

export async function createPost() {}
```

```jsx title="app/ui/button.js" 
'use client'

import { createPost } from '@/app/actions'

export function Button() {
  return <button formAction={createPost}>Create</button>
}
```

> **Good to know:**
>
> 在客户端组件中，如果 JavaScript 尚未加载，调用服务器操作的表单会将提交排队，并优先进行水合。水合之后，浏览器不会在表单提交时刷新。

### 将操作作为 props 传递

你也可以将操作作为 prop 传给客户端组件：

```jsx
<ClientComponent updateItemAction={updateItem} />
```

**TypeScript**

```tsx title="app/client-component.tsx" 
'use client'

export default function ClientComponent({
  updateItemAction,
}: {
  updateItemAction: (formData: FormData) => void
}) {
  return <form action={updateItemAction}>{/* ... */}</form>
}
```

**JavaScript**

```jsx title="app/client-component.js" 
'use client'

export default function ClientComponent({ updateItemAction }) {
  return <form action={updateItemAction}>{/* ... */}</form>
}
```

## 调用服务器函数

调用服务器函数主要有两种方式：

1. 服务器组件和客户端组件中的[表单](#forms)
2. 客户端组件中的[事件处理器](#event-handlers)和 [useEffect](#useeffect)

> **Good to know:**
>
> 服务器函数是为服务器端变更而设计的。客户端会一次一个地派发并等待它们。参见[客户端上的顺序派发](../guides/server-actions.md#sequential-dispatch-on-the-client)。如果你需要并行数据获取，请在服务器组件中使用[数据获取](./fetching-data.md#server-components)，或在单个服务器函数或[路由处理器](../guides/backend-for-frontend.md#manipulating-data)内部执行并行工作。

### 表单

React 扩展了 HTML 的 [`<form>`](https://react.dev/reference/react-dom/components/form) 元素，允许通过 HTML 的 `action` prop 调用服务器函数。

在表单中调用时，该函数会自动接收 [`FormData`](https://developer.mozilla.org/docs/Web/API/FormData/FormData) 对象。你可以使用原生的 [`FormData` 方法](https://developer.mozilla.org/en-US/docs/Web/API/FormData#instance_methods)提取数据：

**TypeScript**

```tsx title="app/ui/form.tsx" 
import { createPost } from '@/app/actions'

export function Form() {
  return (
    <form action={createPost}>
      <input type="text" name="title" />
      <input type="text" name="content" />
      <button type="submit">Create</button>
    </form>
  )
}
```

```ts title="app/actions.ts" 
'use server'

import { auth } from '@/lib/auth'

export async function createPost(formData: FormData) {
  const session = await auth()
  if (!session?.user) {
    throw new Error('Unauthorized')
  }

  const title = formData.get('title')
  const content = formData.get('content')

  // Mutate data
  // Revalidate cache
}
```

**JavaScript**

```jsx title="app/ui/form.js" 
import { createPost } from '@/app/actions'

export function Form() {
  return (
    <form action={createPost}>
      <input type="text" name="title" />
      <input type="text" name="content" />
      <button type="submit">Create</button>
    </form>
  )
}
```

```js title="app/actions.js" 
'use server'

import { auth } from '@/lib/auth'

export async function createPost(formData) {
  const session = await auth()
  if (!session?.user) {
    throw new Error('Unauthorized')
  }

  const title = formData.get('title')
  const content = formData.get('content')

  // Mutate data
  // Revalidate cache
}
```

### 事件处理器

你可以使用 `onClick` 等事件处理器在客户端组件中调用服务器函数。

**TypeScript**

```tsx title="app/like-button.tsx" 
'use client'

import { incrementLike } from './actions'
import { useState } from 'react'

export default function LikeButton({ initialLikes }: { initialLikes: number }) {
  const [likes, setLikes] = useState(initialLikes)

  return (
    <>
      <p>Total Likes: {likes}</p>
      <button
        onClick={async () => {
          const updatedLikes = await incrementLike()
          setLikes(updatedLikes)
        }}
      >
        Like
      </button>
    </>
  )
}
```

**JavaScript**

```jsx title="app/like-button.js" 
'use client'

import { incrementLike } from './actions'
import { useState } from 'react'

export default function LikeButton({ initialLikes }) {
  const [likes, setLikes] = useState(initialLikes)

  return (
    <>
      <p>Total Likes: {likes}</p>
      <button
        onClick={async () => {
          const updatedLikes = await incrementLike()
          setLikes(updatedLikes)
        }}
      >
        Like
      </button>
    </>
  )
}
```

## 示例

### 展示待处理状态

在执行服务器函数期间，你可以用 React 的 [`useActionState`](https://react.dev/reference/react/useActionState) Hook 展示加载指示器。该 Hook 会返回一个 `pending` 布尔值：

**TypeScript**

```tsx title="app/ui/button.tsx" 
'use client'

import { useActionState, startTransition } from 'react'
import { createPost } from '@/app/actions'
import { LoadingSpinner } from '@/app/ui/loading-spinner'

export function Button() {
  const [state, action, pending] = useActionState(createPost, false)

  return (
    <button onClick={() => startTransition(action)}>
      {pending ? <LoadingSpinner /> : 'Create Post'}
    </button>
  )
}
```

**JavaScript**

```jsx title="app/ui/button.js" 
'use client'

import { useActionState, startTransition } from 'react'
import { createPost } from '@/app/actions'
import { LoadingSpinner } from '@/app/ui/loading-spinner'

export function Button() {
  const [state, action, pending] = useActionState(createPost, false)

  return (
    <button onClick={() => startTransition(action)}>
      {pending ? <LoadingSpinner /> : 'Create Post'}
    </button>
  )
}
```

关于响应式交互（包括待处理反馈、乐观 UI、过渡和错误处理）的更深入讲解，参见[构建交互式应用](../guides/interactive-apps.md)指南。

> **Good to know:**
>
> 启用**实验性**的 [`useOffline`](../guides/offline-support.md) 配置后，因网络中断而中断的服务器操作会保持待处理状态，并在网络恢复后完成。

### 刷新数据

变更之后，你可能想刷新当前页面以展示最新数据。你可以在服务器操作中调用 `next/cache` 的 [`refresh`](../api-reference/functions/refresh.md) 来实现：

**TypeScript**

```ts title="app/lib/actions.ts" 
'use server'

import { auth } from '@/lib/auth'
import { refresh } from 'next/cache'

export async function updatePost(formData: FormData) {
  const session = await auth()
  if (!session?.user) {
    throw new Error('Unauthorized')
  }
  // Mutate data
  // ...

  refresh()
}
```

**JavaScript**

```js title="app/lib/actions.js" 
'use server'

import { auth } from '@/lib/auth'
import { refresh } from 'next/cache'

export async function updatePost(formData) {
  const session = await auth()
  if (!session?.user) {
    throw new Error('Unauthorized')
  }
  // Mutate data
  // ...

  refresh()
}
```

这会刷新客户端路由，确保 UI 反映最新状态。`refresh()` 函数不会重新验证带标签的数据。要重新验证带标签的数据，请改用 [`updateTag`](../api-reference/functions/updateTag.md) 或 [`revalidateTag`](../api-reference/functions/revalidateTag.md)。

### 重新验证数据

执行变更后，你可以在服务器函数内调用 [`revalidatePath`](../api-reference/functions/revalidatePath.md) 或 [`revalidateTag`](../api-reference/functions/revalidateTag.md) 来重新验证 Next.js 缓存并展示更新后的数据：

**TypeScript**

```ts title="app/lib/actions.ts" 
import { auth } from '@/lib/auth'
import { revalidatePath } from 'next/cache'

export async function createPost(formData: FormData) {
  'use server'
  const session = await auth()
  if (!session?.user) {
    throw new Error('Unauthorized')
  }
  // Mutate data
  // ...

  revalidatePath('/posts')
}
```

**JavaScript**

```js title="app/lib/actions.js" 
import { auth } from '@/lib/auth'
import { revalidatePath } from 'next/cache'

export async function createPost(formData) {
  'use server'
  const session = await auth()
  if (!session?.user) {
    throw new Error('Unauthorized')
  }
  // Mutate data
  // ...
  revalidatePath('/posts')
}
```

### 变更后重定向

你可能想在变更后将用户重定向到其他页面。你可以在服务器函数内调用 [`redirect`](../api-reference/functions/redirect.md) 来实现。

**TypeScript**

```ts title="app/lib/actions.ts" 
'use server'

import { auth } from '@/lib/auth'
import { revalidatePath } from 'next/cache'
import { redirect } from 'next/navigation'

export async function createPost(formData: FormData) {
  const session = await auth()
  if (!session?.user) {
    throw new Error('Unauthorized')
  }
  // Mutate data
  // ...

  revalidatePath('/posts')
  redirect('/posts')
}
```

**JavaScript**

```js title="app/lib/actions.js" 
'use server'

import { auth } from '@/lib/auth'
import { revalidatePath } from 'next/cache'
import { redirect } from 'next/navigation'

export async function createPost(formData) {
  const session = await auth()
  if (!session?.user) {
    throw new Error('Unauthorized')
  }
  // Mutate data
  // ...

  revalidatePath('/posts')
  redirect('/posts')
}
```

调用 `redirect` 会[抛出](../api-reference/functions/redirect.md#behavior)一个由框架处理的控制流异常。它之后的任何代码都不会执行。如果你需要最新数据，请提前调用 [`revalidatePath`](../api-reference/functions/revalidatePath.md) 或 [`revalidateTag`](../api-reference/functions/revalidateTag.md)。

### Cookie

你可以使用 [`cookies`](../api-reference/functions/cookies.md) API 在服务器操作内部 `get`、`set` 和 `delete` cookie。

当你在服务器操作中[设置或删除](../api-reference/functions/cookies.md#understanding-cookie-behavior-in-server-functions)cookie 时，Next.js 会在服务器上重新渲染当前页面及其布局，以便 **UI 反映新的 cookie 值**。

> **Good to know:**
>
> 服务器端更新会作用于当前 React 树，按需重新渲染、挂载或卸载组件。已重新渲染的组件会保留客户端状态，如果依赖发生变化，effect 会重新运行。

**TypeScript**

```ts title="app/actions.ts" 
'use server'

import { cookies } from 'next/headers'

export async function exampleAction() {
  const cookieStore = await cookies()

  // Get cookie
  cookieStore.get('name')?.value

  // Set cookie
  cookieStore.set('name', 'Delba')

  // Delete cookie
  cookieStore.delete('name')
}
```

**JavaScript**

```js title="app/actions.js" 
'use server'

import { cookies } from 'next/headers'

export async function exampleAction() {
  // Get cookie
  const cookieStore = await cookies()

  // Get cookie
  cookieStore.get('name')?.value

  // Set cookie
  cookieStore.set('name', 'Delba')

  // Delete cookie
  cookieStore.delete('name')
}
```

### useEffect

你可以使用 React 的 [`useEffect`](https://react.dev/reference/react/useEffect) Hook 在组件挂载或依赖变化时调用服务器操作。这对于依赖全局事件或需要自动触发的变更很有用。例如，应用快捷键的 `onKeyDown`、用于无限滚动的交叉观察器 Hook，或在组件挂载时更新浏览次数：

**TypeScript**

```tsx title="app/view-count.tsx" 
'use client'

import { incrementViews } from './actions'
import { useState, useEffect, useTransition } from 'react'

export default function ViewCount({ initialViews }: { initialViews: number }) {
  const [views, setViews] = useState(initialViews)
  const [isPending, startTransition] = useTransition()

  useEffect(() => {
    startTransition(async () => {
      const updatedViews = await incrementViews()
      setViews(updatedViews)
    })
  }, [])

  // You can use `isPending` to give users feedback
  return <p>Total Views: {views}</p>
}
```

**JavaScript**

```jsx title="app/view-count.js" 
'use client'

import { incrementViews } from './actions'
import { useState, useEffect, useTransition } from 'react'

export default function ViewCount({ initialViews }) {
  const [views, setViews] = useState(initialViews)
  const [isPending, startTransition] = useTransition()

  useEffect(() => {
    startTransition(async () => {
      const updatedViews = await incrementViews()
      setViews(updatedViews)
    })
  }, [])

  // You can use `isPending` to give users feedback
  return <p>Total Views: {views}</p>
}
```

## 下一步

进一步了解服务器操作以及本页提到的 API。

- [服务器操作](../guides/server-actions.md)：服务器操作在 Next.js 中的工作方式，包括单次往返响应模型、顺序派发、安全和缓存集成。
- [revalidatePath](../api-reference/functions/revalidatePath.md)：revalidatePath 函数的 API 参考。
- [revalidateTag](../api-reference/functions/revalidateTag.md)：revalidateTag 函数的 API 参考。
- [redirect](../api-reference/functions/redirect.md)：redirect 函数的 API 参考。
