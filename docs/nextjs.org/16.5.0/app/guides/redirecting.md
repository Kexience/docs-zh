---
source_url: https://nextjs.org/docs/app/guides/redirecting
source_hash: sha256:687e7ccd09320b885caf17a1edee1c70ade5afcf123c87f8c9f0f6b500938c44
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何在 Next.js 中处理重定向

在 Next.js 中有几种处理重定向的方式。本页将逐一介绍每个可用选项、使用场景，以及如何管理大量重定向。

| API                                                           | 用途                                     | 位置                                                | 状态码                                 |
| ------------------------------------------------------------- | ---------------------------------------- | --------------------------------------------------- | -------------------------------------- |
| [`redirect`](#redirect-function)                              | 在变更或事件之后重定向用户               | 服务器组件、服务器函数、路由处理器                  | 307（临时）或 303（服务器操作）        |
| [`permanentRedirect`](#permanentredirect-function)            | 在变更或事件之后重定向用户               | 服务器组件、服务器函数、路由处理器                  | 308（永久）                            |
| [`useRouter`](#userouter-hook)                                | 执行客户端导航                           | 客户端组件中的事件处理器                            | N/A                                    |
| [`next.config.js` 中的 `redirects`](#redirects-in-nextconfigjs) | 根据路径重定向传入的请求                 | `next.config.js` 文件                               | 307（临时）或 308（永久）              |
| [`NextResponse.redirect`](#nextresponseredirect-in-proxy)     | 根据条件重定向传入的请求                 | 代理                                                | 任意                                   |

## `redirect` 函数

`redirect` 函数允许你把用户重定向到另一个 URL。你可以在[服务器组件](../getting-started/server-and-client-components.md)、[路由处理器](../api-reference/file-conventions/route.md)和[服务器函数](../getting-started/mutating-data.md)中调用 `redirect`。

`redirect` 常用于变更或事件之后。例如，创建一篇帖子：

**TypeScript**

```ts title="app/actions.ts" 
'use server'

import { redirect } from 'next/navigation'
import { revalidatePath } from 'next/cache'

export async function createPost(id: string) {
  try {
    // Call database
  } catch (error) {
    // Handle errors
  }

  revalidatePath('/posts') // Update cached posts
  redirect(`/post/${id}`) // Navigate to the new post page
}
```

**JavaScript**

```js title="app/actions.js" 
'use server'

import { redirect } from 'next/navigation'
import { revalidatePath } from 'next/cache'

export async function createPost(id) {
  try {
    // Call database
  } catch (error) {
    // Handle errors
  }

  revalidatePath('/posts') // Update cached posts
  redirect(`/post/${id}`) // Navigate to the new post page
}
```

> **Good to know:**
>
> - 在服务器操作中，如果 JavaScript 可用，`redirect` 会执行客户端导航。没有 JavaScript 时，表单提交会使用 303（See Other）。在其他上下文中，`redirect` 使用 307（临时重定向）。
> - `redirect` 会抛出错误，因此在使用 `try/catch` 语句时，它应该被调用在 `try` 块**之外**。
> - `redirect` 可以在客户端组件的渲染过程中调用，但不能在事件处理器中调用。你可以改用 [`useRouter` hook](#userouter-hook)。
> - `redirect` 也接受绝对 URL，可用于重定向到外部链接。
> - 如果你想在渲染过程之前重定向，请使用 [`next.config.js`](#redirects-in-nextconfigjs) 或[代理](#nextresponseredirect-in-proxy)。

更多信息请参阅 [`redirect` API 参考](../api-reference/functions/redirect.md)。

## `permanentRedirect` 函数

`permanentRedirect` 函数允许你把用户**永久**重定向到另一个 URL。你可以在[服务器组件](../getting-started/server-and-client-components.md)、[路由处理器](../api-reference/file-conventions/route.md)和[服务器函数](../getting-started/mutating-data.md)中调用 `permanentRedirect`。

`permanentRedirect` 常用于改变了实体规范 URL 的变更或事件之后，例如用户修改用户名后更新其个人资料 URL：

**TypeScript**

```ts title="app/actions.ts" 
'use server'

import { permanentRedirect } from 'next/navigation'
import { revalidateTag } from 'next/cache'

export async function updateUsername(username: string, formData: FormData) {
  try {
    // Call database
  } catch (error) {
    // Handle errors
  }

  revalidateTag('username', 'max') // Update all references to the username
  permanentRedirect(`/profile/${username}`) // Navigate to the new user profile
}
```

**JavaScript**

```js title="app/actions.js" 
'use server'

import { permanentRedirect } from 'next/navigation'
import { revalidateTag } from 'next/cache'

export async function updateUsername(username, formData) {
  try {
    // Call database
  } catch (error) {
    // Handle errors
  }

  revalidateTag('username', 'max') // Update all references to the username
  permanentRedirect(`/profile/${username}`) // Navigate to the new user profile
}
```

> **Good to know:**
>
> - 在服务器操作中，如果 JavaScript 可用，`permanentRedirect` 会执行客户端导航。没有 JavaScript 时，表单提交会使用 303（See Other）。在其他上下文中，`permanentRedirect` 使用 308（永久重定向）。
> - `permanentRedirect` 也接受绝对 URL，可用于重定向到外部链接。
> - 如果你想在渲染过程之前重定向，请使用 [`next.config.js`](#redirects-in-nextconfigjs) 或[代理](#nextresponseredirect-in-proxy)。

更多信息请参阅 [`permanentRedirect` API 参考](../api-reference/functions/permanentRedirect.md)。

## `useRouter()` hook

如果你需要在客户端组件的事件处理器中重定向，可以使用 `useRouter` hook 的 `push` 方法。例如：

**TypeScript**

```tsx title="app/page.tsx" 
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

```jsx title="app/page.js" 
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

> **Good to know:**
>
> - 如果你不需要以编程方式导航用户，应该使用 [`<Link>`](../api-reference/components/link.md) 组件。

更多信息请参阅 [`useRouter` API 参考](../api-reference/functions/use-router.md)。

## `next.config.js` 中的 `redirects`

`next.config.js` 文件中的 `redirects` 选项允许你把传入的请求路径重定向到不同的目标路径。当你更改页面的 URL 结构，或有一批事先已知的重定向时，这会很有用。

`redirects` 支持[路径匹配](../api-reference/config/next-config-js/redirects.md#path-matching)以及[请求头、cookie 和查询匹配](../api-reference/config/next-config-js/redirects.md#header-cookie-and-query-matching)，让你能灵活地根据传入请求重定向用户。

要使用 `redirects`，请在 `next.config.js` 文件中添加该选项：

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  async redirects() {
    return [
      // Basic redirect
      {
        source: '/about',
        destination: '/',
        permanent: true,
      },
      // Wildcard path matching
      {
        source: '/blog/:slug',
        destination: '/news/:slug',
        permanent: true,
      },
    ]
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
module.exports = {
  async redirects() {
    return [
      // Basic redirect
      {
        source: '/about',
        destination: '/',
        permanent: true,
      },
      // Wildcard path matching
      {
        source: '/blog/:slug',
        destination: '/news/:slug',
        permanent: true,
      },
    ]
  },
}
```

更多信息请参阅 [`redirects` API 参考](../api-reference/config/next-config-js/redirects.md)。

> **Good to know:**
>
> - `redirects` 可以通过 `permanent` 选项返回 307（临时重定向）或 308（永久重定向）状态码。
> - `redirects` 在某些平台上可能有数量限制。例如在 Vercel 上，最多支持 1,024 条重定向。要管理大量重定向（1000+），可以考虑使用[代理](../api-reference/file-conventions/proxy.md)创建自定义方案。更多内容参见[大规模管理重定向](#managing-redirects-at-scale-advanced)。
> - `redirects` 在代理**之前**运行。

## 代理中的 `NextResponse.redirect`

代理允许你在请求完成之前运行代码。然后，根据传入的请求，用 `NextResponse.redirect` 重定向到不同的 URL。如果你想根据某个条件（例如身份验证、会话管理等）重定向用户，或者有[大量重定向](#managing-redirects-at-scale-advanced)，这会很有用。

例如，如果用户未通过身份验证，就把他们重定向到 `/login` 页面：

**TypeScript**

```ts title="proxy.ts" 
import { NextResponse, NextRequest } from 'next/server'
import { authenticate } from 'auth-provider'

export function proxy(request: NextRequest) {
  const isAuthenticated = authenticate(request)

  // If the user is authenticated, continue as normal
  if (isAuthenticated) {
    return NextResponse.next()
  }

  // Redirect to login page if not authenticated
  return NextResponse.redirect(new URL('/login', request.url))
}

export const config = {
  matcher: '/dashboard/:path*',
}
```

**JavaScript**

```js title="proxy.js" 
import { NextResponse } from 'next/server'
import { authenticate } from 'auth-provider'

export function proxy(request) {
  const isAuthenticated = authenticate(request)

  // If the user is authenticated, continue as normal
  if (isAuthenticated) {
    return NextResponse.next()
  }

  // Redirect to login page if not authenticated
  return NextResponse.redirect(new URL('/login', request.url))
}

export const config = {
  matcher: '/dashboard/:path*',
}
```

> **Good to know:**
>
> - 代理在 `next.config.js` 中的 `redirects` **之后**、渲染**之前**运行。

更多信息请参阅[代理](../api-reference/file-conventions/proxy.md)文档。

## 大规模管理重定向（进阶）

要管理大量重定向（1000+），你可以考虑使用代理创建自定义方案。这样你就能以编程方式处理重定向，而无需重新部署应用。

要做到这一点，你需要考虑：

1. 创建并存储一份重定向映射表。
2. 优化数据查找性能。

> **Next.js 示例**：关于下面这些建议的实现，参见我们的[带 Bloom filter 的代理](https://redirects-bloom-filter.vercel.app/)示例。

### 1. 创建并存储重定向映射表

重定向映射表是一份重定向列表，你可以把它存放在数据库（通常是键值存储）或 JSON 文件中。

考虑以下数据结构：

```json
{
  "/old": {
    "destination": "/new",
    "permanent": true
  },
  "/blog/post-old": {
    "destination": "/blog/post-new",
    "permanent": true
  }
}
```

在[代理](../api-reference/file-conventions/proxy.md)中，你可以从诸如 Vercel 的 [Global Config](https://vercel.com/docs/global-config/get-started) 或 [Redis](https://vercel.com/docs/redis) 之类的数据库读取数据，并根据传入请求重定向用户：

**TypeScript**

```ts title="proxy.ts" 
import { NextResponse, NextRequest } from 'next/server'
import { get } from '@vercel/global-config'

type RedirectEntry = {
  destination: string
  permanent: boolean
}

export async function proxy(request: NextRequest) {
  const pathname = request.nextUrl.pathname
  const redirectData = await get(pathname)

  if (redirectData && typeof redirectData === 'string') {
    const redirectEntry: RedirectEntry = JSON.parse(redirectData)
    const statusCode = redirectEntry.permanent ? 308 : 307
    return NextResponse.redirect(redirectEntry.destination, statusCode)
  }

  // No redirect found, continue without redirecting
  return NextResponse.next()
}
```

**JavaScript**

```js title="proxy.js" 
import { NextResponse } from 'next/server'
import { get } from '@vercel/global-config'

export async function proxy(request) {
  const pathname = request.nextUrl.pathname
  const redirectData = await get(pathname)

  if (redirectData && typeof redirectData === 'string') {
    const redirectEntry = JSON.parse(redirectData)
    const statusCode = redirectEntry.permanent ? 308 : 307
    return NextResponse.redirect(redirectEntry.destination, statusCode)
  }

  // No redirect found, continue without redirecting
  return NextResponse.next()
}
```

### 2. 优化数据查找性能

为每个传入请求读取大型数据集可能既慢又昂贵。有两种方式可以优化数据查找性能：

- 使用针对快速读取优化过的数据库
- 使用类似 [Bloom filter](https://en.wikipedia.org/wiki/Bloom_filter) 的数据查找策略，在读取更大的重定向文件或数据库**之前**先高效地检查重定向是否存在。

沿用前面的示例，你可以把生成好的 bloom filter 文件导入代理，然后检查传入请求的 pathname 是否存在于该 bloom filter 中。

如果存在，就把请求转发给一个[路由处理器](../api-reference/file-conventions/route.md)，由它检查实际文件并把用户重定向到合适的 URL。这样可以避免把庞大的重定向文件导入代理，从而拖慢每个传入请求。

**TypeScript**

```ts title="proxy.ts" 
import { NextResponse, NextRequest } from 'next/server'
import { ScalableBloomFilter } from 'bloom-filters'
import GeneratedBloomFilter from './redirects/bloom-filter.json'

type RedirectEntry = {
  destination: string
  permanent: boolean
}

// Initialize bloom filter from a generated JSON file
const bloomFilter = ScalableBloomFilter.fromJSON(GeneratedBloomFilter as any)

export async function proxy(request: NextRequest) {
  // Get the path for the incoming request
  const pathname = request.nextUrl.pathname

  // Check if the path is in the bloom filter
  if (bloomFilter.has(pathname)) {
    // Forward the pathname to the Route Handler
    const api = new URL(
      `/api/redirects?pathname=${encodeURIComponent(request.nextUrl.pathname)}`,
      request.nextUrl.origin
    )

    try {
      // Fetch redirect data from the Route Handler
      const redirectData = await fetch(api)

      if (redirectData.ok) {
        const redirectEntry: RedirectEntry | undefined =
          await redirectData.json()

        if (redirectEntry) {
          // Determine the status code
          const statusCode = redirectEntry.permanent ? 308 : 307

          // Redirect to the destination
          return NextResponse.redirect(redirectEntry.destination, statusCode)
        }
      }
    } catch (error) {
      console.error(error)
    }
  }

  // No redirect found, continue the request without redirecting
  return NextResponse.next()
}
```

**JavaScript**

```js title="proxy.js" 
import { NextResponse } from 'next/server'
import { ScalableBloomFilter } from 'bloom-filters'
import GeneratedBloomFilter from './redirects/bloom-filter.json'

// Initialize bloom filter from a generated JSON file
const bloomFilter = ScalableBloomFilter.fromJSON(GeneratedBloomFilter)

export async function proxy(request) {
  // Get the path for the incoming request
  const pathname = request.nextUrl.pathname

  // Check if the path is in the bloom filter
  if (bloomFilter.has(pathname)) {
    // Forward the pathname to the Route Handler
    const api = new URL(
      `/api/redirects?pathname=${encodeURIComponent(request.nextUrl.pathname)}`,
      request.nextUrl.origin
    )

    try {
      // Fetch redirect data from the Route Handler
      const redirectData = await fetch(api)

      if (redirectData.ok) {
        const redirectEntry = await redirectData.json()

        if (redirectEntry) {
          // Determine the status code
          const statusCode = redirectEntry.permanent ? 308 : 307

          // Redirect to the destination
          return NextResponse.redirect(redirectEntry.destination, statusCode)
        }
      }
    } catch (error) {
      console.error(error)
    }
  }

  // No redirect found, continue the request without redirecting
  return NextResponse.next()
}
```

然后，在路由处理器中：

**TypeScript**

```ts title="app/api/redirects/route.ts" 
import { NextRequest, NextResponse } from 'next/server'
import redirects from '@/app/redirects/redirects.json'

type RedirectEntry = {
  destination: string
  permanent: boolean
}

export function GET(request: NextRequest) {
  const pathname = request.nextUrl.searchParams.get('pathname')
  if (!pathname) {
    return new Response('Bad Request', { status: 400 })
  }

  // Get the redirect entry from the redirects.json file
  const redirect = (redirects as Record<string, RedirectEntry>)[pathname]

  // Account for bloom filter false positives
  if (!redirect) {
    return new Response('No redirect', { status: 400 })
  }

  // Return the redirect entry
  return NextResponse.json(redirect)
}
```

**JavaScript**

```js title="app/api/redirects/route.js" 
import { NextResponse } from 'next/server'
import redirects from '@/app/redirects/redirects.json'

export function GET(request) {
  const pathname = request.nextUrl.searchParams.get('pathname')
  if (!pathname) {
    return new Response('Bad Request', { status: 400 })
  }

  // Get the redirect entry from the redirects.json file
  const redirect = redirects[pathname]

  // Account for bloom filter false positives
  if (!redirect) {
    return new Response('No redirect', { status: 400 })
  }

  // Return the redirect entry
  return NextResponse.json(redirect)
}
```

> **Good to know:**
>
> - 要生成 bloom filter，你可以使用 [`bloom-filters`](https://www.npmjs.com/package/bloom-filters) 之类的库。
> - 你应该校验发往路由处理器的请求，以防止恶意请求。

- [redirect](../api-reference/functions/redirect.md)：redirect 函数的 API 参考。
- [permanentRedirect](../api-reference/functions/permanentRedirect.md)：permanentRedirect 函数的 API 参考。
- [proxy.js](../api-reference/file-conventions/proxy.md)：proxy.js 文件的 API 参考。
- [redirects](../api-reference/config/next-config-js/redirects.md)：为你的 Next.js 应用添加重定向。
