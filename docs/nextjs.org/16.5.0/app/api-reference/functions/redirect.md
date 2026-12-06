---
source_url: https://nextjs.org/docs/app/api-reference/functions/redirect
source_hash: sha256:80295fe50e25b4575011a8d4a63d227da7e4475c56e3727efb1f504d5909e6ab
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# redirect

`redirect` 函数让你可以把用户重定向到另一个 URL。`redirect` 可以在[服务器组件和客户端组件](../../getting-started/server-and-client-components.md)、[路由处理器](../file-conventions/route.md)以及[服务器函数](../../getting-started/mutating-data.md)的渲染过程中使用。

在[流式渲染场景](../../getting-started/linking-and-navigating.md#streaming)中使用时，它会插入一个 meta 标签，在客户端发起重定向。在服务器操作中，当 JavaScript 可用时 `redirect` 会执行客户端导航。对于渐进增强的表单提交，它会返回 303 HTTP 重定向响应。其他情况下，它会返回 307 HTTP 重定向响应。

如果资源不存在，你可以改用 [`notFound` 函数](./not-found.md)。

## 参考

### 参数

`redirect` 函数接受两个参数：

```js
redirect(path, type)
```

| 参数      | 类型                                                          | 描述                                             |
| --------- | ------------------------------------------------------------- | ------------------------------------------------ |
| `path`    | `string`                                                      | 要重定向到的 URL。可以是相对路径或绝对路径。     |
| `type`    | `'replace'`（默认）或 `'push'`（服务器操作中的默认值）        | 要执行的重定向类型。                             |

默认情况下，`redirect` 在[服务器操作](../../getting-started/mutating-data.md)中使用 `push`（在浏览器历史栈中新增一条记录），在其他地方使用 `replace`（替换浏览器历史栈中的当前 URL）。你可以通过指定 `type` 参数来覆盖这一行为。

`RedirectType` 对象包含 `type` 参数可用的选项。

```ts
import { redirect, RedirectType } from 'next/navigation'

redirect('/redirect-to', RedirectType.replace)
// or
redirect('/redirect-to', RedirectType.push)
```

`type` 参数在服务器组件中使用时没有效果。

### 返回值

`redirect` 不返回任何值。

## 行为

- 在服务器操作和路由处理器中，如果使用 `try/catch` 语句，redirect 应在 `try` 块**之外**调用。
- 如果你希望返回 308（永久）HTTP 重定向而不是 307（临时），可以改用 [`permanentRedirect` 函数](./permanentRedirect.md)。
- `redirect` 会抛出错误，因此在使用 `try/catch` 语句时应在 `try` 块**之外**调用。
- `redirect` 可以在客户端组件的渲染过程中调用，但不能在事件处理器中调用。你可以改用 [`useRouter` hook](./use-router.md)。
- `redirect` 也接受绝对 URL，可用于重定向到外部链接。
- 如果你希望在渲染过程之前重定向，请使用 [`next.config.js`](../../guides/redirecting.md#redirects-in-nextconfigjs) 或 [Proxy](../../guides/redirecting.md#nextresponseredirect-in-proxy)。

## 示例

### 服务器组件

调用 `redirect()` 函数会抛出 `NEXT_REDIRECT` 错误并终止抛出所在路由段的渲染。

**TypeScript**

```tsx title="app/team/[id]/page.tsx" 
import { redirect } from 'next/navigation'

async function fetchTeam(id: string) {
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
  const team = await fetchTeam(id)

  if (!team) {
    redirect('/login')
  }

  // ...
}
```

**JavaScript**

```jsx title="app/team/[id]/page.js" 
import { redirect } from 'next/navigation'

async function fetchTeam(id) {
  const res = await fetch('https://...')
  if (!res.ok) return undefined
  return res.json()
}

export default async function Profile({ params }) {
  const { id } = await params
  const team = await fetchTeam(id)

  if (!team) {
    redirect('/login')
  }

  // ...
}
```

> **Good to know:**
>
> `redirect` 不要求你写 `return redirect()`，因为它使用了 TypeScript 的 [`never`](https://www.typescriptlang.org/docs/handbook/2/functions.html#never) 类型。

### 客户端组件

`redirect` 可以直接在客户端组件中使用。

**TypeScript**

```tsx title="components/client-redirect.tsx" 
'use client'

import { redirect, usePathname } from 'next/navigation'

export function ClientRedirect() {
  const pathname = usePathname()

  if (pathname.startsWith('/admin') && !pathname.includes('/login')) {
    redirect('/admin/login')
  }

  return <div>Login Page</div>
}
```

**JavaScript**

```jsx title="components/client-redirect.jsx" 
'use client'

import { redirect, usePathname } from 'next/navigation'

export function ClientRedirect() {
  const pathname = usePathname()

  if (pathname.startsWith('/admin') && !pathname.includes('/login')) {
    redirect('/admin/login')
  }

  return <div>Login Page</div>
}
```

> **Good to know:**
>
> 在客户端组件中于服务器端渲染（SSR）的页面初始加载期间使用 `redirect` 时，它会执行一次服务器端重定向。

`redirect` 可以通过服务器操作在客户端组件中使用。如果你需要用事件处理器重定向用户，可以使用 [`useRouter`](./use-router.md) hook。

**TypeScript**

```tsx title="app/client-redirect.tsx" 
'use client'

import { navigate } from './actions'

export function ClientRedirect() {
  return (
    <form action={navigate}>
      <input type="text" name="id" />
      <button>Submit</button>
    </form>
  )
}
```

```ts title="app/actions.ts" 
'use server'

import { redirect } from 'next/navigation'

export async function navigate(data: FormData) {
  redirect(`/posts/${data.get('id')}`)
}
```

**JavaScript**

```jsx title="app/client-redirect.jsx" 
'use client'

import { navigate } from './actions'

export function ClientRedirect() {
  return (
    <form action={navigate}>
      <input type="text" name="id" />
      <button>Submit</button>
    </form>
  )
}
```

```js title="app/actions.js" 
'use server'

import { redirect } from 'next/navigation'

export async function navigate(data) {
  redirect(`/posts/${data.get('id')}`)
}
```

## 常见问题

### `redirect` 为什么使用 307 和 308？

使用 `redirect()` 时你可能会注意到，所用的状态码是临时重定向的 `307` 和永久重定向的 `308`。传统上临时重定向使用 `302`、永久重定向使用 `301`，但许多浏览器在使用 `302` 时会改变请求方法，把 `POST` 请求变成 `GET` 请求，而不管原始请求方法是什么。

以从 `/users` 重定向到 `/people` 为例，如果你向 `/users` 发起 `POST` 请求来创建新用户，并遵循 `302` 临时重定向，请求方法会从 `POST` 变成 `GET`。这说不通，因为要创建新用户，你应该向 `/people` 发起 `POST` 请求，而不是 `GET` 请求。

`307` 状态码的引入意味着请求方法会保留为 `POST`。

- `302` —— 临时重定向，会把请求方法从 `POST` 改为 `GET`
- `307` —— 临时重定向，会把请求方法保留为 `POST`

`redirect()` 方法默认使用 `307` 而不是 `302` 临时重定向，这意味着请求方法会被保留。服务器操作的表单提交是例外：它们使用 `303` 响应，以便浏览器以 `GET` 请求跟随该重定向。当 JavaScript 可用时，服务器操作会执行客户端导航，而不是 HTTP 重定向。

进一步了解 HTTP 重定向，[参见此处](https://developer.mozilla.org/docs/Web/HTTP/Redirections)。

## 版本历史

| 版本      | 变更                   |
| --------- | ---------------------- |
| `v13.0.0` | 引入 `redirect`。      |

- [permanentRedirect](./permanentRedirect.md)：permanentRedirect 函数的 API 参考。
- [服务器操作](../../guides/server-actions.md)：Next.js 中服务器操作的工作方式，包括单次往返响应模型、顺序派发、安全性和缓存集成。
